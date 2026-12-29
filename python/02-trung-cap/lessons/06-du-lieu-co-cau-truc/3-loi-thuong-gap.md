# Bài 06 — Lỗi thường gặp

> Track: Trung cấp (Intermediate) · Bài 06

## ⚠️ Lỗi thường gặp

Đoạn ❌ là **cố ý sai**; đoạn 🔧 là **chạy được nhưng âm thầm**. Trên các máy Windows dùng locale `cp1252`, một số lỗi chỉ hiện ra khi có **tiếng Việt có dấu** — đó chính là lý do chúng sống sót qua lần test đầu tiên.

---

### 1. Mở file không ghi `encoding="utf-8"`

```python
# ❌ Cố ý sai
import json

with open("a.json", "w") as f:
    json.dump({"ten": "Ế"}, f, ensure_ascii=False)
```

**Triệu chứng:**

```text
UnicodeEncodeError: 'charmap' codec can't encode character '\u1ebe' in position 1: ...
```

**Vì sao sai:** không nói gì thì Python dùng encoding theo locale của máy (trên máy Windows hay gặp là `cp1252`), mà bảng đó không có chữ "Ế". Note: nếu **bỏ** `ensure_ascii=False` thì lại **không** lỗi — vì JSON đã đổi "Ế" thành `\u1ebe` (ASCII thuần). Nghĩa là: hai tham số `encoding=` và `ensure_ascii=` đang **đi cặp** với nhau.

**Cách nghĩ để tự sửa:** mọi `open()` để đọc/ghi văn bản đều có `encoding="utf-8"`. Và khi cần dấu tiếng Việt trong file, `ensure_ascii=False` + `encoding="utf-8"` là **bộ đôi**, không phải hai lựa chọn riêng.

---

### 2. 🔧 Đọc file UTF-8 mà không ghi encoding — không lỗi, nhưng sai

```python
with open("utf8.txt", "w", encoding="utf-8") as f:
    f.write("Phở Ế")

with open("utf8.txt") as f:          # ❌ thiếu encoding
    print(repr(f.read()))
```

**Triệu chứng:**

```text
'Phá»Ÿ áº¾'
```

**Vì sao sai:** chuỗi đọc về **vẫn là chuỗi hợp lệ**, chỉ là nội dung đã thành rác. Không có lỗi nào để bắt, nên dữ liệu rác đi thẳng vào báo cáo. Đây là loại lỗi nguy hiểm nhất của bài này: nó im lặng.

**Cách nghĩ để tự sửa:** với dữ liệu có dấu, sau khi đọc file hãy in ra **một** dòng và **nhìn** nó. Nếu thấy dấu lạ (`Ã¡`, `áº¾`…), thủ phạm gần như chắc chắn là encoding.

---

### 3. Quên `newline=""` khi ghi CSV

```python
# ❌ Cố ý sai
import csv

with open("bang.csv", "w", encoding="utf-8") as f:      # thiếu newline=""
    w = csv.writer(f)
    w.writerow(["a", "b"])
    w.writerow(["x", "y"])

print(open("bang.csv", "rb").read())                      # bytes trên đĩa

with open("bang.csv", encoding="utf-8", newline="") as f:
    print(list(csv.reader(f)))                            # đọc lại bằng csv.reader
```

**Triệu chứng:**

```text
b'a,b\r\r\nx,y\r\r\n'
[['a', 'b'], [], ['x', 'y'], []]
```

**Đối chứng:** ghi cùng dữ liệu nhưng **có** `newline=""` thì bytes là `b'a,b\r\nx,y\r\n'`, và đọc lại cho `[['a', 'b'], ['x', 'y']]` — không còn hàng rỗng.

**Vì sao sai:** `csv.writer` tự kết thúc mỗi dòng bằng `\r\n`. Nếu file ở chế độ xuống dòng thông thường, Python viết thêm một `\r` nữa. Tài liệu mô tả đúng hai hậu quả: dấu `\r` thừa, và các **field có chứa xuống dòng** sẽ bị đọc sai nội dung (`"line1\nline2"` về thành `"line1\r\nline2"`).

**Cách nghĩ để tự sửa:** ghi và đọc CSV thì `newline=""` là **một phần của cú pháp**, không phải tối ưu. Hàng rỗng xuất hiện trong kết quả đọc là dấu hiệu nhận dạng của lỗi này.

---

### 4. Coi ô trong CSV là số

```python
# ❌ Cố ý sai: dữ liệu đọc về toàn là chuỗi
hang = {"ten": "Ao", "so_luong": "3"}
print(hang["so_luong"] * 2)
print(sum([hang["so_luong"], "5"]))
```

**Triệu chứng:**

```text
33
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

**Vì sao sai:** với chuỗi, dấu `*` **không nhân số** — nó **lặp lại chuỗi**. `"3" * 2` cho ra `"33"` (kiểu `str`, độ dài 2), chứ không phải số 6. Dòng đầu vì thế **không báo lỗi**: kết quả in ra `33` trông y như một phép nhân đúng. Dòng thứ hai lộ ra vì `sum()` bắt đầu bằng số `0`, và `0 + "3"` là `TypeError`. Tài liệu `csv` nói thẳng: mỗi hàng đọc về là list các chuỗi, không có chuyển đổi kiểu tự động — nên mọi ô số phải qua một bước đổi kiểu trước khi tính.

**Cách nghĩ để tự sửa:** tách riêng một bước đổi kiểu (`int(...)`, `float(...)`) và **nghĩ trước** ô đổi thất bại thì sao — đó là `ValueError`, nhánh xử lý đã có ở Bài 03. Đừng tin ở chỗ in ra: `33` trông rất hợp lý.

---

### 5. `None` từ `DictReader` rơi xuống `int()`

```python
# ❌ Cố ý sai: không chuẩn bị cho ô thiếu
import csv

with open("dn.csv", "w", encoding="utf-8", newline="") as f:
    f.write("ten,so_luong\nBinh\n")            # dòng dưới thiếu cột thứ hai

with open("dn.csv", encoding="utf-8", newline="") as f:
    for dong in csv.DictReader(f):
        print(dong["ten"], int(dong["so_luong"]))
```

**Triệu chứng:**

```text
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'NoneType'
```

**Vì sao sai:** dòng thiếu ô không bị bỏ qua, cũng không báo lỗi: `DictReader` điền `restval`, mà mặc định của `restval` là **`None`**. Nên `dong["so_luong"]` không phải chuỗi rỗng như bạn tưởng — nó là `None`, và `None` nằm ở một họ lỗi khác (`TypeError`, không phải `ValueError`).

**Cách nghĩ để tự sửa:** (1) in nguyên `dict` của dòng đầu tiên để thấy hình dạng dữ liệu thật; (2) hoặc đặt `restval=""` để mọi ô thiếu đều chung một kiểu và rơi vào cùng nhánh `ValueError`. Đây là chỗ Bài 03 quay lại: chọn trước "một họ lỗi, một nhánh `except`".

---

### 6. Nhầm `dump`/`dumps` và `load`/`loads`

```python
# ❌ Cố ý sai — chạy riêng từng đoạn (đoạn đầu đã nổ thì đoạn sau không tới nơi)
import json

json.load('{"a": 1}')                  # Đưa CHUỖI cho hàm cần FILE
```

```python
import json

with open("d1.json", "w", encoding="utf-8") as f:
    f.write('{"a": 1}')
with open("d1.json", encoding="utf-8") as f:
    json.loads(f)                      # Đưa FILE cho hàm cần CHUỖI
```

**Triệu chứng:**

```text
AttributeError: 'str' object has no attribute 'read'
TypeError: the JSON object must be str, bytes or bytearray, not TextIOWrapper
```

**Vì sao sai:** `load`/`dump` làm việc với object có `.read()`/`.write()`; `loads`/`dumps` (chữ `s` = **s**tring) làm việc với chuỗi. Hai thông báo lỗi đều nói về `.read()` hoặc kiểu, chứ **không** nói "bạn chọn sai hàm" — dễ chữa sai hướng.

**Cách nghĩ để tự sửa:** đọc tên hàm theo chữ `s`: cần chuỗi → có `s`; cần file → không `s`. Với lỗi đầu, tự hỏi "object này có `.read()` không?" là trả lời được ngay.

---

### 7. Tưởng round-trip JSON bảo toàn Python

```python
# ❌ Cố ý sai
import json

du_lieu = {"cap": (1, 2), "kho": {1: "a"}}
print(json.dumps(du_lieu))
print(json.loads(json.dumps(du_lieu)))
print(json.loads(json.dumps(du_lieu)) == du_lieu)

json.dumps({1, 2, 3})
```

**Triệu chứng:**

```text
{"cap": [1, 2], "kho": {"1": "a"}}
{'cap': [1, 2], 'kho': {'1': 'a'}}
False
TypeError: Object of type set is not JSON serializable
```

**Vì sao sai:** JSON không có tuple, không có set, và key của object JSON **luôn là chuỗi**. Ba chỗ đó bị dịch một chiều: tuple → list, key số → key chuỗi, set → nổ tại chỗ ghi. Tài liệu viết thẳng: nếu dict có key không phải chuỗi thì `loads(dumps(x)) != x`.

**Cách nghĩ để tự sửa:** trước khi ghi, hỏi "kiểu JSON nào chứa được dữ liệu này?" Nếu cần giữ vị trí của một cặp, dùng **list có tên trường** (list of dict), không dùng tuple. Nếu cần key dạng số, hãy đọc về rồi đổi kiểu key **một cách chủ động**, đừng giả định nó còn nguyên.

---

### 8. 🔧 Một `except Exception` cho cả "thiếu file" và "file hỏng"

```python
# 🔧 Đúng cú pháp, sai thiết kế
import json


def doc_cau_hinh(ten):
    try:
        with open(ten, encoding="utf-8") as f:
            return {"ok": True, "du_lieu": json.load(f)}
    except Exception:
        return {"ok": False, "thong_bao": "file cau hinh bi hong"}


open("rong.json", "w").close()           # chuẩn bị: file CÓ thật, nhưng rỗng
print(doc_cau_hinh("rong.json"))
print(doc_cau_hinh("khong_ton_tai.json"))   # file không có
```

**Triệu chứng:** hai kết quả **giống hệt nhau** — cùng câu "file cau hinh bi hong".

**Vì sao sai:** đây là hai chuyện người dùng phải làm khác nhau (tạo file vs sửa file), nhưng bạn đã gộp vào một nhánh. Bài 03 gọi đây là lỗi `except Exception` quá rộng. Ngoài ra, `json.load` trên file **rỗng** không trả về `None` mà là lỗi: `JSONDecodeError: Expecting value: line 1 column 1 (char 0)` — và `JSONDecodeError` **là một** `ValueError`.

**Cách nghĩ để tự sửa:** tách hai nhánh theo đúng hai lớp — `FileNotFoundError` cho việc thiếu file, `ValueError` (hoặc `json.JSONDecodeError`) cho nội dung hỏng. Nếu cần thêm manh mối, `e.lineno` và `e.colno` của `JSONDecodeError` chỉ đúng vị trí sai trong file.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
