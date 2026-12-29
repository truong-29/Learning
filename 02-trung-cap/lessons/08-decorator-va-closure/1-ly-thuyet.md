# Bài 08 — Kiến thức cơ bản

> Track: Trung cấp (Intermediate) · Bài 08

## 📖 1. Kiến thức cơ bản

### 1.1. Nhắc lại: hàm là một giá trị — và giờ bạn **trả về** hàm

Ở Bài 02 §1.5 bạn đã truyền hàm vào `sorted(..., key=...)` và gán `bien = ham`. Thiếu một động tác cuối: **hàm trả về một hàm**. Toàn bộ bài này dựng trên động tác đó.

```python
def tao_nhan(he_so):
    def nhan(x):
        return x * he_so
    return nhan


nhan_3 = tao_nhan(3)
print(nhan_3(4))        # 12
print(tao_nhan(3)(4))   # 12 — gọi liền hai tầng
```

Điều đáng kinh ngạc: `tao_nhan` đã **return** rồi, stack của nó đáng lẽ đã mất — vậy mà `he_so` vẫn sống trong `nhan`.

### 1.2. Closure: hàm + những tên nó "mang theo"

`nhan` dùng `he_so` — một tên **không** thuộc về nó. Tài liệu gọi đó là **free variable** (biến tự do), và định nghĩa quy tắc tìm tên: *"When a name is used in a code block, it is resolved using the nearest enclosing scope"* — phạm vi gần nhất **bao ngoài** nó, tức scope của `tao_nhan`, chứ không phải scope của chỗ bạn gọi.

**Closure** = một hàm + các biến tự do của nó. Mỗi lần gọi `tao_nhan(3)` sinh ra **một thế giới riêng**:

```python
def dem_tai_nguyen():
    dem = 0

    def tang():
        nonlocal dem
        dem += 1
        return dem
    return tang


a = dem_tai_nguyen()
b = dem_tai_nguyen()
print(a(), a(), "|", b())      # 1 2 | 1
```

`b` không bị `a` làm nhiễm — mỗi `dem_tai_nguyen()` có `dem` của riêng nó. Đây là điểm phân biệt closure với một biến toàn cục dùng chung.

### 1.3. Đọc thì được, gán thì phải xin

```python
def vo_nonlocal():
    dem = 0

    def tang():
        dem = dem + 1        # ❌ UnboundLocalError
        return dem
    return tang


tang = vo_nonlocal()
tang()
```

**Vì sao:** tài liệu nêu luật *"If a name binding operation occurs anywhere within a code block, all uses of the name within the block are treated as references to the current block"* — chỉ cần bạn **gán** cho `dem` bên trong `tang`, mọi lần đọc `dem` trong `tang` trỏ về `dem` **địa phương** chưa kịp có giá trị. Lỗi thật sự là:

```text
UnboundLocalError: cannot access local variable 'dem' where it is not associated with a value
```

`nonlocal dem` nói: "cái tên này không phải của tôi, của hàm **bao ngoài** tôi". Luật của `nonlocal` (tài liệu): nó liên kết tới tên **đã được định nghĩa ở phạm vi hàm bao ngoài gần nhất**; nếu không có tên đó ở bất kỳ hàm bao ngoài nào → `SyntaxError: no binding for nonlocal 'x' found`. Lưu ý: `nonlocal` **không** dùng cho biến toàn cục — biến toàn cục là việc của `global`.

### 1.4. Tiểu xảo một dòng: gắn thuộc tính cho hàm

Hàm là object, nên gắn thuộc tính được — hữu ích khi muốn "hàm này kèm theo số liệu":

```python
def lam_gi_do(f):
    def bx(x):
        return f(x)
    bx.ten_goc = f.__name__
    return bx


def tinh(x):
    return x + 1


kiem_tra = lam_gi_do(tinh)
print(kiem_tra.ten_goc)   # tinh
```

### 1.5. Binding **muộn**: closure giữ *biến*, không giữ *giá trị*

```python
ds = [lambda: i for i in range(3)]
print([ham() for ham in ds])      # [2, 2, 2]
```

Tài liệu giải thích thẳng: *"Name resolution of free variables occurs at runtime, not at compile time"*. Ba lambda cùng nhìn vào **một** biến `i` của vòng lặp; khi bạn gọi, `i` đã là 2. FAQ chính thức cũng nhắc: điều này **không** riêng `lambda`, hàm thường cũng vậy.

Hai cách sửa hay gặp:

```python
# (a) chốt giá trị tại lúc định nghĩa, bằng tham số mặc định
ds_a = [lambda i=i: i for i in range(3)]
print(ds_a[0](), ds_a[1](), ds_a[2]())        # 0 1 2

# (b) tạo một thế giới riêng cho từng giá trị (closure ở mục 1.2)
def tao(gia_tri):
    def lay():
        return gia_tri
    return lay


ds_b = [tao(i) for i in range(3)]
print([ham() for ham in ds_b])                # [0, 1, 2]
```

### 1.6. Decorator: `@` chỉ là phép gán lại

```python
def ghi_dau(f):
    def bx(*tham_so, **tu_dai):
        print(f"  goi {f.__name__}")
        return f(*tham_so, **tu_dai)
    return bx


@ghi_dau
def noi(text):
    print("  noi:", text)


noi("Xin chao")
```

Tài liệu định nghĩa `@` **không** có gì bí ẩn: `@A @B def f(): ...` tương đương (về mặt gán tên) với

```text
def f(): ...
f = A(B(f))
```

kèm ba ý quan trọng, đều là trích dẫn từ tài liệu:
- **biểu thức decorator được đánh giá khi hàm được định nghĩa**, trong phạm vi chứa định nghĩa đó — không phải lúc gọi hàm;
- kết quả **phải gọi được** (callable), và được gọi với **chính hàm** làm đối số duy nhất;
- giá trị trả về được **gắn vào tên hàm**, thay cho hàm gốc;
- tài liệu cũng nói rõ đây là "gần đúng": với `@`, hàm gốc **không** được gắn tạm vào tên `f` — khác với viết tay `f = A(B(f))`, nơi tên `f` có tồn tại một khoảnh khắc trỏ tới hàm gốc.

Hệ quả thứ tự: `B` bọc trước (trong cùng), `A` bọc sau (ngoài cùng) — nên khi gọi, phần của `A` chạy **trước** phần của `B`.

### 1.7. `functools.wraps`: đừng để wrapper nuốt danh tính

Không làm gì thêm thì tên và docstring của hàm gốc **biến mất**:

```python
def khong_wraps(f):
    def bx(x):
        return f(x)
    return bx


@khong_wraps
def co_docstring(x):
    """Tinh x cong 1."""
    return x + 1


print(co_docstring.__name__, "|", repr(co_docstring.__doc__))
# bx | None
```

Tên thật trong traceback sẽ là `bx`, debug sai hướng; và mất docstring thì `help()` cũng mất theo. Thuốc:

```python
import functools


def co_wraps(f):
    @functools.wraps(f)
    def bx(x):
        return f(x)
    return bx


@co_wraps
def cung_ten(x):
    """Tinh x cong 1."""
    return x + 1


print(cung_ten.__name__, "|", repr(cung_ten.__doc__))
# cung_ten | 'Tinh x cong 1.'
```

Tài liệu mô tả chính xác việc của nó: các thuộc tính `__module__`, `__name__`, `__qualname__`, `__doc__` (và `__annotations__`) của **hàm gốc** được gán vào **hàm bọc**, còn `__dict__` của hàm bọc được cập nhật từ hàm gốc. Quy tắc thực dụng: **mọi decorator đều bắt đầu bằng `@functools.wraps(f)`**.

### 1.8. Decorator có tham số: ba tầng

`@so_tu(1, 100)` nghĩa là `so_tu(1, 100)` chạy **trước**, trả về decorator thật; decorator đó mới nhận hàm. Nên:

```python
import functools


def so_tu(thap, cao):
    def chong(f):                       # tầng 2: nhận hàm
        @functools.wraps(f)
        def bx(gia_tri, *tl, **kq):     # tầng 3: nhận tham số mỗi lần gọi
            if isinstance(gia_tri, bool) or not isinstance(gia_tri, (int, float)):
                raise TypeError(f"can co so, nhan duoc {type(gia_tri).__name__}")
            if not thap <= gia_tri <= cao:
                raise ValueError(f"{gia_tri} ngoai {thap}..{cao}")
            return f(gia_tri, *tl, **kq)
        return bx
    return chong


@so_tu(1, 100)
def ghiem(x):
    return x * 2
```

`thap`/`cao` là biến tự do của `bx` — closure ở mục 1.2 đang làm việc, chỉ là qua ba tầng thay vì hai.

Chú ý kiểu lỗi ở đây theo đúng Bài 03: **sai kiểu** → `TypeError`, **đúng kiểu nhưng sai khoảng** → `ValueError`, và `bool` bị chặn riêng vì `bool` là một `int` (`isinstance(True, int)` là `True`).

Gọi sai tầng cho lỗi nghe rất lạ:

```python
def doi_gian(f):
    def bx():
        return f()
    return bx


@doi_gian(3)          # ❌ decorator "không tham số" nhưng bị gọi với 3
def ham():
    pass
# TypeError: doi_gian.<locals>.bx() takes 0 positional arguments but 1 was given
```

### 1.9. Ba decorator đáng viết

**Đếm số lần gọi** (state trong closure + thuộc tính ở mục 1.4):

```python
import functools


def dem_goi():
    thong_ke = {}

    def chong(f):
        @functools.wraps(f)
        def bx(*tl, **kq):
            thong_ke[f.__name__] = thong_ke.get(f.__name__, 0) + 1
            return f(*tl, **kq)
        bx.thong_ke = thong_ke
        return bx
    return chong


dang_ky = dem_goi()


@dang_ky
def cong(a, b):
    return a + b


cong(1, 2); cong(3, 4)
print(cong.thong_ke)      # {'cong': 2}
```

**Ghi nhớ kết quả** (memo) — trả giá bộ nhớ để mua thời gian:

```python
import functools


def ghi_nho(f):
    nho = {}

    @functools.wraps(f)
    def bx(*tl):
        if tl not in nho:
            nho[tl] = f(*tl)
        return nho[tl]
    bx.nho = nho
    return bx
```

**Thử lại khi lỗi** (nối thẳng Bài 03):

```python
import functools


def thu_lai(so_lan, lop_loi):
    def chong(f):
        @functools.wraps(f)
        def bx(*tl, **kq):
            lan_cuoi = None
            for i in range(so_lan):
                try:
                    return f(*tl, **kq)
                except lop_loi as e:
                    lan_cuoi = e
                    print(f"  that bai lan {i + 1}: {e}")
            raise lan_cuoi
        return bx
    return chong
```

Chạy thử với một hàm luôn ném `LoiTamThoi`: `@thu_lai(3, LoiTamThoi)` in ra `that bai lan 1`, `2`, `3` rồi **ném lại** lỗi cuối — đúng nguyên tắc Bài 03: log xong để lỗi đi tiếp, không nuốt.

### 1.10. Khi nào **không** nên decorator hóa

| Tình huống | Nên làm gì |
|---|---|
| Logic chỉ dùng ở **một** chỗ | viết hàm thường, gọi tường minh |
| Cần nhiều trạng thái + nhiều thao tác trên trạng thái | dùng **class** (Bài 04) |
| Decorator chỉ đổi tên/che tham số của hàm gốc | cân nhắc lại — người đọc sẽ đoán sai |
| Bạn phải giải thích "tại sao gọi `f` mà lại chạy 3 thứ" | vấn đề là thiết kế, không phải decorator |

Decorator đáng dùng khi một mối quan tâm **lặp lại ở nhiều hàm**: kiểm tham số, đếm, thử lại, ghi nhớ, đăng ký.

### 1.11. Hai chữ "trang trí" — đừng nhầm

Ở Bài 02 (mục 1.7, "Điều kiện ngầm khi nhét bản ghi vào tuple để sắp") bạn đã gặp kỹ thuật *decorate–sort–undecorate*: dựng tuple `(key..., bản_ghi)`, sắp, rồi gỡ. Chữ "trang trí" ở đó là tên một **kỹ thuật xử lý dữ liệu**.

**Decorator** trong bài này là một **cú pháp gắn hàm với hàm** (`@`, tức `f = A(B(f))`). Hai thứ không liên quan gì nhau ngoài cái tên. Khi cần nói tới kỹ thuật của Bài 02, bài này sẽ gọi thẳng là "decorate–sort–undecorate".

### 1.12. Bảng quyết định

| Muốn gì | Dụng cụ |
|---|---|
| Mỗi lời gọi mang theo cấu hình riêng | closure (hàm trả về hàm) |
| Thêm hành vi quanh một hàm, không sửa nó | decorator + `functools.wraps` |
| Decorator cần tham số | ba tầng: `factory(tham_so) → chong(f) → bx(...)` |
| Chia sẻ trạng thái giữa các lời gọi | dict/list trong closure — và biết nó sống bao lâu |
| Trạng thái có nhiều thao tác | class |
| Gán giá trị cho biến của hàm ngoài trong closure | `nonlocal` |

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md)
