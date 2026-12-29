# Bài 05 — Kiến thức cơ bản

> Track: Trung cấp (Intermediate) · Bài 05

## 📖 1. Kiến thức cơ bản

### 1.1. Một file chạm trần ở đâu

Ở Track 01 bạn viết một file cho mỗi bài tập. Tới Bài 04, một file đã chứa: class cha, class con, exception riêng, vài hàm tiện ích. Sang dự án thật (Bài 12), con số đó là 300–500 dòng.

Vấn đề của file dài không phải "nó dài", mà là ba chuyện:
- **tìm**: bạn sửa `tinh_tong()` và không biết nó nằm ở dòng nào;
- **trùng tên**: hai tính năng khác nhau cùng cần một hàm `doc_du_lieu()`;
- **không dùng lại được**: muốn lấy phần thống kê sang project khác, bạn phải copy cả 300 dòng.

**Module** là lời giải: một file `.py` = một module = một cái hộp có tên, bên trong chứa hàm/biến/class. Muốn dùng, bạn **import** nó bằng tên.

### 1.2. `import` thực sự làm gì

Bạn đã dùng `import json` từ Bài 10 (Track 01) mà không hỏi nó làm gì. Khi viết `import ten_module`, Python làm ba việc theo thứ tự:

1. **tìm** file module (mục 1.4);
2. **chạy toàn bộ file đó từ trên xuống dưới** — nhưng chỉ lần đầu;
3. **gắn tên module** vào phạm vi hiện tại, để bạn gọi `ten_module.ten_ham()`.

Bằng chứng cho bước 2:

```python
# module_mot.py
print("module_mot vừa được chạy")

def gap(x):
    return x * 2
```

```python
# chay.py
import module_mot      # in: module_mot vừa được chạy
import module_mot      # không in gì thêm
print(module_mot.gap(3))            # 6
```

Lần import thứ hai **không chạy lại** file: Python đã cất module trong `sys.modules` và dùng lại. Vì vậy *mọi code nằm ở mức ngoài cùng (top level) của một module sẽ chạy khi module được import* — đây là nguồn của vài lỗi ở mục 1.5 và [Lỗi thường gặp](3-loi-thuong-gap.md) số 3.

Module cũng là một object, có thuộc tính:

```python
import module_mot
print(module_mot.__name__)   # module_mot
```

Bạn đã quen kiểu này: ở Bài 03 bạn in `type(e).__name__` để biết lỗi thuộc class nào. Cùng một ý — object có thuộc tính tên.

### 1.3. Bốn kiểu import

Giả sử module `tien_ich.py` có hai hàm `tinh_tong(*so)` và `lam_tron(x)`.

| Kiểu viết | Gọi như thế nào | Dùng khi |
|---|---|---|
| `import tien_ich` | `tien_ich.tinh_tong(1, 2)` | mặc định; nhìn đâu cũng biết hàm đến từ đâu |
| `import tien_ich as tv` | `tv.tinh_tong(1, 2)` | tên module dài, hoặc cần tránh trùng tên đang có |
| `from tien_ich import tinh_tong` | `tinh_tong(1, 2)` | chỉ dùng **một** tên, nhiều lần |
| `from tien_ich import *` | `tinh_tong(1, 2)` | gần như không bao giờ (xem dưới) |

`from ... import *` chỉ lấy những tên mà module **khai báo là public**: nếu module (hoặc `__init__.py` của package) định nghĩa danh sách `__all__` thì chỉ những tên trong đó được lấy; nếu không, nó lấy các tên không bắt đầu bằng `_` — và **không** tự động lấy toàn bộ module con. Tài liệu Python chính thức nói thẳng rằng dùng nó trong code production là bad practice: người đọc (và chính bạn tuần sau) không còn cách nào biết `tinh_tong` đến từ file nào.

Quy tắc thực dụng: **`import module` là mặc định**; đổi sang `from module import ten` khi bạn thấy mình gõ tên module quá nhiều trong một file.

### 1.4. Python tìm file module ở đâu

Theo tài liệu chính thức, khi gặp `import spam`, Python tìm theo thứ tự: **module dựng sẵn (built-in)** → rồi tìm file `spam.py` trong danh sách thư mục ở `sys.path`. `sys.path` được khởi tạo từ:

1. thư mục **chứa file script bạn chạy** (nếu bạn không chạy file nào thì là thư mục hiện hành);
2. biến môi trường `PYTHONPATH` (nếu có);
3. các thư mục mặc định theo nơi cài Python — gồm `site-packages`, nơi `pip` cài package vào.

Chạy thử để thấy phần tử đầu tiên thay đổi theo cách bạn chạy:

```python
import sys
print(sys.path[0])
```

```text
python -c "import sys; print(sys.path[0])"   -> ''          (nghĩa là: thư mục hiện hành)
python du_an/chay.py                          -> '...\du_an'  (thư mục chứa du_an/chay.py)
```

Hai hệ quả hay gặp nhất:
- `sys.path[0]` là thư mục **chứa file**, không phải thư mục bạn đang đứng trong terminal.
- Vì thư mục script đứng **đầu tiên**, một file của bạn tên `random.py` sẽ **che** module chuẩn `random` (xem [Lỗi thường gặp](3-loi-thuong-gap.md) số 1).

Khi không tìm thấy, bạn nhận `ModuleNotFoundError`:

```python
import khong_co_o_day   # ModuleNotFoundError: No module named 'khong_co_o_day'
```

Nối lại Bài 03: `ModuleNotFoundError` **là một** `ImportError`, và `ImportError` **là một** `Exception`. Nên `except ImportError:` bắt được cả hai.

### 1.5. `if __name__ == "__main__":`

Cùng một file có thể được dùng theo hai cách: **chạy trực tiếp** (`python file.py`) hoặc **bị import** (`import file`). Python phân biệt bằng biến `__name__`:

```python
# so_dong.py
print("so_dong __name__ =", __name__)

def cong(a, b):
    return a + b
```

```python
# chay.py
import so_dong

print("chay __name__ =", __name__)
```

```text
python so_dong.py   -> so_dong __name__ = __main__
python chay.py      -> so_dong __name__ = so_dong
                       chay __name__ = __main__
```

File được chạy trực tiếp mang tên `__main__`; file bị import mang tên của chính nó. Do đó:

```python
# tinh_luy.py
def tong(danh_sach):
    return sum(danh_sach)

if __name__ == "__main__":
    print(tong([1, 2, 3]))    # chỉ in khi chạy: python tinh_luy.py
```

Đây chính là cách tài liệu mô tả để một file "vừa dùng được như script, vừa import được như module": phần code chỉ nên chạy khi file là entry point được đặt trong khối guard, và nó **không** chạy khi file chỉ được import.

### 1.6. Package: thư mục có tên

**Package** là một thư mục module, địa chỉ bằng dấu chấm. Muốn Python coi thư mục là package, thêm file `__init__.py` (có thể rỗng).

```text
cua_hang/
├── __init__.py
├── chay.py                  # entry point: python -m cua_hang.chay
├── bao_cao.py
└── kho/
    ├── __init__.py
    ├── dang_ky.py
    └── van_chi.py
```

```python
import cua_hang.kho.dang_ky            # rồi gọi cua_hang.kho.dang_ky.them(...)
from cua_hang.kho import van_chi       # tương đương, ngắn hơn
from cua_hang.bao_cao import in_ra     # lấy một tên
```

Hai điều cần nhớ:
- `__init__.py` của package **được chạy khi package được import** — kể cả khi bạn chỉ import một module con bên trong. Nó là chỗ hợp lý để định nghĩa những thứ "của cả package", nhưng không nên làm việc nặng ở đó.
- Trên Python 3, một thư mục **không** có `__init__.py` vẫn có thể import được như *namespace package*. Nghĩa là quên `__init__.py` **không chắc** sinh ra lỗi — nhưng đừng dựa vào: package kiểu đó không đảm bảo có `__file__` (bằng chứng: `import` một package kiểu này cho `__file__` là `None`), và `from package import *` không lấy những gì bạn tưởng. Cách an toàn: thư mục nào là package thì có `__init__.py`.

### 1.7. Đặt tên: ba quy tắc sống còn

| Quy tắc | Vì sao |
|---|---|
| Tên module: chữ thường, gạch dưới (`bao_cao.py`) | đó là một **định danh** Python |
| **Không** dùng dấu gạch ngang | `import bao-cao` là **`SyntaxError: invalid syntax`** — Python đọc `bao - cao` (phép trừ), không phải một cái tên |
| **Không** đặt trùng tên module chuẩn (`random.py`, `json.py`, `test.py`) | file của bạn nằm đầu `sys.path`, nên nó **che** module chuẩn |

Thêm một thói quen nên có từ bây giờ: `print(module.__file__)` cho biết Python **thực sự** nạp file nào. Khi có lỗi kiểu "module có mà hàm không thấy", đây là câu trả lời nhanh nhất.

### 1.8. `venv` và `pip`: môi trường của riêng một dự án

Mỗi project có thể cần phiên bản thư viện khác nhau. Cài mọi thứ vào một chỗ (Python của máy) thì hai project sẽ **đánh nhau**. Tài liệu chính thức gọi `venv` là môi trường "bán cô lập" (*semi-isolated*): mặc định nó không nhìn thấy package của môi trường gốc, chỉ những gì bạn cài **trong** nó.

```text
python -m venv .venv
```

Kích hoạt (đúng lệnh khác nhau theo hệ điều hành — lấy nguyên theo tài liệu):

| Hệ điều hành / shell | Lệnh kích hoạt |
|---|---|
| Windows, cmd.exe | `.venv\Scripts\activate.bat` |
| Windows, PowerShell | `.venv\Scripts\Activate.ps1` |
| bash / zsh (Linux, macOS) | `source .venv/bin/activate` |

Sau đó cài package **bằng chính Python của môi trường đó**:

```text
python -m pip install ten_package
```

Kiểm chứng nhanh rằng bạn đang ở trong venv: `sys.prefix != sys.base_prefix` cho `True`, và `pip --version` trỏ vào `.venv` chứ không vào thư mục cài Python chung.

`requirements.txt` **không** phải khái niệm của ngôn ngữ Python — nó là quy ước của `pip`: một file ghi danh sách package cần có, để người khác chạy `python -m pip install -r requirements.txt` và dựng lại đúng môi trường. Muốn sinh nó: `pip freeze > requirements.txt`.

### 1.9. `python -m` khác `python du_an/chay.py` ở đâu

`python -m ten_module` tra `sys.path` để tìm module rồi chạy nó **với `__name__` là `"__main__"`**; tham số là **tên module**, nên **không** viết phần mở rộng `.py`. Chạy một package bằng `-m` sẽ exec module `__main__` bên trong package đó.

Khác biệt thực tế, đã chạy:

```text
python cua_hang/chay.py    -> ModuleNotFoundError: No module named 'cua_hang'
python -m cua_hang.chay    -> chạy đúng
```

Lý do: khi chạy theo file, `sys.path[0]` là **`cua_hang/`**, nên `import cua_hang...` không thấy gì. Khi chạy `-m`, Python thêm **thư mục hiện hành** vào đầu `sys.path`, rồi tự tìm package. Kết luận nên thành thói quen: **project có package thì chạy bằng `python -m <package>.<module>`**.

### 1.10. Circular import — hai module đòi nhau

`a.py` viết `from b import moi`, `b.py` viết `from a import goi`. Chạy `import a`:

```text
ImportError: cannot import name 'goi' from partially initialized module 'a' (most likely due to a circular import) (...\a.py)
```

`'a'` ở đây là **tên module đang nạp dở**, và cuối dòng còn kèm đường dẫn file — đọc hai chỗ đó là đủ biết vòng lặp nằm giữa cặp file nào.

Hiểu bản chất theo mục 1.2: import là **chạy file**. Khi `a` đang chạy dở để nạp `b`, thì `b` quay lại đòi một tên mà `a` chưa kịp tạo ra.

Ba đường ra, theo thứ tự nên thử:
1. **Tách phần chung ra module thứ ba** (`a` và `b` cùng import `c`) — thường đây là dấu hiệu hai phần việc đang bị nhồi chung.
2. **Import cả module thay vì import tên**: `import b` rồi gọi `b.moi()`. Tên được tra lúc **gọi**, không phải lúc **nạp**, nên vòng lặp nới được. Nhưng chỉ đổi **một** bên thì chưa chắc hết: đã kiểm chứng trường hợp `a` vẫn dùng `from b import moi` — `import a` chạy, còn `import b` vẫn lỗi như cũ. Muốn chắc phải đổi **cả hai** đầu của vòng tròn.
3. **Di chuyển `import` vào trong hàm** — chỗ cuối cùng nên dùng; nó hết lỗi nhưng cũng che mất quan hệ phụ thuộc thật.

### 1.11. Bảng quyết định nhanh

| Tình huống | Quyết định |
|---|---|
| File có > 1 chủ đề, hoặc một hàm cần dùng ở 2 nơi | tách module |
| Hai module cần nhau hai chiều | tách module thứ ba (1.10) |
| Code vừa chạy khi import vừa chạy khi script | đặt vào `if __name__ == "__main__":` |
| Dự án có > 1 package / có thư viện ngoài | `venv` + `requirements.txt` |
| Cần viết `from x import *` | dừng lại, viết `import x` |

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md)
