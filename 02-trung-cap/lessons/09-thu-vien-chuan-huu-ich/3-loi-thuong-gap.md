# Bài 09 — Lỗi thường gặp

> Track: Trung cấp (Intermediate) · Bài 09

## ⚠️ Lỗi thường gặp

Chín lỗi dưới đây đều đã chạy trên Python 3.11.9 (Windows). Nhóm 1–3 là **time arithmetic**, 4–5 là **múi giờ**, 6–8 là **`collections`/`itertools`**, 9 là **định dạng chuỗi**. Nguy hiểm nhất là những chỗ **không raise**: lỗi 4 (quy đổi sai nhưng số vẫn chạy êm), phép `==` ở nửa sau của lỗi 5, và nửa "ngày/tháng bị đảo" của lỗi 9. Một vài mục khác lại self-report thật — `TypeError` ở lỗi 1, lỗi 3 và ở `sorted` của lỗi 5, `ValueError: Invalid format string` ở nửa sau lỗi 9. Đó là nhóm may mắn: chúng gọi đúng tên vấn đề, việc còn lại chỉ là đọc thông báo.

---

### 1. Nghĩ rằng `timedelta` biết "một tháng"

```python
# ❌ Cố ý sai: hạn nợ "một tháng sau"
from datetime import date, timedelta
tra_no = date(2026, 1, 31) + timedelta(months=1)
print(tra_no)
```

**Triệu chứng:**

```text
TypeError: 'months' is an invalid keyword argument for __new__()
```

**Vì sao sai:** `timedelta` chỉ nhận `days`, `seconds`, `microseconds`, `milliseconds`, `minutes`, `hours`, `weeks`. Không có `months`/`years` **một cách có chủ ý**: độ dài một tháng thay đổi từ 28 đến 31 ngày, nên module này từ chối đoán hộ nghiệp vụ của bạn.

**Cách nghĩ để tự sửa:** viết ra luật của bạn trước. Hai luật hay gặp: "cùng số ngày, không có thì lùi về **ngày cuối của tháng đích**" và "cộng 30 ngày". Ví dụ luật thứ nhất.

Trước hết, bỏ hẳn ý nghĩ "`date` sẽ tự chỉnh hộ": nó **không** dời ngày sang tháng khác. `date` chỉ kiểm tra tính hợp lệ, và ba phép sau đều raise (đo trên 3.11.9, và đây cũng là ba dòng `# ❌` ở mục 1.2 của lý thuyết):

```python
from datetime import date
for bo in [(2026, 2, 30), (2026, 4, 31), (2026, 1, 32)]:
    try:
        print(bo, "->", date(*bo))
    except ValueError as e:
        print(bo, "->", e)
```

```text
(2026, 2, 30) -> day is out of range for month
(2026, 4, 31) -> day is out of range for month
(2026, 1, 32) -> day is out of range for month
```

Vậy phần "tháng đích không có ngày đó" là **việc của bạn**. Cách gọn dùng đúng module chuẩn `calendar` (thư viện chuẩn, không phải gói cài thêm):

```python
# 🔧 Luật: giữ ngày; nếu tháng đích không có ngày đó thì lùi về NGÀY CUỐI tháng đích
import calendar
from datetime import date


def cong_thang(d, so_thang):
    tong = d.month + so_thang
    nam = d.year + (tong - 1) // 12
    thang = (tong - 1) % 12 + 1
    ngay_cuoi_thang = calendar.monthrange(nam, thang)[1]
    return date(nam, thang, min(d.day, ngay_cuoi_thang))


for nguon, le in [((2026, 1, 31), 2), ((2026, 4, 30), 1), ((2026, 6, 30), 1),
                  ((2026, 1, 30), 2), ((2026, 1, 31), 12)]:
    print(date(*nguon), f"+{le}", cong_thang(date(*nguon), le))
print(cong_thang(date(2026, 1, 31), 1), cong_thang(date(2028, 1, 31), 1))
```

```text
2026-01-31 +2 2026-03-31
2026-04-30 +1 2026-05-30
2026-06-30 +1 2026-07-30
2026-01-30 +2 2026-03-30
2026-01-31 +12 2027-01-31
2026-02-28 2028-02-29
```

Bốn dòng đầu là chỗ bản "tiện tay" hay sai nhất. Nếu bạn viết `min(d.day, 28)` — con số 28 cố định, kiểu "tháng nào cũng an toàn" — thì `2026-01-31 +2 tháng` ra **2026-03-28** thay vì 2026-03-31, và mọi ngày từ 29 trở lên của các tháng 31 ngày đều bị cắt mất. Hai dòng cuối chứng minh phần còn lại của luật: tháng 2 **không có** ngày 31 nên bị kẹp thật (`2026-02-28`), và năm nhuận thì kẹp ở `2028-02-29` — `monthrange` tự trả lời cả hai, không cần thuộc luật nhuận.

---

### 2. Cộng giờ vào `date`, rồi tin rằng ngày đã sang

```python
# ❌ Cố ý sai: ca đêm 20:00 → 06:00 tính bằng date
from datetime import date, timedelta
bat_dau = date(2026, 9, 28)
ket_thuc = bat_dau + timedelta(hours=10)
print(bat_dau, "->", ket_thuc)
print("Ca vắt sang ngày mới:", bat_dau != ket_thuc)
```

**Triệu chứng:**

```text
2026-09-28 -> 2026-09-28
Ca vắt sang ngày mới: False
```

**Vì sao sai:** `date` không có đồng hồ. Tài liệu nói thẳng: khi cộng `timedelta` vào `date`, phần `seconds` và `microseconds` **bị bỏ qua** — mười giờ biến mất không một lời. Mọi báo cáo "số ngày có ca xuyên đêm" dựng trên phép này đều thiếu một.

**Cách nghĩ để tự sửa:** hỏi "đối tượng của tôi có giờ không?". Có thì làm việc với `datetime` ngay từ cửa đọc; `date` chỉ là thứ bạn **rút ra sau cùng** để làm nhãn nhóm (`c.bat_dau.date()` như trong ví dụ tổng hợp).

---

### 3. Trừ hai `time` để lấy độ dài

```python
# ❌ Cố ý sai: ca 6:30 → 14:00 dài bao lâu
from datetime import time
do_dai = time(14, 0) - time(6, 30)
print(do_dai)
```

**Triệu chứng:**

```text
TypeError: unsupported operand type(s) for -: 'datetime.time' and 'datetime.time'
```

**Vì sao sai:** `time` là **mốc trong một ngày**, không gắn với ngày nào, nên hiệu của hai mốc vô nghĩa với Python (và sẽ mơ hồ với ca đêm: `time(2, 0) - time(23, 0)` là 3 giờ hay −21 giờ?).

**Cách nghĩ để tự sửa:** ghép ngày vào trước bằng `datetime.combine`, trừ trên `datetime`, rồi lấy `total_seconds()`:

```python
# 🔧
from datetime import date, datetime, time
ngay = date(2026, 10, 1)
do_dai = datetime.combine(ngay, time(14, 0)) - datetime.combine(ngay, time(6, 30))
print(do_dai, do_dai.total_seconds() / 3600)   # 7:30:00  7.5
```

Nhớ rằng cách này chỉ đúng khi **hai mốc cùng một ngày**; ca xuyên đêm thì ngày của mốc thứ hai phải là ngày kế.

---

### 4. Dùng `replace(tzinfo=...)` như một phép quy đổi

```python
# ❌ Cố ý sai: đưa giờ New York về UTC
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
gio_ny = datetime(2026, 3, 8, 12, 0, tzinfo=ZoneInfo("America/New_York"))
print(gio_ny.replace(tzinfo=timezone.utc))
print(gio_ny.astimezone(timezone.utc))
```

**Triệu chứng:**

```text
2026-03-08 12:00:00+00:00
2026-03-08 16:00:00+00:00
```

**Vì sao sai:** hai dòng cho hai khoảnh khắc **khác nhau**, và dòng đầu không sai cú pháp nên không ai kêu. `replace` đổi **nhãn** mà giữ nguyên giờ hiển thị; `astimezone` giữ nguyên **khoảnh khắc** mà đổi giờ hiển thị. Muốn quy đổi thì chỉ `astimezone` mới đúng.

*(Trên Windows, hai dòng này chạy được là nhờ môi trường đã cài `tzdata`. Bỏ `tzdata` ra khỏi venv thì `ZoneInfo(...)` ở dòng đầu báo `ZoneInfoNotFoundError` — xem mục 1.6.)*

**Cách nghĩ để tự sửa:** đọc lại dòng mình vừa viết và tự hỏi "**đối tượng này đang ở múi nào trước khi tôi chạm vào nó?**". Nếu nó **naive** và bạn đang tuyên bố múi của nó → `replace`. Nếu nó **đã có múi** và bạn muốn nhìn nó bằng múi khác → `astimezone`.

---

### 5. Trộn dữ liệu naive với dữ liệu aware

```python
# ❌ Cố ý sai: hai nguồn, một cái có múi, một cái không
from datetime import datetime
lich = [datetime.fromisoformat("2026-10-01T09:00"),
        datetime.fromisoformat("2026-10-01T08:00+07:00")]
print(sorted(lich))
```

**Triệu chứng:**

```text
TypeError: can't compare offset-naive and offset-aware datetimes
```

**Vì sao sai:** `sorted` so bằng `<`, mà so naive với aware thì Python không biết giả định gì — nó chịu dừng. Nhưng cùng cặp object đó, **so bằng lại không dừng**:

```python
# ❌ Cố ý sai tiếp: tìm mốc khớp trong danh sách hỗn hợp
from datetime import datetime, timezone
naive = datetime(2026, 10, 1, 8)
aware = datetime(2026, 10, 1, 8, tzinfo=timezone.utc)
print(naive == aware)
print([m for m in [naive, aware] if m == datetime(2026, 10, 1, 8, tzinfo=timezone.utc)])
```

```text
False
[datetime.datetime(2026, 10, 1, 8, 0, tzinfo=datetime.timezone.utc)]
```

Dòng `False` mới là thứ đáng sợ: tài liệu ghi naive và aware **không bao giờ bằng nhau**. Một vòng lặp "tìm bản ghi đúng giờ này" vì thế trả về **rỗng** mãi mãi, chạy êm, không traceback.

**Cách nghĩ để tự sửa:** mọi phép trừ và so sánh đều giả định **hai object cùng trạng thái**. Hãy aware hóa ở cửa đọc (hàm `doc()` trong ví dụ tổng hợp làm đúng một việc đó), rồi giữ cho cả chương trình chỉ có một kiểu. Nếu bạn không chắc, in `type(m).__name__, m.tzinfo` của hai object — hai chữ `None`/`UTC` trả lời hết câu hỏi.

---

### 6. Dùng `defaultdict[...]` để "thử" xem key đã có chưa

```python
# ❌ Cố ý sai: đếm danh sách ra vào
from collections import defaultdict
diem_danh = defaultdict(int)
for lan_vao in ["An", "An", "Binh"]:
    diem_danh[lan_vao] += 1
    if diem_danh["Chi"]:
        print("Chi den")
print(dict(diem_danh), len(diem_danh))
```

**Triệu chứng:**

```text
{'An': 2, 'Chi': 0, 'Binh': 1} 3
```

**Vì sao sai:** `[]` trên `defaultdict` **gọi factory, chèn kết quả vào dict, rồi mới trả**. Dòng `if diem_danh["Chi"]` chỉ muốn *đọc*, nhưng đã tạo ra một nhân viên chưa từng đến. Kéo theo hai hậu quả hiển thị trong một dòng trên: báo cáo có `Chi: 0`, và `len()` không còn là "số người thật".

**Cách nghĩ để tự sửa:** phân biệt hai việc — **ghi** (cần `defaultdict`) và **đọc/kiểm tra** (không được biến dict thành dữ liệu). Dùng `.get(key)` hoặc `key in dd`: cả hai **không** gọi factory (đã đo trên 3.11.9). Hoặc dùng `Counter`, vì key lạ trả `0` mà **không** chèn.

---

### 7. `groupby`: quên sắp, và giữ nhóm quá lâu

```python
# ❌ Cố ý sai: gom hàng theo màu, rồi mới đọc từng nhóm
from itertools import groupby
ds = [{"mau": "ao", "ten": "A"}, {"mau": "quan", "ten": "B"}, {"mau": "ao", "ten": "C"}]
kq = [(k, nh) for k, nh in groupby(ds, key=lambda r: r["mau"])]
print([(k, list(nh)) for k, nh in kq])
```

**Triệu chứng:**

```text
[('ao', []), ('quan', []), ('ao', [])]
```

**Vì sao sai:** hai lỗi chồng lên nhau, và cả hai đều **im lặng**.
(1) `groupby` chỉ gom phần tử **liền kề**; dữ liệu chưa sắp nên `ao` bị tách thành hai nhóm — thấy rõ ở key `ao` xuất hiện hai lần.
(2) Mỗi nhóm là một iterator **chết ngay khi vòng ngoài nhích tới**. Bạn giữ `(k, nh)` rồi mới `list(nh)` ở vòng sau → mọi nhóm rỗng. `Counter`/`dict` dựng từ đó cho bạn "0 món mỗi loại", trông như dữ liệu trống chứ không như code sai.

Sửa từng lỗi một, và kiểm chứng bằng cách in **ngay trong vòng lặp**:

```python
# 🔧 sắp trước, dùng nhóm ngay khi còn sống
from itertools import groupby
ds = [{"mau": "ao", "ten": "A"}, {"mau": "quan", "ten": "B"}, {"mau": "ao", "ten": "C"}]
da_sap = sorted(ds, key=lambda r: r["mau"])
for k, nh in groupby(da_sap, key=lambda r: r["mau"]):
    print(k, [x["ten"] for x in nh])
```

```text
ao ['A', 'C']
quan ['B']
```

**Cách nghĩ để tự sửa:** tự hỏi "**tôi có cần giữ nhóm để đọc sau không?**". Có → `defaultdict(list)` (gom vào list, đọc lúc nào cũng được). Không → `groupby`, với điều kiện sắp bằng **đúng** `key` sẽ nhóm. Nếu kết quả là những nhóm cỡ 1 lắt nhắt, nghi số một là `sorted` thiếu hoặc `key` không khớp.

---

### 8. Trừ hai `Counter` để tìm chênh lệch tồn kho

```python
# ❌ Cố ý sai: kho hệ thống trừ kho thực tế
from collections import Counter
he_thong = Counter({"ao": 2, "quan": 1})
thuc_te = Counter({"ao": 1, "quan": 1, "hat": 3})
print(he_thong - thuc_te)
```

**Triệu chứng:**

```text
Counter({'ao': 1})
```

**Vì sao sai:** `+` và `-` trên `Counter` **lọc mọi count ≤ 0** (tài liệu: phép `-` "keeping only positive counts"). Ba chuyện xảy ra thật bị nén còn một con số: khớp một cái `quan`, **thiếu** 3 `hat` (biến mất), **thừa** 1 `ao` (còn lại, nhưng không nói đó là thừa hay thiếu). Người đọc thấy `ao: 1` và hiểu sai hướng.

**Cách nghĩ để tự sửa:** muốn giữ **số âm** — tức muốn biết "thiếu bao nhiêu" — dùng `subtract()`, nhớ rằng nó sửa tại chỗ và trả `None`:

```python
# 🔧
from collections import Counter
he_thong = Counter({"ao": 2, "quan": 1})
leech = Counter(he_thong)
leech.subtract(Counter({"ao": 1, "quan": 1, "hat": 3}))
print(leech)   # Counter({'ao': 1, 'quan': 0, 'hat': -3})
```

Sau đó phân nhánh theo **dấu** của từng value sẽ cho báo cáo "thừa / thiếu / khớp" đúng ba loại.

---

### 9. Tin `strptime` khi ngày/tháng bị đảo — và tin `strftime` khi sang Windows

```python
# ❌ Cố ý sai: file đang ghi kiểu Mỹ (tháng trước), áp mẫu ngày-trước
from datetime import datetime
print(datetime.strptime("10/01/2026", "%d/%m/%Y"))
try:
    datetime.strptime("13/10/2026", "%m/%d/%Y")
except ValueError as e:
    print(e)
```

**Triệu chứng:**

```text
2026-01-10 00:00:00
time data '13/10/2026' does not match format '%m/%d/%Y'
```

**Vì sao sai:** dòng đầu là lỗi thật: `%d/%m/%Y` đọc "10/01" thành **10 tháng 1**, còn người ghi file nghĩa là **1 tháng 10**. Một ngày hợp lệ, nên không có bất kỳ tín hiệu nào. Dòng thứ hai cho thấy ngay cả khi bị chặn, `strptime` cũng phàn nàn về **format**, không nói "tháng 13 không tồn tại" — đọc thông báo mà đoán nguyên nhân sẽ đoán sai.

Cùng mục này nhưng ở chiều in, có một cạm khác phụ thuộc nền tảng:

```python
# ❌ Cố ý sai: tạo dữ liệu bằng strftime với đặc tả ngoài chuẩn
from datetime import datetime, timezone, timedelta
dt = datetime(2026, 10, 1, 15, 5, tzinfo=timezone(timedelta(hours=7)))
print(dt.strftime("%z"))    # '+0700' — nằm trong danh sách "commonly used" của docstring
print(dt.strftime("%-d"))
```

**Triệu chứng:**

```text
+0700
ValueError: Invalid format string
```

**Vì sao sai:** `%-d` (ngày không đệm 0) và `%:z` **không nằm trong danh sách đặc tả mà Python cam kết**. Docstring cài sẵn trên máy bạn — `time.strftime.__doc__` — chỉ liệt kê các mã "commonly used", rồi chốt: *"Other codes may be available on your platform. See documentation for the C library strftime function."* Đo trên 3.11.9/Windows: cả hai bị từ chối bằng `ValueError: Invalid format string`. Trên Linux/BSD chúng phổ biến hơn, nhưng **không được đo ở đây** — và đó chính là vấn đề: `strftime` giao việc cho C library của nền tảng, nên code dính mã ngoài chuẩn chạy êm trên máy bạn và nổ trên máy người nhận file.

**Cách nghĩ để tự sửa:** tách hai việc. **Dữ liệu** thì `isoformat()`/`fromisoformat()` — hai hàm này là của Python, không đi qua C library, nên như nhau trên mọi nền tảng. **Chữ cho người đọc** thì `strftime`, và nếu cần format ngoài chuẩn thì kiểm tra trên đúng nền tảng sẽ chạy production. Với ngày/tháng: đừng sửa `strptime` bằng cách đoán — hãy hỏi nguồn dữ liệu ghi theo chuẩn nào, và nếu nghi ngờ thì `raise` một `ValueError` của bạn khi ngày > 12 xuất hiện ở ô tháng (Bài 03 §1.4).

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
