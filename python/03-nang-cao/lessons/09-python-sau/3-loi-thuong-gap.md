# Bài 09 — Lỗi thường gặp

> Track: Nâng cao (Advanced) · Bài 09

Chín lỗi dưới đây đều là **kết luận sai từ một cơ chế đúng**. Mọi số liệu là chạy thật trên CPython 3.11.9; không có `repr` chứa địa chỉ, không có số byte, không có số dòng traceback.

---

### 1. Gán special method lên instance rồi hỏi "sao `len()` không đổi"

```python
class Bo:
    def __init__(self):
        self.data = [1, 2, 3]

    def __len__(self):
        return len(self.data)


b = Bo()
b.__len__ = lambda: 99
print(len(b), b.__len__())                 # 3 99
```

**Triệu chứng:** "code của tôi bị bỏ qua một cách âm thầm".

**Vì sao sai:** `len(b)` là gọi **ẩn**, nên việc tra special method diễn ra **trên type** và bỏ qua instance dict; `b.__len__()` là gọi **tường minh**, đi theo đường tra thuộc tính thông thường nên đọc đúng cái bạn vừa gán. Đây là hành vi được mô tả trong data model, không phải lỗi.

**Cách nghĩ để tự sửa:** muốn đổi hành vi của `len`/`+`/`in` cho một object, đổi **trên class** (hoặc dùng một subclass). Muốn một "hàm gắn trên instance" cho mục đích khác, đừng đặt tên kiểu dunder — gọi nó bằng tên thường.

---

### 2. Viết descriptor chỉ có `__get__` rồi mong nó chặn giá trị lúc gán

```python
class ChiGet:
    def __get__(self, obj, objtype=None):
        return "luc-doc"


class Hang:
    ten = ChiGet()


h = Hang()
h.ten = "abc"                               # ghi binh thuong
print(h.ten)                                # abc
```

**Triệu chứng:** validation "không bao giờ chạy".

**Vì sao sai:** không có `__set__` thì đó là **non-data descriptor**, và *"Non-data descriptors may be overridden by instance dictionaries"*. Phép gán đầu tiên ghi vào instance dict và từ đó che luôn `__get__` của bạn — mục 1.4 đã đo đúng cặp này (`m.cach == "instance-ghi-de"`).

**Cách nghĩ để tự sửa:** đã là descriptor để *kiểm soát* một tên thì phải có `__set__` (kể cả khi thân nó chỉ `setattr(obj, self.key, value)`). Nếu chỉ muốn tính toán lúc đọc và không cần ghi, chấp nhận rằng người ta có thể che nó — và ghi rõ trong docstring.

---

### 3. `__getattribute__` dùng `self.<tên>` —boom thành RecursionError

```python
class Cat:
    def __init__(self):
        self.x = 1

    def __getattribute__(self, name):
        return self.x                        # ❌ co y: tu cham vao chinh no


try:
    Cat().x
except RecursionError:
    print("RecursionError")                  # RecursionError
```

**Triệu chứng:** một traceback dài dằng dặc chỉ vì "một dòng log đơn giản".

**Vì sao sai:** `__getattribute__` được gọi **không điều kiện** cho mọi tra cứu thuộc tính của instance — kể cả `self.x` ngay trong thân nó. Tài liệu nêu quy tắc an toàn: *"its implementation should always call the base class method with the same name to access any attributes it needs, for example, `object.__getattribute__(self, name)`."*

**Cách nghĩ để tự sửa:** bên trong `__getattribute__`, chỉ chạm dữ liệu qua `object.__getattribute__(self, ...)` (kể cả `self.__dict__` — nó cũng là một thuộc tính!). Và hỏi lại: cái bạn muốn có phải **fallback** không? Nếu đúng thì viết `__getattr__`, rẻ và an toàn hơn hẳn.

---

### 4. `__getattr__` trả `KeyError` thay vì `AttributeError`

```python
class AttrSaiLoai:
    def __init__(self):
        self.co = 1

    def __getattr__(self, name):
        return self.__dict__[name]           # ❌ co y: loi sai loai


try:
    AttrSaiLoai().khong_co
except AttributeError:
    print("AttributeError")
except KeyError as e:
    print("KeyError thay vi AttributeError:", str(e))   # KeyError thay vi AttributeError: 'khong_co'
```

**Triệu chứng:** `hasattr(obj, "x")` trả về... sai sự thật, và code dùng `try/except AttributeError` không bắt được gì.

**Vì sao sai:** hợp đồng của `__getattr__` là *"Called when the default attribute access fails with an `AttributeError`"* — nó phải **kết thúc bằng AttributeError** khi cũng không tìm ra. Trả `KeyError` (một lỗi thuộc họ `LookupError`, khác họ `AttributeError`) làm hỏng mọi thứ dựa vào tín hiệu đó: `hasattr`, `getattr(obj, name, default)`, `copy`, và các thư viện introspection.

**Cách nghĩ để tự sửa:** `raise AttributeError(name)` một cách tường minh ở nhánh không tìm thấy; đã đo `issubclass(KeyError, LookupError)` là `True` còn `issubclass(AttributeError, LookupError)` là `False` — hai tín hiệu khác nhau thật sự.

---

### 5. `property` không có setter, rồi gán như thường

```python
class ChiGet:
    def __init__(self):
        self._v = 1

    @property
    def v(self):
        return self._v


p = ChiGet()
try:
    p.v = 5
except AttributeError as e:
    print(type(e).__name__)                  # AttributeError
print(p.__dict__)                            # {'_v': 1}
```

**Triệu chứng:** `AttributeError` khi gán, và object vẫn y nguyên.

**Vì sao sai:** `property` là **data descriptor**; không có setter thì `__set__` của nó chủ động từ chối. Đây là cùng một cơ chế khiến `h.so = "abc"` raise trong mục 1.3 — tức lỗi không đến từ "Python ghét property", mà đến từ chỗ bạn đã chọn biến một cái tên thành data descriptor.

**Cách nghĩ để tự sửa:** cần ghi thì viết `@v.setter` (đã đo: sau `g.v = 5`, `g.v` và `g._v` cùng là 5); không cần ghi thì **đừng định nghĩa getter cho tên đó** — một thuộc tính thường cũng đủ, và nó thân thiện hơn với ai đọc code.

---

### 6. So sánh method qua `repr`, hoặc mong `instance.method is Class.method`

```python
class CoMethod:
    def noi(self):
        return 1


c = CoMethod()
print(type(c.noi).__name__)                          # method
print(c.noi == CoMethod.noi, c.noi == c.noi)         # False True
print(c.noi.__self__ is c, c.noi.__func__ is CoMethod.noi)   # True True
```

**Triệu chứng:** code test so chuỗi `"bound method ... at 0x...">` và đỏ không giải thích được.

**Vì sao sai:** mỗi lần truy cập `c.noi` tạo một **bound method object mới**; `is` giữa hai lần truy cập vì thế không đáng tin, còn `repr` thì mang địa chỉ — **đổi mỗi lần chạy** (mục 1.8 của Bài 06 đã cảnh báo đúng một chỗ tương tự). `c.noi == CoMethod.noi` là `False` vì vế trái đã bind, vế phải là function trần.

**Cách nghĩ để tự sửa:** kiểm bằng thành phần: `__self__ is c` và `__func__ is CoMethod.noi`; hoặc so bằng `==` khi thật sự cần so hành vi. Không bao giờ assert trên `repr` chứa địa chỉ.

---

### 7. `super()` coi là "gọi class cha", rồi thay bằng gọi tường minh

```python
class A:
    def __init__(self):
        print("  A")


class BGo(A):
    def __init__(self):
        print("  BGo")
        A.__init__(self)                   # ❌ co y: bo qua C


class C(A):
    def __init__(self):
        print("  C")
        super().__init__()


class DGo(BGo, C):
    def __init__(self):
        print("  DGo")
        super().__init__()


print([k.__name__ for k in DGo.__mro__])   # ['DGo', 'BGo', 'C', 'A', 'object']
DGo()                                      # DGo -> BGo -> A
```

**Triệu chứng:** chạy được, in ra đủ, và **một class trong MRO không bao giờ được khởi tạo**.

**Vì sao sai:** `super()` tiếp tục theo MRO của `type(self)`, còn `A.__init__(self)` nhảy thẳng tới `A` và **bỏ qua `C`**. Đã đo: MRO vẫn có `C` nhưng chuỗi chỉ in `DGo → BGo → A`. Bug dạng này cực khó thấy vì nó chỉ hại khi cái bị bỏ qua có state thật (đếm, đăng ký, mở tài nguyên).

**Cách nghĩ để tự sửa:** trong hệ phân cấp có thể đa kế thừa, dùng `super()` và truyền tham số qua `**kw`; gọi tường minh class cha chỉ hợp lý ở **đỉnh** của chuỗi (gọi `object.__init__`/`Exception.__init__`), không ở giữa.

---

### 8. Metaclass hóa mọi thứ — và nhận luôn "metaclass conflict" miễn phí

```python
class MetaA(type):
    pass


class MetaB(type):
    pass


class WithA(metaclass=MetaA):
    pass


try:
    class Conflict(WithA, metaclass=MetaB):
        pass
except TypeError as e:
    print(type(e).__name__ + ":", str(e)[:38])  # TypeError: metaclass conflict: the metaclass of a
```

**Triệu chứng:** một module nhỏ bị khóa vì "không biết metaclass nào thắng"; và mỗi lần import, hành vi class đổi ở ba tầng.

**Vì sao sai:** metaclass là cách rẻ nhất để **làm nhiều thứ cùng lúc**, nên nó cũng là cách dễ nhất để vô tình buộc toàn bộ họ class dính vào nhau. Đã đo: kế thừa từ class có `MetaA` mà khai báo `metaclass=MetaB` là `TypeError: metaclass conflict`. Hai phần ba số "cần metaclass" thực ra là **một dòng `__init_subclass__`** hoặc một class decorator (mục 1.9 đo cả ba).

**Cách nghĩ để tự sửa:** bắt đầu từ `__init_subclass__`. Chỉ lên bậc cao hơn khi bạn thật sự cần can thiệp vào **quá trình tạo class** (namespace, thứ tự, lớp trung gian), và nói rõ cái đó trong docstring của metaclass.

---

### 9. Quên rằng `__slots__` chỉ áp dụng cho class khai báo nó

```python
class Cha:
    __slots__ = ("a",)


class ConKhongKhaiBao(Cha):
    pass


c = ConKhongKhaiBao()
c.a = 1
c.b = 2
print(hasattr(c, "__dict__"), c.b, Cha.__slots__, ConKhongKhaiBao.__dict__.get("a") is not None)
# True 2 ('a',) True
```

**Triệu chứng:** "đã nói là `__slots__` rồi mà sao object vẫn phình to".

**Vì sao sai:** slot là **descriptor được tạo cho tên khai báo trong chính class đó**; subclass không khai báo thì nhận lại `__dict__` — mục 3 của `co_che.py` in `co __dict__: False` cho đúng class khai báo, và ở đây subclass in `True`. Đây là cùng sự kiện mà Bài 05 đã đo bằng `[True, True, True]`, nay giải thích được bằng cơ chế.

**Cách nghĩ để tự sửa:** nếu mục tiêu là chặn thuộc tính, áp dụng `__slots__` **ở mọi class** trong chuỗi, hoặc dùng descriptor có `__set__` tự từ chối tên lạ (mục 1.3). Và nếu mục tiêu là tiết kiệm bộ nhớ cho hàng triệu object, đo bằng công cụ thật — con số `getsizeof` đơn lẻ không trả lời câu đó (Bài 05 đã nói vì sao, Bài 10 sẽ cho dụng cụ).

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
