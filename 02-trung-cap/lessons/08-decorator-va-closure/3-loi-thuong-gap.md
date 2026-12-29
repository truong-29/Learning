# Bài 08 — Lỗi thường gặp

> Track: Trung cấp (Intermediate) · Bài 08

## ⚠️ Lỗi thường gặp

Đoạn ❌ là **cố ý sai**; đoạn 🔧 là **chạy đúng, nhưng không chạy cái bạn tưởng**. Decorator nguy hiểm ở chỗ phần lớn lỗi của nó **không** làm chương trình sập — chúng làm chương trình trả `None`, đổi tên, hoặc bỏ qua một bước kiểm tra.

---

### 1. Wrapper quên `return`

```python
# ❌ Cố ý sai
import functools


def theo_doi(f):
    @functools.wraps(f)
    def bx(*tl, **kq):
        print(f"  goi {f.__name__}")
        f(*tl, **kq)          # gọi hàm gốc, nhưng không trả gì
    return bx


@theo_doi
def gap(x):
    return x * 2


print(gap(5))
```

**Triệu chứng:**

```text
  goi gap
None
```

**Vì sao sai:** sau `@`, tên `gap` trỏ tới `bx`. `bx` gọi `f` rồi kết thúc, mà một hàm không `return` thì trả `None` (Bài 06 Track 01). Hàm gốc vẫn chạy — chỉ kết quả là biến mất.

**Cách nghĩ để tự sửa:** thân wrapper là "làm việc của tôi, rồi **tra lại** kết quả của `f`". Nếu `return f(...)` có mặt, mọi thứ phía sau tự đúng.

---

### 2. 🔧 Không có `functools.wraps` — mất danh tính

```python
import functools


def khong_wraps(f):
    def bx(*tl, **kq):
        return f(*tl, **kq)
    return bx


@khong_wraps
def co_docstring(x):
    """Tinh x cong 1."""
    return x + 1


print(co_docstring.__name__, "|", repr(co_docstring.__doc__))
```

**Triệu chứng:**

```text
bx | None
```

**Vì sao sai:** tên `co_docstring` giờ gắn vào `bx`, nên `__name__` là `bx` và docstring của `bx` (không có) thay thế docstring thật. Tài liệu mô tả đúng việc của `wraps`: copy các thuộc tính `__module__`, `__name__`, `__qualname__`, `__doc__`, `__annotations__` từ hàm gốc sang wrapper.

**Cách nghĩ để tự sửa:** hai chỗ lộ ra ngay: traceback in `bx`, và `help(module)` mất mô tả. Thói quen: viết `@functools.wraps(f)` **trước khi** viết thân wrapper.

---

### 3. Decorator có tham số mà thiếu một tầng

```python
# ❌ Cố ý sai: đây là decorator KHÔNG tham số
def doi_gian(f):
    def bx():
        return f()
    return bx


@doi_gian(3)
def ham():
    print("  chay")
```

**Triệu chứng:**

```text
TypeError: doi_gian.<locals>.bx() takes 0 positional arguments but 1 was given
```

**Vì sao sai:** `@doi_gian(3)` gọi `doi_gian(3)` **trước**, và theo mục 1.6 thì *kết quả* của biểu thức đó phải là thứ nhận hàm. Ở đây `doi_gian(3)` trả về `bx` (một hàm không nhận gì), nên Python mang hàm tới gọi `bx` → thừa một đối số.

**Cách nghĩ để tự sửa:** đếm tầng. Decorator có tham số cần ba tầng: `factory(tham_so)` → `chong(f)` → `bx(...)`. Nếu bạn thấy `@` kèm ngoặc mà hàm chỉ có hai tầng, thiếu một lớp bọc.

---

### 4. Gán vào biến của hàm ngoài mà không `nonlocal`

```python
# ❌ Cố ý sai
def tao_dem():
    dem = 0

    def tang():
        dem = dem + 1          # ❌
        return dem
    return tang


dem = tao_dem()
dem()
```

**Triệu chứng:**

```text
UnboundLocalError: cannot access local variable 'dem' where it is not associated with a value
```

**Vì sao sai:** chỉ cần một phép gán `dem = ...` bên trong `tang`, cái tên `dem` trở thành **địa phương** của `tang` ở *mọi* chỗ trong `tang` — kể cả vế phải `dem + 1` của chính dòng gán đó. Tài liệu nêu luật này rõ ràng (mục 1.3).

**Cách nghĩ để tự sửa:** đọc là được, gán thì `nonlocal dem`. Nếu bạn không muốn dùng `nonlocal`, đổi thiết kế: cất trạng thái vào **dict/list** của closure rồi sửa phần tử bên trong (`thong_ke["a"] = ...`) — lúc đó bạn gán cho một *phần tử của object*, không gán lại tên.

---

### 5. `nonlocal` cho một tên không tồn tại ở ngoài

```python
# ❌ Cú pháp sai (lỗi ngay lúc biên dịch, không chờ chạy)
def k():
    def t():
        nonlocal x        # ❌ không có x nào ở hàm bao ngoài
        x = 1
    return t
```

**Triệu chứng:** `SyntaxError: no binding for nonlocal 'x' found`.

**Vì sao sai:** `nonlocal` liên kết tới tên **đã được định nghĩa trong phạm vi hàm bao ngoài gần nhất**. Nó không tạo ra biến mới, và cũng **không** dùng để chạm biến toàn cục — việc đó là của `global`.

**Cách nghĩ để tự sửa:** nếu bạn thật sự muốn một biến cấp module, dùng `global` (và tự hỏi vì sao thiết kế lại cần thế — thường là dấu hiệu nên chuyển sang closure hoặc class). Nếu muốn biến của hàm ngoài, khai báo nó ở hàm ngoài trước.

---

### 6. 🔧 Closure trong vòng lặp giữ **biến**, không giữ giá trị

```python
ds = []
for i in range(3):
    def ham():
        return i
    ds.append(ham)

print([h() for h in ds])      # 🔧
```

**Triệu chứng:**

```text
[2, 2, 2]
```

**Vì sao sai:** tài liệu nói rõ phân giải tên của biến tự do xảy ra **lúc chạy**, không lúc định nghĩa; và FAQ chính thức nhắc điều này đúng cả với `lambda` lẫn hàm thường. Ba hàm cùng nhìn vào một biến `i` — mà `i` đã là 2 khi bạn gọi.

**Cách nghĩ để tự sửa:** "chốt" giá trị ngay lúc định nghĩa — bằng tham số mặc định (`lambda i=i: i`) hoặc bằng một hàm ngoài được gọi mỗi vòng để tạo thế giới riêng (mục 1.2). Tự kiểm tra: nếu kết quả **giống hệt nhau** ở mọi phần tử, gần như chắc chắn bạn đang đọc một biến dùng chung.

---

### 7. 🔧 Thứ tự decorator đổi **những gì người khác nhận được**

```python
import functools

DANG_KY = {}


def dang_ky(f):
    DANG_KY[f.__name__] = f
    return f


def chan(thap, cao):
    def chong(f):
        @functools.wraps(f)
        def bx(x):
            if not thap <= x <= cao:
                raise ValueError(f"{x} ngoai {thap}..{cao}")
            return f(x)
        return bx
    return chong


@dang_ky          # ngoài cùng
@chan(1, 10)
def A(x):
    return x * 2


@chan(1, 10)      # ngoài cùng
@dang_ky
def B(x):
    return x * 2


print(sorted(DANG_KY))
for ten in ("A", "B"):
    try:
        print(f"  DANG_KY[{ten!r}](100) =", DANG_KY[ten](100))
    except ValueError as e:
        print(f"  DANG_KY[{ten!r}](100) -> ValueError: {e}")
```

**Triệu chứng:**

```text
['A', 'B']
  DANG_KY['A'](100) -> ValueError: 100 ngoai 1..10
  DANG_KY['B'](100) = 200
```

**Vì sao sai:** `@` được áp từ **dưới lên**. Với `A`, `dang_ky` nhận *wrapper đã kiểm tra* → bảng đăng ký giữ hàm an toàn. Với `B`, `dang_ky` nhận *hàm gốc* → bảng đăng ký giữ một lối đi **vòng qua** kiểm tra, trong khi gọi `B(100)` trực tiếp vẫn bị chặn. Cùng một tên, hai độ tin cậy — và không có lỗi nào báo cho bạn biết.

**Cách nghĩ để tự sửa:** với mỗi decorator, hỏi "nó thấy cái gì: hàm gốc, hay hàm đã bị bọc bởi cái dưới nó?". Lớp đăng ký / đo lường nên đứng **ngoài cùng** để nhìn thấy phiên bản cuối; còn lớp kiểm tra tham số đứng ở đâu là một **quyết định** (bạn muốn chặn cả đường gọi qua registry, hay chỉ đường gọi trực tiếp?) — và phải được ghi rõ trong docstring.

---

### 8. 🔧 Work nặng chạy lúc định nghĩa, không lúc gọi

```python
# mod_doc.py — một module bất kỳ
import functools


def lan_file(f):
    with open("cau_hinh.cfg", encoding="utf-8") as h:      # 🔧 đọc file tại đây
        gia_tri = h.read()

    @functools.wraps(f)
    def bx(*tl):
        return f(*tl, gia_tri=gia_tri)
    return bx


@lan_file
def in_ra(gia_tri):
    print("  gia tri:", gia_tri)
```

```python
import mod_doc        # ❌ chưa kịp gọi hàm nào
```

**Triệu chứng:**

```text
FileNotFoundError: [Errno 2] No such file or directory: 'cau_hinh.cfg'
```

và traceback trỏ vào dòng `with open(...)` **bên trong decorator**, tại thời điểm `import`.

**Vì sao sai:** biểu thức decorator được đánh giá **khi hàm được định nghĩa** (mục 1.6). Mọi việc nặng bạn đặt ở đó — đọc file, mở kết nối, tính toán — chạy khi module được import, kể cả khi không ai gọi hàm. Bài 05 đã cảnh báo về code chạy lúc import; decorator là chỗ code đó dễ bị giấu nhất.

**Cách nghĩ để tự sửa:** trong `chong(f)` chỉ nên có việc rẻ (gắn tên, đăng ký, đọc cấu hình nhỏ). Việc nặng thì dời vào `bx`.

---

### 9. 🔧 Dùng chung một thể hiện decorator: số liệu lẫn nhau

```python
import functools


def dem_goi():
    thong_ke = {}

    def chong(f):
        @functools.wraps(f)
        def bx(*tl):
            thong_ke[f.__name__] = thong_ke.get(f.__name__, 0) + 1
            return f(*tl)
        bx.thong_ke = thong_ke
        return bx
    return chong


dung_chung = dem_goi()          # 🔧 tạo MỘT lần, dùng cho nhiều hàm


@dung_chung
def cong(a, b):
    return a + b


@dung_chung
def tru(a, b):
    return a - b


cong(1, 2)
tru(3, 1)
tru(4, 1)
print(cong.thong_ke)
print(tru.thong_ke is cong.thong_ke)
```

**Triệu chứng:**

```text
{'cong': 1, 'tru': 2}
True
```

**Vì sao sai:** `dem_goi()` được gọi **một** lần, nên closure `thong_ke` chỉ có **một** thế giới; `cong.thong_ke` và `tru.thong_ke` là cùng một dict. Không sai về mặt "chạy được" — mà sai về điều bạn định đo.

**Cách nghĩ để tự sửa:** muốn mỗi hàm có sổ riêng thì tạo thể hiện mới cho từng hàm (`@dem_goi()` viết hẳn ở `@`), muốn cả module chung một sổ thì giữ như trên — nhưng phải **nói rõ** trong docstring rằng `thong_ke` là của cả nhóm.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
