# Báo cáo lỗi model · Nhóm NUOCFTRAIK

> Số đo bằng script trên pre-label gốc và LiDAR local (commit `11c263d`, `ket-qua/batch_report.json`, `ket-qua/flags.csv`). Xác nhận CVAT đến 16:54: 5/40 lượt `opened=Y`, tất cả ở lo6 (P4). lo1, lo2, lo4 chưa có lượt mở thật.

## 1. Tóm tắt

Ba lô có dấu hiệu lỗi cả lô rõ bằng số: **lo6** đáy box nổi trên mặt đất ở mọi class (L-Z, Car +0,52 m, Cyclist +0,56 m so mặt đất LiDAR); **lo4** Car nhỏ đều ba cạnh 12–15% so các lô khác, 0/135 box nằm trong Bảng 4.3 (L-SIZE); **lo1** Cyclist và Pedestrian lệch ngang nhất quán ở cả 6 frame, vectơ trung vị (−0,18; +0,23) m trong khi các lô khác ≤0,08 m (L-XY). **lo2** Car lệch theo −x so lô đối chiếu khoảng 0,39 m; lô này còn thiếu `pp_id`/`pp_score`/`warn`. Ngoài lỗi cả lô, model có lỗi chung ở mọi lô: Car ngắn hơn chuẩn VF ~9% và Cyclist hay ngược hướng so Car gần nhất (13–41%).

## 2. Lỗi theo class × khoảng cách × batch

Ô = số box có ít nhất một cờ E1/E2/E3/E6 trên tổng box trong dải (tỉ lệ). Không tính E7 vì cờ này phủ 85–100% Car ở mọi lô do LiDAR chỉ thấy mặt gần cảm biến.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 10/29 (34%) | 22/55 (40%) | 24/57 (42%) | flags.csv @11c263d |
| lo1 | Cyclist | 7/9 (78%) | 23/35 (66%) | 8/25 (32%) | flags.csv @11c263d |
| lo1 | Pedestrian | 0/1 | 2/3 | 4/5 | flags.csv @11c263d |
| lo2 | Car | 1/17 (6%) | 3/17 (18%) | 4/27 (15%) | flags.csv @11c263d |
| lo2 | Cyclist | 0/3 | 5/16 (31%) | 4/11 (36%) | flags.csv @11c263d |
| lo2 | Pedestrian | 1/3 | 0/5 | 1/5 | flags.csv @11c263d |
| lo2 | Truck | 0/3 | 1/3 | 0/2 | flags.csv @11c263d |
| lo2 | Bus | – | – | 1/2 | flags.csv @11c263d |
| lo3 | Car | 4/31 (13%) | 6/43 (14%) | 23/64 (36%) | flags.csv @11c263d |
| lo3 | Cyclist | 4/9 (44%) | 5/15 (33%) | 6/14 (43%) | flags.csv @11c263d |
| lo3 | Pedestrian | – | 1/3 | 2/4 | flags.csv @11c263d |
| lo4 | Car | 17/28 (61%) | 24/51 (47%) | 24/56 (43%) | flags.csv @11c263d |
| lo4 | Cyclist | 3/4 | 10/16 (62%) | 1/10 (10%) | flags.csv @11c263d |
| lo4 | Pedestrian | – | 0/2 | 2/3 | flags.csv @11c263d |
| lo5 | Car | 8/29 (28%) | 17/36 (47%) | 16/58 (28%) | flags.csv @11c263d |
| lo5 | Cyclist | 3/4 | 9/24 (38%) | 6/21 (29%) | flags.csv @11c263d |
| lo5 | Pedestrian | 2/2 | 3/6 | 2/2 | flags.csv @11c263d |
| lo6 | Car | 29/32 (91%) | 32/51 (63%) | 32/45 (71%) | flags.csv @11c263d |
| lo6 | Cyclist | 9/9 (100%) | 25/31 (81%) | 6/19 (32%) | flags.csv @11c263d |
| lo6 | Pedestrian | – | 2/3 | 2/2 | flags.csv @11c263d |

Đọc bảng: lô sạch nhất (lo2, lo3) vẫn có 13–36% Car và 31–44% Cyclist bị cờ, đó là sai số tự nhiên của model. lo6 (L-Z) và lo4 Car (L-SIZE) cao hơn hẳn ở dải gần, nơi mặt đất và kích thước đo chắc nhất.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo6 | quy trình (nghi offset z khi xuất pre-label của lô) | Mọi class cùng nổi: đáy − mặt đất trung vị Car +0,518 m (n=117), Cyclist +0,555 m (n=56), Pedestrian +0,873 m (n=5); các lô khác 0,03–0,14 m. P4 mở 3 box gốc (s02f34/p7, s03f57/p24, s01f43/p1) xác nhận đáy cao rõ. Bản thử dz=−0,44 riêng Car/Cyclist đưa trung vị về 0,078/0,115 m nhưng 2 box kiểm vòng 3 (pp107, pp864) không chứa vật sau sửa → bác, giữ bản gốc |
| lo4 | quy trình (nghi hệ số co kích thước Car) | Car trung vị 3,54/1,49/1,27 m so 3,99–4,12/1,72–1,74/1,49–1,50 m ở lo1/lo3/lo5/lo6 (thấp hơn 12,3–14,8%); 0/135 trong Bảng 4.3. Cyclist, Pedestrian lo4 bình thường |
| lo1 | quy trình (nghi dịch ngang toàn lô) | Vectơ tâm điểm − tâm box Cyclist ở 6/6 frame nằm trong (−0,19…−0,01; +0,16…+0,31) m; các lô khác ≤0,08 m. Dịch thử Cyclist+Pedestrian dx=−0,17, dy=+0,25: E7 Cyclist 40→9, độ lệch từng box trung vị 0,316→0,172 m |
| lo2 | chưa rõ (nghi nguồn/pipeline khác) | Car lệch −x: vectơ (−0,461; −0,060) m so đối chiếu ≈(−0,07; −0,02) m. Lô thiếu `pp_id`/`pp_score`/`warn`; kích thước Car trung vị 4,39/1,83/1,56 m sát chuẩn VF hơn các lô khác |
| mọi lô | model | Car ngắn hơn chuẩn VF (trung vị ~4,0 m so 4,42 m), chỉ 51–69% Car trong Bảng 4.3 ở các lô không có L-SIZE; Cyclist ngược hướng so Car gần nhất 13–41% (chưa lô nào ≥60%) |

## 4. So với Day 24

- **E3 chiều cao/kích thước:** Day 24 vòng 2, lỗi còn lại chủ yếu là E3 chiều cao (7/15 dòng) do người gán hạ đáy mà không nới chiều cao. Day 25 model cũng sai kích thước nhưng theo kiểu khác: Car ngắn đều ~9% ở mọi lô (lỗi model) và lo4 co cả ba cạnh (lỗi cả lô). Lỗi người là lẻ theo từng box; lỗi model lệch có hệ thống nên sửa được bằng một phép co giãn.
- **E6/E8 ở xa, ít điểm:** Day 24 vòng 1 tập trung E6/E8 ở hộp xa, thưa điểm (66/104 dòng) và giảm mạnh khi thu phạm vi về 30 m. Model Day 25 cũng có box ít điểm (<5 điểm: lo1 12/141 Car, lo6 8/128 Car), dồn ở dải 30–50 m.
- **E5 thiếu box:** Day 24 có một ca E5 nặng (người đi xe sau hàng cây). Day 25 nhóm chưa quét E5 cho pre-label; xem mục 5.

## 5. Chưa xem

- lo1, lo2, lo4 chưa có lượt mở CVAT thật; kết luận các lô này mới dựa trên số đo script.
- lo6: phép hạ z đồng loạt bị bác vì làm lệch box lẻ; chưa có phép sửa thay thế.
- Chưa quét E5 (thiếu box): script không đo được, cần mắt người. E4 (sai class) mới thấy qua QC T6: lo6 2/9 box mẫu (P4, đối chiếu camera); QC lo1/lo2 (P1, chỉ LiDAR) chưa thấy E4 nhưng không xem camera nên chưa loại trừ.
- L-YAW chỉ đo Cyclist so Car gần nhất; chưa đo hướng Car.
- Pedestrian lo5 (+0,49 m, n=10) và lo6 (n=5) ít mẫu, chưa đủ để kết luận lỗi cả lô.
- Bus lo2 (n=2) và Truck (n=8) quá ít để đánh giá.
