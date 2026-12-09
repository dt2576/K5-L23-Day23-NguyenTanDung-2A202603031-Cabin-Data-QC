# Nhóm Day 23 · Cabin Data QC

- Tên nhóm: Nhóm 1
- Level/lớp: K5-L2/L3
- URL fork public: https://github.com/dt2576/K5-L23-Day23-NguyenTanDung-2A202603031-Cabin-Data-QC

| MSSV | Họ và tên | Phần việc | Người kiểm chéo |
| --- | --- | --- | --- |
| 2A202603031 | Nguyễn Tấn Dũng | Trưởng nhóm; TODO-5; Facial Landmark nâng cao; Human Review 8 cờ; bổ sung 3 cờ OMS cao; tích hợp và tổng hợp báo cáo | Quang kiểm chéo Landmark |
| 2A202603146 | Ngô Thị Minh Quang | TODO-1/2; hồ sơ, phiếu đồng ý, chia tập; xác nhận 24 cờ hồ sơ; kiểm chéo 8 cờ landmark; gộp 55 issue | Hùng kiểm chéo hồ sơ |
| 2A202603176 | Bùi Kim Trại | TODO-3/4; sự kiện DMS và EAR; xác nhận 11 cờ DMS | Dũng kiểm chéo DMS |
| 2A202603143 | Hoàng Thu Hương | TODO-6; mặt nạ dây an toàn; xác nhận 5 cờ OMS | Trại kiểm chéo dây an toàn |
| 2A202603147 | Nguyễn Trọng Hùng | TODO-7; Pose 17 điểm; xác nhận 4 cờ OMS; prompt AI | Hương kiểm chéo Pose/OMS |

## Phân công tổng hợp

| Việc | Người phụ trách | Bằng chứng |
| --- | --- | --- |
| Setup và tích hợp script | Dũng | src/kiem_cabin.py; lịch sử PR; unit tests |
| Kiểm tra hồ sơ | Quang | ket-qua/issue_quang.csv |
| Kiểm tra sự kiện DMS và EAR | Trại | ket-qua/issue_trai.csv |
| Kiểm tra Facial Landmark | Dũng | ket-qua/issue_dung.csv |
| Kiểm tra mặt nạ dây an toàn | Hương | ket-qua/issue_huong.csv |
| Kiểm tra Pose và quy tắc AI | Hùng | ket-qua/issue_hung.csv; ket-qua/prompt_ai.md |
| Bổ sung OMS mức cao | Dũng | ket-qua/issue_leader.csv |
| Gộp và soát issue list | Quang, Dũng | ket-qua/issue_list.csv; src/gop_issue.py |
| Tổng hợp Ô 4 và quyết định lô | Dũng | report/team/group_report.md |
| Soát fork và hồ sơ nộp | Dũng | SUBMISSION.md; báo cáo cá nhân |

## Kết quả tích hợp

- Hoàn thành 7/7 TODO bắt buộc.
- Hoàn thành nhóm quy tắc nâng cao vị trí Facial Landmark.
- 29/29 unit test tích hợp đạt.
- CAB-L01: Precision bắt buộc 92,9%; Recall 100%; điểm script 40/40.
- CAB-B01: 57 cờ tự động.
- Human Review: 55 issue riêng biệt.
- Đủ toàn bộ cờ OMS mức cao.
- Không chỉnh sửa dữ liệu đầu vào.
- Mỗi thành viên tự nộp Ô 5 qua LMS.
