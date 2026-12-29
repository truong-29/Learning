# Bài 08 — Ví dụ minh họa tổng hợp

> Track: Nâng cao (Advanced) · Bài 08

Một module nhỏ, ba họ pattern xếp cạnh nhau để **đối chiếu bậc dùng được**: chiến lược bắt đầu bằng hàm, lớn lên thành dict, chỉ thành class khi có state riêng + hai phép; factory với registry và hành vi khóa hỏng có chủ đích; observer bằng list callback với ba hợp đồng — số lần gọi, thứ tự, và chuyện gì xảy ra khi một callback hỏng hay khi danh sách bị sửa giữa lúc thông báo. Chỉ stdlib, không mạng, **không có con số thời gian nào**. Chạy trên CPython 3.11.9 (Windows 10); transcript dưới đây **giống hệt nhau** qua các lần chạy.

```python
# chinh_sach.py
"""Ba ho gia dinh trong Python: ham -> dict -> class, factory + registry, observer callback.

Chạy:  python chinh_sach.py
"""

# ---------------------------------------------------------------- 1. CHIEN LUOC
def gia_chuan(soluong, don_gia):
    return soluong * don_gia


def gia_bac_thang(soluong, don_gia):
    return soluong * don_gia * (1 - min(soluong, 3) * 0.05)


def gia_khach_si(soluong, don_gia):
    return soluong * don_gia * 0.90


# Nhom 1: ham la chien luoc du dung -> dict of functions, KHONG can class
TRIENTHE = {
    "chuan": gia_chuan,
    "bac_thang": gia_bac_thang,
    "khach_si": gia_khach_si,
}


def thanh_toan(trienthe, soluong, don_gia):
    """Caller khong he biet ten chien luoc cu the, khong isinstance."""
    return TRIENTHE[trienthe](soluong, don_gia)


# Nhom 2: chien luoc co state rieng + nhieu phep -> class moi dang
class GiamGiaTheoNgach:
    def __init__(self, ty_le, ngach):
        self.ty_le = ty_le
        self.ngach = ngach

    def gia(self, goc):
        return goc if goc < self.ngach else goc * (1 - self.ty_le)

    def mo_ta(self):
        return f"giam {self.ty_le:.0%} tu {self.ngach:.0f}"


# ---------------------------------------------------------------- 2. FACTORY
class LoaiKhongTonTai(Exception):
    pass


DANG_KY_GIAO_HANG = {"thuong": list, "hieu_toc": tuple}


def tao_giao_hang(loai, du_lieu):
    try:
        factory = DANG_KY_GIAO_HANG[loai]
    except KeyError as lloi:
        raise LoaiKhongTonTai("khong co loai giao hang {!r}".format(loai)) from lloi
    return factory(du_lieu)


# ---------------------------------------------------------------- 3. OBSERVER
class LangNghe:
    """Observer = danh sach callback. Hop dong: khong doi danh sach luc dang notify."""

    def __init__(self):
        self.callbacks = []

    def dang_ky(self, cb):
        self.callbacks.append(cb)

    def bao(self, vu_kien):
        for cb in self.callbacks:            # duyet theo thu tu dang ky
            cb(vu_kien)


def do_strategy():
    print("=== 1. Chien luoc: ham du, dict du, class khi can ===")
    print(" ba ham cung hop dong:", [thanh_toan(t, 4, 100_000) for t in ("chuan", "bac_thang", "khach_si")])
    them = {"doi_tra": lambda s, g: s * g * 0.5}
    TRIENTHE.update(them)
    print(" them chien luoc moi, caller khong doi:", thanh_toan("doi_tra", 2, 100_000),
          "| so chien luoc:", len(TRIENTHE))
    gg = GiamGiaTheoNgach(0.1, 500)
    print(" chien luoc co state + 2 phep:", gg.gia(400), gg.gia(900), "|", gg.mo_ta())


def do_factory():
    print("\n=== 2. Factory + registry: khoa hong khong im lang ===")
    print(" valid:", tao_giao_hang("thuong", "ab"), tao_giao_hang("hieu_toc", "ab"))
    try:
        tao_giao_hang("khong_co", "ab")
    except LoaiKhongTonTai as e:
        print(" invalid:", type(e).__name__ + ":", e, "| __cause__:", type(e.__cause__).__name__)
    DANG_KY_GIAO_HANG["dan_tu"] = set
    print(" registry la state co chu (them key -> cach tao moi):", sorted(tao_giao_hang("dan_tu", "banana")))


def do_observer():
    print("\n=== 3. Observer: N callback -> N lan goi ===")
    da_nhan = []
    lang = LangNghe()
    for i in range(3):
        lang.dang_ky(lambda v, i=i: da_nhan.append((i, v)))
    lang.bao("hd-1")
    print(" so lan goi:", len(da_nhan), "| dung tham so:", da_nhan)

    print("\n=== 4. Mot callback loi: fail-fast (dung hop dong hien tai) ===")
    chay = []
    l2 = LangNghe()
    l2.dang_ky(lambda v: chay.append("trc"))

    def loi(v):
        raise ValueError("cb hong")

    l2.dang_ky(loi)
    l2.dang_ky(lambda v: chay.append("sau"))
    try:
        l2.bao("x")
    except ValueError as e:
        print(" notify raise:", type(e).__name__ + ":", e)
    print(" da chay:", chay, "-> cai sau KHONG chay")


def do_hop_dong_mutation():
    print("\n=== 5. Vi pham hop dong: doi danh sach luc dang notify ===")
    ket_qua = []
    l3 = LangNghe()
    l3.dang_ky(lambda v: ket_qua.append("a"))

    def chen_cb(v):
        ket_qua.append("ben-trong")
        l3.dang_ky(lambda x: ket_qua.append("moi"))   # ❌ co y: mutation trong khi duyet

    l3.dang_ky(chen_cb)
    l3.bao("v")
    print(" notify 1:", ket_qua, "| tong callback:", len(l3.callbacks))
    ket_qua.clear()
    l3.bao("v")
    print(" notify 2:", ket_qua, "-> so lan goi doi, im lang")


def main():
    do_strategy()
    do_factory()
    do_observer()
    do_hop_dong_mutation()
    print("\n=== 6. Bat bien kiem duoc, khong kiem bang cam giac ===")
    lang = LangNghe()
    dem = []
    for i in range(5):
        lang.dang_ky(lambda v, i=i: dem.append(i))
    lang.bao("x")
    print(" du 5 callback:", len(dem) == 5, "| moi callback dung 1 lan:", sorted(dem) == list(range(5)))
    print(" thu tu = thu tu dang ky:", dem == list(range(5)))
    print("\nOK chinh_sach")


main()
```

### Chạy thật

```bash
python chinh_sach.py
```

```text
=== 1. Chien luoc: ham du, dict du, class khi can ===
 ba ham cung hop dong: [400000, 340000.0, 360000.0]
 them chien luoc moi, caller khong doi: 100000.0 | so chien luoc: 4
 chien luoc co state + 2 phep: 400 810.0 | giam 10% tu 500

=== 2. Factory + registry: khoa hong khong im lang ===
 valid: ['a', 'b'] ('a', 'b')
 invalid: LoaiKhongTonTai: khong co loai giao hang 'khong_co' | __cause__: KeyError
 registry la state co chu (them key -> cach tao moi): ['a', 'b', 'n']

=== 3. Observer: N callback -> N lan goi ===
 so lan goi: 3 | dung tham so: [(0, 'hd-1'), (1, 'hd-1'), (2, 'hd-1')]

=== 4. Mot callback loi: fail-fast (dung hop dong hien tai) ===
 notify raise: ValueError: cb hong
 da chay: ['trc'] -> cai sau KHONG chay

=== 5. Vi pham hop dong: doi danh sach luc dang notify ===
 notify 1: ['a', 'ben-trong', 'moi'] | tong callback: 3
 notify 2: ['a', 'ben-trong', 'moi', 'moi'] -> so lan goi doi, im lang

=== 6. Bat bien kiem duoc, khong kiem bang cam giac ===
 du 5 callback: True | moi callback dung 1 lan: True
 thu tu = thu tu dang ky: True

OK chinh_sach
```

### Ba điều ví dụ này dạy bằng số liệu, không dạy bằng tuyên bố

**Mục 1 là thang bậc của Strategy.** `gia_chuan`/`gia_bac_thang`/`gia_khach_si` là ba hàm trần, và cả ba đã là chiến lược hợp lệ: cùng hợp đồng `(soluong, don_gia) → số`, nên `thanh_toan` chỉ việc gọi. Dòng thứ hai in ra **đúng** `[400000, 340000.0, 360000.0]` từ cùng một caller. Dòng thứ ba mới là điểm chính: thêm `"doi_tra"` vào `TRIENTHE` làm `so chien luoc` thành **4** mà **không sửa một ký tự nào** của `thanh_toan` — đó là toàn bộ cái được gọi là "mở để thêm, đóng để sửa", và nó không cần class. `GiamGiaTheoNgach` xuất hiện ở dòng cuối **vì** nó có state riêng (`ty_le`, `ngach`) và **hai** phép (`gia`, `mo_ta`) cùng đọc state đó: `400` (dưới ngạch, không giảm) và `810.0` (trên ngạch, giảm 10%). Nếu một chiến lược chỉ có một phép và không state, bản class của nó là nghi thức thuần.

**Mục 2 là chỗ quyết định, không phải chỗ API.** Ba hàm dựng sẵn (`list`, `tuple`, `set`) nằm trong registry — factory trong Python không cần "nhà máy", nó cần **một chỗ duy nhất biết loại nào tồn tại**. Hai quyết định được đo ở đây: khóa hỏng raise `LoaiKhongTonTai` **kèm `__cause__: KeyError`** (không trả `None`, không trả rỗng — so với một object rỗng thì lỗi nổ ở tầng ba, xa thủ phạm); và `DANG_KY_GIAO_HANG["dan_tu"] = set` chứng minh registry là **state có chủ sở hữu**: mutate nó là đổi hành vi của mọi lời gọi tương lai, nên mutation phải là hợp đồng có chủ đích (Bài 05 đã dạy đặt câu hỏi "ai được sửa object này"), không phải tác dụng phụ của một lần import.

**Mục 3–5 là ba mặt của cùng một hợp đồng.** Đếm: `N callback → N lần gọi`, mỗi callback đúng một lần với đúng tham số (`[(0, 'hd-1'), (1, 'hd-1'), (2, 'hd-1')]`). Lỗi: policy hiện tại là fail-fast — `notify raise: ValueError` và `da chay: ['trc']`, tức callback **sau** con hỏng đã **không** chạy; đây là hành vi thật của đoạn code, không phải điều khoản trích từ sách. Và mục 5 cho thấy vì sao phải **tự** cấm việc sửa danh sách lúc đang thông báo: Python không cấm, nên lần thông báo đầu tiên gọi luôn callback vừa chèn (`['a', 'ben-trong', 'moi']`), lần thứ hai gọi **bốn** lần cho cùng một sự kiện. Cùng dữ liệu, hai kết quả, **không một dòng báo lỗi nào** — loại im lặng mà cả chương này đã dạy nghi ngờ.

**Mục 6 là cách biến ba điều trên thành test.** `len(dem) == 5`, `sorted(dem) == list(range(5))`, `dem == list(range(5))` — kiểm số lần gọi, kiểm mỗi callback chạy đúng một lần, và kiểm thứ tự *như hợp đồng của chính implementation này*. Không có asserts về tốc độ, không có "pattern phải thế", và đó là lý do ba bất biến kia vẫn xanh khi ai đó đổi `LangNghe` sang `tuple` — lúc đó chính `dem == list(range(5))` là dòng báo hiệu hợp đồng đã đổi.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
