# Bài 10 — Kiến thức cơ bản

> Track: Trung cấp (Intermediate) · Bài 10

## 📖 1. Kiến thức cơ bản

### 1.1. Khi nào `re` là công cụ đúng, khi nào là thừa

Bốn việc sau **không cần regex**, và dùng regex cho chúng chỉ làm người đọc chậm lại:

| Việc | Dùng |
|---|---|
| "chuỗi này có chứa `x` không" | `"x" in s` |
| "tách theo một ký tự cố định" | `s.split(";")`, `s.splitlines()` |
| "bắt đầu / kết thúc bằng…" | `s.startswith("DON-")`, `s.endswith(".vn")` |
| "thay một đoạn cố định" | `s.replace("old", "new")` |

Regex bắt đầu có giá trị khi điều kiện viết bằng **hình dạng** chứ không bằng **nội dung**: "bốn chữ số, dấu gạch, bốn chữ số", "khoảng trắng bao nhiêu cũng được", "số điện thoại di động". Bài này học phần đó, và giữ thói quen hỏi "phải chăng `str` làm được?" trước mỗi mẫu.

### 1.2. Raw string không phải tùy chọn

Mẫu regex là **chuỗi Python** trước khi là regex. Dấu `\` bị Python ăn mất ở tầng chuỗi:

```python
import re
print(repr("\b"), len("\b"))        # '\x08' 1   <- ký tự backspace, không phải \b
print(re.findall(r"\bcat\b", "a cat"))   # ['cat']
print(re.findall("\bcat\b", "a cat"))    # []  <- đang tìm ký tự backspace
```

Vì vậy quy tắc làm việc: **mọi mẫu và mọi chuỗi thay thế viết bằng raw string** (`r"…"`). Một góc phải biết: raw string **không** kết thúc được bằng dấu `\` — `r"a\"` là lỗi cú pháp (`SyntaxError: unterminated string literal`), vì dấu `\` vẫn "che" dấu nháy đóng. Muốn khớp một dấu gạch chéo **thật**, có hai cách viết, và cả hai đều cần chuỗi dữ liệu cũng chứa gạch chéo thật:

```python
import re
dulieu = "a\\a"                 # chuỗi Python này chứa 3 ký tự: a, \, a
print(repr(dulieu), len(dulieu))               # 'a\\a' 3
print(re.findall(r"a\\", dulieu))              # ['a\\']
print(re.findall(r"a[\\]", dulieu))            # ['a\\']
```

Cái bẫy nằm ở dòng đầu: để có một dấu `\` trong **dữ liệu**, chuỗi Python phải viết `"a\\a"`. Nếu bạn quên và viết `"a\a"` thì Python cho bạn ký tự **BEL** (chime, `'\x07'`, độ dài 2) chứ không phải gạch chéo, và mẫu nào cũng sẽ trả `[]`:

```python
import re
print(repr("a\a"), len("a\a"))          # 'a\x07' 2
print(re.findall(r"a\\", "a\a"))        # []      — không có gạch chéo nào để tìm
```

Ba tầng cần giữ riêng trong đầu: **escape của Python-string** (`"\\d"` → `\d`), **escape của regex-pattern** (`\d` là chữ số), và **escape của replacement template** (`\1` là nhóm 1 — mục 1.9). Raw string giải quyết tầng 1 và chỉ tầng 1.

Python **có** nhắc — nhưng mặc định thì bạn không nhìn thấy gì: escape sai là `DeprecationWarning`, và bộ lọc cảnh báo mặc định của Python **ẩn** loại này. Đo trên cùng một file, hai cách chạy:

```bash
python demo_escape.py            # chỉ in: len: 2 '\\d'  — cảnh báo bị ẩn
python -W always demo_escape.py  # in thêm cảnh báo, và -X dev cũng vậy
```

```text
C:\...\demo_escape.py:1: DeprecationWarning: invalid escape sequence '\d'
  x = "\d"
len: 2 '\\d'
```

Nghĩa là "Python sẽ nhắc bạn" là một lời hứa **có điều kiện**: phải bật `-W always` (hoặc `-X dev`, hoặc chạy test dưới pytest vốn hiển thị warning) thì mới thấy. Muốn chắc chắn thấy ngay trong code, phải dựng bộ đếm cảnh báo một cách có chủ đích — `simplefilter("always")` ở đoạn dưới chính là tắt cơ chế ẩn:

```python
import warnings
with warnings.catch_warnings(record=True) as dem:
    warnings.simplefilter("always")
    exec(compile('import re; re.compile("\\d")', "<td>", "exec"))
print([w.category.__name__ for w in dem])   # ['DeprecationWarning']
```

Trên 3.11 đây là `DeprecationWarning: invalid escape sequence '\d'` (dòng vừa chạy). Tài liệu *What's New in 3.12* ghi từ 3.12 nó thành `SyntaxWarning`, và nói xa hơn sẽ là `SyntaxError` — hai mức sau **chưa được đo ở đây**, máy soạn bài chỉ có 3.11.9. Điều đo được và chắc: code `"\d"` hôm nay vẫn chạy và **không ai báo gì cả** ở chế độ chạy thường — hỏng **không**, xem mục 1.11.

### 1.3. Ba hàm khởi đầu: `search`, `match`, `fullmatch`

```python
import re
mau = r"DON-\d{4}-\d{4}"
text = "DON-2026-0087 | khach: An"
print(re.search(mau, text))     # <re.Match object; span=(0, 13), match='DON-2026-0087'>
print(re.match(r"khach", text))   # None
print(re.match(r"DON", text))     # <re.Match object; span=(0, 3), match='DON'>
print(re.search(r"khach", text).group())   # khach
```

- `search` — tìm ở **bất kỳ** vị trí nào;
- `match` — chỉ khớp tại **đầu chuỗi** (neo mặc định ở vị trí 0);
- `fullmatch` — phải khớp **cả chuỗi**.

Ba cái này trả về **Match object hoặc `None`** — không phải chuỗi, không phải `True/False`. Muốn có giá trị: `.group()`; muốn có boolean: `bool(m)`.

```python
import re
text = "DON-2026-0087 | khach: An"
print(bool(re.match(r"DON", text)), bool(re.match(r"ZZ", text)))   # True False
m = re.search(r"\d+", text)
if m:
    print(m.group())   # 2026
```

Và cái bẫy kinh điển của **kiểm tra dữ liệu nhập**: `match` không bảo đảm hết chuỗi.

```python
import re
mau = r"DON-\d{4}-\d{4}"
for thu in ["DON-2026-0090", "DON-2026-0090-x", "DON2026-0091"]:
    print(bool(re.match(mau, thu)), bool(re.fullmatch(mau, thu)))
```

```text
True True
True False
False False
```

Dòng thứ hai là lý do: một ô nhập `DON-2026-0090-x` **trượt qua** `match`. Khi việc của bạn là *validate*, `fullmatch` là lựa chọn đúng; khi việc của bạn là *tìm trong text*, `search` là lựa chọn đúng.

### 1.4. Match object: bạn lấy được gì

```python
import re
m = re.search(r"DON-(\d{4})-(\d{4})", "phiếu DON-2026-0087 đã chốt")
print(m.group(0), "|", m.group(1), "|", m.group(2))   # DON-2026-0087 | 2026 | 0087
print(m.groups())        # ('2026', '0087')
print(m.span(), m.start(1), m.end(1))                  # (6, 19) 10 14
print(m.lastindex)       # 2
```

Bốn thứ hay dùng: `group(0)` = cả đoạn khớp; `group(n)` = nhóm thứ n; `groups()` = tuple các nhóm; `span()`/`start()`/`end()` = vị trí, hữu ích khi cần cắt/xóa đúng vùng đó.

Nhóm **không khớp được** (vì nằm trong phần `?`) trả về `None`, chứ không phải chuỗi rỗng:

```python
import re
m = re.match(r"(a)(b)?", "ac")
print(m.group(2), "|", m.groups())   # None | ('a', None)
```

Quên chi tiết này là nguồn của `AttributeError`/`TypeError` khi bạn `int(...)` một nhóm `None` — cùng dạng lỗi "giá trị gửi đi, `None` quay về" mà Bài 06 §1.8 đã đo với `DictReader` (thiếu ô → `restval` là `None`), và Lỗi thường gặp số 5 của bài đó là cú nổ thật của nó.

### 1.5. Nhóm: ba loại dấu ngoặc, ba ý nghĩa

```python
import re
m = re.search(r"(?P<ma>DON)-(?P<nam>\d{4})-(?:\d{4})", "DON-2026-0087")
print(m.group("ma"), "|", m["nam"], "|", m.groupdict())   # DON | 2026 | {'ma': 'DON', 'nam': '2026'}
print(m.groups())                                          # ('DON', '2026')
```

| Viết là | Nghĩa |
|---|---|
| `(\d{4})` | nhóm **bắt**: được đánh số, hiện trong `groups()`, dùng được trong `\1` |
| `(?:\d{4})` | nhóm **không bắt**: chỉ gom, không giữ, không hiện ở `findall` |
| `(?P<ten>\d{4})` | nhóm **có tên**: gọi bằng `m["ten"]` hoặc `m.group("ten")` |

Nhóm có tên là thứ làm mẫu regex **đọc được** ở đoạn văn bản dài; và trong `findall`, `(?:…)` là cách duy nhất để "gom mà không ăn" (mục 1.6). Hai nhóm trùng tên: `re.error: redefinition of group name 'a' as group 2; was group 1 at position 12`.

### 1.6. `findall`: cùng một mẫu, ba hình dạng kết quả

```python
import re
text = "DON-2026-0087 DON-2027-0001"
print(re.findall(r"DON-\d{4}-\d{4}", text))          # ['DON-2026-0087', 'DON-2027-0001']
print(re.findall(r"(DON)-\d{4}-\d{4}", text))        # ['DON', 'DON']
print(re.findall(r"(DON)-(\d{4})-\d{4}", text))      # [('DON', '2026'), ('DON', '2027')]
print(re.findall(r"(?:DON)-(\d{4})-\d{4}", text))    # ['2026', '2027']
```

Luật (tài liệu ghi rõ): **không có nhóm** → trả về cả đoạn khớp; **có nhóm** → trả về **chỉ nội dung nhóm**, và nếu có **hai nhóm trở lên** thì mỗi phần tử là một **tuple**. Đây là chỗ `findall` làm code hỏng một cách khó nhìn: bạn viết `dict(zip(mau, …))` hoặc `for ma in findall(...)` rồi dùng `ma.split("-")` → `AttributeError: 'tuple' object has no attribute 'split'`.

Muốn vừa có nhóm vừa có đoạn khớp đầy đủ → dùng `finditer`:

```python
import re
for m in re.finditer(r"(?P<ma>DON)-(?P<nam>\d{4})", "DON-2026-0087 DON-2027-0001"):
    print(m.group(), "|", m["nam"], "|", m.span())
```

```text
DON-2026 | 2026 | (0, 8)
DON-2027 | 2027 | (14, 22)
```

`finditer` trả **iterator** của match object (nối Bài 07: lười, một lượt, `len()` không dùng được) — hợp lý khi text lớn, và rẻ hơn `findall` khi bạn chỉ cần duyệt một lần.

### 1.7. Bộ ký tự, neo, và lượng từ

```python
import re
print(re.findall(r"\d{2,4}", "1 22 333 4444 55555"))    # ['22', '333', '4444', '5555']
print(re.findall(r"[^0-9]+", "ab12cd"))                  # ['ab', 'cd']
print(re.findall(r"qu(?!an)", "quan quy"))               # ['qu']
print(re.findall(r"(?<!\d)\d{3}(?!\d)", "12 123 1234 567"))   # ['123', '567']
```

Bảng mảnh lõi (cột "Nghĩa" là phần bạn phải thuộc):

| Mảnh | Nghĩa |
|---|---|
| `.` | **một** ký tự bất kỳ, **trừ** `\n` (trừ khi bật `DOTALL`) |
| `^` / `$` | đầu chuỗi / cuối chuỗi (đổi nghĩa với `MULTILINE`, xem 1.8) |
| `\d \w \s` | chữ số / ký tự "từ" (chữ, số, `_`) / khoảng trắng |
| `\D \W \S` | phủ định của ba cái trên |
| `\b` | **ranh giới** giữa `\w` và không-`\w` (zero-width, không ăn ký tự nào) |
| `[abc]` / `[^abc]` | một ký tự trong / không trong tập |
| `[a-z]` | khoảng ký tự — đảo thứ tự là lỗi: `[z-a]` → `re.error: bad character range z-a at position 1` |
| `* + ?` | 0-or-more, 1-or-more, 0-or-1 |
| `{m}` `{m,}` `{m,n}` | đúng / ít nhất / trong khoảng |
| `*? +? ??` | bản **lười** của ba lượng từ |
| `A\|B` | nhánh; thử `A` trước ở cùng một vị trí |

`{2,4}` trên chuỗi số dài **cắt 4 chứ không bỏ**: `55555` → `'5555'`. Muốn "số đúng 4 chữ số, không nằm trong số dài" → `(?<!\d)\d{4}(?!\d)`; đó là hai lookahead/lookbehind ở ví dụ trên, chúng chỉ **kiểm tra** mà không ăn ký tự (zero-width), giống `\b`.

**Tham ăn vs lười** — hai kết quả khác nhau trên cùng dữ liệu:

```python
import re
text = "<b>a</b> <b>b</b>"
print(re.findall(r"<.*>", text))     # ['<b>a</b> <b>b</b>']
print(re.findall(r"<.*?>", text))    # ['<b>', '</b>', '<b>', '</b>']
print(re.findall(r"<b>.*</b>", text))   # ['<b>a</b> <b>b</b>']
print(re.findall(r"<b>.*?</b>", text))  # ['<b>a</b>', '<b>b</b>']
```

`.*` là **greedy** — tài liệu mô tả lượng từ theo nghĩa khớp càng nhiều lần lặp càng tốt — nên nó **nuốt tới cái cuối cùng** có thể khớp. Trong HTML/log/văn bản một dòng nhiều mục, `.*?` (hoặc tốt hơn: **loại trừ** ký tự kết thúc, `<[^>]*>`) mới là thứ bạn muốn.

### 1.8. Cờ (flags): bốn cái hay dùng, mỗi cái đổi một luật

```python
import re
print(re.findall(r"^x", "x\nx"))                       # ['x']
print(re.findall(r"^x", "x\nx", re.MULTILINE))         # ['x', 'x']
print(re.findall(r"x$", "x\nx"))                       # ['x']       ($ còn khớp trước newline cuối)
print(re.findall(r"x$", "x\nx", re.MULTILINE))         # ['x', 'x']
print(re.findall(r"a.b", "a\nb"))                      # []
print(re.findall(r"a.b", "a\nb", re.DOTALL))           # ['a\nb']
print(re.findall(r"ÁO", "áo", re.IGNORECASE))          # ['áo']
```

| Cờ | Đổi gì |
|---|---|
| `re.IGNORECASE` | không phân biệt hoa thường — hoạt động cả với tiếng Việt (đã đo với `ÁO`/`áo`) |
| `re.MULTILINE` | `^`/`$` khớp theo **từng dòng**, không chỉ đầu/cuối chuỗi |
| `re.DOTALL` | `.` ăn cả `\n` |
| `re.VERBOSE` | cho phép viết mẫu trên nhiều dòng, khoảng trắng và `# chú thích` bị bỏ qua |

`re.VERBOSE` giúp mẫu dài đọc được, nhưng có hai cái giá đã đo: khoảng trắng trong mẫu **biến mất** (`r"a b"` khớp `"ab"`), và muốn khớp dấu cách thật phải viết `\ `, `[ ]` hoặc `\s`. Muốn giữ `#` như ký tự thật thì đặt nó trong bộ ký tự (`[#]`).

```python
import re
mau_dai = re.compile(r"""
    DON-              # tiền tố
    (?P<nam>\d{4})    # năm
    -
    (?P<so>\d{4})     # số thứ tự
""", re.VERBOSE)
print(mau_dai.fullmatch("DON-2026-0087").group("so"))   # 0087
```

Cờ cũng là **thuộc tính** của pattern đã compile: `re.compile("", re.IGNORECASE).flags` cho `34` (2 của `IGNORECASE` cộng 32 của `UNICODE` — cờ bật mặc định). Điều đó nói rằng: flags không phải tham số trang trí, chúng **đổi nghĩa của từng mảnh** trong mẫu.

### 1.9. `sub`/`subn` và `split`

```python
import re
print(re.sub(r"\d{10}", "[SOT]", "gọi 0912345678 nhé"))       # gọi [SOT] nhé
print(re.subn(r"\d{10}", "[SOT]", "0912345678 và 0912345678"))   # ('[SOT] và [SOT]', 2)
print(re.sub(r"(\w+) (\w+)", r"\2 \1", "An Binh"))             # Binh An
print(re.sub(r"(\w+)", r"<\g<0>>", "ab cd"))                   # <ab> <cd>
print(re.sub(r"\w+", lambda m: m.group().upper(), "hi you"))   # HI YOU
print(re.sub(r"\w", "X", "a1b2", 2))                          # XXb2
```

- Chuỗi thay thế là **template**, không phải chuỗi thường: `\1`…`\9` hoặc `\g<name>`, `\g<0>` = cả đoạn khớp. Nó cũng có thể là một **hàm** nhận match object (đây là cách gọn nhất để biến đổi có điều kiện — Bài 02 §1.5: hàm là một giá trị).
- Template **không phải chuỗi thường**: nó được `re` đọc lại một lần nữa. Ba cách viết, ba số phận:

```python
import re
print(repr(re.sub("(a)(b)", r"\1\2", "ab")))       # 'ab'
print(repr(re.sub("(a)(b)", "\\1\\2", "ab")))      # 'ab'   — escape kép: tương đương raw
print(repr(re.sub("(a)(b)", "\1\2", "ab")))        # '\x01\x02'  — escape đơn: chr(1)+chr(2), không ai báo
```

Dòng thứ ba là dòng nguy hiểm: Python **đã** biến `\1` thành ký tự điều khiển số 1 **trước khi** `re` kịp thấy nó, nên không có lỗi nào, chỉ có kết quả rác. Thói quen an toàn: raw string cho **cả** mẫu lẫn template.

- Muốn **một nhóm followed by a digit**: `\1` + `0` thành `\10`, và Python đọc là "nhóm 10" → `re.error: invalid group reference 10 at position 1`. Viết `\g<1>0` thì đúng.
- Muốn khớp rồi cắt theo nhiều loại ngăn cách:

```python
import re
print(re.split(r"[;,\s]+", "ao, quan; mu   hat"))    # ['ao', 'quan', 'mu', 'hat']
print(re.split(r"([;,\s]+)", "ao, quan; mu"))         # ['ao', ', ', 'quan', '; ', 'mu']
print(re.split(r",", "a,b,c,d", maxsplit=2))          # ['a', 'b', 'c,d']
```

Chú ý dòng thứ hai: ngoặc **bắt** khiến `split` **trả luôn separator** xen kẽ vào kết quả — có khi tiện (giữ ký tự ngăn cách để biết dòng gốc phân tách bằng gì), có khi làm vỡ mọi `zip` phía sau. Muốn tránh: `(?:[;,\s]+)`. Và `re.split(r",", ",a,b")` cho `['', 'a', 'b']` — dấu ngăn cách ở **đầu chuỗi** sinh một phần tử rỗng, điều `.split(",")` cũng làm y hệt.

### 1.10. `re.compile`, cache module, và `pos`

```python
import re
mau = re.compile(r"\d+")
print(type(mau).__name__)                         # Pattern
print(mau.findall("a1 b22"))                       # ['1', '22']
print(mau.search("x9").group())                    # 9
```

Và hai tham số chỉ có trên **pattern đã compile** — `pos` (bắt đầu tìm ở đâu) và `endpos` (dừng tìm ở đâu):

```python
import re
mau = re.compile(r"\d+")
s = "12ab34"
print(mau.search(s).group(), mau.search(s).span())          # 12 (0, 2)
print(mau.search(s, 3).group(), mau.search(s, 3).span())    # 34 (4, 6)   — pos = điểm XUẤT PHÁT
print(mau.search(s, 0, 3).group())                          # 12           — endpos = điểm DỪNG
print(mau.search(s, 3, 4))                                  # None         — vùng [3,4) là "b"
```

Đọc kỹ hai dòng giữa: `pos=3` **không cắt** kết quả thành một ký tự — nó chỉ bỏ qua phần trước vị trí 3, nên match vẫn dài trọn vẹn `"34"` và `span` là `(4, 6)`. Muốn giới hạn **đuôi** vùng tìm thì phải dùng `endpos` (tham số vị trí thứ ba, hoặc `endpos=`). Đây là hai thứ rất khác nhau, và nhầm `pos` thành "cắt chuỗi" là cách tạo ra kết quả sai mà không có lỗi nào.

Ba điều:

1. `re.compile` **không bắt buộc**. Module tự cache: `re.search(r"\d+", s)` chạy nhiều lần vẫn nhanh gần như `Pattern.search`. Compile đáng làm khi một mẫu dùng **nhiều lần** trong nhiều module (đặt nó ở đầu file như `MA_DON = re.compile(...)`) — lý do chính là **đọc code**, không phải tốc độ.
2. `pos`/`endpos` **chỉ có trên pattern đã compile**. Hàm module **không** nhận chúng: `re.search(r"\d", "ab12", pos=2)` → `TypeError: search() got an unexpected keyword argument 'pos'`.
3. Compile **tại import time** nghĩa là mẫu sai cú pháp sẽ làm hỏng cả lệnh `import`: Bài 05 §1.2 đã đo "import chạy toàn bộ file từ trên xuống", và Lỗi thường gặp số 3 của bài đó đúng là chuyện code mức ngoài cùng chạy lúc nạp; Bài 08 §3-loi 8 cho thấy decorator là chỗ tác vụ nạp dễ bị giấu nhất. Mẫu khó thì compile trong một hàm hoặc có test (Bài 11).

### 1.11. Tiếng Việt và Unicode: hai chỗ gãy thật

Mặc định, `re` làm việc theo **Unicode**, nên `\w` bao gồm chữ có dấu:

```python
import re
chuoi = "Hà Nội mùa này mưa. Áo 3 cái;Quần 2 chiếc."
print(re.findall(r"\w+", chuoi))
# ['Hà', 'Nội', 'mùa', 'này', 'mưa', 'Áo', '3', 'cái', 'Quần', '2', 'chiếc']
print(re.findall(r"\w+", chuoi, re.ASCII))
# ['H', 'N', 'i', 'm', 'a', 'n', 'y', 'm', 'a', 'o', '3', 'c', 'i', 'Qu', 'n', '2', 'chi', 'c']
```

`re.ASCII` (viết tắt `re.A`) giới hạn `\w \d \s \b` về ASCII. Nó phá tiếng Việt **thành từng chữ cái** vì dấu bị coi là "không phải ký tự từ". Đừng bật cờ này khi dữ liệu của bạn có dấu.

Còn khi bạn **thật sự** chỉ muốn ký tự ASCII (chẳng hạn validate tên đăng nhập), hãy viết tường minh: `[a-zA-Z0-9_]`. Hãy cẩn thận với kiểu viết phổ biến trên mạng — `[^\W\d_]` (ký tự khớp với `\w` nhưng không khớp với `\d` hay `_`) — vì nghĩa của nó **đổi theo cờ**. Đo trên `s = "Hà Nội 2026 mùa Nhật ø ß abc_12"`: không cờ cho `['Hà', 'Nội', 'mùa', 'Nhật', 'ø', 'ß', 'abc']` (7 phần tử — dấu tiếng Việt, `ø`, `ß` đều được nhận); kèm `re.ASCII` cho `['H', 'N', 'i', 'm', 'a', 'Nh', 't', 'abc']` (8 phần tử, **giống hệt** `[a-zA-Z]` trên cùng chuỗi). Một mẫu có hai nghĩa như thế là thứ nên tránh bằng cách viết rõ ràng.

Chỗ gãy thứ hai tinh vi hơn: **hai chuỗi in ra giống hệt nhưng không bằng nhau**. "à" có thể là một ký tự (NFC, `U+00E0`) hoặc hai ký tự (`a` + dấu huyền kết hợp `U+0300`, NFD). macOS và một số API hay trả NFD:

```python
import re, unicodedata
nfc = unicodedata.normalize("NFC", "Hà")
nfd = unicodedata.normalize("NFD", "Hà")
print(len(nfc), len(nfd), nfc == nfd)   # 2 3 False
print(re.findall(r"\w+", nfc), re.findall(r"\w+", nfd))   # ['Hà'] ['Ha']
print(re.search("Hà", nfd))                               # None
```

Nhìn kết quả `\w+` trên NFD: dấu huyền **không** phải `\w`, nên nó bị bỏ lại phía sau và từ mất dấu — `['Ha']`, không phải `['Hà']`. Và `re.search` của mẫu NFC trên chuỗi NFD **không khớp**, trả `None` mà không báo gì. Đây là loại lỗi "regex của tôi đúng mà sao không tìm thấy" phổ biến nhất với tiếng Việt. Cách phòng: chuẩn hóa **một lần ở cửa đọc** (`unicodedata.normalize("NFC", s)`) và giữ nguyên quy tắc đó cho cả mẫu lẫn dữ liệu.

### 1.12. Bảng quyết định, và khi `re.error` lên tiếng

| Việc | Cách đúng |
|---|---|
| Kiểm tra **cả** một ô nhập | `pattern.fullmatch(...)` (không phải `match`) |
| Tìm một mục trong text lớn | `pattern.search` / `finditer` |
| Lấy mọi mục **và** vị trí của chúng | `finditer` + `.span()` |
| Tách theo nhiều loại ngăn cách | `re.split(r"[;,\s]+", s)` |
| Đổi dạng hàng loạt, cần biết đã đổi mấy lần | `re.subn(...)` |
| Đổi dạng có điều kiện | `re.sub(..., hàm)` |
| Mẫu dài cho người đọc | `re.compile(..., re.VERBOSE)` + nhóm có tên |
| Text có dấu | mặc định Unicode; **không** bật `re.ASCII`; chuẩn hóa NFC một lần |

`re.error` là lỗi **cú pháp mẫu**, raise ngay lúc compile, và thông báo của nó chỉ vị trí rất chính xác:

```python
import re
for thu in ["(a", "[z-a]", "*a"]:
    try:
        re.compile(thu)
    except re.error as e:
        print(thu, "->", e)
```

```text
(a -> missing ), unterminated subpattern at position 0
[z-a] -> bad character range z-a at position 1
*a -> nothing to repeat at position 0
```

`re.error` **không** phải con của `ValueError` — đo trên 3.11.9, cây của nó là `error → Exception → BaseException`, và `isinstance(re.error("x"), ValueError)` cho `False`. Nói cách khác: `int("abc")` và `re.compile("(a")` là hai họ khác nhau, dù cả hai đều "dữ liệu sai". Chạy lại hai biểu thức đó để tự kiểm chứng trước khi tin dòng này.

Bắt nó thì **bắt hẹp**, ở đúng chỗ compile mẫu, và nói rõ mẫu nào sai (Bài 03 §1.7) — đừng bọc cả module trong `except Exception: pass`, vì khi đó một mẫu hỏng sẽ im lặng và mọi `findall` phía sau trả `[]`.

Cuối cùng, nối sang Bài 07: `finditer` và mọi pattern đã compile là object tái sử dụng được; **kết quả** của `finditer` thì không — hết một lượt là hết.
