# Báo cáo cá nhân · Ninh Hải Nam · P4 · Day 25

## Phần việc tôi làm

- Rút và khóa mẫu QC 60 box bằng seed `NUOCFTRAIK`; kiểm tra `lot_sha256` của sáu snapshot gốc với bàn giao P2.
- Điều phối người chấm và ghép kết quả vào `ket-qua/qc.csv`: 20 mẫu lo1/lo2 từ P1, 22 mẫu lo3/lo4 từ P2, 9 mẫu lo5 từ P1 và 9 mẫu lo6 do tôi QC. Tôi giữ nguyên reviewer, nguồn bằng chứng và giới hạn từng dòng.
- Mở 5 box CVAT audit ở lo6 (3 box gốc, 2 box thử sau sửa). Ba box gốc xác nhận đáy cao; hai box sau phép hạ `dz=-0.44 m` không còn trỏ đúng vật thể. Vì vậy tôi bác phép sửa hàng loạt, giữ pre-label gốc và ghi rõ `fix_log.csv` không có phép sửa được chấp nhận.
- Cập nhật `ket-qua/decision.md` và `ket-qua/diagnosis.json`. Hồ sơ QC đủ 60/60; checkpoint `lock` hiện báo sai định dạng MSSV trong validator của lớp (validator chỉ nhận số, roster thật là `2A...`). Tôi đã báo lỗi trong phòng lab và không sửa validator để né kiểm tra.

## Tự đối chiếu theo phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame đo mốc đối chiếu | Tôi đã chạy PointPillars cho `s01f31`, tạo task CVAT 29/job 30 và cập nhật theo snapshot v1 qua API. Phép đối chiếu cho 3 giữ, 5 xóa, chi phí 1,5 so với vẽ mới 3. | `ket-qua/prelabel_report.md` và CSV export CVAT `local/t1_final_cvat.csv`; `checks.py` gắn 2 cờ E7. | Cần dữ liệu `.bin` gốc và ảnh/calib nếu muốn xác minh độc lập các box ngoài phạm vi nhãn v1; kết quả hiện tại dùng intensity khôi phục xấp xỉ từ PCD. |
| Lô của tôi ở vòng 1 · lo6 | Rework pre-label gốc; chưa có sửa nào được chấp nhận. | Batch báo L-Z: ground gap trung vị Car +0.518 m (n=117), Cyclist +0.555 m (n=56), Pedestrian +0.873 m (n=5). Ba box gốc tôi mở đều có đáy cao rõ. | Tìm phép sửa theo từng box/nhóm có cùng độ lệch, xác minh lại trên box khác trước khi xuất bản sửa. |
| Lô của tôi ở vòng 2 · lo5 | QC mẫu gợi ý Release cho box Car/Cyclist, nhưng tôi giữ Hold do batch flag thuộc Pedestrian chưa được lấy mẫu. | P1 soi 9 box LiDAR top/side: 7 OK, 1 E6 nhẹ, 1 E6 chính; không camera/CVAT. Cả 9 box là Car/Cyclist, không có Pedestrian. | Lấy mẫu Pedestrian, kiểm tra đáy box với mặt đất và ảnh camera rồi mới chốt L-Z. |
| Lô của tôi ở vòng 3 · lo3/lo4 | Không áp dụng sửa hàng loạt; quyết định hiện tại là Rework theo QC và bằng chứng kích thước. | P2 xác nhận lo3 có E6 nặng 5/10; lo4 có E3 ở 9/12 Car và E6 nặng 3/12. Batch không bật cờ lo3/lo4; báo cáo kích thước ghi lo4 Car 0/135 trong Bảng 4.3. | Làm rõ phép đo L-SIZE lo4 và điều tra nguyên nhân box ma lo3 trước khi sửa, rồi QC lại. |
| Một cảnh báo script mà tôi cho là nhầm | `L-NONE` cho lo4 có thể là âm tính giả đối với kích thước Car. | Báo cáo kích thước ghi 0/135 Car trong Bảng 4.3; P2 thấy E3 ở 9/12 mẫu Car, trong khi batch report sau cùng không bật L-SIZE. | Đối chiếu ngưỡng batch rule với Bảng 4.3 và rà cách tính ba cạnh trước khi sửa rule. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Không giữ phép hạ z đồng loạt ở lo6; hoàn tác bản thử. | Hai box kiểm tra sau sửa `dz=-0.44 m` (Car pp107 và Cyclist pp864) không còn chứa đúng vật thể dù ground gap trung vị cải thiện. | Chỉnh lẻ theo vật thể thật và kiểm tra box trong CVAT trước/sau trên các frame khác. |

Sau khi đối chiếu, tôi không còn xem việc giảm ground gap trung vị là đủ để giữ một phép sửa. Vị trí và vật thể trong từng box phải vẫn đúng sau sửa.

## Exit ticket

1. **Lỗi cả lô và lỗi một box:** lỗi một box chỉ ảnh hưởng một nhãn; lỗi cả lô lặp cùng hướng trên nhiều box. Ví dụ lo6 là `L-Z`: ground gap trung vị Car +0.518 m (n=117), Cyclist +0.555 m (n=56), Pedestrian +0.873 m (n=5), trong khi các lô đối chiếu thấp hơn rõ rệt.

2. **Giữ hay hoàn tác phép sửa:** lo6 thử `dz=-0.44 m` làm ground gap Car giảm +0.518→+0.078 m và Cyclist +0.555→+0.115 m. Tôi vẫn bác phép sửa vì hai box kiểm tra độc lập sau sửa không chứa đúng vật thể. Cần xác minh vị trí trong CVAT trên box khác trước khi giữ.

3. **Chỉ còn 7 box đủ điều kiện QC:** chọn `Hold` và ghi lý do `qc_shortfall` cho lô đó trong `ket-qua/diagnosis.json`; không xem 7 box là đủ mẫu để Release/Rework theo ngưỡng thông thường.
