# Bài 03 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 03
> Độ khó: Trung bình (Medium)

Các bài yêu cầu kết hợp nhiều nhánh `except`, lớp lỗi riêng và kiến thức Bài 01/02. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Đọc một dòng cấu hình: file thiếu khác với nội dung hỏng.** Cho:
   ```python
   class LoiCauHinh(Exception):
       """File cấu hình có nội dung không dùng được."""

   du_lieu_file = {
       "ok.txt": "80",
       "rong.txt": "",
       "chu.txt": "bat dau ngay",
   }
   ```
   `du_lieu_file` giả lập nội dung của ba file thật. Viết hàm `doc_cau_hinh(ten_file)`:
   - nếu `ten_file` **không có** trong `du_lieu_file` → chủ động `raise FileNotFoundError(...)` kèm tên file (đừng trả `None`);
   - nếu nội dung rỗng hoặc không đổi được thành số → ném `LoiCauHinh`, thông báo nêu rõ **tên file** và **nội dung đọc được**, và dùng `raise ... from` để giữ nguyên nhân `ValueError`;
   - nếu ổn → trả về số nguyên.
   Viết code gọi hàm với cả ba key của `du_lieu_file` cùng một key không tồn tại; mỗi lần gọi dùng `try/except` phân xử lý riêng `FileNotFoundError` và `LoiCauHinh`.
   Ghi chú: vì sao `du_lieu_file[ten_file]` và `int(noi_dung)` **không nên** nằm trong cùng một khối `try`?

2. **Báo cáo *mọi* lỗi của một bản ghi, không chỉ lỗi đầu tiên.** Viết hàm `tim_loi(ban_ghi, truong_bat_buoc)`:
   - `ban_ghi` là dict, `truong_bat_buoc` là list các tên trường;
   - hàm **không** ném lỗi; nó trả về **list thông báo** cho *tất cả* các trường bị thiếu hoặc có giá trị là `None`, theo đúng thứ tự trong `truong_bat_buoc`;
   - trả về list rỗng khi bản ghi hợp lệ.
   Cho:
   ```python
   hoa_don = {"ten": "Ao", "so_luong": None, "don_gia": 120000}
   bat_buoc = ["ten", "so_luong", "don_gia", "ma_giam_gia"]
   ```
   Kết quả phải có **đúng 2** thông báo, và bạn phải tự kiểm chứng bằng `len(...)`.
   - Sau đó viết `nap_hoa_don(ban_ghi, bat_buoc)` dùng `tim_loi`: nếu có lỗi thì ném `LoiDuLieu` (tự định nghĩa, kế thừa `Exception`) với thông báo **nối toàn bộ** các lỗi lại thành một chuỗi dễ đọc, còn nếu sạch thì trả về bản ghi.
   - Ghi chú: cách "gom hết lỗi rồi báo một lần" giúp gì cho người nhập dữ liệu so với `raise` ngay ở trường lỗi đầu tiên?

3. **`finally` và `return` — ai thắng.** Không chạy code, trả lời ba câu cho đoạn sau:
   ```python
   def demo(co_loi):
       try:
           if co_loi:
               1 / 0
           return "try"
       except ZeroDivisionError:
           return "except"
       finally:
           print("finally")

   def demo_dung_tinh():
       try:
           ket_qua = 1 / 0
       except ZeroDivisionError:
           return "except"
       finally:
           return "finally"
   ```
   a) `demo(False)` in ra gì và trả về gì?
   b) `demo(True)` in ra gì và trả về gì?
   c) `demo_dung_tinh()` trả về gì, và **vì sao** lại là giá trị đó — điều gì xảy ra với `return` trong `except`?
   Sau đó chạy để đối chiếu. Ghi chú lại chỗ bạn đoán sai; đó chính là chỗ dễ gây lỗi nhất của bài.
