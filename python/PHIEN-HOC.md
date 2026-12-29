# PHIEN-HOC — buổi 2026-12-29

| Mục | Nội dung |
|---|---|
| Bài/câu đang làm | `01-co-ban` · Bài 03 · Dễ **9/10**, Trung bình câu 1 **10/10**, câu 3 **10/10** đã chấm · tiếp: Trung bình câu 2 |
| Kiến thức đã xác nhận | `input()` trả về chuỗi (đúng `"12"*2 = "1212"` là lặp chuỗi). `//` vs `%` (đúng `23//4=5`, `23%4=3`). Đổi giây→giờ/phút/giây dùng phần dư — đúng qua 7 input. `and` — đúng cả 4 đầu mút 17/18/64/65. |
| Chỗ còn vướng | (1) Dòng 11 file Dễ in "Thưởng" thay vì "Thương" — nhầm thuật ngữ lần 2; (2) biến `so_ngau_nhien`, `nhap` đặt tên mờ; (3) `or` và `not` **chưa có bằng chứng**; (4) chưa làm Trung bình câu 2 và Khó. |
| Gợi ý đã dùng | Ví dụ kẹo 17:5 cho `//`/`%`; "1 giờ = 3600s". Đã làm `import tu_dong_log`: log tự ghi theo từng lần chạy, bắt cả prompt input, traceback, thời lượng, mã thoát. |
| Bước tiếp theo | Trung bình câu 2 (chu vi/diện tích hình chữ nhật), rồi Khó. |

**Chưa xong Bài 03.** Không đánh dấu `[x]` — thiếu bằng chứng `or`/`not` và phần Khó.

## Ghi chú hạ tầng (2026-12-29)

- Repo đổi cấu trúc: nội dung học chuyển vào `python/`. `AGENTS.md` vẫn ở gốc; `PHIEN-HOC.md`, `PROGRESS.md`, `CURRICULUM.md`, `code/`, `so-diem/`, các track đều nằm trong `python/`.
- `python/tu_dong_log.py` — module log dùng chung. `python/tao_log_helper.ps1` tạo hard link cho thư mục bài tập mới: chạy từ `python/`, ví dụ `.\tao_log_helper.ps1 code\30-12-2026`.
