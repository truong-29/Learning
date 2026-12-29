# Bài 09 — Kiến thức cơ bản

> Track: Nâng cao (Advanced) · Bài 09
> Mọi kết luận dưới đây đều kèm **số liệu chạy thật trên CPython 3.11.9 / Windows 10**. Bài này không dạy "nội dung bên trong CPython", mà dạy **hợp đồng của data model** — thứ bạn có thể đoán trước khi chạy.

## 📖 1. Kiến thức cơ bản

### 1.1. Trục của bài: cú pháp ủy quyền cho giao thức

Mỗi khi bạn viết `len(x)`, `x + y`, `for i in x`, `with a:`, `@deco`, hay chỉ `obj.ten`, Python **không** làm một việc đơn giản là "lấy thuộc tính". Nó dịch cú pháp đó sang một **giao thức** đã định nghĩa trong data model: tìm một method đặc biệt, theo một quy tắc tìm kiếm đã định nghĩa, rồi gọi.

| Bạn viết | Máy thực hiện (nói gọn) | Quy tắc cần biết |
|---|---|---|
| `len(x)` | `type(x).__len__(x)` | lookup **trên type**, bỏ qua instance dict (mục 1.2) |
| `x.ten` | `type(x).__getattribute__(x, "ten")` | đi qua descriptor, `__getattr__` chỉ là fallback (1.6, 1.7) |
| `x.m()` | tìm `m` → hàm trên class là descriptor → bind | `__self__`/`__func__` (1.5) |
| `class C(B): ...` | `type` tạo class, gọi `__set_name__`, `__init_subclass__`, metaclass | 3 chỗ can thiệp (1.8) |

Toàn bộ bài này đi theo thứ tự: **lookup → descriptor → precedence → binding → `__getattr__`/`__getattribute__` → MRO/`super()` → class hook**. Metaclass nằm cuối **và ở đó nó phải dừng lại** (1.8): phần lớn việc nó hứa làm được bằng `__init_subclass__` hoặc class decorator, rẻ hơn nhiều.

### 1.2. Special method tra trên type, không trên instance

Đây là quy tắc giải thích được nửa số "bug kỳ lạ" khi người ta gán attribute lên instance:

```python
class CoDoDai:
    def __init__(self):
        self.data = [1, 2, 3]

    def __len__(self):
        return len(self.data)

    def __add__(self, khac):
        return "class-add"


o = CoDoDai()
o.__dict__["__len__"] = lambda: 99          # gan ham vao instance dict
print(len(o), o.__len__(), CoDoDai.__len__(o))       # 3 99 3
```

Đã đo: `len(o)` = **3** dù trong instance dict có một `__len__` trả 99. `o.__len__()` = **99** — vì đó là **gọi tường minh**, tức tra thuộc tính bình thường. Tài liệu gọi đây là mục *Special method lookup* trong data model (3.11); điều cần nhớ là **hành vi**, không phải cơ chế bên trong:

> Phép gọi **ẩn** (do cú pháp hoặc builtin phát động) tìm special method **trên type**; phép gọi **tường minh** `o.__len__()` đi theo đường tra thuộc tính thông thường.

Cùng một hiện tượng với `+`:

```python
class CoDoDai:
    def __init__(self):
        self.data = [1, 2, 3]

    def __len__(self):
        return len(self.data)

    def __add__(self, khac):
        return "class-add"


c = CoDoDai()
c.__dict__["__add__"] = lambda self, other: "instance-add"
print(c + c)                        # class-add
print(c.__add__(c, 1))              # instance-add
```

`c + c` vẫn dùng `__add__` của class. Và chú ý dòng thứ hai: object lấy từ instance dict là một **hàm trần**, không được bind — nên bạn phải truyền `self` bằng tay (`c.__add__(c, 1)`); gọi `c.__add__(1)` sẽ raise `TypeError: <lambda>() missing 1 required positional argument`. Đó chính là nội dung mục 1.5.

**Không cần** nhớ tên C function hay struct nào thực hiện việc này; chỉ cần nhớ quy tắc "ẩn → type, tường minh → tra bình thường", vì nó đoán được `len`, `str`, `in`, `for`, `with`, `x + y`.

### 1.3. Descriptor: giao thức đứng sau mọi dấu chấm

Một descriptor là object được **đặt làm thuộc tính class**, và khi tra tới nó, Python gọi method của nó thay vì trả chính nó:

```python
class SoChan:
    def __set_name__(self, owner, name):
        self.key = "_" + name            # khong in gi: no chay luc tao class

    def __get__(self, obj, objtype=None):
        if obj is None:
            return "doc-qua-class"
        return getattr(obj, self.key, None)

    def __set__(self, obj, value):
        if not isinstance(value, int):
            raise TypeError("chi nhan int")
        setattr(obj, self.key, value * 2)


class Hop:
    so = SoChan()


h = Hop()
h.so = 21
print(h.so, Hop.so, sorted(h.__dict__))      # 42 doc-qua-class ['_so']
```

Bốn mảnh hợp đồng, và chỉ bốn mảnh đó là đủ dùng:

1. **`__get__(self, obj, objtype=None)`** — `obj` là instance đang tra; **`obj is None` nghĩa là tra qua class** (`Hop.so`), đã đo ở dòng cuối.
2. **`__set__(self, obj, value)`** — có mặt thì nó là **data descriptor** (mục 1.4), và nó chặn mọi cách ghi khác vào tên đó.
3. **`__set_name__(self, owner, name)`** — được `type` gọi **lúc tạo class**, không lúc gọi. Tài liệu: *"When a new class is created, the `type` metaclass scans the dictionary of the new class. If any of the entries are descriptors and if they define `__set_name__()`, that method is called with two arguments."* Ở đây `self.key` đã là `"_so"` trước khi bất kỳ `h = Hop()` nào tồn tại — trong `co_che.py` của mục 2, chính dòng in của `__set_name__` xuất hiện **trước cả khối 1** của transcript, và đó là bằng chứng trực tiếp cho "lúc tạo class".
4. **`__delete__(self, obj)`** — một phần của protocol (liên quan `del h.so`), nhưng bài này không cần viết nó.

Câu ích nhất của toàn bài: **mỗi lần bạn gọi `obj.ten`, có thể một `__get__` nào đó vừa chạy.** Đây là cách `property`, method, `__slots__`, `classmethod`, `staticmethod` đều hoạt động.

### 1.4. Thứ tự ưu tiên khi tra một tên

Bốn tầng, từ cao xuống thấp:

```text
data descriptor  >  instance __dict__  >  non-data descriptor  >  class attribute
```

Nói theo cách diễn giải của mục này: nếu `__dict__` của instance có đúng cái tên đó thì **data descriptor vẫn thắng**, còn **non-data descriptor thì để cho `__dict__` thắng**. Descriptor HOWTO phát biểu phần đó bằng hai câu nguyên văn: *"Data descriptors always override instance dictionaries. Non-data descriptors may be overridden by instance dictionaries."* — và định nghĩa data descriptor ở ngay trên đó: *"If an object defines `__set__()` or `__delete__()`, it is considered a data descriptor."*

Đo được, cả bốn tầng trong một lần chạy:

```python
class NonData:
    def __get__(self, obj, objtype=None):
        return "non-data"


class SoChan:
    def __set_name__(self, owner, name):
        self.key = "_" + name

    def __get__(self, obj, objtype=None):
        if obj is None:
            return "doc-qua-class"
        return getattr(obj, self.key, None)

    def __set__(self, obj, value):
        setattr(obj, self.key, value * 2)


class Hop2:
    so = SoChan()                  # data descriptor
    cach = NonData()               # non-data descriptor
    thuong = "class-attr"


h = Hop2()
h.so = 21
h.__dict__["so"] = 999             # ghi thang vao dict
m = Hop2()
m.__dict__["cach"] = "instance-ghi-de"
print(h.so, m.cach, Hop2().thuong)          # 42 instance-ghi-de class-attr
```

- `h.so` vẫn là **42**: data descriptor thắng, bất chấp `__dict__["so"] = 999`.
- `m.cach` là `"instance-ghi-de"`: non-data descriptor **thua** instance dict.
- `thuong` rơi xuống class attribute vì instance dict không có.

Pseudocode `object.__getattribute__` trong tài liệu mô tả đúng thứ tự này, nhưng **để hiểu, không phải để thuộc**; thứ bạn cần phản xạ là bốn tầng ở trên và định nghĩa data descriptor: *"If an object defines `__set__()` or `__delete__()`, it is considered a data descriptor."*

### 1.5. `property` và `__slots__` — hai thứ quen hóa ra cùng một cơ chế

**property là data descriptor.** Tài liệu: *"Calling `property()` is a succinct way of building a data descriptor that triggers a function call upon access to an attribute."* Hệ quả đo được:

```python
class CoProperty:
    def __init__(self, r):
        self._r = r

    @property
    def r(self):
        return "property:" + str(self._r)


cp = CoProperty(3)
cp.__dict__["r"] = 99
print(cp.r, hasattr(type(CoProperty.r), "__set__"))    # property:3 True
```

Ghi `r` vào `__dict__` của instance là **vô hiệu** — `cp.r` vẫn `property:3`, và `type(CoProperty.r)` có `__set__`. Đó là toàn bộ lời giải cho câu "vì sao `self.x = 1` trong `__init__` của class có property lại gọi setter".

**`__slots__` cũng là descriptor.** Bài 05 đã đo ba sự kiện: class có `__slots__` không có `__dict__`, gán tên ngoài list raise `AttributeError`, và subclass không khai báo `__slots__` thì nhận lại `__dict__`. Cơ chế đứng sau chính là đây — mỗi tên slot trở thành một descriptor đặt trên class:

```python
class CoSlots:
    __slots__ = ("a", "b")


cs = CoSlots()
cs.a = 1
print(hasattr(cs, "__dict__"), cs.a)                     # False 1
try:
    cs.b
except AttributeError as e:
    print(type(e).__name__)                              # AttributeError
```

Chi tiết hình dạng: `type(CoSlots.__dict__["a"]).__name__` trên máy soạn bài là `member_descriptor`. **Đó là CPython implementation detail / observation**, không phải hợp đồng ngôn ngữ — đừng dùng tên đó trong code, và đừng biến nó thành điều kiện test.

### 1.6. Method chỉ là descriptor biết bind

```python
class CoMethod:
    def __init__(self, t):
        self.t = t

    def noi(self):
        return "noi-" + self.t


cm = CoMethod("x")
print(type(CoMethod.noi).__name__, type(cm.noi).__name__)   # function method
print(cm.noi.__self__ is cm, cm.noi.__func__ is CoMethod.noi)   # True True
```

Tài liệu: *"To support automatic creation of methods, functions include the `__get__()` method for binding methods during attribute access. This means that functions are non-data descriptors that return bound methods during dotted lookup from an instance."* Ba hệ quả thao tác được:

1. `CoMethod.noi` là **function trần**; `cm.noi` là **method** đã bind, và chính object đó là chỗ `self` đến (`__self__ is cm`).
2. Vì function là **non-data** descriptor → instance dict **che được** nó. Đã đo: sau `cm.noi = lambda: "bi-che"`, `cm.noi()` trả `"bi-che"` — method bị shadow mà không một lời cảnh báo nào. (Đây cũng là cơ chế khiến `obj.method = ...` trong test là một cách stub hợp lệ.)
3. Ngược lại, gán qua **data descriptor** (property, slot) thì ghi vào dict không ăn — mục 1.4 đã đo.

Không dựa vào `repr` của bound method: nó chứa địa chỉ (`<bound method ... of <... object at 0x…>>`) và **đổi mỗi lần chạy**. So sánh object (`is`) là cách kiểm định được.

### 1.7. `__getattr__` là fallback; `__getattribute__` chặn mọi thứ

```python
class ChiMucLuc:
    def __init__(self):
        self.co = 1

    def __getattr__(self, name):
        return "fallback:" + name


z = ChiMucLuc()
print(z.co, z.khong_san)          # 1 fallback:khong_san
```

Tài liệu về `__getattr__`: *"Called when the default attribute access fails with an AttributeError"* — nó **chỉ** chạy khi tra thông thường đã thất bại; `z.co` không hề chạm tới nó.

`__getattribute__` là chuyện khác: *"Called unconditionally to implement attribute accesses for instances of the class."* — tức nó đứng trước **toàn bộ** machinery descriptor/property. Vì nó chặn cả việc tra `self.__dict__`, tài liệu đưa ra quy tắc an toàn nguyên văn:

> *"In order to avoid infinite recursion in this method, its implementation should always call the base class method with the same name to access any attributes it needs, for example, `object.__getattribute__(self, name)`."*

Ba ca đã đo, xếp từ đúng tới sai:

```python
class CatAnToan:
    def __init__(self, r):
        self._r = r

    @property
    def r(self):
        return "property:" + str(self._r)

    def __getattribute__(self, name):
        return object.__getattribute__(self, name)      # uy quyen day du


class DocDictThang:
    def __init__(self, r):
        self._r = r

    @property
    def r(self):
        return "property-nay-bi-bo-qua"

    def __getattribute__(self, name):
        dung_dich = object.__getattribute__(self, "__dict__")
        return dung_dich.get(name, "khong-co:" + name)  # ❌ co y: bo qua descriptor


print(CatAnToan(3).r)     # property:3
d = DocDictThang(3)
print(d.r, d._r)          # khong-co:r 3
```

- Bản ủy quyền đầy đủ: property **vẫn chạy** (`property:3`) — tức `__getattribute__` không phá machinery nếu bạn gọi đúng `object.__getattribute__`.
- Bản đọc `__dict__` thẳng: `d.r` ra `"khong-co:r"` — **property bị bỏ qua hoàn toàn**, vì đoạn code đó tự làm luôn việc tra cứu. Đây là cái giá thật, và nó giải thích vì sao "tôi chỉ muốn log mọi attribute access" thường kết thúc bằng một class hoạt động sai một cách im lặng.
- Và nếu trong `__getattribute__` bạn viết `self.__dict__.get(...)`: **RecursionError** (đã đo, nổ ngay lập tức vì mỗi lần chạm `self.` lại gọi lại chính nó).

Kết luận sư phạm: bài này dạy bạn **hiểu** `__getattribute__` để đọc lỗi và để biết `__getattr__` an toàn hơn — **không** khuyến nghị thiết kế "chặn mọi thứ". Gần như luôn luôn, cái bạn muốn là `__getattr__` (fallback) hoặc một descriptor tường minh cho đúng một tên.

### 1.8. MRO và `super()`: "cha của tôi" là một cách nói sai

`super()` **không** có nghĩa "gọi class cha". Nó có nghĩa "tiếp tục theo **MRO** của class mà instance đang có". Đo trên một kim cương:

```python
class A:
    def __init__(self):
        print("  A")


class B(A):
    def __init__(self):
        print("  B")
        super().__init__()


class C(A):
    def __init__(self):
        print("  C")
        super().__init__()


class D(B, C):
    def __init__(self):
        print("  D")
        super().__init__()


print([k.__name__ for k in D.__mro__])    # ['D', 'B', 'C', 'A', 'object']
D()
```

Kết quả chạy: chuỗi in ra là `D → B → C → A` — **C được gọi**, mặc dù `B` không biết `C` là gì. `super()` trong `B` tra theo MRO của **`type(self)`** (tức `D`), nên kẻ kế tiếp sau `B` là `C`, không phải `A`.

Giờ đổi một dòng — thay `super()` bằng lời gọi tường minh tới cha:

```python
class A:
    def __init__(self):
        print("  A")


class C(A):
    def __init__(self):
        print("  C")
        super().__init__()


class BGo(A):
    def __init__(self):
        print("  BGo")
        A.__init__(self)                  # ❌ co y: bo qua C


class DGo(BGo, C):
    def __init__(self):
        print("  DGo")
        super().__init__()


DGo()                                     # DGo -> BGo -> A
```

`C` **biến mất** khỏi chuỗi khởi tạo. MRO của `DGo` vẫn là `['DGo', 'BGo', 'C', 'A', 'object']` — kim tự điển đã định sẵn đường đi; chỉ có `A.__init__(self)` là nhảy qua nó. Đây là toàn bộ lý do `super()` tồn tại: nó giữ cho chuỗi **hop tac** (cooperative) khi ai đó thêm một class vào giữa.

Không cần xây mê cung kế thừa để hiểu điều này; một kim cương bốn class là đủ mọi tình huống gặp trong code thật.

### 1.9. Ba chỗ can thiệp lúc tạo class — từ rẻ tới đắt

Ba cách, cùng một nhu cầu ("mọi subclass phải khai báo một marker, và tự ghi tên nó"):

```python
class Nen:
    marks = []

    def __init_subclass__(cls, dan_dau=None, **kw):
        super().__init_subclass__(**kw)
        if dan_dau is None:
            raise TypeError(f"{cls.__name__} thieu dan_dau")
        cls.dan_dau = dan_dau
        Nen.marks.append(dan_dau)


class Con(Nen, dan_dau="X"):
    pass


print(Con.dan_dau, Nen.marks)             # X ['X']
```

```python
def them_ten(cls):
    cls.ten_inh = cls.__name__.lower()
    return cls


@them_ten
class CoDec:
    pass


print(CoDec.ten_inh)                      # codec
```

```python
class Meta(type):
    def __new__(mcls, name, bases, ns):
        cls = super().__new__(mcls, name, bases, ns)
        cls.tu_meta = name.upper()
        return cls


class CoMeta(metaclass=Meta):
    pass


print(CoMeta.tu_meta, type(CoMeta).__name__)     # COMETA Meta
```

Đã đo cả ba. Sự khác nhau không nằm ở quyền năng, mà ở **ai phải nhớ dùng**:

| Cách | Chạy lúc | Ai phải biết | Dùng khi |
|---|---|---|---|
| `__init_subclass__` | tạo subclass | chỉ class cha | bắt subclass khai báo / đăng ký; **đây là lựa chọn mặc định** |
| class decorator | tạo class được trang trí | người viết class đó | biến đổi một class cụ thể, không bắt cả họ |
| metaclass | mọi bước tạo class | **kế thừa cả họ**, và xung đột với metaclass khác | cần kiểm soát quy trình tạo class: namespace, thứ tự, many-instances-of-type |

`Nen` ở trên còn chứng minh phần khó chịu của metaclass mà bạn nên biết trước khi dùng: subclass quên tham số là **TypeError ngay lúc định nghĩa class** (`ConHong thieu dan_dau`), tức lỗi nổ lúc import — rất sớm, nhưng cũng rất toàn cục.

Hai chuyện cuối, mỗi chuyện một dòng, vì bài này dừng ở đó:
- **Metaclass conflict** (đã đo): kế thừa từ class có metaclass `MetaA` mà khai báo `metaclass=MetaB` raise `TypeError: metaclass conflict: the metaclass of a derived class must be a (non-strict) subclass of the metaclasses of all its bases`.
- **`__prepare__`**: hook cho phép namespace của class là một mapping khác `dict`; nằm ngoài phạm vi bài này.

### 1.10. Bảng quyết định — và danh sách để dành

| Triệu chứng | Công cụ đúng |
|---|---|
| "gán attribute lên instance mà `len()`/`+` không đổi" | đặc tính lookup (1.2) — không phải bug |
| cần validate/chuyển đổi **một** thuộc tính | descriptor tường minh cho tên đó (1.3) |
| cần computed attribute, chặn ghi nhầm | `property` (1.5) |
| muốn stub method trong test | hiểu non-data descriptor bị che (1.6) |
| "tra cái gì cũng ra đồ mặc định" | `__getattr__` fallback (1.7) |
| bắt mọi subclass khai báo / tự đăng ký | `__init_subclass__` (1.9) |
| đổi một class cụ thể | class decorator (1.9) |
| kiểm soát cả quy trình tạo class | metaclass (1.9) — và chỉ khi ba cách kia thật sự thiếu |

**Bài này không dùng** (để dành, không cần cho bài tập): `__prepare__`, `abc`/`abstractmethod` (bài 08 đã lý giải vì sao không cần ở tầng chiến lược), `typing.Protocol` và thiết bị `typing`, `dataclass`, `functools.singledispatch`, `functools.cached_property`, `weakref`, nội bộ GC (`gc.collect`, `gc.set_threshold`), `sys.setprofile`/`sys.monitoring`, cơ chế `profile`/`pstats` (thuộc Bài 10), `__slots__` đo bằng byte (Bài 05 đã nói rõ giới hạn của con số đó).

Sợi dây nối hai bài vừa học: Bài 08 dạy *khi nào* một object gọi được là đủ; bài này dạy *vì sao* nó gọi được — vì hàm, method, property, slot đều cùng một kind: descriptor. Bài 10 dùng đúng trục "đo trước khi đoán" của bài này, nhưng với thời gian và bộ nhớ thay vì với cơ chế.
