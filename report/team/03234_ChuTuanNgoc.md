# Báo cáo cá nhân Day 25 · Chu Tuấn Ngọc

**MSSV** 2A202603234  
**Nhóm** NUOCFTRAIK  
**Vai trò** P2 · Batch audit, kiểm tra bản thử và QC lo3/lo4

## Phần việc thực hiện

- Xây dựng `src/batch_checks.py` để kiểm tra sáu lô theo từng class. Script đo độ lệch đáy box so với mặt đất LiDAR, kích thước, độ lệch tâm ngang và hướng yaw. Tôi chạy kiểm thử, ghi ngưỡng và giới hạn trong [script_note.md](../../ket-qua/script_note.md), rồi xuất [batch_report.json](../../ket-qua/batch_report.json) và [flags.csv](../../ket-qua/flags.csv).
- Chạy thử hiệu chỉnh trên bản sao và đối chiếu kết quả thống kê với phản hồi kiểm tra box từ nhóm. Nhóm giữ pre-label gốc cho cả sáu lô. Tôi chạy lại audit trên bộ đã chốt và bàn giao [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json) tại commit `9273cd1`.
- Kiểm tra pre-label lo3 và lo4 trên CVAT local, lần lượt ở Job 6 và Job 7. Tôi ghi nhận box nhận nhầm bụi cây hoặc vật khác, xe bị bọc thiếu chiều dài và một số box có đáy cao hơn mặt đất. Ở lo4, tôi bổ sung một Truck bị sót tại `s05f09` và một xe tại `s04f27` trên bản CVAT local.
- Bàn giao 22 mẫu QC của bộ pre-label gốc cho Nam ở tin #63 trong phòng `lab25`. Trong 10 mẫu lo3 có 5 E6, 3 E3 và 2 OK. Trong 12 mẫu lo4 có 3 E6 và 9 E3. Tổng cộng có 8 E6 mức `nang`, 10 E3 mức `nhe`, 2 E3 mức `chinh` và 2 OK. Hai mẫu OK là Car `pp_id=792` và `pp_id=520` tại `s04f59`. Hai box còn trong CVAT có tọa độ, kích thước và yaw trùng bản gốc.

## Phiếu tự đối chiếu

| Phần | Kết luận của tôi | Bằng chứng | Bước kiểm tra tiếp |
| --- | --- | --- | --- |
| T1 · Mốc đối chiếu | Nam phụ trách phép đo T1 của nhóm. | Nam báo ở tin #84 rằng frame Day 24 `s01f31` có 8 box pre-label, giữ 3 và xóa 5 khi đối chiếu với v1. Cost trên box giữ là 1,5. | Khi diễn giải kết quả, ghi rõ đây là phép đối chiếu với v1 và dữ liệu đầu vào dùng intensity xấp xỉ. |
| T4 · Vòng 1 · Xác định nghi vấn | Lo3 không có cờ cả lô trong batch. Lo4 cần kiểm tra thêm kích thước Car. | Car lo4 có kích thước trung vị 3,540 × 1,486 × 1,274 m và 0/135 box nằm trọn trong Bảng 4.3. Batch vẫn báo `L-NONE` do mức lệch theo từng cạnh so với lô đối chiếu chưa vượt 15%. | Kiểm tra từng box và ghi rõ class, frame, mã box. |
| T4 · Vòng 2 · Thử và đối chiếu | Các lỗi ở lo3/lo4 cần được xử lý theo từng box. | Trên lo4, tôi thấy nhiều box Car hụt phần mui hoặc đuôi, một số box lơ lửng và có xe bị sót. Tôi sửa các box đã xem và thêm Truck bị sót tại `s05f09`. | Kiểm tra box còn ôm đúng xe cả trên LiDAR và hình chiếu camera sau khi sửa. |
| T4 · Vòng 3 · Rà lại | Tôi dùng bản gốc nhóm đã chốt để báo cáo audit và đối chiếu mẫu QC. | Hai job local đã sửa riêng. Có 17 trong 22 box thuộc bộ mẫu gốc đã bị xóa khỏi hai job sửa. | Tra theo frame và `pp_id` của bản gốc. Nếu nhóm đổi bản cuối thì rút lại mẫu trên bản đó. |
| Một cảnh báo cần xác minh | Tôi xem `L-XY` ở Pedestrian lo1 là cảnh báo cần kiểm tra thêm. | Cờ dựa trên 7 box đủ điểm LiDAR. Điểm tập trung ở một mặt của vật có thể kéo lệch trọng tâm dùng để đo. | Xem điểm LiDAR và hình chiếu của vài box ở các frame khác nhau trước khi dịch cả class. |
| Một box cần sửa sau khi xem kỹ | Car ID hiển thị 85 ở Job 7 cần chỉnh chiều dài và độ cao đáy. | Theo ước lượng trên giao diện, box hụt khoảng 10 px dọc thân xe và đáy cao hơn mặt đường khoảng 5–7 px. Tôi đã sửa trong CVAT. | Rà lại trên góc nhìn ngang và ô camera. Các ước lượng pixel chỉ mô tả hình chiếu trên màn hình. |

Sau khi đối chiếu, tôi sẽ kiểm tra kích thước theo từng class ngay cả khi script báo `L-NONE`. Với Car lo4, Bảng 4.3 và các trường hợp hụt thân xe trên CVAT cho thấy có lỗi cần xử lý dù lô chưa vượt ngưỡng phát cờ tự động.

## Exit ticket

### 1. Lỗi cả lô của lô khác lỗi một box thế nào?

Lỗi cả lô là sai lệch có cùng xu hướng trên nhiều box của một class. Ví dụ, lo6 có cờ `L-Z`: trung vị độ cao đáy box Car so với mặt đất LiDAR là **+0,518 m trên 117 box đủ phép đo**, vượt ngưỡng **0,30 m**. Có thể kiểm tra số này ở mục Car của lo6 trong báo cáo batch. Lỗi một box áp cho từng đối tượng, chẳng hạn Cyclist `pp_id=195` tại `s01f33` của lo3 là `E6` vì pre-label nhận nhầm vật khác.

### 2. Bằng chứng nào cho tôi giữ hay hoàn tác một phép sửa?

Trong bản thử lo6, hạ box Car theo trục Z **0,44 m** làm trung vị khoảng cách từ đáy box đến mặt đất giảm từ **+0,518 m xuống +0,078 m**. Sau đó P4 kiểm tra hai box khác là `pp107` và `pp864` để xem đáy box có sát mặt đường và điểm LiDAR của vật có còn nằm trong box không. Hai box thử đã không còn chứa vật sau khi hạ, nên nhóm bác phép sửa và giữ bản gốc. Số đo toàn lô chỉ đủ để giữ phép sửa khi các box kiểm tra độc lập vẫn bọc đúng đối tượng.

### 3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC thì làm gì?

Kiểm tra cả **7 box**, ghi kết quả từng box vào `ket-qua/qc.csv`, chọn **Hold** trong `ket-qua/decision.md` và ghi lý do ở trường `qc_shortfall` của lô trong `ket-qua/diagnosis.json`. Ví dụ, ghi “Còn 7 box trong bán kính ngang 50 m sau sửa”. Bù mẫu từ lô khác nếu dữ liệu cho phép và giữ quyết định Hold cho lô thiếu mẫu đến lúc nộp.
