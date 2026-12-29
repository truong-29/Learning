# Bài 05 — Ví dụ minh họa tổng hợp

> Track: Nâng cao (Advanced) · Bài 05

Một **bảng kê phần mềm** nhỏ đi qua đủ năm việc của bài này: ba cách biểu diễn cùng một bản ghi, ranh giới vật hóa của một đường ống 200 000 dòng, tính shallow của `sys.getsizeof`, cái giá của rebuild so với mutate, và một hàm có side effect lộ đúng chỗ nó hỏng. Chạy trên CPython 3.11.9 (Windows 10); output dưới đây là thật và **ổn định giữa các lần chạy** của chương trình này (mọi con số đều là quan sát trên máy soạn bài).

```python
# so_sinh.py
"""Hai cach bieu dien mot ban ghi, mot duong ong co gioi han, va gia cua side effect.

Chạy:  python so_sinh.py
"""

import sys
from collections import namedtuple


class PhienBan:
    """Class thường: mỗi instance mang một `__dict__` riêng."""

    def __init__(self, ma, ten, so_lan):
        self.ma = ma
        self.ten = ten
        self.so_lan = so_lan


class PhienBanDinh:
    """Cùng dữ liệu, nhưng `__slots__` — không còn `__dict__`."""

    __slots__ = ("ma", "ten", "so_lan")

    def __init__(self, ma, ten, so_lan):
        self.ma = ma
        self.ten = ten
        self.so_lan = so_lan


PhienBanMuc = namedtuple("PhienBanMuc", "ma ten so_lan")

SO_DONG = 200_000


def dong_nguyen_thuy():
    """Sinh dòng 'nguyên thủy'; không giữ lại gì ngoài tham biến."""
    for i in range(SO_DONG):
        yield f"pm-{i % 5}", i % 97, "khanh"


def ghep_doi(dong, thong_ke):
    """Stream: gom từng cặp hai dòng — tại mọi thời điểm chỉ 2 bản ghi đang sống."""
    bo_nhat = []
    for ma, so_lan, ten in dong:
        bo_nhat.append((ma, so_lan))
        thong_ke["song_max"] = max(thong_ke["song_max"], len(bo_nhat))
        if len(bo_nhat) == 2:
            thong_ke["da_xu_ly"] += 1
            yield bo_nhat
            bo_nhat = []
    if bo_nhat:
        thong_ke["da_xu_ly"] += 1
        yield bo_nhat


print("=== 1. Ba cách biểu diễn cùng một bản ghi ===")
thuong = PhienBan("pm-0", "khanh", 3)
dinh = PhienBanDinh("pm-0", "khanh", 3)
muc = PhienBanMuc("pm-0", "khanh", 3)
print("co __dict__ :", hasattr(thuong, "__dict__"), hasattr(dinh, "__dict__"), hasattr(muc, "__dict__"))
dinh.ten = "linh"
print("slots khong chan doi gia tri -> dinh.ten =", dinh.ten)
try:
    dinh.ghi_chu = "x"
except AttributeError as e:
    print("gan thuoc tinh ngoai slots ->", type(e).__name__ + ":", e)
thuong.ghi_chu = "x"
print("class thuong thi gan duoc ->", thuong.ghi_chu)

print("\n=== 2. Subclass và xung đột class variable ===")


class ConChay(PhienBanDinh):
    pass


class ConCoSlots(PhienBanDinh):
    __slots__ = ("thoi_gian",)


c1, c2 = ConChay("pm-0", "khanh", 1), ConCoSlots("pm-0", "khanh", 1)
c1.thoi_gian = 5
print("ConChay co __dict__:", hasattr(c1, "__dict__"), "| thoi_gian =", c1.thoi_gian)
print("ConCoSlots co __dict__:", hasattr(c2, "__dict__"), "| slots them:", ConCoSlots.__slots__)
try:
    c2.man_hinh = 1
except AttributeError as e:
    print("ConCoSlots.gan_man_hinh ->", type(e).__name__ + ":", e)
try:
    class XungDot(PhienBanDinh):
        ma = "mac-dinh"
        __slots__ = ("ma",)
except ValueError as e:
    print("ValueError:", e)

print("\n=== 3. getsizeof là shallow ===")
lon = {"a": [0] * 50_000, "b": [0] * 50_000}
nho = {"a": [0], "b": [0]}
print("dict 2 khoa tro vao list 50k phan tu:", sys.getsizeof(lon))
print("dict 2 khoa tro vao list 1 phan tu  :", sys.getsizeof(nho))
print("bang nhau:", sys.getsizeof(lon) == sys.getsizeof(nho), "| riêng list 50k:", sys.getsizeof(lon["a"]))

print("\n=== 4. Generator: vat the nho, khong doi theo nguon ===")
g10 = (x * x for x in range(10))
g10m = (x * x for x in range(10_000_000))
print("getsizeof(generator tu 10 dong)      :", sys.getsizeof(g10))
print("getsizeof(generator tu 10 trieu dong):", sys.getsizeof(g10m))
print("khong doi:", sys.getsizeof(g10) == sys.getsizeof(g10m))
vat_hoa = list(dong_nguyen_thuy())
print("getsizeof(list vat hoa", SO_DONG, "dong):", sys.getsizeof(vat_hoa))
del vat_hoa

print("\n=== 5. Duong ong co gioi han chay het 200k dong ===")
thong_ke = {"song_max": 0, "da_xu_ly": 0}
dem = {}
for cap in ghep_doi(dong_nguyen_thuy(), thong_ke):
    for ma, so_lan in cap:
        dem[ma] = dem.get(ma, 0) + 1
print("gom doi da xu ly:", thong_ke["da_xu_ly"], "| so dong tong cong:", SO_DONG)
print("so ban ghi song dong thoi, lon nhat do duoc:", thong_ke["song_max"])
print("nhom dem duoc:", sorted(dem.items()))

print("\n=== 6. Immutability: rebuild co gia, nhung tra ve su an toan ===")
ban_ghi_dai = tuple(range(1000))
dai = list(range(1000))
sau = ban_ghi_dai[:500] + (999,) + ban_ghi_dai[501:]
print("do dai ban moi:", len(sau), "| ban dau khong bi doi:", ban_ghi_dai[500] == 500)
dai[500] = 999
print("list thi chinh no doi:", dai[500])
tap = {PhienBanMuc("pm-0", "khanh", 3), PhienBanMuc("pm-0", "khanh", 3)}
print("ban ghi immutable dung lam phan tu set -> dem duoc:", len(tap))

print("\n=== 7. Side effect vs transform ===")
MAC_DINH = {"pm-0": 0}


def ghi_them(ma, dem_so=MAC_DINH):
    """❌ Cố ý sai: sửa luôn tham chiếu chia sẻ."""
    dem_so[ma] = dem_so.get(ma, 0) + 1
    return dem_so


def ghi_khong_doi(ma, dem_so):
    """Trả về bản mới; đầu vào đứng yên."""
    ban_moi = dict(dem_so)
    ban_moi[ma] = ban_moi.get(ma, 0) + 1
    return ban_moi


print("đầu vào ban đầu:", dict(MAC_DINH))
lan_1 = ghi_them("pm-0")
lan_2 = ghi_them("pm-0")
print("hai lan goi tra cung doi tuong:", lan_1 is lan_2, "| gia tri:", lan_1)
print("MAC_DINH bi doi theo:", MAC_DINH)
dau_vao = {"pm-0": 0}
print("ban khong doi: 2 lan goi cho", ghi_khong_doi("pm-0", dau_vao), "| dau vao con:", dau_vao)
```

### Chạy thật

```bash
python so_sinh.py
```

```text
=== 1. Ba cách biểu diễn cùng một bản ghi ===
co __dict__ : True False False
slots khong chan doi gia tri -> dinh.ten = linh
gan thuoc tinh ngoai slots -> AttributeError: 'PhienBanDinh' object has no attribute 'ghi_chu'
class thuong thi gan duoc -> x

=== 2. Subclass và xung đột class variable ===
ConChay co __dict__: True | thoi_gian = 5
ConCoSlots co __dict__: False | slots them: ('thoi_gian',)
ConCoSlots.gan_man_hinh -> AttributeError: 'ConCoSlots' object has no attribute 'man_hinh'
ValueError: 'ma' in __slots__ conflicts with class variable

=== 3. getsizeof là shallow ===
dict 2 khoa tro vao list 50k phan tu: 184
dict 2 khoa tro vao list 1 phan tu  : 184
bang nhau: True | riêng list 50k: 400056

=== 4. Generator: vat the nho, khong doi theo nguon ===
getsizeof(generator tu 10 dong)      : 208
getsizeof(generator tu 10 trieu dong): 208
khong doi: True
getsizeof(list vat hoa 200000 dong): 1624056

=== 5. Duong ong co gioi han chay het 200k dong ===
gom doi da xu ly: 100000 | so dong tong cong: 200000
so ban ghi song dong thoi, lon nhat do duoc: 2
nhom dem duoc: [('pm-0', 40000), ('pm-1', 40000), ('pm-2', 40000), ('pm-3', 40000), ('pm-4', 40000)]

=== 6. Immutability: rebuild co gia, nhung tra ve su an toan ===
do dai ban moi: 1000 | ban dau khong bi doi: True
list thi chinh no doi: 999
ban ghi immutable dung lam phan tu set -> dem duoc: 1

=== 7. Side effect vs transform ===
đầu vào ban đầu: {'pm-0': 0}
hai lan goi tra cung doi tuong: True | gia tri: {'pm-0': 2}
MAC_DINH bi doi theo: {'pm-0': 2}
ban khong doi: 2 lan goi cho {'pm-0': 1} | dau vao con: {'pm-0': 0}
```

### Đọc lại từng chỗ thiết kế

**Mục 1 chọn ba cách biểu diễn cho cùng ba field, và khác nhau đúng một thứ: chỗ cất tên thuộc tính.** `PhienBan` tra `self.ma` qua một dict per-instance; `PhienBanDinh` cất giá trị vào ô định vị nên `hasattr(dinh, "__dict__")` là `False`; `namedtuple` cũng không có `__dict__` (và còn miễn phí `==`, `hash`, `_asdict()`). Dòng `slots khong chan doi gia tri -> dinh.ten = linh` là dòng quan trọng nhất của mục này: `__slots__` **chặn tên**, không chặn giá trị. Muốn một bản ghi bất biến thật thì phải dùng `namedtuple` (hoặc tự viết property) — đó là quyết định *thiết kế*, không phải *tối ưu bộ nhớ*.

**Mục 2 chặn hai ảo tưởng phổ biến.** Một: `__slots__` tự lan xuống con — `ConChay` không khai báo gì nên **lấy lại `__dict__`** và gán `thoi_gian = 5` cái là được, nghĩa là toàn bộ phần tiết kiệm bay theo đúng một subclass vô tội. Hai: `__slots__` chung sống với class variable — khai báo `ma = "mac-dinh"` rồi `__slots__ = ("ma",)` thì **lỗi ngay lúc định nghĩa class** (`ValueError: 'ma' in __slots__ conflicts with class variable`), không chờ tới lúc chạy. Đây là loại lỗi mà một test "khởi động module" cũng bắt được (Bài 11 Track 02).

**Mục 3 dạy cách đọc `getsizeof` cho đúng.** Hai dict cùng **184** byte, dù một bên trỏ vào 100 000 số nguyên (riêng list 50k đã là **400 056** byte). Tài liệu nói thẳng: phép đo chỉ tính *"memory consumption directly attributed to the object"*. Kết luận thao tác: `getsizeof` **dùng để so sánh hình dạng, không dùng để báo cáo dung lượng**. Muốn dung lượng, phải đi đệ quy hoặc dùng `tracemalloc` — bài đo đạc thật (Bài 10).

**Mục 4 + mục 5 là cặp đối chứng hay nhất của bài.** Mục 4 cho thấy bản thân generator không nói gì về nguồn: 10 dòng và 10 triệu dòng đều báo **208** byte. Mục 5 chạy thật 200 000 dòng qua một đường ống và đo *số bản ghi đang sống*: kết quả là **2**, không đổi theo `n`. Đây mới là lợi ích thật của lazy — không phải "generator nhỏ hơn list" mà là **bộ nhớ phụ của cả quá trình bị chặn**. Đồng thời mục 4 in ra **1 624 056**: chỉ một chữ `list(...)` đặt sai chỗ là bức tranh đổi ngay.

**Mục 6 trả lời câu "immutable thì có gì".** `sau` dài 1000 và `ban_ghi_dai[500]` vẫn là `500`: bản gốc đứng yên, nên ai đang giữ nó không bị bất ngờ. List thì ngược lại — `dai[500]` đổi với một dòng lệnh không trả về gì. Mặt được thứ hai hiện ở dòng cuối: hai `namedtuple` bằng nhau vào cùng một `set` còn **1** phần tử, tức bản ghi này dùng làm khóa được an toàn. Mặt giá: `ban_ghi_dai[:500] + (999,) + ban_ghi_dai[501:]` chép 1000 con trỏ; ở bài này đó là `O(k)` của một lần sửa, và nếu bạn đặt nó trong vòng lặp `n` lần thì Bài 01 đã gọi tên kết quả là `O(n·k)`.

**Mục 7 là chỗ bug sống thật.** `ghi_them` chỉ có 3 dòng và "đúng" từng dòng, nhưng `lan_1 is lan_2` → `True`, và `MAC_DINH` — biến mà **không ai truyền vào** — thành `{'pm-0': 2}`. Cơ chế đã chốt ở mục 1.2: object đứng sau `=` của tham số mặc định được tạo **một lần lúc định nghĩa**, nên mọi lời gọi dùng chung nó; ở tầng thiết kế, bài học là *một hàm sửa thứ nó không nhận* thì không test cô lập được. `ghi_khong_doi` trả giá một lần `dict(dem_so)` mỗi lời gọi và đổi lại hai thứ: gọi 2 lần cho cùng kết quả, và `dau_vao` còn nguyên `{'pm-0': 0}`.

### Ba điều ví dụ này vừa chặn bạn mắc

1. **`__slots__` ≠ bất biến, và ≠ tự động**: nó chỉ chốt tập tên thuộc tính, và dừng hiệu lực ở subclass không khai báo.
2. **Một con số `getsizeof` không phải dung lượng**: đừng ghi nó vào tài liệu thiết kế hay vào test.
3. **Lười không phải là tiết kiệm nếu bạn vẫn giữ nguồn**: generator 208 byte đứng cạnh một list 1,6 MB thì tổng vẫn là 1,6 MB.

Tự thử thêm (không bắt buộc): đổi `ghep_doi` thành "gom theo nhóm 3" và xem `song_max` đổi thành bao nhiêu; rồi đặt `caps = list(ghep_doi(dong_nguyen_thuy(), thong_ke))` trước vòng `for` và đo lại cả hai con số (`song_max` và `getsizeof`). Câu hỏi: **cái gì** đã đổi — bản thân đường ống, hay chỗ bạn đứng nhìn nó?

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
