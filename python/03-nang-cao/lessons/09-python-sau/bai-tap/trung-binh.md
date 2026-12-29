# Bài 09 — Bài tập

> Track: Nâng cao (Advanced) · Bài 09
> Độ khó: Trung bình (Medium)

Ba bài yêu cầu bạn **dự đoán bằng thang ưu tiên**, rồi dùng đúng một phép đo để xác nhận hoặc buộc bạn sửa lại mô hình. Không bài nào bắt bạn nhớ pseudocode của `object.__getattribute__`. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **`property`, dict của instance, và kẻ thắng.** Cho:
   ```python
   class Hop:
       def __init__(self, r):
           self._r = r

       @property
       def r(self):
           return "property:" + str(self._r)
   ```
   - Dự đoán rồi chạy ba dòng: `h = Hop(1)`, `h.__dict__["r"] = 99`, `h.r`. Máy soạn bài: `property:1`.
   - Thêm một **data descriptor tự viết** (có `__set__`, nhân đôi giá trị khi ghi) đặt tên là `so`, và một **non-data descriptor** (chỉ `__get__`) tên `tam`. Với mỗi cái, ghi thẳng vào `h.__dict__[<tên>] = "manual"` rồi đọc. Lập bảng bốn cột: descriptor / có `__set__` không / giá trị đọc được sau khi ghi dict / kết luận tầng.
   - Viết **một bất biến** bằng một câu cho mỗi loại descriptor, dạng "nếu instance dict có khóa trùng tên thì …". Hai bất biến đó phải **khác nhau** — nếu bạn viết ra hai câu giống nhau thì chưa tìm ra chỗ khác biệt.
   - Câu phản biện: `h.r = 5` raise `AttributeError`. Lỗi này đến từ "property tự bảo vệ" hay từ chỗ `property` là data descriptor? Bảo vệ bằng cách chỉ ra đúng method của protocol chịu trách nhiệm.
   - Vì sao `hasattr(type(h).r, "__set__")` là một cách kiểm **hợp lệ** cho kết luận của bạn, và nó kiểm điều gì mà `repr(h.r)` không kiểm được?

2. **Method bị che, và bind đến từ đâu.** Cho:
   ```python
   class May:
       def __init__(self, t):
           self.t = t

       def mo_ta(self):
           return "may:" + self.t
   ```
   - Viết kết quả của: `type(May.mo_ta).__name__`, `type(m.mo_ta).__name__` với `m = May("x")`, và `m.mo_ta()`. Chạy kiểm.
   - Gán `m.mo_ta = lambda: "stub"` rồi gọi. Kết quả? Viết **hai** dòng lệnh: một dòng chứng minh bạn đã *ghi đè lên instance dict*, một dòng chứng minh class **không hề đổi**.
   - `m.mo_ta.__self__` tồn tại ở bản gốc; còn sau khi gán lambda thì có `__self__` không? Đo thật, rồi giải thích bằng đúng một câu về "ai là descriptor ở đây".
   - Bây giờ đổi: thêm `@property` tên `ten` (chỉ getter). Gán `m.ten = "y"` → đo kết quả. Vì sao hai case (method / property) cho số phận khác nhau của cùng một hành động "gán thuộc tính lên instance"? Trả lời bằng thang ưu tiên 1.4.
   - Thiết kế một **test stub** cho `mo_ta` mà không đụng tới class. Nói bằng một câu vì sao cách của bạn vẫn đúng nếu ai đó đổi method thành `classmethod` (gợi ý: không phải cách nào cũng đứng vững — kiểm bằng chạy).

3. **MRO, `super()`, và kẻ bị nhảy qua.** Cho kim cương:
   ```python
   class Nen:
       def __init__(self, **kw):
           print("Nen")
           super().__init__(**kw)


   class Doc(Nen):
       def __init__(self, **kw):
           print("Doc")
           super().__init__(**kw)


   class Dich(Nen):
       def __init__(self, **kw):
           print("Dich")
           super().__init__(**kw)


   class Cao(Doc, Dich):
       def __init__(self, **kw):
           print("Cao")
           super().__init__(**kw)
   ```
   - Viết `Cao()` và `Cao.__mro__` dưới dạng tên. Dự đoán **cả hai** trước khi chạy; máy soạn bài cho chuỗi `Cao → Doc → Dich → Nen` và MRO `['Cao', 'Doc', 'Dich', 'Nen', 'object']`. Nếu bạn đoán `Nen` chạy trước `Dich`, chỉ ra **điều gì** trong mô hình "cha của tôi" đã dẫn tới đoán sai đó.
   - Đổi `super().__init__(**kw)` trong `Doc` thành `Nen.__init__(self, **kw)` (với `Nen` là cha trực tiếp). Viết lại chuỗi in được và số dòng. Một class **biến mất** khỏi chuỗi — chứng minh bằng chính số dòng in ra, không bằng cách đọc code.
   - Giải thích bằng một câu vì sao **MRO vẫn không đổi** dù hành vi đổi: hai thứ đó là hai chuyện khác nhau.
   - `Cao(Dich, Doc)` cho MRO và chuỗi in khác gì `Cao(Doc, Dich)`? Đo cả hai, không lấy từ suy luận.
   - Câu thiết kế: bạn có bốn mixin (`Log`, `Dem`, `Chan`, `Doi`) và một class nền; muốn **mỗi mixin chạy đúng một lần** và theo thứ tự bạn kiểm soát được. Viết quy tắc bạn áp dụng cho từng `__init__` (hai điều kiện, dạng "gọi … và chấp nhận …"), rồi kiểm bằng cách đếm số lần in của mỗi tên. Máy soạn bài: một chuỗi dài 6 phần tử, `moi ten dung 1 lan: True`.
