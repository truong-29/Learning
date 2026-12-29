# Bài 12 — Lỗi thường gặp

> Track: Nâng cao (Advanced) · Bài 12

Chín lỗi dưới đây đều **không làm dự án crash**. Đó là lý do chúng sống sót qua lần chạy đầu tiên: mỗi lỗi đổi một **hợp đồng** (ai raise, in ra gì, mã nào, thứ tự nào) mà không đổi kết quả trên ví dụ bạn đang test. Mọi transcript in ra là boolean, số đếm hoặc tuple.

---

### 1. coi "không có kết quả" là một exception

Truy vấn không khớp là **một kết quả hợp lệ**. Nhầm nó với lỗi dữ liệu là khởi đầu của một CLI có mã exit vô nghĩa.

```python
chi_muc = {"dieu": {"a": [0], "b": [0, 4]}, "phoi": {"a": [1], "b": [1, 5]}}

def va(cm, cac_tu):
    chung = None
    for tu in cac_tu:
        chung = set(cm.get(tu, {})) if chung is None else (chung & set(cm.get(tu, {})))
    return chung or set()

print("truy van hop le, khong trung:", sorted(va(chi_muc, ["khong", "co"])))
try:
    print("tra bang []:", chi_muc["khong"])
except KeyError as e:
    print("KeyError:", e)
```

```text
truy van hop le, khong trung: []
KeyError: 'khong'
```

`set(cm.get(tu, {}))` trả rỗng — đó là **hợp đồng nghiệp vụ**. `chi_muc[tu]` raise — đó là **lỗi chương trình**. Cùng một câu hỏi "term này có ai không", hai số phận khác nhau, và dự án phải chọn một cách có ý thức ở đúng lớp: lớp nào tra cứu, lớp nào báo lỗi.

### 2. Dựng lại một danh sách trong vòng lặp để kiểm tra "có hay không"

```python
DA_DIEM = ["d1", "d2", "d3", "d4"]
POSTINGS = ["d1", "d4", "d7", "d2"]

vet_can = 0
for d in DA_DIEM:
    if d in list(POSTINGS):
        vet_can += 1

bang = set(POSTINGS)
tra_bang = 0
for d in DA_DIEM:
    if d in bang:
        tra_bang += 1
    tra_bang += 0

print("cung ket qua:", [d for d in DA_DIEM if d in list(POSTINGS)]
      == [d for d in DA_DIEM if d in bang])
print("so lan go `list(...)`: 4 lan 4 phan tu =", 4 * 4, "con `set` duyet 4 lan:", 4)
```

```text
cung ket qua: True
so lan go `list(...)`: 4 lan 4 phan tu = 16 con `set` duyet 4 lan: 4
```

`list(POSTINGS)` **bên trong** vòng lặp là hình phạt `O(n)` trả bốn lần cho một câu hỏi `O(1)`. Đây chính là `dem_nhay` của Bài 10 và cái bẫy `s = s + "x"` của Bài 01 mục 1.7 — cùng một lỗi, giờ xuất hiện ở vai trò mới: **thiết kế** chứ không phải vô tình. Và `set` chỉ rẻ ở **từng phép tra**; nó không biến một chuỗi nhiều phép tra thành một giao dịch nguyên tử (điều Bài 06 mục 1.7 đã cảnh báo cho `deque`).

### 3. Quên `sort_keys`, rồi tin rằng "dict đã có thứ tự nên khỏi cần"

```python
import json

a = {"dieu": {"a": [0]}, "phoi": {"b": [1]}}
b = {"phoi": {"b": [1]}, "dieu": {"a": [0]}}
print("hai dict bang nhau:", a == b)
print("khong sort_keys:", json.dumps(a) == json.dumps(b))
print("co sort_keys   :", json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True))
```

```text
hai dict bang nhau: True
khong sort_keys: False
co sort_keys   : True
```

`==` trên dict **không** nhìn thứ tự; `json.dumps` thì có. Hai bản dựng cùng nội dung nhưng khác thứ tự chèn (vì một bản đi qua `set`, một bản đi theo thứ tự file) cho ra **hai chuỗi khác nhau**. Bài 06 Track 02 mục 1.4 đã nói vì sao `sort_keys` tồn tại; ở dự án này nó là điều kiện để báo cáo **tái lập được**, không phải một tham số "cho đẹp".

### 4. Nghĩ rằng `sort_keys` sắp được mọi thứ

```python
import json

bao_cao = {"tai_lieu": ["zeta", "alpha"], "chi_muc": {"b": 1, "a": 2}}
print(json.dumps(bao_cao, sort_keys=True, ensure_ascii=False))
```

```text
{"chi_muc": {"a": 2, "b": 1}, "tai_lieu": ["zeta", "alpha"]}
```

`sort_keys` sắp **key của dict**, mọi cấp. Nó **không đụng tới array**: `"zeta"` vẫn trước `"alpha"`. Nên thứ tự của mọi danh sách trong báo cáo là **quyết định thiết kế** của bạn — hoặc sắp tường minh khi dựng, hoặc thừa nhận đó là "thứ tự nguồn". Dự án này chọn sắp tường minh ở chỗ nào thì phải ghi ở chỗ đó, và test phải giữ nó.

### 5. In ở hai tầng, hoặc tính ở tầng sai

```python
import io


def xep_hang(ket):
    return sorted(ket.items(), key=lambda x: (-x[1], x[0]))


def lenh_tim_trung_hap(ket, out):
    for ten, so_lan in xep_hang(ket):
        print("%s %d" % (ten, so_lan))
        out.write("%s %d\n" % (ten, so_lan))
    return 0


buf = io.StringIO()
ma = lenh_tim_trung_hap({"a": 2, "b": 1}, buf)
print("ma:", ma, "| van ban thu duoc:", repr(buf.getvalue()))
```

```text
a 2
b 1
ma: 0 | van ban thu duoc: 'a 2\nb 1\n'
```

Hai đường ra cho cùng một nội dung: test chỉ nhìn thấy `buf`, còn người dùng nhìn thấy cả `buf` **lẫn** stdout. Hợp đồng của Bài 12 Track 02 là một chiều duy nhất: **`thuc_thi` trả `(ma, van_ban)` và không in gì**; `main()` là biên duy nhất chạm `print`. Một dòng `print` đặt nhầm tầng là một dòng mà test không bao giờ chạy tới.

### 6. `except Exception` "cho an toàn"

```python
class DuLieuHong(Exception):
    pass


def doc(path):
    if path == "hong":
        raise DuLieuHong("ban ghi thieu truong")
    if path == "mat":
        raise FileNotFoundError(path)
    return [path]


for path in ("ok", "hong", "mat"):
    try:
        ket = doc(path)
        print(path, "-> 0", ket)
    except DuLieuHong as e:
        print(path, "-> 1", e)
    except Exception:
        print(path, "-> 1 (bi nuot)")

print("---- neu gop ca hai lop ----")
for path in ("ok", "hong", "mat"):
    try:
        print(path, "-> 0", doc(path))
    except Exception as e:
        print(path, "-> 1", type(e).__name__)
```

```text
ok -> 0 ['ok']
hong -> 1 ban ghi thieu truong
mat -> 1 (bi nuot)
---- neu gop ca hai lop ----
ok -> 0 ['ok']
hong -> 1 DuLieuHong
mat -> 1 FileNotFoundError
```

Bản trên bắt `Exception` **sau** khi đã bắt `DuLieuHong`, và kết quả là `FileNotFoundError` — một sự cố môi trường thật — bị viết thành nghiệp vụ. Bản dưới còn tệ hơn: nó gộp cả ba số phận vào một mã. Bài 03 Track 02 mục 1.7 đã nói nguyên tắc: **chỉ bắt những lỗi bạn biết cách đối xử với nó**. `FileNotFoundError` không phải một nghiệp vụ để trả lời; nó là biên ngoài, và để nó nổi lên là một quyết định thiết kế.

### 7. Dispatch bằng `if`/`elif`, rồi thêm chế độ mới mà quên một nhánh

```python
CHIEN_LUOC = {"va": 1, "hoac": 2, "chinh_xac": 3}


def dispatch_registry(che_do):
    return CHIEN_LUOC[che_do]


def dispatch_nhanh(che_do):
    if che_do == "va":
        return 1
    if che_do == "hoac":
        return 2
    return None


print("registry, che_do la:", end=" ")
try:
    dispatch_registry("tim_gan_gan")
except KeyError as e:
    print("KeyError:", e)
print("if/elif, che_do la:", dispatch_nhanh("tim_gan_gan"))
print("if/elif, sau khi them che do moi:", dispatch_nhanh("chinh_xac"))
```

```text
registry, che_do la: KeyError: 'tim_gan_gan'
if/elif, che_do la: None
if/elif, sau khi them che do moi: None
```

Chuỗi `if` âm thầm trả `None` cho một chế độ **có thật** (`chinh_xac`) — loại lỗi chỉ lộ ra khi người dùng gọi đúng cờ đó, và `None` đi vào `xep_hang` thì thành kết quả rỗng, tức **trông như "không có kết quả"** (lỗi số 1 quay lại đòi nợ). Registry thì raise `KeyError` ngay, và Bài 08 mục 1.7 đã cho cách biến nó thành lỗi miền có tên, với `__cause__` còn nguyên.

### 8. Dựng thêm một cấu trúc cho một nhu cầu ba dòng

Nhu cầu: "tìm theo tiền tố". Phản xạ thường gặp: "vậy phải có cây tiền tố". Hãy nhìn xem dữ liệu **đã** chứa gì:

```python
chi_muc = {"dieu": {0: 1}, "phoi": {0: 1}, "kho": {1: 1}, "khoan": {2: 1}, "lich": {3: 1}}
cac_term = sorted(chi_muc)
print("term da sap san:", cac_term)
print("moi term deu bat dau bang chinh no:",
      all(t.startswith(t[:2]) for t in cac_term))
print("so term:", len(cac_term), "| khong can them bat cu cau truc nao khac")
```

```text
term da sap san: ['dieu', 'kho', 'khoan', 'lich', 'phoi']
moi term deu bat dau bang chinh no: True
so term: 5 | khong can them bat cu cau truc nao khac
```

`sorted(chi_muc)` đã là một **danh sách term đã sắp**, sinh ra từ chính chỉ mục đang có, tốn một lần `O(T log T)` khi cần. Thêm một cấu trúc song song nghĩa là thêm một **bất biến thứ hai** phải giữ mỗi lần chỉ mục đổi — và hai nơi phải sửa đồng thời mãi mãi. Đây là bài học "thêm hình thức phải trả giá" của Bài 08, áp dụng cho cấu trúc dữ liệu thay vì cho class.

### 9. Test CLI bằng cách bắt stdout

```python
import io


def thuc_thi(argv):
    return (0, "da nap 6 tai lieu\n") if argv[0] == "dap-mo" else (1, "khong co\n")


def main_in_va_thoat(argv, out):
    ma, van_ban = thuc_thi(argv)
    out.write(van_ban)
    return ma


buf = io.StringIO()
ma = main_in_va_thoat(["dap-mo"], buf)
print("ma:", ma, "| noi dung:", repr(buf.getvalue()))
print("assert truc tiep tren tuple, khong can bat stdout:",
      thuc_thi(["tim", "--tu", "abc"]) == (1, "khong co\n"))
```

```text
ma: 0 | noi dung: 'da nap 6 tai lieu\n'
assert truc tiep tren tuple, khong can bat stdout: True
```

Nếu `thuc_thi` đã trả `(ma, van_ban)`, thì test bắt stdout là **một tầng nghi thức thừa**: nó buộc test phụ thuộc vào chỗ nào in ra, và làm test đỏ khi bạn đổi format trình bày chứ không đổi hành vi. Dự án này không dùng `capsys` hay `capfd` — không phải vì chúng sai, mà vì hợp đồng `(ma, van_ban)` đã được chọn ở Bài 12 Track 02 để **không cần** chúng. Chỗ duy nhất in ra là `main()`, và test `main` thì kiểm `SystemExit` kèm mã.
