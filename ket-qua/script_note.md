# Ghi chú script · Nước F Trái K

## Quy tắc và ngưỡng đề xuất cho kế hoạch kiểm định

Script đo theo từng class trong bán kính ngang 50 m. Báo cáo JSON ghi số box đủ điều kiện, trung vị của lô và trung vị từ các lô đối chiếu, mỗi lô có trọng số bằng nhau. Một class cần ít nhất 5 box có phép đo tương ứng để phát cờ. Script dùng trung vị đối chiếu để đặt ngưỡng khi có ít nhất 3 lô đủ mẫu.

| Mã | Phép đo và điều kiện phát cờ |
| --- | --- |
| L-Z | Trung vị đáy hộp trừ mặt đất LiDAR quanh hộp lệch quá 0,30 m. Nếu đủ lô đối chiếu, độ lệch này phải khác trung vị của các lô đó hơn 0,25 m. Nếu thiếu lô đối chiếu, đáy hộp phải lệch chuẩn VF cùng chiều hơn 0,25 m. |
| L-SIZE | Trung vị ít nhất một cạnh lệch hơn 15% so với các lô đối chiếu và trung vị có cạnh ngoài Bảng 4.3 hoặc không quá 50% box nằm trọn trong bảng. Nếu thiếu lô đối chiếu, cần cả trung vị ngoài bảng và không quá 50% box nằm trọn trong bảng. |
| L-XY | Khoảng cách từ tâm hộp tới trọng tâm điểm LiDAR được đo khi hộp có ít nhất 5 điểm. Trung vị vectơ lệch ngang dài hơn 0,30 m, đồng thời cách vectơ trung vị đối chiếu hơn 0,30 m nếu đủ lô đối chiếu. Báo cáo cũng ghi thành phần Z và trung vị khoảng cách ngang của từng hộp. |
| L-YAW | So Cyclist với Car gần nhất cùng frame trong 8 m. Cần ít nhất 60% cặp lệch hơn 135° và, nếu đủ lô đối chiếu, cao hơn trung vị đối chiếu ít nhất 30 điểm phần trăm. |

`flags.csv` ghi từng dấu hiệu E2, E3, E6, E7. JSON ghi số box có cờ và tỉ lệ trên tổng số box của class, kèm số box đủ điểm hoặc đủ mẫu mặt đất. E3 ở cấp box dùng dải nới 15% của starter, còn tỉ lệ nằm trong Bảng 4.3 dùng dải gốc.

## Cảnh báo cần xác minh

Kiểm thử trên sáu lô giả lập cho bốn cờ đúng loại ở bốn lô lỗi, hai lô còn lại không có cờ. Khi dùng bản đã sửa, cả sáu lô hết cờ.

Ở lượt chạy T3, cờ L-XY của Pedestrian lo1 dựa trên 7 box có đủ điểm, nên cần xem footprint trước khi kết luận. Car lo4 có 0/135 box nằm trọn trong Bảng 4.3. Ba cạnh trung vị là 3,540 × 1,486 × 1,274 m, thấp hơn lô đối chiếu lần lượt khoảng 12,3%, 14,4% và 14,8%. Quy tắc L-SIZE không phát cờ vì chưa vượt ngưỡng 15%. Dùng lượt mở box theo kế hoạch để xác minh dấu hiệu này.

Cần đối chiếu trên CVAT trước khi ghi nhận cảnh báo nhầm hoặc bỏ sót của từng lô. Mép dốc, vỉa hè hoặc vòng điểm quá thưa làm phép đo mặt đất yếu. Điểm chỉ hiện ở một mặt xe có thể kéo lệch trọng tâm LiDAR. Cyclist và Car có thể đi ngược chiều thật. Đổi hướng Cyclist chỉ sau khi kiểm tra ảnh camera ít nhất hai lần theo hướng dẫn T3.

Script chưa đo được thiếu box, sai class và đánh dấu che khuất. Cờ E6 chỉ cho biết hộp ít điểm, có thể do vật ở xa hoặc bị che. Xác minh các trường hợp này bằng lượt mở đã phân bổ trong kế hoạch. Sau khi thử sửa, chạy lại cùng script với `--fixed` và mở ít nhất hai box khác của lô đã sửa để kiểm tra.
