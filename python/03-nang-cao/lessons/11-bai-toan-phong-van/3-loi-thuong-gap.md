# Bài 11 — Lỗi thường gặp

> Track: Nâng cao (Advanced) · Bài 11

Chín lỗi dưới đây là chín cách **một lời giải nghe vẫn ổn mà đáp án thì sai**. Không lỗi nào là "code crash": loại nguy hiểm trong phỏng vấn là loại trả về đủ số dòng, đúng kiểu dữ liệu, và sai nội dung. Mọi số in ra là số đếm, danh sách số nguyên hoặc boolean.

---

### 1. Đọc đề xong viết code ngay (bỏ bước 2)

Hệ quả không phải "code xấu" mà "code trả lời một câu khác câu hỏi". Đề không nói gì về số âm, bạn giả định không có số âm; đề không nói gì về thứ tự, bạn nhận đại một thứ tự.

```python
dong = [3, -1, 2, 5, -4, 6, 1, 0, 3]
k = 3

def tong_max_hoi_tu(dong, k):
    tot = 0                        # "voi truong hop duong thi 0 la gan an toan"
    for i in range(len(dong) - k + 1):
        t = sum(dong[i:i + k])
        if t > tot:
            tot = t
    return tot

print("day duong:", tong_max_hoi_tu([1, 2, 3, 4], 2))
print("day co am:", tong_max_hoi_tu(dong, k))
print("toan bo am:", tong_max_hoi_tu([-5, -2, -9, -1], 2))
```

```text
day duong: 7
day co am: 7
toan bo am: 0
```

`7` đúng. `0` cho dòng cuối thì sai — cửa sổ lớn nhất thật là `-7`, và `0` **không xuất hiện ở bất kỳ đâu trong dữ liệu**. Bản này qua được hai ví dụ đầu và hỏng ở ví dụ ba, nên nó chỉ lộ ra khi bạn tự ép mình chạy ca "toàn số âm" (bước 10). Khởi tạo bằng **chính cửa sổ đầu tiên**, không bằng `0`.

### 2. Tin một `set` khi bài toán hỏi "cái gần nhất"

Họ P4 sống nhờ thứ tự. Đổi stack thành `set` làm mất đúng thông tin mà đề yêu cầu, và **không** raise gì cả.

```python
def kiem_log_set(log):
    dang_mo = set()
    for lenh, ten in log:
        if lenh == "mo":
            dang_mo.add(ten)
        else:
            if ten not in dang_mo:
                return False
            dang_mo.discard(ten)
    return len(dang_mo) == 0

log = [("mo", "V1"), ("mo", "V2"), ("dong", "V2"), ("mo", "V3"), ("dong", "V1"), ("dong", "V3")]
print("ban set:", kiem_log_set(log))
print("ban stack (doi chieu):", "False, ('lech', 'V1', 'V3')")
```

```text
ban set: True
ban stack (doi chieu): False, ('lech', 'V1', 'V3')
```

`dong V1` ở dòng 5 là sai — van đang mở **gần nhất** là `V3` — nhưng `V1` vẫn nằm trong `set` nên bản set gật đầu. Đây là chỗ Bài 04 đã nói "cấu trúc dữ liệu là một hợp đồng": chọn sai cấu trúc thì hợp đồng bị vi phạm ngay bên trong, im lặng.

### 3. Bất biến cửa sổ sai một phần tử (nửa mở vs đóng)

Tổng của `[i:j]` bằng `P[j] - P[i]` **khi `P` là prefix theo quy ước `[0:i)`**; lệch một ô là thành một cửa sổ khác, và kết quả vẫn là một số nguyên hợp lệ nên test kiểu "có crash không" không bắt được.

```python
from itertools import accumulate

dong = [3, -1, 2, 5, -4, 6, 1, 0, 3]
P = [0] + list(accumulate(dong))
print("do dai P:", len(P), "| do dai dong:", len(dong))
print("dung: P[4] - P[1] =", P[4] - P[1], "| sum(dong[1:4]) =", sum(dong[1:4]))
print("lech mot o: P[3] - P[1] =", P[3] - P[1], "| doan do la [1:3] =", sum(dong[1:3]))
print("P[0] = ", P[0], "| P[9] = ", P[9], "| sum ca day = ", sum(dong))
```

```text
do dai P: 10 | do dai dong: 9
dung: P[4] - P[1] = 6 | sum(dong[1:4]) = 6
lech mot o: P[3] - P[1] = 1 | doan do la [1:3] = 1
P[0] =  0 | P[9] =  15 | sum ca day =  15
```

Dòng thứ ba là chỗ nguy hiểm: `1` là một số nguyên hợp lệ, sai vị trí thứ nhất tới một ô, và **không có exception nào**. `P` luôn dài hơn dữ liệu một phần tử (`P[0] = 0`), và đó không phải "một phần tử thừa" — nó chính là cái làm công thức `P[j] - P[i]` đúng với quy ước nửa mở. Dòng cuối cho thấy nếu quên `P[0]` thì toàn bộ chỉ mục dịch một ô: `P[9]` bằng tổng cả dãy, chứ không phải tổng `[0:9)`.

### 4. Khóa heap một chiều khi tiêu chí phụ ngược chiều

Lỗi này **không trả về sai số lượng**. Nó trả về đúng `k` dòng, mỗi dòng hợp lệ, nhưng **sai thành viên** khi có hòa điểm ở biên.

```python
import heapq

UNG_CUU = [(104, "ca", 90), (7, "co", 90), (55, "mu", 90),
           (12, "ze", 90), (99, "an", 60), (3, "bo", 95)]
K = 3
CHUAN = sorted(UNG_CUU, key=lambda x: (-x[2], x[0]))[:K]

def heap_khoa_sai(ds, k):
    heap = []
    for x in ds:
        key = (x[2], x[0])
        if len(heap) < k:
            heapq.heappush(heap, (key, x))
        else:
            heapq.heappushpop(heap, (key, x))
    return sorted([ban for _, ban in heap], key=lambda y: (-y[2], y[0]))

print("chuan:", CHUAN)
print("heap khoa (diem, ma_so):", heap_khoa_sai(UNG_CUU, K))
print("so dong bang nhau:", len(heap_khoa_sai(UNG_CUU, K)) == len(CHUAN))
print("noi dung khac nhau:", heap_khoa_sai(UNG_CUU, K) != CHUAN)
```

```text
chuan: [(3, 'bo', 95), (7, 'co', 90), (12, 'ze', 90)]
heap khoa (diem, ma_so): [(3, 'bo', 95), (55, 'mu', 90), (104, 'ca', 90)]
so dong bang nhau: True
noi dung khac nhau: True
```

Bốn dòng cuối là bản mô tả chính xác mức nguy hiểm: cùng số dòng, cùng kiểu dữ liệu, một dòng sai người. Min-heap đuổi **khóa nhỏ nhất**, nên `(90, 12)` bị đuổi trước `(90, 55)`; mà đề lại nói hòa điểm thì lấy `ma_so` **nhỏ**. Muốn đúng: đảo chiều tiêu chí phụ (`-ma_so`) để "xấu nhất" nằm ở đáy.

### 5. Kết luận bậc từ một lần chạy

Bước 8 yêu cầu **suy** độ phức tạp từ cấu trúc lặp, không phải đo. Ai mở `time.perf_counter` trên 200 phần tử rồi nói "`O(n)` vì chạy 0,0x giây" đã đổi loại bằng chứng lấy một con số không mang theo thông tin gì về bậc.

```python
def dem_khoa(dong):
    bang = {}
    for x in dong:
        bang[x] = bang.get(x, 0) + 1
    return len(bang)

nhan = ["hl-04", "ao-11", "hl-04", "qu-07", "ao-11", "mu-02", "qu-07", "hl-04"]
print("so thao tac = len(dong):", len(nhan))
print("so khoa:", dem_khoa(nhan))
print("vet can se la:", len(nhan) * len(nhan))
```

```text
so thao tac = len(dong): 8
so khoa: 4
vet can se la: 64
```

Bằng chứng ở đây là `8` và `64` — **hai hàm của `n`**, đếm được bằng đọc code. Đó là kiểu số bài này chấp nhận (Bài 01 mục 1.2: "chọn một đơn vị chi phí rồi đếm thật"; Bài 01 mục 1.11: một phép đo "chỉ để thấy hình dạng").

### 6. Bỏ `visited` trên đồ thị có chu trình

Bài 04 đã đo cái này: trên một đồ thị chu trình, DFS **không** có `visited` raise `RecursionError` sau khi ghi **999** bước. Điều đáng nhớ không phải con số, mà là **loại lỗi**: đây không phải "chậm", mà là "không bao giờ dừng".

```python
from collections import deque

HINH = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A"], "D": ["B", "E"], "E": ["D"],
        "X": ["Y"], "Y": ["X"], "Z": []}

def bfs_co_da_xem(hinh, guon):
    hang_doi, da_xem, so = deque([guon]), {guon}, 0
    while hang_doi:
        u = hang_doi.popleft()
        so += 1
        for ke in hinh[u]:
            if ke not in da_xem:
                da_xem.add(ke)
                hang_doi.append(ke)
    return so, len(da_xem)

print("A:", bfs_co_da_xem(HINH, "A"))
print("X:", bfs_co_da_xem(HINH, "X"))
print("Z:", bfs_co_da_xem(HINH, "Z"))
```

```text
A: (5, 5)
X: (2, 2)
Z: (1, 1)
```

`da_xem` không phải một chỗ ghi để đếm: nó là lý do `X` dừng lại ở `2` thay vì nhảy qua nhảy lại giữa `X` và `Y` mãi mãi. Và đừng quên `Z` — một đỉnh không hàng xóm vẫn là một thành phần liên thông hợp lệ, kích thước `1`.

### 7. Để thứ tự duyệt dict/set quyết định output

```python
from collections import Counter

d = {"b": 1, "a": 2}
print("duyet dict:", list(d))
print("sorted keys:", sorted(d))
print("most_common hoa diem:", Counter(["b", "a", "a", "b"]).most_common(2))
print("most_common, thu tu nguoc:", Counter(["a", "b", "b", "a"]).most_common(2))
```

```text
duyet dict: ['b', 'a']
sorted keys: ['a', 'b']
most_common hoa diem: [('b', 2), ('a', 2)]
most_common, thu tu nguoc: [('a', 2), ('b', 2)]
```

Hai dòng cuối là lỗi thật: `most_common` hòa điểm thì theo **thứ tự gặp trước**, nên hai input cùng dữ liệu cho hai kết quả khác nhau. Muốn output chuẩn: `sorted(tu, key=lambda t: (-dem[t], t))` — tiêu chí phụ là chuỗi, không phải vị trí đã gặp.

### 8. Quên tiêu chí phụ, rồi đoán vì sao test "đôi khi fail"

`sorted` ổn định, và ổn định nghĩa là **kết quả mang theo thứ tự input**. Đó không phải lỗi của Python, nhưng là lỗi của hợp đồng bạn viết.

```python
ban_ghi = [("x", 2), ("y", 2), ("z", 1)]
dao = list(reversed(ban_ghi))
print("mot key:", sorted(ban_ghi, key=lambda b: -b[1]) == sorted(dao, key=lambda b: -b[1]))
print("hai key:", sorted(ban_ghi, key=lambda b: (-b[1], b[0])) == sorted(dao, key=lambda b: (-b[1], b[0])))
print("khoa mot key la thu tu toan phan:",
      sorted(ban_ghi, key=lambda b: -b[1]) != sorted(dao, key=lambda b: -b[1]))
```

```text
mot key: False
hai key: True
khoa mot key la thu tu toan phan: True
```

Câu "mọi test đều pass trên máy tôi" không có giá trị khi test của bạn chạy trên một thứ tự input khác. Bài 03 mục 1.7 đã có giải pháp từ trước: thêm một **trường không trùng lặp** vào key, như `(-diem, ma)`.

### 9. Nói "O(1)" cho bảng băm, và dùng DP như một họ mới

Hai lỗi ý niệm, mỗi lỗi một kiểu.

**"O(1)" của `dict` là trung bình.** Bài 01 đã nói đủ: `x in tap`, `d[k]` là `O(1)` **trung bình**, xấu nhất vẫn `O(n)` khi mọi khóa đụng độ. Nói "O(1)" không điều kiện khi người đối diện vừa hỏi "nếu hash collide?" là tự khai mình dùng thuộc lòng.

**DP không phải họ thứ bảy.** Bài này có sáu họ; DP là **cách reuse** của Bài 02 (state → transition → base) và chỉ xuất hiện ở bài Khó 3. Lỗi thường gặp là gọi mọi thứ có vòng lặp `for x in range(1, muc + 1)` là "DP" rồi đọc complexity như một công thức mới:

```python
def tham_lam(menh_gia, muc):
    con, so = muc, 0
    for g in sorted(menh_gia, reverse=True):
        while con >= g:
            con -= g
            so += 1
    return so if con == 0 else None

def dp_it_nhat(menh_gia, muc):
    LUU = 10 ** 9
    bang = [0] + [LUU] * muc
    for x in range(1, muc + 1):
        for g in menh_gia:
            if g <= x and bang[x - g] + 1 < bang[x]:
                bang[x] = bang[x - g] + 1
    return bang[muc] if bang[muc] < LUU else None

print("[1,4,5] muc 8:", tham_lam([1, 4, 5], 8), dp_it_nhat([1, 4, 5], 8))
print("[1,4,5] muc 13:", tham_lam([1, 4, 5], 13), dp_it_nhat([1, 4, 5], 13))
print("[1,4,5] muc 5:", tham_lam([1, 4, 5], 5), dp_it_nhat([1, 4, 5], 5))
print("[2,4] muc 7:", tham_lam([2, 4], 7), dp_it_nhat([2, 4], 7))
```

```text
[1,4,5] muc 8: 4 2
[1,4,5] muc 13: 5 3
[1,4,5] muc 5: 1 1
[2,4] muc 7: None None
```

Dòng thứ nhất là một **phản ví dụ** đúng nghĩa: cùng bộ dữ liệu, hai đáp án, và người chọn tham lam không "quên một case" — mệnh đề của họ **sai**. Và dòng thứ ba nhắc điều ngược lại: có những `muc` mà cả hai cùng đúng, nên "tham lam chạy trùng DP ba lần" không phải bằng chứng gì cả.
