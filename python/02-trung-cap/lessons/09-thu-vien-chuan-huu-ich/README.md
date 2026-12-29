# Bài 09 — Thư viện chuẩn hữu ích

> Track: Trung cấp (Intermediate) · Bài 09

## 🎯 Mục tiêu bài học
- Tính được khoảng thời gian bằng `datetime`/`timedelta`, và nói được vì sao **hai phép trừ** (`datetime - datetime` và `time - time`) không cùng số phận.
- Phân biệt mốc thời gian **naive** và **aware**: biết phép nào âm thầm cho kết quả sai, phép nào đập lại bằng `TypeError`.
- Chọn đúng công cụ đếm/gom nhóm: `Counter`, `defaultdict`, dict thường — và biết `defaultdict` **sửa** dict mỗi khi bạn đọc một key chưa có.
- Dùng `namedtuple` cho bản ghi gọn, và nói được cái giá phải trả so với class thường.
- Dùng `deque(maxlen=...)` cho "N phần tử gần nhất" mà không cần cắt list.
- Đọc `itertools.groupby`/`islice`/`pairwise`/`accumulate` đúng cách: sắp trước khi nhóm, dùng con-trỏ-con bên trong ngay khi còn sống.

## 🧩 Điều kiện cần
| Đã học ở | Dùng để |
|---|---|
| Bài 08 (Track 01) | dict, key/value, `.get()` — để thấy `Counter`/`defaultdict` thay đúng phần nào |
| Bài 07 (Track 01) | list, tuple, `append`; unpacking trong `for i, gia_tri in enumerate(...)` — `namedtuple` vẫn là tuple |
| Bài 02 (Track 02) | `sorted(key=)`, `lambda`, `max`/`min` — `groupby` và mọi phép sắp ở bài này dùng `key` |
| Bài 07 (Track 02) | iterator và luật "một lượt" — hầu hết thứ trong `itertools` là iterator |
| Bài 01 (Track 02) | generator expression — cách đưa dữ liệu vào `Counter(...)`/`sum(...)` |
| Bài 06 (Track 02) | JSON: dict → chuỗi — `_asdict()` nối thẳng vào đó |
| Bài 05 (Track 02) | `venv`/`pip` — trên Windows, `zoneinfo` cần thêm gói `tzdata` |
| Bài 03 (Track 02) | `TypeError` vs `ValueError` — hai kiểu lỗi điển hình của `datetime` |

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
- Chạy được đoạn tính giờ công (`datetime - datetime` → `total_seconds()`) trên dữ liệu của chính bạn, và giải thích được vì sao **không** cộng `timedelta(days=30)` rồi gọi là "sang tháng".
- Chỉ ra được bằng chứng: `Counter()["khong_co"]` trả `0` mà dict **không** mọc thêm key, còn `defaultdict(int)["khong_co"]` thì **có** — và cho biết hậu quả khi bạn in báo cáo.
- Sửa được một đoạn `groupby` trả về ba nhóm lẻ tẻ trên dữ liệu chưa sắp, và giải thích bằng một câu vì sao `sorted(..., key=...)` phải dùng **cùng** `key` với `groupby`.
- Viết `khoang_nghi(ca)` bằng `pairwise` mà không cần chỉ số `[i]` và `[i-1]`.

## 🪄 Vì sao bài này xuất hiện lúc này
Tám bài trước dạy bạn **tổ chức** code: hàm, module, dữ liệu, iterator, decorator. Nhưng dữ liệu thật có hai thứ bạn chưa từng xử lý tử tế: **thời gian** và **những thứ cần đếm**. Bạn đã viết tay `d[key] = d.get(key, 0) + 1` ở Bài 07 (vòng gom số liệu trong ví dụ log) và Bài 08 (decorator đếm số lần gọi, mục 1.9); `Counter` tồn tại đúng để xóa đoạn đó khỏi code của bạn. Và từ Bài 10 trở đi, mọi pipeline đều chạm chuỗi thời gian, ngày giờ, và câu hỏi "bao nhiêu lần". Đây là viên gạch cuối của phần công cụ: thư viện chuẩn — những module đã nằm sẵn trong Python, không cần `pip install`.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/05-10-2026/bai09.py`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` sau khi tự làm bài tập.
- Bài trước: [Bài 08 — Decorator & Closure](../08-decorator-va-closure/README.md)
- Bài tiếp theo (lộ trình): **Bài 10 — Regular Expression** (`re`)
- Quay lại lộ trình: [Track 02 — Trung cấp](../../README.md)
