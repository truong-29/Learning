# Bài 05 — Ví dụ minh họa tổng hợp

> Track: Trung cấp (Intermediate) · Bài 05

## 💡 Ví dụ minh họa tổng hợp

Một cửa hàng nhỏ bán ba mặt hàng. Yêu cầu của "project": giữ dữ liệu kho, tính phí vận chuyển, in báo cáo, và **sau này** thêm một entry point khác mà không phải sửa các module đã có.

Bộ xương chính là cái cây ở mục 1.6 — giờ ta điền nội dung. Chạy từ thư mục chứa `cua_hang/`:

```text
python -m cua_hang.chay
```

### `cua_hang/__init__.py`

```python
# cua_hang/__init__.py
"""Package quản lý cửa hàng: kho, vận chuyển, báo cáo."""

TEN_APP = "Cua hang cua chung ta"
```

### `cua_hang/kho/__init__.py`

```python
# cua_hang/kho/__init__.py
"""Các module về kho: đăng ký hàng và tính phí vận chuyển."""
```

File này **chỉ có docstring**. Nó vẫn được chạy mỗi khi ai đó import `cua_hang.kho.dang_ky` — vì Python phải nạp package cha trước khi vào package con.

### `cua_hang/kho/dang_ky.py`

```python
# cua_hang/kho/dang_ky.py
DANH_MUC_CHO_PHEP = ["ao", "quan", "giay"]


def them(danh_sach, ma, ten, danh_muc, so_luong, don_gia):
    """Thêm một mặt hàng; trả về danh sách MỚI, không sửa danh sách cũ."""
    if danh_muc not in DANH_MUC_CHO_PHEP:
        raise ValueError(f"danh muc '{danh_muc}' khong thuoc {DANH_MUC_CHO_PHEP}")
    if so_luong <= 0 or don_gia <= 0:
        raise ValueError(f"so luong va don gia phai duong: {so_luong}, {don_gia}")
    return danh_sach + [{"ma": ma, "ten": ten, "danh_muc": danh_muc,
                         "so_luong": so_luong, "don_gia": don_gia}]
```

### `cua_hang/kho/van_chi.py`

```python
# cua_hang/kho/van_chi.py
PHI_MOI_KM = 1500
QUANG_DU_MIEN_PHI = 10


def phi(khoai_cach):
    """Nội thành (dưới 10 km) được miễn phí; xa hơn thì tính theo km."""
    if khoai_cach <= QUANG_DU_MIEN_PHI:
        return 0
    return khoai_cach * PHI_MOI_KM
```

### `cua_hang/bao_cao.py`

```python
# cua_hang/bao_cao.py
from cua_hang.kho.van_chi import phi


def tong_thu(hang_hoa):
    return sum(h["so_luong"] * h["don_gia"] for h in hang_hoa)


def theo_danh_muc(hang_hoa):
    ghe = {}
    for h in hang_hoa:
        ghe[h["danh_muc"]] = ghe.get(h["danh_muc"], 0) + h["so_luong"] * h["don_gia"]
    return sorted(ghe.items(), key=lambda cap: cap[1], reverse=True)


def in_bao_cao(ten_app, hang_hoa, khoai_cach=5):
    print(f"=== {ten_app} ===")
    for h in hang_hoa:
        thanh = h["so_luong"] * h["don_gia"]
        print(f"{h['ten']:<10} x{h['so_luong']:<3} {h['don_gia']:>7} = {thanh:>9}")
    print("-" * 35)
    print(f"{'Tong':<10} {'':13}{tong_thu(hang_hoa):>9}")
    print("Theo danh muc (giam dan):", theo_danh_muc(hang_hoa))
    print(f"Phi van chuyen ({khoai_cach} km): {phi(khoai_cach)}")
```

### `cua_hang/chay.py`

```python
# cua_hang/chay.py
from cua_hang import TEN_APP
from cua_hang.bao_cao import in_bao_cao
from cua_hang.kho.dang_ky import them


def lay_hang_hoa():
    ds = []
    ds = them(ds, "A01", "Ao so mi", "ao", 12, 250000)
    ds = them(ds, "Q01", "Quan jean", "quan", 8, 320000)
    ds = them(ds, "G01", "Giay luoi", "giay", 20, 410000)
    return ds


if __name__ == "__main__":
    in_bao_cao(TEN_APP, lay_hang_hoa())
```

### Chạy thật

```text
python -m cua_hang.chay
```

```text
=== Cua hang cua chung ta ===
Ao so mi   x12   250000 =   3000000
Quan jean  x8    320000 =   2560000
Giay luoi  x20   410000 =   8200000
-----------------------------------
Tong                     13760000
Theo danh muc (giam dan): [('giay', 8200000), ('ao', 3000000), ('quan', 2560000)]
Phi van chuyen (5 km): 0
```

### Import từ ngoài package — không có gì in ra ngoài ý muốn

```python
# kiem_tra.py (nằm NGOÀI package, cạnh thư mục cua_hang)
import cua_hang.bao_cao as bc

print("goi truc tiep:", bc.tong_thu([{"so_luong": 2, "don_gia": 50000}]))
print("ten module:", bc.__name__)
```

```text
python kiem_tra.py
```

```text
goi truc tiep: 100000
ten module: cua_hang.bao_cao
```

Không có dòng `=== Cua hang ... ===` nào xuất hiện. Đó là việc của `if __name__ == "__main__":` trong `chay.py`: phần in báo cáo chỉ chạy khi `chay.py` **là** entry point. Bỏ guard đi và gọi `in_bao_cao(...)` ở mức ngoài cùng thì `import cua_hang.chay` cũng in cả báo cáo — và mọi module import nó dây chuyền đều in theo.

### Thêm entry point thứ hai mà không sửa module cũ

```python
# cua_hang/giao_dien.py
from cua_hang import TEN_APP
from cua_hang.bao_cao import in_bao_cao
from cua_hang.chay import lay_hang_hoa
from cua_hang.kho.dang_ky import DANH_MUC_CHO_PHEP

if __name__ == "__main__":
    print(TEN_APP, "- danh muc:", DANH_MUC_CHO_PHEP)
    in_bao_cao(TEN_APP, lay_hang_hoa(), khoai_cach=25)
```

```text
python -m cua_hang.giao_dien
```

```text
Cua hang cua chung ta - danh muc: ['ao', 'quan', 'giay']
=== Cua hang cua chung ta ===
Ao so mi   x12   250000 =   3000000
Quan jean  x8    320000 =   2560000
Giay luoi  x20   410000 =   8200000
-----------------------------------
Tong                     13760000
Theo danh muc (giam dan): [('giay', 8200000), ('ao', 3000000), ('quan', 2560000)]
Phi van chuyen (25 km): 37500
```

`giao_dien.py` lấy lại dữ liệu từ `chay.py` và hằng số từ `dang_ky.py` — không hàm nào bị sửa. Lưu ý: `import cua_hang.chay` ở đây **không** in báo cáo, dù `chay.py` là file "để chạy". Đó chính là guard đang làm việc.

### Ba điều vừa xảy ra mà một file duy nhất không có

1. `import cua_hang.kho.dang_ky` kéo theo việc chạy `cua_hang/__init__.py` **và** `cua_hang/kho/__init__.py`, rồi mới đến `dang_ky.py`. Import là chạy code — giờ bạn thấy rõ theo thứ tự nào.
2. Các module tham chiếu nhau bằng **tên có dấu chấm**, nên `phi()` trong `van_chi.py` không thể nhầm với một hàm `phi()` ở nơi khác.
3. Muốn `python -m cua_hang.chay` chạy được, `sys.path` phải có thư mục **chứa** `cua_hang/`. Đây là chỗ khác biệt với `python cua_hang/chay.py` (xem [Lỗi thường gặp](3-loi-thuong-gap.md) số 2).

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
