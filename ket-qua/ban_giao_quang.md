# Bàn giao phần Quang để nộp bài

Ngô Thị Minh Quang · 2A202603146 · Nhóm 1.

## Đã hoàn thành trên nhánh Quang

- TODO-1/2, sửa GPS không có tọa độ (CAB-L01-032); GPS có tọa độ thật vẫn được phát hiện.
- 24 issue hồ sơ và bảng đối chiếu độc lập khớp 24/24. Hùng đã xác nhận kiểm chéo tại mục 4 báo cáo cá nhân của Hùng.
- Kiểm chéo 8 issue landmark của Dũng: 7 lỗi thật và 1 cờ nhầm theo mẫu; chi tiết tại `ket-qua/kiem_cheo_landmark_quang.csv`.
- Gộp 6 nguồn thành 55 issue; đủ mẫu hồ sơ/DMS/OMS và 12/12 OMS cao, mã gộp thoát 0. Giữ mã I-001…I-055 để Ô 4 tham chiếu.
- Báo cáo cá nhân đã viết lại theo kết quả cuối, bỏ các mục chờ cũ không còn đúng.
- 29/29 kiểm thử đạt. CAB-L01: 40 cờ, precision bắt buộc 92,9%, recall 100%. CAB-B01: 57 cờ. Không thay đầu vào.

## Tái tạo

```powershell
python -X utf8 -m unittest discover -s tests -v
python -X utf8 src/kiem_cabin.py luyen/CAB-L01 --out ket-qua/report_CAB-L01.csv
python -X utf8 src/cham_report.py ket-qua/report_CAB-L01.csv luyen/dap_an_CAB-L01.csv
python -X utf8 src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv
python -X utf8 src/doi_chieu_hoso_quang.py
python -X utf8 src/gop_issue.py ket-qua/issue_quang.csv ket-qua/issue_trai.csv ket-qua/issue_dung.csv ket-qua/issue_huong.csv ket-qua/issue_hung.csv ket-qua/issue_leader.csv --report ket-qua/report_CAB-B01.csv --out ket-qua/issue_list.csv
```

## Còn cần trước khi nộp

1. Dũng tích hợp commit mới nhất của Quang vào nhánh/commit nhóm chọn nộp; chạy lại report từ chính commit đó. Bản tag `day23-submission` trước sửa GPS không tự cập nhật theo nhánh Quang.
2. Quang điền điểm 1–3 và bằng chứng thực tế cho Ô 5, đủ sáu nhóm từ Day16 đến Day23. Tệp riêng: `local/tu_cham_2A202603146.csv`, không đưa lên Git.
3. Quang tự tải Ô 5 và nộp URL fork public qua LMS bằng tài khoản cá nhân, theo hạn Coach công bố. Chưa nộp LMS.
4. TEAM.md đang ghi lớp K5-L2/L3; nhóm cần chốt đúng Level và kiểm tên fork theo hướng dẫn SUBMISSION.md. Không tự đoán lớp hoặc đổi tên repo.

URL fork: https://github.com/dt2576/K5-L23-Day23-NguyenTanDung-2A202603031-Cabin-Data-QC
