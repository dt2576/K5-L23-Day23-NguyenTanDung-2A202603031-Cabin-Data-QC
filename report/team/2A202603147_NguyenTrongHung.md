# Báo cáo cá nhân · Day 23

- **MSSV:** 2A202603147
- **Họ và tên:** Nguyễn Trọng Hùng
- **Tên nhóm:** Nhóm 1

## Phần việc và bằng chứng

### 1. Hoàn thành `TODO-7` (`todo7_bai4_pose` · Bài 4 Human Pose 17 điểm)
Cài đặt trong [src/kiem_cabin.py](../../src/kiem_cabin.py) theo đúng guideline Day 22 · Bài 4 (`L = trái ảnh = số lẻ`, `R = phải ảnh = số chẵn`) và [bảng mã QC](../../docs/ma-quy-tac.md):

- **`thieu_pose`:** gắn cờ mọi annotation `person` không có skeleton 17 điểm trong `pose_points.csv`.
- **`pose_occ_out`:** gắn cờ các điểm bật đồng thời `occluded=1` và `outside=1`.
- **`pose_thieu_scope`:** khi còn ít nhất một mốc đầu (`1–5`) ở trạng thái Visible nhưng tổng số điểm Visible `< 6` mà thiếu `scope=UNCERTAIN_SCOPE`.
- **`pose_dao_lr`:** kiểm tra thứ tự trục hoành theo ảnh `x(7) < x(6)` (vai) và `x(13) < x(12)` (hông) với các điểm có tọa độ và `outside=0`. Không áp dụng cho cổ tay `(10, 11)` để tránh cờ nhầm ca khoanh tay hợp lệ.

**Kết quả kiểm thử trên lô luyện `luyen/CAB-L01`** (chấm bằng [src/cham_report.py](../../src/cham_report.py)):
- Riêng `TODO-7`: bắt đúng **2/2** lỗi Pose bắt buộc (`image_id=10, ann=54` cho `pose_dao_lr`; `image_id=12, ann=69` cho `pose_thieu_scope`), **0 cờ nhầm** ca khoanh tay hợp lệ (`image_id=11, ann=63`).
- Toàn script trên `main` sau khi ghép đủ `TODO-1..7` và phần điểm cộng `tuychon_bai3_vi_tri`: **41 cờ** (28 trúng riêng biệt, 10 cờ trùng, 3 cờ nhầm); phần bắt buộc đạt **precision 89,7%**, **recall 100,0% (26/26)** → **40/40 điểm script**; bộ unit test hiện có đạt **24/24** (`python -X utf8 -m unittest discover -s tests -v`).

### 2. Viết và kiểm chứng quy tắc nhờ AI ([ket-qua/prompt_ai.md](../../ket-qua/prompt_ai.md))
- Chọn quy tắc `pose_dao_lr` (Bài 4 · Pose 17 điểm), trình bày đủ 4 phần theo mẫu [mau/prompt_ai.md](../../mau/prompt_ai.md): dữ liệu vào giả danh hóa, quy tắc chép đúng từ guideline, định dạng đầu ra, ràng buộc chỉ dùng thư viện chuẩn và `< 15` dòng (không dán ảnh mặt hay video vào AI).
- Kiểm chứng thực tế trên 10 bộ ca thử:
  - **5/5 ca SAI cố ý (`SAI-1`..`SAI-5`):** bị gắn cờ chính xác (đảo vai, đảo hông, đảo toàn bộ L/R, đảo khi cổ tay khoanh, đảo có điểm bị che `occluded=1`).
  - **5/5 ca ĐÚNG hợp lệ (`DUNG-1`..`DUNG-5`):** **0 cờ nhầm** (gồm người ngồi chuẩn, người khoanh tay bắt chéo cổ tay `x11 > x10`, và ca có điểm `outside=1` / `occluded=1`).

### 3. Rà và xác nhận 6 cờ OMS mức `cao` trên lô chấm `lo/CAB-B01`
Sau khi chia phần cờ OMS Bài 1 mức `cao` với Hoàng Thu Hương (Hương làm 5 cờ TODO-6 từ `I-025`..`I-029` và ảnh `12, ann=85, thieu_thuoc_tinh` ở `I-030`), tôi mở ảnh bằng `python src/xem.py oms lo/CAB-B01 <ảnh>`, đối chiếu `instances_default.json`, `pose_points.csv` và `so_do_ghe.json`, lưu 6 ảnh bằng chứng vào `ket-qua/issue/` và ghi đồng bộ **6/6 issue (`I-031`..`I-036`)** vào cả [ket-qua/issue_hung.csv](../../ket-qua/issue_hung.csv) và [ket-qua/issue_list.csv](../../ket-qua/issue_list.csv):

| Mã issue | Ảnh / Vị trí | Quy tắc (Bài) | Quyết định | Kết quả kiểm tra bằng chứng | Việc cần làm | Ảnh bằng chứng |
| --- | --- | --- | --- | --- | --- | --- |
| `I-031` | `3` / `ann=15;18` | `trung_ghe` (Bài 1) | `loi_that` | `ann=15` có tâm hông 12–13 = `(320.8, 317.9)` thuộc `S5 [180,120,450,400]` (đúng); `ann=18` có tâm hông 12–13 = `(640.4, 319.2)` thuộc `S4 [530,120,750,400]` và khớp mặt nạ dây `#19/#20` đang gắn `S4` → `ann=18` gán nhầm `seat=S5` | Đổi `seat` của `ann=18` từ `S5` thành `S4`; giữ nguyên `ann=15` ở `S5` | [oms_3_ann15_18.png](../../ket-qua/issue/oms_3_ann15_18.png) |
| `I-032` | `9` / `ann=51` | `tre_ghe_lai` (Bài 1) | `loi_that` | **Sai `age`, không sai `seat`:** `ann=51` ngồi đúng ghế lái `S1` cầm vô-lăng (tâm hông `(976.3, 698.4)` thuộc `S1 [770,430,1190,800]`), kích thước người lớn (`bbox 249.6×383.6`, ngang `adult` S2 `ann=54`) nhưng bị gán `age=child` | Giữ `seat=S1`; đổi `age` của `ann=51` từ `child` thành `adult` (bỏ `can_review=true`) | [oms_9_ann51.png](../../ket-qua/issue/oms_9_ann51.png) |
| `I-033` | `23` / `ann=160` | `pose_dao_lr` (Bài 4) | `loi_that` | Toàn bộ các cặp điểm chẵn/lẻ ở ghế S2 bị gắn đảo ngược (`x7=391.1 >= x6=219.1`, `x13=359.5 >= x12=247.9`) | Đổi lại số thứ tự các cặp L/R (chẵn/lẻ) của skeleton `ann=160` theo trục ảnh | [oms_23_ann160.png](../../ket-qua/issue/oms_23_ann160.png) |
| `I-034` | `26` / `ann=180` | `pose_occ_out` (Bài 4) | `loi_that` | Điểm `14` (`goi_R`, tọa độ `(995.0, 363.7)`) nằm trong khung ảnh, bị lưng ghế S1 che giống điểm `15` nhưng bật đồng thời `occluded=1` và `outside=1` | Sửa điểm `14` của `ann=180` thành `occluded=1` và `outside=0` | [oms_26_ann180.png](../../ket-qua/issue/oms_26_ann180.png) |
| `I-035` | `28` / `ann=194` | `pose_thieu_scope` (Bài 4) | `loi_that` | Người ở ghế S4 chỉ nhìn thấy 5 mốc đầu (`1–5`), toàn bộ thân bị che kín (`occluded=1`) nên `< 6` điểm Visible nhưng cột `scope` để trống | Bổ sung `scope=UNCERTAIN_SCOPE` cho skeleton pose `ann=194` | [oms_28_ann194.png](../../ket-qua/issue/oms_28_ann194.png) |
| `I-036` | `31` / `ann=206` | `thieu_pose` (Bài 4) | `loi_that` | Box `#206` ở ghế S3 thấy rõ đầu, thân, tay và dây an toàn (`#207`, `#208`) nhưng không có dòng nào trong `pose_points.csv` | Gán bổ sung đầy đủ skeleton 17 điểm pose cho `ann=206` (ghế S3) | [oms_31_ann206.png](../../ket-qua/issue/oms_31_ann206.png) |

Kiểm tra nhanh bằng `src/gop_issue.py` với `ket-qua/issue_list.csv` và `ket-qua/issue_hung.csv` đối chiếu `ket-qua/report_CAB-B01.csv`: gộp hợp lệ **35 issue riêng biệt** không xung đột; trên phần OMS mức `cao` chỉ còn duy nhất ảnh `12, ann=85 (thieu_thuoc_tinh)` thuộc `I-030` của Hương.

### 4. Kiểm chéo 24 cờ hồ sơ (`Q-001`..`Q-024`) cho Ngô Thị Minh Quang
Đối chiếu độc lập từng dòng của [ket-qua/issue_quang.csv](../../ket-qua/issue_quang.csv) với 5 bảng nguồn trong `lo/CAB-B01/hoso/` (`manifest.csv`, `phieu_dong_y.csv`, `chia_tap.csv`, `nguoi_tham_gia.csv`, `muc_tieu.json`):
- **24/24 issue khớp chính xác:** 2 clip real thiếu phiếu (`cab_2033.mp4`, `cab_2275.mp4`), 1 phiếu sai người (`cab_2094.mp4` dùng `C001` của `P001`), 14 phiếu không hợp lệ (`C021` đã rút, `C026` thiếu tick `rut_lai`, `C045` do `nhan_vien` tick), 3 ảnh synthetic trong tập `test` (`syn_0001..0003.png`), 1 rò rỉ người (`P002` ở cả `train` và `test`), và 3 ô ma trận khẩu trang dưới mục tiêu 10 clip (`dem_ir` 7/10, `nang_gat` 0/10, `ham` 8/10).
- Xác nhận không bỏ sót ô ma trận thiếu, không bỏ sót người rò rỉ và không báo nhầm dòng synthetic thiếu phiếu.

## Điều rút ra

- **Cờ máy chỉ là câu hỏi, phải mở ảnh và đối chiếu bảng tọa độ mới chốt được cách sửa:**
  - Với `trung_ghe` (`I-031`, ảnh `3`), hai box cùng `seat` chưa chắc đã sai nếu là người lớn bế trẻ em; phải tính trung điểm hông `12–13` đối chiếu `so_do_ghe.json` và xem mặt nạ dây mới xác định chính xác `ann=18` thuộc `S4` bị gán nhầm `S5`.
  - Với `tre_ghe_lai` (`I-032`, ảnh `9`), máy không tự biết người gán nhãn nhập sai `age` hay sai `seat`; mở ảnh bằng `xem.py` mới khẳng định được người này ngồi đúng ghế lái `S1` cầm vô-lăng và có vóc dáng người lớn, từ đó sửa đúng thuộc tính `age`.
  - Với Bài 4, quy tắc `pose_dao_lr` chỉ kiểm vai `(6, 7)` và hông `(12, 13)`, tuyệt đối không áp cho cổ tay `(10, 11)` để tránh cờ nhầm ca khoanh tay hợp lệ (`image_id=11, ann=63` ở `CAB-L01`; `image_id=24, ann=166` ở `CAB-B01`). Tương tự, với `pose_occ_out` (`I-034`, ảnh `26`), máy chỉ thấy xung đột cờ; phải mở ảnh mới biết điểm `14` nằm sau lưng ghế S1 (`occluded=1, outside=0`) chứ không ra ngoài khung ảnh.
- **Lỗi script có thể bỏ lọt và hướng xử lý:**
  - Script Pose chỉ kiểm tra thứ tự hoành độ `x(L) < x(R)`, sự tồn tại skeleton và xung đột thuộc tính nên sẽ **bỏ lọt lỗi đặt lệch vị trí khớp** (ví dụ vai bị kéo lên cổ hoặc lệch vài chục pixel nhưng vẫn giữ `x(L) < x(R)`).
  - Các lỗi thuộc tính `age`/`seat` không tạo xung đột trực tiếp với quy tắc cơ bản (ví dụ người lớn ở hàng sau bị gán nhầm `child`, hoặc thiếu box `person` hoàn toàn trong `child_seat` ở ảnh không có quy tắc nâng cao) cũng có thể lọt cờ.
  - **Cách xử lý:** kết hợp kiểm tay theo cờ với **lấy mẫu ngẫu nhiên các ảnh không bị gắn cờ** bằng `src/xem.py` để ước lượng tỷ lệ lỗi lọt trước khi nhóm chốt quyết định lô trong Ô 4.

## Bàn giao và phần còn chờ

- Đã hoàn tất trên nhánh `feat/hung-oms-issues` (đồng bộ từ `origin/main` sau PR #9): `TODO-7`, [ket-qua/prompt_ai.md](../../ket-qua/prompt_ai.md), 6 ảnh bằng chứng `ket-qua/issue/oms_*.png` (ảnh `3, 9, 23, 26, 28, 31`), 6 dòng `I-031`..`I-036` trong cả [ket-qua/issue_hung.csv](../../ket-qua/issue_hung.csv) và [ket-qua/issue_list.csv](../../ket-qua/issue_list.csv), cùng báo cáo cá nhân này.
- Chờ **Hương** kiểm chéo `I-031`..`I-036` và bổ sung `I-030` (ảnh `12, ann=85, thieu_thuoc_tinh`) để **Quang** chạy `src/gop_issue.py` chốt [ket-qua/issue_list.csv](../../ket-qua/issue_list.csv) cuối cùng (gộp đủ hồ sơ, DMS, OMS) và cả nhóm hoàn thiện Ô 4 ([report/team/group_report.md](group_report.md)).
- Ô 5 tự chấm được giữ riêng tại `local/tu_cham_2A202603147.csv` (Git bỏ qua) để tự nộp trên LMS cùng URL fork public của nhóm trước hạn Day 24.
