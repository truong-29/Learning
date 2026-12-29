# Bài 03 — Kiến thức cơ bản

> Track: Trung cấp (Intermediate) · Bài 03

## 📖 1. Kiến thức cơ bản

### 1.1. Exception cũng là một class

Ở Bài 11 (Track 01) bạn viết `except ValueError:`. Thứ nằm sau `except` không phải một "tên lỗi" trừu tượng — nó là một **class**, và object lỗi bắt được là một **instance** của class đó.

```python
try:
    int("abc")
except ValueError as e:
    print(type(e))            # <class 'ValueError'>
    print(type(e).__name__)   # ValueError
    print(str(e))             # invalid literal for int() with base 10: 'abc'
    print(e.args)             # ("invalid literal for int() with base 10: 'abc'",)
```

Ba cách đọc một object lỗi, mỗi cái dùng cho một việc:
- `type(e).__name__` → ghi log, phân loại;
- `str(e)` → cho người dùng thấy;
- `e.args` → khi bạn tự ném lỗi với nhiều mẩu dữ liệu.

### 1.2. Cây thừa kế: `except` cha bắt luôn `except` con

```python
try:
    int("abc")
except Exception as e:
    print(type(e).__name__)   # ValueError — vẫn bắt được dù không nói ValueError
```

Vì sao? Vì `ValueError` **là một** `Exception`. Cấu trúc (rút gọn, chỉ những nhánh cần nhớ):

```text
BaseException
 ├── SystemExit, KeyboardInterrupt  (hiếm khi bạn bắt)
 └── Exception
      ├── ValueError
      │    └── UnicodeDecodeError
      ├── TypeError
      ├── LookupError
      │    ├── KeyError
      │    └── IndexError
      ├── OSError
      │    └── FileNotFoundError
      ├── ZeroDivisionError
      ├── ArithmeticError, RuntimeError, StopIteration, ...
```

Kiểm chứng bằng chính Python:

```python
print(issubclass(FileNotFoundError, OSError))   # True
print(issubclass(KeyError, LookupError))        # True
print(issubclass(ValueError, LookupError))      # False
```

Hệ quả thực tế: `except OSError:` bắt được `FileNotFoundError` — có khi bạn muốn thế, cũng có khi không.

### 1.3. Thứ tự `except` quyết định số phận

Python chạy các nhánh `except` **theo thứ tự từ trên xuống** và dừng ở nhánh **đầu tiên khớp**.

```python
def mo_file(ten):
    try:
        open(ten)
    except OSError:
        return "loai kho"        # sẽ ăn thịt cả FileNotFoundError
    except FileNotFoundError:
        return "khong tim thay"  # không bao giờ chạy tới

print(mo_file("khong_ton_tai.txt"))   # 'loai kho'
```

Muốn phân biệt riêng `FileNotFoundError`, nó phải đứng **trước** `OSError`. Quy tắc: **cụ thể trước, khái quát sau.**

```python
def mo_file_sua(ten):
    try:
        open(ten)
    except FileNotFoundError:
        return "khong tim thay"
    except OSError:
        return "loai kho khac"

print(mo_file_sua("khong_ton_tai.txt"))   # 'khong tim thay'
```

### 1.4. `raise` — ném lỗi chủ động, và lỗi mặc định của bạn là gì

Track 01 đã dùng `raise ValueError("...")`. Điều ít ai để ý: `ValueError` là lựa chọn **có tính thiết kế**.

| Khi dữ liệu | Dùng |
|---|---|
| Sai **kiểu** hoàn toàn (`len(5)`) | `TypeError` |
| Kiểu đúng nhưng **giá trị** sai (`int("abc")`, số âm vô lý) | `ValueError` |
| Không tìm thấy trong tập hợp (`dict` key, vị trí) | `KeyError` / `IndexError` |
| Phép toán không hợp lệ về toán học (chia 0) | `ZeroDivisionError` |
| File/môi trường hệ thống có vấn đề | `OSError`/`FileNotFoundError` |

Chọn đúng lớp ngay từ đầu giúp người gọi **bắt đúng thứ họ xử lý được** và bỏ qua phần còn lại.

#### Điều kiện ngầm cần nắm trước: giải nén chuỗi cũng raise `ValueError`

Các ví dụ từ đây về sau dùng liên tục kiểu viết:

```python
ten, gia = "Ao,120000".split(",")     # ten='Ao', gia='120000'
```

Đây là **giải nén (unpacking)**: gán một dãy giá trị cho nhiều biến một lượt. Điều kiện bắt buộc là **số lượng phải khớp chính xác**:

```python
a, b = "X".split(",")     # ValueError: not enough values to unpack (expected 2, got 1)
a, b = "1,2,3".split(",") # ValueError: too many values to unpack (expected 2)
```

Cả hai trường hợp đều là **`ValueError`**, cùng lớp với lỗi của `int("abc")`. Đây chính là chỗ bạn cần suy nghĩ khi chọn lớp lỗi ở bảng trên:

| Dữ liệu | Lỗi tự nhiên |
|---|---|
| Dòng **không tách được** thành đúng hai mảnh (thiếu/thừa dấu phân cách) | `ValueError` do giải nén sai số lượng |
| Tách đúng hai mảnh nhưng mảnh thứ hai **không phải số** | `ValueError` do `int()` |
| Mảnh đầu **rỗng** (dòng `",120"` tách ra thành `['', '120']`) | **Không có lỗi tự nhiên** — `""` vẫn là một chuỗi hợp lệ, chỉ dài 0 |

Dòng cuối khác hai dòng đầu ở chỗ: `split()` luôn trả về các **chuỗi**, nên một mảnh rỗng không làm Python phàn nàn gì cả. Nếu **nghiệp vụ** của bạn cấm trường trống thì lỗi phải do chương trình **chủ động** raise — `ValueError`, hoặc một lỗi nghiệp vụ tự đặt như yêu cầu ở Bài tập Trung bình số 1 — chứ không phải lỗi tự nhiên của việc tách chuỗi.

Vì hai dòng đầu cùng là `ValueError`, nếu bạn nhét cả hai phép vào **cùng một** khối `try` thì bạn không còn phân biệt được "cấu trúc dòng sai" với "giá trị sai" — mà đó lại là hai chuyện người dùng cần sửa khác nhau. Tách `try` riêng cho từng bước, như làm ở [ví dụ tổng hợp](2-vi-du-tong-hop.md) và Bài tập Trung bình số 1.

### 1.5. `raise ... from` — làm cho nguyên nhân thành tường minh

Khi bạn bắt một lỗi rồi ném một lỗi **khác** (thường để nói bằng ngôn ngữ nghiệp vụ), nếu không nói gì thêm thì Python chỉ ghi nhận quan hệ "lỗi kia xảy ra rồi lỗi này xảy ra trong lúc đang xử lý" (`__context__`) — traceback vẫn in cả hai, nhưng bằng câu chữ mang tính **tình cờ**, không phải quan hệ nhân quả. `from` biến nó thành quan hệ **có chủ đích** và đưa vào `__cause__`:

```python
def doc_cau_lenh(dong):
    try:
        lenh, gia_tri = dong.split("=")
        return {"lenh": lenh, "gia_tri": int(gia_tri)}
    except ValueError as loi_cu_the:
        raise RuntimeError(f"Dong lenh hong: {dong!r}") from loi_cu_the

try:
    doc_cau_lenh("cache=abc")
except RuntimeError as e:
    print(e)                      # Dong lenh hong: 'cache=abc'
    print(type(e.__cause__).__name__)   # ValueError
```

Hai thứ cần nhớ:

- `e.__cause__` chính là object lỗi gốc.
- Trong traceback thật, Python sẽ in dòng `The above exception was the direct cause of ...` — người đọc biết **lỗi gốc** là gì, dù họ chỉ bắt `RuntimeError`.

`raise ... from None` thì làm ngược lại: **ẩn** nguyên nhân. Dùng khi nguyên nhân nội bộ chỉ gây nhiễu, ví dụ khi bạn đã dịch sang thông báo thân thiện và không muốn lộ `KeyError` bên trong.

```python
def lay(ten, bang_gia):
    try:
        return bang_gia[ten]
    except KeyError:
        raise ValueError(f"Khong co gia cho {ten}") from None
```

### 1.6. Tự định nghĩa exception của ứng dụng

Lỗi của **bạn** nên có tên của **bạn**, để người gọi phân biệt được "chương trình này từ chối dữ liệu" khác với "Python đụng phải chỗ hỏng".

```python
class LoiDuLieu(Exception):
    """Dữ liệu đầu vào không hợp lệ theo quy tắc nghiệp vụ."""

class LoiTruongThieu(LoiDuLieu):
    """Thiếu một trường bắt buộc."""

class LoiGiaTri(LoiDuLieu):
    """Trường có mặt nhưng giá trị sai."""

def kiem_tra(hoa_don):
    if "ten" not in hoa_don:
        raise LoiTruongThieu("thieu truong 'ten'")
    if "so_luong" not in hoa_don:
        raise LoiTruongThieu("thieu truong 'so_luong'")
    if hoa_don["so_luong"] <= 0:
        raise LoiGiaTri(f"so_luong phai duong, nhan duoc {hoa_don['so_luong']}")
    return True
```

Bốn điểm đáng chú ý:

1. **Kế thừa `Exception`** (không phải `BaseException`) — `BaseException` dành cho tín hiệu dừng chương trình.
2. **Tên kết thúc bằng `Error`** trong tiếng Anh, hoặc `Loi...` trong tiếng Việt — để phân biệt với class dữ liệu thường.
3. Class rỗng chỉ cần docstring, **không cần `pass`** nếu đã có docstring; `pass` chỉ cần khi thân hoàn toàn trống.
4. Vì `LoiTruongThieu` và `LoiGiaTri` cùng là con của `LoiDuLieu`, người gọi có thể bắt **một** lần cho cả hai.

*Tiếp nối ba class và hàm `kiem_tra` vừa viết ở trên — đoạn dưới **không chạy độc lập** nếu thiếu phần đó.*

```python
try:
    kiem_tra({"so_luong": -2, "ten": "Ao"})
except LoiDuLieu as e:
    print(type(e).__name__, "->", e)   # LoiGiaTri -> so_luong phai duong, nhan duoc -2
```

### 1.7. Bắt hẹp, và vì sao `except: pass` nguy hiểm

```python
# ❌ Cố ý sai: nuốt mọi lỗi, kể cả lỗi bạn viết sai tên biến
# try:
#     cong_a(hai_so)
# except Exception:
#     pass
```

Ba mức độ, từ tệ tới ổn:

| Cách viết | Hệ quả |
|---|---|
| `except:` (không có lớp) | Bắt **cả `KeyboardInterrupt`/`SystemExit`** → người dùng không thoát được. Tránh tuyệt đối. |
| `except Exception: pass` | Chương trình "chạy được" nhưng hỏng trong im lặng; lỗi chính tả, `NameError`… đều bị ẩn. |
| `except LoiGiaTri as e:` rồi xử lý/thông báo | Đúng: chỉ nhận thứ bạn lường trước, và có dấu vết. |

Nguyên tắc: **chỉ bắt những lỗi bạn biết cách đối xử với nó.** Cái còn lại nên đi lên cho chương trình dừng, kèm traceback trung thực.

### 1.8. `else` và `finally` — hai vai trò khác nhau

```python
def doc_so(ten_file):
    try:
        f = open(ten_file)
    except FileNotFoundError:
        return None
    else:                      # chạy khi try KHÔNG lỗi
        try:
            return int(f.read().strip())
        finally:
            f.close()          # luôn đóng, dù đọc thành công hay lỗi
```

- `else`: đặt phần việc **chỉ nên làm khi không có lỗi**. Đặt nó trong `try` sẽ dễ bắt nhầm lỗi của chính phần đó.
- `finally`: dọn dẹp — chạy trong **mọi** nhánh, kể cả khi có `return` hay một lỗi mới được ném.

Điểm tinh vi cần biết: `finally` chạy **sau** `return` của `try` nhưng **trước** khi hàm thực sự kết thúc. Nếu `finally` cũng có `return`, nó là `return` được dùng — còn `return` trong `try` bị vứt. Vì vậy **đừng viết `return` trong `finally`**.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md)
