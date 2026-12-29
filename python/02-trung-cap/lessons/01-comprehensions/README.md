# Bài 01 — Comprehensions

> Track: Trung cấp (Intermediate) · Bài 01

## 🎯 Mục tiêu bài học
- Viết được **list comprehension** thay cho mẫu `for` + `append`.
- Lọc dữ liệu bằng `if` ngay trong comprehension.
- Phân biệt và dùng đúng **`if` lọc** với **`if ... else` chọn giá trị**.
- Viết được **dict comprehension** và **set comprehension**.
- Hiểu **generator expression** tạo giá trị "lười" và khi nào nên dùng.
- Biết khi nào comprehension **không** phải lựa chọn tốt.

## 🧩 Điều kiện cần
Bài này chỉ dùng lại kiến thức đã học:

| Đã học ở | Dùng để |
|---|---|
| Bài 04, 05 (Track 01) | `if/else`, vòng lặp `for`, `range` |
| Bài 06 (Track 01) | định nghĩa hàm, `return` |
| Bài 07 (Track 01) | list, chỉ số, slice, `sum`, `min`, `max` |
| Bài 08 (Track 01) | dict với `items()`, `keys()`, `values()`, `get()`; set và tính không trùng |
| Bài 09 (Track 01) | chuỗi: `.split()`, `.join()`, `.upper()`, `.strip()`, `.count()` |

## 📚 Mục lục bài học
1. [Kiến thức cơ bản](1-ly-thuyet.md)
2. [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md)
3. [Lỗi thường gặp](3-loi-thuong-gap.md)
4. Bài tập theo cấp độ:
   - [Dễ (Easy)](bai-tap/de.md) — 5 bài
   - [Trung bình (Medium)](bai-tap/trung-binh.md) — 3 bài
   - [Khó (Hard)](bai-tap/kho.md) — 3 bài
5. [Gợi ý hướng dẫn](goi-y/huong-dan.md)

## ✅ Thế nào là hoàn thành
- Tự tay viết lại được một vòng lặp `for` + `append` thành comprehension mà **không mở tài liệu**.
- Giải thích được vì sao `[… for x in a if c]` khác `[… if c else … for x in a]`.
- Làm xong tối đa bài bạn thấy vừa sức trong [Bài tập Dễ](bai-tap/de.md); các bài [Trung bình](bai-tap/trung-binh.md) và [Khó](bai-tap/kho.md) có thể làm dần trong vài buổi.

## 🪄 Vì sao bài này xuất hiện lúc này
Bạn đã thành thạo cách "duyệt – kiểm tra – thêm vào list" ở Track 01. Đây là lúc gom khối lệnh đó thành **một biểu thức mô tả kết quả mong muốn** thay vì mô tả từng bước. Đó là bước đầu tiên để viết code "Pythonic" — mục tiêu bao trùm của cả track này.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/01-10-2026/bai01.py`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` **sau khi** bạn tự làm bài tập, không phải sau khi đọc lý thuyết.
- Bài trước: [Track 01 — Bài 12, OOP cơ bản](../../../01-co-ban/lessons/12-oop-co-ban/README.md)
- Bài tiếp theo: [Bài 02 — Hàm nâng cao](../02-ham-nang-cao/README.md)
- Quay lại lộ trình: [Track 02 — Trung cấp](../../README.md)
