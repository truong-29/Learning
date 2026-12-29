# Bài 02 — Kiến thức cơ bản

> Track: Nâng cao (Advanced) · Bài 02

## 📖 1. Kiến thức cơ bản

### 1.1. Đệ quy là một hàm gọi lại chính nó

Track 01 đã cho bạn `giai_thua(n)` và `fibonacci(n)` **bằng vòng lặp**. Bài này bắt đầu lại từ đầu, với một công cụ khác:

```python
def dem_nguoc(n):
    """Đếm từ n về 0 có mấy bước."""
    if n == 0:
        return 0
    return 1 + dem_nguoc(n - 1)


print([dem_nguoc(n) for n in (0, 1, 7, 40)])   # [0, 1, 7, 40]
```

`dem_nguoc(40)` không làm việc gì khác ngoài trả `1 + dem_nguoc(39)`. Câu hỏi "rồi bao giờ nó dừng?" là câu hỏi quan trọng nhất của bài này.

Cấu trúc của một hàm đệ quy luôn có **hai nhánh**:

- **base case** — `if n == 0: return 0`: câu trả lời đã biết, không cần gọi ai;
- **bước đệ quy** — `return 1 + dem_nguoc(n - 1)`: thu bài toán về một bài *cùng dạng, nhỏ hơn*.

Viết một lời giải bài toán bằng đệ quy, do đó, luôn là hai quyết định: **base case là gì**, và **bài nhỏ hơn trông ra sao**.

### 1.2. Thứ tự vào và thứ tự ra

Đệ quy không chạy "một mạch" — mỗi lời gọi **dừng lại** giữa chừng để chờ lời gọi bên trong trả kết quả. Muốn nhìn thấy chuyện đó:

```python
def in_theo(n):
    print(f"> vao  {n}")
    if n > 0:
        in_theo(n - 1)
    print(f"< ra   {n}")


in_theo(3)
```

```text
> vao  3
> vao  2
> vao  1
> vao  0
< ra   0
< ra   1
< ra   2
< ra   3
```

Bốn dòng `>` đi xuống, bốn dòng `<` đi lên: **vào trước – ra sau** (Last In, First Out). Chính cái "ngược" đó là thứ khiến người ta viết sai khi muốn in theo thứ tự: đặt `print` **trước** lời gọi đệ quy thì in từ `n` về `0`; đặt **sau** lời gọi thì in từ `0` lên `n`. Không có phép màu nào ở đây — chỉ có hai chỗ đặt dòng code.

### 1.3. Ngăn xếp lời gọi: mô hình bạn phải giữ trong đầu

Mỗi lần gọi hàm, Python dựng một **khung lời gọi** (call frame): giữ tham số của riêng lần gọi đó (`n = 3` khác `n = 2`), giữ "tôi đang dừng ở dòng nào", và giữ chỗ để nhận kết quả trả về. Khung mới được **chồng lên** trên khung cũ; khi hàm `return`, khung của nó bị gỡ xuống.

Điều đó có hai hệ quả mà bạn sẽ trả giá nếu quên:

- mỗi tầng đệ quy **tốn bộ nhớ** (một khung, các biến của nó) — khác vòng lặp, nơi `i` chỉ là một biến đổi chỗ;
- mỗi lời gọi có **biến của riêng nó**. Đây là điểm nối trực tiếp sang Bài 08 (Track 02): closure cũng "nhớ" biến, nhưng nhớ *một môi trường được chia sẻ*, còn đệ quy nhớ *một stack các khung riêng*. Cùng một bài toán, hai cách mang theo trạng thái.

### 1.4. `RecursionError`: vì sao có, và vì sao "tăng limit" không phải lời giải

Quên base case, hoặc bước đệ quy đi **ngược** (nảy số ra từ `n == 0` mà lại viết `n + 1`), thì stack cao mãi tới khi Python chặn lại:

```python
# ❌ Cố ý sai: base case ở 0, nhưng bước lại đi lên
def vo_tan(n):
    return vo_tan(n + 1)


vo_tan(1)
```

```text
Traceback (most recent call last):
  ...
  File "...\cau_lenh.py", line 3, in vo_tan
    return vo_tan(n + 1)
  [Previous line repeated 996 more times]
RecursionError: maximum recursion depth exceeded
```

Cái trần đó đến từ `sys.getrecursionlimit()`, trên máy soạn bài là **1000**; đo trực tiếp bằng một hàm chỉ tăng bộ đếm rồi gọi tiếp, lời gọi chết ở độ sâu **998**. Hai chi tiết cần phân biệt:

- 1000 và 998 là **quan sát trên CPython 3.11.9**, không phải cam kết của ngôn ngữ. Tài liệu chỉ nói chung: `getrecursionlimit()` *"Return the current value of the recursion limit, the maximum depth of the Python interpreter stack."*
- Tài liệu cũng nói rõ **vì sao** có giới hạn: `setrecursionlimit` *"This limit prevents infinite recursion from causing an overflow of the C stack and crashing Python"*, và cảnh báo luôn rằng *"a too-high limit can lead to a crash"*.

Nên `sys.setrecursionlimit(100000)` không phải một giải pháp, nó là **một vụ tai nạn có dời lịch**. Đã đo: nâng trần lên 2000 thì độ sâu 1500 chạy được (`1500`), còn 2500 vẫn `RecursionError: maximum recursion depth exceeded` — nghĩa là tăng trần chỉ dời cái tường, không phá nó. Việc cần làm là hỏi *"độ sâu này có cần thiết không"*, và nếu không, viết lại thành vòng lặp hoặc sang Bài 01 đã học: coi bộ nhớ stack là một trục chi phí.

### 1.5. Đệ quy đuôi: Python **không** tối ưu

Nhiều ngôn ngữ cho phép viết "đệ quy đuôi" (`return dem_sau(n - 1, tich + 1)`) và biến nó thành vòng lặp. Python thì không:

```python
# 🔧 Đệ quy đuôi đúng nghĩa: không còn phép cộng chờ ở bên ngoài
def dem_sau(n, dap_an=0):
    if n == 0:
        return dap_an
    return dem_sau(n - 1, dap_an + 1)


print(dem_sau(100))
```

```text
100
```

Nhưng gọi `dem_sau(10_000)` trên máy soạn bài thì **vẫn** `RecursionError`. Lý do nằm ở mục 1.3: mỗi lần gọi vẫn dựng một khung mới, vì Python không được phép giả định rằng lời gọi cuối cùng "không cần quay lại". Kết luận thực dụng: ở Python, **đệ quy đuôi không phải là cách viết vòng lặp**; nếu bạn muốn lặp, hãy lặp.

### 1.6. Khi nào đệ quy là công cụ đúng

| Dữ liệu / bài toán | Đệ quy có tự nhiên không | Vì sao |
|---|---|---|
| Dãy tuyến tính: tổng, đếm, tích lũy | **Không** — vòng lặp rẻ hơn và không có trần sâu | mỗi bước chỉ cần kết quả bước trước |
| Cấu trúc **lồng**: thư mục trong thư mục, JSON trong JSON, biểu thức trong biểu thức | **Có** | bài toán con *có cùng dạng* với bài toán cha, độ sâu do dữ liệu quyết định |
| Chia để trị: nháp giữa rồi xử lý hai nửa | **Có**, và độ sâu chỉ là `log n` | ví dụ `chay_dai_nhat` dưới đây |
| Cần đi hết các khả năng (tập con, hoán vị, bàn cờ) | **Có** — nhưng nhớ Bài 01: đây là vùng `O(2ⁿ)`/`O(n!)` | nhánh gọi là **độ lớn của lời giải**, không phải của dữ liệu |

```python
def tong_ds(ds):
    if not ds:
        return 0
    return ds[0] + tong_ds(ds[1:])


def chay_dai_nhat(ds):
    """Chia đôi hai lần rồi so — do sau chi tang theo log."""
    if len(ds) <= 1:
        return ds[0] if ds else None
    nua = len(ds) // 2
    return max(chay_dai_nhat(ds[:nua]), chay_dai_nhat(ds[nua:]))


def ucln(a, b):
    if b == 0:
        return a
    return ucln(b, a % b)


print(tong_ds([3, 1, 4]), tong_ds([]))          # 8 0
print(chay_dai_nhat([5, 9, 2, 40, 7]))         # 40
print(ucln(48, 18), ucln(17, 5), ucln(1000, 750))   # 6 1 250
```

`ucln` là ví dụ đẹp: **không có vòng lặp nào**, mà vẫn luôn dừng, vì `a % b < b` — cặp số giảm thật sự ở mỗi bước. Đó là "finite progress" viết bằng một dòng bất đẳng thức.

### 1.7. Chỗ đau: gọi lại cái đã gọi rồi

Ba dòng Fibonacci ở mục 1.1 nghe vô hại. Đếm số lần gọi (thêm một bộ đếm toàn cục vào đúng dòng đầu hàm):

```python
so_lan = 0


def fib_quy(n):
    """Bot dem vao trong ham de biet goi bao nhieu lan."""
    global so_lan
    so_lan += 1
    if n < 2:
        return n
    return fib_quy(n - 1) + fib_quy(n - 2)


so_lan = 0
print("fib_quy(10) =", fib_quy(10), "so_lan_goi =", so_lan)      # fib_quy(10) = 55 so_lan_goi = 177
```

Đo trên CPython 3.11.9 với bộ đếm đặt trong hàm:

```text
fib_quy(10)  = 55       so_lan_goi = 177
fib_quy(20)  = 6 765    so_lan_goi = 21 891
fib_quy(25)  = 75 025   so_lan_goi = 242 785
fib_quy(30)  = 832 040  so_lan_goi = 2 692 537
```

`F(30)` cần **2,7 triệu** lời gọi cho 30 phép cộng. Lý do: `F(28)` bị tính lại trong nhánh của `F(29)` **và** trong nhánh của `F(27)` — mỗi nút của cây gọi lại là một lần tính lại toàn bộ phía dưới nó. Đây chính là `O(2ⁿ)` của Bài 01 xuất hiện từ một hàm ba dòng, không cần ai cố gắng.

### 1.8. Memoization: bán bộ nhớ để mua thời gian

Cùng hàm đó, thêm một ngăn bàn:

```python
nho = {}


def fib_memo(n):
    if n in nho:
        return nho[n]
    if n < 2:
        ket = n
    else:
        ket = fib_memo(n - 1) + fib_memo(n - 2)
    nho[n] = ket
    return ket


fib_memo(30)
print(len(nho))   # 31
```

Đo lại: `fib_memo(30)` gọi hàm **59** lần (so với 2 692 537), và bảng chỉ 31 dòng — tức `n + 1` khóa. Từ `O(2ⁿ)` sang `O(n)` bằng đúng một dict.

Bạn đã viết thứ này rồi, chỉ là dưới tên khác: decorator `ghi_nho` ở **Bài 08 (Track 02), mục 1.9** — `nho[tl] = f(*tl)` chính là bốn dòng trên, trừ việc nó tự động. Cái mới của bài này không phải cơ chế, mà là **nhận ra bài toán nào có dấu hiệu để memo**:

1. **lời gọi trùng lặp** — cùng tham số xuất hiện nhiều lần (như `F(28)` ở trên);
2. **số trạng thái phân biệt ít** — với `F(n)` chỉ có `n+1` trạng thái, nên bảng không thể lớn hơn;
3. **kết quả thuần túy** từ tham số — không đọc đồng hồ, không đọc file, không phụ thuộc trạng thái đã đổi.

Điều kiện 3 là điều khiến memo **chết** khi hàm của bạn không thuần túy, và đó cũng là điều `ghi_nho` của Bài 08 đã đòi: tham số phải **hashable**.

### 1.9. `functools.cache` và `lru_cache`: cùng việc, có người làm hộ

```python
from functools import cache


@cache
def cach_functools(t):
    if t <= 0:
        return 1 if t == 0 else 0
    return sum(cach_functools(t - bac) for bac in (1, 2, 3))


print(cach_functools(26), cach_functools.cache_info())
```

```text
4700770 CacheInfo(hits=50, misses=29, maxsize=None, currsize=29)
```

Bốn điều đã đo và nên biết:

- `cache` = `lru_cache(maxsize=None)`: không chặn kích thước, nên bộ nhớ phụ **tăng theo số tham số đã gọi**; cần chặn thì dùng `lru_cache(maxsize=...)`, và khi đó `cache_info()` có ý nghĩa thật (bao nhiêu `hits` bị ném ra ngoài);
- `cache_clear()` để dựng lại bảng — gọi nhầm tên (`clear()`) sẽ nhận `AttributeError: 'functools._lru_cache_wrapper' object has no attribute 'clear'` (đã đo);
- tham số phải hashable; truyền **list** (thứ bạn hay có khi bài toán là "danh sách công việc") sẽ nhận `TypeError: unhashable type: 'list'`, và truyền object mutable vào khóa thì cache của bạn trả kết quả **cũ** sau khi dữ liệu đổi — cùng họ với lỗi "chọn sai thứ làm định danh" ở Bài 12 (Track 02);
- `cache` không làm bài toán hết exponential nếu **trạng thái của bạn sai** (số trạng thái phân biệt vẫn tăng theo số khả năng). Nó chỉ loại bỏ việc *tính lại cùng một trạng thái*.

### 1.10. State và transition: cách tìm, không phải cách đoán

Bỏ hẳn code. Bài "lên cầu thang `t` bậc, mỗi bước được đi 1, 2 hoặc 3 bậc, hỏi có bao nhiêu cách":

- **state là gì?** Số bậc còn lại. Không phải "bậc hiện tại đang đứng" — chọn sai cái này là bảng của bạn vô nghĩa.
- **transition là gì?** `cach(t) = cach(t−1) + cach(t−2) + cach(t−3)`; mỗi lựa chọn đầu tiên dẫn tới một trạng thái nhỏ hơn, và các nhánh **rời nhau** nên được cộng.
- **base case?** `cach(0) = 1` (đã tới đúng nơi, tính là một cách hoàn tất), và `cach(t < 0) = 0` (vượt bậc — không cách nào).
- **trạng thái phân biệt là bao nhiêu?** Chỉ có **một** trạng thái có nghĩa cho mỗi số bậc còn lại, tức `0..t` = `t+1` → nên memo/DP chắc chắn thắng về thời gian. Một lưu ý nhỏ mà `cache_info()` sẽ tố cáo bạn nếu bỏ qua: code top-down ở mục 1.9 gọi `cach(t−1)`, `cach(t−2)`, `cach(t−3)` **kể cả khi âm**, và nó cache luôn cả hai khóa `-1`, `-2`. Nên *số khóa thực sự nằm trong cache* là `t+3`, không phải `t+1`. Bảng bottom-up (mục 1.11) thì đúng `t+1` ô — hai con số mô tả hai cấu trúc khác nhau, đừng ghi nhầm một thành cái kia.

Hai câu hỏi để làm mọi bài DP: *"kết quả cuối cùng phụ thuộc vào những gì tôi đã quyết định?"* — đó chính là state; *"nếu tôi biết trả lời cho các bài nhỏ hơn, bài này lắp ghép thế nào?"* — đó là transition.

### 1.11. Bottom-up: cùng công thức, không có stack

Viết `cach(t)` bằng vòng lặp là đi **ngược hướng** của đệ quy: bắt đầu từ base case và dựng lên.

```python
def cach_dp(t):
    bang = [0] * (t + 1)
    bang[0] = 1
    for h in range(1, t + 1):
        bang[h] = sum(bang[h - bac] for bac in (1, 2, 3) if h - bac >= 0)
    return bang[t]


def it_buoc_dp(t):
    """Câu hỏi khác, cùng state: số BƯỚC ít nhất."""
    if t <= 0:
        return 0
    bang = [0] * (t + 1)
    for h in range(1, t + 1):
        bang[h] = 1 + min(bang[h - bac] for bac in (1, 2, 3) if h - bac >= 0)
    return bang[t]


print([cach_dp(t) for t in range(13)])
print([it_buoc_dp(t) for t in range(13)])
```

```text
[1, 1, 2, 4, 7, 13, 24, 44, 81, 149, 274, 504, 927]
[0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4]
```

Cùng một state (`số bậc còn lại`), hai transition khác nhau (`+` cho **đếm cách**, `1 + min` cho **ít bước nhất**) — đó là lý do nói "tôi làm DP" là nói về kỹ thuật, còn "state của tôi là gì, transition của tôi là gì" mới là lời giải.

Ba lợi ích của bottom-up so với top-down + memo: không có trần đệ quy (mục 1.4), không có chi phí lời gọi hàm, và bộ nhớ thường **thu nhỏ được** — với `cach_dp` bạn chỉ cần ba số hạng trước, không cần cả bảng. Đổi lại: bạn phải tự sắp thứ tự tính, và những bài mà **không biết trước cần state nào** (đi mê cung, cắt chuỗi theo điều kiện lạ) thì top-down tự nhiên hơn nhiều.

### 1.12. Bảng quyết định

| Tình huống của bạn | Chọn |
|---|---|
| Dữ liệu là một dãy, mỗi bước chỉ cần kết quả trước | **vòng lặp**, đừng đệ quy |
| Cấu trúc lồng (thư mục, JSON, cây) | **đệ quy**, độ sâu do dữ liệu quyết định |
| Đệ quy + nhiều lời gọi trùng tham số, số trạng thái ít | **memo** (dict của bạn hoặc `functools.cache`) |
| Đã biết rõ state + transition + thứ tự tính | **bottom-up DP**, bỏ luôn stack |
| `RecursionError` ở dữ liệu lớn | nghi **bài toán sai mô hình** trước khi nghi cái trần |
| Kết quả memo ra sai bét sau khi "đã sửa dữ liệu" | khóa của bạn là object mutable — đổi mô hình khóa |

Sợi dây nối sang Bài 01: `O(2ⁿ)` không đến từ thuật toán huyền bí, mà từ một hàm ba dòng. Sợi dây nối sang Bài 04: cây và graph sẽ bắt bạn dùng đệ quy **thật sự**, vì cấu trúc của chúng là thứ được định nghĩa đệ quy.
