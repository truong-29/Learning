# Bài 04 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 04
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý của bài. Với bài "đoán trước", hãy viết đáp án ra trước khi chạy. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Kế thừa và override.** Cho sẵn:
   ```python
   class MonNuong:
       thoi_gian = 30            # phút

       def huong_dan(self):
           return f"Nuong {self.thoi_gian} phut"

   class BanhMi(MonNuong):
       thoi_gian = 8

   class BanhNuong(MonNuong):
       def huong_dan(self):
           return super().huong_dan() + ", trở mặt giữa chừng"
   ```
   Không chạy code, viết ra kết quả của `BanhMi().huong_dan()` và `BanhNuong().huong_dan()`. Sau đó chạy để đối chiếu. Câu hỏi: `BanhMi` **không** định nghĩa `huong_dan` — vì sao vẫn gọi được? Và vì sao `BanhMi.thoi_gian` thành 8 mà chuỗi lại dùng 8?

2. **`super().__init__`.** Cho:
   ```python
   class May:
       def __init__(self, cong_suat):
           self.cong_suat = cong_suat

       def mo(self):
           return f"Máy {self.cong_suat}W đang chạy"
   ```
   Viết `class MaySay(May)` nhận thêm tham số `khoi_luong` và **dùng `super()`** để cha lo phần `cong_suat`. Sau đó cho `MaySay` có method `mo()` trả về chuỗi của cha nối thêm `, sấy {khoi_luong} kg`. Gọi thử và in kết quả.

3. **`@property` chặn giá trị hỏng.** Cho:
   ```python
   class Cang:
       def __init__(self, do_cao_met):
           self.do_cao_met = do_cao_met

       @property
       def do_cao_met(self):
           return self._do_cao_met

       @do_cao_met.setter
       def do_cao_met(self, gia_tri):
           if gia_tri < 0:
               raise ValueError(f"do_cao khong am, nhan duoc {gia_tri}")
           self._do_cao_met = gia_tri
   ```
   a) `Cang(5)` có chạy không? `Cang(-1)` thì sao, và lỗi phát sinh **ở dòng nào** của đoạn code trên?
   b) Viết thêm một lớp kiểm tra nữa: chiều cao phải **dưới 120**, rồi kiểm chứng bằng hai phép tạo object.
   c) Nếu `__init__` được sửa thành `self._do_cao_met = do_cao_met`, điều gì thay đổi? Giải thích bằng một câu.

4. **`__str__` cho người đọc.** Cho:
   ```python
   class HopQua:
       def __init__(self, loai, khoi_luong_gr):
           self.loai = loai
           self.khoi_luong_gr = khoi_luong_gr
   ```
   a) In một object và ghi lại chính xác những gì Python in ra khi **chưa** có `__str__`.
   b) Viết `__str__` để `print(HopQua("Xoai", 500))` cho ra `HopQua(loai='Xoai', khoi_luong=500g)`.
   c) Dùng object đó bên trong một f-string: `f"Hộp: {hop}"`. Kết quả có dùng `__str__` của bạn không? Vì sao?

5. **`==` và `is` — hai câu hỏi khác nhau.** Cho:
   ```python
   class ToaDo:
       def __init__(self, x, y):
           self.x = x
           self.y = y
   ```
   a) Không chạy code, đoán: `ToaDo(1, 2) == ToaDo(1, 2)` và `a is b` (với `a = ToaDo(1, 2); b = ToaDo(1, 2)`). Giải thích.
   b) Thêm `__eq__` so theo `(x, y)` và chạy lại. Giải thích ngắn vì sao kết quả đổi.
   c) Với `d = {ToaDo(1, 2): "điểm A"}` — thêm `__eq__` **đã đủ** để tra cứu bằng `d[ToaDo(1, 2)]` không? Chạy thử và cho biết chuyện gì xảy ra.
