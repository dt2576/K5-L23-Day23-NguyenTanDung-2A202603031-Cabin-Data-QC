# Báo cáo cá nhân · Day 23

- MSSV: 2A202603146
- Họ và tên: Ngô Thị Minh Quang
- Nhóm: Nhóm 1

## Phần việc và bằng chứng

Hoàn thành TODO-1/2 trong `src/kiem_cabin.py`, bỏ lời gọi checker thiếu phiếu cơ bản. TODO-1 chỉ kiểm phiếu cho real; kiểm mã tồn tại, đúng người, đủ sáu tick, người tham gia tự tick và phiếu chưa rút. TODO-2 kiểm synthetic trong test, rò rỉ cùng người giữa train/test và ma trận clip real theo phụ kiện/ánh sáng. Dữ liệu phát hành ghi `synth`; code hỗ trợ cả `synth` và `synthetic`.

Riêng TODO-1/2 trên CAB-L01: 17 cờ, khớp 9/9 lỗi thuộc phạm vi, không có cờ nhầm; 8 cờ trùng theo grader do nhiều file dùng chung phiếu. Trên CAB-B01 đã đối chiếu 24 issue hồ sơ trong `ket-qua/issue_quang.csv`; bảng rà soát tái tạo tại `ket-qua/doi_chieu_hoso_quang.csv` cho kết quả 24/24 khớp nguồn. Hùng đã xác nhận kiểm chéo 24/24 tại mục 4 của `report/team/2A202603147_NguyenTrongHung.md`; ghi chú issue đã cập nhật theo bằng chứng này.

Ví dụ: C001 thuộc P001 nhưng file cab_2094 ghi P002; C021 đã rút; C026 thiếu tick rut_lai; C045 do nhân viên tick. P002 có dữ liệu ở train và test. Các ô khẩu trang thiếu: dem_ir 7/10, nang_gat 0/10, ham 8/10.

Sửa cờ nhầm CAB-L01-032: `GPS tắt` không chứa tọa độ nên không còn cờ danh tính. Ca CAB-L01-031 chứa `GPS 10.7769,106.7009` vẫn được phát hiện. Quy tắc cơ bản kiểm cặp số sau GPS ngăn cách bằng phẩy hoặc chấm phẩy, vĩ độ trong [-90,90], kinh độ trong [-180,180]; chưa bao phủ mọi cách ghi tọa độ như DMS hoặc không có từ GPS.

## Kiểm chéo landmark của Dũng

Đã đối chiếu 8 issue DUNG-01…08 bằng bảng tọa độ và các ảnh bằng chứng, lưu kết quả tại `ket-qua/kiem_cheo_landmark_quang.csv`. Đồng ý 7 cờ lỗi thật và 1 cờ nhầm:

- DUNG-01: đảo mắt/lông mày theo ảnh; kiểm ảnh f45 và dữ liệu 31/31 frame.
- DUNG-02: Point ID 20 lặp trong 10/10 frame; đối chiếu f205 và bảng điểm.
- DUNG-03: điểm 27 bật đồng thời occluded/outside trong 11/11 frame. Xác nhận xung đột cấu trúc; cần video khi chọn visibility sửa đúng.
- DUNG-04: thiếu nhóm longmayphai trong 61/61 frame; ảnh f50 thấy vùng lông mày nhưng thiếu điểm.
- DUNG-05: viền môi ngoài lệch ở f180; xem ba ảnh f179/180/181 và tâm nhóm điểm.
- DUNG-06: cờ nhầm theo mẫu f122/155/188 khi head=up; cả đoạn có 67/67 nhãn head=up. Giữ nhãn theo bằng chứng lấy mẫu, không khẳng định đã xem từng frame.
- DUNG-07/08: Point ID 11 nhảy khỏi sống mũi ở f90 rồi trở lại f91; cùng nguyên nhân gốc, không coi là hai lỗi gốc độc lập.

## Gộp và soát hồ sơ nộp

Dùng `src/gop_issue.py` gộp sáu nguồn issue: Quang, Trại, Dũng, Hương, Hùng và leader. Bản cuối `ket-qua/issue_list.csv` có 55 cờ riêng biệt theo khóa phần/đối tượng/vị trí/quy tắc; mã I-001…I-055 giữ nguyên. Có mẫu cả hồ sơ/DMS/OMS và đủ 12/12 OMS cao. Công cụ gộp thoát 0; không tự tạo quyết định từ cờ máy. Ghi chú 24 hồ sơ và 8 landmark được cập nhật với bằng chứng kiểm chéo.

Toàn bộ 29 kiểm thử đều đạt. Report tái tạo: CAB-L01 40 cờ, precision bắt buộc 92,9%, recall 100% (26/26), 40/40 điểm script trên lô luyện; CAB-B01 57 cờ. Đây không phải điểm chấm chính thức CAB-B01. Hai report và Ô 4 khớp các số liệu này. Dữ liệu đầu vào giữ nguyên.

## Điều rút ra và giới hạn

Phiếu tồn tại chưa chứng minh file được dùng hợp lệ; phải kiểm đúng người, tick và trạng thái. Synthetic không cần phiếu nhưng không được vào test. Cờ máy vẫn cần xem ngữ cảnh: GPS đơn lẻ không tiết lộ tọa độ; thứ tự dọc landmark có ngoại lệ ngẩng đầu. Bảng kiểm chéo ghi rõ trường hợp chỉ xem mẫu.

## Nộp riêng cá nhân

Ô 5 từ Day16 đến Day23 có sáu dòng kỹ năng trong `local/tu_cham_2A202603146.csv`. Đã chuẩn bị bằng chứng và việc cần làm dựa trên dữ liệu hiện có; điểm tự đánh giá và bằng chứng Day16–22 chưa được cá nhân xác nhận, nên chưa coi là bản hoàn tất để nộp. Theo SUBMISSION.md, tệp này nộp riêng LMS, không đưa lên Git. Mỗi người tự nộp URL fork bằng tài khoản LMS của mình. Chưa có thao tác nộp LMS; trưởng nhóm cần tích hợp bản nhánh Quang mới nhất trước khi chốt commit nộp.
