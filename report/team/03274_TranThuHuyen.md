# Báo cáo cá nhân · Trần Thu Huyền (P3) · 2A202603274


## Phần việc

- Vai P3 theo [TEAM.md](../../TEAM.md): đo mốc T1, `prelabel_report.md`, chốt `audit_plan.md` cùng nhóm, giữ task CVAT gốc lo5.
- Máy gặp sự cố từ đầu buổi nên không tham gia trực tiếp các chặng T2–T6:
  - `audit_plan.md` do P1 duyệt thay lúc 15:34, ghi ở mục 5 của tệp.
  - T1 do P4 làm thay trên frame Day 24 s01f31: giữ 3 box, xóa 5 box, công sửa 1,5.
  - QC 9 box lo5 do P1 làm thay.

## Phiếu cá nhân


| Phần | Kết luận | Dấu hiệu | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | s01f31 (P4 đo thay): 5/8 box pre-label phải xóa | Cost giữ 3 / xóa 5 = 1,5; checks.py 2 cờ E7 | Rà độc lập thay vì chỉ so với v1 |
| Lô ở vòng 1 (lo5) | Hold: cờ L-Z ở Pedestrian chưa kiểm được | QC 9 mẫu đều Car/Cyclist, 7 OK, 0 E2 | Mở box Pedestrian lo5 để xác nhận |
| Lô ở vòng 2 (lo3, lo4) | lo3 Rework (E6 lặp), lo4 Rework (nghi L-SIZE) | lo3 QC nặng 5/10; lo4 Car nhỏ 12–15%, 0/135 trong Bảng 4.3 | Thử co giãn Car lo4 rồi mở 2 box kiểm |
| Lô ở vòng 3 (lo1, lo2) | Hold cả hai | lo1 Cyclist lệch (−0,175; +0,23) m; lo2 Car lệch −0,46 m nhưng QC 7/9 OK | Mở box xác nhận trước khi dịch |
| Một cảnh báo của script cho là nhầm | lo5 L-Z Car | gap 0,143 m sát dải lô khác 0,05–0,09 m | Kiểm mặt đất dốc |
| Một box định giữ nguyên nhưng phải sửa | Không có (P3 không soi box) | — | — |

Một điều còn phân vân: P3 không tham gia được nên chưa tự đối chiếu với đáp án T7.

## Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào?** Lỗi cả lô lặp cùng hướng, cùng cỡ trên cả một class và lệch rõ so với các lô khác của cùng model. Lỗi một box chỉ xuất hiện rải rác, lô nào cũng có. Ví dụ `L-SIZE` ở lo4: Car có kích thước trung vị 3,54 × 1,49 × 1,27 m, nhỏ hơn 12–15% so với các lô khác (dài 3,99–4,12 m), và 0/135 box nằm trong Bảng 4.3. Có thể xác minh trong `batch_report.json`, trường `median_size` và `within_size_fraction`.

2. **Bằng chứng nào cho giữ hay hoàn tác một phép sửa?** Cần cả chỉ số cả lô trước và sau sửa, lẫn kiểm tra trên box không dùng để chọn tham số. Ở lo6, dz −0,44 kéo trung vị khe đáy Car từ +0,518 m về +0,078 m. Nhưng 2 box mở ở vòng 3 sau sửa không còn chứa vật, nên nhóm hoàn tác.

3. **Lô sau sửa chỉ còn 7 box đủ điều kiện QC?** Xem hết 7 box, chọn **Hold** và giữ đến lúc nộp. Ghi lý do vào trường `qc_shortfall` của lô đó trong `diagnosis.json`, ví dụ "Còn 7 box trong bán kính 50 m sau sửa".
