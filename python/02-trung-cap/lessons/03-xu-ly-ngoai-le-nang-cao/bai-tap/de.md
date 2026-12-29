# Bài 03 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 03
> Độ khó: Dễ (Easy)

Mỗi bài tập trung một ý. Với bài "đoán trước", hãy viết đáp án ra trước khi chạy — đó là phần quan trọng của bài. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Ba cách đọc một object lỗi.** Cho ba dòng gây lỗi:
   ```python
   int("hello")
   ["a", "b"][5]
   {"ten": "An"}["tuoi"]
   ```
   Với mỗi dòng, viết một khối `try/except` nhỏ (mỗi dòng một lớp lỗi phù hợp) và in ra **cả ba**: `type(e).__name__`, `str(e)`, `e.args`. Ghi chú: với ba lỗi này, `str(e)` và `e.args[0]` có giống nhau không? `e.args` có mấy phần tử ở mỗi case?

2. **Đoán cây thừa kế.** Không chạy code, đoán `True`/`False` cho sáu biểu thức, sau đó kiểm chứng:
   ```python
   issubclass(ZeroDivisionError, ArithmeticError)
   issubclass(KeyError, IndexError)
   issubclass(LookupError, KeyError)
   issubclass(FileNotFoundError, OSError)
   issubclass(ValueError, Exception)
   issubclass(Exception, BaseException)
   ```
   Câu hỏi thêm: có hai biểu thức trong sáu cái trên là **đảo ngược** nhau. Chỉ ra cặp đó, và nói ngắn vì sao chiều của `issubclass` lại quan trọng khi bạn viết `except`.

3. **Thứ tự `except`.** Cho:
   ```python
   def mo(ten):
       try:
           open(ten)
       except OSError:
           return "loi he thong"
       except FileNotFoundError:
           return "thieu file"
   ```
   a) `mo("chac-chan-khong-ton-tai.txt")` trả về gì? Vì sao nhánh dưới im lặng?
   b) Sửa hàm **chỉ bằng cách đổi chỗ hai nhánh `except`** (không đổi nội dung, không thêm nhánh). Sau khi sửa, kết quả là gì?
   c) Nếu bạn muốn một nhánh **duy nhất** xử lý cả hai trường hợp trên, bạn bắt lớp nào?

4. **Exception của riêng bạn.** Viết `class LoiDangNhap(Exception)` với docstring mô tả khi nào nó được dùng (không cần `__init__`, không cần `pass`). Sau đó:
   - viết hàm `dang_nhap(ten, mat_khau)` raise `LoiDangNhap` khi `mat_khau` rỗng, kèm thông báo có chứa tên người dùng;
   - gọi hàm một lần đúng và một lần sai, bắt bằng `except LoiDangNhap as e` và in `type(e).__name__` cùng `e`.

5. **Giữ nguyên nhân bằng `from`.** Cho:
   ```python
   gia_vang = {"SJC": 78000000, "DOJI": 77900000}

   def bao_gia(ten):
       try:
           return gia_vang[ten]
       except KeyError:
           raise ValueError(f"Không có bảng giá cho '{ten}'")
   ```
   a) Gọi `bao_gia("PNJ")` trong `try/except ValueError as e` và in `str(e)`. Sau đó **bỏ khối `try/except` đi** để Python in traceback đầy đủ, và chép lại đúng dòng chữ Python viết **giữa** hai khối lỗi.
   b) Sửa thành `raise ... from e` (thêm `as e` ở `except KeyError`). Kiểm chứng bằng cách in `type(e.__cause__).__name__` — kết quả phải là tên của lỗi gốc.
   c) Làm lại câu (b) với `from None`. `e.__cause__` bây giờ là gì?
