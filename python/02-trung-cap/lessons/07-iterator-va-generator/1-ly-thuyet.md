# Bài 07 — Kiến thức cơ bản

> Track: Trung cấp (Intermediate) · Bài 07

## 📖 1. Kiến thức cơ bản

### 1.1. Hai vai: thứ duyệt được, và cái đang duyệt

Khi viết `for x in danh_sach`, Python làm hai việc (tài liệu mô tả: vòng `for` gọi `iter()` trên object, rồi lặp lại gọi `next()` trên iterator nhận được):

1. hỏi object **"cho tôi một cái máy duyệt"** → `iter(object)`;
2. bảo cái máy đó **"đưa phần tử tiếp theo"** → `next(may)`, lặp cho tới khi nó báo hết.

Vì hai vai khác nhau, hai từ khác nhau:

- **iterable**: thứ có thể cho một máy duyệt — list, tuple, str, dict, set, file đã mở;
- **iterator**: chính cái máy duyệt đó — nó nhớ **đã đọc tới đâu**.

```python
ds = [10, 20, 30]
may = iter(ds)
print(type(ds).__name__, type(may).__name__)   # list list_iterator
print(next(may), next(may), next(may))          # 10 20 30
```

Mỗi lần `iter(ds)` là một **máy mới**, cùng đọc từ đầu — nên `for` trên cùng một list chạy được bao nhiêu lần cũng tùy ý.

### 1.2. Iterator protocol: hai method, và luật "hết là hết"

Một object là iterator khi có đủ hai method:

| Method | Phải làm gì |
|---|---|
| `__iter__()` | trả về **chính nó** (để `for` gọi `iter()` lên iterator cũng không sao) |
| `__next__()` | trả phần tử kế tiếp; **hết thì raise `StopIteration`** |

Hai chi tiết tài liệu nêu rất cứng:
- báo hiệu hết là `StopIteration` — không phải trả `None`, không phải trả `0`;
- **một khi đã raise `StopIteration` thì phải tiếp tục raise** ở mọi lần gọi sau. Tài liệu gọi implementations không tuân thủ luật này là "broken".

```python
may = iter([1])
print(next(may))          # 1
try:
    next(may)
except StopIteration:
    print("het")          # hết
print(next(may, "van_het"))   # van_het — và mãi mãi thế
```

### 1.3. Viết `for` bằng tay, và `next(it, default)`

`for` giấu ba việc: tạo iterator, gọi `next`, bắt `StopIteration`. Tự viết để nhìn rõ:

```python
def dem_phan_tu(may):
    dem = 0
    while True:
        try:
            next(may)
        except StopIteration:
            return dem
        dem += 1


print(dem_phan_tu(iter([1, 2, 3])))   # 3
```

`next()` còn có dạng hai tham số — **mặc định** sẽ được trả về khi hết, thay vì ném lỗi:

```python
may = iter([1, 2])
print(next(may), next(may))
print(next(may, "het"))        # 'het' — không StopIteration nào bay ra
print(next(may))               # ❌ StopIteration
```

Chọn `next(it)` khi "hết" là điều bất thường phải thông báo; chọn `next(it, default)` khi "hết" là câu trả lời hợp lệ. Bài 03 đã đặt nguyên tắc đó.

### 1.4. Bẫy số 1: iterator chỉ có **một lượt**

```python
ds = [1, 2, 3]
may = iter(ds)
print(list(may), list(may))     # [1, 2, 3] []
```

Vì sao? `list(may)` **khuất tất cả** máy duyệt; `list()` lần hai gọi `iter(may)` trên một iterator — và `iter()` của iterator trả về **chính nó** (đã cạn). Tài liệu ghi đúng ý này: một container cho máy mới mỗi lần, còn một iterator thì trả lại chính máy cạn, "khiến nó trông như một container rỗng".

Đây chính là khác biệt giữa **dữ liệu** và **một lượt đọc dữ liệu**. Generator (mục 1.6) thuộc về lượt đọc.

### 1.5. `iter(callable, sentinel)`: biến một hàm thành máy duyệt

Dạng hai tham số của `iter()`: lặp lại việc gọi `callable()` cho tới khi nó trả về giá trị **bằng** `sentinel` thì dừng (và giá trị sentinel **không** được đưa ra). Ví dụ tự chứa, đọc file theo lô 4 ký tự:

```python
with open("log.txt", "w", encoding="utf-8") as f:
    f.write("ABCDEF")

with open("log.txt", encoding="utf-8") as f:
    lo = list(iter(lambda: f.read(4), ""))     # dừng khi read() trả '' (hết file)

print(lo)          # ['ABCD', 'EF']
```

Ca khúc thường gặp khác là `iter(f.readline, "")` — dừng khi `readline()` trả chuỗi rỗng. (Thực tế `for dong in f` đã làm việc đó hộ bạn; dạng `iter(callable, sentinel)` đáng biết khi bạn muốn tự lấy **từng mảng** — xem bài Khó số 2.)

### 1.6. Generator: một hàm biết **tạm dừng**

Hàm nào chứa `yield` là một **generator function**. Gọi nó **không chạy thân hàm** — nó trả về một generator object:

```python
def sinh():
    print("  body bat dau")
    yield 1
    print("  tiep sau yield 1")
    yield 2
    print("  het ham")


g = sinh()                 # in: (không có gì!)
print("  goi xong:", type(g).__name__)
print("  lan 1:", next(g))
print("  lan 2:", next(g))
```

```text
  goi xong: generator
  body bat dau
  lan 1: 1
  tiep sau yield 1
  lan 2: 2
```

Dòng `"  het ham"` **không** xuất hiện: sau `yield 2`, hàm đang **tạm dừng ngay tại** `yield 2`. Nó chỉ in tiếp khi có người gọi `next()` lần nữa — và lần đó hàm không còn `yield` nào, nên `StopIteration` được ném ra (dòng `"het ham"` khi đó mới in).

Ba điều xảy ra:
- mỗi `yield` **tạm dừng** hàm và **giữ lại toàn bộ state địa phương** (tài liệu gọi là "suspended"); lần `next()` kế tiếp tiếp chạy từ đúng chỗ dừng;
- khi hàm `return` hoặc chạy hết, generator raise `StopIteration` — đúng luật mục 1.2;
- generator object **tự có** `__iter__` và `__next__`: nó vừa là iterator, nên `for g` chạy được ngay.

Vì `yield` đã tự lo `StopIteration`, thứ bạn viết gọn hơn rất nhiều so với class ở mục 1.9.

### 1.7. Lười là "chưa làm, không phải làm nhanh"

```python
# ❌ Cú pháp sai: thiếu cặp ngoặc đơn bao quanh biểu thức generator
def lay(x):
    return x * 2


bam = lay(i) for i in range(3)
```

Bản đúng — và đây là chỗ "lười" thể hiện ra ngoài:

```python
def lay(x):
    print(f"  xu ly {x}")
    return x * 2


bam = (lay(i) for i in range(3))
print("  chua lam gi ca")
print("  lan 1:", next(bam))
print("  phan con:", list(bam))
```

```text
  chua lam gi ca
  xu ly 0
  lan 1: 0
  xu ly 1
  xu ly 2
  phan con: [2, 4]
```

Đó là generator expression bạn đã gặp ở Bài 01 §1.7 — giờ bạn thấy **tại sao** nó không tạo list: phần tử chỉ được tính khi có người lấy. Tài liệu gọi đây là *lazy evaluation*.

Bộ nhớ: trên CPython 3.11, `sys.getsizeof(...)` của list 200.000 phần tử là **1.624.056 byte**, của generator expression tương ứng là **200 byte**. Con số này là **quan sát trên CPython**, không phải cam kết của ngôn ngữ — nhưng chênh lệch cỡ đó thì không phải trùng hợp.

Cảnh báo đi kèm: `list(bam)`, `sum(bam)`, `sorted(bam)` đều **tiêu hết** generator — `sorted` còn dựng một list hoàn chỉnh trong bộ nhớ. Lười chỉ có ích tới khi bạn **không** gom tất cả lại.

### 1.8. Pipeline: nhiều generator nối tiếp

```python
def tang(ds):
    for x in ds:
        print(f"  [tang] {x}")
        yield x * 2


def chan(bam):
    for x in bam:
        if x % 2 == 0:
            print(f"  [chan] giu {x}")
            yield x


dong = chan(tang([1, 2, 3]))
print("  chua chay gi")
print("  lay 2 phan tu:", next(dong), next(dong))
```

```text
  chua chay gi
  [tang] 1
  [chan] giu 2
  [tang] 2
  [chan] giu 4
  lay 2 phan tu: 2 4
```

Bốn dòng `[tang]`/`[chan]` in ra **trước** dòng `lay 2 phan tu`, vì `print(..., next(dong), next(dong))` phải tính xong hai đối số mới tới lượt in — mỗi lần `next` kéo cả pipeline đi thêm một bước.

Không có danh sách trung gian nào: dữ liệu đi **từng phần tử một** qua cả hai bước, và mỗi phần tử được xử lý xong từ đầu tới cuối trước khi phần tử kế bắt đầu. So với Bài 02 (pipeline bằng `*args`, mỗi bước đi qua **toàn bộ** dữ liệu) thì đây là phiên bản tiết kiệm bộ nhớ. Bài 02 cũng để ngỏ một câu hỏi theo hướng này — trong phần gợi ý cho **Bài tập Khó số 2** của bài đó: nếu một bước muốn trả về nhiều giá trị cho bước sau duyệt thì thiết kế pipeline khi đó thế nào. Generator là câu trả lời cho chính câu hỏi đó.

### 1.9. Khi nào cần class, khi nào cần `yield`

Cùng một máy duyệt, hai cách viết — và chúng **không** giống nhau:

```python
class DemMotLuot:
    def __init__(self, den):
        self.i = 0
        self.den = den

    def __iter__(self):
        return self

    def __next__(self):
        if self.i >= self.den:
            raise StopIteration
        self.i += 1
        return self.i


class DemDuocLuot:
    def __init__(self, den):
        self.den = den

    def __iter__(self):
        i = 0
        while i < self.den:
            i += 1
            yield i


a = DemMotLuot(3)
print(list(a), list(a))      # [1, 2, 3] []
b = DemDuocLuot(3)
print(list(b), list(b))      # [1, 2, 3] [1, 2, 3]
```

- `DemMotLuot` là **iterator**: trạng thái nằm trên object, nên nó chỉ có một lượt (mục 1.4).
- `DemDuocLuot` có `__iter__` là generator function: mỗi vòng lặp lấy một máy **mới**, nên object đó cư xử như **container** — duyệt lại được. Tài liệu nói rõ: nếu `__iter__` được viết bằng generator, nó tự động trả về một iterator có đủ `__iter__`/`__next__`.

### 1.10. Khi nào KHÔNG nên dùng generator

| Muốn thứ này | Đừng dùng generator |
|---|---|
| `len()` | generator không có độ dài: `TypeError: object of type 'generator' has no len()` |
| đánh chỉ số `g[0]` | `'generator' object is not subscriptable` |
| duyệt **hai lần** | lượt hai rỗng (mục 1.4) |
| nhìn toàn bộ cùng lúc để debug | chỉ thấy từng phần tử tại một thời điểm |
| dữ liệu nhỏ, cần dùng lại nhiều lần | list rẻ và dễ hiểu hơn |

Nếu cần độ dài, hãy tính độ dài rồi cho generator đi sau — hoặc dùng `enumerate` (Track 01) để đếm **trong khi** duyệt.

### 1.11. File, tài nguyên và generator

Generator giữ tài nguyên (file đang mở, kết nối) sống lâu tới mức **bạn chưa tiêu thụ xong**. Tài liệu có nói: nếu generator không được chạy tới hết rồi bị dọn, `close()` sẽ được gọi và các `finally` còn treo sẽ chạy — nhưng **thời điểm** việc đó xảy ra không phải điều bạn nên mang đi phụ thuộc.

Nên quy tắc thực dụng: đừng mở file "hộ" cho cả chương trình bằng cách trả một generator rồi quên nó. Hãy để `with` ở chỗ nào **biết** khi nào dùng xong:

```python
def dong_cua(ten_file):
    """Bao nhiêu dòng cũng được — nhưng generator này sống lâu bằng lượt đọc của bạn."""
    with open(ten_file, encoding="utf-8") as f:
        print("  mo file")
        try:
            for dong in f:
                yield dong.strip()
        finally:
            print("  don don: file đã đóng")


with open("log2.txt", "w", encoding="utf-8") as f:
    f.write("An\nBinh\nChi\n")

bam = dong_cua("log2.txt")
print(next(bam))        # '  mo file' trước, rồi 'An'
bam.close()             # '  don don: file đã đóng' — ngay tại dòng này
```

```text
  mo file
  An
  don don: file đã đóng
```

Ở đây `finally` chạy khi generator bị đóng — và `close()` là cách **chủ động** để dọn. Nếu bạn bỏ generator giữa chừng mà không đóng, phần dọn dẹp vẫn xảy ra khi object bị garbage collector thu gom, nhưng **thời điểm** thì tài liệu không cam kết. Đọc tới hết file thì không có vấn đề gì: `finally` chạy tự nhiên khi generator kết thúc.

Ở đây `with` đóng file khi generator chạy tới `finally` tự nhiên của nó — điều chắc chắn xảy ra khi bạn đọc **hết** file, và không chắc xảy ra nếu bạn bỏ generator giữa chừng. Đó là lý do `close()` tồn tại (tài liệu: nó ném `GeneratorExit` vào điểm đang tạm dừng). Nếu bạn có thể đọc lửng, hãy đóng tường minh bằng `close()`, hoặc dùng `with` ở ngoài cùng.

### 1.12. Bảng quyết định

| Việc | Dụng cụ |
|---|---|
| Chỉ cần duyệt một lần, dữ liệu lớn | generator function / generator expression |
| Dữ liệu nhỏ, cần dùng lại, cần `len` | list (Bài 01) |
| Muốn object của mình duyệt được nhiều lần | `__iter__` viết bằng generator |
| Muốn một "lượt đọc" có trạng thái tường minh | class với `__iter__`/`__next__` |
| Đọc tới khi gặp dấu hiệu dừng | `iter(callable, sentinel)` |
| Nối nhiều bước biến đổi, tiết kiệm bộ nhớ | pipeline generator (1.8) |

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md)
