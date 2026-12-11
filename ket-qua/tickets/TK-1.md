# TK-1 · lo6: đáy box nổi trên mặt đất ở mọi class

> Dự thảo P1 (T4_NUMERIC), chờ xác nhận CVAT.

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** L-Z
- **Hiện tượng:** Đáy box (z − h/2) cao hơn mặt đất LiDAR trung vị +0,518 m với Car (n=117), +0,555 m với Cyclist (n=56), +0,873 m với Pedestrian (n=5); các lô khác 0,03–0,14 m.
- **Bằng chứng:** `ket-qua/batch_report.json` @11c263d, lô lo6 cờ L-Z; `flags.csv`: 93/128 Car và 40/59 Cyclist có cờ E1/E2/E3/E6. Bản thử P2 dz=−0,44 m đưa Car về 0,078 m, Cyclist 0,115 m.
- **Ví dụ:** s05f41/p1 Car (pp_id 876, 2679 điểm, đáy − mặt đất +0,63 m); s04f47/p8 Car (pp_id 558, +0,60 m); s05f41/p22 Cyclist (pp_id 776, +0,95 m).
- **Tác động:** Toàn bộ 192 box lô lo6. Nếu Release nguyên bản, mọi box bay khỏi mặt đường 0,4–0,9 m, sai E2 hàng loạt.
- **Đề nghị:** Kiểm offset z khi xuất pre-label lô này (nghi lệch mặt chiếu cảm biến hoặc gốc toạ độ); thêm kiểm tra tự động đáy box so mặt đất trước khi giao lô.
- **Đã làm:** P4 mở 3 box vòng 2 (s02f34/p7, s03f57/p24, s01f43/p1) xác nhận đáy cao rõ. Bản thử hạ −0,44 m riêng Car/Cyclist cải thiện trung vị đáy (Car 0,518→0,078 m) nhưng 2 box kiểm vòng 3 (s01f56/p34 pp107, s05f41/p4 pp864) không chứa vật sau sửa, nên nhóm **bác** bản sửa này (#30–#31). Chưa có `lo6_fixed.json`; cần xác định vị trí vật thật trước khi sửa tiếp.
