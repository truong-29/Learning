# Bài 08 — Lỗi thường gặp

> Track: Nâng cao (Advanced) · Bài 08

Chín lỗi dưới đây đều là **lỗi giao dịch**: trả tiền cho một hình thức mà vấn đề của bạn không đòi hỏi, hoặc không trả tiền cho một hợp đồng mà code của bạn thật sự đang dựa vào. Mọi số liệu là chạy thật trên CPython 3.11.9.

---

### 1. Bọc một phép không state vào class "cho có Strategy"

```python
class Giam10:
    def __init__(self):
        pass

    def tinh(self, goc):
        return goc * 0.9


class Giam20:
    def __init__(self):
        pass

    def tinh(self, goc):
        return goc * 0.8


print(Giam10().tinh(1000), Giam20().tinh(1000))   # 900.0 800.0
```

**Triệu chứng:** module đầy những class một method, `__init__` rỗng, và muốn thêm một mức giảm giá phải viết sáu dòng.

**Vì sao sai:** không có state riêng và chỉ một phép → hàm đã là chiến lược (mục 1.2). `lambda goc: goc * 0.9` và `Giam10().tinh` cùng đứng trong một dict; class không thêm gì ngoài nghi thức. "Tách rời" đến từ **gọi một cái tên**, không đến từ việc có một `class`.

**Cách nghĩ để tự sửa:** viết hàm trước. Chỉ đổi sang class khi xuất hiện (a) state riêng, hoặc (b) phép thứ hai đọc/ghi đúng state đó — cả hai đều là triệu chứng thật, đo được bằng số dòng `self.` trong thân class.

---

### 2. Caller vẫn phân nhánh theo *loại* chiến lược

```python
class GiamGiaTheoNgach:
    def __init__(self, ty_le, ngach):
        self.ty_le = ty_le
        self.ngach = ngach

    def gia(self, goc):
        return goc if goc < self.ngach else goc * (1 - self.ty_le)


def thanh_toan(chien_luoc, goc):
    if isinstance(chien_luoc, GiamGiaTheoNgach):     # ❌ co y
        return chien_luoc.gia(goc)
    return chien_luoc(goc)


print(thanh_toan(lambda g: g * 0.9, 1000), thanh_toan(GiamGiaTheoNgach(0.1, 500), 1000))
# 900.0 900.0
```

**Triệu chứng:** mỗi lần thêm chiến lược là phải quay lại `thanh_toan` thêm một `elif isinstance(...)`.

**Vì sao sai:** Strategy chỉ được gọi là tách rời khi caller chỉ biết **hợp đồng gọi**. `isinstance` nghĩa là caller còn biết tên cụ thể — bạn mới dời `if/elif` từ string sang class, và thêm vào đó một class.

**Cách nghĩ để tự sửa:** ép mọi chiến lược về **cùng signature** (cùng tên tham số, cùng kiểu kết quả) rồi gọi thẳng; hợp đồng ghi thành docstring một dòng. Test: thêm một chiến lược mới mà không sửa `thanh_toan` thì design còn sống; phải sửa là chết (mục 1.6).

---

### 3. Factory trả `None` (hoặc rỗng) khi khóa không hợp lệ

```python
DANG_KY = {"thuong": list}


def tao_thieu(loai):
    return DANG_KY.get(loai)               # ❌ co y: im lang


ket_qua = tao_thieu("hieu_toc")
print("ket qua:", ket_qua)                 # ket qua: None
try:
    print(len(ket_qua))
except TypeError as e:
    print("no no o xa loi that:", type(e).__name__ + ":", e)
```

**Triệu chứng:** `TypeError: object of type 'NoneType' has no len()` — báo ở chỗ dùng kết quả, cách chỗ sai hai ba tầng gọi.

**Vì sao sai:** "loai không tồn tại" là một **trạng thái nghiệp vụ** có tên; trả `None` là ném nó đi và để nó nổ dưới dạng vô danh. Đây đúng là bài học `raise ... from` của Bài 03 (Track 02).

**Cách nghĩ để tự sửa:** `raise LoaiKhongTonTai(...)` **kèm `from loi_goc`** để giữ `__cause__`; hoặc nếu thật sự muốn một giá trị mặc định, đặt nó thành tham số bắt buộc có tên (`mac_dinh=...`) — hợp đồng rõ còn hơn im lặng.

---

### 4. Registry bị sửa như tác dụng phụ

```python
DANG_KY = {"thuong": list}


def dang_ky_am(loai):
    DANG_KY[loai] = set                    # ❌ co y: ai import cung bi dinh


def test_mot():
    DANG_KY.clear()                        # test khong co che do don de
    DANG_KY["thuong"] = list


def test_hai():
    dang_ky_am("dan_tu")
    print("registry:", sorted(DANG_KY))


test_mot(); test_hai(); test_hai()
```

**Triệu chứng:** `sorted(DANG_KY)` cho kết quả khác nhau tùy **thứ tự test chạy trước**; trên máy soạn bài hai lần gọi `test_hai()` in ra cùng một list, nhưng chỉ vì nó *idempotent* — thêm một test khác xóa registry giữa chừng là câu chuyện khác.

**Vì sao sai:** registry là state cấp module, sống chung với mọi import (Bài 05 đã chỉ mặt họ lỗi này qua `MAC_DINH` và default mutable). "Đăng ký" không sai — sai khi nó là **tác dụng phụ vô chủ** không ai kiểm soát thứ tự.

**Cách nghĩ để tự sửa:** registry phải có chủ: một hàm đăng ký tường minh, test dựng registry cục bộ (`dict()` riêng, hoặc truyền registry vào factory như một tham số) thay vì xóa kho chung.

---

### 5. Tin rằng "Observer bảo đảm thứ tự thông báo"

```python
lang = {"a": lambda v: None, "b": lambda v: None}
danh_sach = ["a", "b"]
print(danh_sach == list(lang.keys()))      # True  (CPython 3.7+: dict giu thu tu chen)
```

**Triệu chứng:** code chạy đúng nhiều năm, rồi một hôm đổi chỗ chứa callback sang `set`:

```python
thu = set(["x", "y", "z"])
print(len(thu))                            # 3
```

**Vì sao sai:** thứ tự trong bài này đến từ **list**, tức từ *cách chúng ta chọn cài đặt* (mục 1.8), không từ pattern. Đổi container là đổi hợp đồng mà không ai báo.

**Cách nghĩ để tự sửa:** nếu thứ tự là yêu cầu nghiệp vụ (audit, billing), ghi nó vào docstring của `bao` và **test nó** (`dem == list(range(5))` như ví dụ mục 6 của `chinh_sach.py`). Nếu thứ tự không phải yêu cầu, đừng dựa vào nó ở chỗ nào.

---

### 6. Sửa danh sách subscriber *ngay trong lúc* thông báo

```python
class LangNghe:
    def __init__(self):
        self.callbacks = []

    def dang_ky(self, cb):
        self.callbacks.append(cb)

    def bao(self, v):
        for cb in self.callbacks:
            cb(v)


ket_qua = []
l = LangNghe()
l.dang_ky(lambda v: ket_qua.append("a"))


def chen(v):
    ket_qua.append("chen")
    l.dang_ky(lambda x: ket_qua.append("moi"))     # ❌ co y


l.dang_ky(chen)
l.bao("v")
print(ket_qua, "| tong:", len(l.callbacks))        # ['a', 'chen', 'moi'] | tong: 3
ket_qua.clear()
l.bao("v")
print(ket_qua)                                     # ['a', 'chen', 'moi', 'moi']
```

**Triệu chứng:** đã đo — lần thông báo đầu gọi **luôn** callback vừa được chèn; lần thứ hai in **bốn** phần tử cho cùng một sự kiện. Không exception, không cảnh báo.

**Vì sao sai:** vòng `for` trên list nhìn thấy phần tử thêm mới; đây không phải bug của Python mà là hệ quả của việc hai quy tắc ("đăng ký là append" + "thông báo là duyệt list") chạy lồng nhau. Bài này **đóng băng** hành vi: `dang_ky` chỉ được gọi ngoài `bao`.

**Cách nghĩ để tự sửa:** nếu nghiệp vụ buộc phải đăng ký trong lúc thông báo, đổi hợp đồng một cách có chủ đích — duyệt **bản chụp**: `for cb in list(self.callbacks)` — và viết luôn một test cho tình huống đó. Đừng để nó thành hành vi "tùy lần chạy".

---

### 7. Nuốt exception của callback "để notify không hỏng"

```python
class LangNghe:
    def __init__(self):
        self.callbacks = []

    def dang_ky(self, cb):
        self.callbacks.append(cb)


lang = LangNghe()
lan = []


def loi(v):
    raise ValueError("subscriber hong")


for cb in (lambda v: lan.append("trc"), loi, lambda v: lan.append("sau")):
    lang.dang_ky(cb)


def bao_nuot(v):
    for cb in lang.callbacks:
        try:
            cb(v)
        except Exception:
            pass                                    # ❌ co y: mat tin


bao_nuot("x")
print(lan)                                          # ['trc', 'sau']
```

**Triệu chứng:** kết quả "đẹp": cả hai callback lành vẫn chạy.

**Vì sao sai:** policy *có thật* (error isolation) nhưng ở đây nó được chọn **âm thầm** và `pass` thì xóa luôn bằng chứng. Người vận hành không còn cách nào biết một subscriber đang hỏng — đây là kiểu lỗi mà Bài 03 (Track 02) gọi là "exception bị bắt để biến mất".

**Cách nghĩ để tự sửa:** nếu chọn fail-fast (policy của bài này) thì để nguyên, và ghi docstring; nếu chọn cách ly thì **phải ghi lại được** tên subscriber hỏng và số lần hỏng, và test nào đó phải bắt được sự thay đổi đó. Một trong hai, không có `pass` trơ trọi.

---

### 8. Singleton hóa mọi thứ rồi gọi là "kiến trúc"

```python
class App:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.data = []
        return cls._instance


a = App(); b = App()
a.data.append(1)
print(b.data, a is b)                              # [1] True
```

**Triệu chứng:** hai biến khác tên, một object; thêm dữ liệu qua `a` thì `b` thấy.

**Vì sao sai:** module Python **đã** là singleton — `DATA = []` ở cấp module cho đúng hành vi này, ngắn hơn tám dòng. Cái `__new__` thêm vào chỉ đổi *hình thức*, còn chi phí thì giữ nguyên và nhân lên: state toàn cục thì không test cô lập được (Bài 05), thứ tự import thành hành vi (lỗi 4), và mọi hàm chạm `App()` đều nhận nhiều hơn tham số chúng khai báo.

**Cách nghĩ để tự sửa:** hỏi "object này cần **một instance**, hay cần **một chỗ sở hữu dữ liệu**?" — nếu là chỗ sở hữu, dựng object bình thường và **truyền nó đi**.

---

### 9. Tự tạo vấn đề để được dùng pattern

```python
class AdapterAPI:
    """'Thich nghi' mot ham thanh... chinh no."""

    def __init__(self, ham):
        self.ham = ham

    def goi(self, x):
        return self.ham(x)


def cong(x):
    return x + 1


print(AdapterAPI(cong).goi(2), cong(2))             # 3 3
```

**Triệu chứng:** một class một method, method chỉ gọi lại đúng một hàm có cùng signature.

**Vì sao sai:** Adapter chỉ có nghĩa khi tồn tại **hai API thật sự không khớp** (bên thứ ba, định dạng cũ). Ở đây "bên cần thích nghi" là chính ta viết ra, nên class không che giấu gì và không đổi được gì — `cong(2)` chạy y hệt, ngắn hơn.

**Cách nghĩ để tự sửa:** đọc lại bảng mục 1.9 và hỏi câu của mục 1.1: *vấn đề nào trong code của tôi sẽ biến mất nếu thêm cái này?* Nếu không chỉ ra được một dòng cụ thể, đừng thêm.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
