# Bài 08 — Kiến thức cơ bản

> Track: Nâng cao (Advanced) · Bài 08
> Mọi số liệu là **kết quả chạy thật trên CPython 3.11.9 / Windows 10**, kiểm bằng số đếm và quan hệ — không bằng cảm giác.

## 📖 1. Kiến thức cơ bản

### 1.1. Pattern là một giao dịch, không phải một bộ trang phục

Mỗi design pattern trả lời **đúng một vấn đề thiết kế**, và cái giá của nó là độ phức tạp nó thêm vào. Câu hỏi của bài này không phải "pattern này viết thế nào" mà là:

> **Vấn đề của bạn có đáng trả cái giá đó không — và Python đã đưa sẵn cho bạn bao nhiêu phần của pattern rồi?**

Vì Python có hàm bậc cao, dict và duck typing, **phần nhiều pattern GoF thu về thành một hàm hoặc một dict**. Bài này dạy đúng ba họ có thật trong code Python, và dạy cách nhận ra lúc *không nên* dùng pattern nào cả.

| Vấn đề thiết kế | Giải pháp tối thiểu trong Python | Khi nào cần thêm hình thức |
|---|---|---|
| Đổi thuật toán theo cấu hình/dữ liệu | một hàm, hoặc **dict hàm** | chiến lược có state riêng + nhiều phép → class |
| Chọn cách dựng object theo loại | một **hàm factory** + dict registry | họ sản phẩm song song, mở theo trục → (bài này KHÔNG đi tới Abstract Factory) |
| Nhiều nơi cần biết một chuyện vừa xảy ra | **list callback** | cần hủy đăng ký / giữ reference yếu → bài này dừng lại, nói rõ giới hạn |

Ba họ được dạy: **Strategy**, **Factory function + registry**, **Observer-as-callbacks**. Mọi thứ khác trong mục 1.9.

### 1.2. Strategy bậc nhất: một hàm đã là một chiến lược

Bài 02 (Track 02) đã dạy truyền hàm như một giá trị. Chiến lược *chính là* giá trị đó:

```python
def gia_chuan(soluong, don_gia):
    return soluong * don_gia


def gia_bac_thang(soluong, don_gia):
    return soluong * don_gia * (1 - min(soluong, 3) * 0.05)


def gia_khach_si(soluong, don_gia):
    return soluong * don_gia * 0.90


def thanh_toan(xu_ly, soluong, don_gia):
    return xu_ly(soluong, don_gia)


print([thanh_toan(h, 4, 100_000) for h in (gia_chuan, gia_bac_thang, gia_khach_si)])
# [400000, 340000.0, 360000.0]
```

Ba hàm, **một hợp đồng**: cùng nhận `(soluong, don_gia)`, cùng trả một số. Không interface, không lớp rỗng, không `abc`. Đó là toàn bộ "Strategy" ở bậc thấp nhất — và nó đã đủ cho phần lớn code thật.

### 1.3. Strategy bậc hai: dict hàm khi lựa chọn đến từ dữ liệu

Khi *tên* chiến lược đến từ string/config/dữ liệu và mỗi lựa chọn là **một phép không state**, thứ bạn cần là một registry:

```python
def gia_chuan(soluong, don_gia):
    return soluong * don_gia


def gia_bac_thang(soluong, don_gia):
    return soluong * don_gia * (1 - min(soluong, 3) * 0.05)


def gia_khach_si(soluong, don_gia):
    return soluong * don_gia * 0.90


TRIENTHE = {
    "chuan": gia_chuan,
    "bac_thang": gia_bac_thang,
    "khach_si": gia_khach_si,
}


def thanh_toan_theo_kieu(kieu, soluong, don_gia):
    return TRIENTHE[kieu](soluong, don_gia)


them = {"doi_tra": lambda s, g: s * g * 0.5}
TRIENTHE.update(them)
print(thanh_toan_theo_kieu("doi_tra", 2, 100_000), "|", len(TRIENTHE))
# 100000.0 | 4
```

Đã đo: thêm một chiến lược mới **chỉ** là thêm một dòng registry — `thanh_toan_theo_kieu` không đổi một ký tự nào. Đó chính là điều người ta muốn nói bằng "mở để thêm, đóng để sửa", và nó không cần tới một dòng class nào.

Dùng dict khi: **lựa chọn đến từ dữ liệu**, **số lựa chọn nhỏ**, **mỗi lựa chọn là một phép không state**. Thiếu một trong ba điều đó thì hoặc hàm đơn lẻ là đủ, hoặc sang mục 1.4.

### 1.4. Strategy bậc ba: class — chỉ khi nó có việc thật để làm

```python
class GiamGiaTheoNgach:
    def __init__(self, ty_le, ngach):
        self.ty_le = ty_le
        self.ngach = ngach

    def gia(self, goc):
        return goc if goc < self.ngach else goc * (1 - self.ty_le)

    def mo_ta(self):
        return "giam {:.0%} tu {:.0f}".format(self.ty_le, self.ngach)


gg = GiamGiaTheoNgach(0.1, 500)
print(gg.gia(400), gg.gia(900), "|", gg.mo_ta())
# 400 810.0 | giam 10% tu 500
```

Lớp này **kiếm được chỗ đứng** vì hai lý do thật: nó mang state riêng (`ty_le`, `ngach`) và nó có **hai** phép (`gia`, `mo_ta`) cùng thao tác trên state đó. Một chiến lược một phép, không state mà bọc vào class có `__init__` + một method duy nhất chỉ để "ra vẻ OOP" là **nghi thức không người trả tiền** — so với `lam_gia(0.1)` trả về một lambda, bản class dài gấp ba mà nói ít hơn.

### 1.5. Bảng quyết định (chốt)

| Hình dạng việc | Dụng cụ | Vì sao |
|---|---|---|
| một phép, không state | **hàm** | không có gì để giấu |
| nhiều lựa chọn có tên, mỗi lựa chọn một hàm | **dict hàm** | tra theo dữ liệu, thêm không sửa caller |
| state riêng + nhiều phép trên state đó | **class** | state cần một chỗ thuộc về |

### 1.6. Dấu hiệu thiết kế **đã hỏng**: caller phân nhánh theo loại chiến lược

Câu kiểm duy nhất đáng hỏi cho một "Strategy" được cho là đã tách rời:

```python
def thanh_toan_bad(chien_luoc, soluong, don_gia):
    if isinstance(chien_luoc, GiamGiaTheoNgach):      # ❌ co y
        ...
```

Nếu caller phải biết **tên cụ thể** của chiến lược, thì chiến lược chưa bị tách rời — bạn chỉ mới dời `if/elif` sang chỗ khác và thêm vào đó một class. Hợp đồng đúng là hợp đồng **hành vi** (nhận gì, trả gì), không phải hợp đồng **kiểu**. Đây cũng là chỗ `abc`/`Protocol` thường bị gọi tới nhầm: chúng mô tả giao thức mà duck typing + một hàm đã thỏa mãn rồi.

### 1.7. Factory function + registry

Ba mảnh, theo đúng thứ tự đó:

```python
class LoaiKhongTonTai(Exception):
    pass


DANG_KY = {"thuong": list, "hieu_toc": tuple}


def tao(loai, du_lieu):
    try:
        factory = DANG_KY[loai]
    except KeyError as loi_goc:
        raise LoaiKhongTonTai("khong co loai {!r}".format(loai)) from loi_goc
    return factory(du_lieu)


print(tao("thuong", "ab"), tao("hieu_toc", "ab"))
# ['a', 'b'] ('a', 'b')
try:
    tao("khong_co", "ab")
except LoaiKhongTonTai as e:
    print(type(e).__name__ + ":", e, "| __cause__:", type(e.__cause__).__name__)
```

Đã đo: `LoaiKhongTonTai: khong co loai 'khong_co' | __cause__: KeyError`. Hai quyết định sư phạm ở đây:

1. **Khoa học về khóa hỏng:** `tao` không trả `None` và không trả `[]`. Trả về một object rỗng khiến lỗi "loai không tồn tại" biến thành lỗi `AttributeError` ba tầng xa hơn — chính là kiểu lỗi mà Bài 03 (Track 02) đã dạy chặn bằng `raise ... from`.
2. **`from loi_goc` giữ lại chuỗi nguyên nhân**, nên người đọc vẫn thấy `KeyError` gốc (`__cause__`).

**Registry là state có chủ sở hữu.** Nó sống ở cấp module, và mọi thay đổi với nó đổi luôn hành vi của các lời gọi *tương lai*:

```python
class LoaiKhongTonTai(Exception):
    pass


DANG_KY = {"thuong": list, "hieu_toc": tuple}


def tao(loai, du_lieu):
    try:
        factory = DANG_KY[loai]
    except KeyError as loi_goc:
        raise LoaiKhongTonTai("khong co loai {!r}".format(loai)) from loi_goc
    return factory(du_lieu)


DANG_KY["dan_tu"] = set
print(sorted(tao("dan_tu", "banana")))        # ['a', 'b', 'n']
```

Đo được: thêm một khóa → `tao` hiểu thêm một loại, không sửa `tao`. Nhưng cũng chính vì vậy, **mutation phải là một hợp đồng có chủ đích** (ai được đăng ký, đăng ký lúc nào, test có cô lập được không) — chứ không phải một tác dụng phụ của việc import. Bài 05 (Track 03) đã đặt câu hỏi "hàm này có sửa thứ nó không nhận không?"; với registry, câu hỏi là "ai được phép sửa cái kho này, và từ lúc nào?".

Decorator để tự đăng ký **không** thuộc phạm vi bài này: Bài 08 (Track 02) đã kể "đăng ký" là một trong những ứng dụng đáng dùng decorator (mục 1.10 của bài đó) — ở đây bạn chỉ cần biết kỹ thuật đó tồn tại và nằm ở đâu.

### 1.8. Observer = một list callback, và hợp đồng của nó

```python
class LangNghe:
    def __init__(self):
        self.callbacks = []

    def dang_ky(self, cb):
        self.callbacks.append(cb)

    def bao(self, vu_kien):
        for cb in self.callbacks:
            cb(vu_kien)


da_nhan = []
lang = LangNghe()
for i in range(3):
    lang.dang_ky(lambda v, i=i: da_nhan.append((i, v)))
lang.bao("hd-1")
print(len(da_nhan), da_nhan)          # 3 [(0, 'hd-1'), (1, 'hd-1'), (2, 'hd-1')]
```

Bốn điều **đo được**, và mỗi điều là một phần của hợp đồng:

- **N callback → đúng N lần gọi**, mỗi callback nhận đúng tham số.
- **Thứ tự là thứ tự đăng ký** — đó là hợp đồng *của cách dùng list này*, **không phải** "Observer pattern bảo đảm thứ tự". Đổi sang `set` thì trật tự đó biến mất, và chẳng ai báo lỗi.
- **Một callback raise → `bao` raise**: các callback trước đã chạy, các callback **sau không chạy**. Đo được: `notify raise: ValueError: cb hong` rồi `da chay: ['trc']`.
- **Không đổi danh sách lúc đang thông báo.** Python **không cấm** việc đó — và vì không cấm, nó im lặng đổi kết quả:

```python
class LangNghe:
    def __init__(self):
        self.callbacks = []

    def dang_ky(self, cb):
        self.callbacks.append(cb)

    def bao(self, vu_kien):
        for cb in self.callbacks:
            cb(vu_kien)


ket_qua = []
l3 = LangNghe()
l3.dang_ky(lambda v: ket_qua.append("a"))


def chen_cb(v):
    ket_qua.append("ben-trong")
    l3.dang_ky(lambda x: ket_qua.append("moi"))      # ❌ co y: mutation luc duyet


l3.dang_ky(chen_cb)
l3.bao("v")
print(ket_qua)                                       # ['a', 'ben-trong', 'moi']
ket_qua.clear()
l3.bao("v")
print(ket_qua, "| tong:", len(l3.callbacks))         # ['a', 'ben-trong', 'moi', 'moi'] | tong: 4
```

Lần thông báo **đầu tiên** đã gọi luôn callback vừa được chèn (vòng `for` trên list nhìn thấy phần tử thêm mới); lần thứ hai gọi **bốn** lần cho cùng một sự kiện. Đó là lý do bài này **đóng băng** hành vi: `dang_ky` chỉ được gọi ngoài `bao`. Đây là ràng buộc thiết kế ta chọn, không phải luật của Python — nói rõ để sau này bạn nới ra thì biết mình đang đổi hợp đồng chứ không phải đang "sửa bug".

Cùng danh sách đó, một policy khác cũng hợp lệ (chỉ để biết, **không** triển khai ở bài này): bắt từng callback và đi tiếp. Nó đổi đúng một thứ — *ai* chịu trách nhiệm khi một subscriber hỏng — và cái giá là một exception bị nuốt có chủ đích.

### 1.9. Cái còn lại: vì sao KHÔNG dạy các pattern kia ở đây

| Không dạy | Vì sao, với đúng trục của bài này |
|---|---|
| **Singleton** | một biến module **đã là** singleton; thêm class để bọc một cái dict toàn cục là thêm hình thức, và mang theo toàn bộ chi phí của state chia sẻ mà Bài 05 đã liệt kê |
| **Service Locator / DI container** | đổi `import` rõ ràng thành tra cứu âm thầm; thứ bạn mất là khả năng đọc "object này đến từ đâu" |
| **Abstract Factory** | giả định nhiều *họ* sản phẩm song song; không có giả định đó thì nó chỉ là Factory lồng thêm một tầng |
| **Builder cho object nhỏ** | `__init__` + giá trị mặc định đã làm việc của nó; Builder chỉ đáng khi có hàng chục tham số tùy chọn và nhiều bước dựng |
| **Template Method** | ở Python, "hook" chính là truyền một hàm — tức Strategy mục 1.2, không cần thêm một lớp cha trừu tượng |
| **Adapter** | chỉ có nghĩa khi có **một API thật sự không khớp**; tự viết cả hai bên rồi "thích nghi" là bịa vấn đề |
| **Context manager (`__enter__`/`__exit__`)** | là **công cụ quản lý tài nguyên** (`with`) chứ không phải pattern giải quyết bài toán thiết kế; đã dùng từ Track 01 Bài 10 |
| **Lớp interface rỗng, `abc`/`abstractmethod`, `typing.Protocol`** | ở bậc chiến lược mà mục 1.2–1.3 mô tả, duck typing + một hàm đã thỏa hợp đồng; xem mục 1.6 |
| **`dataclass`** | là *cái neo sinh sẵn* cho struct dữ liệu, không phải pattern thiết kế; thuộc bài khác, và dùng nó ở đây sẽ che mất câu hỏi "ai sở hữu object" |
| **Command** | hình dạng "mỗi lệnh một hàm" bạn **đã gặp** ở Bài 12 (Track 02) với subcommand + `argparse`; bài này không biến nó thành pattern thứ tư |

### 1.10. Bảng quyết định của cả bài

| Triệu chứng trong code của bạn | Bước đi |
|---|---|
| `if/elif` theo chuỗi để chọn cách tính | dict hàm (1.3) |
| thêm một lựa chọn mà phải sửa chỗ gọi | registry/factory (1.7) |
| chiến lược có state riêng + ≥ 2 phép | class (1.4) |
| caller `isinstance` vào chiến lược | **thiết kế chưa xong**, quay lại 1.6 |
| "việc này xảy ra thì chỗ kia phải biết" | list callback + hợp đồng 1.8 |
| chỉ là gom dữ liệu vào một object nhỏ | hàm trả dict/tuple — **không** pattern nào cả |

**Bài này không dùng** (để dành, và không cần cho bài tập): `abc`/`abstractmethod`, `typing.Protocol` và các thiết bị `typing`, `dataclass`, `functools.singledispatch`, `functools.cached_property`, `weakref`, `__enter__`/`__exit__`, decorator-tự-đăng-ký (đã ở Bài 08 Track 02), Abstract Factory/Builder/Service Locator/DI container.

Sợi dây sang Bài 09: ba họ pattern ở đây đều dựa trên một cơ chế duy nhất — **gọi một object mà không cần biết nó là loại gì**. Bài 09 giải thích đúng chỗ đó máy chạy thế nào: `type()` tìm method ở đâu, `self` bind ra sao, và vì sao một số hành vi (như `len(x)`) lại *không* lấy từ instance như bạn tưởng.
