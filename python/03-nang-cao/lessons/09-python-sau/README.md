# Bài 09 — Python sâu

> Track: Nâng cao (Advanced) · Bài 09

## 🎯 Mục tiêu bài học
- Giải thích được mọi dấu chấm `obj.ten` bằng **một** cơ chế: tra trên type → đi qua descriptor → (nếu trượt) `__getattr__`.
- Phát biểu đúng quy tắc special-method lookup: phép **ẩn** (do cú pháp/builtin phát động) tra trên **type**, phép **tường minh** theo tra cứu thuộc tính thông thường — và dùng nó để giải thích hai hiện tượng "không hiểu nổi".
- Viết được một descriptor tối thiểu: `__get__` (kể cả ca `obj is None`), `__set__`, `__set_name__`; biết `__delete__` tồn tại và chuyện gì xảy ra khi không viết nó.
- Thuộc **bốn tầng** ưu tiên (data descriptor > instance dict > non-data descriptor > class attribute) và dùng nó để dự đoán trước khi chạy.
- Hiểu `property` và `__slots__` là hai ứng dụng của cùng một protocol, không phải hai tính năng rời rạc.
- Nói `self` đến từ đâu bằng `__get__` của function-descriptor, và kiểm bằng `__self__`/`__func__` thay vì bằng `repr`.
- Phân biệt `__getattr__` (fallback, an toàn) và `__getattribute__` (chặn mọi thứ, có bẫy đệ quy); viết được bản không tự gọi chính nó đến vô hạn.
- Đọc MRO như một **danh sách có thật** (`__mro__`) và giải thích vì sao `super()` hop tac còn gọi tường minh thì nhảy qua đầu bảng.
- Xếp ba class hook theo giá: `__init_subclass__` → class decorator → metaclass, và chỉ dùng metaclass khi hai cách đầu **thiếu** chứ không phải khi chưa thử.

## 🧩 Điều kiện cần
Bài này mở nắp cơ chế cho những thứ bạn đã **dùng** từ lâu. Không dạy lại:

| Đã học ở | Dùng để |
|---|---|
| Track 01 Bài 12, Bài 04 (Track 02) | class, `__init__`/`self`, kế thừa và `super()` — ở đây chỉ giải thích **vì sao** `super()` chạy được |
| Bài 04 (Track 02) | `@property` và ý tưởng "`super()` đi theo MRO" — bài này đo bằng kim cương và chỉ ra chỗ gọi tường minh phá vỡ thứ tự đó |
| Bài 08 (Track 02) | decorator (hàm nhận hàm, trả hàm) — bài này chỉ mở rộng đối tượng sang **class** |
| Bài 03 (Track 02), Bài 11 (Track 01) | `raise`, phân lớp exception — dùng để dựng "lỗi đúng loại" và vì sao `KeyError` ≠ `AttributeError` |
| Bài 05 (Track 03) | ba sự kiện đã đo của `__slots__` (không `__dict__`, `AttributeError` cho tên ngoài list, subclass mất hiệu lực) — ở đây có **cơ chế** |
| Bài 02 (Track 03) | `RecursionError` và giới hạn đệ quy — dùng để đọc đúng bản chất của bẫy `__getattribute__` |
| Bài 08 (Track 03) | "một object gọi được là đủ, không cần interface" — lý do bài này không cần `abc`/`Protocol` |
| Bài 11 (Track 02), Bài 05 (Track 03) | pytest để biến quy tắc thành assertion; `hasattr`/`getattr` đã được dùng trong Bài 05 (Track 03) để kiểm `__dict__` — ở đây dùng để kiểm **chính protocol** |

**Không cần** biết nội bộ CPython, cấp phát memory, hay tên hàm C nào thực hiện việc gì. Những tên dạng `member_descriptor` xuất hiện trong bài này đều bị dán nhãn **quan sát CPython**, không phải hợp đồng.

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
- Cho một hiện tượng "gán mà không ăn", bạn chỉ ra được nó thuộc tầng nào trong bốn tầng ưu tiên — trước khi chạy, và xác nhận bằng chạy sau đó.
- Viết được descriptor có `__set_name__` cho phép đổi tên thuộc tính trong source mà không phải sửa descriptor.
- Giải thích bằng một câu vì sao `len(o)` không đổi khi bạn gán `o.__len__`, và vì sao `o.__len__()` lại đổi.
- Nói được `self` đến từ đâu mà không cần nhắc tới địa chỉ trong `repr`, và kiểm bằng `__self__`/`__func__`.
- Chọn đúng `__getattr__` hay `__getattribute__` cho một nhu cầu cụ thể, và viết bản `__getattribute__` **không** tự đệ quy.
- Đọc MRO của một kim cương, chỉ ra class nào bị nhảy qua khi ai đó thay `super()` bằng lời gọi tường minh.
- Với một yêu cầu "lúc tạo class", chọn được trong ba hook và nói được mình **mất** gì nếu chọn bậc thấp hơn.
- Làm xong tối đa bài bạn thấy vừa sức trong [Bài tập Dễ](bai-tap/de.md); các bài [Trung bình](bai-tap/trung-binh.md) và [Khó](bai-tap/kho.md) có thể làm dần trong vài buổi.

## 🪄 Vì sao bài này xuất hiện lúc này

Bài 08 vừa kết luận rằng ở Python, "một object gọi được" thường đã là đủ — không cần interface. Câu hỏi hiển thị ngay sau đó là: **tại sao** một function đặt trên class lại tự biết nhận `self`? Tại sao `property` chặn được phép ghi? Tại sao `__slots__` biến một cái tên thành thứ gì đó vừa như attribute vừa như hàm? Ba câu trả lời đều nằm cùng một chỗ: **descriptor**. Bài này đặt đúng viên đá đó vào giữa lộ trình, vì nó là lần đầu "cú pháp" được giải thích bằng "giao thức" thay bằng "quy tắc ghi nhớ".

Đặt sau Bài 08 còn có một lý do khác: Bài 08 dạy bạn **nghi ngờ hình thức** (class ceremony, interface rỗng, Singleton). Metaclass — chủ đề mà roadmap bắt buộc phải có ở bài này — chính là hình thức dễ bị gọi tới quá sớm nhất trong số tất cả các hình thức. Học sinh đến metaclass *sau* khi đã tập từ chối nghi thức sẽ dùng nó đúng một lần cho đúng một việc; học sinh đến nó trước sẽ gắn `metaclass=` cho đủ mọi class trong module, kể cả những class không cần gì từ quá trình tạo class.

Và đặt trước Bài 10 vì lý do thực dụng: Bài 10 sẽ đo thời gian và bộ nhớ của code. Muốn đo đúng, bạn phải biết rằng `obj.ten` **không miễn phí** (chính Bài tập Khó 2 của bài này bắt bạn đo xem một `__getattribute__` chặn mọi thứ đếm cả những truy cập nội bộ tới mức nào), và rằng một số con số bạn thấy là đặc thù CPython chứ không phải định luật ngôn ngữ — đúng cái phân biệt mà Bài 05 đã tập dượt với `getsizeof`.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/25-10-2026/bai09.py`). Với mỗi dự đoán, ghi **cột đoán** và **cột đo** cạnh nhau.
- Đánh dấu `[x]` bài này trong `PROGRESS.md` **sau khi** bạn tự làm bài tập, không phải sau khi đọc lý thuyết.
- Khi gặp lỗi "gán không ăn", tra bằng ba câu: descriptor này có `__set__` không? tên đó có trong instance dict không? phép gọi là ẩn hay tường minh?
- Bài trước: [Bài 08 — Design Patterns](../08-design-patterns/README.md)
- Bài tiếp theo: [Bài 10 — Hiệu năng & Profiling](../10-hieu-nang-va-profiling/README.md)
- Quay lại lộ trình: [Track 03 — Nâng cao](../../README.md)
