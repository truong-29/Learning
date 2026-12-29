# Bài 04 — Kiến thức cơ bản

> Track: Trung cấp (Intermediate) · Bài 04

## 📖 1. Kiến thức cơ bản

### 1.1. Nhắc lại nhanh: class là khuôn, object là bản

```python
class HocSinh:
    def __init__(self, ten, diem):
        self.ten = ten          # thuộc tính (attribute)
        self.diem = diem

    def gioi_thieu(self):       # method
        return f"{self.ten} đạt {self.diem} điểm"

an = HocSinh("An", 8.5)
print(an.gioi_thieu())           # An đạt 8.5 điểm
```

`self` là object đang được gọi. Phần này đã chắc ở Bài 12 (Track 01); bài hôm nay bắt đầu từ câu hỏi: *khi có hai loại gần giống nhau, ta trùng đi đâu?*

### 1.2. Kế thừa: đặt phần chung ở cha, phần riêng ở con

```python
class DongVat:
    def __init__(self, ten, chan):
        self.ten = ten
        self.chan = chan

    def di_chuyen(self):
        return f"{self.ten} di bang {self.chan} chan"

# class Con(Me) — Con nhận toàn bộ method của Me
class Cho(DongVat):
    def keu(self):
        return "Gâu gâu!"

class Ca(DongVat):
    def di_chuyen(self):                 # OVERRIDE: thay cách thực hiện
        return f"{self.ten} boi"

muou = Cho("Mực", 8)
print(muou.di_chuyen())   # Mực di bang 8 chan — dùng method của cha
print(muou.keu())         # Gâu gâu!           — method riêng của con
print(Ca("Cá", 0).di_chuyen())   # Cá bơi      — bản override
```

Ba điều cần nhớ:
1. Con **không cần viết lại** những gì cha đã làm đúng.
2. Con **override** khi hành vi của nó thực sự khác.
3. Cha **không biết** về method con thêm sau này: `DongVat` không có `keu()`.

### 1.3. `super()` — gọi tiếp phiên bản của cha

Khi con cần **bổ sung** chứ không thay thế phần khởi tạo:

```python
class HinhChuNhat:
    def __init__(self, dai, rong):
        self.dai = dai
        self.rong = rong

    def dien_tich(self):
        return self.dai * self.rong

class VuongGiac(HinhChuNhat):
    def __init__(self, canh):
        super().__init__(canh, canh)      # cha lo phần dai/rong
        self.ten_hinh = "Vuông"           # con lo phần riêng

h = VuongGiac(5)
print(h.dien_tich())   # 25 — dùng lại method của cha, không viết gì thêm
print(h.dai, h.rong)   # 5 5
```

Vì sao dùng `super()` mà không viết `HinhChuNhat.__init__(self, canh, canh)`?

- `super()` là **"phiên bản cha của chính class này"**, nên khi bạn đổi tên class cha hoặc chèn thêm một class ở giữa, code con **không phải sửa**.
- Với chuỗi class dài, `super()` đi theo đúng thứ tự Python tính (MRO), còn gọi thẳng tên class thì bỏ qua thứ tự đó.
- Nó ngắn và nói đúng ý: "cha làm phần của cha, tôi làm phần còn lại".

### 1.4. `super()` khi override method (không chỉ `__init__`)

```python
class MayCu:
    def __init__(self, cong_suat):
        self.cong_suat = cong_suat

    def mo_tai(self):
        return f"Mở máy {self.cong_suat}W"

class MayTuLanh(MayCu):
    def __init__(self, cong_suat, the_tich):
        super().__init__(cong_suat)
        self.the_tich = the_tich

    def mo_tai(self):
        # super() gọi bản của cha, rồi con NỐI THÊM phần riêng
        return super().mo_tai() + f" · tủ {self.the_tich}L"

print(MayTuLanh(120, 300).mo_tai())
# Mở máy 120W · tủ 300L
```

Đây là kiểu **"mở rộng, không thay thế"**: con giữ hành vi của cha và bổ sung. Nhờ vậy phần mô tả công suất chỉ được viết **một lần**, ở cha.

### 1.5. Đa hình: một lời gọi, nhiều cách thực hiện

```python
class HangHoa:
    def __init__(self, ten, don_gia, so_luong):
        self.ten, self.don_gia, self.so_luong = ten, don_gia, so_luong

    def thanh_tien(self):
        return self.don_gia * self.so_luong

class DichVu:
    def __init__(self, ten, so_gio, don_gia_gio):
        self.ten, self.so_gio, self.don_gia_gio = ten, so_gio, don_gia_gio

    def thanh_tien(self):
        return self.so_gio * self.don_gia_gio

hoa_don = [HangHoa("Ao", 120000, 2), DichVu("Giat", 1, 50000), HangHoa("Quan", 90000, 1)]

for mon in hoa_don:
    print(f"{mon.ten}: {mon.thanh_tien()}")

tong = sum(mon.thanh_tien() for mon in hoa_don)
print(tong)   # 380000
```

`HangHoa` và `DichVu` **không liên quan họ hàng**, nhưng cùng trả lời được một câu hỏi `thanh_tien()`. Vòng lặp không cần biết đang làm việc với loại nào — đó là đa hình, và nó chính là lý do bạn **không** phải viết `if isinstance(...)`.

### 1.6. `isinstance()` — khi nào cần thật sự phân biệt

*Dùng lại hai class `HangHoa`, `DichVu` và danh sách `hoa_don` từ mục 1.5 — đoạn này **không chạy độc lập**.*

```python
for mon in hoa_don:
    if isinstance(mon, DichVu):
        print(f"{mon.ten}: theo giờ")
```

- `isinstance(x, A)` đúng khi `x` là instance của `A` **hoặc của một class con của `A`**.
- Dùng khi hành vi **thực sự khác nhau** (in theo định dạng khác, thống kê riêng).
- Nếu bạn thấy mình viết chuỗi `if isinstance(...) / elif isinstance(...)` để tính toán, gần như chắc chắn phần đó nên nằm **trong từng class**.

Cây exception ở Bài 03 hoạt động đúng bằng cơ chế này: `except LoiNhap` bắt được `LoiDinhDang` vì `isinstance(loi_thuc_te, LoiNhap)` là `True`.

### 1.7. Magic methods — để object cư xử như dữ liệu của Python

#### `__str__` — cái người dùng nhìn thấy

```python
class Sach:
    def __init__(self, ten, nam):
        self.ten, self.nam = ten, nam

    def __str__(self):
        return f"{self.ten} ({self.nam})"

s = Sach("Dế Mèn", 1941)
print(s)              # Dế Mèn (1941)
print(str(s))         # Dế Mèn (1941)
```

Không có `__str__`, `print(s)` in ra `<...object object at 0x...>` — vô dụng với người đọc.

#### `__repr__` — dấu vết để lập trình viên debug

```python
class Sach:
    def __repr__(self):
        return f"Sach({self.ten!r}, {self.nam!r})"
```

Quy ước: `__str__` cho **người dùng**, `__repr__` cho **nhà phát triển** (nên trông giống code dựng lại được object). Khi thiếu `__str__`, Python dùng `__repr__` thay — nên nếu chỉ muốn định nghĩa một cái, hãy định nghĩa `__repr__`.

#### `__eq__` — so sánh theo dữ liệu

```python
class Diem:
    def __init__(self, toan, ly, hoa):
        self.toan, self.ly, self.hoa = toan, ly, hoa

    def __eq__(self, khac):
        if not isinstance(khac, Diem):
            return NotImplemented
        return (self.toan, self.ly, self.hoa) == (khac.toan, khac.ly, khac.hoa)

print(Diem(8, 7, 6) == Diem(8, 7, 6))   # True — nhờ __eq__
```

Hai điểm quan trọng:

1. **Mặc định** `==` so sánh **identity** (hai object cùng dữ liệu vẫn `False`).
2. `return NotImplemented` (khác `NotImplementedError`!) nghĩa là "tôi không so sánh được với loại này" — Python sẽ thử cách của vế bên phải, và cuối cùng cho `False` thay vì crash. Trả về `False` thẳng tay sẽ bỏ lỡ cơ hội đó.

### 1.8. `@property` — thuộc tính có gác cổng

Bài toán: bạn muốn `tuoi` **không bao giờ** vượt ngoài khoảng cho phép, nhưng người dùng vẫn quen viết `nv.tuoi = 25`.

```python
class NhanVien:
    def __init__(self, ten, tuoi):
        self.ten = ten
        self.tuoi = tuoi          # đi qua setter bên dưới, không phải gán thô

    @property
    def tuoi(self):
        return self._tuoi

    @tuoi.setter
    def tuoi(self, gia_tri):
        if isinstance(gia_tri, bool) or not isinstance(gia_tri, int):
            raise TypeError(f"tuoi phai la so nguyen, nhan duoc {type(gia_tri).__name__}")
        if gia_tri < 18 or gia_tri > 60:
            raise ValueError(f"tuoi phai trong 18..60, nhan duoc {gia_tri}")
        self._tuoi = gia_tri      # dữ liệu thật nằm ở biến đệm

n = NhanVien("An", 25)
print(n.tuoi)        # 25 — đọc như thuộc tính thường
n.tuoi = 30          # OK
# n.tuoi = 7         # ValueError: tuoi phai trong 18..60, nhan duoc 7
# n.tuoi = "25"      # TypeError: tuoi phai la so nguyen, nhan duoc str
```

Hai lỗi bị comment lại ở trên **không phải cùng một loại vấn đề**, và bài này giữ đúng quy tắc đã học ở Bài 03 mục 1.4: **sai kiểu** → `TypeError`, **đúng kiểu nhưng sai giá trị/khoảng** → `ValueError`. Nếu bạn gom cả hai vào một `ValueError`, người gọi sẽ không thể viết `except TypeError` cho tình huống "đổi lại dữ liệu từ chỗ khác" và `except ValueError` cho tình huống "dữ liệu ngoài khoảng cho phép".

Chú ý `isinstance(gia_tri, bool)` đứng **trước**: trong Python, `bool` là class con của `int`, nên `isinstance(True, int)` trả về `True` — nếu không chặn trước thì `nv.tuoi = True` sẽ được chấp nhận và trở thành tuổi **1**. Đây là ví dụ cụ thể cho nguyên tắc ở Bài 03: khi một kiểu con không có nghĩa với nghiệp vụ của bạn, hãy loại nó ra trước khi kiểm tra khoảng.

Cơ chế:
- `@property` biến một method thành **chốt đọc**;
- `@ten.setter` gắn **chốt gán**;
- dữ liệu thật nằm trong `self._tuoi` (gạch dưới đầu = "dùng nội bộ"). Nếu bạn gán `self.tuoi = ...` **bên trong setter**, đó lại là một phép gán → gọi lại setter → **lặp vô hạn**. Đây là lỗi phổ biến nhất của `@property`.

Điểm tinh vi: `__init__` cố tình ghi `self.tuoi = tuoi` (không phải `self._tuoi = tuoi`) để **luật được áp dụng ngay từ lúc tạo object**.

### 1.9. Tóm tắt quyết định thiết kế

| Việc cần làm | Cách chọn |
|---|---|
| Hai class trùng 80% hành vi | class cha giữ phần chung, con chỉ ghi phần khác |
| Con giữ hành vi cha và bổ sung | override + `super().ten_method()` rồi nối thêm |
| Caller gọi chung cho nhiều loại | đặt cùng tên method (đa hình), không `isinstance` |
| Người dùng cần đọc object | `__str__` |
| Hai object bằng nhau theo dữ liệu | `__eq__` (+ cân nhắc `__hash__` khi dùng làm key) |
| Một trường phải hợp lệ mọi lúc | `@property` + setter |

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md)
