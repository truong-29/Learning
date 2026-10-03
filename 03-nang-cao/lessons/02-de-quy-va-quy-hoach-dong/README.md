# Bài 02 — Đệ quy & Quy hoạch động

> Track: Nâng cao (Advanced) · Bài 02

## 🎯 Mục tiêu bài học
- Viết được một hàm đệ quy **có chủ đích**: nói ra base case, bước đệ quy, và đại lượng bảo đảm nó dừng.
- Giải thích được `RecursionError` bằng mô hình stack lời gọi, và vì sao nâng `sys.setrecursionlimit` không phải cách sửa bài toán.
- Nhận ra khi nào đệ quy là công cụ đúng (cấu trúc lồng, chia-để-trị, liệt kê khả năng) và khi nào vòng lặp rẻ hơn.
- Tự dựng được memoization bằng dict — và hiểu vì sao nó đã xuất hiện trong decorator `ghi_nho` ở Bài 08 (Track 02).
- Dùng đúng `functools.cache`/`lru_cache`: đọc `cache_info()`, biết `cache_clear()`, biết khi nào cache **trả lời sai**.
- Xác định **state** và **transition** của một bài toán nhỏ, đi từ đệ quy top-down sang bảng bottom-up, và thu nhỏ bộ nhớ khi làm được.

## 🧩 Điều kiện cần
Bài này **tự dạy đệ quy từ đầu** — bạn chưa cần từng viết hàm nào gọi chính nó.

| Đã học ở | Dùng để |
|---|---|
| Bài 06 (Track 01) | định nghĩa hàm, `return`, lời gọi hàm |
| Bài 05, 07 (Track 01) | `if/else`, vòng lặp, list và chỉ số |
| Bài 08 (Track 01) | dict: `key in d`, `d.get()`, `d[k] = …` — chính là nguyên liệu của memo |
| Bài 01 (Track 02) | comprehension và `sum(...)` trên một dãy |
| Bài 06 (Track 02) | dict/list lồng nhau trong JSON — dữ liệu của bài Trung bình 2 |
| Bài 07 (Track 02) | iterator và luật "một lượt" — vì sao stream không cho bạn quay lại bảng |
| Bài 08 (Track 02) | decorator `ghi_nho` (mục 1.9) và phạm vi của closure — chỗ memo của bạn được cất |
| Bài 01 (Track 03) | `O(2ⁿ)`, hằng số, bộ nhớ phụ: bài này dùng ngay để đọc số lời gọi |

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
- Với một bài toán cho trước, bạn viết được **ba câu** (state, transition, base case) **trước khi** viết code — và code sau đó khớp ba câu đó.
- Giải thích được vì sao `fib_quy(30)` cần hàng triệu lời gọi mà `fib_memo(30)` cần vài chục, bằng **số trạng thái phân biệt** chứ không bằng "nó nhớ".
- Chỉ ra được một hàm mà `@cache` đang trả lời sai vì kết quả phụ thuộc thứ ngoài tham số.
- Chuyển được một bài top-down có memo sang bảng bottom-up, rồi thu nhỏ bảng khi transition chỉ nhìn vài ô gần nhất — và nói được bài nào **không** cho phép làm thế.
- Làm xong tối đa bài bạn thấy vừa sức trong [Bài tập Dễ](bai-tap/de.md); các bài [Trung bình](bai-tap/trung-binh.md) và [Khó](bai-tap/kho.md) có thể làm dần trong vài buổi.

## 🪄 Vì sao bài này xuất hiện lúc này
Track 02 đã cho bạn hai mảnh của bức tranh này, nhưng **không bao giờ ghép chúng lại**. Bài 08 mục 1.9 đưa decorator `ghi_nho` — bạn dùng nó để *tăng tốc*, chứ chưa bao giờ phải trả lời câu hỏi vì sao hàm đó gọi lại chính nó hàng triệu lần. Bài 01 (Track 02) dạy `sum` và `sorted`; không có chỗ nào dạy bạn **một hàm tự gọi mình**.

Nên đây là bài duy nhất trong chặng này mở đầu bằng "viết lại từ đầu": Track 01 từng cho bạn `giai_thua(n)` và `fibonacci(n)` **bằng vòng lặp**, và nhiều người học đã tin rằng đó là cách duy nhất. Bài này lấy lại chính hai bài đó từ góc nhìn đệ quy, để bạn thấy hai cách viết của cùng một công thức cách nhau bao nhiêu lời gọi (đã đo: `F(30)` là 2 692 537 lời gọi so với 59).

Cũng ở đây, quy hoạch động mất hết vẻ bí hiểm: nó là *đệ quy + memo + một thứ tự tính do bạn chọn*. Cái mới so với Bài 08 là phải tự trả lời **state là gì** — thứ mà không decorator nào chọn hộ bạn được.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/05-10-2026/bai02.py`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` **sau khi** bạn tự làm bài tập, không phải sau khi đọc lý thuyết.
- Bài trước: [Bài 01 — Độ phức tạp & Big-O](../01-do-phuc-tap-va-big-o/README.md)
- Bài tiếp theo: [Bài 03 — Sắp xếp & Tìm kiếm](../03-sap-xep-va-tim-kiem/README.md)
- Quay lại lộ trình: [Track 03 — Nâng cao](../../README.md)
