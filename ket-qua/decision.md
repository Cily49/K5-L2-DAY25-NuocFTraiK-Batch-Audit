# Quyết định QC cho 6 lô — nhóm NUOCFTRAIK

## Phạm vi và trạng thái

- Seed: `random.seed("NUOCFTRAIK")`; mẫu cố định 60 box, phân bổ lo1–lo6 lần lượt `11/9/10/12/9/9`.
- Snapshot gốc được xác nhận bằng `lot_sha256` trong `ket-qua/qc.csv` và tin nhắn lab #43. Batch audit sau cùng là `ket-qua/batch_report_sau_sua.json` tại commit `9273cd1`; chưa có phép sửa nào được chấp nhận, vì vậy các file cuối vẫn là pre-label gốc.
- Đã chấm đủ 60/60 mẫu trên snapshot gốc, phân bổ lo1–lo6 `11/9/10/12/9/9`. Phương pháp: lo1/lo2 và lo5 do P1 soi LiDAR top/side (không camera/CVAT); lo3/lo4 do P2 xác nhận (E3 đối chiếu Bảng 4.3); lo6 do P4 đối chiếu LiDAR và ảnh camera chiếu (không mở từng box trong CVAT). Các phương pháp và giới hạn được ghi trong từng dòng `qc.csv`.
- Quyết định dưới đây là **tạm thời** cho đến khi nhận đủ QC và đối chiếu yêu cầu bằng chứng của bài. Không áp dụng chỉnh sửa hàng loạt; phép thử lo6 `dz=-0.44 m` đã bị bác vì làm hai box kiểm tra trỏ sai vị trí.

| Lô | Quyết định tạm | Cờ batch sau cùng | QC đã chấm | Lỗi chính / nặng | Nguyên nhân đang xem xét | Bằng chứng / việc còn thiếu |
|---|---|---|---:|---:|---|---|
| lo1 | Hold | L-XY, Pedestrian | 11/11 | 3 / 1; E6 4/11 | Quy trình (nghi lệch ngang; chưa xác nhận) | QC P1 chỉ từ LiDAR, một số E6 có thể là vật bị che cạnh cây/tường. Chưa đủ bằng chứng để trả cả lô; cần hoàn tất đối chiếu. |
| lo2 | Hold | L-XY, Car | 9/9 | 1 / 0 | Quy trình hoặc nguồn/pipeline (chưa rõ) | Batch có median XY distance Car 1.234 m, median offset x −0.461 m (n=61); QC mẫu LiDAR có 1 E6 chính. Cần xác minh trực tiếp trước khi chọn Rework hay Release. |
| lo3 | Rework | L-NONE | 10/10 | 5 / 5 | Model (nghi false positive pre-label) | P2 xác nhận 5 E6/nặng trong 10 mẫu (50%), cùng lỗi box ma lặp; 3 E3 nhẹ, 2 OK. Batch không bật cờ nhưng QC vượt ngưỡng lặp 30%. Chưa có phép sửa đạt. |
| lo4 | Rework | L-NONE theo ngưỡng batch; nghi L-SIZE | 12/12 | 5 / 3 | Quy trình (nghi co kích thước Car) | P2 ghi 9/12 Car có E3 (7 nhẹ, 2 chính), 3 E6/nặng; báo cáo kích thước ghi Car 0/135 trong Bảng 4.3. Batch report không bật L-SIZE; giữ cả hai kết quả và yêu cầu xử lý/đối chiếu phép đo trước Release. |
| lo5 | Hold | L-Z, Pedestrian | 9/9 | 1 / 0 | Quy trình (nghi lệch z; chưa xác minh trực tiếp) | P1 soi LiDAR 9 mẫu: 7 OK, E6 nhẹ 1, E6 chính 1; không mở CVAT/không xem camera. Cả 9 box là Car/Cyclist, không có Pedestrian; vì vậy chưa kiểm chứng cờ L-Z Pedestrian (ground gap +0.494 m, n=10). P1 đề nghị Release theo mẫu đã soi, nhóm giữ Hold chờ kiểm tra đúng class bị gắn cờ. |
| lo6 | Rework | L-Z, Car/Cyclist/Pedestrian | 9/9 | 8 / 0; không mã riêng nào >30% | Quy trình (nghi offset z khi xuất pre-label) | Cờ batch đồng nhất nhiều class; ground gap median Car +0.518 m (n=117), Cyclist +0.555 m (n=56), Pedestrian +0.873 m (n=5). P4 mở 5 box audit; xác nhận lỗi cao ở box gốc, nhưng phép hạ z thử bị bác. Giữ file gốc và yêu cầu sửa/review có kiểm chứng trước khi Release. |

## Cách áp dụng quy tắc

Dùng quy tắc README: Release khi không còn lỗi cả lô hoặc chỉ còn lỗi lẻ; Hold khi bằng chứng mơ hồ/mẫu chưa đủ; Rework khi batch sau sửa vẫn báo lỗi cả lô rõ và chưa có sửa đạt. Tách cảnh báo lặp do model chung khỏi lỗi riêng của lô. Dù đã đủ 60 mẫu, lo1/lo2/lo5 chỉ được soi LiDAR, không camera/CVAT; lo5 còn thiếu mẫu Pedestrian dù batch gắn cờ class đó. Các quyết định Hold là các lô cần xác minh thêm, không phải kết luận lô sạch. lo6 có bằng chứng batch và xác minh box đủ mạnh để chưa thể Release nguyên trạng.

## Tóm tắt script QC hiện tại

`python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua` không còn dòng trống và cho: lo1 11 mẫu, 1 nặng/3 chính, E6 4/11 (gợi ý Rework); lo2 9 mẫu, 0 nặng/1 chính (gợi ý Release); lo3 10 mẫu, E6 5/10 (gợi ý Rework); lo4 12 mẫu, 3 nặng/2 chính, E6 3/12 (gợi ý Release do không mã lỗi chính nào vượt 30%); lo5 9 mẫu, 0 nặng/1 chính (gợi ý Release); lo6 9 mẫu, 0 nặng/8 chính, E4 lặp 2/9 (gợi ý Release). Nhóm giữ lo1/lo2 ở Hold do giới hạn xác minh; chọn Rework lo3 do E6 nặng lặp 50%; chọn Rework lo4 vì E3 xuất hiện ở 9/12 mẫu và báo cáo kích thước có 0/135 trong khoảng dù batch rule hiện không bật L-SIZE; giữ lo5 Hold vì mẫu không có Pedestrian để kiểm tra class đang bị batch flag; lo6 Rework vì cờ L-Z cấp lô còn nguyên và thử sửa bị bác.
