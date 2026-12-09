# Báo cáo cá nhân · Day 23

- MSSV: 2A202603147
- Họ và tên: Nguyễn Trọng Hùng
- Tên nhóm: Nhóm 1

## Phần việc và bằng chứng

1. **Hoàn thành `TODO-7` (`todo7_bai4_pose` · Bài 4 Human Pose 17 điểm) trong `src/kiem_cabin.py`:**
   - Cài đủ 4 quy tắc theo guideline Day 22 · Bài 4 (`L = trái ảnh = số lẻ`, `R = phải ảnh = số chẵn`): `thieu_pose` (box `person` không có skeleton), `pose_occ_out` (điểm bật đồng thời `occluded=1` và `outside=1`), `pose_thieu_scope` (còn mốc đầu `1–5` nhưng dưới 6 điểm Visible mà thiếu `UNCERTAIN_SCOPE`), và `pose_dao_lr` (chỉ kiểm 2 cặp vai `6/7` và hông `12/13` theo trục `x`, không kiểm cổ tay `10/11` để tránh cờ nhầm ca khoanh tay).
   - Kiểm thử trên lô luyện `luyen/CAB-L01` bằng `src/cham_report.py`: bắt trúng **2/2** lỗi Pose (`image_id=10, ann=54` cho `pose_dao_lr`; `image_id=12, ann=69` cho `pose_thieu_scope`), **0 cờ nhầm** ca khoanh tay hợp lệ (`image_id=11, ann=63`). Sau khi ghép PR của nhóm (`TODO-1..5, 7`), toàn script trên `CAB-L01` đạt **precision 96,0%**, **recall 92,3%** (24/26 lỗi bắt buộc, 40/40 điểm script).

2. **Viết và kiểm chứng quy tắc nhờ AI tại `ket-qua/prompt_ai.md`:**
   - Chọn quy tắc `pose_dao_lr`, ghi đủ 4 phần prompt theo mẫu `mau/prompt_ai.md` (dữ liệu vào, quy tắc chép từ guideline, định dạng kết quả ra, ràng buộc thư viện chuẩn và < 15 dòng; không dán ảnh mặt hay video vào AI).
   - Chạy thử thực tế trên 5 ca SAI cố ý (`SAI-1`..`SAI-5`) → đạt **5/5 cờ**, và 5 ca ĐÚNG hợp lệ (`DUNG-1`..`DUNG-5`, gồm cả ca khoanh tay bắt chéo cổ tay và ca có điểm `outside=1`/`occluded=1`) → đạt **0/5 cờ**.

3. **Rà cờ Pose mức `cao` trên lô chấm `lo/CAB-B01` (`ket-qua/issue_hung.csv` và `ket-qua/issue/oms_*.png`):**
   - Xuất ảnh kiểm mắt bằng `src/xem.py oms` và đối chiếu tọa độ trong `lo/CAB-B01/oms/pose_points.csv` cho **4/4 cờ Pose mức `cao`** (`H-001`..`H-004`), cả 4 đều xác nhận `loi_that`:
     - `H-001` (`image_id=23, ann=160`, `pose_dao_lr`): toàn bộ cặp chẵn/lẻ ở ghế S2 bị gắn đảo ngược (`x7=391.1 >= x6=219.1`, `x13=359.5 >= x12=247.9`) — ảnh `ket-qua/issue/oms_23_ann160.png`.
     - `H-002` (`image_id=26, ann=180`, `pose_occ_out`): điểm `14` (`goi_R`, tọa độ `995.0, 363.7`) nằm trong khung ảnh, bị lưng ghế S1 che giống điểm `15`, nhưng bật cả `occluded=1` và `outside=1` — ảnh `ket-qua/issue/oms_26_ann180.png`.
     - `H-003` (`image_id=28, ann=194`, `pose_thieu_scope`): ghế S4 chỉ thấy 5 mốc đầu (`1–5`), toàn bộ thân bị che kín (`occluded=1`) nên `< 6` điểm Visible nhưng cột `scope` để trống — ảnh `ket-qua/issue/oms_28_ann194.png`.
     - `H-004` (`image_id=31, ann=206`, `thieu_pose`): box `#206` ghế S3 có người ngồi và dây an toàn rõ nhưng thiếu hẳn skeleton 17 điểm pose — ảnh `ket-qua/issue/oms_31_ann206.png`.

4. **Kiểm chéo 24 cờ hồ sơ (`Q-001`..`Q-024`) trong `ket-qua/issue_quang.csv` cho Ngô Thị Minh Quang:**
   - Đã đối chiếu độc lập từng dòng với các bảng nguồn trong `lo/CAB-B01/hoso/` (`manifest.csv`, `phieu_dong_y.csv`, `chia_tap.csv`, `nguoi_tham_gia.csv`, `muc_tieu.json`): **24/24 issue khớp chính xác** (2 thiếu phiếu `cab_2033.mp4`, `cab_2275.mp4`; 1 sai người `cab_2094.mp4` dùng `C001` của `P001`; 14 phiếu không hợp lệ gồm `C021` đã rút, `C026` thiếu tick `rut_lai`, `C045` do `nhan_vien` tick; 3 synthetic trong tập test `syn_0001..0003.png`; 1 rò rỉ người `P002` ở cả `train` và `test`; 3 ô ma trận khẩu trang thiếu mục tiêu 10 clip gồm `dem_ir` 7/10, `nang_gat` 0/10, `ham` 8/10). Xác nhận không sót ô ma trận thiếu, không sót người rò rỉ và không báo nhầm dòng synthetic thiếu phiếu.

## Điều rút ra

- **Cờ cần kiểm tay và tránh bẫy cờ nhầm:** Trong Bài 4, quy tắc `pose_dao_lr` chỉ kiểm vai `(6, 7)` và hông `(12, 13)`, tuyệt đối không áp cho cổ tay `(10, 11)` vì người khoanh tay bắt chéo cổ tay là hợp lệ (như `image_id=11, ann=63` ở `CAB-L01` và `image_id=24, ann=166` ở `CAB-B01`). Với lỗi `pose_occ_out` (`image_id=26, ann=180`, điểm `14`), máy chỉ phát hiện xung đột cờ; phải mở ảnh bằng `xem.py` mới phân biệt được đầu gối đang nằm sau lưng ghế trước (`occluded=1, outside=0`) chứ không phải nằm ngoài khung hình.
- **Lỗi script có thể bỏ lọt:** Kiểm tra thứ tự `x` chỉ bắt được lỗi đảo trái/phải nhưng không phát hiện được điểm pose đặt lệch vị trí khớp (ví dụ vai bị kéo lên cổ hoặc lệch vài chục pixel) khi thứ tự `x(L) < x(R)` vẫn đúng → cần kết hợp kiểm mẫu ngẫu nhiên các ảnh không bị gắn cờ bằng `xem.py` trước khi chốt quyết định lô.

## Bàn giao và phần còn chờ

- Đã đẩy `TODO-7`, `ket-qua/prompt_ai.md`, 4 ảnh `ket-qua/issue/oms_*.png` (đã merge vào `main`), cùng `ket-qua/issue_hung.csv`, cập nhật `TEAM.md` và báo cáo cá nhân này.
- Chờ **Hương** kiểm chéo 4 issue Pose (`H-001`..`H-004`) và bổ sung phần `TODO-6` / OMS mức cao còn lại (ảnh `3`, `9`, `12` nếu Hương phụ trách) để **Quang** chạy `src/gop_issue.py` chốt `ket-qua/issue_list.csv` bản cuối và **Dũng** hoàn thiện Ô 4.
- Ô 5 tự chấm lưu riêng tại `local/tu_cham_2A202603147.csv` (không đẩy lên Git) để tự rà điểm và nộp riêng trên LMS cùng URL fork public.
