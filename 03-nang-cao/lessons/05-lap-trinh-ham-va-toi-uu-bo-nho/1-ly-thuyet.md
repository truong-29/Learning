# Bài 05 — Kiến thức cơ bản

> Track: Nâng cao (Advanced) · Bài 05
> Mọi con số trong bài này là **quan sát trên CPython 3.11.9 / Windows 10 / máy soạn bài**, không phải cam kết của ngôn ngữ.

## 📖 1. Kiến thức cơ bản

### 1.1. Bài này đổi trục nào

Ba bài trước dạy bạn *tính đúng và tính nhanh*. Bài này dạy một trục khác, ít được để ý nhưng quyết định chất lượng code: **một dữ liệu được *biểu diễn* như thế nào, và cái giá của cách biểu diễn đó**.

| Câu hỏi | Bài trước trả lời | Bài này trả lời |
|---|---|---|
| Vòng này chạy bao nhiêu thao tác? | Bài 01 (Big-O) | — |
| Danh sách này **tốn** gì, và tốn **khi nào**? | — | mục 1.4–1.5 |
| Hàm này có được phép **sửa** dữ liệu không? | Bài 11 (test) nói test khó hơn | mục 1.2 |
| Cùng dữ liệu, ba cách dựng — chọn cách nào? | — | mục 1.3 + 1.6 |
| Vì sao `dict`/`set` của tôi "trông nhỏ" mà RAM tăng? | — | mục 1.5 |

Không có API mới đáng kể trong bài: thứ mới là **thói quen hỏi "chi phí này nằm ở đâu"**.

### 1.2. Hai kiểu hàm, và cái giá của kiểu thứ hai

Trước hết một mảnh cần chốt **ngay ở đây**, vì cả bài này sẽ dùng nó: object đứng sau dấu `=` của một tham số mặc định được tạo **một lần, khi dòng `def` chạy** — không phải mỗi lần gọi hàm.

```python
def dem_ma(ma, so_lan=[]):          # [] nay duoc tao LUC dinh nghia ham
    so_lan.append(ma)
    return len(so_lan)


print(dem_ma("a"), dem_ma("a"), dem_ma("b"))          # 1 2 3


def dem_ma_dung(ma, so_lan=None):  # y dinh "moi lan goi mot list moi"
    if so_lan is None:
        so_lan = []
    so_lan.append(ma)
    return len(so_lan)


print(dem_ma_dung("a"), dem_ma_dung("a"), dem_ma_dung("b"))   # 1 1 1
```

Bốn ý đủ dùng cho bài này — và chỉ thế thôi, đây không phải bài về tham số:

1. Giá trị mặc định là một **object thật** gắn vào hàm tại lúc định nghĩa.
2. Nếu object đó mutable, mọi lời gọi cùng sửa **một chỗ** → kết quả **tích lũy giữa các lời gọi** (`1 2 3` ở trên, không phải `1 1 1`).
3. Ý định "mỗi lần gọi một object mới" phải viết bằng `None` rồi tạo bên trong hàm.
4. Đây không phải lỗi cú pháp mà là lỗi **hợp đồng**: và đó chính là câu hỏi mà cả bài này cứ quay lại — *hàm này có sửa thứ nó không nhận không?*

Với hai hàm dưới đây, cùng mảnh cơ chế đó đứng sau:

```python
MAC_DINH = {"pm-0": 0}


def ghi_them(ma, dem_so=MAC_DINH):
    """Sửa trạng thái chia sẻ, rồi trả về chính nó."""
    dem_so[ma] = dem_so.get(ma, 0) + 1
    return dem_so


def ghi_khong_doi(ma, dem_so):
    """Dựng bản mới, trả bản mới; đầu vào đứng yên."""
    ban_moi = dict(dem_so)
    ban_moi[ma] = ban_moi.get(ma, 0) + 1
    return ban_moi


lan_1 = ghi_them("pm-0")
lan_2 = ghi_them("pm-0")
print(lan_1 is lan_2, lan_1)          # True {'pm-0': 2}
print(MAC_DINH)                        # {'pm-0': 2}
dau_vao = {"pm-0": 0}
print(ghi_khong_doi("pm-0", dau_vao), dau_vao)   # {'pm-0': 1} {'pm-0': 0}
```

Ba chuyện xảy ra cùng lúc ở hàm đầu:

1. Hai lời gọi **độc lập trên giấy** lại cho ra kết quả phụ nhau (`{'pm-0': 2}` ở lần gọi thứ hai).
2. `lan_1 is lan_2` — cùng một object. Bạn không còn "một giá trị", bạn có **một cái tên khác trỏ vào cùng chỗ cũ**; Bài 04 (Track 02) đã dạy phân biệt giá trị vs identity, ở đây nó thành bug thật.
3. Biến module `MAC_DINH` bị đổi **từ trong một hàm mà nó không được truyền vào**. Đây đúng là cơ chế vừa chốt ở đầu mục này — giá trị mặc định `dem_so` được gắn một lần lúc định nghĩa, nên hai lời gọi dùng chung một dict — nay hiện ra dưới dạng thiết kế chứ không dạng cú pháp.

Kiểu thứ hai không "sang" hơn, nó chỉ đổi chỗ trả giá: **một lần sao chép mỗi lời gọi**. Bảng đổi chác thật sự:

| | Sửa tại chỗ (mutation) | Dựng bản mới (rebuild) |
|---|---|---|
| Chi phí mỗi lần gọi | không sao chép | `O(k)` với `k` = kích thước dữ liệu |
| Đọc code sau 6 tháng | phải biết ai còn giữ object này | chỉ cần nhìn tham số và kết quả |
| Test | test nọ nhiễm state test kia (Bài 11 Track 02) | chạy hai lần cho cùng kết quả là test được |
| Parallel/an toàn | phải có Lock (Bài 06) | bản sao không tranh chấp |

Quy tắc thực dụng, không phải giáo điều: **mặc định là dựng và trả về**; chỉ sửa tại chỗ khi (a) dữ liệu lớn và phép dựng lại xuất hiện trong vòng lặp nóng, và (b) bạn kiểm soát được *ai còn nhìn thấy* object đó. Hai điều kiện này chính là nội dung mục 1.3.

### 1.3. Bất biến (immutability) là một ràng buộc thiết kế, không phải một kiểu dữ liệu

Quên "tuple khác list ở chỗ nào" (đã học ở Track 01). Câu hỏi ở đây là: **khi nào việc "không đổi được" giúp bạn lập luận đúng hơn, và nó đắt ở đâu**.

```python
ban_ghi_dai = tuple(range(1000))
dai = list(range(1000))

sau = ban_ghi_dai[:500] + (999,) + ban_ghi_dai[501:]
dai[500] = 999
print(len(sau), ban_ghi_dai[500])   # 1000 500
print(dai[500])                      # 999
```

- Bản tuple mới **dài đúng** bằng bản cũ: rebuild là `O(k)` và copy `k` con trỏ. Đã đo trên máy soạn bài (quan sát, không phải bảng chuẩn): dựng lại tuple ở vị trí giữa mất `0,004 ms` với `k = 10`, `0,010 ms` với `k = 1 000` và `2,65 ms` với `k = 100 000`, trong khi gán `dai[500] = 999` trên list vẫn quanh `0,002 ms` ở cả ba cỡ. Nghĩa là: **immutable = mọi sửa đổi đều trả giá theo kích thước dữ liệu**, không phải "immutable rẻ vì chia sẻ".
- Cái bạn mua: tuple đó, hay một `namedtuple`, **hash được**. `PhienBanMuc("pm-0", "khanh", 3) == PhienBanMuc("pm-0", "khanh", 3)` nên `{ban_a, ban_b}` có **1** phần tử. Với class mutable, bạn phải quyết định `__eq__`/`__hash__` như Bài 04, và nếu thuộc tính đổi sau khi vào set thì dữ liệu thành ma.
- Cái bạn mua thêm: **không có alias surprise**. Nếu hàm nhận một list và "sửa hộ một chút", mọi người gọi trước đó đều nhận bản đã sửa. Nếu hàm nhận tuple và cần sửa, nó buộc phải trả về cái mới — người gọi không thể bỏ sót.

Không có nghĩa vụ chọn một phía cho cả chương trình. Pattern hay dùng: **dữ liệu vào/vai trò khóa thì bất biến, vùng làm việc tạm (buffer, accumulator) thì mutable** — vì vùng tạm chỉ một người sở hữu.

### 1.4. Ranh giới vật hóa: chỗ `list(...)` ăn mất lợi thế

Track 02 Bài 07 đã dạy generator *chạy lười*: thân hàm chỉ chạy khi có người gọi `next()`. Bài này hỏi câu khác: **một dòng dữ liệu đi qua đường ống thì có bao nhiêu dòng "đang sống" cùng một lúc**.

```python
def dong_nguyen_thuy(n=200_000):
    for i in range(n):
        yield f"pm-{i % 5}", i % 97, "khanh"


def ghep_doi(dong, thong_ke):
    bo_nhat = []
    for ma, so_lan, ten in dong:
        bo_nhat.append((ma, so_lan))
        thong_ke["song_max"] = max(thong_ke["song_max"], len(bo_nhat))
        if len(bo_nhat) == 2:
            thong_ke["da_xu_ly"] += 1
            yield bo_nhat
            bo_nhat = []


thong_ke = {"song_max": 0, "da_xu_ly": 0}
for cap in ghep_doi(dong_nguyen_thuy(), thong_ke):   # 200 000 dòng
    ...
print(thong_ke["da_xu_ly"], thong_ke["song_max"])     # 100000 2
```

Đã đo: 200 000 dòng đi qua, **số bản ghi sống đồng thời lớn nhất là 2**. Bộ nhớ phụ của cả đường ống không đổi theo `n` — đúng bất biến của "vùng làm việc bị chặn" mà Bài 01 đã dùng.

Bây giờ đặt một `list(...)` vào giữa:

```python
import sys

g10 = (x * x for x in range(10))
g10m = (x * x for x in range(10_000_000))
print(sys.getsizeof(g10), sys.getsizeof(g10m))        # 208 208
vat_hoa = list((f"pm-{i % 5}", i % 97, "khanh") for i in range(200_000))
print(sys.getsizeof(vat_hoa))                          # 1624056
```

Ba kết luận:

1. **Vật hóa phá ngay lập tức** cái `O(1)` bộ nhớ ở trên: 208 byte của generator đổi thành 1 624 056 byte của list.
2. **Kích thước bản thân generator không nói gì về nguồn**: generator của 10 dòng và của 10 triệu dòng đều báo 208 byte. Đó là *quan sát shallow* (mục 1.5), không phải "generator rẻ hơn theo bản chất".
3. **`list(...)` không phải lỗi**. Nó là lựa chọn đúng khi bạn cần duyệt lại (iterator chỉ đi một lượt — Bài 07 Track 02), cần chỉ mục, cần sắp xếp, hoặc cần dữ liệu nhỏ. Lỗi là khi nó xuất hiện **giữa** một đường ống chỉ để "cho tiện index".

Bảng câu hỏi trước mỗi `list(...)`:

| Câu hỏi | Nếu "có" |
|---|---|
| Nguồn có bị tốn nếu giữ toàn bộ không? | để stream, đừng vật hóa |
| Tôi có cần phần tử thứ `i` hoặc duyệt hai lần không? | vật hóa là chính đáng |
| `n` có thể tăng theo dữ liệu thật (file, API) không? | giả sử "có", thiết kế stream |

### 1.5. `sys.getsizeof` đo cái gì — và không đo cái gì

Tài liệu `sys` nói hai câu quan trọng:

- *"Only the memory consumption directly attributed to the object is accounted for, not the memory consumption of objects it refers to."*
- *"getsizeof() calls the object's `__sizeof__` method and adds an additional garbage collector overhead if the object is managed by the garbage collector."*

Nghĩa là phép đo **shallow**. Minh họa đã đo:

```python
import sys

lon = {"a": [0] * 50_000, "b": [0] * 50_000}
nho = {"a": [0], "b": [0]}
print(sys.getsizeof(lon), sys.getsizeof(nho))   # 184 184
print(sys.getsizeof(lon["a"]))                   # 400056
```

Hai dict cùng báo **184** byte, dù một bên trỏ vào 100 000 số nguyên. Muốn biết tổng, phải đi đệ quy (tài liệu trỏ tới *recursive sizeof recipe*) — hoặc dùng công cụ chuyên dụng, cái mà Bài 10 (`timeit`/`cProfile`) sẽ giới thiệu cùng `tracemalloc`.

Và **đừng ghi một con số byte vào code như hằng số**. Đã đo trên chính máy này với một class hai thuộc tính:

```python
import sys


class Diem:
    def __init__(self, x, y):
        self.x = x
        self.y = y


print([sys.getsizeof(Diem(i, i)) for i in range(4)])         # [56, 56, 56, 56]
print([sys.getsizeof(Diem(i, i).__dict__) for i in range(4)]) # [264, 256, 248, 240]
```

Phần vỏ instance thì ổn định, còn `__dict__` thì **giảm dần theo lịch sử cấp phát**; khi dựng 1000 instance rồi đo lại, các dict chỉ còn báo **88** byte. Cùng một class, cùng một máy, cùng một phiên. Kết luận đúng là: *có một chi phí dict trên mỗi instance*, chứ không phải *chi phí đó bằng N byte*.

### 1.6. `__slots__`: cắt cái dict đó, và trả giá gì

Bài 04 để lại một món nợ: mỗi node `No` mang một `__dict__` riêng, và bài nói "để dành cho bài sau". Đây là bài sau.

Tài liệu (Data Model, mục 3.3.2.4) nói: *"Without a `__dict__` variable, instances cannot be assigned new variables not listed in the `__slots__` definition. Attempts to assign to an unlisted variable name raises `AttributeError`."* Và: *"The space saved over using `__dict__` can be significant. Attribute lookup speed can be significantly improved as well."*

```python
class PhienBanDinh:
    __slots__ = ("ma", "ten", "so_lan")

    def __init__(self, ma, ten, so_lan):
        self.ma = ma
        self.ten = ten
        self.so_lan = so_lan


dinh = PhienBanDinh("pm-0", "khanh", 3)
print(hasattr(dinh, "__dict__"))    # False
dinh.ten = "linh"                   # OK
try:
    dinh.ghi_chu = "x"
except AttributeError as e:
    print(type(e).__name__ + ":", e)  # AttributeError: 'PhienBanDinh' object has no attribute 'ghi_chu'
```

Bốn điều phải nói cho đúng (đã đo hết):

1. **Không còn `__dict__`**: `hasattr(dinh, "__dict__")` là `False`.
2. **Không phải bất biến**: `dinh.ten = "linh"` chạy được. `__slots__` chặn *tên* mới, không chặn *giá trị* mới. Ai nói "slots để object không đổi" là nói sai.
3. **Kế thừa có thể lấy lại dict**: subclass không khai báo `__slots__` riêng thì **có** `__dict__` trở lại — tài liệu: *"child subclasses will get a `__dict__` and `__weakref__` unless they also define `__slots__`"*. Đo được: `ConChay` có dict và gán `c1.thoi_gian = 5` thành công; `ConCoSlots` (`__slots__ = ("thoi_gian",)`) thì không.
4. **Xung đột với class variable là lỗi lúc định nghĩa class**, không phải lúc chạy:

```python
class PhienBanDinh:
    __slots__ = ("ma", "ten", "so_lan")

    def __init__(self, ma, ten, so_lan):
        self.ma = ma
        self.ten = ten
        self.so_lan = so_lan


try:
    class XungDot(PhienBanDinh):
        ma = "mac-dinh"
        __slots__ = ("ma",)
except ValueError as e:
    print(e)     # 'ma' in __slots__ conflicts with class variable
```

Cái giá: mọi thuộc tính phải khai báo trước (thêm trường mới là sửa class), không gán được field động, và mặc định không hỗ trợ weak reference — tài liệu nói rõ muốn dùng weakref thì phải thêm `"__weakref__"` vào `__slots__`. Đó là chi tiết nền, **không phải thứ bạn phải dùng trong bài tập**.

Vậy khi nào dùng? Khi bạn **tạo rất nhiều instance sống lâu của cùng một hình dạng** (node cây, bản ghi, điểm ảnh), và bạn đã đo được rằng cái dict đó đáng kể. Không dùng cho: một object cấu hình, một class cần trường động, hoặc vì "nghe chuyên nghiệp". Đây là tối ưu, mà tối ưu thì cần bằng chứng — Bài 01 đã dạy cách đòi bằng chứng.

### 1.7. Bảng quyết định

| Tình huống | Hướng chọn | Vì sao |
|---|---|---|
| Accumulator trong một vòng, chỉ một nơi sở hữu | list/dict mutable + sửa tại chỗ | rẻ, và "một chủ" nên không có alias surprise |
| Bản ghi làm khóa dict/thành phần set | tuple/`namedtuple`/object bất biến | hash được và không đổi sau khi vào set (Bài 04) |
| Xử lý một nguồn lớn, chỉ cần vài dòng cùng lúc | generator pipeline | đã đo: `song_max = 2` trên 200 000 dòng |
| Cần chỉ mục, cần duyệt lại, `n` nhỏ | `list(...)` | vật hóa là chính đáng, không phải lười |
| Triệu instance, hình dạng cố định, đã đo dict | `__slots__` | bỏ `__dict__` per-instance |
| Cần biết "tốn bao nhiêu" để quyết | đừng dùng `getsizeof` đơn lẻ | nó shallow và dao động; để dành `tracemalloc` (Bài 10) |
| Hàm tiện ích dùng ở nhiều nơi | dựng & trả về | test được, không nhiễm state giữa các lời gọi |

Sợi dây nối sang Bài 06: khi bạn chia việc cho nhiều thread, chính cái "sửa tại chỗ" ở mục 1.2 trở thành **race condition** — cùng một hàm, hai người gọi cùng lúc, và cái giá của mutation xuất hiện thật. Sợi dây nối sang Bài 10: mọi con số ở bài này là *quan sát có điều kiện*; công cụ đo bộ nhớ thật (`tracemalloc`) thuộc bài đó.
