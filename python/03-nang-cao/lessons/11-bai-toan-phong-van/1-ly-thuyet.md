# Bài 11 — Kiến thức cơ bản

> Track: Nâng cao (Advanced) · Bài 11
> Mọi lệnh in ra trong bài này chạy trên CPython 3.11.9 (Windows 10) và **giống hệt nhau** qua các lần chạy: bằng chứng của bài là **số thao tác**, tên hàm và boolean — không phải giây.

## 📖 1. Kiến thức cơ bản

### 1.1. Quy trình mười bước — và nó là nội dung, không là phần dẫn

Bài 10 làm việc với một chương trình **đã tồn tại**: ta đo, ta thấy, ta kết luận. Bài này làm việc với một **đề bài chưa có code nào**: không có gì để đo trước khi viết, nên cái thay thế cho phép đo là **lập luận về số thao tác** và **một bất biến**. Đó là khác biệt duy nhất giữa hai bài, và nó quyết định toàn bộ cách làm việc ở đây.

```text
1. doc de              - ghi lai bang loi cua ban: cai vao la gi, cai ra la gi
2. hop dong I/O        - kieu du lieu, pham vi gia tri, gi duoc phep trung, cai gi la "khong co"
3. nhan hinh dang bai  - "bai nay gaiiong ho cau truc nao da hoc?" (muc 1.11)
4. brute-force baseline- loi nao dung, viet duoc trong 10 phut, dem so thao tac cua no
5. tim phan thua       - cai gi duoc tinh lai nhieu lan? cai gi da tra loi cho vi tri khac?
6. phat bieu invariant - mot cau dung truoc, trong va sau moi vong lap
7. chon cau truc       - tu buoc 5-6, khong tu so thich
8. suy complexity      - thoi gian + bo nho, dua tren vong lap va gia tien cua cau truc
9. implement           - that ngan, dung cai da hoc o Track 03
10. kiem bien          - rong, mot phan tu, trung lap, am, khong loi giai, dau hoa
```

Hai bước bị bỏ nhiều nhất là **2** và **10**. Bước 2 vì người làm bài nhảy ngay vào bước 3; bước 10 vì code "chạy đúng" trên ví dụ trong đề. Trong phỏng vấn, chính hai bước đó là thứ người đối diện nghe thấy bạn nói.

Một quy trình chỉ có giá trị khi nó để lại **sản phẩm kiểm được**. Ở bài này sản phẩm là: (a) một phát biểu bất biến bằng tiếng Việt, (b) một cặp con số độ phức tạp có nguồn gốc (do vòng lặp nào sinh ra), (c) một danh sách biên mà bạn đã thật sự chạy.

### 1.2. Họ P1 — tra theo khóa: `dict`/`set` và máy đếm

**Hình dạng:** "có cặp nào không?", "xuất hiện mấy lần?", "phần tử đầu tiên chỉ có một lần", "nhãn nào khác nhau". Từ khóa nhận diện: **đếm**, **đã thấy chưa**, **tra theo tên**.

Bản đầu tiên luôn là quét lồng — và nó không sai, chỉ đắt:

```python
nhan = ["hl-04", "ao-11", "hl-04", "qu-07", "ao-11", "mu-02", "qu-07", "hl-04"]

so_sanh = 0
bang_quet = []
for x in nhan:
    dem = 0
    for y in nhan:
        so_sanh += 1
        if y == x:
            dem += 1
    if dem == 1 and x not in bang_quet:
        bang_quet.append(x)

dem_dict = {}
for x in nhan:
    dem_dict[x] = dem_dict.get(x, 0) + 1
qua_dem = [x for x in dem_dict if dem_dict[x] == 1]

print("vet can:", so_sanh, "phep so sanh | dict:", len(nhan), "thao tac")
print("hai ben cung ra:", bang_quet == qua_dem, bang_quet)
print("so khoa sinh ra:", len(dem_dict))
```

Chạy:

```text
vet can: 64 phep so sanh | dict: 8 thao tac
hai ben cung ra: True ['mu-02']
so khoa sinh ra: 4
```

8 phần tử thì 64 với 8 chưa phải vấn đề. 8 000 phần tử thì 64 000 000 với 8 000 là vấn đề. Bài 01 mục 1.6 đã cho lý do: **lồng nhau thì nhân** — vòng trong chạy `n` lần với mỗi vòng ngoài, nên bản quét là `O(n²)`, còn bản đếm là `O(n)`; bộ nhớ phụ đổi từ `O(1)` sang `O(k)` với `k` là số nhãn phân biệt.

Ba điều phải nói cho đủ khi dùng bảng băm, và cả ba đều đã có chỗ dạy:

| Điều | Lấy ở đâu |
|---|---|
| `Counter` trả `0` cho khóa chưa có **mà không chèn** khóa đó | Bài 09 (Track 02) mục 1.7 |
| `dict`/`set` tra `O(1)` **trung bình**, với giả định hàm băm phân tán tốt; xấu nhất vẫn `O(n)` khi mọi khóa đụng độ | Bài 01 mục 1.4 và 1.7 |
| Khóa phải **hashable**; list không dùng làm khóa được | Bài 04 mục 1.8 |

```python
from collections import Counter

dem = Counter(["hl-04", "ao-11", "mu-02"])
print("khoa chua co:", dem["khong_co"], "| bi chen theo khong:", "khong_co" in dem)

try:
    {[1, 2]: "list la khoa?"}
except TypeError as loi:
    print(type(loi).__name__, ":", loi)
```

```text
khoa chua co: 0 | bi chen theo khong: False
TypeError : unhashable type: 'list'
```

Hai cái bẫy kinh điển của họ này: **duplicates** (đếm phân biệt và tồn tại là hai câu hỏi khác nhau — `x in set` chỉ trả lời cái thứ hai) và **singleton** (danh sách một phần tử là trường hợp đúng, không phải trường hợp lỗi). Bài này yêu cầu cả hai trong mọi đề thuộc họ P1.

### 1.3. Họ P2 — quét có trật tự: tìm nhị phân và **hai con trỏ**

**Hình dạng:** dữ liệu **đã sắp xếp** (hoặc được phép sắp), và câu hỏi dạng "có cặp nào", "tìm vị trí", "đếm theo ngưỡng".

Tìm nhị phân không mới: Bài 03 mục 1.3 viết tay `ti_moi_nhi_phan` với bất biến *"nếu `x` có trong `cot_khoa`, vị trí của nó nằm trong nửa đoạn `[trái, phải)`"*, mục 1.4 cho `bisect_left`/`bisect_right`. Cái **chưa bài nào dạy là kỹ thuật hai con trỏ**, nên phần này là cầu nối địa phương — nó dùng đúng hai nguyên liệu đã có (chỉ mục trái, chỉ mục phải) và đặt tên cho cách đi.

Ý tưởng: đặt `trái` ở đầu, `phai` ở cuối. Tổng quá nhỏ thì tăng `trái`; quá lớn thì giảm `phai`. Mỗi bước **loại bỏ có lý do**: khi `ds[trai] + ds[phai] < muc`, thì `ds[trai]` ghép với **bất kỳ** phần tử nào bên phải cũng nhỏ hơn `muc` (vì mọi phần tử bên trái `phai` đều nhỏ hơn `ds[phai]`), nên `trai` không còn cơ hội — bỏ nó.

Bất biến: *"nếu còn cặp nghiệm, cặp đó nằm trọn trong đoạn `[trái, phai]`"*.

```python
def cap_tong(ds, muc):
    """ds DA sap thu tu tang dan."""
    trai, phai, vong = 0, len(ds) - 1, 0
    while trai < phai:
        vong += 1
        tong = ds[trai] + ds[phai]
        if tong == muc:
            return ds[trai], ds[phai], vong
        if tong < muc:
            trai += 1
        else:
            phai -= 1
    return None, None, vong

d_so = [-8, -3, -3, 0, 1, 2, 5, 5, 7, 11]
print("muc 4:", cap_tong(d_so, 4))
print("muc -6:", cap_tong(d_so, -6))
print("muc 0:", cap_tong(d_so, 0))
print("muc 100:", cap_tong(d_so, 100))
print("trung lap:", cap_tong([2, 2, 2, 2], 4))
print("rong:", cap_tong([], 0))
print("mot phan tu:", cap_tong([3], 3))
```

```text
muc 4: (-3, 7, 3)
muc -6: (-8, 2, 5)
muc 0: (None, None, 9)
muc 100: (None, None, 9)
trung lap: (2, 2, 1)
rong: (None, None, 0)
mot phan tu: (None, None, 0)
```

Đọc bốn dòng đầu: số **âm không phá** thuật toán (điều kiện là *có trật tự*, không phải *dương*); hai giá trị `-3` và `5` **lặp nhau** nhưng vẫn hợp lệ vì `trai < phai` bắt buộc hai **vị trí** khác nhau; và khi không có nghiệm, vòng lặp vẫn kết thúc sau đúng `n - 1` bước — mỗi bước đi một bước, không bao giờ đứng yên.

Vì sao chấp nhận trả giá sắp xếp?

```python
from itertools import accumulate

ds = list(range(-500, 500))

def vong_hai_con_tro(ds, muc):
    trai, phai, vong = 0, len(ds) - 1, 0
    while trai < phai:
        vong += 1
        tong = ds[trai] + ds[phai]
        if tong == muc:
            return vong
        if tong < muc:
            trai += 1
        else:
            phai -= 1
    return vong

print("so cap vet can phai xem:", len(ds) * (len(ds) - 1) // 2)
print("so vong hai con tro:", vong_hai_con_tro(ds, 999))
```

```text
so cap vet can phai xem: 499500
so vong hai con tro: 999
```

`999` so với `499500` không phải hai hằng số, mà là **hai bậc**: `O(n)` sau một lần `O(n log n)` (Bài 03 mục 1.6: `key` được gọi đúng một lần cho mỗi phần tử; mục 1.8: trộn là `O(n log n)` **đảm bảo cả trường hợp xấu nhất**) chống lại `O(n²)`. Sắp xếp một lần rồi quét là mua `O(n log n)` để bỏ `O(n²)` — đúng cái giao dịch "trả tiền một lần để những lần tìm sau rẻ hơn" mà Bài 03 mục 1.1 đã mở đầu bài đó bằng nó.

Cùng họ, một nguyên liệu thứ hai đã có sẵn: **đếm bằng hiệu hai điểm chèn**. Bài 03 mục 1.4 đã nói `bisect_right − bisect_left` chính là số lần xuất hiện:

```python
from bisect import bisect_left, bisect_right

d_so = [-8, -3, -3, 0, 1, 2, 5, 5, 7, 11]
print("so lan xuat hien cua 5:", bisect_right(d_so, 5) - bisect_left(d_so, 5))
print("vi tri chen cua 4:", bisect_left(d_so, 4), "| 4 co trong list:", 4 in d_so)
print("moi phan tu tu 1 den 9, dem bang bisect:",
      [bisect_right(d_so, x) - bisect_left(d_so, x) for x in range(1, 10)])
```

```text
so lan xuat hien cua 5: 2
vi tri chen cua 4: 6 | 4 co trong list: False
moi phan tu tu 1 den 9, dem bang bisect: [1, 1, 0, 0, 2, 0, 1, 0, 0]
```

### 1.4. Họ P3 — cửa sổ trượt và tổng tích lũy

Họ này **cũng là cầu nối địa phương**. Bài 04 mục 1.10 đã ghi `deque` cho "hàng đợi hai phía, **cửa sổ trượt**" trong bảng chọn cấu trúc, nhưng chưa bài nào thật sự dạy kỹ thuật. Và Bài 09 (Track 02) mục 1.11 đã dạy `itertools.accumulate` như một máy tích lũy trả iterator — chưa lần nào dùng nó để trả lời câu hỏi "tổng của đoạn `[i:j)` bằng mấy".

Trước hết, một cảnh báo từ vựng: "**cửa sổ trượt**" ở đây là **một đoạn liền kề của dữ liệu**, dài bao nhiêu đó và dịch đi từng bước. Nó **không liên quan** tới "cửa sổ lập lịch" / "cửa sổ xen kẽ" của Bài 06 — chỗ đó nói về khoảng thời gian bộ lập lịch có thể cắt giữa ĐỌC và GHI. Hai thứ trùng tên, khác trục: một cái là chỉ mục trong mảng, một cái là thứ tự giữa các thread.

**Cửa sổ cỡ cố định.** Một phần tử vào thì đúng một phần tử ra; không ai được tính lại từ đầu.

```python
from itertools import accumulate

do_rong = [3, -1, 2, 5, -4, 6, 1, 0, 3]
P = [0] + list(accumulate(do_rong))
print("prefix [0:i):", P)
print("tong doan [1:4] = P[4] - P[1]:", P[4] - P[1], "| truc tiep:", sum(do_rong[1:4]))

k = 3
bo_tron = 0
hien_tai = sum(do_rong[:k])
tot, vi_tri = hien_tai, 0
for i in range(k, len(do_rong)):
    bo_tron += 2
    hien_tai += do_rong[i] - do_rong[i - k]
    if hien_tai > tot:
        tot, vi_tri = hien_tai, i - k + 1
print("max cua so:", tot, "tai", do_rong[vi_tri:vi_tri + k])
print("so phep cong/tru bo tron:", bo_tron)
```

```text
prefix [0:i): [0, 3, 2, 4, 9, 5, 11, 12, 12, 15]
tong doan [1:4] = P[4] - P[1]: 6 | truc tiep: 6
max cua so: 7 tai [5, -4, 6]
so phep cong/tru bo tron: 12
```

Bất biến của cửa sổ: *"`hien_tai` luôn bằng đúng tổng của `k` phần tử kết thúc tại `i - 1`"*. Bất biến của prefix: "`P[i]` bằng tổng của `[0:i)`" — chú ý **quy ước nửa mở**, và `P` dài hơn dữ liệu một phần tử vì `P[0] = 0`; đó là lý do `P[4] - P[1]` là tổng `[1:4)` chứ không phải `[1:4]`.

Hai đại diện này **cùng một ý**: prefix biến một câu hỏi khoảng thành hai phép đọc; cửa sổ biến việc dịch đoạn thành hai phép cộng trừ. Prefix trả lời được **mọi** độ dài đoạn, đắt `O(n)` bộ nhớ; cửa sổ cỡ cố định trả lời đúng một độ dài, rẻ `O(1)` bộ nhớ.

```python
from itertools import accumulate

am = [-5, -2, -9, -1]
Pam = [0] + list(accumulate(am))
cua_so = [(Pam[i + 2] - Pam[i], i) for i in range(len(am) - 1)]
print("toan bo am:", cua_so)
print("max van xac dinh:", max(gia_tri for gia_tri, _ in cua_so))
print("k = n:", Pam[len(am)] - Pam[0])
```

```text
toan bo am: [(-7, 0), (-11, 1), (-10, 2)]
max van xac dinh: -7
k = n: -17
```

Nếu bạn định "khởi tạo `tot = 0`" thay vì `tot = cửa_sổ_đầu_tiên`, đoạn trên trả lời `0` cho một dữ liệu không có cửa sổ nào bằng `0` — và `0` **không phải** một giá trị có thể đạt tới ở đây. Đây là lớp lỗi "biến so sánh được khởi tạo bằng 0 thay vì bằng chính phần tử đầu tiên", và nó là lý do bước 10 của quy trình phải có số **âm**.

Bài tập Trung bình 2 của bài này dùng đúng hình đó, nên dừng ở đây: phần còn lại của họ P3 là **đếm** số cửa sổ đạt ngưỡng, và bạn tự làm được bằng cách thay `>` bằng `>= nguong`.

### 1.5. Họ P4 — ngăn xếp và hàng đợi: phần tử chưa giải quyết gần nhất

**Hình dạng:** "cái gì đang mở?", "cái này phải khớp với cái nào?", "lịch sử thao tác / hoàn tác", "chuỗi lồng nhau". Từ khóa: **gần nhất chưa xử lý**.

Bất biến của stack: *"đỉnh stack là mục chưa được giải quyết **gần nhất**; mọi thứ dưới nó đã chờ lâu hơn và chưa tới lượt"*. Bài 04 mục 1.2 đã dựng bất biến này cho ngoặc: `ngoac_can_bang(s)` và câu *"stack luôn chứa chuỗi ngoặc mở chưa được đóng, theo thứ tự từ ngoài vào trong"*. Ở đây cùng bộ xương đó, với một loại dữ liệu khác — bảng đóng/mở van:

```python
from collections import deque

kien = [("mo", "V1"), ("mo", "V2"), ("dong", "V2"), ("mo", "V3"), ("dong", "V1"), ("dong", "V3")]
ngan, loi = [], None
for lenh, ten in kien:
    if lenh == "mo":
        ngan.append(ten)
    elif not ngan:
        loi = ("dong khong co mo", ten)
        break
    elif ngan[-1] != ten:
        loi = ("lech", ten, ngan[-1])
        break
    else:
        ngan.pop()
print("con tren ngan:", ngan)
print("lech dau tien:", loi)

hang_doi = deque(["x1", "x2", "x3"])
print("FIFO:", [hang_doi.popleft() for _ in range(3)])
try:
    hang_doi.popleft()
except IndexError as e:
    print(type(e).__name__, ":", e)
try:
    [].pop()
except IndexError as e:
    print(type(e).__name__, ":", e)
```

```text
con tren ngan: ['V1', 'V3']
lech dau tien: ('lech', 'V1', 'V3')
FIFO: ['x1', 'x2', 'x3']
IndexError : pop from an empty deque
IndexError : pop from empty list
```

Dòng thứ hai là toàn bộ giá trị của họ này: `dong V1` **không sai vì `V1` chưa được mở**, mà vì thứ nó phải đóng là `V3` — cái đang mở **gần nhất**. Một triển khai dùng `set` thay vì stack sẽ cho `V1` là hợp lệ và bỏ sót đúng loại lỗi này.

Chọn cấu trúc theo **chiều lấy dữ liệu**, không theo tên: `list` làm stack rẻ (`append`/`pop` cuối); `pop(0)` trên list là `O(n)` vì phải dời ô — Bài 04 mục 1.3 đã đo `49 995 000` **số lần dời ô**, và `deque` tồn tại chính vì chỗ đó (mục 1.7 của Bài 06 còn nhắc các thao tác đầu/cuối của nó rẻ ở cả hai phía).

### 1.6. Họ P5 — heap và top-k: giữ k ứng viên, không giữ cả bảng

**Hình dạng:** "k tốt nhất", "k lớn nhất", và **k nhỏ hơn n rất nhiều**. Điều kiện của đề kiểu này luôn là bộ nhớ: bạn không được phép giữ cả bảng trong vùng làm việc.

Bài 03 mục 1.10 đã dựng heap, đã nói `nlargest`/`nsmallest` là `O(n log k)` so với `O(n log n)` của việc sắp cả bảng; còn Bài tập Khó 1 của chính bài đó đã đặt bất biến "heap chứa **đúng một** phần tử chưa xuất ra của mỗi trang" với độ dài lớn nhất **bằng số trang, không phải 12**. Cái mới ở đây chỉ là **phần cứng của tie-break**.

heapq là **min-heap**: nó xuất phần tử **nhỏ nhất**. Vậy muốn "k phần tử tốt nhất" thì trong heap phải là k phần tử **tệ nhất của phần đã xét**, và **phần bị đuổi phải là phần tệ nhất**. Tệ nhất theo nghĩa nào? Đó là câu hỏi làm bài này khó hơn nó trông:

```python
import heapq

UNG_CUU = [(104, "ca", 90), (7, "co", 90), (55, "mu", 90),
           (12, "ze", 90), (99, "an", 60), (3, "bo", 95)]
K = 3
CHUAN = sorted(UNG_CUU, key=lambda x: (-x[2], x[0]))[:K]

def top_k(ds, k):
    """Min-heap k phan tu. Khoa (diem, -ma_so): xau nhat nam ngay ngon heap."""
    heap = []
    for x in ds:
        item = (x[2], -x[0])
        if len(heap) < k:
            heapq.heappush(heap, (item, x))
        else:
            heapq.heappushpop(heap, (item, x))
    return sorted([ban for _, ban in heap], key=lambda x: (-x[2], x[0]))

def top_k_theo_ten(ds, k):
    heap = []
    for ma, ten, diem in ds:
        item = (diem, ten)
        if len(heap) < k:
            heapq.heappush(heap, (item, (ma, ten, diem)))
        else:
            heapq.heappushpop(heap, (item, (ma, ten, diem)))
    return sorted([ban for _, ban in heap], key=lambda x: (-x[2], x[0]))

print("chap nhat (sap ca bang):", CHUAN)
print("top_k khoa (diem, -ma_so):", top_k(UNG_CUU, K))
print("top_k khoa (diem, ten):", top_k_theo_ten(UNG_CUU, K))
print("khoa theo ten dat ra ba ten cuoi:", top_k_theo_ten(UNG_CUU, K) == CHUAN)
```

```text
chap nhat (sap ca bang): [(3, 'bo', 95), (7, 'co', 90), (12, 'ze', 90)]
top_k khoa (diem, -ma_so): [(3, 'bo', 95), (7, 'co', 90), (12, 'ze', 90)]
top_k khoa (diem, ten): [(3, 'bo', 95), (12, 'ze', 90), (55, 'mu', 90)]
khoa theo ten dat ra ba ten cuoi: False
```

Bốn ứng viên cùng 90 điểm, chỉ ba suất: `ca`(104), `co`(7), `mu`(55), `ze`(12). Đề nói "hòa điểm thì lấy `ma_so` nhỏ nhất", nên hai suất 90 điểm phải thuộc về `co` và `ze`. Bản `(diem, ten)` lại đuổi theo **thứ tự tên**: `heapq` là min-heap nên nạn nhân là phần tử ở **ngọn heap** — `heap[0]` — và `heap[0]` của bản đó là `(90, "ca")` rồi đến `(90, "co")`. Nó đuổi `ca` (đúng, `ca` có `ma_so` lớn nhất) nhưng rồi đuổi luôn cả `co` — một phần tử **phải được giữ** — và trả `mu` về lại bảng. **Nghiệm sai mà vẫn đủ ba dòng**, không exception, không cảnh báo. Cơ chế: tuple được so **từ trái sang phải** (Bài 02 Track 02 mục 1.7 đã nói rõ tính chất này), nên thành thứ hai của key quyết định ai nằm ở ngọn; muốn đúng, thành đó phải là `-ma_so` để "xấu nhất" nổi lên ngọn.

Bài học đóng gói thành một quy tắc: **khoa heap phải là một thứ tự toàn phần, và chiều của nó phải trùng với chiều "xấu nhất"**. Muốn lấy lớn nhất với min-heap: đảo chiều bằng số học (`-diem`, `-ma_so`), không bằng cách đổi sang một trường khác.

Ba biên còn lại, đo hết:

```python
import heapq

UNG_CUU = [(104, "ca", 90), (7, "co", 90), (55, "mu", 90),
           (12, "ze", 90), (99, "an", 60), (3, "bo", 95)]

def top_k(ds, k):
    heap = []
    for x in ds:
        item = (x[2], -x[0])
        if len(heap) < k:
            heapq.heappush(heap, (item, x))
        else:
            heapq.heappushpop(heap, (item, x))
    return sorted([ban for _, ban in heap], key=lambda x: (-x[2], x[0]))

CHUAN = top_k(UNG_CUU, 3)
print("k = n:", len(top_k(UNG_CUU, len(UNG_CUU))))
print("k > n:", len(top_k(UNG_CUU, 99)))
print("danh sach rong:", top_k([], 3))
print("dao thu tu input:", top_k(list(reversed(UNG_CUU)), 3))
print("quay vong input:", top_k(UNG_CUU[2:] + UNG_CUU[:2], 3))
print("moi ban deu duoc bon nhu CHUAN:",
      CHUAN == top_k(list(reversed(UNG_CUU)), 3) == top_k(UNG_CUU[2:] + UNG_CUU[:2], 3))
```

```text
k = n: 6
k > n: 6
danh sach rong: []
dao thu tu input: [(3, 'bo', 95), (7, 'co', 90), (12, 'ze', 90)]
quay vong input: [(3, 'bo', 95), (7, 'co', 90), (12, 'ze', 90)]
moi ban deu duoc bon nhu CHUAN: True
```

Kết quả cuối cùng không phụ thuộc thứ tự **dữ liệu vào**, vì tiêu chí phụ (`ma_so`) là một **trường của bản ghi**, không phải vị trí của nó trong list. Đây là điều kiện đủ để bạn được quyền nói "output xác định".

Và không được phép dùng "sắp cả bảng rồi cắt" khi đề nói **bộ nhớ chặn ở k**: kích thước heap ở mọi thời điểm là `min(k, đã xét)`, tức `O(k)`; sắp cả bảng cần `O(n)` chỉ mục và trả `O(n log n)` thời gian (Bài 03 mục 1.10, và Bài 01 mục 1.9 nhắc rằng thời gian và **bộ nhớ** là hai trục riêng).

### 1.7. Họ P6 — cây và đồ thị: duyệt, `visited`, và số cạnh nhỏ nhất

**Hình dạng:** "đi từ A tới B được không?", "mấy bước?", "có bao nhiêu nhóm rời nhau", "cấu trúc phân cấp".

Toàn bộ họ này đã ở Bài 04: mục 1.5 cho cây (`Node`, `chen`, `duy_et_trung_tieu`, `do_sau`), mục 1.6 cho đồ thị (`HINH` biểu diễn bằng dict kề, `bfs(hinh, bat_dau)`, `da_ghe`), và hai bất biến đã được đo chứ không hứa: *"BFS theo 'lớp'. Đích tìm thấy lần đầu tiên trong BFS là đích xa nhất `O(số cạnh)` ngắn nhất — DFS không có bảo đảm đó"*, và *"`visited` là phần của thuật toán, không phải tối ưu"* (thiếu `visited`: 999 bước rồi `RecursionError`).

Việc của bài này là dùng lại **có ý thức**, với ba câu phải trả lời được trước khi viết:

```python
from collections import deque

HINH = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A"], "D": ["B", "E"], "E": ["D"],
        "X": ["Y"], "Y": ["X"], "Z": []}

def so_buoc(hinh, guon, den):
    if guon == den:
        return 0
    hang_doi = deque([(guon, 0)])
    da_xem = {guon}
    while hang_doi:
        nu, vong = hang_doi.popleft()
        for ke in hinh[nu]:
            if ke in da_xem:
                continue
            if ke == den:
                return vong + 1
            da_xem.add(ke)
            hang_doi.append((ke, vong + 1))
    return -1

def dem_nhom(hinh):
    da_xem = set()
    so, kich_thuoc = 0, []
    for dinh in hinh:
        if dinh in da_xem:
            continue
        so += 1
        hang_doi = deque([dinh])
        da_xem.add(dinh)
        luu = 0
        while hang_doi:
            u = hang_doi.popleft()
            luu += 1
            for ke in hinh[u]:
                if ke not in da_xem:
                    da_xem.add(ke)
                    hang_doi.append(ke)
        kich_thuoc.append(luu)
    return so, sorted(kich_thuoc)

print("A->E:", so_buoc(HINH, "A", "E"))
print("A->Z:", so_buoc(HINH, "A", "Z"))
print("X->X:", so_buoc(HINH, "X", "X"))
print("E->A:", so_buoc(HINH, "E", "A"))
print("nhom roi nhau:", dem_nhom(HINH))
dinh = len(HINH)
canh = sum(len(ke) for ke in HINH.values()) // 2
print("V =", dinh, "| E =", canh, "| V + E =", dinh + canh)
```

```text
A->E: 3
A->Z: -1
X->X: 0
E->A: 3
nhom roi nhau: (3, [1, 2, 5])
V = 8 | E = 5 | V + E = 13
```

Bốn nhận xét, mỗi nhận xét là một lỗi bị điểm trong phỏng vấn:

1. **`guon == den` phải được xử lý trước vòng lặp** — không có nó, "đi từ A tới A" trả lời `-1` (không tới được chính mình), một câu vô nghĩa.
2. **Đồ thị có thể không liên thông.** `A->Z` không có đường; đó là lý do cần một **sentinel** (`-1`, `None`, hay `"khong co"`) được khai báo trong hợp đồng output ngay từ bước 2 của quy trình, chứ không phải một list rỗng dễ nhầm với "có đường nhưng độ dài 0".
3. **`da_xem` phải là `set`**, vì tra `in` cần `O(1)` trung bình; dùng `list` biến mỗi bước duyệt thành `O(k)` — chính là điều Bài 04 đã nói ở Lỗi thường gặp số 5 của bài đó.
4. **Chi phí là `O(V + E)`**, và suy ra tại chỗ chứ không cần ai tuyên bố: mỗi đỉnh vào `da_xem` **đúng một lần** (`V` lượt việc), và mỗi cạnh được nhìn **hai lần** — một từ mỗi đầu (`2E` lượt nhìn). `13` ở dòng cuối không phải thời gian, mà là `V + E` — số lượng công việc của vòng lặp, và đó là kiểu bằng chứng bài này chấp nhận (Bài 01 mục 1.2: "chọn một đơn vị chi phí rồi đếm thật").

Bài này không nhận một lời giải nói "đường đi ngắn nhất" mà không nói rõ **ngắn nhất theo cái gì**: theo số cạnh thì BFS ở trên là đủ, theo trọng số thì là một mệnh đề khác và cần một công cụ chưa có trong chương trình. Nói lẫn hai mệnh đề là lỗi ý niệm, không phải lỗi code.

### 1.8. Lớp phủ: DP và tham lam — không phải một họ mới

Hai cái tên này hay bị đòi thêm vào danh sách "pattern phỏng vấn". Ở đây chúng **không phải** họ thứ bảy, và bài này chỉ dùng chúng như hai công cụ đã có:

**DP = Bài 02, nguyên xi.** state → transition → base, top-down với memo (mục 1.8–1.10) hoặc bottom-up (mục 1.11). Câu hỏi định hình của mục 1.10 vẫn là câu hỏi duy nhất bạn cần: *"state là gì? transition là gì? base ở đâu?"*. Trong bài này, DP xuất hiện **một lần duy nhất**, ở bài Khó 3, và không có ví dụ DP mới nào trong lý thuyết — nếu bạn thấy một đề "có vẻ cần DP" ở mười bài còn lại, thì nó không thuộc DP.

**Tham lam = lập luận, không phải kỹ thuật.** Bài 02 Bài tập Trung bình 3 đã đưa cặp tham lam/DP đối đầu nhau (`tham_lam(menh_gia, muc)` với `[1, 3, 4]`, `muc = 6`: máy soạn bài trả 3, DP trả 2), và gợi ý của bài đó đặt đúng câu hỏi: *"một phát biểu đúng thường có dạng 'mọi trường hợp' hoặc 'tồn tại một bộ phản ví dụ'"*. Phỏng vấn hỏi bạn đúng câu đó: **nếu** bạn chọn tham lam, hãy chứng minh nó an toàn, **hoặc** đưa một bộ phản ví dụ cụ thể.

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

print("menh gia [1,5,8], muc 10:", tham_lam([1, 5, 8], 10), dp_it_nhat([1, 5, 8], 10))
print("menh gia [1,5,8], muc 16:", tham_lam([1, 5, 8], 16), dp_it_nhat([1, 5, 8], 16))
print("menh gia [2,4], muc 7:", tham_lam([2, 4], 7), dp_it_nhat([2, 4], 7))
print("base case, muc 0:", dp_it_nhat([1, 5, 8], 0))
```

```text
menh gia [1,5,8], muc 10: 3 2
menh gia [1,5,8], muc 16: 2 2
menh gia [2,4], muc 7: None None
base case, muc 0: 0
```

`[1, 5, 8]` với `muc = 10`: tham lam lấy 8 trước rồi phải vá bằng hai đồng 1 — **3**; bottom-up tìm ra `5 + 5` — **2**. Một bộ số là đủ để phản ví dụ "lấy lớn nhất trước luôn tối ưu". Và `muc = 16` là ví dụ cho thấy **phản ví dụ không chứng minh thuật toán luôn sai**: cùng mệnh giá, cùng thuật toán, lần này hai bên khớp nhau. Kết luận đúng ở đây là gì và không là gì — đó là câu hỏi của bài Khó 3.

### 1.9. Hợp đồng output: ba cách đóng dấu "xác định"

Một đề bài chỉ **chưa đóng** khi bạn chưa chọn một trong ba kiểu sau. Cả ba đều hợp lệ; điều duy nhất không hợp lệ là **không nói gì** và để mặc người đọc đoán.

| Kiểu | Phát biểu | Ví dụ trong bài này |
|---|---|---|
| **Duyệt được** | "mọi kết quả thỏa bất biến X đều chấp nhận" | `E4`: một cặp nghiệm bất kỳ |
| **Đơn nhất** | dữ liệu tự nó chỉ có một đáp án, không cần quy tắc phụ nào | `M1`: số cặp; flagship của Bài: số cửa sổ đạt ngưỡng |
| **Chuẩn hóa** | nhiều đáp án, nhưng thứ tự phải theo một quy tắc viết ra được | `H1`: điểm giảm dần rồi `ma_so` tăng dần; `M2`: tổng lớn nhất **kèm** vị trí bắt đầu sớm nhất |

Hai hàng cuối khác nhau đúng một chỗ: hàng **Đơn nhất** không có lựa chọn nào để chuẩn hóa (đếm ra một con số là xong), còn hàng **Chuẩn hóa** có nhiều kết quả đúng như nhau về phần giá trị — `M2` là ví dụ điển hình, vì tổng lớn nhất thường xuất hiện ở vài vị trí và "lấy vị trí sớm nhất" là **quy tắc do đề chọn**, không phải sự thật tự nhiên.

Kiểu "duyệt được" tiết kiệm thời gian viết đề nhưng **đẩy** phần khó vào lúc kiểm tra; kiểu "chuẩn hóa" là thứ phỏng vấn thực tế hay hỏi ("in ra theo thứ tự nào?"). Quy tắc của bài này: **khai báo kiểu nào ngay ở bước 2 của quy trình**, và nếu là chuẩn hóa thì viết cả tiêu chí phụ.

Hai nguồn bẫy xác định trong Python, cả hai đã có chỗ dạy:

```python
from collections import Counter

d = {"b": 1, "a": 2}
print("dict duyet theo thu tu chen:", list(d))
print("muon theo khoa thi:", sorted(d))

ban_ghi = [("x", 2), ("y", 2), ("z", 1)]
dao = list(reversed(ban_ghi))
print("mot key, thu tu goc:", sorted(ban_ghi, key=lambda b: -b[1]))
print("mot key, thu tu dao:", sorted(dao, key=lambda b: -b[1]))
print("hai key, thu tu goc:", sorted(ban_ghi, key=lambda b: (-b[1], b[0])))
print("hai key, thu tu dao:", sorted(dao, key=lambda b: (-b[1], b[0])))
print("tieuchi phu lam ket qua doc lap input:",
      sorted(ban_ghi, key=lambda b: (-b[1], b[0])) == sorted(dao, key=lambda b: (-b[1], b[0])))
```

```text
dict duyet theo thu tu chen: ['b', 'a']
muon theo khoa thi: ['a', 'b']
mot key, thu tu goc: [('x', 2), ('y', 2), ('z', 1)]
mot key, thu tu dao: [('y', 2), ('x', 2), ('z', 1)]
hai key, thu tu goc: [('x', 2), ('y', 2), ('z', 1)]
hai key, thu tu dao: [('x', 2), ('y', 2), ('z', 1)]
tieuchi phu lam ket qua doc lap input: True
```

Ba hệ quả phải thuộc:

- **`dict`/`set` có thứ tự duyệt của riêng chúng, và đó không phải thứ tự kết quả.** Với `dict` đó là thứ tự chèn (Bài 04 mục 1.7 đã nói); với `set` thì không có bảo đảm nào để dựa vào. Muốn một thứ tự: **sắp xếp tường minh**.
- **`sorted` là ổn định** (Bài 03 mục 1.7: "hai bản ghi cùng key giữ nguyên thứ tự tương đối"). Ổn định **không** nghĩa là "không phụ thuộc input" — nó nghĩa là phụ thuộc **một cách dễ thấy**: hai dòng trên chứng kiến cùng dữ liệu, hai thứ tự input khác nhau, ra hai kết quả khác nhau.
- **Kết quả "đơn nhất" cần một key là thứ tự toàn phần.** Thêm một trường không trùng lặp (id, tên, rồi mới tới vị trí) vào key là cách duy nhất biến "một trong các đáp án đúng" thành "đáp án". Đúng cái `(-diem, ma)` mà Bài 03 mục 1.7 đã dùng để `reverse=True` không phá tie-break.

`Counter.most_common(2)` hòa điểm thì theo thứ tự gặp trước (Bài 09 Track 02 mục 1.7 đã nói, và đã khuyên "hãy tự thêm tiêu chí phụ") — nên nó **không** phải công cụ in kết quả cuối cùng nếu đề đòi thứ tự chuẩn.

### 1.10. Bằng chứng độ phức tạp: đếm thao tác, không đo giây

Bài 10 dạy đo một chương trình đang chạy. Ở bước 8 của quy trình, chương trình **chưa chạy** — thậm chí chưa tồn tại. Loại bằng chứng duy nhất còn lại là cấu trúc lặp và giá thật của cấu trúc dữ liệu, và mọi thứ bạn cần đều đã có:

| Muốn kết luận | Dùng gì | Đã học ở |
|---|---|---|
| Vòng lồng → nhân, nối tiếp → cộng | đếm thao tác theo `n` | Bài 01 mục 1.6 |
| `x in tap`, `d[k]` là `O(1)` **trung bình** | giả định hàm băm tốt | Bài 01 mục 1.7, Bài 04 mục 1.7 |
| `sorted(key=...)` là `O(n log n)`, key gọi một lần mỗi phần tử | trộn, và chi phí `O(n)` bộ nhớ phụ | Bài 03 mục 1.6, 1.8 |
| `nlargest(k)` là `O(n log k)` | heap, so với `O(n log n)` sắp cả bảng | Bài 03 mục 1.10 |
| `bisect` là `O(log n)`, `insort` là `O(n)` | điểm chèn vs dời phần tử | Bài 03 mục 1.4 |
| BFS/DFS là `O(V + E)` | mỗi đỉnh một lần, mỗi cạnh hai chiều nhìn | suy ra từ bất biến P6 ở mục 1.7 |

```python
n = 6
vet_can = 0
for i in range(n):
    for j in range(i + 1, n):
        vet_can += 1
print("so lan so sanh thuc te:", vet_can)
print("cong thuc n(n-1)/2:", n * (n - 1) // 2)
```

```text
so lan so sanh thuc te: 15
cong thuc n(n-1)/2: 15
```

Ba câu cấm nói, lấy nguyên tắc từ Bài 10 và Bài 01:

- **Không giây.** "Bản này chạy 0,02 s" không chứng minh được gì về bậc (Bài 01: *"thời gian đo được không dùng để kết luận bậc"*).
- **Không ngưỡng.** "Phải dưới 100 ms" là loại phát biểu Bài 01 mục 1.11 đã khuyên đừng viết ("đừng đặt ngưỡng cố định kiểu 'phải dưới 50 ms'"), và Bài 10 có câu tương ứng cho byte.
- **Không `O(1)` tuyệt đối.** Bảng băm là `O(1)` *trung bình*; nói ít hơn thế là nói sai, dù kết luận cuối cùng vẫn đúng.

Điều phải nói cho đủ mỗi lần: **thời gian theo những biến nào** (`n`, `k`, `V`, `E`), **bộ nhớ phụ** là bao nhiêu (`O(1)` hay `O(k)` hay `O(n)`), và **giả định** nào đứng sau (`dữ liệu đã sắp`, `khóa hashable`, `k ≤ n`). Bộ nhớ phụ là trục bị quên nhiều nhất: Bài 01 mục 1.9 đã tách đôi hai trục, và Bài 05 mục 1.4 đã cho thấy `list(...)` phá ngay một pipeline `O(1)` bộ nhớ như thế nào.

### 1.11. Bảng nhận dạng: hình dạng đề → cấu trúc

| Đề có dạng | Họ | Cấu trúc / công cụ | Bất biến phải viết |
|---|---|---|---|
| đếm / đã thấy / tra theo khóa | P1 | `dict`, `set`, `Counter` | khóa đã gặp ⟺ đã xử lý |
| dữ liệu **đã sắp**, hỏi cặp/ngưỡng | P2 | hai con trỏ, `bisect` | nghiệm còn trong `[trái, phải]` |
| đoạn **liền kề** cỡ cố định / tổng một khoảng | P3 | cửa sổ, `accumulate` | cửa sổ = đúng `k` phần tử cuối |
| cái gì đang mở / khớp với cái gần nhất | P4 | `list` stack, `deque` | đỉnh = mục chưa giải quyết gần nhất |
| **k tốt nhất**, k ≪ n, bộ nhớ chặn | P5 | heap cỡ `k`, `nlargest` | heap ≤ k; phần bị đuổi không thuộc nghiệm |
| tới được không / mấy bước / bao nhiêu nhóm | P6 | `deque` + `set` đã xem | mỗi đỉnh vào `da_xem` đúng một lần |
| "ít nhất"/"nhiều nhất" + nghiệm chồng lên nhau | lớp phủ | DP của Bài 02 | state/transition/base, không phải họ mới |

Ba câu hỏi tách người làm bài bằng **giai đoạn** khỏi người làm bài bằng **học thuộc**: (i) "cái gì được tính lại?" — chỉ vào dòng cụ thể; (ii) "điều gì luôn đúng trước mỗi vòng lặp?" — một câu tiếng Việt; (iii) "nếu dữ liệu gấp 100 lần, cái nào đổi trước?" — thời gian hay bộ nhớ.

### 1.12. Cái bài này cố ý không dạy

Không phải vì chúng khó, mà vì chúng **chưa có nền** trong corpus. Mỗi cái một lý do, để bạn biết mình đang đứng ngoài phạm vi chứ không phải đang bỏ sót:

| Không dạy | Lý do nền tảng |
|---|---|
| quay lui (backtracking) | chưa bài nào dạy cây lời ứng viên có cắt tỉa; cần trước hết là đệ quy có kiểm soát của Bài 02 |
| gộp khoảng / sweep line | cần một họ bài riêng; không đủ chỗ trong sáu họ ở đây |
| trie, binary trie | Bài 04 không dạy cây có khóa theo ký tự |
| bitmask | chưa có vị trí nào dạy biểu diễn tập bằng số nguyên |
| union-find | Bài 04 mục 1.6 đếm thành phần liên thông bằng BFS; cấu trúc liên thông tăng dần là một bài khác |
| monotonic stack **như một họ** | P4 dạy bất biến "đỉnh là cái chưa giải quyết gần nhất"; các mẹo giảm đơn điệu là một tầng bài riêng |
| Dijkstra, Bellman-Ford, luồng | cạnh có trọng số — nằm ngoài "ngắn nhất theo số cạnh" của P6 |
| DP trên cây / DP hai chiều có trạng thái phức tạp | Bài 02 dừng ở state một chiều; đây là bước nhảy cần bài riêng |

Cột "Không dạy" cũng là một câu trả lời phỏng vấn hợp lệ: *"em sẽ cần cấu trúc X, nhưng nó nằm ngoài phạm vi em đã học có chủ đích; với ràng buộc đã cho thì BFS là đủ"*. Nói được giới hạn của mình chính là bước 2 của quy trình ở mục 1.1.
