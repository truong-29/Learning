# Bài 09 — Bài tập

> Track: Nâng cao (Advanced) · Bài 09
> Độ khó: Dễ (Easy)

Năm bài, mỗi bài kiểm **một** quy tắc: special method tra ở đâu, descriptor tối thiểu cần gì, `__set_name__` chạy lúc nào, `__getattr__` khác gì tra bình thường, và method bind ra sao. Không bài nào bắt thuộc lòng tên C function. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **`len` nhìn vào đâu.** Cho:
   ```python
   class Danh:
       def __init__(self):
           self.muc = [1, 2, 3]

       def __len__(self):
           return len(self.muc)
   ```
   - Không chạy: viết kết quả của ba dòng `len(d)`, `d.__len__()`, `type(d).__len__(d)` **sau** khi thực hiện `d.__len__ = lambda: 42`.
   - Chạy để kiểm. Máy soạn bài: `3 42 3`.
   - Đổi cách gán thành `type(d).__len__ = lambda self: 42` (đúng, nhưng ta **không làm thế** trong code thật). Kết quả ba dòng giờ là gì? Vì sao khác?
   - Trả lời bằng một câu: quy tắc nào phân biệt "gọi ẩn" và "gọi tường minh" — và vì sao quy tắc đó khiến việc gán dunder lên instance vô dụng chứ không phải "đôi khi không chạy"?

2. **Descriptor tối thiểu.** Cho một descriptor chỉ có `__get__`:
   ```python
   class Tam:
       def __get__(self, obj, objtype=None):
           return "gia-tri-tu-descriptor"


   class Co:
       x = Tam()
   ```
   - Đọc `Co().x` và `Co.x` — hai kết quả có giống nhau không? Viết lại `__get__` để phân biệt hai ca (`obj is None` là một trong hai ca đó).
   - Thêm một instance, rồi `c.x = 1`. Lần đọc tiếp theo trả gì, và **dòng nào** trong class của bạn đã không còn được hỏi thăm?
   - Nói descriptor này thuộc tầng nào của thang ưu tiên (mục 1.4), và thêm gì để nó thành tầng cao nhất.
   - Chạy để kiểm ba khẳng định trên. Ghi kết quả thật, không ghi kết quả bạn đoán.

3. **`__set_name__` chạy lúc nào.** Cho:
   ```python
   class Dem:
       def __set_name__(self, owner, name):
           print(f"set_name: {owner.__name__}.{name}")
           self.key = "_" + name

       def __get__(self, obj, objtype=None):
           return getattr(obj, self.key, 0)

       def __set__(self, obj, value):
           setattr(obj, self.key, value)


   class Phien:
       so_dang = Dem()
       so_kinh = Dem()


   p = Phien()
   p.so_dang = 2
   p.so_kinh = 5
   print(p.so_dang, p.so_kinh, sorted(p.__dict__))
   ```
   - Đếm số dòng `set_name:` được in ra, và nói **dòng code nào** in ra chúng (không phải dòng `print(p.so_dang...)`).
   - Vì sao `Dem` không cần ai truyền tên thuộc tính?
   - `sorted(p.__dict__)` cho gì? Suy ra từ cơ chế, rồi kiểm bằng chạy.
   - Nếu thay `__set__` bằng cách ghi thẳng vào dict của instance, kết quả đọc có đổi không? Đây là bài kiểm **tầng ưu tiên**, không phải bài kiểm trí nhớ.

4. **`__getattr__` hay tra bình thường.** Cho:
   ```python
   class GiaLo:
       def __init__(self, ten):
           self.ten = ten

       def __getattr__(self, name):
           return "khong-co:" + name


   g = GiaLo("a")
   ```
   - Viết kết quả: `g.ten`, `g.mau`, `hasattr(g, "kich_thuoc")`, `getattr(g, "kich_thuoc", "?")`. Chạy để kiểm.
   - `__getattr__` có chạy khi đọc `g.ten` không? Chứng minh bằng một dòng code thêm vào mà không đổi kết quả cuối.
   - Bỏ hẳn `__getattr__`: `hasattr(g, "kich_thuoc")` và `getattr(g, "kich_thuoc", "?")` cho gì? Lập bảng hai cột (có/không `__getattr__`) × hai dòng kiểm.
   - Nếu `__getattr__` raise `KeyError` thay vì `AttributeError` (mục 1 của Lỗi thường gặp), thì `hasattr` nói gì? Trả lời bằng **hai** kết quả đo được, không bằng cảm giác.

5. **Bind hay không bind.** Cho:
   ```python
   class May:
       def chay(self):
           return "chay"


   m = May()
   ```
   - Viết `type(May.chay).__name__` và `type(m.chay).__name__`. Chạy kiểm (máy soạn bài: `function method`).
   - `m.chay.__self__ is m` và `m.chay.__func__ is May.chay` cho gì? Hai dòng đó trả lời câu "self đến từ đâu"?
   - Gọi `May.chay(m)` và `m.chay()` — có cùng kết quả không? Suy ra gì về bản chất của `m.chay()`?
   - Gán `m.chay = lambda: "gia"` rồi gọi `m.chay()`. Vì sao được, trong khi gán lên một **property** thì `AttributeError` (mục 1.5)? Nói bằng ngôn ngữ tầng ưu tiên.
