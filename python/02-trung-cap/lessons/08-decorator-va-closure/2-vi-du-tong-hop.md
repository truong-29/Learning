# Bài 08 — Ví dụ minh họa tổng hợp

> Track: Trung cấp (Intermediate) · Bài 08

## 💡 Ví dụ minh họa tổng hợp

Một module tính giá bán, ghép đủ bốn mảnh của bài: **closure** làm nhà máy cấu hình, **decorator** để kiểm tham số / thử lại / ghi nhớ, và `functools.wraps` để không phá danh tính hàm. Chạy file trong một thư mục bất kỳ.

```python
# tinh_gia.py
"""Bảng giá: closure + ba decorator trên cùng một module."""
import functools


class LoiTamThoi(Exception):
    """Kết nối tới dịch vụ giá tạm thời hỏng."""


# ---------- 1. decorator kiểm tham số (ba tầng) ----------
def so_tu(thap, cao):
    def chong(f):
        @functools.wraps(f)
        def bx(gia_tri, *tl, **kq):
            if isinstance(gia_tri, bool) or not isinstance(gia_tri, (int, float)):
                raise TypeError(f"can co so, nhan duoc {type(gia_tri).__name__}")
            if not thap <= gia_tri <= cao:
                raise ValueError(f"{gia_tri} ngoai khoang {thap}..{cao}")
            return f(gia_tri, *tl, **kq)
        return bx
    return chong


# ---------- 2. decorator thử lại (nối Bài 03) ----------
def thu_lai(so_lan, lop_loi):
    def chong(f):
        @functools.wraps(f)
        def bx(*tl, **kq):
            lan_cuoi = None
            for i in range(so_lan):
                try:
                    return f(*tl, **kq)
                except lop_loi as e:
                    lan_cuoi = e
                    print(f"  lan {i + 1} that bai: {e}")
            raise lan_cuoi
        return bx
    return chong


# ---------- 3. decorator ghi nhớ ----------
def ghi_nho(f):
    nho = {}

    @functools.wraps(f)
    def bx(*tl):
        if tl not in nho:
            print(f"  (tinh that cho {tl})")
            nho[tl] = f(*tl)
        return nho[tl]
    bx.nho = nho
    return bx


# ---------- 4. closure làm nhà máy cấu hình ----------
def tao_muc_giam(ty_le):
    def ap_dung(gia):
        return gia * (1 - ty_le)
    return ap_dung


@thu_lai(3, LoiTamThoi)
def lay_ty_gia(ma_tien_te):
    """Giả lập dịch vụ: hai lần đầu hỏng, lần ba thành công."""
    lay_ty_gia.so_lan += 1
    if lay_ty_gia.so_lan < 3:
        raise LoiTamThoi(f"khong lay duoc {ma_tien_te}")
    return 23000 if ma_tien_te == "USD" else 26000


lay_ty_gia.so_lan = 0


@ghi_nho
def tien_luong_theo_gio(so_gio, don_gia):
    """Hàm 'chậm': in ra khi thật sự tính."""
    return so_gio * don_gia


@so_tu(1, 1000000)
def tinh_tien(con_so):
    return con_so * 1000


if __name__ == "__main__":
    print("--- A. so_tu: sai kiểu vs sai khoảng ---")
    print("  tinh_tien(5):", tinh_tien(5))
    for gia_tri in ["5", True, 0, 2000000]:
        try:
            tinh_tien(gia_tri)
        except (TypeError, ValueError) as e:
            print(f"  tinh_tien({gia_tri!r}) -> {type(e).__name__}: {e}")

    print("--- B. thu_lai: log rồi ném lại ---")
    print("  lay_ty_gia('USD') =", lay_ty_gia("USD"))

    print("--- C. ghi_nho: tính một lần, đo hai lần ---")
    print("  lan 1:", tien_luong_theo_gio(8, 50000))
    print("  lan 2:", tien_luong_theo_gio(8, 50000))
    print("  da nho:", sorted(tien_luong_theo_gio.nho))

    print("--- D. closure làm key cho sorted (Bài 02) ---")
    nhan_vien = [{"ten": "An", "luong": 30}, {"ten": "Binh", "luong": 10},
                 {"ten": "Chi", "luong": 20}]
    for ty_le in (0.1, 0.3):
        giam = tao_muc_giam(ty_le)
        thu_ba = sorted(nhan_vien, key=lambda nv: giam(nv["luong"]), reverse=True)
        print(f"  giam {int(ty_le * 100)}%:", [nv["ten"] for nv in thu_ba])

    print("--- E. danh tính hàm còn nguyên ---")
    for ham in (tinh_tien, lay_ty_gia, tien_luong_theo_gio):
        print(f"  {ham.__name__:22} doc: {ham.__doc__!r}")
```

```text
python tinh_gia.py
```

```text
--- A. so_tu: sai kiểu vs sai khoảng ---
  tinh_tien(5): 5000
  tinh_tien('5') -> TypeError: can co so, nhan duoc str
  tinh_tien(True) -> TypeError: can co so, nhan duoc bool
  tinh_tien(0) -> ValueError: 0 ngoai khoang 1..1000000
  tinh_tien(2000000) -> ValueError: 2000000 ngoai khoang 1..1000000
--- B. thu_lai: log rồi ném lại ---
  lan 1 that bai: khong lay duoc USD
  lan 2 that bai: khong lay duoc USD
  lay_ty_gia('USD') = 23000
--- C. ghi_nho: tính một lần, đo hai lần ---
  (tinh that cho (8, 50000))
  lan 1: 400000
  lan 2: 400000
  da nho: [(8, 50000)]
--- D. closure làm key cho sorted (Bài 02) ---
  giam 10%: ['An', 'Chi', 'Binh']
  giam 30%: ['An', 'Chi', 'Binh']
--- E. danh tính hàm còn nguyên ---
  tinh_tien              doc: None
  lay_ty_gia             doc: 'Giả lập dịch vụ: hai lần đầu hỏng, lần ba thành công.'
  tien_luong_theo_gio    doc: "Hàm 'chậm': in ra khi thật sự tính."
```

### Đọc từng đoạn

**A — `so_tu` là closure ba tầng.** `thap`, `cao` là biến tự do của `bx`; mỗi lần `@so_tu(1, 1000000)` chạy (tại **dòng định nghĩa hàm**, không phải tại lời gọi), một `bx` mới ra đời mang theo cặp chặn riêng. Hai họ lỗi tách bạch theo Bài 03: sai kiểu → `TypeError`, đúng kiểu nhưng ngoài khoảng → `ValueError` — và `bool` bị chặn riêng vì `True` là một `int`.

**B — decorator không được nuốt lỗi.** `thu_lai` in ra rồi **ném lại** `lan_cuoi`. Nếu nó `return None` thay vì `raise`, người gọi sẽ tưởng dịch vụ trả về giá trị hợp lệ — đúng cái bẫy Bài 03 đã chỉ mặt.

**C — bộ nhớ đổi lấy thời gian.** Lần hai không in `(tinh that ...)`: kết quả lấy từ dict `nho`. Key của dict là **tuple các tham số** — đó là lý do `bx(*tl)` dùng `tl`, và cũng là lý do memo kiểu này chỉ an toàn khi tham số là thứ **không đổi** (int, str, tuple của những thứ đó).

**D — closure không chỉ để "đếm".** `tao_muc_giam(0.1)` sinh ra một hàm `key` đã cấu hình xong, rồi giao cho `sorted` — chính là cái cách mà Bài 02 đã dùng `key` nhưng **chưa** cho phép bạn *tạo hàm* để đưa vào đó. Ở đây đã đủ hai mảnh: hàm là giá trị (Bài 02) + closure giữ cấu hình (bài này).

**E — `wraps` giữ được gì.** `__name__` và `__doc__` của `lay_ty_gia`, `tien_luong_theo_gio` còn nguyên. `tinh_tien` in ra `doc: None` vì **chính hàm đó không có docstring** — `wraps` copy cái có thật, không bịa ra.

### Tự thử thêm (không bắt buộc)

- Bỏ `@functools.wraps(f)` ở `so_tu`, chạy lại đoạn E và xem tên đổi thành gì.
- Đặt `@ghi_nho` **bên trên** `@thu_lai(...)` cho `lay_ty_gia` rồi chạy hai lần: lần hai còn in `lan 1 that bai` không, và vì sao?
- Đổi `tien_luong_theo_gio(8, 50000)` thành `tien_luong_theo_gio(8, 60000)`: dict `nho` có mấy phần tử?

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
