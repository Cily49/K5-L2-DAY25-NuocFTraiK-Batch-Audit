"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Box rules use the box's frame through ctx.points_in(box), ctx.ground_z(box)
and ctx.neighbors(box, r). Lot rules use the per-class measurements.
The report includes per-class measurements and compares them with the same class
in the other lots. Flags are candidates for review in CVAT.
"""

import argparse
from collections import Counter, defaultdict
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
MAX_RANGE = 50.0
MIN_SAMPLE = 5
MIN_PEERS = 3
GROUND_GAP = 0.30
BASE_GAP = 0.25
SIZE_SHIFT = 0.15
SIZE_FRACTION = 0.50
CENTER_GAP = 0.30
YAW_RADIUS = 8.0
YAW_REVERSED = 135.0
YAW_FRACTION = 0.60
YAW_PEER_GAP = 0.30
MEASURED_CODES = ("E2", "E3", "E6", "E7")


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}
        self._inside = {}
        self._ground = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        key = (box["frame"], box["box_id"])
        if key not in self._inside:
            pts, u, v = self.footprint(box)
            self._inside[key] = pts[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                                    & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]
        return self._inside[key]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        key = (box["frame"], box["box_id"])
        if key not in self._ground:
            self._ground[key] = self._estimate_ground(box)
        return self._ground[key]

    def _estimate_ground(self, box):
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


def center_offset(box, ctx):
    points = ctx.points_in(box)
    if len(points) < MIN_SAMPLE:
        return None
    x, y, z = points[:, :3].mean(axis=0, dtype=np.float64)
    return float(x - box["x"]), float(y - box["y"]), float(z - box["z"])


def rule_center(box, ctx):
    offset = center_offset(box, ctx)
    return ["E7"] if offset is not None and math.hypot(*offset[:2]) > CENTER_GAP else []


def reversed_against_car(box, ctx):
    cars = [other for other in ctx.neighbors(box, YAW_RADIUS) if other["label"] == "Car"]
    if not cars:
        return None
    car = min(cars, key=lambda other: math.hypot(other["x"] - box["x"], other["y"] - box["y"]))
    delta = abs(math.remainder(box["yaw"] - car["yaw"], math.tau))
    return math.degrees(delta) > YAW_REVERSED


def median_or_none(values):
    return statistics.median(values) if values else None


def measure_classes(boxes, ctx, flags):
    groups = defaultdict(list)
    for box in boxes:
        groups[box["label"]].append(box)
    flagged_boxes = {(frame, box_id, cls, code) for _, frame, box_id, cls, code, _ in flags}
    counts = Counter((cls, code) for _, _, cls, code in flagged_boxes)
    measured = {}
    for cls, group in groups.items():
        size_hits = sum(all(low <= box[k] <= high for k, (low, high) in zip("lwh", SIZES[cls]))
                        for box in group)
        grounds = [(base(box) - z) for box in group if (z := ctx.ground_z(box)) is not None]
        offsets = [offset for box in group if (offset := center_offset(box, ctx)) is not None]
        reversals = [value for box in group if cls == "Cyclist"
                     and (value := reversed_against_car(box, ctx)) is not None]
        n = len(group)
        measured[cls] = {
            "n": n, "frames": len({box["frame"] for box in group}),
            "median_size": {k: statistics.median(box[k] for box in group) for k in "lwh"},
            "within_size_fraction": size_hits / n,
            "median_base": statistics.median(map(base, group)), "reference_base": REF_BASE[cls],
            "ground_n": len(grounds), "median_ground_gap": median_or_none(grounds),
            "offset_n": len(offsets),
            "median_offset": [statistics.median(values) for values in zip(*offsets)] if offsets else None,
            "median_xy_distance": median_or_none([math.hypot(x, y) for x, y, _ in offsets]),
            "yaw_pair_n": len(reversals), "yaw_reversed_n": sum(reversals),
            "yaw_reversed_fraction": sum(reversals) / len(reversals) if reversals else None,
            "box_flag_rates": {code: {"count": counts[cls, code], "fraction": counts[cls, code] / n}
                               for code in MEASURED_CODES},
        }
    return measured


def peer_baseline(lots, name, cls):
    peers = [classes[cls] for lot, classes in lots.items() if lot != name and cls in classes]
    sizes = [row["median_size"] for row in peers if row["n"] >= MIN_SAMPLE]
    bases = [row["median_base"] for row in peers if row["n"] >= MIN_SAMPLE]
    grounds = [row["median_ground_gap"] for row in peers if row["ground_n"] >= MIN_SAMPLE]
    offsets = [row["median_offset"] for row in peers if row["offset_n"] >= MIN_SAMPLE]
    reversals = [row["yaw_reversed_fraction"] for row in peers if row["yaw_pair_n"] >= MIN_SAMPLE]
    return {
        "size_n": len(sizes),
        "median_size": {k: statistics.median(row[k] for row in sizes) for k in "lwh"} if sizes else None,
        "median_base": median_or_none(bases),
        "ground_n": len(grounds), "median_ground_gap": median_or_none(grounds),
        "offset_n": len(offsets),
        "median_offset": [statistics.median(values) for values in zip(*offsets)] if offsets else None,
        "yaw_n": len(reversals), "yaw_reversed_fraction": median_or_none(reversals),
    }


# ---- Lot rules, applied to each class and its cross-lot baseline. ----

def batch_rule_base(row, peers, _cls):
    gap = row["median_ground_gap"]
    ref_gap = row["median_base"] - row["reference_base"]
    if row["ground_n"] < MIN_SAMPLE or abs(gap) <= GROUND_GAP:
        return False
    if peers["ground_n"] >= MIN_PEERS:
        return abs(gap - peers["median_ground_gap"]) > BASE_GAP
    return abs(ref_gap) > BASE_GAP and gap * ref_gap > 0


def batch_rule_size(row, peers, cls):
    dims = row["median_size"]
    outside = any(not low <= dims[k] <= high for k, (low, high) in zip("lwh", SIZES[cls]))
    if peers["size_n"] >= MIN_PEERS:
        baseline = peers["median_size"]
        shifted = any(abs(dims[k] / baseline[k] - 1) > SIZE_SHIFT for k in "lwh")
        return shifted and (outside or row["within_size_fraction"] <= SIZE_FRACTION)
    return outside and row["within_size_fraction"] <= SIZE_FRACTION


def batch_rule_xy(row, peers, _cls):
    if row["offset_n"] < MIN_SAMPLE:
        return False
    dx, dy, _ = row["median_offset"]
    if math.hypot(dx, dy) <= CENTER_GAP:
        return False
    px, py, _ = peers["median_offset"] if peers["offset_n"] >= MIN_PEERS else (0, 0, 0)
    return math.hypot(dx - px, dy - py) > CENTER_GAP


def batch_rule_yaw(row, peers, _cls):
    if row["yaw_pair_n"] < MIN_SAMPLE:
        return False
    fraction = row["yaw_reversed_fraction"]
    return fraction >= YAW_FRACTION and (peers["yaw_n"] < MIN_PEERS
                                        or fraction - peers["yaw_reversed_fraction"] >= YAW_PEER_GAP)


BATCH_RULES = {
    "L-Z": batch_rule_base, "L-SIZE": batch_rule_size,
    "L-XY": batch_rule_xy, "L-YAW": batch_rule_yaw,
}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, classes):
    return [(name, cls, row["n"], *(round(row["median_size"][k], 2) for k in "lwh"),
             round(row["within_size_fraction"], 2), round(row["median_base"], 2))
            for cls in SIZES if (row := classes.get(cls)) is not None]


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    measurements, flags, table = {}, [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        lot_flags = []
        for box in boxes:
            for rule_name, rule in box_rules:
                lot_flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                                 for code in rule(box, ctx))
        measurements[name] = measure_classes(boxes, ctx, lot_flags)
        flags.extend(lot_flags)
        table.extend(class_table(name, measurements[name]))

    report = []
    for name, classes in measurements.items():
        peers = {cls: peer_baseline(measurements, name, cls) for cls in classes}
        evidence = {"classes": classes, "peer_baseline": peers}
        entries = []
        for code, rule in BATCH_RULES.items():
            flagged = [cls for cls, row in classes.items() if row["n"] >= MIN_SAMPLE
                       and rule(row, peers[cls], cls)]
            if not flagged:
                continue
            details = dict(evidence, flagged_classes=flagged)
            if code == "L-Z":
                for cls in flagged:
                    row = classes[cls]
                    details[f"median_base_{cls.lower()}"] = round(row["median_base"], 3)
                    details[f"n_{cls.lower()}"] = row["n"]
                    details[f"ref_{cls.lower()}"] = row["reference_base"]
            entries.append({"lot": name, "flag": True, "type": code, "evidence": details,
                            "rule": rule.__name__})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": evidence}])
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
