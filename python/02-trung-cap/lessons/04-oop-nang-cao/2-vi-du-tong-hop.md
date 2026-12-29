# Bài 04 — Ví dụ minh họa tổng hợp

> Track: Trung cấp (Intermediate) · Bài 04

## 💡 Ví dụ minh họa tổng hợp

Hệ thẻ khách hàng của một cửa hàng. Class cha giữ luật chung, class con chỉ khai phần khác biệt; giá giảm được tính bằng **đa hình** chứ không bằng `if` phân loại.

```python
class TheKhachHang:
    loai = "Thuong"                      # thuộc tính CLASS, mọi object cùng đọc được

    def __init__(self, ma_the, ten, diem):
        self.ma_the = ma_the
        self.ten = ten
        self.diem = diem                 # đi qua @property bên dưới

    @property
    def diem(self):
        return self._diem

    @diem.setter
    def diem(self, gia_tri):
        if isinstance(gia_tri, bool) or not isinstance(gia_tri, int):
            raise TypeError(f"diem phai la so nguyen, nhan duoc {type(gia_tri).__name__}")
        if gia_tri < 0:
            raise ValueError(f"diem khong am, nhan duoc {gia_tri}")
        self._diem = gia_tri

    def cong_diem(self, so_diem):
        self.diem = self._diem + so_diem   # gán qua setter -> luật vẫn được giữ

    def ty_le_giam_gia(self):
        return 0.05

    def __str__(self):
        return f"[{self.loai}] {self.ten} - {self.diem} diem"

    def __eq__(self, khac):
        if not isinstance(khac, TheKhachHang):
            return NotImplemented
        return self.ma_the == khac.ma_the   # hai thẻ là MỘT nếu cùng mã


class TheVip(TheKhachHang):
    loai = "VIP"

    def __init__(self, ma_the, ten, diem, nam_thanh_vien):
        super().__init__(ma_the, ten, diem)   # cha lo 3 trường chung
        self.nam_thanh_vien = nam_thanh_vien  # con lo phần riêng

    def ty_le_giam_gia(self):
        # VIP: 10% + 1% cho mỗi năm, tối đa 15%
        return min(0.10 + 0.01 * self.nam_thanh_vien, 0.15)

    def __str__(self):
        return super().__str__() + f" ({self.nam_thanh_vien} nam)"


class TheKimCuong(TheVip):
    def ty_le_giam_gia(self):
        return super().ty_le_giam_gia() + 0.05


hoa_don_goc = 500000
danh_sach_the = [
    TheKhachHang("H001", "An", 120),
    TheVip("H002", "Binh", 900, 3),
    TheVip("H003", "Chi", 400, 12),
    TheKimCuong("H004", "Dong", 2000, 5),
]

# Đa hình: một vòng lặp, không biết loại nào
for the in danh_sach_the:
    ty_le = the.ty_le_giam_gia()
    print(f"{the} -> giảm {int(ty_le * 100)}% = {int(hoa_don_goc * ty_le)}")
# [Thuong] An - 120 diem -> giảm 5% = 25000
# [VIP] Binh - 900 diem (3 nam) -> giảm 13% = 65000
# [VIP] Chi - 400 diem (12 nam) -> giảm 15% = 75000
# [VIP] Dong - 2000 diem (5 nam) -> giảm 20% = 100000

tong_giam = sum(int(hoa_don_goc * t.ty_le_giam_gia()) for t in danh_sach_the)
print(tong_giam)   # 265000

# __eq__ theo dữ liệu
ban_sao = TheVip("H002", "Binh", 900, 3)
print(ban_sao == danh_sach_the[1])            # True  — cùng ma_the
print(ban_sao is danh_sach_the[1])            # False — nhưng là hai object khác nhau

# @property chặn dữ liệu hỏng tại thời điểm gán, không phải lúc in
try:
    danh_sach_the[0].diem = -5
except ValueError as e:
    print(e)   # diem khong am, nhan duoc -5

# Thuộc tính class đọc được cả từ object lẫn từ class
print(danh_sach_the[3].loai, TheKhachHang.loai)   # VIP Thuong
```

Giải thích:

- **`ty_le_giam_gia` chỉ được viết một lần ở mỗi nơi cần khác.** `TheKhachHang` đặt mức nền; `TheVip` override; `TheKimCuong` override nhưng gọi `super().ty_le_giam_gia()` để **cộng thêm** trên nền của VIP thay vì chép công thức 10%/1%. Đó là "mở rộng, không thay thế".
- Vòng lặp `for the in danh_sach_the` **không có nhánh nào phân loại**. Thêm `TheKimCuong` vào danh sách không đòi sửa vòng lặp — đó là thứ mà chuỗi `if isinstance(...)` không cho bạn được.
- `min(..., 0.15)` là lý do `Chi` (12 năm) ra 15% chứ không phải 22%. `Dong` là `TheKimCuong`: nền VIP của 5 năm là 15% (đã bị `min` chặn), cộng 5% → 20%.
- `loai` là **thuộc tính class**: khai một lần, mọi object của class đó đọc được. `TheVip.loai = "VIP"` ghi đè cho cả nhánh VIP; `TheKimCuong` **không** định nghĩa `loai` nên thừa hưởng `"VIP"` từ cha — bạn thấy điều đó ở dòng in cuối.
- `__eq__` so theo `ma_the`, nên bản sao cùng mã là "bằng nhau" với bản gốc; nhưng `is` vẫn là `False` vì chúng là hai object riêng. Đây là phân biệt **giá trị** vs **identity**.
- `cong_diem` cố tình gán `self.diem = ...` (qua setter) thay vì sửa `self._diem` trực tiếp: nếu một phép cộng làm điểm thành âm, chính setter sẽ chặn ngay tại thời điểm đó.

Chỗ để bạn tự khai thác:

- Nếu cửa hàng thêm hạng `TheVanChuyen` giảm 8% **phẳng**, bạn sửa những chỗ nào? So sánh với việc thêm một `elif isinstance(...)` vào vòng lặp.
- `int(ty_le * 100)` chỉ để in đẹp; tiền thật nên dùng `Decimal` hoặc tính bằng đơn vị nhỏ nhất — chủ đề của Bài 06.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
