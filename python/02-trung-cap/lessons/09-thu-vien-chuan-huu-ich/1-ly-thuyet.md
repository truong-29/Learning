# Bài 09 — Kiến thức cơ bản

> Track: Trung cấp (Intermediate) · Bài 09

## 📖 1. Kiến thức cơ bản

### 1.1. Ba việc lặp lại, và Python đã viết sẵn

Nhìn lại code bạn đã viết ở Bài 07 và Bài 08, ba việc sau xuất hiện mãi:

- **đếm** xem mỗi giá trị gặp bao nhiêu lần (`d[key] = d.get(key, 0) + 1` — đúng dòng đó bạn đã viết trong ví dụ log ở `2-vi-du-tong-hop.md` của Bài 07, và viết lại trong decorator đếm số lần gọi ở Bài 08 mục 1.9);
- **gom nhóm** theo một tiêu chí rồi mới duyệt từng nhóm;
- **tính thời gian**: dài bao lâu, từ khi nào tới khi nào, thứ mấy trong tuần — ba việc mà tám bài trước **chưa** cho bạn kiểu dữ liệu riêng để làm.

Cả ba đều có sẵn trong thư viện chuẩn — `datetime`, `collections`, `itertools` — ba module **không cần cài thêm**, chỉ cần `import`. Bài này học cách dùng **đúng**, vì cả ba đều có chỗ "chạy được nhưng âm thầm sai", khó nhìn hơn nhiều so với `TypeError`.

Một quy tắc đọc hiểu xuyên suốt: module chuẩn cho **công cụ**, không cho **hợp đồng dữ liệu**. `Counter` không biết "một ca trực" là gì; bạn vẫn phải tự định nghĩa hai bản ghi nào được tính là trùng (Bài 04, mục `__eq__`).

### 1.2. Bốn object thời gian: phép nào được, phép nào không

| Họ | Là gì | Phép hợp lệ |
|---|---|---|
| `date` | ngày thuần (năm, tháng, ngày) | `date + timedelta` → `date`; `date - date` → `timedelta` |
| `time` | giờ thuần (giờ, phút, giây) | so sánh được, **không trừ được nhau** |
| `datetime` | ngày + giờ | `± timedelta` → `datetime`; `datetime - datetime` → `timedelta` |
| `timedelta` | **độ dài**, không phải một mốc | cộng/trừ `timedelta` |

```python
from datetime import date, time, datetime, timedelta

print(date(2026, 10, 1) + timedelta(days=7))                 # 2026-10-08
print(datetime(2026, 10, 1, 15, 30) - datetime(2026, 10, 1, 9, 0))   # 6:30:00
print(timedelta(days=1, hours=25, minutes=90))                # 2 days, 2:30:00
print((timedelta(days=2, hours=2, minutes=30)).total_seconds())   # 181800.0
```

`timedelta` luôn **chuẩn hóa** về đúng ba thành phần `(days, seconds, microseconds)` — đó là lý do dòng thứ ba in ra `2 days, 2:30:00` chứ không phải "25 giờ". Vì vậy **không có** `.hours` hay `.minutes`:

```python
from datetime import timedelta
try:
    timedelta(hours=50).hours
except AttributeError as e:
    print(e)   # 'datetime.timedelta' object has no attribute 'hours'
print(timedelta(hours=50).days, timedelta(hours=50).seconds)   # 2 7200
```

`.seconds` chỉ là **phần dư dưới một ngày** (7200 giây = 2 giờ, trong khi cả độ dài là 50 giờ). Muốn số giờ, dùng `total_seconds()/3600`.

Hai chỗ phải nhớ vì chúng đánh lừa:

```python
from datetime import date, time, datetime, timedelta
print(date(2026, 10, 1) + timedelta(seconds=3600))   # 2026-10-01 — một giờ bị bỏ rơi
try:
    time(10, 0) - time(9, 0)
except TypeError as e:
    print(e)   # unsupported operand type(s) for -: 'datetime.time' and 'datetime.time'
```

- `date` không có đồng hồ, nên tài liệu ghi rõ `timedelta.seconds` và `.microseconds` **bị bỏ qua** khi cộng vào `date`. Muốn giữ giờ thì làm việc với `datetime`.
- Hai `time` **không trừ được nhau**. Muốn biết "ca 9:00–10:00 dài bao lâu", ghép ngày vào trước bằng `datetime.combine`:

```python
from datetime import date, time, datetime
bat_dau = datetime.combine(date(2026, 10, 1), time(9, 0))
ket_thuc = datetime.combine(date(2026, 10, 1), time(10, 0))
print(ket_thuc - bat_dau)   # 1:00:00
```

`timedelta` chỉ nhận `days`, `seconds`, `microseconds`, `milliseconds`, `minutes`, `hours`, `weeks`. **Không có `months`, không có `years`**, vì số ngày trong một tháng không cố định — module này không đoán thay bạn:

```python
from datetime import timedelta
try:
    timedelta(months=1)
except TypeError as e:
    print(e)   # 'months' is an invalid keyword argument for __new__()
```

Cộng "một tháng" luôn là **quyết định nghiệp vụ: cùng số ngày tháng sau** (`01/02 → 01/03`) hay **30 ngày sau** (`01/02 → 03/03`). Chọn một, ghi ra, rồi dùng `date.replace(month=...)` — và chuẩn bị tinh thần vì ngày không tồn tại sẽ đập lại:

```python
from datetime import date
date(2026, 2, 30)   # ValueError: day is out of range for month
date(2026, 13, 1)   # ValueError: month must be in 1..12
```

Hai dòng cuối chỉ *demo* (chúng raise), không chạy tới. Range còn bị chặn ở hai đầu: `date(1, 1, 1) - timedelta(days=1)` cho `OverflowError: date value out of range`, vì module chỉ làm việc từ `MINYEAR` đến `MAXYEAR`.

Còn "thứ mấy trong tuần" — việc thứ ba mà mục 1.1 đã hứa — có hai hàm, và chúng khác nhau ở **số khởi đầu** (đã đo trên `date(2026, 10, 1)`, một ngày Thứ Năm):

```python
from datetime import date, timedelta

ngay = date(2026, 10, 1)
print(ngay.weekday(), ngay.isoweekday())        # 3 4  — cùng một ngày, hai thang
thoi = ngay - timedelta(days=ngay.weekday())
print(thoi, thoi.weekday())                     # 2026-09-28 0 — Thứ Hai của tuần chứa nó
print(date(2026, 10, 5).weekday())              # 0    — ngày kế tiếp là Thứ Hai
```

`weekday()` đếm **từ 0 = Thứ Hai** đến 6 = Chủ Nhật; `isoweekday()` đếm **từ 1 = Thứ Hai** đến 7 = Chủ Nhật. Muốn in tên thứ cho người đọc mà không phụ thuộc locale, hãy tự giữ một list bảy chuỗi và index bằng `weekday()` (`THU[ngay.weekday()]`) — đó là cách `2-vi-du-tong-hop.md` làm; còn `strftime("%a")` thì phụ thuộc máy, chuyện của mục 1.4.

### 1.3. Đọc chuỗi thành mốc, in mốc thành chuỗi

Dữ liệu đến từ file và API dưới dạng **chuỗi**. Hai hàm nên thử trước tiên, vì chúng không đòi bạn nhớ mẫu định dạng:

```python
from datetime import datetime
m = datetime.fromisoformat("2026-10-01T13:45:30")
print(m)              # 2026-10-01 13:45:30
print(type(m).__name__)   # datetime
print(m.isoformat())     # 2026-10-01T13:45:30
```

`fromisoformat` trên Python 3.11 **rộng hơn hẳn** 3.7–3.10 (tài liệu: *"Changed in version 3.11: Previously, this method only supported formats that could be emitted by `date.isoformat()` or `datetime.isoformat()`"*):

```python
from datetime import datetime
print(datetime.fromisoformat("2026-10-01"))                  # 2026-10-01 00:00:00
print(datetime.fromisoformat("20261001"))                    # 2026-10-01 00:00:00
print(datetime.fromisoformat("2026-10-01 13:45:30.123"))     # 2026-10-01 13:45:30.123000
print(datetime.fromisoformat("2026-10-01T13:45:30Z"))        # 2026-10-01 13:45:30+00:00
print(datetime.fromisoformat("2026-W40-3"))                  # 2026-09-30 00:00:00  (tuần ISO)
```

Nhưng "rộng hơn" ≠ "nhận mọi thứ":

```python
from datetime import datetime
try:
    datetime.fromisoformat("01/10/2026")
except ValueError as e:
    print(e)   # Invalid isoformat string: '01/10/2026'
try:
    datetime.fromisoformat("2026-274")
except ValueError as e:
    print(e)   # Invalid isoformat string: '2026-274'
```

Và cùng họ `ValueError` nhưng **hai tầng khác nhau** sinh ra hai thông báo khác nhau (Bài 03 đã dạy đọc dòng cuối traceback để biết lỗi đến từ tầng nào):

```python
from datetime import datetime
try:
    datetime.fromisoformat("2026-13-01")
except ValueError as e:
    print(e)   # month must be in 1..12   <- chuỗi đúng dạng, giá trị sai
```

Chuỗi không theo ISO thì dùng `strptime` (p = parse — đọc vào), `strftime` (f = format — in ra):

```python
from datetime import datetime
print(datetime.strptime("01/10/2026 09:30", "%d/%m/%Y %H:%M"))   # 2026-10-01 09:30:00
print(datetime(2026, 10, 1, 15, 5).strftime("%d/%m/%Y %H:%M"))   # 01/10/2026 15:05
print(datetime(2026, 10, 1, 15, 5).strftime("%I:%M %p"))         # 03:05 PM — `%p` thuộc nhóm phụ thuộc locale, xem mục 1.4
```

`strftime` còn dùng được trực tiếp trong f-string: phần sau dấu `:` của một `datetime` được giao cho `strftime` (đây là lý do f-string **không** dùng được dấu `:` trong phần định dạng ngày giờ):

```python
from datetime import datetime
ca = datetime(2026, 10, 1, 15, 5)
print(f"Vào lúc {ca:%d/%m/%Y %H:%M}")   # Vào lúc 01/10/2026 15:05
```

### 1.4. `strptime`: chiều đọc khó tính, chiều in phụ thuộc máy

**Ở chiều đọc, nó dễ tính hơn bạn tưởng.** Chuỗi không đệm số 0 vẫn khớp mẫu hai chữ số:

```python
from datetime import datetime
print(datetime.strptime("1/10/2026", "%d/%m/%Y"))   # 2026-10-01 00:00:00
print(datetime.strptime("2026-10-1", "%Y-%m-%d"))   # 2026-10-01 00:00:00
```

Hệ quả: nếu file đang theo kiểu **tháng-trước** (`10/01/2026` = 10 tháng 1) mà bạn áp `%d/%m/%Y` (ngày-trước), bạn nhận về **10 tháng 1** — một ngày hợp lệ, **không lỗi, sai bét**:

```python
from datetime import datetime
print(datetime.strptime("10/01/2026", "%d/%m/%Y"))   # 2026-01-10 00:00:00
```

Nhiều ngày vẫn khớp khi tráo `%d`/`%m`. Trường hợp duy nhất bị chặn là khi con số vượt range của **chỗ nó rơi vào**:

```python
from datetime import datetime
try:
    datetime.strptime("13/10/2026", "%m/%d/%Y")
except ValueError as e:
    print(e)   # time data '13/10/2026' does not match format '%m/%d/%Y'
```

Đọc kỹ thông báo: `strptime` phàn nàn về **format**, không nói "tháng 13 không tồn tại". Kết luận thật sự của mục này: **không có hàng rào nào bảo vệ bạn khỏi nhầm ngày/tháng** — muốn an toàn thì dùng ISO (`fromisoformat`) hoặc kiểm tra nghiệp vụ và tự `raise` (Bài 03 §1.4).

**Hai chữ số năm có luật cắt:** `69`–`99` → 1900s, `00`–`68` → 2000s:

```python
from datetime import datetime
print(datetime.strptime("26-01-01", "%y-%m-%d").year)   # 2026
print(datetime.strptime("99-01-01", "%y-%m-%d").year)   # 1999
```

**Ở chiều in, Python giao việc cho C library của nền tảng.** Docstring cài sẵn trên máy bạn (`time.strftime.__doc__`) chỉ liệt kê các đặc tả "commonly used", gắn nhãn **locale** cho sáu cái `%a %A %b %B %c %p` ("Locale's abbreviated weekday name", …), và chốt: *"Other codes may be available on your platform. See documentation for the C library strftime function."* Nghĩa là tên thứ/tên tháng đến từ locale của **máy**, không phải từ code của bạn — máy soạn bài (Windows, locale tiếng Anh) in `2026-10-01` thành `Thursday`, `strftime("%a")` thành `Thu`, `%B` thành `October`.

Vì cùng một lý do, có những đặc tả **không tồn tại** trên nền tảng của bạn dù dân Linux/BSD dùng hằng ngày. Đo trên 3.11.9/Windows — chiều ngược lại (Linux ra gì) **chưa được đo ở đây**:

```python
from datetime import datetime, timezone, timedelta
dt = datetime(2026, 10, 1, 15, 5, tzinfo=timezone(timedelta(hours=7)))
print(dt.strftime("%z"))    # +0700        — đặc tả chuẩn, Windows có
print(dt.strftime("%Z"))    # UTC+07:00
try:
    dt.strftime("%:z")      # quen mặt trên Linux/BSD
except ValueError as e:
    print(e)                # Invalid format string  — Windows từ chối
try:
    dt.strftime("%-d")      # ngày không đệm 0
except ValueError as e:
    print(e)                # Invalid format string  — cũng bị từ chối
```

Bài học: đừng dùng `strftime` để tạo **dữ liệu** rồi đọc lại — hãy dùng `isoformat()` (mọi nền tảng, và `fromisoformat` tiêu thụ được). `strftime` dành cho **chữ in cho người đọc**.

### 1.5. Naive và aware: ba số phận khác nhau

Mốc thời gian chia làm hai trạng thái, phân biệt bằng `tzinfo`:

```python
from datetime import datetime, timezone
naive = datetime(2026, 10, 1, 9)
aware = datetime(2026, 10, 1, 9, tzinfo=timezone.utc)
print(naive.tzinfo, "|", aware.tzinfo)   # None | UTC
```

`naive` không nói nó ở múi nào, mà "9:00 ở Hà Nội" và "9:00 ở London" là hai **khoảnh khắc khác nhau**. Khi trộn hai loại, ba phép đi ba đường (bốn dòng dưới đều đã chạy trên 3.11.9):

| Phép | Kết quả |
|---|---|
| `aware - naive` | `TypeError: can't subtract offset-naive and offset-aware datetimes` |
| `aware < naive` | `TypeError: can't compare offset-naive and offset-aware datetimes` |
| `aware == naive` | `False` — **không** lỗi |
| `sorted([naive, aware])` | `TypeError` (vì sắp dùng `<`) |

Hàng thứ ba nguy hiểm nhất: so **bằng** không báo gì, chỉ trả `False`. Vòng `if diem_trong_file == moc_thoi_gian:` vì thế có thể không bao giờ vào nhánh, chạy êm, và cho kết quả rỗng.

Kỷ luật làm việc: **aware hóa ngay ở cửa đọc** (mục 1.6), và nếu hệ thống chỉ dùng một múi cố định thì khai báo một lần rồi giữ nguyên — đừng để `tzinfo=None` lọt vào vòng trong.

Một câu hỏi bạn sẽ gặp khi đọc code người khác: `datetime.utcnow()`. Trên Python 3.11 nó **chạy bình thường, không cảnh báo gì** (đã đo), nhưng tài liệu đánh dấu *Deprecated since version 3.12* — và nó trả về object **naive** chứa giờ UTC, tức đúng cái bẫy mục này. Hãy viết bản aware:

```python
from datetime import datetime, timezone
print(datetime.now(timezone.utc).tzinfo)   # UTC
```

### 1.6. Gắn múi giờ: `replace` là đóng dấu, `astimezone` là quy đổi

Hai hàm trông giống nhau nhưng làm hai việc **ngược nhau**. Đo trên 3.11.9:

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
ny = ZoneInfo("America/New_York")
m = datetime(2026, 3, 8, 12, 0, tzinfo=ny)
print(m.replace(tzinfo=timezone.utc))   # 2026-03-08 12:00:00+00:00  — vẫn 12:00
print(m.astimezone(timezone.utc))       # 2026-03-08 16:00:00+00:00  — cùng khoảnh khắc, giờ khác
```

- `replace(tzinfo=...)`: "**khoảnh khắc này** đổi nhãn múi, giữ nguyên giờ đang hiển thị". Dùng khi bạn có giờ địa phương **naive** vừa đọc từ file và muốn tuyên bố "đây là UTC+7" — đó chính là cách ví dụ ở Bài tập tổng hợp làm.
- `astimezone(...)`: "**cùng khoảnh khắc** nhưng hiển thị ở múi khác". Dùng khi quy đổi, khi so sánh, khi in ra UTC.

Nhầm `replace` với `astimezone` là bug **không có tín hiệu**: chương trình vẫn chạy, lịch vẫn in. Thứ đổi là **khoảnh khắc** mà object mang, kèm chữ hiển thị và nhãn ngày — chứ **không** phải độ dài giữa hai mốc: nếu cả hai mốc cùng bị đổi nhãn thì hiệu số vẫn đúng. Đó là lý do báo giờ công có thể vẫn xanh trong khi báo cáo gom theo ngày đã sai (đo thật trong `2-vi-du-tong-hop.md`).

`zoneinfo` cần cơ sở dữ liệu tên zone (IANA). Linux/macOS thường có sẵn trong hệ thống; **Windows thì không**, nên phải cài gói trong venv (Bài 05 §1.8):

```bash
# trong venv của dự án
python -m pip install tzdata
```

Nghe đơn giản, nhưng đây là chỗ "thiếu thư viện" đội lốt "dữ liệu sai". Thí nghiệm đã chạy trên máy này (Windows, Python 3.11.9, venv sạch tạo bằng `python -m venv`):

```text
venv chưa cài tzdata      -> ZoneInfoNotFoundError: 'No time zone found with key Asia/Ho_Chi_Minh'
venv sau khi cài `tzdata`  -> datetime(..., tzinfo=ZoneInfo("Asia/Ho_Chi_Minh")).utcoffset() = 7:00:00
```

Hai dòng trên nói rằng **cùng một tên zone hợp lệ** có thể chạy hoặc lỗi tùy môi trường. Trong ví dụ kế tiếp, `timezone(timedelta(hours=7))` tự tạo offset cố định; các phép tính chỉ dùng `date`, `datetime`, `timedelta` và offset này không tra tên zone nên không cần cơ sở dữ liệu. Nếu dựng `ZoneInfo("Asia/Ho_Chi_Minh")`, Python phải tra cơ sở dữ liệu — trường hợp đó được minh họa riêng bên dưới:

```python
from datetime import date, datetime, timedelta, timezone

mui_7 = timezone(timedelta(hours=7))       # không phải tên zone -> không cần tzdata
print(mui_7)                               # UTC+07:00
print(datetime(2026, 10, 1, 12, tzinfo=mui_7).isoformat())        # 2026-10-01T12:00:00+07:00
print(datetime(2026, 10, 2, 1, tzinfo=mui_7) - datetime(2026, 10, 1, 20, tzinfo=mui_7))   # 5:00:00
print(date(2026, 10, 1) + timedelta(days=5))                     # 2026-10-06
print(datetime.fromisoformat("2026-10-01T13:45:30+07:00"))       # 2026-10-01 13:45:30+07:00
```

Ngược lại, **dựng `ZoneInfo` từ tên** là lúc Python phải đi tìm cơ sở dữ liệu (của hệ thống trên Linux/macOS, hoặc gói `tzdata` trên Windows):

```python
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

# chỉ chạy khi môi trường TÌM THẤY cơ sở dữ liệu múi giờ
print(datetime(2026, 10, 1, 12, tzinfo=ZoneInfo("Asia/Ho_Chi_Minh")).utcoffset())   # 7:00:00

# và đây là hình dạng lỗi khi KHÔNG tìm thấy — cùng một lỗi cho tên thật và tên bịa:
try:
    ZoneInfo("Asia/Not_A_Zone")
except ZoneInfoNotFoundError as e:
    print(type(e).__name__, e)   # ZoneInfoNotFoundError 'No time zone found with key Asia/Not_A_Zone'
```

Trong venv chưa cài `tzdata` ở trên, dòng `ZoneInfo("Asia/Ho_Chi_Minh")` **không in ra `7:00:00`** — nó raise đúng `ZoneInfoNotFoundError` y như tên bịa. Đó là lý do cần biết mình đang dùng loại nào: offset tự khai báo thì chắc chắn chạy; tên zone thì phụ thuộc môi trường (Linux/macOS thường có sẵn, Windows thì không).

`ZoneInfoNotFoundError` kế thừa `KeyError` (`ZoneInfoNotFoundError → KeyError → LookupError → Exception`), nên bẫy nó bằng `except KeyError` cũng được (Bài 03 §1.2: `except` cha bắt luôn `except` con).

Tên zone thật sự cần khi múi đó **đổi theo mùa** (DST). Việt Nam không có DST; dữ liệu quốc tế thì có, và Python phân biệt hai giờ chồng nhau bằng `fold`:

```python
from datetime import datetime
from zoneinfo import ZoneInfo
ny = ZoneInfo("America/New_York")
gio_trong = datetime(2026, 11, 1, 1, 0, tzinfo=ny)   # 1:00 sáng xảy ra HAI lần
print(gio_trong.utcoffset(), gio_trong.tzname())      # -1 day, 20:00:00 EDT
print(gio_trong.replace(fold=1).utcoffset(), gio_trong.replace(fold=1).tzname())   # -1 day, 19:00:00 EST
```

`-1 day, 20:00:00` là cách Python in một `timedelta` **âm** — đó là −4 giờ, không phải "một ngày". Đây là hệ quả của việc `timedelta` chỉ chứa `(days, seconds, microseconds)` với `seconds` luôn ≥ 0 (mục 1.2); đừng đọc theo nghĩa đen, hãy gọi `total_seconds()`.

### 1.7. `Counter` — cái máy đếm

```python
from collections import Counter
c = Counter(["ao", "quan", "ao", "mu", "quan", "ao"])
print(c)                   # Counter({'ao': 3, 'quan': 2, 'mu': 1})
print(c.most_common(2))    # [('ao', 3), ('quan', 2)]
print(c["khong_ao"])       # 0
print("khong_ao" in c)     # False — key KHÔNG mọc thêm
```

Ba điều làm `Counter` đáng hơn dict thường:

- key chưa có trả **`0` mà không chèn** — nên `for key in c` chỉ duyệt những thứ thật sự xuất hiện (đối lập hẳn `defaultdict`, mục 1.8);
- `most_common(n)` sắp giúp bạn, và khi **hòa điểm thì giữ thứ tự gặp trước**: `Counter("bbaa").most_common()` → `[('b', 2), ('a', 2)]`. "Gặp trước" tính theo thứ tự dữ liệu **bạn đưa vào**, nên đảo thứ tự file là đảo thứ hạng của hai mục hòa — nếu thứ hạng hòa có ý nghĩa, hãy tự thêm tiêu chí phụ (Bài 02 §1.7 đã nói tuple so từ trái sang phải);
- đếm trực tiếp từ **generator expression** (Bài 01), không cần list trung gian:

```python
from collections import Counter
dòng = ["ao|1", "quan|2", "ao|3"]
print(Counter(d.split("|")[0] for d in dòng))   # Counter({'ao': 2, 'quan': 1})
```

Các phép tính và ba chỗ cần đọc kỹ:

```python
from collections import Counter
a, b = Counter("aab"), Counter("abc")
print(a + b)   # Counter({'a': 3, 'b': 2, 'c': 1})
print(a - b)   # Counter({'a': 1})                  — mất hẳn 'c'
print(a & b)   # Counter({'a': 1, 'b': 1})          — min
print(a | b)   # Counter({'a': 2, 'b': 1, 'c': 1})  — max
```

- `+` và `-` **lọc** mọi count ≤ 0: `a - b` cho `{'a': 1}` chứ không cho `{'c': -1}`. Muốn số âm, dùng `subtract()`.
- `subtract()` **sửa tại chỗ và trả `None`** (giống `list.append` ở Bài 07 Track 01):

```python
from collections import Counter
c = Counter({"ao": 3, "quan": 1})
print(c.subtract(Counter({"ao": 2, "hat": 1})))   # None
print(c)   # Counter({'ao': 1, 'quan': 1, 'hat': -1})
```

- `elements()` sinh lại mỗi phần tử theo count và **bỏ qua** count < 1:

```python
from collections import Counter
print(sorted(Counter({"x": 2, "y": -1, "z": 0}).elements()))   # ['x', 'x']
```

Hai tác dụng phụ ít người biết, đã đo trên 3.11.9: `Counter({"a": 0}) == Counter()` là **`True`** (bằng nhau theo *lượng*, không theo danh sách key), và `Counter([{"ten": "An"}])` raise `TypeError: unhashable type: 'dict'` — muốn đếm theo một **trường** của dict thì đưa generator của trường đó vào, hoặc đổi sang `namedtuple` (mục 1.9). Tổng và số nhãn đang có: `sum(c.values())` và `len(c)`.

### 1.8. `defaultdict` — tiện một dòng, đổi lấy một tác dụng phụ

```python
from collections import defaultdict
g = defaultdict(list)              # factory là hàm KHÔNG tham số
g["ao"].append("Ao len")
print(dict(g))    # {'ao': ['Ao len']}
print(g["hat"])   # []  — không lỗi
print(dict(g))    # {'ao': ['Ao len'], 'hat': []}   — key MỌC thêm
```

Toàn bộ đánh đổi nằm ở hai bước cuối: đọc `g[key]` với key chưa có khiến Python **gọi factory, chèn kết quả vào dict, rồi mới trả** (tài liệu mô tả đúng thứ tự đó). Trong báo cáo, chuyện này thành tai nạn:

```python
from collections import defaultdict
dd = defaultdict(int)
for lan_vao in ["An", "An", "Binh"]:
    dd[lan_vao] += 1
    if dd["Chi"]:            # chỉ "thử xem có ai không" — nhưng đã chèn 'Chi': 0
        print("co")
print(dict(dd), len(dd))     # {'An': 2, 'Chi': 0, 'Binh': 1} 3
```

Báo cáo in ra một nhân viên chưa từng đi làm, và `len(dd)` không còn là "số người". Ba cách phòng:

| Muốn gì | Dùng |
|---|---|
| tạo nhóm khi gặp key mới | `defaultdict(list)`, và **đừng** dùng `[]` để thử |
| chỉ đọc, không đổi dict | `.get(key)` hoặc `key in dd` — cả hai **không** gọi factory (đã đo) |
| cộng mà không tạo key | dict thường + `d[k] = d.get(k, 0) + 1`, hoặc `Counter` |

Factory nhận không tham số nên `list`/`int`/`set` dùng trực tiếp được; muốn lồng hai tầng thì bọc `lambda`:

```python
from collections import defaultdict
m = defaultdict(lambda: defaultdict(list))
m["T2"]["An"].append("ca dau")
print({k: dict(v) for k, v in m.items()})   # {'T2': {'An': ['ca dau']}}
```

`defaultdict` là **con của dict**, nên đi qua `json.dumps` (Bài 06) bình thường: `json.dumps(defaultdict(list, {"a": [1]}))` cho `'{"a": [1]}'`.

### 1.9. `namedtuple` — bản ghi có tên, vẫn là tuple

```python
from collections import namedtuple
Ca = namedtuple("Ca", ["nhan_vien", "bat_dau", "ket_thuc"])
c = Ca("An", "2026-09-28T20:00", "2026-09-29T06:00")
print(c)                    # Ca(nhan_vien='An', bat_dau='2026-09-28T20:00', ket_thuc='2026-09-29T06:00')
print(c.nhan_vien, c[0])    # An An
print(Ca._fields)           # ('nhan_vien', 'bat_dau', 'ket_thuc')
print(c == ("An", "2026-09-28T20:00", "2026-09-29T06:00"))   # True
```

Ba thứ dict thường không cho: **gõ sai tên là lỗi ngay** (`AttributeError`, thay vì `.get()` trả `None` trong im lặng — Bài 06 đã gặp kiểu hỏng này), `__repr__` tự động dễ đọc (Bài 04, mục `__repr__`), và **hashable** nên làm được key của dict/`Counter`:

```python
from collections import namedtuple, Counter
Diem = namedtuple("Diem", ["ten", "mon"])
print(Counter([Diem("An", "Toan"), Diem("An", "Toan")]))   # Counter({Diem(ten='An', mon='Toan'): 2})
```

Cái giá: **bất biến**, vì nó là tuple. Muốn đổi thì tạo bản mới bằng `_replace`, và `_replace` gắt với tên lạ chứ không âm thầm bỏ qua:

```python
from collections import namedtuple
Ca = namedtuple("Ca", ["nhan_vien", "bat_dau", "ket_thuc"])
c = Ca("An", "x", "y")
try:
    c.bat_dau = "z"
except AttributeError as e:
    print(e)                       # can't set attribute
print(c._replace(bat_dau="z"))     # Ca(nhan_vien='An', bat_dau='z', ket_thuc='y')
try:
    c._replace(khong_co=1)
except ValueError as e:
    print(e)                       # Got unexpected field names: ['khong_co']
```

Constructor cũng gắt: `Ca("chi_mot_dau")` → `TypeError: Ca.__new__() missing 2 required positional arguments: 'bat_dau' and 'ket_thuc'`.

Hai bridge đáng nhớ: `_asdict()` trả dict thường → đổ thẳng vào `json.dumps` (Bài 06), và vì `namedtuple` **bằng** tuple cùng nội dung nên nó thế chỗ được tuple trong code unpacking cũ. Chọn: bản ghi **không có hành vi** (chứa dữ liệu, không method, không đổi) → `namedtuple`; cần validate khi gán hoặc cần method → class (Bài 04).

### 1.10. `deque` — "N phần tử gần nhất" không cần cắt list

```python
from collections import deque
lich_su = deque(maxlen=3)
for ma in ["A", "B", "C", "D", "E"]:
    lich_su.append(ma)
    print(lich_su)
```

```text
deque(['A'], maxlen=3)
deque(['A', 'B'], maxlen=3)
deque(['A', 'B', 'C'], maxlen=3)
deque(['B', 'C', 'D'], maxlen=3)
deque(['C', 'D', 'E'], maxlen=3)
```

`maxlen` biến nó thành **vòng**: đầy rồi thì thêm vào một đầu làm rơi phần tử ở **đầu bên kia** (tài liệu nói đúng như vậy). Bạn không bao giờ viết `ds = ds[-3:]`, không cần đếm xem khi nào list quá dài, và bộ nhớ bị chặn **ngay từ đầu** — cùng bài học với con số `sys.getsizeof` ở Bài 07 §1.7 và cảnh báo ở Lỗi thường gặp số 6 của bài đó: `list(...)` "cho tiện" là dựng cả file vào bộ nhớ.

Lý do tồn tại của nó, theo tài liệu: `append`/`appendleft`/`pop`/`popleft` xấp xỉ `O(1)` ở **cả hai** đầu, trong khi `list.pop(0)` và `list.insert(0, v)` phải dịch chuyển `O(n)` phần tử.

Nhưng nó **không phải list**:

```python
from collections import deque
d = deque([1, 2, 3])
print(d[0], d[-1])   # 1 3
try:
    d[0:2]
except TypeError as e:
    print(e)   # sequence index must be integer, not 'slice'
try:
    d + [4]
except TypeError as e:
    print(e)   # can only concatenate deque (not "list") to deque
```

Truy cập phần tử giữa cũng `O(n)`. Cần slice, cần cộng list, cần sắp rồi cắt → dùng `list`, hoặc gọi `list(d)` một lần rồi làm việc trên list.

### 1.11. `itertools`: nhóm, cắt, tích lũy — và mọi thứ đều là iterator

**`groupby` — hai luật sống còn.** Nó chỉ gom các phần tử **liền kề** có key bằng nhau:

```python
from itertools import groupby
ds = [{"nhom": "ao", "ten": "A"}, {"nhom": "quan", "ten": "B"}, {"nhom": "ao", "ten": "C"}]
print([(k, [x["ten"] for x in nh]) for k, nh in groupby(ds, key=lambda r: r["nhom"])])
# [('ao', ['A']), ('quan', ['B']), ('ao', ['C'])]   — 'ao' bị cắt làm HAI nhóm
```

Luật 1: **sắp trước**, và sắp bằng **đúng cùng một `key`**:

```python
from itertools import groupby
ds = [{"nhom": "ao", "ten": "A"}, {"nhom": "quan", "ten": "B"}, {"nhom": "ao", "ten": "C"}]
da_sap = sorted(ds, key=lambda r: r["nhom"])
print([(k, [x["ten"] for x in nh]) for k, nh in groupby(da_sap, key=lambda r: r["nhom"])])
# [('ao', ['A', 'C']), ('quan', ['B'])]
```

Nếu `key` của `sorted` khác `key` của `groupby`, bạn nhóm theo một trật tự không ai sắp — triệu chứng là các nhóm lắt nhắt size 1, không lỗi.

Luật 2: mỗi nhóm là một **iterator chỉ sống tới khi sang nhóm kế**. Giữ lại rồi mới đọc → rỗng, và **không có lỗi nào**:

```python
from itertools import groupby
ds = [{"nhom": "ao", "ten": "A"}, {"nhom": "ao", "ten": "C"}, {"nhom": "quan", "ten": "B"}]
giu = [(k, nh) for k, nh in groupby(ds, key=lambda r: r["nhom"])]
print([(k, list(nh)) for k, nh in giu])   # [('ao', []), ('quan', [])]
```

Vì hai luật đó, nếu chỉ cần **số lượng** hoặc **danh sách** mỗi nhóm, `Counter` và `defaultdict(list)` an toàn hơn `groupby`. `groupby` đáng dùng khi duyệt **từng nhóm trên dữ liệu đã sắp** mà không muốn dựng cả dict trong bộ nhớ (nối Bài 07 §1.8 — pipeline không có danh sách trung gian).

**`islice` — cắt một iterator mà không dựng list.**

```python
from itertools import islice
may = iter("abcdef")
print(list(islice(may, 0, 3)))   # ['a', 'b', 'c']
print(list(islice(may, 3)))      # ['d', 'e', 'f']  — tiếp đúng chỗ cũ
print(list(islice(may, 3)))      # []                 — và hết là hết
print(list(islice(iter("ab"), 5)))   # ['a', 'b']     — thiếu thì thôi, không lỗi
```

Bốn chi tiết đã đo: `islice` **không tự quay lại đầu** (nó ăn trên iterator bạn đưa, và phần đã ăn là mất — đúng luật một lượt của Bài 07); đưa một **list** thì mỗi lần gọi đều bắt đầu từ phần tử đầu, vì list chưa phải iterator (`list(islice([1, 2, 3], 2))` hai lần đều cho `[1, 2]`); bước âm không được nhận: `islice(it, 0, None, -1)` → `ValueError: Step for islice() must be a positive integer or None.` — muốn đảo thì đảo list trước.

Và nó **không** ăn hết iterator hộ bạn. Lấy hai phần tử đầu của `"abcdef"` thì phần còn lại vẫn còn nguyên bốn:

```python
from itertools import islice
may = iter("abcdef")
print(list(islice(may, 2)), list(may), list(may))   # ['a', 'b'] ['c', 'd', 'e', 'f'] []
```

**Phần còn lại, mỗi cái một dòng** (chạy được cả khối):

```python
from itertools import accumulate, chain, combinations, cycle, islice, pairwise, permutations, product, zip_longest
ds = [1, 2, 3, 4]
print(list(chain([1, 2], "ab")))                 # [1, 2, 'a', 'b']
print(list(accumulate(ds)))                      # [1, 3, 6, 10]
print(list(accumulate(ds, max)))                 # [1, 2, 3, 4]
print(list(accumulate(ds, initial=10)))          # [10, 11, 13, 16, 20]
print(list(pairwise(ds)))                        # [(1, 2), (2, 3), (3, 4)]
print(len(list(product([1, 2], "ab"))))          # 4
print(len(list(permutations([1, 2, 3], 2))))     # 6  — có thứ tự
print(len(list(combinations([1, 2, 3], 2))))     # 3  — không thứ tự, không trùng
print(list(zip_longest([1, 2], "abc", fillvalue="-")))   # [(1, 'a'), (2, 'b'), ('-', 'c')]
print(list(islice(cycle([1, 2]), 5)))            # [1, 2, 1, 2, 1]
```

- `pairwise` là câu trả lời cho mọi bài "so phần tử với phần tử **kế tiếp**" (khoảng nghỉ giữa hai ca, độ tăng giữa hai tháng) — khỏi viết `for i in range(1, len(ds))` và khỏi lệch chỉ số. Nó cần Python ≥ **3.10**; trên bản cũ hơn thì tự viết `zip(ds, ds[1:])`.
- `accumulate(ds, max)` cho hàm **hai ngôi**; đừng nhầm với `max` một ngôi.
- `cycle([1, 2])` **không bao giờ kết thúc**: một mình nó trong `for` là vòng lặp treo. Cặp bắt buộc là `cycle` + `islice`.
- `zip_longest` sống trong `itertools` (không phải builtin `zip`) và cần `fillvalue` nếu bạn không muốn `None` lẫn vào dữ liệu số.

### 1.12. Bảng quyết định

| Việc | Chọn | Cái giá / lưu ý |
|---|---|---|
| đếm mỗi giá trị mấy lần | `Counter` | key lạ trả `0`, không chèn; hòa điểm theo thứ tự gặp trước |
| gom nhiều thứ vào cùng một list | `defaultdict(list)` | **đọc là tạo** — coi chừng `len()` và báo cáo |
| chỉ đọc, không đổi dict | `.get()` hoặc `key in d` | không gọi factory |
| bản ghi không hành vi, cần hash | `namedtuple` | bất biến, đổi bằng `_replace`; không validate |
| "N phần tử gần nhất" | `deque(maxlen=N)` | `O(1)` hai đầu; không slice, không `+ list` |
| nhóm liền kề trên dữ liệu đã sắp | `itertools.groupby` | hai luật: sắp đúng `key`, dùng nhóm ngay khi còn sống |
| lấy vài phần tử đầu của iterator | `itertools.islice` | không dựng list; bước phải dương |
| so phần tử kề nhau | `itertools.pairwise` | cần Python ≥ 3.10 |
| quy đổi sang múi khác | `.astimezone(...)` | `.replace(tzinfo=...)` chỉ **gắn nhãn** |
| độ dài khoảng thời gian | `datetime - datetime` → `total_seconds()` | `time - time` không tồn tại |

Sợi dây nối sang Bài 07: `islice`, `cycle`, `accumulate`, `pairwise`, `chain` và **mỗi nhóm của `groupby`** đều là iterator, nên chịu luật "một lượt". `list(...)` quanh chúng là chỗ duy nhất bạn trả giá bằng bộ nhớ.
