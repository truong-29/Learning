# Bài 04 — Cấu trúc dữ liệu

> Track: Nâng cao (Advanced) · Bài 04

## 🎯 Mục tiêu bài học
- Định nghĩa một cấu trúc bằng **tập thao tác + bất biến**, và viết được bất biến đó thành một câu trước khi viết code.
- Tự dựng và tự kiểm chứng: stack, queue, danh sách liên kết một đầu, cây nhị phân, đồ thị adjacency, và một **bảng băm có chuỗi bucket**.
- Nói được **chi phí đến từ cấu trúc nào**: vì sao `them_dau` của danh sách liên kết là `O(1)`, vì sao `ds[i]` của nó lại là `O(n)`, vì sao `deque` rẻ ở hai đầu mà đắt ở giữa.
- Hiểu `dict`/`set` ở mức cơ chế: băm → bucket → so sánh trong chuỗi; và hiểu vì sao **hàm băm tồi phá bỏ bảo đảm `O(1)`**.
- Nắm hợp đồng `__eq__`/`__hash__` của ngôn ngữ, và hai tai nạn kinh điển: hash không nhất quán với so sánh, key khả biến bị đổi sau khi chèn.
- Lắp cấu trúc của bạn vào **giao thức Python**: `__len__`, `__iter__`, `__contains__`, `__getitem__` — biết Python sẽ gọi cái nào, theo thứ tự nào, và fallback tốn gì.
- Biết khi nào **không** tự viết: cột "đừng tự viết" trong bảng mục 1.10 là một nửa mục tiêu của bài.

## 🧩 Điều kiện cần
Bài này giả định bạn đã dùng thành thạo `list`/`dict`/`set`/`deque`; thứ mới là **bên dưới** chúng.

| Đã học ở | Dùng để |
|---|---|
| Bài 07, 08 (Track 01) | list, dict, set, membership — chất liệu của mọi cấu trúc trong bài |
| Bài 04 (Track 02) | `__init__`, `self`, `__eq__`, `__repr__` — nền của `No`/`Node`/`BangBaTam` |
| Bài 07 (Track 02) | `__iter__`/`__next__`/`StopIteration`, và luật "iterator chỉ đi một lượt" |
| Bài 09 (Track 02) | `deque`, `Counter`, `defaultdict` — để **đối chiếu**, không để học lại |
| Bài 11 (Track 02) | test và docstring — bài này test bằng **bất biến**, không bằng ví dụ đẹp |
| Bài 01 (Track 03) | suy chi phí từ cấu trúc; amortized; thời gian vs bộ nhớ phụ |
| Bài 02 (Track 03) | đệ quy, base case, và giới hạn stack lời gọi — cây trong bài này là đệ quy thật |
| Bài 03 (Track 03) | `sorted`, `insort`, `bisect`, heap, tính ổn định — dùng để so sánh với cây và với dict |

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
- Với mỗi cấu trúc trong bài, bạn viết được **bất biến** của nó bằng một câu, và một test bắt được lỗi phá bất biến đó (gợi ý: đảo danh sách liên kết mà quên hoán vị `dau`/`duoi` là một test như vậy).
- Tự viết `BangBaTam` với `dat`/`lay`, chạy trên 1000 khóa với **hai** hàm băm khác nhau, và giải thích **1 572** so với **409 600** bằng phân bố bucket chứ không bằng "hash xịn hơn".
- Chỉ ra được `dict` tra nhanh vì **điều gì**, và nêu một tình huống dữ liệu thật mà `dict` của Python trả lời chậm như `list`.
- Giải thích vì sao hai object `==` nhau vẫn bị `set` coi là hai phần tử, và vì sao một key đổi thuộc tính sau khi chèn thì thành **dữ liệu ma**.
- Chọn đúng cấu trúc cho một bảng yêu cầu (thao tác + tần suất + bộ nhớ cho phép) và bảo vệ lựa chọn bằng `T(n)` tự viết.
- Làm xong tối đa bài bạn thấy vừa sức trong [Bài tập Dễ](bai-tap/de.md); các bài [Trung bình](bai-tap/trung-binh.md) và [Khó](bai-tap/kho.md) có thể làm dần trong vài buổi.

## 🪄 Vì sao bài này xuất hiện lúc này

Bài 09 (Track 02) đã cho bạn `deque`, `Counter`, `defaultdict` và hướng dẫn **chọn cái nào cho việc nào**. Bài đó trả lời câu "dùng gì"; bài này trả lời câu **"tại sao nó nhanh, và nó nhanh đến khi nào thì hết"**. Không có dòng nào ở đây trùng: bạn sẽ không viết thêm một `Counter(...)` nào, mà sẽ viết lại đúng thứ mà `dict` đang làm hộ bạn — bằng list của list, bằng một hàm băm do bạn chọn, và bằng con số so sánh do bạn đếm.

Bài 01 (Track 03) dạy bạn **đọc** chi phí; bài này đưa cho bạn thứ để đọc: một cây lệch 900 node, một bảng băm dồn 1000 khóa vào 3 bucket, một `in` âm thầm đi 999 bước. Nói cách khác, đây là bài đầu tiên mà bạn **tạo ra** dữ liệu để kiểm chứng lập luận của chính mình, thay vì nhận dữ liệu rồi phân tích.

Còn quan hệ với Bài 03 là quan hệ trực tiếp nhất: `bisect` cần cột **đã sắp và đứng yên**; cây là cách giữ trật tự khi dữ liệu **đổi liên tục**, và bảng băm là cách từ bỏ trật tự để lấy tốc độ tra. Ba khả năng đó — tìm theo thứ tự, tìm theo cấu trúc phân cấp, tìm theo dấu vết băm — là toàn bộ những gì một chương trình cần để "nhớ" dữ liệu. Bài 12 (Track 02) đã bắt bạn trộn chúng trong một project; ở đây bạn hiểu vì sao chúng trộn được.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/09-10-2026/bai04.py`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` **sau khi** bạn tự làm bài tập, không phải sau khi đọc lý thuyết.
- Bài trước: [Bài 03 — Sắp xếp & Tìm kiếm](../03-sap-xep-va-tim-kiem/README.md)
- Bài tiếp theo: [Bài 05 — Lập trình hàm & tối ưu bộ nhớ](../05-lap-trinh-ham-va-toi-uu-bo-nho/README.md) — bài này sẽ lấy đúng chỗ hỏng mà mục 1.4 để lại: mỗi node của bạn đang mang một `__dict__` riêng, và chi phí đó tăng theo số node chứ không phải theo dữ liệu.
- Quay lại lộ trình: [Track 03 — Nâng cao](../../README.md)
