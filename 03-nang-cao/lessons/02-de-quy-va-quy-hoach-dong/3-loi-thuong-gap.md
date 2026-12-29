# Bài 02 — Lỗi thường gặp

> Track: Nâng cao (Advanced) · Bài 02

## ⚠️ Lỗi thường gặp

Chín lỗi dưới đây đều đã chạy trên Python 3.11.9 (Windows). Nhóm 1–3 là **hình dạng của đệ quy** (nó không bao giờ dừng, hoặc dừng sai chỗ), 4–6 là **memo đặt sai chỗ**, 7–9 là **bảng DP** tự dựng. Ba lỗi nguy hiểm nhất (4, 7, 8) **không báo lỗi nào cả** — kết quả chỉ là sai.

---

### 1. Quên base case

```python
# ❌ Cố ý sai: không có nhánh nào trả về mà không gọi tiếp
def dem_nguoc(n):
    return 1 + dem_nguoc(n - 1)


dem_nguoc(5)
```

**Triệu chứng:**

```text
RecursionError: maximum recursion depth exceeded
```

và trong traceback có dòng `[Previous line repeated 996 more times]` — dấu hiệu nhận dạng của **đệ quy**, không phải của một hàm nào đó vừa hỏng.

**Vì sao sai:** không có điểm dừng thì không có câu trả lời; Python chỉ chặn vụ tai nạn chứ không sửa mô hình.

**Cách nghĩ để tự sửa:** viết base case **trước**, ngay dòng đầu hàm, rồi mới viết bước đệ quy. Nếu bạn chưa biết base case là gì, bạn chưa hiểu bài toán — chứ không phải chưa biết code.

---

### 2. Base case đúng, bước đệ quy đi **ngược**

```python
# ❌ Cố ý sai: base ở 0, nhưng mỗi lần gọi lại tăng n
def vo_tan(n):
    return vo_tan(n + 1)


vo_tan(1)
```

**Triệu chứng:** y hệt lỗi 1 — cũng `RecursionError`, cũng dòng "repeated 996 more times".

**Vì sao sai:** hai phần của một hàm đệ quy phải **khớp nhau**: base case nói "dừng khi `n == 0`", vậy bước gọi phải làm `n` **tiến về 0**. Lỗi này dễ mắc khi viết vội `f(n) = ... f(n + 1) ...` rồi mới nhớ "à, mình đang tính từ dưới lên".

**Cách nghĩ để tự sửa:** đọc to hai dòng của hàm và hỏi "sau một lời gọi, tham số **gần** base case hơn hay xa hơn?". Với bài nhiều tham số, cần một **đại lượng đo được** luôn giảm (như `b` trong `ucln`: `a % b < b`), không phải cảm giác "chắc là tiến".

---

### 3. Đệ quy cho việc mà vòng lặp làm tốt

```python
# ❌ Cố ý sai: tổng một danh sách bằng đệ quy
def tong_quy(x):
    if not x:
        return 0
    return x[0] + tong_quy(x[1:])


ds = list(range(1, 5001))
print(tong_quy(ds))
```

**Triệu chứng:**

```text
RecursionError: maximum recursion depth exceeded
```

trong khi `sum(ds)` cho `12502500` ngay, không nghĩ ngợi.

**Vì sao sai:** độ sâu ở đây **tuyến tính theo số phần tử** — đúng loại dữ liệu mà trần 1000 khung (mục 1.4) chặn bạn. Và mỗi lần gọi còn phải **cắt list** `x[1:]`, tức chép `O(n)` — tổng thành `O(n²)` ngay cả khi không chạm trần.

**Cách nghĩ để tự sửa:** hỏi "kết quả có cần nhìn lại phần đã xử lý không?". Không thì vòng lặp; có thì memo/DP; còn **cấu trúc lồng** thì đệ quy mới thực sự thắng. Đệ quy đẹp ở cây và chia-để-trị, xấu ở danh sách phẳng.

---

### 4. Memo đặt sai chỗ: mỗi lần gọi hàm là một bảng mới

```python
# ❌ Cố ý sai: dict nằm BÊN TRONG hàm
def tinh(menh_gia, muc):
    nho = {}
    def quy(t):
        if t in nho:
            return nho[t]
        if t <= 0:
            return 1 if t == 0 else 0
        nho[t] = sum(quy(t - m) for m in menh_gia)
        return nho[t]
    return quy(muc)


print(tinh([1, 2, 3], 22))
```

**Triệu chứng:** kết quả vẫn **đúng** (`410744`), không lỗi, chỉ là… chậm như không memo. Gắn một bộ đếm vào `quy` rồi gọi `tinh([1, 2, 3], 22)` **ba lần**: trên máy soạn bài, mỗi lần gọi lại tiêu tốn đúng **67** lời gọi nội bộ — 67, rồi 67, rồi 67 — thay vì dùng lại bảng của lần trước.

**Vì sao sai:** `nho = {}` nằm trong thân `tinh`, nên mỗi lần gọi `tinh(...)` từ ngoài là dựng lại một bảng rỗng. Memo của bạn **sống bằng đúng vòng đời của một lời gọi** — tức không sống chút nào.

**Cách nghĩ để tự sửa:** biết rõ bảng của bạn nằm ở phạm vi nào (Bài 08 Track 02 đã dạy chuyện "chữ nằm ở đâu"). Ba chỗ hợp lệ, mỗi chỗ một vòng đời: dict **bao ngoài** hàm đệ quy (như `cau_thang.py`), `functools.cache` gắn vào **chính hàm**, hoặc bảng truyền **vào như tham số** nếu bạn cần chạy nhiều lần với dữ liệu khác nhau.

---

### 5. Cache trả lời cho dữ liệu đã thay đổi

```python
# ❌ Cố ý sai: kết quả phụ thuộc thứ ở ngoài tham số
from functools import cache

QUOTA = {"An": 2}


@cache
def con_phep(ten):
    return QUOTA[ten] > 0


print(con_phep("An"))
QUOTA["An"] = 0
print(con_phep("An"))
```

**Triệu chứng:**

```text
True
True
```

và `cache_info()` báo `hits=1` cho lần thứ hai — câu trả lời đến từ cache, không đến từ `QUOTA` mới.

**Vì sao sai:** cache chỉ có thể đúng khi kết quả là **hàm thuần túy của tham số**. Bạn vừa cho nó một đầu vào thứ hai (biến toàn cục) mà nó không nhìn thấy.

**Cách nghĩ để tự sửa:** trước khi cho một hàm ăn `@cache`, liệt kê **mọi thứ quyết định kết quả**. Tất cả phải nằm trong tham số; cái gì nằm ngoài thì hoặc đưa vào tham số, hoặc bỏ cache. Cùng nguyên tắc đó áp dụng cho dict thường, và cho `ghi_nho` của Bài 08.

---

### 6. Khóa là thứ mutable (hoặc là một list)

```python
# ❌ Cố ý sai: truyền danh sách công việc vào hàm có cache
from functools import cache


@cache
def so_lam(nhiem_vu):
    return len(set(nhiem_vu))


try:
    so_lam(["a", "b"])
except TypeError as e:
    print(type(e).__name__ + ":", e)
```

**Triệu chứng:**

```text
TypeError: unhashable type: 'list'
```

**Vì sao sai:** mọi bảng memo keyed theo tham số, nên tham số phải hashable. `list` không được — và điều đó **có chủ đích**: một cái list thay đổi hình dạng thì khóa cũ trỏ tới ô sai, giống hệt họ lỗi "chọn mutable làm định danh" ở Bài 12 (Track 02).

**Cách nghĩ để tự sửa:** đổi **chữ** trong tham số, không đổi thiết kế một cách vô thức: tuple cho dữ liệu thứ tự, `frozenset` cho tập hợp, hoặc `key=lambda` một chỉ số ổn định. Và nếu bạn thấy mình `tuple(ds)` chỉ để vừa cache, hãy hỏi xem thứ tự có thật sự thuộc về bài toán không.

---

### 7. Quên guard cho phía "vượt quá": bài toán con âm

```python
# ❌ Cố ý sai: chỉ chặn đúng 0
def cach_quen_am(t):
    if t == 0:
        return 1
    return sum(cach_quen_am(t - bac) for bac in (1, 2, 3))


try:
    print(cach_quen_am(-1))
except RecursionError as e:
    print(type(e).__name__ + ":", e)
```

**Triệu chứng:**

```text
RecursionError: maximum recursion depth exceeded
```

**Vì sao sai:** `t - bac` **không đảm bảo** chạm đúng 0. Với `t = -1` nó đi `-2, -3, …` mãi. Bài nào bước nhảy có thể bỏ qua đích thì phải chặn **cả hai phía**: `<= 0` (hoặc `< 0` trả 0) chứ không phải `== 0`.

**Cách nghĩ để tự sửa:** tự hỏi "này có thể **nhảy qua** base case không?". Nhảy được thì base case là một **miền**, không phải một điểm.

---

### 8. Bảng DP dùng ô mang chỉ số âm

```python
# ❌ Cố ý sai: quên kiểm tra h - bac >= 0
def cach_loi(t):
    bang = [0] * (t + 1)
    bang[0] = 1
    for h in range(1, t + 1):
        bang[h] = sum(bang[h - bac] for bac in (1, 2, 3))
    return bang[t]


print([cach_loi(t) for t in range(7)])
```

**Triệu chứng:**

```text
[1, 2, 2, 4, 7, 13, 24]
```

Bản đúng (`cach_dp` trong ví dụ tổng hợp, có điều kiện `h - bac >= 0`) cho `[1, 1, 2, 4, 7, 13, 24]`. Hai dãy **trùng nhau ở `t = 0`**, lệch ngay ở **giá trị thứ hai** (`t = 1`: `2` thay vì `1`), rồi **trùng lại** ở mọi `t` từ 2 đến 6 trong phạm vi vừa in — đã so từng chỉ số. Một bug lệch đúng một ô ở đầu bảng mà các ô sau vẫn "đẹp" là loại bug nguy hiểm nhất của DP.

**Vì sao sai:** `bang[-1]` ở Python **không raise** — nó lấy phần tử cuối bảng, một con số 0 "có vẻ vô hại" nhưng thật ra là ô của bậc `t`. Không có lỗi, chỉ có số liệu sai lặng lẽ lan lên các dòng sau.

**Cách nghĩ để tự sửa:** trong bảng DP, mọi công thức truy cập ô phải đi kèm **điều kiện biên tường minh**. Và đừng kiểm tra bằng cách "in thử ba số cuối" — hãy in cả dãy từ `0` và so với cái bạn **đoán trước** bằng tay cho `t = 0, 1, 2`.

---

### 9. Coi memo là miễn phí về bộ nhớ

```python
# 🔧 Đếm số ô mà cache phải giữ
from functools import cache


@cache
def bang(tien):
    return (tien, tien)


for tien in range(40):
    bang(tien)
print(bang.cache_info())
```

**Triệu chứng:**

```text
CacheInfo(hits=0, misses=40, maxsize=None, currsize=40)
```

**Vì sao sai:** `functools.cache` là `lru_cache(maxsize=None)`: nó giữ **mọi trạng thái đã đi qua**, không tự rơi gì cả. Ở bài thang máy, bảng bottom-up chỉ cần `t+1` ô, còn cache top-down của chính code đó nhớ `t+3` khóa (`0..t` cộng `-1`, `-2` mà đệ quy chạm tới) — cả hai đều rẻ, nhưng là **hai con số mô tả hai thứ khác nhau**, và `currsize` sẽ báo con số thứ hai. Ở bài có state hai chiều `(chỉ số món, số tiền còn lại)` với 500 món và 10 000 đồng, bạn vừa đổi `O(2ⁿ)` thời gian lấy `O(n·S)` bộ nhớ, và `n·S` có thể là năm triệu ô.

**Cách nghĩ để tự sửa:** nói **cả hai** chi phí của một lời giải memo: bao nhiêu trạng thái, và mỗi trạng thái giữ bao nhiêu thứ. Nếu con số thứ hai quá lớn, hoặc thứ tự tính đã biết chắc, chuyển sang bottom-up và **thu nhỏ bảng** (bài thang máy chỉ cần ba số hạng trước, không cần cả list) — bottom-up chính là nơi bạn được phép làm việc đó.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
