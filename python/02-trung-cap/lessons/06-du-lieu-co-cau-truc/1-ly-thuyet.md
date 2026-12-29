# Bài 06 — Kiến thức cơ bản

> Track: Trung cấp (Intermediate) · Bài 06

## 📖 1. Kiến thức cơ bản

### 1.1. Hai thế giới, một kênh liên lạc

File là **văn bản**. Biến trong chương trình là **object**: dict, list, tuple, `None`, object của class bạn viết. Ở Bài 10 (Track 01) bạn đã bắc cây cầu đầu tiên: `json.dump` để ghi, `json.load` để đọc. Bài này đi khám phá cây cầu đó **kỹ tới mức nào**, vì hầu hết dữ liệu thật hỏng không phải do cú pháp Python mà do chỗ giao nhau này.

Có hai định dạng văn bản phổ biến, mỗi cái hợp một việc:

| | JSON | CSV |
|---|---|---|
| Hình dạng | một "cây": `{`, `[`, lồng nhau | một "bảng": dòng và cột phẳng |
| Hợp khi | cấu hình, dữ liệu có cấu trúc lồng nhau | bảng có nhiều dòng cùng cột, mở bằng Excel |
| Kiểu dữ liệu | phân biệt số, `true`/`false`, `null` | **chỉ có chuỗi** |
| Module Python | `json` | `csv` |

### 1.2. Bảng chiếu kiểu: chiều đi và chiều về

Tài liệu chính thức của module `json` liệt kê bảng dịch hai chiều. Bản rút gọn:

| Python | JSON | Khi đọc JSON về Python |
|---|---|---|
| `dict` | object `{...}` | `dict` |
| `list`, **`tuple`** | array `[...]` | `list` |
| `str` | string | `str` |
| `int`, `float` | number | `int` / `float` |
| `True` / `False` | `true` / `false` | `True` / `False` |
| `None` | `null` | `None` |
| `set`, object của class | — | (không có) |

Ba hệ quả đã chạy thật (các đoạn về sau trong bài **giả định** bạn đã `import json` hoặc `import csv` ở đầu file — nhắc lại khi cần thiết):

```python
import json

print(json.dumps((1, 2)))            # [1, 2]   — tuple đi, nhưng về KHÔNG còn là tuple
print(json.dumps({1: "a"}))          # {"1": "a"} — key bị ép thành chuỗi
print(json.loads(json.dumps({1: "a"})) == {1: "a"})   # False
```

`TypeError` khi gặp thứ không dịch được:

```python
json.dumps({1, 2})
# TypeError: Object of type set is not JSON serializable
```

Ghi nhớ câu tài liệu nói về key: keys trong JSON **luôn là chuỗi**, nên với dict có key không phải chuỗi thì `loads(dumps(x)) != x`.

### 1.3. `dump`/`load` và `dumps`/`loads`: khác nhau ở chỗ nào

| Hàm | Nhận gì | Trả về gì |
|---|---|---|
| `json.dumps(obj)` | object Python | **chuỗi** |
| `json.loads(s)` | chuỗi (hoặc `bytes`) | object Python |
| `json.dump(obj, f)` | object + file đã mở (có `.write()`) | `None` — ghi thẳng ra file |
| `json.load(f)` | file đã mở (có `.read()`) | object Python |

Nhầm hai cặp này cho lỗi **không** rõ ràng:

```python
# ❌ Sai: json.load cần FILE, ở đây đưa một chuỗi
json.load('{"a": 1}')
# AttributeError: 'str' object has no attribute 'read'
```

```python
# ❌ Sai: json.loads cần CHUỖI, ở đây đưa file đã mở
with open("d1.json", "w", encoding="utf-8") as f:
    f.write('{"a": 1}')

with open("d1.json", encoding="utf-8") as f:
    json.loads(f)
# TypeError: the JSON object must be str, bytes or bytearray, not TextIOWrapper
```

### 1.4. Ba tham số hay dùng (và mặc định của chúng)

```python
d = {"b": 2, "a": 1}
print(json.dumps(d))                        # {"b": 2, "a": 1}     — indent=None: gọn nhất
print(json.dumps(d, indent=2))              # có xuống dòng + 2 space mỗi cấp
print(json.dumps(d, indent=0))              # chỉ xuống dòng, không thụt lề
print(json.dumps(d, sort_keys=True))        # {"a": 1, "b": 2}
```

- `ensure_ascii`: mặc định **`True`** — mọi ký tự ngoài ASCII bị đổi thành `\uXXXX`. Tiếng Việt vì thế an toàn với mọi encoding, nhưng **không đọc được bằng mắt**.
- `indent`: mặc định `None` (gọn nhất). Số nguyên dương = số space; chuỗi (như `"\t"`) = dùng nguyên; `0`/số âm/`""` = chỉ xuống dòng.
- `sort_keys`: mặc định `False`; bật lên để **hai lần ghi cùng dữ liệu cho ra cùng một chuỗi** — hữu ích khi so sánh hoặc lưu vào Git.

Bẫy nối liền: `ensure_ascii=False` + file mở **không** khai báo encoding = hỏng. Trên máy Windows dùng locale `cp1252`, đã chạy thật:

```python
with open("a.json", "w") as f:            # thiếu encoding="utf-8"
    json.dump({"ten": "Ế"}, f, ensure_ascii=False)
# UnicodeEncodeError: 'charmap' codec can't encode character '\u1ebe' ...
```

Đảo lại, **đọc** file UTF-8 mà không khai báo encoding thì nhiều khi **không lỗi** — nó âm thầm trả về chuỗi rác:

```python
with open("utf8.txt", "w", encoding="utf-8") as f:   # ghi đúng UTF-8
    f.write("Phở Ế")

with open("utf8.txt") as f:                           # thiếu encoding
    print(repr(f.read()))    # 'Phá»Ÿ áº¾'  — không báo lỗi gì!
```

### 1.5. `json.JSONDecodeError` — và vì sao Bài 03 liên quan ở đây

```python
try:
    json.loads("{bad}")
except json.JSONDecodeError as e:
    print(type(e).__name__, "|", e)
    print(e.lineno, e.colno)
```

```text
JSONDecodeError | Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
1 2
```

Tài liệu nói rõ: `JSONDecodeError` là **subclass của `ValueError`**. Vì vậy, theo đúng Bài 03:

```python
chuoi = "{bad}"
try:
    json.loads(chuoi)
except ValueError as e:          # bắt lớp cha — vẫn ăn JSONDecodeError
    print(type(e).__name__, "|", e)
```

```text
JSONDecodeError | Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
```

Và `e.lineno` / `e.colno` cho bạn đúng chỗ hỏng — thứ mà thông báo lỗi của `int("abc")` không có.

### 1.6. Object của riêng bạn: hai cách, nên chọn một

*Chú thích một chút về `@staticmethod`*: trong class, method bình thường nhận `self` (object) làm tham số đầu. `@staticmethod` đánh dấu một hàm **thuộc về class nhưng không cần object nào cả** — gọi qua `TenClass.ham(...)`. Còn `@classmethod` nhận **chính class** làm tham số đầu (thường đặt tên `cls`), nên nó dựng đúng class đang gọi, kể cả class con.

```python
class Sach:
    def __init__(self, ten, so_trang):
        self.ten = ten
        self.so_trang = so_trang

    def to_dict(self):
        return {"ten": self.ten, "so_trang": self.so_trang}

    @staticmethod
    def tu_dict(d):
        return Sach(d["ten"], d["so_trang"])        # luôn ra Sach

    @classmethod
    def tu_dict_cls(cls, d):
        return cls(d["ten"], d["so_trang"])         # ra đúng class đang gọi


class SachBaoDam(Sach):
    pass


o = {"ten": "Dế Mèn", "so_trang": 160}
print(type(SachBaoDam.tu_dict(o)).__name__)        # Sach
print(type(SachBaoDam.tu_dict_cls(o)).__name__)    # SachBaoDam
```

Cách chủ động — class tự biết đóng gói mình (dùng `Sach` ở trên):

```python
import json

danh_sach = [Sach("Dế Mèn", 160), Sach("Nhp", 140)]
chuoi = json.dumps([s.to_dict() for s in danh_sach], ensure_ascii=False)
khoi_phuc = [Sach.tu_dict(d) for d in json.loads(chuoi)]
print([s.ten for s in khoi_phuc])      # ['Dế Mèn', 'Nhp']
```

Cách bị động — `default=`: hàm được gọi khi gặp object không dịch được, và **kết quả trả về của nó** sẽ được dịch tiếp:

```python
import json

json.dumps(Sach("Nhp", 140), default=lambda o: o.to_dict(), ensure_ascii=False)
# '{"ten": "Nhp", "so_trang": 140}'
```

Nên chọn `to_dict`/`tu_dict` tường minh cho dữ liệu của bạn; để `default=` cho những chỗ bạn **không kiểm soát** được class (object của thư viện). Nếu không làm gì cả, mặc định là `TypeError`.

### 1.7. CSV: module `csv` không biết kiểu dữ liệu

```python
import csv

with open("hang.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ten", "so_luong", "don_gia"])
    w.writerow(["Ao", 3, 250000])
    w.writerow([None, 1, 2])
```

Ba điều tài liệu nói rõ — và đã chạy để kiểm chứng:
1. **Mỗi hàng đọc về là một `list` các `str`.** Không có chuyển đổi kiểu tự động.
2. Khi ghi, `None` thành **chuỗi rỗng**, mọi giá trị không phải chuỗi bị `str()` hóa.
3. Phải mở file bằng **`newline=""`**. Nếu không, trên nền Windows mỗi lần xuống dòng của CSV (`\r\n`) bị viết thêm một `\r` nữa:

```text
có newline=""       : b'a,b\r\nx,y\r\n'
không newline=""    : b'a,b\r\r\nx,y\r\r\n'
```

Và hậu quả không dừng ở bytes xấu: đọc lại file bị `\r\r\n` bằng đúng chuẩn, bạn nhận **những hàng rỗng xen kẽ**:

```python
# ❌ Cố ý bỏ thiếu newline="" để xem chuyện gì xảy ra
with open("bang.csv", "w", encoding="utf-8") as f:
    csv.writer(f).writerows([["a", "b"], ["x", "y"]])

print(open("bang.csv", "rb").read())
# b'a,b\r\r\nx,y\r\r\n'   — trên Windows, mỗi dòng có thêm một \r

with open("bang.csv", encoding="utf-8", newline="") as f:
    print(list(csv.reader(f)))
# [['a', 'b'], [], ['x', 'y'], []]   — hai hàng rỗng xen kẽ, không báo lỗi
```

Nếu một field có chứa dấu xuống dòng, thiếu `newline=""` còn làm **đổi nội dung field** (`"line1\nline2"` đọc về thành `"line1\r\nline2"`).

### 1.8. Đọc bằng `csv.reader` hay `csv.DictReader`

(Hai đoạn dưới đây dùng lại `import csv` và file `hang.csv` từ mục 1.7 — chúng là một mạch chạy liên tiếp, không phải đoạn độc lập.)

```python
with open("hang.csv", encoding="utf-8", newline="") as f:
    for hang in csv.reader(f):
        print(hang)                 # ['ten', 'so_luong', 'don_gia'] / ['Ao', '3', '250000'] / ...
```

`reader` cho **list**, bạn nhớ cột bằng chỉ số (`hang[1]`). `DictReader` cho **dict** lấy key là tiêu đề:

```python
with open("hang.csv", encoding="utf-8", newline="") as f:
    for dong in csv.DictReader(f):            # dòng đầu bị ăn làm fieldnames
        print(dong["so_luong"])                # '3'  — vẫn là chuỗi!
```

Hai trường hợp biên của `DictReader` (đã chạy):

```text
dư ô   : {'ten': 'Chi', 'so_luong': '5', None: ['thua']}   # phần dư nằm dưới key None
thiếu ô: {'ten': 'Binh', 'so_luong': None}                  # restval mặc định là None
```

Về phía ghi, `DictWriter` **bắt buộc** phải có `fieldnames`, và xử lý key thừa rất gay gắt:

```python
import csv

with open("dudo.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["a", "b"])
    w.writeheader()
    w.writerow({"a": 1})              # OK: cột thiếu được viết rỗng
    w.writerow({"a": 1, "z": 2})      # ❌ ValueError: dict contains fields not in fieldnames: 'z'
```

### 1.9. Bước chuyển kiểu: nơi CSV gặp Bài 03

CSV chỉ có chuỗi, nên mọi con số phải đổi **tay**, và đó là chỗ lỗi thật xảy ra:

```python
def so_hoa(text):
    return int(text)


print(so_hoa("3"))        # 3
so_hoa("")                # ValueError: invalid literal for int() with base 10: ''
so_hoa("2.5")             # ValueError: invalid literal for int() with base 10: '2.5'
```

Theo đúng Bài 03, hai họ sự cố khác nhau phải đi hai nhánh `except` khác nhau:
- `json.JSONDecodeError` / `ValueError` từ bước đổi kiểu → **nội dung hỏng**;
- `FileNotFoundError` → **thiếu file**.

Và đừng chữa bằng `QUOTE_NONNUMERIC` cho nhanh: tùy chọn đó có thật, nhưng nó đổi mọi ô **không có dấu nháy** thành **`float`**, và gặp chữ là nổ — kể cả chữ ở dòng tiêu đề:

```python
import csv

with open("hn.csv", "w", encoding="utf-8", newline="") as f:
    csv.writer(f).writerows([["ten", "so"], ["Ao", 3]])

with open("hn.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.reader(f, quoting=csv.QUOTE_NONNUMERIC))
# ValueError: could not convert string to float: 'ten'
```

Ngay khi không nổ, nó vẫn cho kiểu **khác** với thứ bạn chờ:

```python
import csv

with open("hn2.csv", "w", encoding="utf-8", newline="") as f:
    csv.writer(f, quoting=csv.QUOTE_NONNUMERIC).writerows([["so", "chu"], [3, "Ao"]])

with open("hn2.csv", encoding="utf-8", newline="") as f:
    print(list(csv.reader(f, quoting=csv.QUOTE_NONNUMERIC)))   # [['so', 'chu'], [3.0, 'Ao']]
with open("hn2.csv", encoding="utf-8", newline="") as f:
    print(list(csv.reader(f)))                                  # [['so', 'chu'], ['3', 'Ao']]
```

Số `3` đi qua tùy chọn đó trở về thành `3.0`. Muốn ra số nguyên thật, vẫn phải tự đổi kiểu — tức quay lại đúng hàm `so_hoa` ở trên.

### 1.10. JSON Lines: khi file có hàng triệu object

Định dạng `.jsonl`: **mỗi dòng là một JSON object hoàn chỉnh**, không có `[` bao ngoài.

```python
import json

with open("su_kien.jsonl", "w", encoding="utf-8") as f:
    for su_kien in [{"gui": "An"}, {"gui": "Chi"}]:
        f.write(json.dumps(su_kien, ensure_ascii=False) + "\n")

with open("su_kien.jsonl", encoding="utf-8") as f:
    for so_dong, dong in enumerate(f, start=1):
        print(so_dong, json.loads(dong))
```

```text
1 {'gui': 'An'}
2 {'gui': 'Chi'}
```

Vì sao đáng dùng:
- đọc **từng dòng** — không cần nạp cả file thành một list (Bài 10 Track 01 đã dùng `for dong in f`);
- một dòng hỏng chỉ làm hỏng **dòng đó**, không làm hỏng cả file (khác `json.load`, vốn cần cả file là một JSON hợp lệ);
- thêm dữ liệu = ghi thêm một dòng, không phải đọc–sửa–ghi cả file.

### 1.11. Chọn gì, và kiểm chứng bằng gì

| Việc | Chọn | Vì sao |
|---|---|---|
| Lưu cấu hình lồng nhau | JSON (`indent=2`, `sort_keys=True`) | người dùng đọc được, diff ổn định |
| Bảng dữ liệu phẳng, nhiều dòng | CSV | nhỏ gọn, mở được bằng Excel |
| Nhật ký/su kiện tăng dần theo thời gian | JSON Lines | ghi thêm dễ, hỏng một dòng không sập cả file |
| Object của class bạn viết | `to_dict` + `tu_dict` | round-trip có kiểm soát, không `TypeError` |

Ba câu hỏi kiểm chứng nên tự hỏi với **mọi** dữ liệu đọc từ file:
1. Ô này **kiểu gì** sau khi đọc? (in `type(...)`, đừng đoán)
2. Ghi ra rồi đọc lại có **bằng** bản gốc không? (`==`, và biết rằng tuple/set sẽ làm khác)
3. Nếu file hỏng, lỗi rơi vào **nhánh nào** trong `try/except` của bạn, và người dùng nhận được câu nói gì?

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md)
