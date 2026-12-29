# Bài 05 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 05
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý của bài này: import, tên module, `__name__`, `sys.path`, hay môi trường. Với bài "đoán trước", hãy viết đáp án ra giấy **trước** khi chạy — đó mới là phần luyện. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Ba kiểu gọi một hàm.** Tạo hai file cạnh nhau:
   ```python
   # tien_ich.py
   def tinh_tong(*so):
       return sum(so)


   def lam_tron(x):
       return round(x)
   ```
   Viết file `dung.py` dùng **cả ba** kiểu sau, mỗi kiểu một dòng gọi hàm thật sự:
   - `import tien_ich` rồi gọi qua tên module;
   - `import tien_ich as tv` (đổi tên) rồi gọi;
   - `from tien_ich import lam_tron` rồi gọi trực tiếp.
   - In thêm `tien_ich.__name__`. Theo bạn dòng đó in ra gì nếu file `dung.py` đang được chạy trực tiếp?
   - Ghi chú 2–3 câu: vì sao kiểu `from tien_ich import *` không được chọn ở đây?

2. **Đoán thứ tự in.** Ba file sau nằm cùng thư mục:
   ```python
   # menu.py
   print("nap menu")

   def hien_thi():
       print("hien_thi chay")
   ```
   ```python
   # tinh.py
   from menu import hien_thi

   print("nap tinh")
   hien_thi()
   ```
   ```python
   # app.py
   import tinh
   import menu

   menu.hien_thi()
   ```
   - Không chạy code: ghi ra **đúng thứ tự** các dòng mà `python app.py` in ra.
   - Chạy để kiểm tra. Ba câu hỏi: vì sao `"nap menu"` chỉ xuất hiện **một** lần dù có tới hai nơi nhắc tới `menu`? Vì sao nó lại in ra **trước** `"nap tinh"` trong khi `app.py` import `tinh` trước? Dòng in cuối cùng đến từ lời gọi nào?
   - Sửa `menu.py` theo một cách để `"nap menu"` **không** in ra nữa, và nói rõ cách sửa đó khác gì việc xóa dòng `print`.

3. **Module của bạn hay module chuẩn?** Một bạn học viên gặp:
   ```python
   import json

   print(json.load(open("du_lieu.json", encoding="utf-8")))
   ```
   ```text
   AttributeError: module 'json' has no attribute 'load'
   ```
   Cây thư mục của bạn ấy: `bai_tap/json.py`, `bai_tap/du_lieu.json`, `bai_tap/chay.py`.
   - Trả lời ba câu: Python đang nạp file nào? Dựa vào dấu hiệu nào trong cây file để nghi điều đó? Và `AttributeError` này **không** có nghĩa là gì?
   - Nêu cách sửa gọn nhất, và chỉ ra thêm một thứ trên đĩa cần xử lý sau khi đổi tên file (gợi ý: Python cất module đã nạp — xem lại mục 1.2 và [Lỗi thường gặp](../3-loi-thuong-gap.md) số 1).
   - Viết **một dòng code** giúp bạn ấy tự nhìn thấy nguyên nhân, không cần đoán.

4. **Sắp xếp quy trình môi trường.** Sáu dòng lệnh sau của một dự án bị **trộn thứ tự** (chúng chạy trên Windows, cmd.exe):
   ```text
   python -m pip install -r requirements.txt
   python -m venv .venv
   .venv\Scripts\activate.bat
   pip freeze > requirements.txt
   python app.py
   deact
   ```
   - Sắp lại thành thứ tự hợp lý cho tình huống: "dựng môi trường cho project mới, cài đúng bộ package của project, chạy app".
   - Một dòng trong số đó **không phải** lệnh hợp lệ của `venv`; chỉ ra dòng nào và sửa lại.
   - Ba câu hỏi ghi chú: lệnh nào tạo ra `.venv`? Lệnh nào **cần** chạy trước khi `pip install` có ý nghĩa "cài cho project này"? `requirements.txt` do ai định dạng — Python hay `pip`?

5. **Hai module đòi nhau — lỗi thay đổi theo chiều chạy.** Cho:
   ```python
   # tinh_thue.py
   from bao_cao import dong_gach


   def thue(tien):
       return tien * 0.1
   ```
   ```python
   # bao_cao.py
   from tinh_thue import thue


   def dong_gach():
       print("-" * 20)


   def in_ra(tien):
       dong_gach()
       print("thue:", thue(tien))
   ```
   - Chạy `python -c "import tinh_thue"`, rồi (ở lần chạy sau) `python -c "import bao_cao"`, đứng cùng thư mục với hai file. Hai thông báo lỗi **khác nhau**: chỉ ra trong mỗi chiều module nào "đang nạp dở" và tên nào bị đòi.
   - Đổi `bao_cao.py`: thay dòng đầu bằng `import tinh_thue` và sửa `in_ra` thành `print("thue:", tinh_thue.thue(tien))`. Chạy lại **cả hai chiều**. Chiều nào hết lỗi, chiều nào vẫn lỗi? Giải thích bằng một câu về **thời điểm tra tên** (lúc nạp hay lúc gọi), và vì sao đổi đúng một bên thì chưa đủ.
   - Đề xuất một cách sửa **triệt để hơn** bằng cách thêm file thứ ba: file đó chứa gì, và ai được phép import ai?
