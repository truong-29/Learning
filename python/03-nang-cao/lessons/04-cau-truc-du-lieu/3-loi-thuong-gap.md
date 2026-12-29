# Bài 04 — Lỗi thường gặp

> Track: Nâng cao (Advanced) · Bài 04

## ⚠️ Lỗi thường gặp

Chín mục dưới đây đều đã chạy trên Python 3.11.9 (Windows). Nhóm 1–2 là **đệ quy trên cây** (chiều sâu, base case), 3–5 là **bất biến bị vỡ trong im lặng** (con trỏ, bộ đếm, `visited`), 6–7 là **hash** (nhất quán và khả biến), 8–9 là **giao thức và lựa chọn cấu trúc**. Ba mục đáng sợ nhất (3, 4, 8) không raise gì cả: chúng trả về kết quả ngắn hơn, nhỏ hơn, hoặc chậm hơn mức bạn tưởng.

---

### 1. Đệ quy duyệt cây **lệch**: cây to lên là program sập

```python
# ❌ Cố ý sai: thuật toán đúng, hình dạng dữ liệu không phù hợp
import sys
from collections import deque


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


def duyet_ngang(root):
    if root is None:
        return []
    hang, ket = deque([root]), []
    while hang:
        hien = hang.popleft()
        ket.append(hien.gia_tri)
        hang.extend(c for c in (hien.trai, hien.phai) if c)
    return ket


goc = None
for x in range(1, 501):
    goc = chen(goc, x)

print("duyet ngang duoc", len(duyet_ngang(goc)), "node, khong can stack loi goi")
sys.setrecursionlimit(300)
try:
    print(len(duy_et_trung_tieu(goc)))
except RecursionError as e:
    print("RecursionError:", e)
finally:
    sys.setrecursionlimit(1000)
```

```text
duyet ngang duoc 500 node, khong can stack loi goi
RecursionError: maximum recursion depth exceeded
```

**Triệu chứng:** một hàm "chỉ duyệt cây" chết với 500 node, trong khi cây cân bằng 500 node thì vô tư.

**Vì sao sai:** chi phí phụ của đệ quy là **chiều cao cây**, không phải số node. Chèn dữ liệu đã sắp theo thứ tự làm mỗi node mới đi hết về một nhánh, nên chiều cao = `n` (đã đo: 900 node tăng dần cho cây sâu **900**). `sys.getrecursionlimit()` chỉ là cái hàng rào, hạ hàng rào xuống thì cây sập sớm hơn, nâng lên thì sập ở chỗ khác — Bài 02 đã nói chuyện này.

**Cách nghĩ để tự sửa:** đổi **mô hình bộ nhớ**, không đổi giới hạn: giữ các node đang chờ trong một `deque`/list của riêng bạn (bản `duyet_ngang` đi qua đủ 500 node với `limit` mặc định). Nếu bắt buộc phải đệ quy, hãy nói rõ chiều cao tối đa bạn dự đoán cho dữ liệu thật.

---

### 2. Quên base case `None` khi viết hàm cây

```python
# ❌ Cố ý sai: thieu nhanh "root is None"
class Node:
    def __init__(self, gia_tri):
        self.gia_tri = gia_tri
        self.trai = None
        self.phai = None


def do_sau(root):
    return 1 + max(do_sau(root.trai), do_sau(root.phai))


try:
    print(do_sau(Node(1)))
except AttributeError as e:
    print(type(e).__name__ + ":", e)
```

```text
AttributeError: 'NoneType' object has no attribute 'trai'
```

**Triệu chứng:** `AttributeError` trên một cái cây **một node** — nơi nhỏ nhất có thể.

**Vì sao sai:** `Node(1)` có `trai is None`; lời gọi đệ quy nhận `None` rồi cố đọc `.trai` của nó. Node lá không phải trường hợp đặc biệt cần "che", nó là **điểm dừng** của thuật toán.

**Cách nghĩ để tự sửa:** với mỗi hàm cây, viết dòng `if root is None: return <giá trị trung hòa>` **trước** khi viết phần thân. Giá trị trung hòa phụ thuộc câu hỏi: `0` cho độ sâu, `[]` cho danh sách duyệt, `float("inf")`/`-inf` nếu tìm min/max — và chỗ này đáng một dòng test, vì chọn `0` hay `1` cho lá đổi luôn kết quả.

---

### 3. Đảo ngược danh sách liên kết: thuật toán đúng, con trỏ cũ bị bỏ

```python
# ❌ Cố ý sai: dao lien ket nhung khong hoan vi dau/duoi
class No:
    def __init__(self, gia_tri, ke=None):
        self.gia_tri = gia_tri
        self.ke = ke


class DanhSach:
    def __init__(self, gia_tri):
        self.dau = None
        self.duoi = None
        for x in gia_tri:
            self.them_cuoi(x)

    def them_cuoi(self, x):
        moi = No(x)
        if self.duoi is None:
            self.dau = self.duoi = moi
        else:
            self.duoi.ke = moi
            self.duoi = moi

    def __iter__(self):
        current = self.dau
        while current is not None:
            yield current.gia_tri
            current = current.ke


def dao_sai(ds):
    current, truoc = ds.dau, None
    while current is not None:
        ke = current.ke
        current.ke = truoc
        truoc = current
        current = ke
    return ds


ds = dao_sai(DanhSach([1, 2, 3, 4]))
print(list(ds), "| duoi tro vao:", ds.duoi.gia_tri, "| dau tro vao:", ds.dau.gia_tri)
```

```text
[1] | duoi tro vao: 4 | dau tro vao: 1
```

**Triệu chứng:** duyệt ra **một** phần tử thay vì bốn, không exception nào. Tệ hơn: `ds.duoi` vẫn trỏ đúng node 4, nên `them_cuoi(99)` "chạy được" và append vào một chuỗi mà `dau` không còn tới.

**Vì sao sai:** vòng lặp đảo xong thì **chuỗi đã quay đầu**, nhưng `dau`/`duoi` của object vẫn là giá trị cũ. Bất biến "duyệt từ `dau` đi qua đủ mọi node, và `duoi` là node cuối cùng" đã bị vỡ — không có lỗi cú pháp nào báo hộ bạn.

**Cách nghĩ để tự sửa:** hai việc, theo đúng thứ tự đó. (1) Viết bất biến thành câu trước khi code, ví dụ: *sau khi đảo, `dau` mới = `duoi` cũ và `duoi` mới = `dau` cũ*. (2) Viết **test giữ bất biến**, không test ví dụ đẹp: `len(list(ds)) == so_luong_da_them` và `list(dao(dao(ds))) == list(ds)` (đảo hai lần phải về nguyên trạng — bản trên trượt ngay dòng này).

---

### 4. `__len__` đọc một bộ đếm mà code khác đã làm cho nó đi lạc

```python
class No:
    def __init__(self, gia_tri, ke=None):
        self.gia_tri = gia_tri
        self.ke = ke


class DanhSach:
    def __init__(self):
        self.dau = None
        self.so_luong = 0

    def them_cuoi(self, x):
        moi = No(x)
        if self.dau is None:
            self.dau = moi
        else:
            current = self.dau
            while current.ke is not None:
                current = current.ke
            current.ke = moi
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
print(len(ds), list(ds))
ds.dau = No(0, ds.dau)          # them bang cach "tat" qua method
print(len(ds), list(ds), "| len(list(ds)) =", len(list(ds)))
```

```text
3 [1, 2, 3]
3 [0, 1, 2, 3] | len(list(ds)) = 4
```

**Triệu chứng:** `len(ds)` là **3** trong khi `list(ds)` có **4** phần tử. Vòng `for` sau đó vẫn đủ 4 giá trị, mọi thứ trông "chạy được".

**Vì sao sai:** hai nguồn sự thật (`so_luong` và chuỗi node) đang cạnh tranh nhau, và ngôn ngữ không bắt bạn đồng bộ. Bộ đếm chỉ là **cache**; cache thì phải có bất biến "đổi khi và chỉ khi chuỗi đổi".

**Cách nghĩ để tự sửa:** chọn một trong ba, và nói rõ mình chọn gì: (a) bỏ `so_luong`, `__len__` duyệt đếm (đổi `O(1)` lấy `O(n)`, không bao giờ sai); (b) giữ bộ đếm nhưng **khóa đường vòng** — mọi thao tác phải đi qua method, và thêm test `len(ds) == sum(1 for _ in ds)` chạy sau mỗi thao tác; (c) giữ bộ đếm và coi nó là hợp đồng hiệu năng, chấp nhận rằng bug sẽ nằm ở chỗ thêm node. Với bài tập của chúng ta, (b) là lựa chọn nên chọn ít nhất một lần — vì nó buộc bạn viết test.

---

### 5. Duyệt đồ thị mà không có `visited`

```python
# ❌ Cố ý sai: do thi co canh quay lai, khong co tap "da ghe"
import sys

CHU = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"], "D": ["B", "C"]}


def dfs_khong_trang_thai(hien, ket):
    ket.append(hien)
    for ke in CHU[hien]:
        dfs_khong_trang_thai(ke, ket)


def dfs_co_trang_thai(hien, da_ghe):
    if hien in da_ghe:
        return []
    da_ghe.add(hien)
    ket = [hien]
    for ke in CHU[hien]:
        ket += dfs_co_trang_thai(ke, da_ghe)
    return ket


print("limit mac dinh:", sys.getrecursionlimit())
ket = []
try:
    dfs_khong_trang_thai("A", ket)
except RecursionError as e:
    print(type(e).__name__ + ":", e, "| so buoc ghi duoc:", len(ket))
print("ban co visited:", dfs_co_trang_thai("A", set()))
```

```text
limit mac dinh: 1000
RecursionError: maximum recursion depth exceeded | so buoc ghi duoc: 999
ban co visited: ['A', 'B', 'D', 'C']
```

**Triệu chứng:** `RecursionError: maximum recursion depth exceeded` với một đồ thị **bốn đỉnh**.

**Vì sao sai:** trên đồ thị vô hướng, mỗi cạnh `A–B` cho phép đi `A → B → A`. Không có `visited` thì không có gì giảm dần, nên lời gọi đệ quy không bao giờ chạm base case. Đã đo: chết ở **999** bước ghi được, với `limit` mặc định **1000** — không phải do ta hạ giới hạn.

**Cách nghĩ để tự sửa:** `visited` là **một phần của thuật toán**, không phải tối ưu. Và đây là chỗ Bài 01 lên tiếng: `da_ghe` phải là `set` (tra `O(1)` trung bình), vì dùng `list` thì `ke not in da_ghe` biến mỗi bước duyệt thành `O(k)`. Trên cây thì "đã ghé" không cần thiết (không có chu trình) — đó là lý do code cây và code đồ thị dễ copy nhầm nhau.

---

### 6. `__hash__` kể một câu chuyện, `__eq__` kể câu chuyện khác

```python
class BatQuan:
    def __init__(self, ma):
        self.ma = ma

    def __eq__(self, khac):
        return isinstance(khac, BatQuan) and self.ma == khac.ma

    def __hash__(self):
        return id(self)          # ❌ hash theo identity, eq theo du lieu


a, b = BatQuan("X"), BatQuan("X")
d = {a: 1}
print(a == b, hash(a) == hash(b), len({a, b}), BatQuan("X") in {a, b})
try:
    print(d[b])
except KeyError:
    print("d[b] -> KeyError, len(d) =", len(d))
```

```text
True False 2 False
d[b] -> KeyError, len(d) = 1
```

**Triệu chứng:** hai object `==` nhau mà `set` chứa **2** phần tử; `d[b]` KeyError dù `d` có đúng một phần tử và khóa đó "bằng" `b`.

**Vì sao sai:** dict/set tra **bucket trước**, chỉ so `==` **trong** bucket đó. Hash khác nghĩa là "tôi không ở đây", và `__eq__` không bao giờ được hỏi. Tài liệu Data Model nêu hợp đồng bằng một câu: *"The only required property is that objects which compare equal have the same hash value"*.

**Cách nghĩ để tự sửa:** hash **đúng** tập thuộc tính tham gia `__eq__`, nhét vào tuple như tài liệu khuyên. Và kiểm bằng một test hai dòng: `a == b` kéo theo `hash(a) == hash(b)`; nếu không chắc, chạy `len({a, b}) == 1`.

---

### 7. Key của dict là thứ **đổi được**, và bạn đổi nó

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
try:
    print(dd[t])
except KeyError as e:
    print("dd[t] -> KeyError:", type(e).__name__)
```

```text
1 False False
dd[t] -> KeyError: KeyError
```

**Triệu chứng:** bản ghi vẫn trong dict (`len` = 1) nhưng **không ai tra ra** — bằng khóa cũ, bằng khóa mới, kể cả bằng chính object đã lưu nó. Dữ liệu ma.

**Vì sao sai:** `hash(self.ma)` được tính **một lần** lúc chèn; đổi `ma` làm object nhảy sang bucket khác trong khi bản ghi nằm lại bucket cũ. Tài liệu đã cảnh báo: *"If a class defines mutable objects and implements an `__eq__()` method, it should not implement `__hash__()`… (if the object's hash value changes, it will be in the wrong hash bucket)"*.

**Cách nghĩ để tự sửa:** ba hướng, theo thứ tự ưu tiên thực dụng: (1) dùng **khóa bất biến** (mã số, chuỗi, tuple) — đây gần như luôn là lựa chọn đúng; (2) làm object **bất biến** bằng cách không cho thuộc tính tham gia eq đổi (ở trình độ này: đừng viết setter, và hiểu rằng Python không cấm bạn — đó là điều khoản của **quy ước**, không phải của ngôn ngữ); (3) nếu buộc phải đổi, phải **xóa rồi chèn lại** trong cùng một thao tác — dễ quên, dễ sai, nên là lựa chọn cuối.

---

### 8. Tin rằng `in`, `len()`, `if obj:` "tự động biết" cấu trúc của bạn

```python
class DanhSachKhongContains:
    def __init__(self, gia_tri):
        self.data = gia_tri

    def __iter__(self):
        return iter(self.data)


class DanhSachChiCoGetItem:
    def __init__(self, gia_tri):
        self.data = gia_tri

    def __getitem__(self, i):
        return self.data[i]


class LenAm:
    def __len__(self):
        return -2


ds = DanhSachKhongContains(list(range(1000)))
print(999 in ds)                                       # True
print(7 in DanhSachChiCoGetItem([7]))                  # True
try:
    print(len(DanhSachChiCoGetItem([7])))
except TypeError as e:
    print("TypeError:", e)
try:
    print(len(LenAm()))
except ValueError as e:
    print("ValueError:", e)
```

```text
True
True
TypeError: object of type 'DanhSachChiCoGetItem' has no len()
ValueError: __len__() should return >= 0
```

**Triệu chứng:** không có triệu chứng — đó là vấn đề. `999 in ds` **đúng**, nhưng đi qua **999** bước duyệt; `len()` thì raise; `if obj:` lại không raise gì khi `__len__` trả số dương.

**Vì sao sai:** ba quy ước đã đo trên máy soạn bài: (a) không có `__contains__` thì `in` fallback sang `__iter__`, không có `__iter__` thì thử `__getitem__` theo kiểu cũ; (b) `len()` đòi số nguyên `>= 0`, vi phạm là `ValueError`; (c) không có `__bool__` thì `if obj:` dùng `__len__` — nghĩa là `if ds:` chỉ đúng khi cấu trúc của bạn có `__len__` **đáng tin** (xem lỗi số 4).

**Cách nghĩ để tự sửa:** với cấu trúc tra nhanh (bảng băm, BST đã cân bằng), hãy viết `__contains__` **dùng đúng khả năng tra** đó, và tự chứng minh bằng cách đếm bước: đặt `print` trong `__iter__` rồi chạy `x in obj` — nếu thấy 1000 dòng in ra, bạn vừa bắt được một `O(n)` đội lốt `O(1)`.

---

### 9. Chọn cấu trúc vì **tên** nó, không vì thao tác mình cần

```python
class No:
    def __init__(self, gia_tri, ke=None):
        self.gia_tri = gia_tri
        self.ke = ke


n = 10_000
ds = []
dich = 0
for i in range(n):
    dich += len(ds)
    ds.insert(0, i)
print("list.insert(0)", n, "lan -> so len phai doi:", dich)

dau = No(0)
for i in range(1, 1000):
    dau = No(i, dau)
buoc, current = 0, dau
while current.gia_tri != 0:
    buoc += 1
    current = current.ke
print("so buoc duyet de tim node gia tri 0 trong 1000 node:", buoc)
```

```text
list.insert(0) 10000 lan -> so len phai doi: 49995000
so buoc duyet de tim node gia tri 0 trong 1000 node: 999
```

**Triệu chứng:** câu kết luận kiểu "danh sách liên kết nhanh hơn list" mà không chỉ ra được **thao tác nào** nhanh, **bao nhiêu lần**, và cái gì chậm lại.

**Vì sao sai:** đã đo trên cùng `n = 10 000`: `list.insert(0)` phải dời **49 995 000** ô (đúng `n(n−1)/2`), còn `deque.appendleft` chỉ gắn thêm một khối vào đầu — đó là suy luận từ mô hình mà tài liệu `deque` mô tả, và là lý do nó "xấp xỉ `O(1)` ở cả hai đầu". Nhưng `ds[999]` của list là một phép tính con trỏ, còn node mang giá trị 0 trong danh sách liên kết 1000 node cần **999** bước duyệt (đã đo). Mỗi cấu trúc thắng ở một cột và thua ở cột khác — đó là nội dung của bảng mục 1.10, không phải một xếp hạng.

**Cách nghĩ để tự sửa:** trước khi chọn, liệt kê **hai** con số: số lần thao tác nhanh và số lần thao tác chậm. Nếu bạn không viết được hai con số đó, bạn chưa chọn cấu trúc — bạn mới chọn cảm giác.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
