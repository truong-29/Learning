# Bài 01 — Kiến thức cơ bản

> Track: Nâng cao (Advanced) · Bài 01

## 📖 1. Kiến thức cơ bản

### 1.1. "Nhanh hơn" tự nó không phải một mệnh đề

Câu "hàm A nhanh hơn hàm B" chỉ có nghĩa khi nói rõ **dữ liệu lớn cỡ nào**. Cùng hai cách gom nhãn trong một log truy cập:

- cách **quét**: với mỗi dòng, đi lại danh sách nhãn đã biết để tìm chỗ cộng;
- cách **dict**: mỗi dòng tra một cái rồi cộng.

Đo bằng **số thao tác** (không đo thời gian — mục 1.11 giải thích vì sao), trên hai kịch bản:

| Số dòng `n` | Số nhãn khác nhau `k` | quét | dict |
|---:|---:|---:|---:|
| 6 | 4 | 13 | 6 |
| 100 | 4 | 250 | 100 |
| 1 000 | 4 | 2 500 | 1 000 |
| 100 | 100 | 5 050 | 100 |
| 1 000 | 1 000 | 500 500 | 1 000 |

Ba hàng đầu: cùng bậc, chỉ hơn nhau **hằng số**. Hai hàng cuối: khi nhãn gần như dòng nào cũng mới, khoảng cách thành **n lần**. Kết luận của bài này: muốn so sánh hai cách viết, hãy chỉ ra **thứ gì tăng theo cái gì**.

### 1.2. Đếm thao tác cơ bản, thay vì nhìn và đoán

Chọn một "đơn vị chi phí" — thường là một phép so sánh, một lần đọc/ghi phần tử — rồi đếm thật:

```python
def dem_vong_don(n):
    so = 0
    for _ in range(n):
        so += 1
    return so


def dem_vong_long(n):
    so = 0
    for _ in range(n):
        for _ in range(n):
            so += 1
    return so


def dem_nua_dau(n):
    so = 0
    for _ in range(n):
        for _ in range(n // 2):
            so += 1
    return so


dinh = (10, 100, 1000)
print([dem_vong_don(n) for n in dinh])     # [10, 100, 1000]
print([dem_vong_long(n) for n in dinh])    # [100, 10000, 1000000]
print([dem_nua_dau(n) for n in dinh])      # [50, 5000, 500000]
```

Đếm cho bạn hai thứ mà cảm giác không cho: **hằng số** (500 000 so với 1 000 000) và **hình dạng** (cả hai đều tăng theo bình phương của `n`).

### 1.3. Số hạng thống trị, và lý do hằng số bị bỏ

Ba con số đã đo cho chi phí `n² + 3n + 20`:

```python
for n in (10, 100, 1000):
    print(n, n * n + 3 * n + 20, (n * n + 3 * n + 20) / (n * n))
```

```text
10 150 1.5
100 10320 1.032
1000 1003020 1.00302
```

Tỉ lệ với `n²` tiến về 1: ở `n = 100` phần `3n + 20` chỉ còn là 3%, ở `n = 1 000` là 0,3%. **Không cần đo thời gian** mới thấy điều đó — đó là đại số. Ngược lại, đừng dùng logic này lúc `n` nhỏ: `1.5` lần sai khác ở `n = 10` là thật, và nó đến từ hằng số mà Big-O vừa ném đi.

### 1.4. Big-O nói gì — và không nói gì

`f(n)` là `O(g(n))` khi tồn tại hằng số `c` và một ngưỡng `n₀` sao cho với mọi `n ≥ n₀`, `f(n) ≤ c · g(n)`. Đọc thành tiếng: *"với dữ liệu đủ lớn, chi phí của tôi không tăng nhanh hơn `g(n)` quá một hệ số cố định"*. Ba điều nó **không** nói:

- **không nói giây**: hai hàm cùng `O(n)` có thể chênh nhau 100 lần hằng số;
- **không nói bộ nhớ**: đó là trục riêng (mục 1.9);
- **không nói "trường hợp xấu nhất" hay "trung bình"** nếu bạn không chỉ rõ — `O(1)` của tra cứu bảng băm là **trung bình**, còn trường hợp xấu vẫn là `O(n)` khi mọi khóa đều đụng độ.

Trong thực hành người ta thường viết `O(...)` cho **bậc đúng** (dân lý thuyết ghi là `Θ`). Không sao, miễn bạn nói được **vì sao** cùng bậc, như mục 1.2–1.3 đã làm.

### 1.5. Thang các lớp thường gặp, mỗi lớp có một nguồn gốc

Không học thuộc. Mỗi lớp dưới đây có một **cấu trúc vòng lặp** sinh ra nó:

```python
import math


def so_buc(n):
    """Bao nhiêu lần chia đôi mới hết?"""
    so = 0
    while n > 0:
        so += 1
        n //= 2
    return so


def cap_nghich_ly(ds):
    """Duyệt mọi cặp: vòng lồng."""
    so = 0
    for i in range(len(ds)):
        for j in range(i + 1, len(ds)):
            so += 1
    return so


def tap_hop_con(n):
    """Số tập con của một tập n phần tử."""
    return 2 ** n


print([so_buc(n) for n in (10, 100, 1000, 10000)])      # [4, 7, 10, 14]
print([math.ceil(math.log2(n)) for n in (1000, 10**6, 10**9)])   # [10, 20, 30]
print([cap_nghich_ly(list(range(n))) for n in (10, 100, 1000)])  # [45, 4950, 499500]
print([tap_hop_con(n) for n in (10, 20, 30)])           # [1024, 1048576, 1073741824]
```

- `O(1)` — chi phí không đổi theo `n`: cộng số, truy cập `ds[0]`, `len(ds)`, tra bảng băm (trung bình);
- `O(log n)` — mỗi bước **bớt một phần** dữ liệu: hàng `so_buc`/`log2` ở trên. `n` gấp một tỉ mà chỉ 30 bậc;
- `O(n)` — mỗi phần tử được nhìn hằng số lần: `sum`, `max`, `in` trên list, một vòng `for`;
- `O(n log n)` — `n` phần tử × `log n` tầng: đây là bậc của sắp xếp so sánh tốt nhất (mục 1.7);
- `O(n²)` — **mọi cặp**: hàng `cap_nghich_ly` cho `n = 1 000` ra gần nửa triệu phép;
- `O(2ⁿ)` / `O(n!)` — **liệt kê mọi khả năng**: 30 phần tử đã là một tỉ tập con. Bài 02 sẽ cho thấy vì sao "đệ quy rẽ nhánh mọi khả năng" rơi đúng vào chỗ này.

### 1.6. Vòng lồng: khi nào nhân, khi nào cộng

```python
def long_hoan_toan(n):
    so = 0
    for _ in range(n):
        for _ in range(n):
            so += 1
    return so


def long_ban_lai(n):
    so = 0
    for i in range(n):
        for _ in range(i):
            so += 1
    return so


def ke_tiep_nhai(n):
    so = 0
    for _ in range(n):
        so += 1
    for _ in range(n):
        so += 1
    return so


print(long_hoan_toan(100), long_ban_lai(100), ke_tiep_nhai(100))   # 10000 4950 200
```

`long_ban_lai` là `n(n − 1)/2` — **vẫn** `O(n²)`, chỉ khác hằng số. `ke_tiep_nhai` là hai vòng nối tiếp: `n + n = 2n`, vẫn `O(n)`. Quy tắc: **lồng nhau thì nhân, nối tiếp thì cộng**, và tổng thì số hạng lớn nhất thắng (mục 1.3).

### 1.7. Chi phí thật của vài thao tác Python — kèm lý do

| Thao tác | Bậc | Lý do, không phải nhãn |
|---|---|---|
| `x in ds` (list) | `O(n)` | Python phải lấy từng phần tử ra so sánh; không có cách nào "nhảy" tới chỗ đúng |
| `x in tap`, `d[k]` | `O(1)` **trung bình** | băm `x` ra một ô rồi kiểm tra ô đó; xấu nhất `O(n)` khi mọi khóa cùng ô |
| `ds[i]`, `len(ds)` | `O(1)` | mảng liệt kê: địa chỉ phần tử tính được trực tiếp |
| `ds.append(v)` | `O(1)` trung bình (xem 1.8) | thường chỉ ghi một chỗ; thỉnh thoảng phải chuyển vùng nhớ |
| `ds.pop(0)`, `ds.insert(0, v)` | `O(n)` | phải **dời** mọi phần tử còn lại |
| `ds[a:b]` | `O(b − a)` | tạo list **mới**, chép đúng số phần tử đó |
| `sum/max/min(ds)` | `O(n)` | mỗi phần tử được nhìn một lần |
| `sorted(ds)` | `O(n log n)` | sắp bằng so sánh; thuật toán của Python (timsort) nhanh hơn khi dữ liệu đã gần có trật tự — tài liệu HOW TO nói rõ điều đó |
| `sorted(ds, key=f)` | `O(n)` lời gọi `f` + `O(n log n)` so sánh | HOW TO: *"the key function is called exactly once for each input record"* — đã kiểm: `n = 3` gọi 3 lần, `n = 8` gọi 8 lần |
| `s = s + "x"` trong vòng lặp | `O(n²)` **theo mô hình chép chuỗi** | chuỗi bất biến: mỗi lần cộng phải dựng chuỗi mới chứa **toàn bộ** nội dung cũ (CPython có tối ưu cho mẫu hình này — xem ghi chú dưới, đừng nhầm tối ưu với bảo đảm) |
| `"".join(parts)` | `O(tổng độ dài)` | biết trước độ dài, chép mỗi ký tự một lần |

Hai dòng cuối được phân tích bằng **mô hình đếm ký tự bị chép** (bộ đếm đặt trong vòng lặp, không phải đồng hồ): với `n = 10/100/1000`, mô hình cho `55/5 050/500 500` lượt chép, đúng `n(n+1)/2`, trong khi `join` là `20/200/2 000`.

Cảnh báo phương pháp, vì đây là chỗ học viên hay bị dạy sai: chạy thật trên CPython 3.11.9 (Windows), nối `+` 1 000 lần mất khoảng **0,1 ms** và 4 000 lần mất khoảng **0,5 ms** — tức gấp **~4,5 lần** khi `n` gấp 4, chứ không ~16 lần; con số dao động vài chục % giữa các lần chạy. Lý do: CPython tái sử dụng vùng nhớ khi chuỗi đích chỉ có **một** tham chiếu, một tối ưu của implementation, không phải cam kết của ngôn ngữ và cũng không còn đúng khi điều kiện refcount thay đổi. Kết luận cần giữ: **thời gian đo được không dùng để kết luận bậc**; lập luận `O(n²)` ở dòng trên là lập luận về **mô hình chi phí của thao tác**, còn `join` là khuyến nghị vì nó *nói rõ* ý định tổng hợp một lần thay vì trông chờ tối ưu ẩn.

### 1.8. Amortized: một lần đắt chia cho nhiều lần rẻ

```python
import sys

ds = []
kich_thuoc = [sys.getsizeof(ds)]
for i in range(64):
    ds.append(i)
    if sys.getsizeof(ds) != kich_thuoc[-1]:
        kich_thuoc.append(sys.getsizeof(ds))
print(len(kich_thuoc), kich_thuoc)   # 9 [56, 88, 120, 184, 248, 312, 376, 472, 568]
```

64 lần `append` chỉ gây **8 lần** đổi vùng nhớ, vì mỗi lần lớn lên thì list **chừa thêm** một lượng **tỉ lệ với kích thước hiện tại** (nhìn dãy trên: 56 → 88 → 120 rồi 376 → 472 → 568). Trả giá của một lần chuyển vùng là `O(k)`, nhưng nó xảy ra sau `Θ(k)` lần ghi, nên chia đều mỗi `append` vẫn `O(1)` — đó là nghĩa của *amortized*.

Hai ranh giới phải nói thẳng: (a) đây là **quan sát trên CPython 3.11.9**, không phải cam kết của ngôn ngữ — không có tài liệu nào hứa các con số này; (b) nếu lớn lên **một ô một lần**, sẽ có 64 lần chuyển vùng và chi phí tích lũy thành `O(n²)` — đúng cái bẫy `s = s + "x"` ở mục 1.7.

### 1.9. Thời gian và bộ nhớ là hai trục

Cùng một phép gom nhãn, ba cách giữ dữ liệu:

```python
ds = ["a", "b", "a", "c", "b", "a"]

ban_sao = ds[:]                    # list mới: 6 ô
dem = dict.fromkeys(ds, 0)         # dict mới: bao nhiêu khóa?
sap = sorted(ds)                   # list mới: 6 ô
print(len(ds), len(ban_sao), len(dem), len(sap))
```

```text
6 6 3 6
```

- `ban_sao`, `sap`: mỗi cái `O(n)` bộ nhớ phụ. Muốn không có bản sao thì đổi tại chỗ: `ds.sort()` biến `ds` thành thứ đã sắp và trả `None` — đổi lại, bạn mất bản gốc;
- `dem`: chỉ `O(k)` — **số nhãn phân biệt**, không phải số dòng. Đây là chỗ cần suy nghĩ thật: 10 triệu dòng của 4 nhãn thì dict vẫn 4 khóa; nhưng "đếm theo mã đơn hàng" của 10 triệu đơn thì dict thành 10 triệu khóa.
- Bộ nhớ **đệ quy** (stack lời gọi) cũng là bộ nhớ phụ — bài sau sẽ trả giá cho nó.

### 1.10. Chọn cấu trúc theo ràng buộc, không theo độ "nghe sang"

Ba quyết định, mỗi quyết định là một thay đổi bậc:

| Việc phải làm | Cách naive | Cách chọn | Vì sao |
|---|---|---|---|
| Lọc phần tử đã biết, `n` dòng | `if x in ket_qua` trên list → `O(n²)` | `set` | biến `in` từ quét sang băm |
| Hỏi "đã thấy `x` chưa?" sau khi gom | quét lại list mỗi lần | dict `x → số lần` | một lần dựng `O(n)`, mỗi hỏi `O(1)` |
| Top 2 trong `n` dòng | `sorted(ds)[:2]` → `O(n log n)` | một vòng giữ 2 phần tử tốt nhất → `O(n)` | khi `k` nhỏ và cố định, đừng sắp xếp cả danh sách |

Câu thần chú khi đọc code người khác: *"vòng này chạy bao nhiêu lần, và bên trong nó làm bao nhiêu việc?"*

### 1.11. Benchmark minh họa xu hướng, không phải bằng chứng

Đo trên máy soạn bài (Windows, CPython 3.11.9) — **chỉ để thấy hình dạng**, không để kết luận lớp phức tạp:

```text
n =      10 000   3 phép `in` list: 0,133 ms | set: 0,0025 ms
n =     100 000   3 phép `in` list: 1,483 ms | set: 0,0071 ms
n =   1 000 000   3 phép `in` list: 16,56 ms | set: 0,0092 ms
```

`in` trên list tăng gấp ~10 khi `n` tăng gấp 10 — đúng dấu vết của `O(n)`; `set` gần như nằm im. Nhưng:

- một lần đo **không chứng minh** `O(1)`: `set` cũng có ngưỡng, có cache CPU, có chi phí băm chuỗi dài;
- đừng đặt ngưỡng cố định kiểu "phải dưới 50 ms" làm tiêu chí bài tập — máy khác, dữ liệu khác là sai;
- nếu cần con số để tối ưu, dùng `timeit`/profiler **một cách có chủ đích** (đó là Bài 10), còn ở bài này công cụ chính là **đếm**.

### 1.12. Bảng quyết định

| Câu hỏi cần trả lời | Làm gì |
|---|---|
| Hai cách viết, cái nào tốt hơn? | chọn đơn vị chi phí rồi **đếm** (mục 1.2), so cả `n` nhỏ và `n` lớn |
| Có vòng lồng không? | lồng → nhân; nối tiếp → cộng; lồng nửa tam giác vẫn `O(n²)` |
| Có `in` trên list trong vòng lặp? | đây là chỗ `O(n)` ẩn — đổi sang `set`/`dict` |
| Nhãn ít hơn dòng nhiều? | bộ nhớ và thời gian nên tính theo **số nhãn**, không theo số dòng |
| Cần `O(1)`? | hỏi *"trung bình hay luôn luôn?"* — bảng băm là trung bình |
| Đã đủ nhanh chưa? | Big-O trả lời *khi n lớn*; hằng số nhỏ mà thuật toán lớn thì vẫn thua — và ngược lại |

Sợi dây nối sang các bài sau: Bài 02 sẽ cho thấy vì sao "thử mọi khả năng" (`O(2ⁿ)`) lại xuất hiện tự nhiên trong đệ quy, và memoization cắt nó đi bằng cách nào; Bài 04 sẽ trả lời câu "cái gì bên dưới `set` và `dict`".
