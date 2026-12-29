# Bài 05 — Lập trình hàm & tối ưu bộ nhớ

> Track: Nâng cao (Advanced) · Bài 05

## 🎯 Mục tiêu bài học
- Phân biệt được hai kiểu hàm — **dựng rồi trả về** vs **sửa trạng thái chia sẻ** — và nói ra cái giá của từng kiểu bằng chi phí và bằng khả năng test, không bằng khẩu hiệu.
- Dùng bất biến như một ràng buộc thiết kế: khi nào "không đổi được" giúp lập luận đúng hơn, và rebuild đắt ở đâu (`O(k)` mỗi lần sửa).
- Chỉ ra được **ranh giới vật hóa** trong một pipeline: dòng nào đi qua `list(...)`, `sorted(...)`, `dict(...)` và cái giá trả bằng bộ nhớ phụ.
- Chứng minh bằng số rằng một đường ống giữ **số bản ghi sống không đổi** khi nguồn tăng, và hiểu vì sao `sys.getsizeof` **không** chứng minh được điều đó.
- Đọc đúng một con số byte: biết `sys.getsizeof` là phép đo **nông**, biết kết quả phụ thuộc implementation và lịch sử cấp phát, và không bao giờ biến nó thành hằng số trong test hay tài liệu.
- Dùng `__slots__` **có điều kiện**: bỏ được `__dict__` per-instance, biết bốn hệ quả (chặn tên chứ không chặn giá trị, không lan xuống subclass, xung đột class variable, hạn chế weakref), và biết khi nào không nên dùng.

## 🧩 Điều kiện cần
Bài này **không dạy lại** cơ chế generator, `map`/`filter`, Big-O hay cách dựng node — tất cả đã có. Thứ mới là câu hỏi "chi phí này nằm ở đâu".

| Đã học ở | Dùng để |
|---|---|
| Bài 07 (Track 02) | generator và cơ chế `yield`/`next` — ở đây chỉ hỏi pipeline **giữ bao nhiêu dòng sống** |
| Bài 02 (Track 02) | `lambda`, `map`/`filter` như công cụ viết gọn — **không** dạy lại |
| Bài 08 (Track 01), Bài 04 (Track 02) | dict/set làm khóa, `==` vs `is` — nền của mục "bản ghi bất biến dùng làm khóa" |
| Bài 01 (Track 03) | `T(n)`, bộ nhớ phụ, amortized — ngôn ngữ để đọc mọi con số trong bài này |
| Bài 04 (Track 03) | node `No` mang `__dict__`: món nợ mà mục 1.6 trả |
| Bài 03 (Track 03) | `sorted(...)` vật hóa và sắp `O(n log n)` — dùng để so với top-k chặn bộ nhớ |
| Bài 11 (Track 02) | docstring là hợp đồng + pytest (fixture, parametrize) — hai công cụ để dựng bằng chứng cho quyết định chọn biểu diễn; còn kiểu kiểm bằng **bất biến** thì Bài 03 và Bài 04 (Track 03) đã dùng trước đó |
| **Mục 1.2 của bài này** | giá trị mặc định là object tạo một lần lúc định nghĩa, và vì sao mutable thì tích lũy giữa các lời gọi — chưa bài nào cảnh báo, nên bài này tự chốt trước khi dùng ở bài Khó |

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
- Cho một pipeline 10 dòng, bạn chỉ được **đúng** chỗ vật hóa và nói được bộ nhớ phụ đổi từ cái gì sang cái gì.
- Giải thích được bằng một câu vì sao `sys.getsizeof(dict_của_tôi)` không đổi khi payload phình lên 100 000 lần, và vì sao đó **không phải** lỗi của `getsizeof`.
- Viết được một class `__slots__` và dự đoán đúng ba chuyện: `hasattr(o, "__dict__")`, phép gán nào raise, và subclass của nó có dict hay không — rồi chạy để tự kiểm.
- Với một hàm bất kỳ, trả lời được: nó sửa gì, ai còn giữ object đó, và nếu bỏ `__slots__`/thêm rebuild thì `T(n)` đổi ra sao.
- Không cần nhớ bất kỳ số byte nào: mọi kết luận trong bài phải đứng được khi đổi máy.
- Làm xong tối đa bài bạn thấy vừa sức trong [Bài tập Dễ](bai-tap/de.md); các bài [Trung bình](bai-tap/trung-binh.md) và [Khó](bai-tap/kho.md) có thể làm dần trong vài buổi.

## 🪄 Vì sao bài này xuất hiện lúc này

Bốn bài vừa rồi đã chạm rìa của chủ đề này nhưng chưa bao giờ đi vào giữa. Bài 07 (Track 02) cho bạn thấy generator **chạy lười** và đã có một **ví dụ trong phần lý thuyết** *đánh dấu từng dòng `[tang]`/`[chan]`* để nhìn thứ tự thực thi — đó là trục **thời gian**. Bài này đổi hẳn trục: cùng một đường ống, **bao nhiêu dòng đang nằm trong RAM cùng một lúc**, và `list(...)` đặt ở đâu sẽ phá con số đó.

Bài 01 (Track 03) dạy bạn nghi ngờ nhãn `O(1)`; bài này dạy bạn nghi ngờ cả một **con số đo được** — vì `getsizeof` nông hơn nó trông, và vì dict của một object không phải hằng số. Bài 04 (Track 03) để lại một món nợ cụ thể: mỗi node `No` mang một `__dict__` riêng, và bài đó nói thẳng "đó là thứ Bài 05 sẽ cắt". Ở đây món nợ được trả, kèm ba điều khoản mà Bài 04 chưa cần tới: subclass, xung đột class variable, và cái giá thiết kế của việc chốt tên thuộc tính.

Còn Bài 02 (Track 02) đã cho `map`/`filter`/`lambda` như công cụ viết gọn. Không có chỗ nào trùng: bài này không thêm hàm nào để gọi, mà thêm **một câu hỏi trước khi gọi** — hàm này có đang sửa thứ không thuộc về nó không? Đó cũng là câu hỏi mà Bài 06 sẽ bắt bạn trả lời bằng `Lock`: khi nhiều thread cùng ghi vào một chỗ, "sửa tại chỗ" không còn là phong cách, mà là bug.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/13-10-2026/bai05.py`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` **sau khi** bạn tự làm bài tập, không phải sau khi đọc lý thuyết.
- Bài trước: [Bài 04 — Cấu trúc dữ liệu](../04-cau-truc-du-lieu/README.md)
- Bài tiếp theo: [Bài 06 — Đồng thời (Concurrency)](../06-dong-thoi/README.md)
- Quay lại lộ trình: [Track 03 — Nâng cao](../../README.md)
