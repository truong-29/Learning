# Bài 05 — Lỗi thường gặp

> Track: Trung cấp (Intermediate) · Bài 05

## ⚠️ Lỗi thường gặp

Các mục ở file này cần **nhiều hơn một file** để tái hiện. Nơi nào cần cây thư mục, cây đó được viết ngay trước đoạn code. Đoạn ❌ là **cố ý sai**; đoạn 🔧 là **đúng cú pháp nhưng sai cách tổ chức** — chạy được, và vì chạy được nên nó nguy hiểm hơn.

---

### 1. Đặt tên file trùng một module chuẩn

Cây file:

```text
du_an/
├── random.py        <-- file của bạn
└── chay.py
```

```python
# du_an/random.py
def ty_le():
    return 1
```

```python
# du_an/chay.py
import random

print(random.randint(1, 5))
```

**Triệu chứng:**

```text
AttributeError: module 'random' has no attribute 'randint'
```

**Vì sao sai:** `sys.path` bắt đầu bằng thư mục chứa file đang chạy (mục 1.4), nên `random.py` **của bạn** thắng, và module chuẩn bị che. Python không báo "import trùng" — nó im lặng nạp file của bạn.

**Cách nghĩ để tự sửa:** in ra xem Python thật sự nạp file nào:

```python
import random
print(random.__file__)   # trỏ vào du_an/random.py  => bạn đã tự che nó
```

Đổi tên file (`xu_so_ngau_nhien.py`), **xóa `__pycache__/`** của file cũ, rồi chạy lại.

---

### 2. Chạy `python cua_hang/chay.py` thay vì `python -m cua_hang.chay`

```python
# cua_hang/chay.py
from cua_hang.bao_cao import in_bao_cao   # dòng đầu tiên của file

if __name__ == "__main__":
    in_bao_cao("x", [])
```

**Triệu chứng** (chạy từ thư mục cha của `cua_hang/`):

```text
ModuleNotFoundError: No module named 'cua_hang'
```

**Vì sao sai:** chạy theo **file** thì `sys.path[0]` là `cua_hang/` — thư mục **bên trong** package. Python đi tìm `cua_hang` từ trong đó và không thấy. `python -m` thì khác: nó tra `sys.path` theo **tên module** và thêm thư mục hiện hành vào đầu, nên thấy package.

**Cách nghĩ để tự sửa:** project có package → chạy `python -m package.module`, không kèm `.py`. Nếu buộc phải chạy theo file (debug nhanh), kiểm tra `print(sys.path[0])` để biết Python đang nhìn từ đâu.

---

### 3. 🔧 Code mức ngoài cùng chạy mỗi khi có ai import

```python
# thong_ke.py
DU_LIEU = [12, 5, 7]
print("module thong_ke đã nạp, dữ liệu =", DU_LIEU)   # 🔧 đặt ở top level


def tong():
    return sum(DU_LIEU)


tong()   # 🔧 "chạy thử cho chắc" — cũng chạy khi người khác import
```

```python
# app.py
import thong_ke          # in ra: module thong_ke đã nạp, dữ liệu = [12, 5, 7]
print(thong_ke.tong())
```

**Triệu chứng:** log/`print` xuất hiện ở những chỗ bạn không gọi; import chậm dần; có khi import **lỗi** vì file chưa tồn tại hoặc chưa có dữ liệu.

**Vì sao sai:** `import` là **chạy file** (mục 1.2). Mọi statement ngoài `def`/`class` đều thực thi, và chỉ thực thi ở lần import đầu tiên — nên hành vi "lần đầu tiên thì được, lần sau thì không" rất khó đoán.

**Cách nghĩ để tự sửa:** phần "tự chạy khi file là entry point" nằm trong `if __name__ == "__main__":`. Module chỉ nên chứa **định nghĩa** (hàm, class, hằng số).

---

### 4. Circular import — hai module đòi nhau

```text
vong/
├── __init__.py
├── a.py
└── b.py
```

```python
# vong/a.py
from vong.b import moi


def goi():
    return moi()
```

```python
# vong/b.py
from vong.a import goi


def moi():
    return "ok"
```

```python
import vong.a
```

**Triệu chứng:**

```text
ImportError: cannot import name 'goi' from partially initialized module 'vong.a' (most likely due to a circular import) (...\vong\a.py)
```

`'vong.a'` ở đây là **tên đầy đủ của module đang nạp dở** (package `vong` + module `a`); nếu hai file này nằm rời nhau ngoài thư mục gốc thì Python ghi `'a'`. Cuối dòng còn kèm đường dẫn file — đọc hai chỗ đó là đủ biết vòng lặp nằm giữa cặp file nào.

**Vì sao sai:** `a` đang chạy dở thì nhờ `b`; `b` lập tức quay lại đòi tên `goi` mà `a` chưa kịp tạo (vòng lặp `from ... import <tên>` lấy tên **ngay lúc nạp**).

**Cách nghĩ để tự sửa:** ba bước, theo thứ tự — (1) tách phần cả hai cùng dùng ra `vong/common.py`; (2) đổi **cả hai bên** sang `import vong.a` rồi gọi `vong.a.goi()`: tra tên lúc **gọi** thay vì lúc nạp; (3) nếu vẫn bí, vẽ giấy quan hệ import — mũi tên vòng tròn chính là chỗ cần chia lại module.

Cẩn thận với bước (2): đổi một bên thôi thì **tùy chiều import**, lỗi còn hay hết. Nếu `a` vẫn viết `from vong.b import moi` mà `b` đổi sang `import vong.a`, thì `import vong.a` chạy được nhưng `import vong.b` trước vẫn error y như cũ (đã kiểm chứng cả hai chiều). Muốn chắc, phải bỏ `from <module> import <tên>` ở **cả hai** đầu của vòng tròn — hoặc dùng bước (1), cách duy nhất triệt để.

---

### 5. `from cua_hang import *` rồi tưởng lấy được mọi thứ

```text
cua_hang/
├── __init__.py
└── kho/
    ├── __init__.py
    ├── tam.py        (chứa: GIAM_GIA = 5)
    └── van_chi.py    (chứa: def van_chi(): return 100)
```

```python
# cua_hang/__init__.py
from cua_hang.kho import tam
```

```python
# chay_thu.py
from cua_hang import *

print(tam.GIAM_GIA)     # 5      — tên này có, vì __init__.py đã gắn nó
print(van_chi())        # ❌ NameError — submodule chưa từng được nạp
```

**Triệu chứng:**

```text
NameError: name 'van_chi' is not defined
```

**Vì sao sai:** không có `__all__` thì `from package import *` chỉ lấy **những tên package đang có trong namespace của nó** — ở đây là `tam` (do `__init__.py` import) và `kho`. Nó **không** tự động import toàn bộ module con. Tài liệu chính thức cũng coi dùng `import *` trong code production là bad practice: người đọc không còn cách nào biết một tên đến từ file nào.

**Cách nghĩ để tự sửa:** nếu muốn người dùng viết ngắn, hãy **khai báo tường minh** ngay trong `__init__.py` (hoặc liệt kê `__all__`). Còn ở nơi sử dụng, cứ `from cua_hang.kho.van_chi import van_chi` — rõ nguồn gốc, và không cần `*`.

---

### 6. 🔧 Thư mục không có `__init__.py` — "vẫn chạy", và đó là bẫy

```text
khong_init/
└── sach.py     (chứa: def ham(): return "chay")
```

```python
import khong_init
import khong_init.sach as s

print(s.ham())
print(khong_init.__file__)
```

**Triệu chứng:** in ra `chay` rồi `None`. Không lỗi gì cả — cho tới khi bạn cần `__init__.py` để đặt hằng số chung, hoặc gặp một công cụ/`import *`/package lồng nhau xử lý khác đi.

**Vì sao sai:** đây là *namespace package*: Python 3 cho phép import thư mục trần. Nó hợp lệ, nhưng package kiểu này không có `__file__` (bằng chứng: `None`), không cam kết nội dung `__init__`, và hành vi `import *` khó đoán (xem mục 5).

**Cách nghĩ để tự sửa:** thư mục nào bạn coi là package thì thêm `__init__.py` (dù chỉ có docstring). "Nó chạy mà không cần" ≠ "nó được thiết kế để không cần".

---

### 7. Đặt tên module có dấu gạch ngang, hoặc có khoảng trắng

```python
# ❌ Cú pháp sai ngay ở dòng import
import bao-cao
```

**Triệu chứng:** `SyntaxError: invalid syntax` — Python đọc `bao - cao` là **phép trừ** hai tên, không phải một module.

**Vì sao sai:** tên module phải là một **định danh** Python hợp lệ: chữ, số, `_`, và không bắt đầu bằng số. Dấu gạch ngang không nằm trong đó (kể cả tên thư mục `bao-cao/` thì cũng không import được bằng dấu chấm).

**Cách nghĩ để tự sửa:** file và thư mục dùng chữ thường + gạch dưới (`bao_cao.py`); dấu gạch ngang dành cho tên **phát hành** khi cài bằng `pip` — đó là chuyện khác, bạn sẽ gặp ở bài sau khi làm project.

---

### 8. 🔧 Cài thư viện vào Python của máy vì quên bật `venv`

```text
python -m pip install requests        # cài vào môi trường chung
```

**Triệu chứng:** không có lỗi. Project A cần `requests` bản mới, Project B cần bản cũ; một ngày bạn upgrade và B hỏng. Người khác clone project về không biết phải cài gì.

**Vì sao sai:** `venv` tồn tại để mỗi project có bộ package riêng; tài liệu mô tả nó là môi trường "bán cô lập" — mặc định **không** thấy package của môi trường gốc. Khi không dùng, mọi lần cài đều dồn vào một chỗ.

**Cách nghĩ để tự sửa:** một project = một `venv` (`python -m venv .venv` → kích hoạt → `python -m pip install ...`), và lưu danh sách cần cài vào `requirements.txt` để người khác dựng lại được. Kiểm tra bằng `pip --version`: đường dẫn in ra phải nằm trong `.venv`.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
