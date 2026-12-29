# Bài 07 — Iterator & Generator

> Track: Trung cấp (Intermediate) · Bài 07

## 🎯 Mục tiêu bài học
- Phân biệt **iterable** (thứ duyệt được) và **iterator** (cái đang duyệt), và nói được vì sao khác biệt đó quyết định bộ nhớ.
- Viết được một iterator bằng class (`__iter__`, `__next__`, `StopIteration`) và bằng `yield`.
- Dùng đúng `next(it)`, `next(it, default)`, `iter()` và `iter(callable, sentinel)`.
- Nối được 2–3 generator thành pipeline và **giải thích bằng chứng** rằng nó lười.
- Nhận ra bốn cách "generator không chạy" và biết khi nào **không** nên dùng generator.

## 🧩 Điều kiện cần
| Đã học ở | Dùng để |
|---|---|
| Bài 05 (Track 01) | `for`, `while`, `break`, `continue` |
| Bài 06 (Track 01) | `def`, `return` — để so với `yield` |
| Bài 07 (Track 01) | `enumerate`, chỉ số, `sum()` |
| Bài 10 (Track 01) + Bài 06 (Track 02) | `with open(...)`, `for dong in f`, CSV/JSON |
| Bài 11 (Track 01) + Bài 03 (Track 02) | `try/except` — và `StopIteration` cũng là một exception |
| Bài 01 (Track 02) | generator expression (mục 1.7 bài đó) — bài này mở tung cái máy đó |
| Bài 02 (Track 02) | hàm là giá trị, `sorted(key=)` cho top-N |
| Bài 04 (Track 02) | `__init__`, `self`, magic method — để viết `__iter__`/`__next__` |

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
- Giải thích được vì sao `list(may)` rồi `list(may)` lần hai cho `[]`, mà `list(ds)` thì không.
- Tự viết một generator function và chỉ ra **đúng** thời điểm thân hàm bắt đầu chạy.
- Nói được một tình huống cụ thể mà generator làm chương trình **chậm hơn hoặc khó đọc hơn** list.

## 🪄 Vì sao bài này xuất hiện lúc này
Sáu bài đầu cho bạn viết đúng, gọn, có cấu trúc, và xử lý dữ liệu thật. Nhưng ở Bài 06 bạn đã vô tình chạm trần: `list(csv.reader(f))` nạp cả file vào RAM. Generator là cách Python trả lời cho câu "làm sao xử lý dữ liệu lớn hơn bộ nhớ?" — và nó cũng là viên gạch mà Bài 08 (decorator & closure) sẽ xây lên: một decorator là một hàm sinh ra hàm, còn `yield` là một hàm sinh ra *từng phần tử một*. Hiểu máy duyệt ở bài này sẽ khiến Bài 08 không còn là phép màu.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/05-10-2026/bai07.py`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` sau khi tự làm bài tập.
- Bài trước: [Bài 06 — Dữ liệu có cấu trúc](../06-du-lieu-co-cau-truc/README.md)
- Bài tiếp theo (lộ trình): **Bài 08 — Decorator & Closure**
- Quay lại lộ trình: [Track 02 — Trung cấp](../../README.md)
