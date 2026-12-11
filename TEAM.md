# TEAM · Day 25

- Nhóm: Nước F Trái K
- Lớp: L2
- Mã nhóm dùng đặt tên task CVAT: `NUOCFTRAIK`

## Thành viên

Dùng mã vai P1–P4 trong các nhật ký. Do validator của lớp hiện chỉ nhận MSSV dạng số, cột MSSV ghi 5 số cuối; MSSV đầy đủ được giữ cạnh tên mỗi người. Mỗi người tự viết báo cáo cá nhân trong `report/team/` với cùng mã 5 số cuối ở đầu tên file.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 03346 | Lê Tiến Bình (MSSV đầy đủ 2A202603346) | P1 | Giữ `audit_log.csv`, `fix_log.csv` và theo dõi ngân sách 40 lượt soi. Tổng hợp báo cáo lỗi model và ít nhất 3 phiếu lỗi. |
| 03234 | Chu Tuấn Ngọc (MSSV đầy đủ 2A202603234) | P2 | Viết `batch_checks.py`, chạy báo cáo trước và sau sửa, ghi `script_note.md`. Chạy phép sửa theo bằng chứng nhóm thu được. |
| 03274 | Trần Thu Huyền (MSSV đầy đủ 2A202603274) | P3 | Phụ trách đo mốc T1 và `prelabel_report.md`. Chốt `audit_plan.md` cùng nhóm, thống nhất mã lỗi và cách ghi bằng chứng. |
| 03276 | Ninh Hải Nam (MSSV đầy đủ 2A202603276) | P4 | Rút mẫu và điều phối QC, gom `qc.csv`. Chủ trì chốt từng lô trong `decision.md` và `diagnosis.json`. |

## Máy giữ task CVAT

Phân công đặt task gốc theo người đọc lô ở vòng 1. Máy Ngọc giữ đủ sáu lô dữ liệu để chạy script và rút mẫu QC. Mỗi lô chỉ có một task gốc. Đến vòng sau, người nhận lô chuyển sang máy đang giữ task.

| Máy | Task gốc |
| --- | --- |
| Bình (P1) | lo1, lo2 |
| Ngọc (P2) | lo3, lo4 |
| Huyền (P3) | lo5 |
| Nam (P4) | lo6 |

## Luân chuyển T4

| Vòng | Bình (P1) | Ngọc (P2) | Huyền (P3) | Nam (P4) |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

## Phản biện và nộp bài

Bình gom báo cáo nhóm và slide. Ngọc cung cấp số liệu trước và sau sửa. Huyền chuẩn bị phần trình bày. Nam đối chiếu số liệu QC với quyết định cuối. Mỗi người gửi một quyết định đã đổi sau khi mở box để đưa vào slide 4.
