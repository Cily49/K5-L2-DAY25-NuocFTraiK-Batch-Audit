# Báo cáo nhóm · Day 25

- Nhóm **Nước F Trái K** · lớp L2 · mã nhóm `NUOCFTRAIK`
- Phân công trong [TEAM.md](../../TEAM.md). P3 gặp sự cố máy từ đầu buổi; P1 duyệt thay kế hoạch T2, P1 làm thay QC lo5, P4 làm thay T1.
- Slide: [present.pdf](../../ket-qua/present.pdf)

## Bảng 6 batch

File cuối của cả sáu lô là pre-label gốc: không phép sửa nào được giữ.

| Batch | Chẩn đoán ban đầu (script) | Chẩn đoán nhóm | Phép sửa giữ lại | QC (nặng/chính/nhẹ/OK) | Quyết định | Nguyên nhân gốc |
|---|---|---|---|---|---|---|
| lo1 | L-XY | L-XY Cyclist, Pedestrian | Không (thử dx −0,17 dy +0,25 chưa xác minh CVAT) | 1/3/2/5 | Hold | quy trình |
| lo2 | L-XY | L-XY Car, chưa chắc | Không | 0/1/1/7 | Hold | quy trình |
| lo3 | L-NONE | L-NONE, QC thấy E6 box ma lặp | Không | 5/0/3/2 | Rework | model |
| lo4 | L-NONE | nghi L-SIZE Car | Không | 3/2/7/0 | Rework | quy trình |
| lo5 | L-Z | L-Z Pedestrian, chưa kiểm được | Không | 0/1/1/7 | Hold | quy trình |
| lo6 | L-Z | L-Z mọi class | Không (dz −0,44 bị bác ở vòng 3) | 0/8/0/1 | Rework | quy trình |

Quyết định và lý do chi tiết ở [decision.md](../../ket-qua/decision.md) và [diagnosis.json](../../ket-qua/diagnosis.json) do P4 chốt.

Số liệu chính:
- lo6: đáy box − mặt đất trung vị Car +0,518 m (n=117), Cyclist +0,555 m, Pedestrian +0,873 m; Car các lô khác 0,05–0,14 m.
- lo4: Car l/w/h 3,54 / 1,49 / 1,27 m, nhỏ hơn lô khác 12,3–14,8%; 0/135 box trong Bảng 4.3. Script bỏ sót vì ngưỡng 15%.
- lo1: Cyclist lệch tâm trung vị (−0,175; +0,23) m ở 6/6 frame; lô khác ≤0,08 m.
- lo2: Car lệch (−0,46; −0,06) m nhưng QC 7/9 OK và lô thiếu `pp_id` → Hold.
- lo5: script cờ L-Z ở Pedestrian nhưng 9 mẫu QC đều là Car/Cyclist, không kiểm chứng được → Hold.
- lo3: không chỉ số nào vượt ngưỡng nhưng QC thấy E6 box ma nặng 5/10 → Rework.
- Ngân sách: 5/40 lượt mở thật, đều ở lo6 (P4).

## Dẫn chứng

- Kế hoạch: [audit_plan.md](../../ket-qua/audit_plan.md) · script: [batch_report.json](../../ket-qua/batch_report.json), [flags.csv](../../ket-qua/flags.csv), [script_note.md](../../ket-qua/script_note.md)
- Soi và sửa: [audit_log.csv](../../ket-qua/audit_log.csv), [fix_log.csv](../../ket-qua/fix_log.csv) (trống vì không giữ phép sửa), [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json)
- Lỗi model: [model_defect_report.md](../../ket-qua/model_defect_report.md), [TK-1](../../ket-qua/tickets/TK-1.md) lo6 L-Z, [TK-2](../../ket-qua/tickets/TK-2.md) lo4 L-SIZE, [TK-3](../../ket-qua/tickets/TK-3.md) lo1 L-XY
- QC và quyết định: [qc.csv](../../ket-qua/qc.csv), [decision.md](../../ket-qua/decision.md), [diagnosis.json](../../ket-qua/diagnosis.json)

## Kết luận sau phản biện và điều nhóm bỏ sót

Nhóm giữ quyết định ban đầu, không có `verdict_revised.json`. Chưa có đáp án T7 của Coach để đối chiếu.

Điều nhóm bỏ sót:
- Không áp phép sửa nào, nên mất phần giảm công sửa. Lẽ ra phải thử dịch lo1 và co giãn lo4, rồi mở 2 box khác để xác minh. Còn 35 lượt mở chưa dùng.
- lo1, lo2, lo4 chưa có box nào được mở thật trong CVAT. Chẩn đoán ba lô này chỉ dựa trên số đo.
- QC 60 box: lo1/lo2/lo5 (29 box) do agent của P1 chấm trên hình LiDAR nhìn trên/nhìn ngang theo phép mentor P1 báo, không xem camera, không mở CVAT; lo3/lo4 do P2, lo6 do P4 (có đối chiếu ảnh camera chiếu hộp). Nguồn ghi ở cột `note`.
- Ba lô Hold (lo1, lo2, lo5) vì chưa mở box nào để xác nhận, dù còn 35/40 lượt.
- T1 làm muộn, do P4 làm thay P3 trên frame Day 24 s01f31. PointPillars sinh 8 box, đối chiếu bản v1 còn 3 box: giữ 3, xóa 5, công sửa 1,5; `checks.py` báo 2 cờ E7. Đây là đối chiếu theo v1, không phải rà nhãn độc lập, và thiếu .bin, ảnh, calib ([prelabel_report.md](../../ket-qua/prelabel_report.md)).
- lo3/lo4 trên máy P2 đã bị sửa tay sau khi chốt bộ gốc. CVAT task 47 (lo1) mất 11 box ở frame s01f29. Cả hai không ảnh hưởng file nộp, vì nhóm chấm trên snapshot gốc đã khớp hash.
