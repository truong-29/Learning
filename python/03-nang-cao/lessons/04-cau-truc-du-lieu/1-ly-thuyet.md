# Bài 04 — Kiến thức cơ bản

> Track: Nâng cao (Advanced) · Bài 04

## 📖 1. Kiến thức cơ bản

### 1.1. Cấu trúc dữ liệu là một hợp đồng, không phải một class

Mọi cấu trúc dữ liệu được định nghĩa bằng **hai** thứ: những thao tác nó cho phép làm, và **bất biến** (invariant) đúng sau mỗi thao tác.

| Cấu trúc | Thao tác | Bất biến phải giữ |
|---|---|---|
| stack | `push`, `pop`, `peek` | phần tử lấy ra là phần tử được đưa vào **muốn nhất** (LIFO) |
| queue | `enqueue`, `dequeue` | phần tử lấy ra là phần tử vào **sớm nhất** (FIFO) |
| danh sách liên kết | thêm đầu/cuối, xóa, duyệt | mỗi node trỏ đúng node kế tiếp; `dau`/`duoi` trỏ đúng hai đầu |
| cây tìm kiếm (BST) | chèn, tìm, duyệt | node trái `<` node gốc `<` node phải, **ở mọi node** |
| đồ thị | thêm cạnh, duyệt, tìm đường | `danh_sach_ke` chứa đúng các cạnh đã được thêm |
| bảng băm | `dat`, `lay`, `xoa` | hai key `==` nhau phải nằm cùng một bucket |

Ba hệ quả thực dụng:

1. Viết class là phần dễ. **Giữ bất biến** qua mọi nhánh (kể cả khi xóa node cuối) là phần khó, và cũng là phần duy nhất test được.
2. Mỗi thao tác có chi phí, và chi phí đó đến từ **cấu trúc**, không từ tốc độ máy — đúng trục của Bài 01.
3. Python đã có sẵn cả sáu dòng trên (`list`, `deque`, `dict`, `set`, cây thì không). Vậy nên phần lớn chương trình **không** cần bạn tự viết; bài này bạn tự viết để hiểu cái đã có, và để nhận ra khi nào cái đã có không đủ.

### 1.2. Stack: list làm việc đó gần như hoàn hảo

```python
Ngan = []
for x in "ABC":
    Ngan.append(x)
print([Ngan.pop() for _ in range(3)])        # ['C', 'B', 'A']
print(Ngan)                                  # []
try:
    Ngan.pop()
except IndexError as e:
    print(type(e).__name__ + ":", e)         # IndexError: pop from empty list
```

`append`/`pop` đều chạm **đầu cuối** của list, nên stack bằng list là lựa chọn đúng (Bài 09 Track 02 đã đo, Bài 01 đã giải thích vì sao không phải dời phần tử nào). Cái giá nằm ở chỗ khác: mọi thao tác của stack chỉ được phép ở **một đầu**. Ngay khi bạn cần lấy phần tử ở đầu bên kia, nó không còn là stack.

Ví dụ kinh điển — kiểm biểu thức có ngoặc:

```python
def ngoac_can_bang(s):
    doi = {")": "(", "]": "[", "}": "{"}
    ngan = []
    for ky_tu in s:
        if ky_tu in "([{":
            ngan.append(ky_tu)
        elif ky_tu in doi:
            if not ngan or ngan[-1] != doi[ky_tu]:
                return False
            ngan.pop()
    return not ngan


print(ngoac_can_bang("{a[b+c]}"), ngoac_can_bang("{a[b+c}"), ngoac_can_bang(")"))   # True False False
```

Bất biến của vòng lặp: **stack luôn chứa chuỗi ngoặc mở chưa được đóng, theo thứ tự từ ngoài vào trong**. Hai chi tiết cần chú ý: `return not ngan` chứ không phải `return True` (trường hợp `"((("`), và `if not ngan` trước khi `ngan[-1]` (trường hợp `")"`).

### 1.3. Queue: cùng một list, nhưng sai đầu

Hàng đợi FIFO cần chạm **cả hai đầu**. Trên list, đầu thứ hai luôn đắt:

```python
from collections import deque

def dich_chuyen_pop_0(n):
    ds, dich = list(range(n)), 0
    while ds:
        dich += len(ds) - 1
        ds.pop(0)
    return dich


print(dich_chuyen_pop_0(10_000))              # 49995000
hang_doi = deque(range(3))
print([hang_doi.popleft() for _ in range(3)]) # [0, 1, 2]
try:
    hang_doi.popleft()
except IndexError as e:
    print(type(e).__name__ + ":", e)          # IndexError: pop from an empty deque
```

Con số **49 995 000** không phải thời gian đo được mà là **số lần dời ô**, suy ra từ cấu trúc: lần `pop(0)` thứ `i` phải dời `n − i` phần tử, tổng là `n(n − 1)/2`. `deque` không dời gì cả — tài liệu mô tả nó là "double-ended queue" và nói *"*indexed access is O(1) at both ends but slows to O(n) in the middle*"*: hai đầu rẻ, giữa đắt. Đó là **đánh đổi cấu trúc**, không phải ưu đãi.

Hai họ hàng gần của queue hay bị nhầm là một: `queue.Queue` (dùng cho nhiều thread — chưa học, và chưa cần) và `heapq` (lấy phần tử **nhỏ nhất**, không phải phần tử **cũ nhất** — Bài 03). Hàng đợi ưu tiên là bài của `heapq`, không phải bài của `deque`.

### 1.4. Danh sách liên kết: mua thêm đầu rẻ, trả bằng truy cập theo vị trí

```python
class No:
    def __init__(self, gia_tri, ke=None):
        self.gia_tri = gia_tri
        self.ke = ke


class DanhSach:
    def __init__(self):
        self.dau = None
        self.duoi = None
        self.so_luong = 0

    def them_dau(self, x):
        self.dau = No(x, self.dau)
        if self.duoi is None:
            self.duoi = self.dau
        self.so_luong += 1

    def them_cuoi(self, x):
        moi = No(x)
        if self.duoi is None:
            self.dau = self.duoi = moi
        else:
            self.duoi.ke = moi
            self.duoi = moi
        self.so_luong += 1

    def __iter__(self):
        current = self.dau
        while current is not None:
            yield current.gia_tri
            current = current.ke

    def __len__(self):
        return self.so_luong


ds = DanhSach()
for x in (1, 2, 3):
    ds.them_cuoi(x)
ds.them_dau(0)
print(list(ds), len(ds))                      # [0, 1, 2, 3] 4
```

`them_dau` chỉ tạo một node và đổi hai con trỏ: `O(1)` **thật**, không cần dời ai. list thì phải dời `n` phần tử. Nhưng đổi lại:

- **Truy cập theo vị trí** là `O(n)`. Đã đo: để tới chỉ số 999 của một danh sách 1000 node, hàm chỉ mục phải đi **999** bước — trong khi `ds[999]` của list là một phép cộng con trỏ.
- **Bộ nhớ phụ** không chỉ là dữ liệu. Mỗi instance của một class "bình thường" mang theo một **dict chứa thuộc tính của riêng nó**, cộng với phần vỏ instance. In ra mà xem:

  ```python
  import sys

  class No:
      def __init__(self, gia_tri, ke=None):
          self.gia_tri = gia_tri
          self.ke = ke


  mot = No(1)
  print(sys.getsizeof(mot))            # 56
  print(sys.getsizeof(mot.__dict__))
  ```

  Trên máy soạn bài, dòng đầu ổn định ở **56** byte, còn dòng thứ hai **không phải là một hằng số**: ba instance tạo liên tiếp cho `288`, `280`, `272`, và một loạt 50 instance cùng tên thuộc tính thì `__dict__` báo **88** — CPython chia sẻ descriptor khóa và tái sử dụng kích thước theo lịch sử cấp phát. Bài học không nằm ở con số nào cả, mà ở ba điểm: (a) `sys.getsizeof` là **quan sát runtime**, (b) kích thước `__dict__` phụ thuộc implementation và hoàn cảnh cấp phát, nên **không có một số byte nào để bạn ghi vào tài liệu thiết kế**, (c) chi phí "mỗi node một dict riêng" là **có thật** và tăng theo `n`, đủ để thành một lựa chọn thiết kế (Bài 05 sẽ nói cách cắt nó). Để so sánh cùng kiểu đo: `list(range(1000))` báo **8056** byte, và Bài 01 đã đo `80056` cho 10 000 phần tử — hai con số đó ổn định hơn vì list không có dict riêng cho từng phần tử.

Cái được và cái mất nói cùng một điều: **danh sách liên kết mua quyền chèn ở đầu bằng cách mất quyền nhảy tới giữa**. Khi bạn cần cả hai, thứ bạn thật sự muốn thường là list hoặc `deque`, không phải danh sách liên kết tự viết.

### 1.5. Cây: bất biến tại mỗi node, và cái giá của trật tự

```python
class Node:
    def __init__(self, gia_tri):
        self.gia_tri = gia_tri
        self.trai = None
        self.phai = None


def chen(root, x):
    if root is None:
        return Node(x)
    if x < root.gia_tri:
        root.trai = chen(root.trai, x)
    else:
        root.phai = chen(root.phai, x)
    return root


def duy_et_trung_tieu(root):
    if root is None:
        return []
    return duy_et_trung_tieu(root.trai) + [root.gia_tri] + duy_et_trung_tieu(root.phai)


def do_sau(root):
    if root is None:
        return 0
    return 1 + max(do_sau(root.trai), do_sau(root.phai))


goc = None
for x in [50, 30, 70, 20, 40, 60, 80]:
    goc = chen(goc, x)
print(duy_et_trung_tieu(goc), do_sau(goc))     # [20, 30, 40, 50, 60, 70, 80] 3
```

Bốn điều đáng dừng lại:

1. **Đây là Bài 02, không phải Bài 03.** `chen` và `duy_et_trung_tieu` là hàm đệ quy trên cấu trúc **được định nghĩa đệ quy** (node chứa node). Base case `root is None` không phải trang trí: quên nó, lời gọi đi ra khỏi lá và bạn nhận `AttributeError: 'NoneType' object has no attribute 'trai'` — đã đo trên chính `do_sau` bỏ base case.
2. **Duyệt trung tiện cho ra dữ liệu đã sắp**, không cần sắp. Đó là lý do bất biến BST có giá: trật tự nằm trong **cấu trúc**, nên chèn một phần tử mới không cần dời gì cả. Đây chính là chỗ `bisect` của Bài 03 hết sân: nó cần cột **đã sắp và đứng yên**, còn cây sống được với dữ liệu thay đổi liên tục.
3. **Cân bằng không tự nhiên mà có.** Chèn `[50, 30, 70, …]` cho cây chiều sâu 3; chèn `range(1, 901)` theo thứ tự tăng dần cho cây chiều sâu **900** (đã đo) — một danh sách liên kết đội lốt cây, vì mỗi node mới luôn lớn hơn nên luôn đi về nhánh phải.
4. **Chiều sâu là chi phí thật.** Với 500 node lệch và `sys.getrecursionlimit()` đang ở **300** (chỉ để đo), `duy_et_trung_tieu` raise `RecursionError`, trong khi bản duyệt theo **ngang** dùng `deque` và một stack tường minh đi qua đủ **500** node mà không cần thêm stack frame nào. Cùng thuật toán, hai mô hình bộ nhớ.

### 1.6. Đồ thị: dict của list, và `visited` không phải tùy chọn

```python
from collections import deque

HINH = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D", "E"],
    "D": ["B", "C", "F"],
    "E": ["C"],
    "F": ["D"],
    "X": ["Y"],
    "Y": ["X"],
}


def bfs(hinh, bat_dau):
    hang, da_ghe = deque([bat_dau]), {bat_dau}
    ket = []
    while hang:
        hien = hang.popleft()
        ket.append(hien)
        for ke in hinh[hien]:
            if ke not in da_ghe:
                da_ghe.add(ke)
                hang.append(ke)
    return ket


print(len(bfs(HINH, "A")), bfs(HINH, "A"))     # 6 ['A', 'B', 'C', 'D', 'E', 'F']
```

Đồ thị = **các đỉnh + các cạnh**, biểu diễn bằng dict kề: `HINH["A"]` là danh sách hàng xóm. Đã đo trên `HINH` ở trên:

| Câu hỏi | Kết quả đo được | Dùng gì |
|---|---|---|
| Đỉnh nào tới được từ A? | 6 trên tổng số 8 | `bfs` hoặc DFS, đếm `len` |
| Thứ tự BFS từ A | `['A', 'B', 'C', 'D', 'E', 'F']` | queue FIFO |
| Thứ tự DFS (đệ quy) từ A | `['A', 'B', 'D', 'C', 'E', 'F']` | stack lời gọi |
| Đường ngắn nhất A → F | `['A', 'B', 'D', 'F']` (3 cạnh) | BFS **giữ cả đường đi** |
| A → X? | `None` | hết hàng đợi mà chưa chạm đích |

Hai bài học từ bảng:

- **BFS theo "lớp"**. Đích tìm thấy lần đầu tiên trong BFS là đích xa nhất `O(số cạnh)` ngắn nhất — DFS không có bảo đảm đó (đo được: DFS đi A→B→D trước khi sang C). Vì vậy "đường ngắn nhất theo số cạnh" là việc của BFS.
- **`visited` là phần của thuật toán, không phải tối ưu.** Đã đo trên đồ thị chu trình `{"A": ["B","C"], "B": ["A","D"], "C": ["A","D"], "D": ["B","C"]}`: bản DFS **không** có `visited`, chạy với giới hạn đệ quy mặc định 1000, raise `RecursionError` sau khi ghi **999** bước — thuật toán không sai, nó chỉ không bao giờ dừng. Trên đồ thị **có chu trình** (tức mọi đồ thị vô hướng có cạnh), thiếu `visited` là lỗi tử thần, không phải lỗi hiệu năng.

Cây là đồ thị không có chu trình và có gốc; đồ thị tổng quát thì có gốc giả (`bat_dau`), có `visited`, và có thể **không liên thông** — số lần chạy BFS cần để phủ mọi đỉnh chính là số thành phần liên thông (đo trên `HINH`: 2, vì `X–Y` tách riêng).

### 1.7. Bảng băm: cái làm `dict` và `set` nhanh, tự dựng trong 30 dòng

Mô hình: một mảng **bucket** + một hàm **băm** chỉ đường + xử lý **va chạm** bằng chuỗi.

```python
class BangBaTam:
    def __init__(self, so_gau, ma_hoa):
        self.gau = [[] for _ in range(so_gau)]
        self.ma_hoa = ma_hoa
        self.so_sanh = 0

    def dat(self, khoa, gia_tri):
        v = self.ma_hoa(khoa)
        for i, (k, _) in enumerate(self.gau[v]):
            self.so_sanh += 1
            if k == khoa:
                self.gau[v][i] = (khoa, gia_tri)
                return
        self.gau[v].append((khoa, gia_tri))

    def lay(self, khoa):
        v = self.ma_hoa(khoa)
        for k, val in self.gau[v]:
            self.so_sanh += 1
            if k == khoa:
                return val
        raise KeyError(khoa)


keys = ["ma_%d" % i for i in range(1000)]
b = BangBaTam(1000, lambda k: sum(ord(c) for c in k) % 10)
for k in keys:
    b.dat(k, 1)
b.so_sanh = 0
for k in keys:
    b.lay(k)
print(b.so_sanh)                               # 50500
```

Cùng 1000 khóa, cùng 1000 bucket, chỉ đổi hàm băm (số liệu đo trên chính máy soạn bài):

| Hàm băm | bucket có dữ liệu | chuỗi dài nhất | so sánh cho 1000 lượt tra |
|---|---:|---:|---:|
| `len(k) % 10` | 3 | 900 | **409 600** |
| `sum(ord) % 10` | 10 | 100 | **50 500** |
| `sum((ord(c)+1) * 31**i) % 1000` | 569 | 5 | **1 572** |
| `int(k.split("_")[1]) % 1000` (hoàn hảo) | 1000 | 1 | **1 000** |
| một bucket duy nhất | 1 | 1000 | **500 500** = `n(n+1)/2` |

Đọc bảng theo Bài 01: chi phí tra cứu là `O(chuỗi trung bình của bucket) ≈ O(n / p)` với `p` là số bucket. `n/p` tiến tới hằng số **khi và chỉ khi** hàm băm trải đều. Một hàm băm tồi không làm dict "chậm hơn một chút" — nó biến `O(1)` thành `O(n)`, đúng như dòng cuối cùng của bảng.

Python **không** cam kết số bucket, không cam kết cách xử lý va chạm, và không cam kết thứ tự bên trong của `dict`. Tài liệu `dict` chỉ bảo đảm một điều về trật tự: **thứ tự duyệt theo thứ tự chèn** — đã kiểm lại: `list({f"k{i}": i for i in range(3)})` cho `['k0', 'k1', 'k2']` ở cả hai lần chạy, dù hash đổi.

Về hash thì có một chi tiết nên biết trước khi debug: hash của **chuỗi** được random hóa theo tiến trình. Đã đo: `hash("ma_1")` ra `5584929613124715495` ở một lần chạy và `845325231498147640` ở lần chạy khác; đặt `PYTHONHASHSEED=0` thì hai lần chạy cho cùng một giá trị `1374743497818606691`. Hệ quả thực tế: **đừng** ghi hash ra file rồi đem so giữa hai lần chạy, và đừng tin ảnh chụp `set` là tái lập được.

### 1.8. `__eq__` và `__hash__` phải kể cùng một câu chuyện

Tài liệu Data Model (mục 3.3.1, Python 3.11) nêu hợp đồng bằng một câu: *"The only required property is that objects which compare equal have the same hash value"*. Và nêu hai hệ quả:

- *"A class that overrides `__eq__()` and does not define `__hash__()` will have its `__hash__()` implicitly set to `None`."*
- *"If a class defines mutable objects and implements an `__eq__()` method, it should not implement `__hash__()`, since the implementation of hashable collections requires that a key's hash value is immutable (if the object's hash value changes, it will be in the wrong hash bucket)."*

Cả ba đều kiểm được bằng code, và đã kiểm:

```python
class Diem:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __eq__(self, khac):
        return isinstance(khac, Diem) and (self.x, self.y) == (khac.x, khac.y)


print(Diem.__hash__)                                      # None
try:
    print({Diem(1, 2): "A"})
except TypeError as e:
    print(type(e).__name__ + ":", e)                      # TypeError: unhashable type: 'Diem'
```

Sửa bằng cách băm **đúng phần tham gia so sánh**, nhét vào tuple như tài liệu khuyên:

```python
class Diem:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __eq__(self, khac):
        return isinstance(khac, Diem) and (self.x, self.y) == (khac.x, khac.y)

    def __hash__(self):
        return hash((self.x, self.y))


a, b = Diem(1, 2), Diem(1, 2)
d = {a: "A"}
print(a == b, hash(a) == hash(b), a is b, d[b], len({Diem(1, 2), Diem(1, 2), Diem(3, 4)}))
# True True False A 2
```

Nguy hiểm hơn là **hash không nhất quán với eq** — class này so theo `ma` nhưng băm theo identity:

```python
class BatQuan:
    def __init__(self, ma):
        self.ma = ma

    def __eq__(self, khac):
        return isinstance(khac, BatQuan) and self.ma == khac.ma

    def __hash__(self):
        return id(self)


a, b = BatQuan("X"), BatQuan("X")
print(a == b, hash(a) == hash(b), len({a, b}), BatQuan("X") in {a, b})
# True False 2 False
```

Hai object **bằng nhau** mà nằm trong `set` như hai phần tử: `set` tra theo bucket trước, chỉ so `==` trong bucket đó. Và với key khả biến, cái giá là dữ liệu ma:

```python
class TheMuon:
    def __init__(self, ma):
        self.ma = ma

    def __eq__(self, khac):
        return isinstance(khac, TheMuon) and self.ma == khac.ma

    def __hash__(self):
        return hash(self.ma)


t = TheMuon("A")
dd = {t: 1}
t.ma = "B"
print(len(dd), TheMuon("A") in dd, TheMuon("B") in dd)
# 1 False False
```

Bản ghi vẫn nằm trong dict (`len` là 1) nhưng **không ai tra ra nó nữa**, bằng khóa cũ lẫn khóa mới. Muốn gỡ phải biết `id` của nó hoặc dựng lại dict. Kết luận thao tác: key của dict/set nên là **thứ bất biến** — số, chuỗi, tuple của những thứ đó, hoặc object mà mọi thuộc tính tham gia `__eq__` đều không đổi sau khi đưa vào.

### 1.9. Cài giao thức Python vào cấu trúc của bạn

Viết `__iter__`/`__next__` đã học ở Bài 07 (Track 02). Cái mới ở đây là **Python gọi giúp bạn những gì**, và gọi theo thứ tự nào.

```python
class ChiCo_Iter:
    def __iter__(self):
        return iter([1, 2, 3])


class ChiCo_GetItem:
    def __init__(self):
        self.data = [1, 2, 3]

    def __getitem__(self, i):
        if i < 0:
            i += len(self.data)
        return self.data[i]


print(2 in ChiCo_Iter(), 9 in ChiCo_Iter())        # True False
print(2 in ChiCo_GetItem(), list(ChiCo_GetItem()))  # True [1, 2, 3]
```

Quan sát runtime trên CPython 3.11.9 (máy soạn bài), **không** trích tài liệu: phép `in` thử `__contains__` trước; nếu không có thì fallback sang `__iter__`; nếu cũng không có thì dùng `__getitem__` theo kiểu cũ (gọi tăng dần chỉ số cho tới khi `IndexError`) — cả hai class trên đều hỗ trợ `in` mà không hề viết `__contains__`.

Điều đó có hai mặt. Mặt tốt: viết `__iter__` là bạn được miễn phí `in`, `sum`, `list`, unpacking, comprehension. Mặt xấu: một `in` **im lặng** đi qua 1000 node theo fallback `__iter__` thay vì dừng ở 1 phép băm. Muốn biết Python đã gọi cái gì, hãy đặt `print` vào từng dunder — đây là kỹ thuật chẩn đoán, không phải lời giải.

Hai quy tắc nhỏ mà hay bị bỏ:

- `__len__` phải trả số nguyên `>= 0`. Đã đo: một class có `__len__` trả `-2` thì `len(obj)` lẫn `bool(obj)` raise `ValueError: __len__() should return >= 0`.
- Tài liệu (mục 3.3.1) nói khi không có `__bool__` thì *" `__len__()` is called, if it is defined, and the object is considered true if its result is nonzero"* — nghĩa là `if ds:` với `ds` rỗng là `False`. Đó là lý do `bool(DanhSach())` đo được `False` mà bạn chẳng cần viết gì.
- `__getitem__` nhận **nguyên văn** những gì người dùng viết. Đã đo với một class in ra tham số nó nhận: `c[1]` → `1`, `c[-1]` → `-1` (Python **không** tự cộng độ dài giúp bạn), `c[1:3]` → `slice(1, 3, None)`. Quy đổi chỉ số âm và xử lý `slice` là việc của cấu trúc; nếu bạn không làm, `ds[-1]` trả kết quả sai hoặc crash.

### 1.10. Bảng chọn cấu trúc — và cột "đừng tự viết"

| Nhu cầu | Dùng | Vì sao |
|---|---|---|
| hoàn tác, kiểm ngoặc, duyệt cây không đệ quy | `list` + `append`/`pop` | một đầu, `O(1)` amortized |
| hàng đợi hai phía, cửa sổ trượt | `deque` | hai đầu rẻ; **giữa** đắt như tài liệu nói |
| danh sách có trật tự, truy cập theo vị trí | `list` | `ds[i]` là `O(1)`; danh sách liên kết là `O(n)` |
| tra theo khóa, tập không trùng | `dict` / `set` | bảng băm, `O(1)` trung bình **nếu key tốt** |
| đếm tần suất, nhóm theo khóa | `Counter` / `defaultdict` | Bài 09 Track 02 |
| lấy nhỏ nhất/lớn nhất theo một tiêu chí | `heapq` | `O(log n)` mỗi lần, Bài 03 |
| dữ liệu phân cấp có quan hệ cha–con | **class node + đệ quy** (bài này) | chuẩn hóa/JSON không cho bạn quan hệ cha |
| quan hệ nhiều–nhiều, tìm đường | **dict kề + BFS/DFS** (bài này) | không có "graph" sẵn trong chuẩn ở mức này |
| cần chèn ở đầu liên tục **và** giữ thứ tự | `deque` hoặc list theo chiều ngược | đừng viết danh sách liên kết chỉ vì "nghe thuận tiện" |

Cột cuối là lý do bài này tồn tại ở vị trí của nó: **hiểu cấu trúc để chọn đúng cái có sẵn**, không phải để thi viết lại chúng. Tự viết một `BangBaTam` 30 dòng là bài tập tốt nhất trong chương này, vì nó buộc bạn trả lời câu "vì sao `dict` tra nhanh" bằng **số phép so sánh** thay vì bằng nhãn `O(1)` — thứ mà Bài 01 đã dạy cách nghi ngờ.

Sợi dây nối sang Bài 01: mỗi dòng trong bảng chi phí ở mục 1.1 là một `T(n)` bạn phải tự suy ra từ cấu trúc, không phải chép. Sợi dây nối sang Bài 05: `No` ở mục 1.4 tốn thêm một dict riêng cho mỗi instance — đó chính là thứ `__slots__` sinh ra để cắt, và nó thuộc về bài sau.
