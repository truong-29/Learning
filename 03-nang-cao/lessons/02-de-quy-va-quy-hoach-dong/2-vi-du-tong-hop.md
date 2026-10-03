# Bài 02 — Ví dụ minh họa tổng hợp

> Track: Nâng cao (Advanced) · Bài 02

Thang máy của một tòa nhà bị lỗi: mỗi lần chỉ bước được **1, 2 hoặc 3 bậc**. Hai câu hỏi được đặt ra cho cùng một tình huống — *có bao nhiêu cách lên tới bậc `t`?* và *ít nhất phải bước mấy lần?* — và mỗi câu hỏi đi qua bốn bản cài đặt: đệ quy thuần, đệ quy có memo, `functools.cache`, và bottom-up. Chạy trên CPython 3.11.9 (Windows); mọi con số dưới đây là output thật.

```python
# cau_thang.py
"""Đếm cách lên cầu thang và số bậc phải bước: một state, hai transition.

Chạy:  python cau_thang.py
"""

from functools import cache

BAC = (1, 2, 3)


def cach_quy_thuan(t):
    """Đệ quy thuần: gọi lại chính nó cho mỗi cỡ bước."""
    if t <= 0:
        return 1 if t == 0 else 0
    return sum(cach_quy_thuan(t - bac) for bac in BAC)


so_lan = 0


def cach_quy_dem(t):
    global so_lan
    so_lan += 1
    if t <= 0:
        return 1 if t == 0 else 0
    return sum(cach_quy_dem(t - bac) for bac in BAC)


nho = {}


def cach_memo(t):
    if t in nho:
        return nho[t]
    if t <= 0:
        ket = 1 if t == 0 else 0
    else:
        ket = sum(cach_memo(t - bac) for bac in BAC)
    nho[t] = ket
    return ket


def cach_dp(t):
    bang = [0] * (t + 1)
    bang[0] = 1
    for h in range(1, t + 1):
        bang[h] = sum(bang[h - bac] for bac in BAC if h - bac >= 0)
    return bang[t]


def it_buoc_quy(t):
    if t <= 0:
        return 0
    return 1 + min(it_buoc_quy(t - bac) for bac in BAC)


def it_buoc_dp(t):
    if t <= 0:
        return 0
    bang = [0] * (t + 1)
    for h in range(1, t + 1):
        bang[h] = 1 + min(bang[h - bac] for bac in BAC if h - bac >= 0)
    return bang[t]


print("=== 1. Cùng một state, hai câu hỏi ===")
dai = 12
print("t        :", list(range(dai + 1)))
print("cach_dp  :", [cach_dp(t) for t in range(dai + 1)])
print("cach_quy :", [cach_quy_thuan(t) for t in range(dai + 1)])
print("buoc_dp  :", [it_buoc_dp(t) for t in range(dai + 1)])
print("buoc_quy :", [it_buoc_quy(t) for t in range(dai + 1)])
print()
print("=== 2. Giá phải trả cho mỗi cách viết ===")
for t in (20, 24, 26):
    so_lan = 0
    cach_quy_dem(t)
    quy = so_lan
    nho.clear()
    kq_memo = cach_memo(t)
    memo = len(nho)
    print(f"t = {t:>3} | kết quả {kq_memo:>7} | lời gọi đệ quy thuần {quy:>9} | số khóa memo đã nhớ {memo:>4}")
print()
print("=== 3. Bản có cache của functools ===")

@cache
def cach_functools(t):
    if t <= 0:
        return 1 if t == 0 else 0
    return sum(cach_functools(t - bac) for bac in BAC)


for t in (26, 40):
    cach_functools.cache_clear()
    print(f"t = {t:>3} | {cach_functools(t):>9} | {cach_functools.cache_info()}")
print()
print("=== 4. Ba bản có cùng kết quả không? ===")
so_sanh = [cach_dp(t) for t in range(25)]
print("dp == memo   :", so_sanh == [cach_memo(t) for t in range(25)])
print("dp == quy    :", so_sanh == [cach_quy_thuan(t) for t in range(25)])
print("dp == cache  :", so_sanh == [cach_functools(t) for t in range(25)])
```

### Chạy thật

```bash
python cau_thang.py
```

```text
=== 1. Cùng một state, hai câu hỏi ===
t        : [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
cach_dp  : [1, 1, 2, 4, 7, 13, 24, 44, 81, 149, 274, 504, 927]
cach_quy : [1, 1, 2, 4, 7, 13, 24, 44, 81, 149, 274, 504, 927]
buoc_dp  : [0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4]
buoc_quy : [0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4]

=== 2. Giá phải trả cho mỗi cách viết ===
t =  20 | kết quả  121415 | lời gọi đệ quy thuần    433993 | số khóa memo đã nhớ   23
t =  24 | kết quả 1389537 | lời gọi đệ quy thuần   4966849 | số khóa memo đã nhớ   27
t =  26 | kết quả 4700770 | lời gọi đệ quy thuần  16802731 | số khóa memo đã nhớ   29

=== 3. Bản có cache của functools ===
t =  26 |   4700770 | CacheInfo(hits=50, misses=29, maxsize=None, currsize=29)
t =  40 | 23837527729 | CacheInfo(hits=78, misses=43, maxsize=None, currsize=43)

=== 4. Ba bản có cùng kết quả không? ===
dp == memo   : True
dp == quy    : True
dp == cache  : True
```

### Đọc lại từng chỗ thiết kế

**`t` là state duy nhất.** Mọi hàm ở trên nhận đúng một số — đó là toàn bộ thông tin mà kết quả cần. Thêm bất cứ thứ gì khác (bậc đang đứng, số bước đã đi) vào tham số là tự làm bảng memo phình ra mà không thu được gì.

**Transition là một dòng, và nó *là* lời giải.** `cach_quy_thuan` viết ra `1 + 2 + 3` bằng `sum(...)`: các lựa chọn rời nhau nên **cộng**. `it_buoc_quy` viết `1 + min(...)`: đang tìm cực tiểu nên **min**. Hai công thức đó khác nhau ở đúng một ký tự toán học, và khác nhau hoàn toàn về ý nghĩa — đây là chỗ "tôi làm DP" trở thành một câu trả lời vô nghĩa nếu không nói được transition.

**Base case có hai nhánh, và nhánh thứ hai cứu bạn.** `t == 0` trả 1 (đúng nơi, tính là một cách); `t < 0` trả 0 (vượt bậc, không phải một cách). Bỏ riêng `t == 0` và gọi `cach_quy_thuan(-1)` thì `t - bac` càng đi càng âm — `RecursionError`. Đã đo ở mục 1.4 và 1.11.

**Cây gọi là lý do của exponential.** Bảng ở mục 2: `t = 26` cần **16 802 731** lời gọi đệ quy thuần, trong khi memo top-down chỉ nhớ **29** khóa — và 27 trong số đó là các trạng thái có nghĩa `0..26`, còn hai khóa `-1` và `-2` là sản phẩm của cách viết đệ quy (mỗi lần `t - bac` vượt xuống dưới 0, hàm vẫn trả lời rồi lưu kết quả). Tỉ lệ 16,8 triệu : 29 không phải là "hằng số tốt hơn", đó là **hai bậc khác nhau** (mục 1.7 và Bài 01 mục 1.5).

**`cache` báo cáo bằng chứng của nó — đọc đúng câu hỏi thì mới đúng.** `misses=29` ở `t = 26` bằng **số khóa đã nhớ** (`0..26` cộng `-1`, `-2`), tức **không trạng thái nào bị tính hai lần**; nó *không* phải con số của bảng bottom-up, vốn chỉ có `t+1 = 27` ô. `hits=50` là số lần một trạng thái đã tính được dùng lại. Đây là con số nên đọc khi nghi ngờ memo của bạn không ăn khớp — và là chỗ `len(nho)` của dict tự viết phải khớp với `currsize` của `functools.cache` (đã đo: cả hai đều 29 tại `t = 26`).

**Ba bản trùng kết quả, và đó là test thật sự.** Mục 4 so bằng `==` trên 25 giá trị liên tiếp — không phải so "có ra số giống số trong tài liệu". Bản DP không cần stack, không cần trần đệ quy, và có thể thu nhỏ bộ nhớ; ba cái đó là thứ bạn mua được bằng cách đổi hướng tính.

### Ba điều ví dụ này vừa chặn bạn mắc

1. **Đệ quy không phải "cách viết cho sang"**: cùng một công thức, bốn bản, chi phí chênh nhau hàng trăm nghìn lần — và bạn chỉ biết khi có bộ đếm.
2. **Memo không biến bài toán thành `O(n)`**: nó biến *số trạng thái* thành chi phí. Phải tự chứng minh số trạng thái nhỏ (ở đây: `t+1` trạng thái **có nghĩa**, `t+3` khóa **thực sự được cache** bởi bản đệ quy này), không được đoán.
3. **State giống nhau ≠ lời giải giống nhau**: `+` và `min` trên cùng một state cho hai bài toán khác nhau. Đọc lại một câu transition trước khi code, đó là toàn bộ kỹ năng của bài này.

Tự thử thêm (không bắt buộc): thêm ràng buộc "không được bước 2 bậc **hai lần liên tiếp**". Hãy trả lời ba câu trước khi sửa code: state mới phải chứa thêm thông tin gì? transition viết lại thế nào? số trạng thái **có nghĩa** còn là `t+1` nữa không? Sau đó kiểm chứng bằng cách in 13 giá trị đầu và so với `cach_dp` (phải **khác** từ một chỗ nào đó — tìm chỗ đó).

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
