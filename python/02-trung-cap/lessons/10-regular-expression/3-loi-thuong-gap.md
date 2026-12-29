# Bài 10 — Lỗi thường gặp

> Track: Trung cấp (Intermediate) · Bài 10

## ⚠️ Lỗi thường gặp

Chín mục dưới đây đều đã chạy trên Python 3.11.9 (Windows). Năm mục đầu là **dấu `\` và hình dạng mẫu**, bốn mục sau là **kết quả trả về và Unicode**. Ba mục nguy hiểm nhất (2, 6, 8) **không báo lỗi nào cả**.

---

### 1. Quên raw string — dấu `\` bị ăn ở tầng chuỗi

```python
# ❌ Cố ý sai: mẫu viết bằng chuỗi thường
import re
print(repr("\b"), len("\b"))
print(re.findall("\bcat\b", "a cat"))
print(re.findall(r"\bcat\b", "a cat"))
```

**Triệu chứng:**

```text
'\x08' 1
[]
['cat']
```

**Vì sao sai:** Python xử lý escape **trong chuỗi trước khi** `re` kịp thấy mẫu. `"\b"` với Python là ký tự **backspace** (`U+0008`), nên mẫu bạn đưa cho `re` không còn là "ranh giới từ" nữa — và `re` tìm backspace trong text, không thấy, trả `[]`. Với `"\d"`, Python không biết escape nào tên là `\d` nên truyền nguyên `\d` xuống, kết quả **đúng**, nhưng 3.11 đã cảnh báo: `DeprecationWarning: invalid escape sequence '\d'` — chạy thường thì **không thấy** đâu, phải bật `-W always` như mục 1.2 đã đo; tài liệu *What's New in 3.12* ghi từ 3.12 nó là `SyntaxWarning` (mức đó chưa đo ở đây, máy soạn chỉ có 3.11.9), tức code bạn đang đi dần tới chỗ không chạy được.

**Cách nghĩ để tự sửa:** quy tắc máy móc — **mọi** mẫu và **mọi** template `sub` đặt trong `r"…"`. Nếu thấy kết quả `[]` bất ngờ ở một mẫu có `\`, in `repr(mau)` ra mà nhìn: `'\x08cat\x08'` tự nó nói hết chuyện.

---

### 2. Bắt `match`/`search` làm việc kiểm tra dữ liệu

```python
# ❌ Cố ý sai: validate mã đơn bằng search
import re
mau = re.compile(r"DON-\d{4}-\d{4}")
for thu in ["DON-2026-0090", "DON-2026-0090-x", "DON-2027-10000", "DON-2026-009"]:
    m = mau.search(thu)
    print(thu, "| search:", bool(m), "| nhận được:", m.group() if m else None,
          "| fullmatch:", bool(mau.fullmatch(thu)))
```

**Triệu chứng:**

```text
DON-2026-0090 | search: True | nhận được: DON-2026-0090 | fullmatch: True
DON-2026-0090-x | search: True | nhận được: DON-2026-0090 | fullmatch: False
DON-2027-10000 | search: True | nhận được: DON-2027-1000 | fullmatch: False
DON-2026-009 | search: False | nhận được: None | fullmatch: False
```

**Vì sao sai:** `search` được sinh ra để **tìm một mảnh trong text**, nên nó thành công khi tìm thấy *bất kỳ* đoạn khớp nào — kể cả khi ô nhập thừa chữ (`-x`) hoặc **thừa chữ số** (dòng 3: lấy `"1000"` từ `"10000"`, tức bạn đang ghi vào cơ sở dữ liệu một mã **không phải** cái người dùng gõ).

**Cách nghĩ để tự sửa:** hỏi việc của mình là gì. "Trong đoạn text này có mã đơn không?" → `search`. "Ô này có **đúng** chuẩn không?" → `fullmatch`. Nếu cùng một mẫu phải làm hai việc, đó là hai chỗ code khác nhau, đừng dùng một.

---

### 3. Không ngờ `findall` trả về tuple

```python
# ❌ Cố ý sai: tưởng findall luôn trả list chuỗi
import re
kq = re.findall(r"(a)(b)", "ab ab")
print(kq)
print(kq[0].split("-"))
```

**Triệu chứng:**

```text
[('a', 'b'), ('a', 'b')]
AttributeError: 'tuple' object has no attribute 'split'
```

**Vì sao sai:** luật của `findall` phụ thuộc **số nhóm** trong mẫu, không phụ thuộc bạn muốn gì: 0 nhóm → list chuỗi (cả đoạn khớp); 1 nhóm → list chuỗi (nội dung nhóm); **≥2 nhóm → list tuple**. Code viết cho trường hợp đầu sẽ vỡ ở trường hợp ba, và vỡ **sau** khi bạn thêm một dấu ngoặc vào mẫu để lấy thêm thông tin — tức là vỡ đúng lúc bạn "cải tiến" mẫu.

**Cách nghĩ để tự sửa:** hai hướng, chọn theo ý nghĩa. Gom mà **không** giữ: `(?:…)` (mục 1.5) → mẫu trả về list chuỗi. Muốn giữ từng nhóm và muốn có cả đoạn khớp: dùng `finditer` + `m.group()`, `m[1]` — đọc rõ hơn và không đổi hình dạng kết quả khi thêm ngoặc.

---

### 4. `.*` tham ăn nuốt luôn phần giữa

```python
# ❌ Cố ý sai: lấy từng thẻ trên một dòng
import re
text = "<b>a</b> <b>b</b>"
print(re.findall(r"<b>.*</b>", text))
print(re.findall(r"<b>.*?</b>", text))
print(re.findall(r"<b>[^<]*</b>", text))
```

**Triệu chứng:**

```text
['<b>a</b> <b>b</b>']
['<b>a</b>', '<b>b</b>']
['<b>a</b>', '<b>b</b>']
```

**Vì sao sai:** `*` là greedy — tài liệu mô tả nó theo nghĩa khớp càng nhiều lần lặp càng tốt. Một mình `.*` sẽ cố đi **tới ký tự cuối cùng còn cho phép mẫu tiếp tục khớp**, nên nó biến hai thẻ thành một.

**Cách nghĩ để tự sửa:** hai cách sửa, mỗi cách một tư duy. `.*?` nói "lấy ít nhất có thể" — hợp khi bạn tin cấu trúc đối xứng. `[^<]*` nói "ăn cho tới khi gặp thứ không được phép" — **mạnh hơn**, vì nó không thể vượt qua ranh giới dù dữ liệu có bất ngờ. Với dữ liệu thật (log, HTML cẩu thả), kiểu blacklist `[^KýTựKếtThúc]*` thường an toàn hơn lazy.

---

### 5. Dính ký tự đặc biệt mà quên `re.escape`

```python
# ❌ Cố ý sai: tìm một xâu do người dùng nhập
import re
tu_khoa = "a.b"
văn_bản = "axb a.b"
print(re.findall(tu_khoa, văn_bản))
print(re.findall(re.escape(tu_khoa), văn_bản))
```

**Triệu chứng:**

```text
['axb', 'a.b']
['a.b']
```

**Vì sao sai:** bất kỳ mẫu nào **ghép từ dữ liệu** (`f".*{ten}.*"`, `re.split(ky_tu, ...)`) đều phải qua `re.escape`, nếu không `.` `\` `+` `(` `)` `[` `]` `*` `?` `|` trong dữ liệu trở thành **cú pháp**. Kết quả là chương trình vừa nhận nhầm dữ liệu làm chỉ thị — cùng họ với chuyện "đừng tự ghép chuỗi khi ghi file" ở Bài 06 §1.7 (module `csv` quyết định cách từng giá trị được viết xuống; bạn ghép chuỗi thủ công là tự nhận phần đó về mình).

**Cách nghĩ để tự sửa:** tự hỏi "mảnh này đến từ **code** hay từ **dữ liệu**?". Từ dữ liệu → `re.escape`. Từ code → raw string. Hai thứ khác nhau, và cả hai phải đúng.

---

### 6. `split` với ngoặc bắt: dấu ngăn cách lẫn vào kết quả

```python
# ❌ Cố ý sai: tách rồi zip
import re
print(re.split(r"([;,])", "a;b,c"))
print(re.split(r"(?:[;,])", "a;b,c"))
print(re.split(r",", ",a,b"))
```

**Triệu chứng:**

```text
['a', ';', 'b', ',', 'c']
['a', 'b', 'c']
['', 'a', 'b']
```

**Vì sao sai:** khi mẫu có **nhóm bắt**, `re.split` chèn cả nội dung nhóm vào kết quả (tài liệu mô tả hành vi này) — nên list của bạn dài gần **gấp đôi**, và mọi `zip(truong, ten_truong)` phía sau đều lệch một ô. Dòng thứ ba là một trap nhỏ khác: dấu ngăn cách ở **đầu chuỗi** sinh một phần tử rỗng, `.split(",")` cũng vậy — nên đừng giả sử `ds[0]` là dữ liệu thật.

**Cách nghĩ để tự sửa:** không cần giữ separator → `(?:…)`. Cần giữ separator → chấp nhận list xen kẽ và cắt bằng cách duyệt theo bước, hoặc dùng `findall` trên chính mẫu separator. Và luôn hỏi: `"a,b,"` (dấu **cuối**) cho gì? (Gợi ý: `['a', 'b', '']` — cùng lý do với dòng ba.)

---

### 7. Bật `re.ASCII` vì "đã Unicode rồi, an toàn hơn"

```python
# ❌ Cố ý sai: thêm cờ ASCII cho chắc
import re
chuoi = "Hà Nội mùa này mưa"
print(re.findall(r"\w+", chuoi))
print(re.findall(r"\w+", chuoi, re.ASCII))
```

**Triệu chứng:**

```text
['Hà', 'Nội', 'mùa', 'này', 'mưa']
['H', 'N', 'i', 'm', 'a', 'n', 'y', 'm', 'a']
```

**Vì sao sai:** mặc định của `re` **đã** là Unicode (cờ `UNICODE` có sẵn trong `.flags` — mục 1.8). `re.ASCII` thu `\w \d \s \b` về ASCII, nên mọi ký tự có dấu trở thành "không phải ký tự từ" và bị coi như khoảng trắng: từ tiếng Việt vỡ thành từng chữ cái, và `most_common()`/`len()` phía sau tính **số chữ cái**, không tính **số từ**.

**Cách nghĩ để tự sửa:** nếu bạn thật sự chỉ muốn ký tự ASCII (vd. chuẩn hóa tên file), nói rõ bằng cách tự liệt kê: `[A-Za-z0-9_]+` — vừa là tài liệu cho người đọc, vừa không phụ thuộc cờ. Còn nếu dữ liệu của bạn có dấu thì **đừng** bật cờ đó.

---

### 8. Regex "đúng" nhưng không khớp, vì chuỗi ở dạng NFD

```python
# ❌ Cố ý sai: so hai chuỗi "giống hệt"
import re, unicodedata
nfc = unicodedata.normalize("NFC", "Hà Nội")
nfd = unicodedata.normalize("NFD", "Hà Nội")
print(len(nfc), len(nfd), nfc == nfd)
print(re.findall(r"\w+", nfc), re.findall(r"\w+", nfd))
print(re.search("Hà", nfd))
```

**Triệu chứng:**

```text
6 9 False
['Hà', 'Nội'] ['Ha', 'No', 'i']
None
```

**Vì sao sai:** "à" có thể là **một** ký tự (NFC) hoặc **hai** ký tự (chữ `a` + dấu huyền kết hợp, NFD). "Hà Nội" vì thế dài 6 ký tự ở dạng này và 9 ở dạng kia, in ra thì giống hệt nhau, và `nfc == nfd` cho `False`. Với `re`, hậu quả kép: dấu kết hợp không thuộc `\w` nên `\w+` trả `['Ha', 'No', 'i']` (một từ bị tách làm hai mảnh!), và một mẫu gõ bằng bàn phím (thường NFC) tìm trên dữ liệu NFD sẽ trả `None`.

**Cách nghĩ để tự sửa:** chuẩn hóa ở **cửa đọc** — `unicodedata.normalize("NFC", s)` một lần cho dữ liệu vào và một lần cho chính mẫu, rồi ghi rõ quy tắc đó trong code. Kiểm chứng bằng `len()`: hai chuỗi in giống mà `len` khác thì đó là chuyện Unicode, không phải chuyện regex.

---

### 9. Bật `re.DOTALL` "cho khớp hết", rồi một match nuốt cả file

```python
# ❌ Cố ý sai: thêm DOTALL cho đỡ lỗi
import re
text = "<b>x</b>\n<b>y</b>"
print(re.findall(r"<b>.*</b>", text))
print(re.findall(r"<b>.*</b>", text, re.DOTALL))
```

**Triệu chứng:**

```text
['<b>x</b>', '<b>y</b>']
['<b>x</b>\n<b>y</b>']
```

**Vì sao sai:** không có `DOTALL`, `.` không ăn `\n` — nên mỗi dòng cho một match, và kết quả **đã đúng**. Bật `DOTALL` biến `\n` thành ký tự như mọi ký tự, và `.*` (greedy, mục 4) nhân cơ hội đó gộp **toàn bộ file** thành một kết quả duy nhất. Đây là kiểu "sửa bằng cách thêm cờ" làm hỏng dữ liệu mà không hỏng cú pháp.

**Cách nghĩ để tự sửa:** cờ phải xuất phát từ một **triệu chứng cụ thể**. Ghi vào chú thích vì sao cần nó: nếu không có `DOTALL` mà mẫu vẫn khớp trên dữ liệu của bạn, hãy bỏ `DOTALL`. Ngược lại, khi bạn *thật sự* muốn khớp cả khối nhiều dòng (`(...)` trong văn bản, block log), hãy dùng `DOTALL` **và** `.*?` hoặc `[...]` chặn lại — vì `.*` + `DOTALL` không có ranh giới nào cả.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
