# Pre-label có tiết kiệm công không · Nhóm Nước F Trái K

Frame Day 24 đã đo: `s01f31` · CSV sau đối chiếu: `local/t1_final_cvat.csv` · lệnh: `python scripts/prelabel.py cost ...`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản cuối trong CVAT | 3 | 0 | 5 | 0 | 1,5 |
| pre-label → Day 24 v1 | 3 | 0 | 5 | 0 | 1,5 |
| bản cuối trong CVAT → Day 24 v1 | 3 | 0 | 0 | 0 | 0 |

Vẽ mới toàn bộ tốn 1 × số box = 3 điểm công. Đối chiếu pre-label với v1 giảm chi phí từ 3 xuống 1,5 điểm (50%). Đây là chi phí thao tác theo số box; không đo thời gian thực tế.

## Cách làm và giới hạn

- Chạy PointPillars Day 14 với `best_config.json`; model sinh 8 box: 6 Car, 2 Cyclist. CVAT task riêng `D25-NUOCFTRAIK-T1-s01f31` (task 29, job 30) được tạo; pre-label được đẩy lên rồi áp dụng ba box của snapshot Day 24 v1 qua API. Export từ CVAT xác nhận 3 box cuối.
- Không có Data-VF `.bin` gốc tại máy. Dùng PCD tải từ CVAT; XYZ giữ nguyên, intensity được khôi phục xấp xỉ từ RGB xám 8-bit. Vì lượng tử hóa mất thông tin, kết quả inference có thể khác khi chạy trên `.bin` gốc.
- Việc hiệu chỉnh cuối dùng snapshot v1 làm chuẩn tham chiếu qua API; không phải một lượt người gán nhãn độc lập trong giao diện CVAT. Do đó bảng đo là phép đối chiếu oracle với v1, không phải thời gian lao động thực tế.
- Không có calibration/ảnh camera trong gói PCD. Vì vậy chỉ kiểm tra BEV LiDAR, không xác nhận được hình ảnh camera hay các vật khuất.

Một lỗi `checks.py` bắt được: gắn E7 (lệch tâm điểm trong box) cho `p1` và `p2`; hai box này khớp hình học với v1 nên cần người xem xét cờ trước khi sửa.

Một lỗi nó có thể bỏ sót: `p3` (Car, pp_score 0,9188) ở khoảng 44,3 m, ngoài ngưỡng kiểm tra nhãn 30 m; không thể kết luận đúng/sai nếu thiếu ảnh gốc và nhãn ngoài phạm vi.

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---:|---|
| s01f31 | p1 | Car | 0,9708 | Khớp box v1 ID 126; kích thước và vị trí gần như trùng. |
| s01f31 | p2 | Car | 0,9267 | Khớp box v1 ID 127; kích thước và vị trí gần như trùng. |
| s01f31 | p4 | Car | 0,9156 | Khớp box v1 ID 129; kích thước và vị trí gần như trùng. |

## 3 box tôi chưa tin

| Frame | box_id | Class | pp_score | Vì sao chưa tin |
|---|---|---|---:|---|
| s01f31 | p3 | Car | 0,9188 | 44,3 m; không có đối chiếu v1 trong phạm vi kiểm tra 30 m. |
| s01f31 | p5 | Car | 0,8149 | 37,9 m; không có đối chiếu v1 trong phạm vi kiểm tra 30 m. |
| s01f31 | p7 | Car | 0,7015 | 43,9 m; ngoài phạm vi nhãn kiểm tra và chưa có đối chiếu trực quan. |

Tôi tin model ở Car trong khoảng gần có box v1 đối chiếu, vì ba dự đoán gần như trùng tâm, kích thước và yaw với snapshot Day 24 v1. Các nhận định về box ngoài 30 m vẫn cần dữ liệu/ảnh gốc để xác minh.
