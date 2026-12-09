# Báo cáo cá nhân · Day 23

- MSSV: 2A202603031
- Họ và tên: Nguyễn Tấn Dũng
- Tên nhóm: Nhóm 1
- Vai trò: Trưởng nhóm

## Phần việc và bằng chứng

Trong bài lab Day 23, tôi phụ trách kiểm tra chất lượng dữ liệu
Facial Landmark (TODO-5), đồng thời hỗ trợ các thành viên trong
quá trình tích hợp và hoàn thiện bài nộp của nhóm.

### Kiểm tra cấu trúc Facial Landmark

Tôi hoàn thành hàm `todo5_bai3_cau_truc` trong
[src/kiem_cabin.py](../../src/kiem_cabin.py) để kiểm tra:

- Point ID bị trùng trong cùng một frame.
- Thiếu hoàn toàn một nhóm skeleton.
- Điểm có đồng thời hai thuộc tính occluded và outside.
- Đảo vị trí mắt và lông mày trái/phải theo ảnh.

Ngoài phần bắt buộc, tôi thực hiện thêm ba quy tắc kiểm tra
vị trí landmark:

- Điểm nằm ngoài bounding box khuôn mặt.
- Skeleton dịch chuyển bất thường giữa các frame liên tiếp.
- Thứ tự vị trí mắt, mũi và miệng.

Trong quá trình thử nghiệm trên CAB-L01, tôi nhận thấy lỗi
đảo trái/phải có thể làm phát sinh thêm cờ nhảy điểm. Vì vậy,
tôi điều chỉnh cách kiểm tra để tránh báo nhầm trên các cặp
skeleton đã bị đảo, đồng thời vẫn kiểm tra các nhóm còn lại.

Sau khi điều chỉnh, số cờ nhầm của phần nâng cao giảm từ
2 xuống 0 trên lô luyện. Hai lỗi nâng cao thuộc Facial
Landmark trong đáp án đều được phát hiện.

Kết quả kiểm thử gồm 24/24 unit test tích hợp và 6/6 ca
kiểm thử giả lập cho phần nâng cao.

### Kiểm tra thủ công trên CAB-B01

Sau khi chạy checker, tôi kiểm tra lại 8 cờ thuộc phạm vi
Facial Landmark bằng dữ liệu tọa độ, thuộc tính và ảnh
được xuất từ công cụ xem dữ liệu.

| Clip | Frame | Nội dung kiểm tra | Kết quả |
|---|---|---|---|
| cab_1002 | 30-60 | Đảo mắt và lông mày trái/phải | Lỗi thật |
| cab_1005 | 200-209 | Trùng Point ID 20 | Lỗi thật |
| cab_1006 | 220-230 | Point ID 27 có occ=1 và out=1 | Lỗi thật |
| cab_1006 | 20-80 | Thiếu skeleton longmayphai | Lỗi thật |
| cab_1001 | 180-181 | Viền môi ngoài nhảy điểm | Lỗi thật |
| cab_1006 | 122-188 | Sai thứ tự dọc | Cờ nhầm theo mẫu kiểm |
| cab_1007 | 90 | Landmark ngoài hộp mặt | Lỗi thật |
| cab_1007 | 90-91 | Skeleton sống mũi nhảy điểm | Lỗi thật |

Kết quả xác nhận 7/8 cờ là lỗi thật, tương đương 87,5%
trong phạm vi các cờ tôi phụ trách.

Hai cờ cuối xuất phát từ cùng một nguyên nhân là Point ID 11
bị gán sai vị trí tại frame 90.

Chi tiết kiểm tra được lưu tại
[issue_dung.csv](../../ket-qua/issue_dung.csv), cùng các
ảnh và dữ liệu đối chứng trong [thư mục bằng chứng](../../ket-qua/issue/).

### Công việc trưởng nhóm

Tôi thực hiện phân công công việc, theo dõi tiến độ và tích
hợp phần code của các thành viên thông qua Pull Request.

Sau khi tích hợp, tôi chạy lại checker trên cả hai lô dữ liệu,
kiểm tra kết quả và tổng hợp danh sách issue của nhóm.

Trong quá trình gộp, tôi xử lý một số lỗi định dạng CSV và
bổ sung kiểm tra ba cờ OMS mức cao còn thiếu, gồm:

- Trùng vị trí ghế.
- Trẻ được gán ở ghế lái.
- Thiếu thuộc tính dây an toàn.

Kết quả kiểm tra bổ sung được lưu tại
[issue_leader.csv](../../ket-qua/issue_leader.csv).

Nhóm đã tổng hợp được 55 issue riêng biệt và đáp ứng điều kiện
kiểm tra toàn bộ cờ OMS mức cao.

## Điều rút ra

Qua bài lab này, tôi hiểu rõ hơn sự khác nhau giữa việc phát
hiện lỗi bằng quy tắc và việc xác nhận lỗi bằng kiểm tra
thủ công.

Ví dụ, tại cab_1001 frame 180, checker phát hiện viền môi
ngoài dịch chuyển khoảng 45 pixel, vượt ngưỡng 24,84 pixel.
Khi so sánh với hai frame liền kề, tôi xác nhận các điểm môi
ngoài bị lệch khỏi vị trí thực tế trong khi khuôn mặt gần như
không thay đổi. Đây là lỗi gán nhãn.

Ngược lại, tại cab_1006, checker báo sai thứ tự mắt, mũi và
miệng trong đoạn frame 122-188. Khi kiểm tra ba ảnh đại diện
và trạng thái head=up của toàn đoạn, tôi nhận thấy đây có
thể là ngoại lệ do tư thế đầu thay vì lỗi landmark.

Ngoài ra, khi kiểm tra các ảnh không bị đánh cờ, nhóm phát hiện
ảnh OMS 36 có trẻ trong ghế trẻ em nhưng thiếu nhãn person.
Điều này cho thấy việc chỉ kiểm tra các annotation đã tồn tại
không đủ để phát hiện mọi lỗi của dữ liệu.

Tôi nhận thấy quá trình Human Review hiện tại còn mất thời gian
do phải chạy nhiều câu lệnh riêng để xem ảnh và đọc tọa độ.
Hướng cải thiện của tôi là xây dựng công cụ hỗ trợ reviewer
hiển thị trực tiếp cờ, quy tắc và bằng chứng tương ứng, giúp
người kiểm tra có thể tự đưa ra kết luận.

## Bàn giao

- Mã nguồn TODO-5 và các quy tắc Facial Landmark nâng cao.
- Kết quả kiểm thử trên CAB-L01 và CAB-B01.
- Danh sách issue cá nhân và bằng chứng kiểm tra.
- Ba issue OMS bổ sung và báo cáo tổng hợp của nhóm.

Dữ liệu đầu vào được giữ nguyên trong suốt quá trình kiểm tra.
