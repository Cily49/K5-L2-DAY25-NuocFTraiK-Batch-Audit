# TK-2 · lo4: Car nhỏ đều ba cạnh

> Dự thảo P1 (T4_NUMERIC), chờ xác nhận CVAT.

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** L-SIZE
- **Hiện tượng:** Car lo4 trung vị dài/rộng/cao 3,54/1,49/1,27 m, thấp hơn các lô đối chiếu 12,3–14,8%; 0/135 Car nằm trong Bảng 4.3 (các lô khác 51–69%).
- **Bằng chứng:** `ket-qua/batch_report.json` @11c263d (script chưa phát cờ L-SIZE vì ngưỡng cần đồng thời hai dấu hiệu); bản thử P2 ×1,16 ba cạnh giữ đáy: trong Bảng 4.3 tăng 0/135 → 71/135 (52,6%), ngang các lô khác.
- **Ví dụ:** s04f07/p6 (pp_id 156, 2424 điểm, 4,06/1,58/1,29 m); s05f09/p5 (pp_id 419, 4,00/1,52/1,24 m); s02f06 pp_id 394, s03f52 pp_id 526 (P2 đề xuất soi).
- **Tác động:** 135 Car lô lo4; Cyclist/Pedestrian không bị. Nếu Release nguyên bản, box Car hụt thân xe, E3 hàng loạt.
- **Đề nghị:** Kiểm hệ số scale kích thước của bước hậu xử lý cho class Car ở lô này.
- **Đã làm:** Chưa có `lo4_fixed.json` trong ket-qua; P2 thử ×1,16 trong local/, chờ xác nhận CVAT.
