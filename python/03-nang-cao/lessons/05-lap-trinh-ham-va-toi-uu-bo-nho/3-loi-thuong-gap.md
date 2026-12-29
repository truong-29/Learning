# Bài 05 — Lỗi thường gặp

> Track: Nâng cao (Advanced) · Bài 05

Chín mục dưới đây đều đã chạy trên CPython 3.11.9 (Windows 10, máy soạn bài). Nhóm 1–3 là **`__slots__` bị hiểu sai**, 4–7 là **đo và biểu diễn bộ nhớ**, 8–9 là **side effect và alias**. Ba mục tốn tiền nhất (2, 5, 6) không raise gì cả: chúng chỉ khiến con số bạn tin là sai.

---

### 1. Tưởng `__slots__` làm object trở nên bất biến

```python
class PhienBanDinh:
    __slots__ = ("ma", "ten")

    def __init__(self, ma, ten):
        self.ma = ma
        self.ten = ten


dinh = PhienBanDinh("pm-0", "khanh")
dinh.ten = "linh"
print(dinh.ten)                              # linh
try:
    dinh.ghi_chu = "x"
except AttributeError as e:
    print(type(e).__name__ + ":", e)         # AttributeError: 'PhienBanDinh' object has no attribute 'ghi_chu'
```

**Triệu chứng:** bạn khai báo `__slots__`, rồi yên tâm rằng "không ai sửa được bản ghi nữa" — và một hàm khác đổi `dinh.ten` lúc 2 giờ sáng mà không ai biết.

**Vì sao sai:** `__slots__` chốt **tập tên thuộc tính**, không chốt **giá trị**. Tài liệu nói rất giới hạn: *"Without a `__dict__` variable, instances cannot be assigned new variables not listed in the `__slots__` definition."* Không có câu nào nói về immutability — và runtime xác nhận: `dinh.ten = "linh"` chạy ngon.

**Cách nghĩ để tự sửa:** muốn bất biến thì phải chọn công cụ khác cho việc đó: `namedtuple` (miễn phí `==`, `hash`, dùng làm khóa được), hoặc class chỉ có property không có setter. `__slots__` là công cụ **tiền**, bất biến là công cụ **hợp đồng** — hai câu hỏi khác nhau, đừng trả lời một câu bằng hai công cụ.

---

### 2. Nghĩ `__slots__` tự lan xuống class con

```python
class ChaCoSlots:
    __slots__ = ("ma", "ten")


class ConChay(ChaCoSlots):
    pass


c = ConChay()
c.thoi_gian = 5
print(hasattr(c, "__dict__"), c.thoi_gian)     # True 5
```

**Triệu chứng:** class mẹ khai báo slots, bạn tưởng cả họ tiết kiệm bộ nhớ; thực tế chỉ **một** subclass không khai báo là mọi instance của nó mang `__dict__` trở lại, y như class thường.

**Vì sao sai:** tài liệu ghi thẳng: *"child subclasses will get a `__dict__` and `__weakref__` unless they also define `__slots__` (which should only contain names of any additional slots)."* Cơ chế là mỗi class quyết định **phần của riêng nó**.

**Cách nghĩ để tự sửa:** nếu bạn nhân bản object của một họ class (node, bản ghi, điểm ảnh), hãy thêm `hasattr(mot_instance, "__dict__")` vào test khởi động — một dòng, chạy mỗi lần có người subclass. Và đọc lại chiều ngược: chính sự "không lan" này là thứ cho phép con thêm field động khi cần.

---

### 3. Đặt class variable trùng tên với slot

```python
# ❌ Cố ý sai: giá trị mặc định cấp class
class XungDot:
    __slots__ = ("ma",)
    ma = "mac-dinh"
```

**Triệu chứng:** lỗi nổ **ngay lúc định nghĩa class**, trước cả khi có instance nào: `ValueError: 'ma' in __slots__ conflicts with class variable` (đã chạy để kiểm).

**Vì sao sai:** `__slots__` tạo cơ chế lưu trữ cho tên đó ở cấp instance; một class variable cùng tên sẽ đè lên. Tài liệu vì vậy nói *"class attributes cannot be used to set default values for instance variables defined by `__slots__`"*.

**Cách nghĩ để tự sửa:** mặc định thì đặt trong `__init__` (`def __init__(self, ma="mac-dinh")`). Nếu cần một hằng số của cả class, đặt tên khác (`MA_MAC_DINH`) — lỗi class-definition là thứ mà chỉ cần import module là thấy, nên đừng để nó sống tới prod: một test "import được" cũng bắt được (Bài 11 Track 02).

---

### 4. Coi `sys.getsizeof` là dung lượng thật

```python
import sys

lon = {"a": [0] * 50_000, "b": [0] * 50_000}
nho = {"a": [0], "b": [0]}
print(sys.getsizeof(lon), sys.getsizeof(nho))   # 184 184
print(sys.getsizeof(lon["a"]))                   # 400056
```

**Triệu chứng:** "dict của tôi có 100 000 người dùng mà chỉ 184 byte" — rồi dung lượng thật của tiến trình phình lên mà bạn không giải thích được.

**Vì sao sai:** tài liệu: *"Only the memory consumption directly attributed to the object is accounted for, not the memory consumption of objects it refers to."* `getsizeof` của dict chỉ tính **bảng tra + tham chiếu**, không tính thứ bị tham chiếu.

**Cách nghĩ để tự sửa:** dùng `getsizeof` để so **hình dạng** (hai object cùng kiểu, cùng số slot) chứ không để báo cáo dung lượng. Muốn tổng, phải đệ quy (tài liệu trỏ *recursive sizeof recipe*) — và khi thật sự cần đo peak của cả chương trình, đó là việc của `tracemalloc` ở Bài 10, không phải của bài này.

---

### 5. Chép một con số byte vào code/test như hằng số

```python
import sys


class Diem:
    def __init__(self, x, y):
        self.x = x
        self.y = y


print([sys.getsizeof(Diem(i, i)) for i in range(4)])            # [56, 56, 56, 56]
print([sys.getsizeof(Diem(i, i).__dict__) for i in range(4)])   # [264, 256, 248, 240]
```

**Triệu chứng:** bạn viết `assert sys.getsizeof(d.__dict__) == 296`, test đỏ trên máy đồng nghiệp; hoặc worse, bạn ghi vào tài liệu thiết kế "mỗi node tốn 296 byte".

**Vì sao sai:** cùng một class, cùng một máy, **cùng một phiên**, `__dict__` báo bốn số khác nhau giảm dần; đo trên 1000 instance thì tập giá trị chỉ còn `{88}`. Kích thước dict phụ thuộc implementation và lịch sử cấp phát — và tài liệu còn cảnh báo kết quả *"does not have to hold true for third-party extensions as it is implementation specific"*.

**Cách nghĩ để tự sửa:** câu đúng để nói là **"có một chi phí dict trên mỗi instance, và nó đáng kể khi số instance lớn"**; câu sai là "nó là N byte". Muốn so sánh hai phương án, in **cả hai con số trên cùng một máy, cùng một lúc** và nói rõ điều kiện đo. Test thì kiểm **bất biến** (class có `__dict__` hay không, số slot bằng số field), không kiểm byte.

---

### 6. Đặt `list(...)` giữa đường ống "cho tiện index"

```python
import sys

SO_DONG = 200_000


def dong(i):
    for k in range(i):
        yield (k, k % 97)


one_pass = sum(1 for ma, _ in dong(SO_DONG) if ma % 2 == 0)
da_cap = [x for x in dong(SO_DONG)]
print(one_pass, len(da_cap), sys.getsizeof(da_cap))   # 100000 200000 1624056
```

**Triệu chứng:** code "stream" của bạn chạy được với 200 dòng, rồi chết ở 20 triệu dòng — dù không có dòng nào gọi là "tải hết vào memory" một cách rõ ràng.

**Vì sao sai:** mỗi `list(...)` (kể cả comprehension, `sorted(...)`, `dict(...)`, `set(...)`, `enumerate(..., start)` không, nhưng `sorted` thì có) là một **ranh giới vật hóa**: bộ nhớ phụ nhảy từ "số dòng đang sống" lên "số dòng tồn tại". Mục 1.4 đã đo: cùng dữ liệu, generator 208 byte, list 1 624 056 byte.

**Cách nghĩ để tự sửa:** trước mỗi lần vật hóa, trả lời một trong hai câu: *"tôi cần duyệt lại / cần chỉ mục / cần sắp"* (→ vật hóa là chính đáng, chỉ cần ghi chú), hoặc *"tôi chỉ tiện tay"* (→ đổi sang biến đếm/bộ đệm chặn). Tín hiệu để soát code: tìm `list(` xuất hiện **giữa** hai vòng `for` trên cùng một pipeline.

---

### 7. Tin rằng generator tự động tiết kiệm, kể cả khi nguồn đã nằm gọn trong RAM

```python
import sys

nguyen = [str(i) for i in range(50_000)]
danh_nghia_nho = (x.upper() for x in nguyen)
print(sys.getsizeof(danh_nghia_nho), sys.getsizeof(nguyen))   # 208 444376
```

**Triệu chứng:** "chuyển sang generator rồi, tiết kiệm bộ nhớ" — nhưng bộ nhớ không giảm một byte nào.

**Vì sao sai:** generator chỉ trì hoãn **phần việc của nó**; nó vẫn giữ tham chiếu tới nguồn. Nếu nguồn là một list đã vật hóa, cái list 444 376 byte kia vẫn sống cho tới khi generator chết. `getsizeof(generator)` = 208 byte là bằng chứng cho mục 4, không phải bằng chứng cho sự tiết kiệm.

**Cách nghĩ để tự sửa:** hỏi "**vật thể lớn nhất đang được giữ là gì**", không hỏi "hàm của tôi có `yield` không". Tiết kiệm chỉ thật khi *nguồn* cũng được sinh lười (đọc file từng dòng, `range`, generator chain từ đầu tới cuối). Đây là chỗ Bài 10 sẽ cho công cụ đo thật; ở Bài 05, bạn chỉ cần lập luận đúng: generator **không giải phóng** thứ nó tham chiếu.

---

### 8. Trả về / sửa một object chia sẻ, rồi gọi đó là "hàm thuần túy"

```python
MAC_DINH = {"pm-0": 0}


def ghi_them(ma, dem_so=MAC_DINH):
    dem_so[ma] = dem_so.get(ma, 0) + 1
    return dem_so


lan_1 = ghi_them("pm-0")
lan_2 = ghi_them("pm-0")
print(lan_1 is lan_2, lan_1, MAC_DINH)   # True {'pm-0': 2} {'pm-0': 2}
```

**Triệu chứng:** gọi một hàm hai lần với **cùng tham số** mà được hai kết quả khác nhau; hai test chạy riêng thì đỗ, chạy cùng suite thì một test đỏ.

**Vì sao sai:** kết quả của hàm phụ thuộc vào (a) object chia sẻ nằm ngoài tham số — đúng bài học `@cache` của Bài 02, và (b) tham biến mặc định: `dem_so=MAC_DINH` binding một object **duy nhất** vào hàm ngay lúc dòng `def` chạy (mục 1.2 đã đo bằng `dem_ma`), nên "hai lời gọi độc lập" chỉ là cách đọc code, không phải cách code chạy.

**Cách nghĩ để tự sửa:** viết test "hai lần gọi, cùng input, phải cho cùng output" — và nếu không cho được, hàm của bạn **nhận nhiều tham số hơn bạn khai báo**: hãy khai báo nốt cái đó (đưa `dem_so` vào tham số bắt buộc, hoặc trả về bản mới).

---

### 9. "Sửa tại chỗ nhanh hơn" mà không kiểm tra ai còn giữ object

```python
def them_diem_mutable(ds, x):
    ds.append(x)
    return ds


def them_diem_immutable(ds, x):
    return ds + [x]


ban_goc = [1, 2]
nguoi_giu = ban_goc
a = them_diem_mutable(ban_goc, 3)
print(ban_goc, nguoi_giu, a is ban_goc)      # [1, 2, 3] [1, 2, 3] True
ban_goc = [1, 2]
b = them_diem_immutable(ban_goc, 3)
print(ban_goc, b)                             # [1, 2] [1, 2, 3]
```

**Triệu chứng:** hàm "tiện" sửa luôn dữ liệu mà người gọi vẫn đang giữ, và mọi phép tính tiếp theo trên `nguoi_giu` chạy trên dữ liệu đã bị đổi — không lỗi, không cảnh báo.

**Vì sao sai:** mutation chỉ rẻ khi **một mình bạn** sở hữu object. Vừa có alias vừa có sửa tại chỗ thì chi phí không nằm ở CPU mà ở chỗ bạn phải nhớ *ai đang nhìn*. Bên kia cũng có giá của nó: `ds + [x]` chép `len(ds)` con trỏ, nên đặt nó trong vòng lặp `n` lần là `O(n²)` — đúng cái bẫy `s = s + "x"` đã đo ở Bài 01 mục 1.7 (kèm điều chú ý: CPython có tối ưu riêng cho phép nối, nên **thời gian đo được không phải bằng chứng về bậc**).

**Cách nghĩ để tự sửa:** chọn theo quyền sở hữu, không chọn theo "nhanh hơn": *object chỉ mình hàm này tạo ra và không ai giữ → sửa; object được truyền vào → trả về bản mới hoặc nói rõ trong docstring rằng hàm đổi đầu vào* (Bài 11: docstring là hợp đồng).

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
