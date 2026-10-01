# Bài 08 — Decorator & Closure

> Track: Trung cấp (Intermediate) · Bài 08

## 🎯 Mục tiêu bài học
- Giải thích được closure: hàm bên trong dùng tên của hàm bên ngoài như thế nào, và tên đó sống ở đâu.
- Dùng `nonlocal` đúng chỗ, và nói được vì sao chỉ **đọc** thì không cần.
- Thoát được bẫy "closure giữ biến, không giữ giá trị" trong vòng lặp.
- Viết decorator không tham số và decorator có tham số (ba tầng), luôn kèm `functools.wraps`.
- Đọc hiểu thứ tự `@` được áp dụng, và biết thứ tự đó thay đổi **những gì người khác nhận được**.
- Nhận ra khi nào decorator là công cụ sai (một chỗ dùng, hoặc trạng thái cần nhiều thao tác → class).

## 🧩 Điều kiện cần
| Đã học ở | Dùng để |
|---|---|
| Bài 06 (Track 01) | `def`, `return`, phạm vi biến (scope) — nền để hiểu closure |
| Bài 04 (Track 02) | `==` và `is` — để kiểm tra "hai closure có phải cùng một object" |
| Bài 02 (Track 02) | hàm là một giá trị, `*args`/`**kwargs`, `lambda`, `sorted(key=)` |
| Bài 03 (Track 02) | chọn lớp lỗi: `TypeError` vs `ValueError`, và "log rồi ném lại" |
| Bài 05 (Track 02) | code trong module chạy lúc `import` — decorator cũng vậy |
| Bài 07 (Track 02) | "gọi hàm không chạy thân hàm" — closure cũng có kiểu bất ngờ đó |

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
- Viết `tao_nhan(he_so)` và giải thích được vì sao nó vẫn nhớ `he_so` sau khi đã `return`.
- Tự viết một decorator có tham số mà **không** quên `return f(...)` và **không** quên `functools.wraps` — bằng cách in `__name__` và kết quả để kiểm chứng.
- Chỉ ra được một chỗ trong code của chính bạn mà decorator làm người đọc phải nhảy ba tầng để hiểu, và nói vì sao bạn vẫn giữ nó (hoặc bỏ nó).

## 🪄 Vì sao bài này xuất hiện lúc này
Ở Bài 02 bạn đã truyền hàm như một giá trị, nhưng mới chỉ theo một chiều: đưa hàm **vào**. Chiều còn lại — hàm sinh ra hàm — là thứ bạn cần cho closure và decorator. Đây cũng là viên gạch cuối của Track 02 trước khi sang thư viện chuẩn: sau bài này, bạn đọc được code thật (retry, cache, đăng ký lệnh, kiểm tham số) mà không thấy "phép màu". Lưu ý nhỏ: chữ "trang trí" trong kỹ thuật *decorate–sort–undecorate* ở Bài 02 **không** phải Decorator của bài này (mục 1.11 giải thích sự trùng tên).

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/05-10-2026/bai08.py`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` sau khi tự làm bài tập.
- Bài trước: [Bài 07 — Iterator & Generator](../07-iterator-va-generator/README.md)
- Bài tiếp theo (lộ trình): **Bài 09 — Thư viện chuẩn hữu ích** (`datetime`, `collections`, `itertools`) — *(nội dung sẽ được soạn sau khi bạn học xong Bài 08)*
- Quay lại lộ trình: [Track 02 — Trung cấp](../../README.md)
