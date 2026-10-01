# Bài 04 — Lỗi thường gặp

> Track: Trung cấp (Intermediate) · Bài 04

## ⚠️ Lỗi thường gặp

Đoạn ❌ là **cố ý sai** (để đọc triệu chứng). Đoạn 🔧 là **chạy được nhưng sai thiết kế**.

---

### 1. Override `__init__` mà quên gọi `super().__init__(...)`

**Triệu chứng:** lỗi `AttributeError: 'VuongGiac' object has no attribute 'dai'` xuất hiện ở một dòng **không liên quan** tới chỗ bạn khai báo class.

```python
class HinhChuNhat:
    def __init__(self, dai, rong):
        self.dai = dai
        self.rong = rong

    def chu_vi(self):
        return 2 * (self.dai + self.rong)

# ❌ Cố ý sai: __init__ của cha bị ghi đè hoàn toàn, không được gọi
class VuongGiac(HinhChuNhat):
    def __init__(self, canh):
        self.canh = canh

h = VuongGiac(5)
# print(h.chu_vi())   # AttributeError — self.dai chưa từng tồn tại
```

**Vì sao sai:** `__init__` ở con **thay thế** chứ không "bổ sung". Toàn bộ phần khởi tạo của cha biến mất.

**Cách nghĩ để tự sửa:** nếu con cần **thêm** trường chứ không thay cách dựng object, hãy gọi `super().__init__(...)` với đúng những gì cha mong đợi, rồi mới gán phần riêng.

---

### 2. Gọi cha bằng tên class cứng

**Triệu chứng:** đổi tên class cha hoặc chèn một class trung gian là hàng loạt class con vỡ ra.

```python
class May:
    def __init__(self, cong_suat):
        self.cong_suat = cong_suat

class MayLuong(May):             # 🔧 Chạy được, nhưng gọi cha bằng tên cứng ở dòng dưới
    def __init__(self, cong_suat, so_luong_quat):
        May.__init__(self, cong_suat)
        self.so_luong_quat = so_luong_quat
```

**Vì sao sai:** `May.__init__(self, ...)` bỏ qua thứ tự mà Python dùng để tìm method (MRO). Với chuỗi thừa kế nhiều tầng hoặc nhiều cha, nó có thể gọi **trùng lặp** phần khởi tạo hoặc nhảy sai cấp.

**Cách nghĩ để tự sửa:** dùng `super().__init__(...)`. Nó luôn là "phiên bản cha kế tiếp đúng theo thứ tự", và không đổi khi bạn đổi tên class cha hay chèn thêm một class ở giữa.

---

### 3. Setter tự gọi chính nó — `RecursionError`

**Triệu chứng:** `RecursionError: maximum recursion depth exceeded` ngay khi tạo object hoặc gán giá trị.

```python
# ❌ Cố ý sai: gán self.tuoi bên trong setter của tuoi -> gọi lại chính nó
class NhanVien:
    def __init__(self, ten, tuoi):
        self.ten = ten
        self.tuoi = tuoi

    @property
    def tuoi(self):
        return self.tuoi          # cũng tự gọi!

    @tuoi.setter
    def tuoi(self, gia_tri):
        self.tuoi = gia_tri       # -> quay lại setter này -> lặp vô hạn
```

**Vì sao sai:** `self.tuoi` **luôn** đi qua property, không có cách "gán tắt". Cả chốt đọc lẫn chốt gán đều phải chạm tới một cái tên **khác**.

**Cách nghĩ để tự sửa:** dữ liệu thô nằm ở `self._tuoi`; setter ghi vào `_tuoi`, reader đọc từ `_tuoi`. Nếu bạn thấy `self.tuoi` xuất hiện **bên trong** thân `tuoi`, đó là dấu hiệu lỗi.

---

### 4. Dùng thuộc tính class làm chỗ chứa dữ liệu của từng object

**Triệu chứng:** thêm một bản ghi vào object này thì object **khác** cũng tự có.

```python
# 🔧 Sai thiết kế: lich_su là MỘT list duy nhất chia sẻ cho mọi tài khoản
class TaiKhoan:
    lich_su = []

    def __init__(self, chu):
        self.chu = chu

    def nap(self, so_tien):
        self.lich_su.append(so_tien)     # sửa list của CLASS

a = TaiKhoan("An")
b = TaiKhoan("Binh")
a.nap(100)
print(b.lich_su)   # [100] — đáng lẽ là []
```

**Vì sao sai:** thuộc tính class được **một lần** tạo ra và mọi instance dùng chung. `self.lich_su.append(...)` không gán gì cho `self` nên không tạo bản riêng — nó sửa trực tiếp list chung.

**Cách nghĩ để tự sửa:** thứ gì **thuộc về từng object** (lịch sử, danh sách, bộ đếm riêng) phải được tạo trong `__init__`: `self.lich_su = []`. Thuộc tính class chỉ dành cho giá trị **không đổi và giống nhau** (nhãn `loai`, hằng số, danh sách cho phép).

---

### 5. Viết `__eq__` bằng `is`

**Triệu chứng:** hai object cùng nội dung vẫn trả về `False`, nên "kiểm tra trùng" không bao giờ phát hiện trùng.

```python
class Diem:
    def __init__(self, toan, ly):
        self.toan, self.ly = toan, ly

    def __eq__(self, khac):
        # ❌ Cố ý sai: is so object, không so dữ liệu
        return self is khac

print(Diem(8, 7) == Diem(8, 7))   # False
```

**Vì sao sai:** `is` hỏi "có phải cùng một object trong bộ nhớ không". Hai object dựng riêng biệt dù y hệt dữ liệu vẫn là hai object.

**Cách nghĩ để tự sửa:** so **từng trường** (so cả tuple một lượt cho gọn) và đừng quên kiểm tra kiểu trước: nếu `khac` không cùng class, trả `NotImplemented` chứ đừng `self.toan == khac.toan` (sẽ `AttributeError` khi so với một số).

---

### 6. `__str__` quên `return`, hoặc trả về không phải chuỗi

**Triệu chứng:** `TypeError: __str__ returned non-string (type NoneType)`.

```python
# ❌ Cố ý sai: chỉ print, không return
class Sach:
    def __str__(self):
        print("Mot cuon sach")

str(Sach())   # TypeError
```

**Vì sao sai:** `print` chỉ in ra màn hình và cho lại `None`. `__str__` phải **trả về** chuỗi để Python dùng tiếp (khi `print(the)`, khi ghép f-string, khi ghi log).

**Cách nghĩ để tự sửa:** trong mọi magic method, tự hỏi "Python cần **giá trị** gì ở đây?" — không phải "mình muốn thấy gì trên màn hình".

---

### 7. Định nghĩa `__eq__` rồi đem object làm key dict

**Triệu chứng:** `TypeError: unhashable type: 'SinhVien'`.

```python
class SinhVien:
    def __init__(self, ma):
        self.ma = ma

    def __eq__(self, khac):
        return isinstance(khac, SinhVien) and self.ma == khac.ma

# anh = {SinhVien("A01"): "lop 10"}   # TypeError
```

**Vì sao sai:** khi bạn tự viết `__eq__`, Python **tắt** khả năng băm (hash) của class, vì nó không còn chắc chắn hai object bằng nhau sẽ nằm cùng một chỗ trong dict/set. Dict và set cần object **hash được**.

**Cách nghĩ để tự sửa:** ba lựa chọn — dùng **mã** (chuỗi/số) làm key thay vì object; định nghĩa thêm `__hash__` nhất quán với `__eq__` (hai object `==` nhau phải cho cùng hash); hoặc đừng định nghĩa `__eq__` nếu bạn không thật sự cần so theo dữ liệu. Với trình độ hiện tại, lựa chọn đầu tiên thường là lựa chọn đúng.

---

### 8. Chuỗi `if isinstance(...)` thay vì đa hình

**Triệu chứng:** mỗi lần thêm một loại mới, bạn phải sửa **mọi** chỗ có chuỗi `isinstance`, và quên một chỗ là sinh ra hành vi âm thầm sai.

*Mảnh code trích từ ngữ cảnh có sẵn `HangHoa`, `DichVu` và method `thanh_tien()` — **không chạy độc lập**, và đó không phải mục đích của đoạn này.*

```python
# 🔧 Sai thiết kế: logic giá nằm ngoài object
def tinh_thue(mon_hang):
    if isinstance(mon_hang, DichVu):
        return mon_hang.thanh_tien() * 0.05
    elif isinstance(mon_hang, HangHoa):
        return mon_hang.thanh_tien() * 0.10
    return 0
```

**Vì sao sai:** hàm này biết **danh sách các loại** — tức nó phải đổi mỗi khi danh sách loại đổi. Trong khi thông tin "loại này chịu thuế bao nhiêu" thuộc về chính loại đó.

**Cách nghĩ để tự sửa:** chuyển mỗi nhánh thành một method (`ty_le_thue()`) trong từng class; caller chỉ gọi `mon_hang.ty_le_thue()`. Khi đó thêm class mới = viết class mới, không sửa caller. `isinstance` vẫn còn đất dùng — khi bạn cần **chẩn đoán/ghi log** theo loại, hoặc cần xử lý một trường hợp ngoại lệ thật sự.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
