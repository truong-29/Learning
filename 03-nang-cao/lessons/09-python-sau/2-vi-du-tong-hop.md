# Bài 09 — Ví dụ minh họa tổng hợp

> Track: Nâng cao (Advanced) · Bài 09

Một module, tám khối cơ chế: implicit lookup trên type, descriptor tối thiểu với `__set_name__`, bốn tầng ưu tiên, `property` và `__slots` nhìn từ cùng một chỗ, method binding, `__getattr__` so với `__getattribute__`, MRO và `super()` hop tac, rồi ba cách can thiệp lúc tạo class theo thứ tự rẻ → đắt. Chỉ stdlib, không debug API, không con số byte, không `repr` chứa địa chỉ. Chạy trên CPython 3.11.9 (Windows 10); transcript dưới đây **giống hệt nhau** qua các lần chạy.

Chú ý ngay dòng ** đầu tiên ** của output: `__set_name__` in ra **trước** mọi khối — vì nó chạy lúc `class Hop:` được thực thi, không lúc nào khác. Đó là hint đầu tiên cho cả bài.

```python
# co_che.py
"""Cú pháp ủy quyền cho giao thức: special lookup, descriptor, binding, MRO, class hook.

Chạy:  python co_che.py
"""

# ---------------------------------------------------------------- 1. LOOKUP
class CoDoDai:
    def __init__(self):
        self.data = [1, 2, 3]

    def __len__(self):
        return len(self.data)

    def __add__(self, khac):
        return "class-add"


def do_implicit_lookup():
    print("=== 1. Implicit lookup di tren TYPE, bo qua instance dict ===")
    o = CoDoDai()
    o.__dict__["__len__"] = lambda: 99
    print(" len(o) =", len(o), "| o.__len__() =", o.__len__(),
          "| type(o).__len__(o) =", CoDoDai.__len__(o))
    c = CoDoDai()
    c.__dict__["__add__"] = lambda self, other: "instance-add"
    print(" c + c =", c + c, "| goi no (khong bind) =", c.__add__(c, 1),
          "| goi qua type =", type(c).__add__(c, 1))


# ---------------------------------------------------------------- 2. DESCRIPTOR
class SoChan:
    def __set_name__(self, owner, name):
        self.key = "_" + name
        print(f"  __set_name__: {owner.__name__}.{name} -> luu vao {self.key}")

    def __get__(self, obj, objtype=None):
        if obj is None:
            return "doc-qua-class"
        return getattr(obj, self.key, None)

    def __set__(self, obj, value):
        if not isinstance(value, int):
            raise TypeError("chi nhan int")
        setattr(obj, self.key, value * 2)


class NonData:
    def __get__(self, obj, objtype=None):
        return "non-data"


class Hop:
    so = SoChan()
    cach = NonData()
    thuong = "class-attr"


def do_descriptor():
    print("\n=== 2. Descriptor toi thieu va thu tu uu tien ===")
    h = Hop()
    h.so = 21
    print(" h.so =", h.so, "| Hop.so =", Hop.so, "| instance dict =", sorted(h.__dict__))
    try:
        h.so = "abc"
    except TypeError as e:
        print(" data descriptor chan kieu:", type(e).__name__ + ":", e)

    # du lieu trung ten bi data descriptor thang
    h.__dict__["so"] = 999
    print(" ghi thang vao dict 'so' = 999 -> doc:", h.so)
    # non-data bi instance dict de len
    m = Hop()
    m.__dict__["cach"] = "instance-ghi-de"
    print(" non-data bi de len:", m.cach, "| class attr fallback:", Hop().thuong)


# ---------------------------------------------------------------- 3. PROPERTY / SLOTS
class CoProperty:
    def __init__(self, r):
        self._r = r

    @property
    def r(self):
        return "property:" + str(self._r)


class CoSlots:
    __slots__ = ("a", "b")


def do_property_slots():
    print("\n=== 3. property la data descriptor; __slots__ cung la descriptor ===")
    cp = CoProperty(3)
    cp.__dict__["r"] = 99
    print(" property thang du dict co 'r':", cp.r, "| type(property) co __set__:",
          hasattr(type(CoProperty.r), "__set__"))
    cs = CoSlots()
    cs.a = 1
    print(" slots:", CoSlots.__slots__, "| co __dict__:", hasattr(cs, "__dict__"), "| cs.a =", cs.a)
    print(" loai object cua slot (CPython detail):", type(CoSlots.__dict__["a"]).__name__)
    try:
        cs.b
    except AttributeError as e:
        print(" slot chua gan:", type(e).__name__)


# ---------------------------------------------------------------- 4. BINDING
class CoMethod:
    def __init__(self, t):
        self.t = t

    def noi(self):
        return "noi-" + self.t


def do_binding():
    print("\n=== 4. Method binding: ham tren class la non-data descriptor ===")
    cm = CoMethod("x")
    print(" type(CoMethod.noi) =", type(CoMethod.noi).__name__,
          "| type(cm.noi) =", type(cm.noi).__name__)
    print(" cm.noi.__self__ is cm:", cm.noi.__self__ is cm,
          "| cm.noi.__func__ is CoMethod.noi:", cm.noi.__func__ is CoMethod.noi)
    cm.noi = lambda: "bi-che"
    print(" instance attr de len method:", cm.noi())


# ---------------------------------------------------------------- 5. GETATTR
class ChiMucLuc:
    def __init__(self):
        self.co = 1

    def __getattr__(self, name):
        return "fallback:" + name


class CatAnToan:
    def __init__(self, r):
        self._r = r

    @property
    def r(self):
        return "property:" + str(self._r)

    def __getattribute__(self, name):
        return object.__getattribute__(self, name)


class DocDictThang:
    def __init__(self, r):
        self._r = r

    @property
    def r(self):
        return "property-nay-bi-bo-qua"

    def __getattribute__(self, name):
        dung_dich = object.__getattribute__(self, "__dict__")
        return dung_dich.get(name, "khong-co:" + name)


def do_getattr():
    print("\n=== 5. __getattr__ fallback vs __getattribute__ chan toan bo ===")
    z = ChiMucLuc()
    print(" co san:", z.co, "| khong co san:", z.khong_san)
    print(" uy quyen cho object.__getattribute__ -> property van chay:", CatAnToan(3).r)
    d = DocDictThang(3)
    print(" doc __dict__ thang -> property bi bo qua:", d.r, "| '_r' van lay duoc:", d._r)


# ---------------------------------------------------------------- 6. MRO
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


class BGo(A):
    def __init__(self):
        print("  BGo")
        A.__init__(self)                       # ❌ co y: bo qua C


class DGo(BGo, C):
    def __init__(self):
        print("  DGo")
        super().__init__()


def do_mro():
    print("\n=== 6. MRO va super hop tac ===")
    print(" MRO D:", [k.__name__ for k in D.__mro__])
    print(" D():"); D()
    print(" MRO DGo:", [k.__name__ for k in DGo.__mro__])
    print(" DGo():"); DGo()


# ---------------------------------------------------------------- 7. CLASS HOOKS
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


def them_ten(cls):
    cls.ten_inh = cls.__name__.lower()
    return cls


@them_ten
class CoDec:
    pass


class Meta(type):
    def __new__(mcls, name, bases, ns):
        cls = super().__new__(mcls, name, bases, ns)
        cls.tu_meta = name.upper()
        return cls


class CoMeta(metaclass=Meta):
    pass


def do_hooks():
    print("\n=== 7. Ba cach tac dong vao luc tao class ===")
    print(" __init_subclass__ inject:", Con.dan_dau, "| marks:", Nen.marks)
    try:
        class ConHong(Nen):
            pass
    except TypeError as e:
        print(" subclass thieu dan_dau:", type(e).__name__ + ":", e)
    print(" class decorator:", CoDec.ten_inh)
    print(" metaclass inject:", CoMeta.tu_meta, "| type(CoMeta).__name__ =", type(CoMeta).__name__)


def main():
    do_implicit_lookup()
    do_descriptor()
    do_property_slots()
    do_binding()
    do_getattr()
    do_mro()
    do_hooks()
    print("\n=== 8. Bon bat bien kiem duoc ===")
    o = CoDoDai()
    o.__dict__["__len__"] = lambda: 99
    cp = CoProperty(3)
    cp.__dict__["r"] = 99
    m = Hop()
    m.__dict__["cach"] = "instance-ghi-de"
    print(" implicit di theo type:", len(o) == 3)
    print(" data descriptor thang dict:", cp.r == "property:3")
    print(" non-data bi dict de len:", m.cach == "instance-ghi-de")
    print(" super hop tac di het MRO:", [k.__name__ for k in D.__mro__][:4] == ["D", "B", "C", "A"])
    print("\nOK co_che")


main()
```

### Chạy thật

```bash
python co_che.py
```

```text
  __set_name__: Hop.so -> luu vao _so
=== 1. Implicit lookup di tren TYPE, bo qua instance dict ===
 len(o) = 3 | o.__len__() = 99 | type(o).__len__(o) = 3
 c + c = class-add | goi no (khong bind) = instance-add | goi qua type = class-add

=== 2. Descriptor toi thieu va thu tu uu tien ===
 h.so = 42 | Hop.so = doc-qua-class | instance dict = ['_so']
 data descriptor chan kieu: TypeError: chi nhan int
 ghi thang vao dict 'so' = 999 -> doc: 42
 non-data bi de len: instance-ghi-de | class attr fallback: class-attr

=== 3. property la data descriptor; __slots__ cung la descriptor ===
 property thang du dict co 'r': property:3 | type(property) co __set__: True
 slots: ('a', 'b') | co __dict__: False | cs.a = 1
 loai object cua slot (CPython detail): member_descriptor
 slot chua gan: AttributeError

=== 4. Method binding: ham tren class la non-data descriptor ===
 type(CoMethod.noi) = function | type(cm.noi) = method
 cm.noi.__self__ is cm: True | cm.noi.__func__ is CoMethod.noi: True
 instance attr de len method: bi-che

=== 5. __getattr__ fallback vs __getattribute__ chan toan bo ===
 co san: 1 | khong co san: fallback:khong_san
 uy quyen cho object.__getattribute__ -> property van chay: property:3
 doc __dict__ thang -> property bi bo qua: khong-co:r | '_r' van lay duoc: 3

=== 6. MRO va super hop tac ===
 MRO D: ['D', 'B', 'C', 'A', 'object']
 D():
  D
  B
  C
  A
 MRO DGo: ['DGo', 'BGo', 'C', 'A', 'object']
 DGo():
  DGo
  BGo
  A

=== 7. Ba cach tac dong vao luc tao class ===
 __init_subclass__ inject: X | marks: ['X']
 subclass thieu dan_dau: TypeError: ConHong thieu dan_dau
 class decorator: codec
 metaclass inject: COMETA | type(CoMeta).__name__ = Meta

=== 8. Bon bat bien kiem duoc ===
 implicit di theo type: True
 data descriptor thang dict: True
 non-data bi dict de len: True
 super hop tac di het MRO: True

OK co_che
```

### Bốn điều ví dụ này vừa chứng minh

**Dòng đầu tiên là một kết luận, không phải lỗi trình bày.** `__set_name__: Hop.so -> luu vao _so` in ra trước cả khối 1, tức **trước khi bất kỳ object nào được tạo**. Descriptor biết tên của nó lúc class ra đời — đó là lý do `SoChan` không cần ai truyền `name`, và cũng là lý do `h.so = 21` ghi vào `_so`: `instance dict = ['_so']`, không phải `['so']`.

**Khối 1 và 2 trả lời hai câu "vì sao không ăn".** Vì sao gán `o.__len__ = lambda: 99` mà `len(o)` vẫn 3? Vì `len` tra trên type (`type(o).__len__(o)` cũng ra 3), còn `o.__len__()` — phép gọi tường minh — mới đọc instance dict và ra 99. Vì sao `h.__dict__["so"] = 999` mà `h.so` vẫn 42? Vì `SoChan` có `__set__` nên là **data descriptor**, và data descriptor đứng trên instance dict trong thang ưu tiên. Ngay bên cạnh là cặp đối chứng: `cach` (chỉ có `__get__`) **bị** instance dict che, và `thuong` rơi xuống class attribute.

**Khối 3–5 gộp ba thứ tưởng riêng biệt thành một cơ chế.** `property` thắng `__dict__` vì nó là data descriptor (`type(CoProperty.r) co __set__: True`) — cùng lý do với `SoChan`. `__slots__` không có `__dict__` và chưa gán là `AttributeError` (mục 3 của Bài 05 đã đo ba sự kiện đó; ở đây bạn thấy *cái gì* đứng sau), còn tên loại object `member_descriptor` được in kèm nhãn **CPython detail** — nó là quan sát, không phải hợp đồng. Khối 4 chỉ ra `self` đến từ đâu: `__self__ is cm` và `__func__ is CoMethod.noi` — và vì function là non-data descriptor nên `cm.noi = lambda: ...` che được nó (`bi-che`), không ai báo. Khối 5 là chỗ nguy hiểm nhất của bài: bản ủy quyền `object.__getattribute__` còn để property chạy (`property:3`), bản đọc `__dict__` thẳng thì **xóa** property khỏi bức tranh (`khong-co:r`) trong khi `_r` vẫn lấy được — hỏng hóc hoàn toàn im lặng.

**Khối 6–7 là hai bài toán "ai được chạy".** Kim cương `D(B, C)` in ra `D → B → C → A`: `C` chạy dù `B` không biết `C`, vì `super()` đi theo MRO của `type(self)`. Chỉ cần đổi `super()` trong `B` thành `A.__init__(self)` (khối `DGo`), MRO vẫn y nguyên `['DGo', 'BGo', 'C', 'A', 'object']` nhưng chuỗi in ra là `DGo → BGo → A` — **C bị nhảy qua**, và bug dạng này chỉ lộ ra khi class giữa có trạng thái cần khởi tạo. Ba cách can thiệp lúc tạo class (khối 7) đều chạy được, nhưng chi phí khác nhau ngay ở dòng đầu: `__init_subclass__` bắt cả họ khai báo, và subclass quên là **TypeError lúc import** (`ConHong thieu dan_dau`).

**Khối 8 là cách biến tất cả thành test.** Bốn dòng cuối không so sánh `repr`, không đọc địa chỉ, không đếm byte — chỉ kiểm: `len(o) == 3`, `cp.r == "property:3"`, `m.cach == "instance-ghi-de"`, và MRO bốn phần tử đầu bằng `["D", "B", "C", "A"]`. Đó là những phát biểu vẫn đúng trên mọi bản CPython 3.11, và đó cũng chính là bộ gate mà mục 6.10 của kế hoạch yêu cầu.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
