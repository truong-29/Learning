# Bài 02 — Hàm nâng cao

> Track: Trung cấp (Intermediate) · Bài 02

## 🎯 Mục tiêu bài học
- Nhận **số tham số tùy ý** bằng `*args` và `**kwargs`.
- Truyền một list/dict vào hàm bằng cách **unpack** `*` và `**`.
- Coi **hàm là một giá trị**: gán cho biến, truyền vào hàm khác như một tham số.
- Viết và dùng `lambda` cho những xử lý ngắn.
- Dùng `key=` của `sorted`, cùng `map`/`filter`, để biến đổi dữ liệu.
- Biết khi nào nên dùng `def` thay vì `lambda`.

## 🧩 Điều kiện cần
| Đã học ở | Dùng để |
|---|---|
| Bài 06 (Track 01) | `def`, tham số, tham số mặc định, `return`, scope |
| Bài 04, 05 (Track 01) | `if/else`, vòng lặp |
| Bài 07, 08 (Track 01) | list, dict `.items()`/`.get()`, set, unpack cặp giá trị |
| Bài 09 (Track 01) | phương thức chuỗi `.upper()`, `.strip()`, `.split()` |
| Bài 11 (Track 01) | `if` kiểm tra dữ liệu và `raise ValueError` |
| Bài 01 (Track 02) | comprehension để so sánh cách viết tương đương |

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
- Giải thích được `args` và `kwargs` **là kiểu gì** sau khi hàm được gọi.
- Tự viết một hàm nhận tham số tùy ý và một hàm nhận xử lý tùy ý qua `key`.
- Nói được một trường hợp `lambda` nên thay bằng `def` và vì sao.

## 🪄 Vì sao bài này xuất hiện lúc này
Bài 01 giúp bạn biến đổi **dữ liệu** gọn hơn. Bài này giải quyết phần còn lại: **tái sử dụng logic**. Khi bạn muốn một hàm làm việc với bao nhiêu tham số cũng được, hoặc muốn người gọi tự quyết định "sắp xếp theo tiêu chí nào", bạn cần hàm đối xử được với hàm như một giá trị. Đây là nền cho xử lý dữ liệu ở Bài 06 và testing ở Bài 11.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/01-10-2026/bai02.py`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` sau khi tự làm bài tập.
- Bài trước: [Bài 01 — Comprehensions](../01-comprehensions/README.md)
- Bài tiếp theo: [Bài 03 — Xử lý ngoại lệ nâng cao](../03-xu-ly-ngoai-le-nang-cao/README.md)
- Quay lại lộ trình: [Track 02 — Trung cấp](../../README.md)
