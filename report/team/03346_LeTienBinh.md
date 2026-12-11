# Báo cáo cá nhân · Lê Tiến Bình (P1) · 2A202603346

## Phần việc

- Tạo task CVAT local cho lo1 (task 47 / job 59) và lo2 (task 48 / job 60), đẩy pre-label gốc.
- Giữ `audit_log.csv` (5/40 lượt mở thật, 6 ứng viên lo1/lo2 ghi `opened=N`) và `fix_log.csv` (trống vì nhóm không giữ phép sửa).
- Đo bổ sung lo1 L-XY (vectơ lệch Cyclist 6/6 frame, dịch thử dx −0,17 dy +0,25) và lo2 Car lệch −x. Báo số cho P2.
- Viết `model_defect_report.md` và 3 phiếu lỗi: TK-1 lo6 L-Z, TK-2 lo4 L-SIZE, TK-3 lo1 L-XY.
- Duyệt thay P3 bản kế hoạch T2. QC 29 box lo1, lo2, lo5 (agent soi hình LiDAR theo phép mentor, không xem camera). Gom báo cáo nhóm và slide.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu (s01f31, P4 đo) | Pre-label sinh thừa box: 5/8 box phải xóa | Cost giữ 3 / xóa 5 = 1,5; checks.py 2 cờ E7 | Rà độc lập thay vì chỉ so với v1; cần .bin và ảnh để kiểm box bị xóa |
| Lô của tôi ở vòng 1 (lo1, lo2) | lo1 L-XY; lo2 nghi L-XY | lo1 Cyclist lệch (−0,175; +0,23) m ở 6/6 frame; lo2 Car (−0,46; −0,06) m | Mở 3 box lo1 trong CVAT để xác nhận trước khi dịch |
| Lô của tôi ở vòng 2 (lo6) | L-Z mọi class | Đáy Car +0,52 m so mặt đất; P4 mở 3 box thấy nổi rõ | Thử dz riêng từng class |
| Lô của tôi ở vòng 3 (lo5) | Không lỗi cả lô | gap Car 0,143 m nằm trong dải lô khác; QC 0 E2 | Xem ảnh camera 2 box lo5 |
| Một cảnh báo của script mà tôi cho là nhầm | lo5 L-Z | Chênh 0,143 so 0,05–0,09 m lô khác, không rõ hơn hẳn | Kiểm mặt đất dốc ở frame có cờ |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo1 s01f59/p8 Car | Nhìn qua ôm xe, nhưng mép gần lệch ~0,3–0,4 m về −y, cùng hướng L-XY của lô | Đo lại sau khi dịch cả lô |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: tôi vẫn phân vân lo2. Số đo nói Car lệch 0,46 m, nhưng nhìn 9 box QC thì 7 box ôm xe tốt. Có thể phép đo trọng tâm bị kéo vì LiDAR chỉ thấy một mặt xe.

## Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào?** Lỗi cả lô lặp cùng hướng, cùng độ lớn trên cả một class và lệch rõ so với các lô khác của cùng model. Lỗi một box chỉ là sai số rải rác mà lô nào cũng có. Ví dụ `L-Z` ở lo6: trung vị đáy box − mặt đất của Car là +0,518 m (n=117), trong khi Car ở lo1–lo5 chỉ 0,05–0,14 m. Người khác có thể xác minh bằng `batch_report.json`, trường `median_ground_gap`.
2. **Sau một phép sửa, bằng chứng nào cho giữ hay hoàn tác?** Thử dz −0,44 ở lo6: trung vị khe đáy Car đi từ +0,518 m về +0,078 m, nhìn số thì đạt. Nhưng mở 2 box khác chưa dùng để chọn tham số (pp107, pp864) ở vòng 3 thì box sau sửa không còn chứa vật. Phép sửa làm hỏng box nên hoàn tác. Số trước/sau chỉ là điều kiện cần. Phải xác minh trên box khác thì mới giữ.
3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC?** Xem hết 7 box, chọn **Hold** và giữ Hold đến lúc nộp. Ghi lý do vào trường `qc_shortfall` của lô đó trong `diagnosis.json`, ví dụ "Còn 7 box trong bán kính 50 m sau sửa".
