# Kế hoạch kiểm định · Nước F Trái K

Giả thuyết dựa trên số lượng box theo class và các dấu hiệu nêu trong đề.

## 1. Giả thuyết

- **H1 · L-Z.** Ít nhất một trong sáu lô có đáy box Car lệch mặt đất cùng chiều. Bác bỏ nếu mọi lô đủ mẫu đều có độ lệch trung vị trong ngưỡng 0,30 m hoặc không đạt điều kiện so sánh ở bảng dưới.
- **H2 · L-SIZE.** Ít nhất một lô có một kích thước Car lệch khỏi phân bố của nhóm lô. Bác bỏ nếu các lô đủ mẫu đều không vượt ngưỡng 15%, hoặc dấu hiệu sai kích thước không được Bảng 4.3 hỗ trợ.
- **H3 · L-XY.** Ít nhất một lô có tâm box Car dịch nhất quán theo một hướng. Bác bỏ nếu vectơ lệch trung vị của các lô đủ mẫu dài tối đa 0,30 m, hoặc chênh với vectơ đối chiếu tối đa 0,30 m khi có đủ lô so sánh.
- **H4 · L-YAW.** Ít nhất một lô có nhiều Cyclist ngược hướng so với Car gần nhất. Bác bỏ dấu hiệu bằng script nếu tỉ lệ ở mọi lô đủ mẫu dưới 60% hoặc thấp hơn ngưỡng chênh lệch với các lô đối chiếu. Đối chiếu ít nhất hai ảnh camera ở các frame có cờ trước khi xác nhận hướng sai.

## 2. Thống kê sẽ tính

Chỉ tính trong bán kính ngang 50 m. Mỗi class cần ít nhất 5 box có phép đo tương ứng để phát cờ. Khi có ít nhất 3 lô đối chiếu đủ mẫu, lấy trung vị giữa các lô, mỗi lô có trọng số bằng nhau.

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
| --- | --- | --- | --- |
| Trung vị đáy hộp trừ mặt đất quanh hộp | Tất cả class | Mặt đất LiDAR, lô đối chiếu hoặc đáy chuẩn VF | Độ lệch tuyệt đối trên 0,30 m và khác lô đối chiếu trên 0,25 m. Nếu thiếu lô đối chiếu, đáy hộp phải lệch chuẩn VF cùng chiều trên 0,25 m. |
| Trung vị ba cạnh và tỉ lệ box nằm trong Bảng 4.3 | Tất cả class | Bảng 4.3 và cùng class ở lô đối chiếu | Có cạnh trung vị lệch trên 15% so với lô đối chiếu và có cạnh trung vị ngoài bảng hoặc tỉ lệ trong bảng không quá 50%. Nếu thiếu lô đối chiếu, dùng đồng thời hai dấu hiệu từ bảng. |
| Trung vị vectơ từ tâm box tới trọng tâm điểm LiDAR | Tất cả class | Cùng class ở lô đối chiếu | Chỉ đo hộp có ít nhất 5 điểm. Vectơ ngang trung vị dài trên 0,30 m và, nếu đủ lô đối chiếu, cách vectơ trung vị đối chiếu trên 0,30 m. |
| Tỉ lệ cặp lệch yaw trên 135° | Cyclist | Car gần nhất trong 8 m, cùng frame | Tỉ lệ ít nhất 60%. Nếu đủ lô đối chiếu, tỉ lệ cao hơn ít nhất 30 điểm phần trăm. |
| Tỉ lệ box có cờ E2, E3, E6, E7 | Tất cả class | Số box của class và tỉ lệ cùng class giữa các lô | Dùng để chọn box cần mở và ghi nhận sai số lẻ. |

## 3. Ngân sách 40 lần mở box

T1 tạm tính 0 theo nhật ký hiện có. Nếu nhóm đã mở box của sáu lô trong T1, ghi ngay vào nhật ký và trừ số lượt đó từ dự phòng trước khi mở thêm.

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 2 | 7 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

Vòng 2 chọn tối đa 3 box có dấu hiệu rõ nhất của mã nghi ngờ, ưu tiên cùng class ở các frame khác nhau. Lô không có cờ lấy 1 box đủ điều kiện bằng seed `NUOCFTRAIK-lo<n>` trên danh sách sắp theo frame và box ID. Vòng 3 mở ít nhất 2 box khác của mỗi lô đã sửa. Bình theo dõi lượt dự phòng và ghi lý do dùng hoặc chuyển lượt. Mỗi lần mở ghi `opened=Y`.

## 4. Khi nào dừng, khi nào kết luận

- Xác nhận lỗi lặp khi có số đo đủ mẫu và ít nhất hai box ở các frame khác nhau cùng cho thấy dấu hiệu đó. Dùng view bên với L-Z, footprint và điểm LiDAR với L-SIZE/L-XY, ảnh camera với L-YAW.
- Dừng khi bằng chứng giữa các box đồng nhất, hết 3 box kiểm tra cùng giả thuyết hoặc hết ngân sách. Mẫu ít hay dấu hiệu trái chiều là lý do giữ Hold để kiểm tra thêm.
- Nếu không có dấu hiệu lặp sau khi xem các box đã chọn, ghi các lỗi lẻ vào phiếu. Khi sửa, so lại chỉ số trước và sau rồi xác minh trên hai box khác của lô. Hoàn tác nếu số đo và kiểm tra CVAT cho thấy phép sửa làm lô xấu đi.

## 5. Thay đổi sau khóa

- 15:34 ngày 11/12 · Bình (P1) duyệt thay Huyền (P3) vì máy Huyền gặp sự cố. Giữ nguyên ngưỡng và ngân sách của bản `a920453`. Bản chốt được đưa lên sau mốc 15:00.
