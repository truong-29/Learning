# Bài 05 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 05
> Độ khó: Khó (Hard)

Ba bài khó bằng **quyết định tổ chức** và **đọc nguyên nhân**, không bằng số dòng gõ. Bài 1 và bài 3 là bài thiết kế/chẩn đoán: phần được chấm là lời giải thích, không phải số file bạn tạo ra. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Thiết kế cấu trúc cho một app ghi chú chạy bằng lệnh.** Yêu cầu sản phẩm:
   - người dùng chọn việc bằng `input()` với ba lệnh: `them` (thêm ghi chú), `danh_sach` (liệt kê), `tim` (tìm theo từ khóa);
   - dữ liệu là một list các dict nằm trong bộ nhớ, đủ để chạy một phiên;
   - chạy bằng `python -m <package>.<module>` từ thư mục cha của package;
   - **ràng buộc chiều phụ thuộc**: module giữ dữ liệu và module tính toán **không được** import module in ấn; module in ấn không được gọi `input()`;
   - **ràng buộc sạch sẽ**: không có `print` nào chạy chỉ vì ai đó `import` module của bạn.
   - Trả lời 4 câu (3–5 câu mỗi ý, đây là phần được chấm):
     - Bạn chia mấy file, mỗi file có trách nhiệm gì, và ai được import ai? Vẽ quan hệ bằng mũi tên.
     - Chỉ ra **hai** chỗ bạn cố ý **không** tách ra thành module riêng dù "có thể tách", và nói rõ dấu hiệu nào sẽ khiến bạn phải tách sau này.
     - Nếu tuần sau thêm lệnh `xoa`, bạn phải sửa những file nào? Danh sách đó ngắn vì lý do gì?
     - Vì sao ràng buộc "module tính toán không import module in ấn" khiến việc **test** về sau dễ hơn? (Đừng trả lời "cho gọn"; nếu chưa chắc, hãy nêu giả thuyết của bạn.)

2. **Bốn cách chạy, bốn số phận khác nhau.** Một project có cây file:
   ```text
   du_an/
   ├── app.py
   ├── so.txt              (chứa ba dòng: 1, 2, 3)
   └── thu_muc/
       ├── __init__.py
       ├── tinh.py
       └── chay.py
   ```
   ```python
   # du_an/app.py
   from thu_muc.tinh import tong

   so = [int(x) for x in open("so.txt", encoding="utf-8").read().split()]
   print("tong:", tong(so))
   ```
   ```python
   # du_an/thu_muc/__init__.py
   """Package tính toán."""
   ```
   ```python
   # du_an/thu_muc/tinh.py
   def tong(danh_sach):
       return sum(danh_sach)
   ```
   ```python
   # du_an/thu_muc/chay.py
   from thu_muc.tinh import tong

   if __name__ == "__main__":
       print("tong cua 3 so le:", tong([1, 3, 5]))
   ```
   Bốn lần chạy và kết quả **thật**:

   | Cách chạy | Kết quả |
   |---|---|
   | A) đứng ở `du_an/`, `python app.py` | in `tong: 6` |
   | B) đứng ở `du_an/thu_muc/`, `python ../app.py` | `FileNotFoundError` với `'so.txt'` |
   | C) đứng ở `du_an/`, `python thu_muc/chay.py` | `ModuleNotFoundError: No module named 'thu_muc'` |
   | D) đứng ở `du_an/`, `python -m thu_muc.chay` | in `tong cua 3 so le: 9` |

   - Giải thích **từng** dòng A–D. Với mỗi dòng, nói rõ hai chuyện: Python tìm module từ đâu (`sys.path[0]` là gì ở lần chạy đó), và `open("so.txt")` được resolved theo cái gì.
   - B là trường hợp thú vị nhất: **cùng một lệnh** mà phần import thành công, phần đọc file lại lỗi. Điều đó chứng tỏ gì về hai thứ vừa nói ở câu trên?
   - Nêu **hai** cách để app chạy đúng mà không phụ thuộc việc người dùng đứng ở thư mục nào — không dùng thư viện ngoài, không dùng API chưa học (gợi ý: một cách thuộc về *quy ước chạy*, một cách thuộc về *dữ liệu đầu vào*).
   - Ghi chú: bạn sẽ in cái gì bằng `print(sys.path[0])` trong từng cách chạy A–D, và vì sao đó là công cụ chẩn đoán nhanh nhất?

3. **Mổ xẻ một project không chịu chạy.** Người khác để lại project như dưới đây. Bạn muốn, và chỉ cần, một kết quả: chạy `python -m quan_ly.chay` **từ thư mục chứa `quan_ly/`** in ra đúng hai dòng:
   ```text
   nap module chay
   tong quan: 60
   ```
   Cây file hiện tại:
   ```text
   du_an/
   ├── random.py
   └── quan_ly/
       ├── __init__.py
       ├── chay.py
       ├── thong_ke.py
       └── tien_ich.py
   ```
   ```python
   # du_an/quan_ly/__init__.py
   """Quan ly chi tieu."""
   ```
   ```python
   # du_an/random.py
   def mo_hanh():
       return "dang mo"
   ```
   ```python
   # du_an/quan_ly/chay.py
   from thong_ke import tong_quan

   print("nap module chay")
   DU_LIEU = [10, 20, 30]
   print("tong quan:", tong_quan(DU_LIEU))
   ```
   ```python
   # du_an/quan_ly/thong_ke.py
   import random

   from quan_ly.tien_ich import lam_tron

   print("thong_ke da nap")
   print("ranh ngau:", random.randint(1, 6))


   def tong_quan(danh_sach):
       return lam_tron(sum(danh_sach))
   ```
   ```python
   # du_an/quan_ly/tien_ich.py
   def lam_tron(x):
       return round(x / 10) * 10
   ```
   - Chạy thử theo đúng lệnh trên, đọc lỗi, sửa, chạy lại — cứ thế cho tới khi đạt kết quả mong muốn. Ghi lại **từng vòng**: lỗi bạn thấy → bạn nghi gì → bạn thử gì → kết quả.
   - Khi đã chạy được, trả lời 3 câu: (1) có bao nhiêu chỗ trong project này khiến nó không chạy ngay, và mỗi chỗ **biểu hiện** ra sao? (2) Chỗ nào trong số đó vẫn còn âm thầm sau khi đã hết lỗi (tức là "chạy được" nhưng chưa đúng ý)? (3) Nếu ai đó chạy `python quan_ly/chay.py` thì sao — bạn có cần sửa gì để họ nhận được thông báo dễ hiểu hơn không?
   - Nêu một thay đổi nhỏ trong **quy ước đặt tên** của project để lỗi kiểu "chạy `python quan_ly/chay.py`" không còn xảy ra nữa, và đánh đổi của nó.
