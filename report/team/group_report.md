# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động (lô CAB-B01)

- Nhóm: Nhóm 1
- Người lập: Nguyễn Tấn Dũng - 2A202603031
- Ngày: 09/12/2026
- Guideline: Day21-DMS và Day22-OMS.

## 1. Máy quét gì

Nhóm hoàn thành 7 TODO bắt buộc để kiểm tra dữ liệu hồ sơ,
DMS và OMS. Ngoài ra, nhóm thực hiện thêm các quy tắc kiểm
tra vị trí Facial Landmark.

Sau khi tích hợp phần việc của các thành viên, nhóm chạy
lại checker trên CAB-B01 và thu được kết quả sau:

| Phần | Số mục quét | Số cờ | Cờ mức cao |
|---|---|---:|---:|
| Hồ sơ | 887 dòng thuộc 5 bảng CSV | 26 | 23 |
| DMS | 8 clip / 2.880 frame | 19 | 15 |
| OMS | 40 ảnh / 264 annotation | 12 | 12 |
| Tổng | | 57 | 50 |

Phần DMS gồm 11 sự kiện và 143.695 dòng dữ liệu landmark.

### Kết quả thử nghiệm trên CAB-L01

| Chỉ số | Kết quả |
|---|---:|
| Tổng số cờ | 40 |
| Lỗi bắt buộc phát hiện | 26/26 |
| Precision bắt buộc | 92,9% |
| Recall bắt buộc | 100% |
| Điểm script bắt buộc | 40/40 |
| Precision điểm cộng | 100% |
| Recall điểm cộng | 40% (2/5) |

Kết quả kiểm thử tích hợp sau sửa cờ GPS: 29/29 unit test đạt.

Checker đã đạt các ngưỡng Precision và Recall của bài lab
trên lô luyện. Kết quả chấm chính thức trên CAB-B01 vẫn
do Coach xác định khi chạy lại script.

Report được lưu tại
[report_CAB-B01.csv](../../ket-qua/report_CAB-B01.csv)
và [report_CAB-L01.csv](../../ket-qua/report_CAB-L01.csv).

## 2. Người xem gì

Sau khi chạy checker, các thành viên kiểm tra lại những cờ
thuộc phần việc được phân công. Nhóm sử dụng ảnh cắt,
video, dữ liệu tọa độ và các bảng hồ sơ để xác nhận lỗi.

Nhóm ưu tiên kiểm tra toàn bộ cờ OMS mức cao, đồng thời
kiểm tra các cờ thuộc DMS và hồ sơ.

| Phần | Số cờ | Số cờ đã kiểm tra |
|---|---:|---:|
| Hồ sơ | 26 | 24 |
| DMS | 19 | 19 |
| OMS | 12 | 12 |
| Tổng | 57 | 55 |

Trong 55 cờ đã kiểm tra, nhóm xác nhận 54 cờ là lỗi thật
và 1 cờ nhầm. Precision ước lượng trên các cờ đã kiểm
tra là 54/55 = 98,18%.

Độ bao phủ kiểm tra thủ công đạt 55/57 = 96,49%.
Nhóm đã kiểm tra đủ 12 cờ OMS mức cao và vượt yêu cầu
tối thiểu 20 issue của bài lab. Công cụ gộp issue trả về
mã thoát 0.

Kết quả chi tiết được lưu tại
[issue_list.csv](../../ket-qua/issue_list.csv).

Các số liệu trên được tính theo cờ, không phải số nguyên
nhân lỗi độc lập và không thay thế Precision chính thức
do Coach chấm.

### Kiểm tra mẫu ngoài cờ

Để đánh giá khả năng bỏ lọt lỗi, nhóm chọn ngẫu nhiên
5 trong số 28 ảnh OMS không bị đánh cờ, sử dụng seed=23.

| Image ID | Kết quả | Bằng chứng |
|---|---|---|
| 36 | Thiếu nhãn person của trẻ tại ghế S3 | [Ảnh](../../ket-qua/issue/sample_oms_36.png) |
| 13 | Không phát hiện lỗi rõ ràng | [Ảnh](../../ket-qua/issue/sample_oms_13.png) |
| 39 | Không phát hiện lỗi rõ ràng | [Ảnh](../../ket-qua/issue/sample_oms_39.png) |
| 4 | Không phát hiện lỗi rõ ràng | [Ảnh](../../ket-qua/issue/sample_oms_4.png) |
| 1 | Không phát hiện lỗi rõ ràng | [Ảnh](../../ket-qua/issue/sample_oms_1.png) |

Tại ảnh 36, nhóm quan sát thấy trẻ đang ngồi trong ghế
trẻ em S3. Tuy nhiên, khi đối chiếu file
instances_default.json, ghế S3 chỉ có annotation
child_seat ID 237 mà không có nhãn person tương ứng.

Kết quả kiểm tra ngoài cờ phát hiện 1/5 ảnh có lỗi,
tương đương 20% trong phạm vi mẫu kiểm tra.

Do số lượng mẫu còn nhỏ và chỉ thuộc OMS, kết quả này
không đại diện cho tỷ lệ lỗi lọt của toàn bộ lô.

Quang đã kiểm chéo 8 cờ landmark của Dũng: đồng ý 7 lỗi thật và 1 cờ nhầm theo mẫu. Bằng chứng và giới hạn lấy mẫu tại [kiem_cheo_landmark_quang.csv](../../ket-qua/kiem_cheo_landmark_quang.csv). Hùng đã xác nhận kiểm chéo 24 cờ hồ sơ tại mục 4 báo cáo cá nhân của Hùng. Danh sách issue đã cập nhật ghi chú kiểm chéo tương ứng.

## 3. Rủi ro đã biết

Qua quá trình kiểm tra, nhóm nhận thấy checker vẫn có
những trường hợp báo nhầm hoặc bỏ lọt lỗi.

Đối với dữ liệu OMS, các quy tắc hiện tại chủ yếu kiểm tra
những annotation đã tồn tại. Vì vậy, trường hợp thiếu hoàn
toàn một đối tượng như ảnh 36 có thể không được phát hiện.

Checker cũng chưa xử lý đầy đủ các trường hợp sai vị trí
ghế do người nghiêng đầu, dây an toàn bị che khuất hoặc
bounding box chưa bám sát đối tượng.

Trên CAB-L01, cờ nhầm CAB-L01-032 (ghi chú "GPS tắt"
không có tọa độ) đã được sửa: quy tắc chỉ cờ GPS kèm cặp
vĩ độ/kinh độ hợp lệ. Ca có tọa độ thật CAB-L01-031 vẫn
được phát hiện. Nhóm còn hai cờ thiếu mặt nạ không khớp đáp án.

Đối với Facial Landmark, quy tắc thứ tự dọc có thể báo
nhầm khi đầu ngẩng lên. Trường hợp cab_1006 được ghi
nhận là cờ nhầm dựa trên ba ảnh đại diện và thống kê
trạng thái head=up trong 67 frame.

Những trường hợp này cho thấy QC tự động cần kết hợp
với kiểm tra thủ công, đặc biệt là kiểm tra ngữ cảnh ảnh
và lấy mẫu ngoài các cờ do checker phát hiện.

## 4. Quyết định lô: Release / Hold / Rework

**Quyết định: HOLD — Tạm giữ lô CAB-B01.**

Mặc dù checker đạt mục tiêu trên lô luyện, chất lượng
dữ liệu CAB-B01 vẫn chưa đủ điều kiện để phát hành.

Nhóm ghi nhận các vấn đề chính sau:

- Thiếu phiếu đồng ý: I-001, I-015.
- Phiếu đồng ý không hợp lệ: I-002, I-003, I-004,
  I-006, I-007, I-008, I-009, I-010, I-011, I-012,
  I-013, I-014, I-016, I-017.
- Rò rỉ người giữa các tập dữ liệu: I-021.
- Trùng vị trí ghế: I-053.
- Trẻ được gán ở ghế lái: I-054.
- Thiếu thuộc tính bắt buộc: I-055.
- Thiếu nhãn person tại ảnh OMS 36.

Trong đó, các vấn đề liên quan đến phiếu đồng ý và chia
tập cần được ưu tiên xử lý trước khi xem xét phát hành.

### Việc cần hoàn thành trước khi gửi khách

1. Rà soát hồ sơ đồng ý và loại khỏi gói phát hành
   những dữ liệu không đủ điều kiện.
2. Xử lý các trường hợp trùng người giữa các tập dữ liệu.
3. Sửa các lỗi annotation DMS và OMS đã xác nhận.
4. Rà soát các ảnh có ghế trẻ em để phát hiện người
   bị bỏ sót tương tự ảnh 36.
5. Chạy lại checker và kiểm tra thủ công sau khi sửa.

Nhóm đề xuất chỉ phát hành lô sau khi các vấn đề trên
được xử lý và có kết quả QC lại.

Trong phạm vi bài lab, nhóm giữ nguyên dữ liệu đầu vào
và chỉ ghi nhận lỗi cùng phương án xử lý.
