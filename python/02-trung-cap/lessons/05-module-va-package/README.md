# Bài 05 — Module & Package

> Track: Trung cấp (Intermediate) · Bài 05

## 🎯 Mục tiêu bài học
- Chia một chương trình một file thành nhiều **module**, và nói được vì sao chỗ đó là chỗ nên cắt.
- Dùng được bốn kiểu `import`, chọn đúng kiểu thay vì dùng `from ... import *` cho nhanh.
- Giải thích được Python tìm file module ở đâu (`sys.path`) và đọc đúng lỗi `ModuleNotFoundError`.
- Viết `if __name__ == "__main__":` và nói được sự khác nhau giữa "chạy file" và "import file".
- Tổ chức một **package** có `__init__.py` và chạy nó bằng `python -m ...`.
- Tạo một `venv` để package của dự án này không lẫn với dự án khác.

## 🧩 Điều kiện cần
| Đã học ở | Dùng để |
|---|---|
| Bài 01 (Track 01) | đã biết chạy một file `.py` |
| Bài 06 (Track 01) | `def`, `return`, tham số — thứ mà module sẽ chứa |
| Bài 10 (Track 01) | `import json` — lần đầu bạn dùng module có thật |
| Bài 01, 02 (Track 02) | comprehension và `sorted(key=)` — bạn sẽ chuyển các hàm dùng hai thứ đó ra module |
| Bài 03 (Track 02) | cây exception: `ModuleNotFoundError` cũng nằm trên cây đó |
| Bài 04 (Track 02) | class và `super()` — một module thường là "một họ class" |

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
- Tự cắt một file ~60 dòng thành 2–3 module mà **không** phải đổi chỗ nào khác.
- Giải thích cho một người khác vì sao `python demo/main.py` lỗi mà `python -m demo.main` lại chạy.
- Chỉ ra được trong traceback của mình: Python đang load file nào, và vì sao nó chọn file đó.
- Làm một project chạy được trong `venv` riêng, kèm `requirements.txt`.

## 🪄 Vì sao bài này xuất hiện lúc này
Bốn bài trước làm cho code của bạn **đúng** và **Pythonic**. Từ bài này, vấn đề không còn là "hàm này viết thế nào" mà là "đặt nó ở đâu". Dự án thật có hàng chục file; nếu bạn không biết `import` thực sự làm gì, bạn sẽ mất hàng giờ vì những lỗi như "module có mà hàm không thấy" hay "code chạy khi tôi import". Đây cũng là bài đầu tiên bạn chạm vào **môi trường** (`venv`, `pip`) — thứ tách một người viết script khỏi một người làm dự án.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/05-10-2026/bai05/`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` sau khi tự làm bài tập.
- Bài trước: [Bài 04 — OOP nâng cao](../04-oop-nang-cao/README.md)
- Bài tiếp theo (lộ trình): **Bài 06 — Dữ liệu có cấu trúc** *(JSON, CSV)*
- Quay lại lộ trình: [Track 02 — Trung cấp](../../README.md)
