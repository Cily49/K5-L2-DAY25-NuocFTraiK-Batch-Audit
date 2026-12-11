# TK-3 · lo1: Cyclist và Pedestrian lệch ngang nhất quán

> Dự thảo P1 (T4_NUMERIC), chờ xác nhận CVAT.

- **Mã:** TK-3
- **Batch:** lo1
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** L-XY
- **Hiện tượng:** Vectơ trung vị (tâm điểm LiDAR − tâm box) Cyclist (−0,175; +0,226) m, n=65, cùng hướng ở 6/6 frame; Pedestrian (−0,199; +0,249) m, n=7; Cyclist các lô khác chỉ 0,01–0,08 m.
- **Bằng chứng:** `ket-qua/batch_report.json` @11c263d (cờ L-XY Pedestrian; Cyclist độ dài vectơ trung vị 0,286 m, sát ngưỡng 0,30); `audit_log.csv` dòng lo1 (3 ứng viên, opened=N). Bản thử P1 `local/p1-t4-trial/b` dịch Cyclist+Pedestrian dx=−0,17, dy=+0,25: E7 Cyclist 40→9, độ lệch từng box trung vị 0,316→0,172 m, lô hết cờ.
- **Ví dụ:** s01f59/p1 Cyclist (108 điểm, lệch (−0,19; +0,25) m); s05f39/p40 (68 điểm, (−0,17; +0,23) m); s03f21/p26 (64 điểm, (−0,21; +0,31) m).
- **Tác động:** 69 Cyclist và 9 Pedestrian lô lo1. Car lo1 chưa rõ có lệch theo (độ đo Car nhiễu do thấy một mặt).
- **Đề nghị:** Kiểm phép chuyển toạ độ ngang (calib LiDAR → khung xe) của lô này.
- **Đã làm:** Chưa có `lo1_fixed.json` trong ket-qua. Tham số ước lượng dx ∈ [−0,35; −0,17], dy ≈ +0,25…+0,34 (càng dịch xa residual càng nhỏ, cần CVAT chốt).
