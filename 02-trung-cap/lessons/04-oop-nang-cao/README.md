# Bài 04 — OOP nâng cao

> Track: Trung cấp (Intermediate) · Bài 04

## 🎯 Mục tiêu bài học
- Tổ chức class theo **quan hệ kế thừa**: cái gì đặt ở class cha, cái gì override ở class con.
- Dùng `super()` để **dùng lại** phần khởi tạo của cha thay vì chép lại.
- Hiểu **đa hình**: một lời gọi, nhiều cách thực hiện tùy object.
- Định nghĩa `__str__`, `__repr__`, `__eq__` để object in ra và so sánh **theo dữ liệu**.
- Dùng `@property` để một thuộc tính có **kiểm tra hợp lệ** mà người dùng không phải gọi hàm setter.

## 🧩 Điều kiện cần
| Đã học ở | Dùng để |
|---|---|
| Bài 12 (Track 01) | `class`, `__init__`, `self`, method, giới thiệu kế thừa |
| Bài 06 (Track 01) | `def`, tham số, `return` |
| Bài 08 (Track 01) | dict và key của dict (liên quan tới `__eq__`) |
| Bài 11 (Track 01) + Bài 03 (Track 02) | `raise`, cây exception — bài này quay lại với exception **có dữ liệu** |
| Bài 01, 02 (Track 02) | comprehension, hàm nhận `key` |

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
- Giải thích được vì sao `super().__init__(...)` không phải là "gọi hàm trùng tên cho có".
- Viết được class con chỉ chứa **phần khác biệt** so với class cha.
- Làm cho hai object có dữ liệu giống nhau `==` trả về `True`, và giải thích được vì sao mặc định lại là `False`.

## 🪄 Vì sao bài này xuất hiện lúc này
Bài 12 (Track 01) giúp bạn **dựng** một class. Bài 03 vừa cho bạn thấy một cây exception — đó chính là kế thừa đang làm việc. Từ Bài 05 bạn bắt đầu chia chương trình thành nhiều file và xử lý dữ liệu thật; khi đó thứ cần không phải "biết viết class" mà là **biết đặt quan hệ giữa các class** để thêm loại mới không phải sửa toàn bộ code cũ.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/01-10-2026/bai04.py`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` sau khi tự làm bài tập.
- Bài trước: [Bài 03 — Xử lý ngoại lệ nâng cao](../03-xu-ly-ngoai-le-nang-cao/README.md)
- Bài tiếp theo (lộ trình): **Bài 05 — Module & Package** *(nội dung sẽ được soạn sau khi bạn học xong Bài 04)*
- Quay lại lộ trình: [Track 02 — Trung cấp](../../README.md)
