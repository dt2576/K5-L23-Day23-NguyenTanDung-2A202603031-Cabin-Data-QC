# Báo cáo cá nhân · Day 23

- MSSV: 2A202603143
- Họ và tên: Hoàng Thu Hương
- Tên nhóm: Nhóm 1

## Phần việc và bằng chứng

Hoàn thành `todo6_bai2_mat_na` (TODO-6, Bài 2 · mặt nạ dây an toàn) và helper `_ve_mat_na` trong [src/kiem_cabin.py](../../src/kiem_cabin.py) trên nhánh `feat/seatbelt-qc`.

- **Cách so mặt nạ**: mỗi annotation `seatbelt` được vẽ thành mảng bool 1280×800 bằng `PIL.ImageDraw.polygon`, rồi so pixel bằng `numpy`. Script vẽ **hợp của mọi polygon** trong `segmentation`, vì có mặt nạ gồm 2 polygon tách đôi quanh bàn tay: lô luyện ảnh 11 `ann=64`, lô chấm ảnh 22 `ann=155` và ảnh 24 `ann=167`.
- **Ba quy tắc** (mã theo [bảng mã QC](../../docs/ma-quy-tac.md)):
  - `thieu_mat_na`: person `belt=fastened` có `seat`, nhưng trong ảnh không có mặt nạ `part=diagonal` cùng `seat`. Bỏ qua person thiếu `belt` hoặc `seat`, vì `oms_bai1_co_ban` đã cờ `thieu_thuoc_tinh`. Nếu person `occluded=True`, cột `chi_tiet` có thêm câu nhắc người kiểm mở ảnh xem ngực có bị che không và `seat` có đúng theo hông không.
  - `mat_na_phu_tay`: cổ tay pose 10 hoặc 11 ở trạng thái Visible (có tọa độ, `occluded=0`, `outside=0`) rơi vào pixel của mặt nạ diagonal. `vi_tri` ghi `ann=<mặt nạ>;<person>`.
  - `mat_na_trung`: hai mặt nạ trong cùng ảnh giao nhau quá 30% diện tích mặt nạ nhỏ hơn.
- **Kiểm ngưỡng 30% trước khi tin**: tôi đo tỉ lệ giao của mọi cặp mặt nạ trên cả hai lô. Cặp diagonal–lap cùng ghế (giao nhau ở chỗ khóa) chỉ giao 0,12–0,16, dưới ngưỡng. Chỉ một cặp vượt ngưỡng: ảnh 19 `ann=131;132` với 0,92. Vì vậy không cần thêm điều kiện loại cặp diagonal–lap.
- **Kết quả trên lô luyện `luyen/CAB-L01`** (toàn script trên `main` hiện tại, trước và sau khi thêm TODO-6):

  | | Trước | Sau |
  |---|---|---|
  | Số cờ | 35 | 39 |
  | Precision bắt buộc | 96,0% | 89,7% |
  | Recall bắt buộc | 92,3% (24/26) | 100% (26/26) |

  Riêng TODO-6 tạo 4 cờ:
  - Bắt đủ 2/2 lỗi thuộc phạm vi: `CAB-L01-021` (ảnh 8 `ann=43`, `that_day_khong_mask`) và `CAB-L01-022` (ảnh 9 `ann=49;48`, `mask_phu_tay`).
  - 2 cờ không khớp đáp án: ảnh 3 `ann=19` và ảnh 13 `ann=73`. Cả hai đều là person bị che. Đáp án xếp hai ca này vào `seat_theo_dau` và `belt_doan` (phần điểm cộng).
  - Mặt nạ tách đôi `ann=64` không bị cờ.
  - Lô luyện không có lỗi `mask_trung`, nên quy tắc 3 chỉ được kiểm qua phân bố tỉ lệ giao ở trên.
- **Kiểm thử**: 24/24 test hiện có đều đạt (`python -m unittest discover -s tests`). Chưa có unit test riêng cho TODO-6.
- **Lô chấm `lo/CAB-B01`**: chạy lại [report_CAB-B01.csv](../../ket-qua/report_CAB-B01.csv) được 54 cờ, trong đó TODO-6 có 5 cờ. Tôi mở cả 5 cờ bằng `src/xem.py oms`, lưu ảnh tại `ket-qua/issue/oms_<img>_ann<id>.png` và ghi vào [issue_list.csv](../../ket-qua/issue_list.csv) từ `I-025` đến `I-029`. Theo chia việc với Hùng, tôi nhận thêm cờ OMS mức cao `thieu_thuoc_tinh` ảnh 12 (`I-030`); Hùng nhận `trung_ghe` ảnh 3 và `tre_ghe_lai` ảnh 9:

  | Issue | Ảnh | Cờ | Xác nhận | Việc cần làm |
  |---|---|---|---|---|
  | I-025 | 17 | `thieu_mat_na` `ann=117` | Lỗi thật: S2 chỉ có mặt nạ lap `ann=118`, thiếu diagonal | Vẽ bổ sung mặt nạ diagonal S2 |
  | I-026 | 19 | `mat_na_trung` `ann=131;132` | Lỗi thật: hai mặt nạ lap S1 cùng bbox, lệch 3 px, trùng 92% | Xóa một mặt nạ |
  | I-027 | 21 | `mat_na_phu_tay` `ann=146;145` | Lỗi thật: cổ tay 10 tại (996, 597) nằm trong mặt nạ diagonal S1 | Cắt vùng tay khỏi mặt nạ |
  | I-028 | 33 | `thieu_mat_na` `ann=219` | Cờ đúng nhưng sửa khác chỗ: ngực S5 bị che, vai 6/7 và hông 12/13 đều occluded | Đổi `belt` thành `unknown`, không vẽ mặt nạ |
  | I-029 | 38 | `thieu_mat_na` `ann=246` | Cờ đúng nhưng sửa khác chỗ: tâm hông (958,8; 319,4) nằm trong vùng S3 của `so_do_ghe.json`, đầu nghiêng sang S4 | Đổi `seat` S4 thành S3; mặt nạ S3 `ann=247/248` đã khớp |
  | I-030 | 12 | `thieu_thuoc_tinh` `ann=85` (checker Bài 1 có sẵn) | Lỗi thật: person S2 thiếu `belt`; mặt nạ diagonal `ann=86` và lap `ann=87` S2 có đủ, vai và hông Visible | Gán `belt` sau khi mở ảnh: thấy dây thì `fastened`, không rõ thì `unknown` |

## Điều rút ra

Cờ `thieu_mat_na` là câu hỏi, chưa phải kết luận rằng phải vẽ thêm mặt nạ. Trong 5 cờ trên lô chấm, có 2 ca phải sửa thuộc tính chứ không sửa mặt nạ:

- **Ảnh 33 (`ann=219`)**: person bị che, vai và hông đều occluded nên không có căn cứ thấy dây. Nếu vẽ thêm mặt nạ theo cờ, ta tạo ra một mặt nạ không có căn cứ trên ảnh. Theo guideline, `belt` chỉ gán khi thấy dây; bị che thì phải là `unknown`.
- **Ảnh 38 (`ann=246`)**: mặt nạ diagonal và lap của người này có đủ, nhưng nằm ở S3. Lỗi nằm ở `seat=S4`, gán theo đầu thay vì theo hông. Nếu vẽ thêm mặt nạ S4, lỗi `seat` vẫn còn và ghế S3 bị trùng mặt nạ.

Vì vậy, tôi không loại person bị che khỏi quy tắc 1. Cờ vẫn được giữ để dẫn người kiểm tới lỗi thật. Script chỉ thêm câu gợi ý vào `chi_tiet`, còn quyết định cuối cùng dựa trên ảnh.

Giới hạn của script hiện tại:

- Quy tắc 2 xét mọi mặt nạ diagonal trong ảnh, chưa lọc theo cùng `seat`.
- Quy tắc 1 chỉ kiểm dây chéo, chưa kiểm thiếu mặt nạ lap.
- Chưa kiểm ca ngược lại: `belt=not_fastened` nhưng vẫn có mặt nạ.

## Bàn giao và phần còn chờ

- Code TODO-6, report lô chấm, 5 ảnh bằng chứng và 5 dòng issue nằm trên nhánh `feat/seatbelt-qc`. Cần mở PR vào `main`.
- Chờ **Trại** kiểm chéo `I-025` đến `I-030` (dây an toàn và OMS mức cao) theo phân công trong [TEAM.md](../../TEAM.md).
- **Rủi ro chấm điểm**: nếu đáp án lô chấm ghi ca ảnh 33 và 38 bằng `belt_khong_can_cu` và `seat_theo_hong` (giống lô luyện), grader sẽ tính 2 cờ `thieu_mat_na` đó là cờ nhầm. Hai mã này thuộc `tuychon_oms_nang_cao`, hiện chưa ai nhận làm.
- `report_CAB-B01.csv` cần chạy lại lần cuối sau khi nhóm ghép hết các PR.
- Ô 5 tự chấm đặt riêng tại `local/tu_cham_2A202603143.csv` và nộp trực tiếp trên LMS, không đẩy lên Git.
