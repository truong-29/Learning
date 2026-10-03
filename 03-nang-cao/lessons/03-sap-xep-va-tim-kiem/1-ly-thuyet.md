# Bài 03 — Kiến thức cơ bản

> Track: Nâng cao (Advanced) · Bài 03

## 📖 1. Kiến thức cơ bản

### 1.1. Hai việc khác nhau, và cái sau mua cho cái trước

Tìm trong một danh sách **chưa sắp** thì chỉ có một cách: nhìn từng phần tử. Sắp xếp là cách bạn **trả tiền một lần** để những lần tìm sau rẻ hơn. Cả bài này xoay quanh giao dịch đó:

| Bạn làm gì nhiều | Trả giá ở đâu | Kết quả |
|---|---|---|
| một lần duy nhất, rồi quên | đừng sắp gì cả | tìm tuyến tính, `O(n)` |
| tìm rất nhiều lần trên cùng dữ liệu | một lần `sorted` + một cột khóa | mỗi lần tìm `O(log n)` |
| chỉ cần top-3 của một tỉ dòng | sắp cả bảng là sai | heap hoặc một vòng giữ vùng chặn, `O(n)` |

Đã đo trên máy soạn bài, `n = 1 000 000`: tìm giá trị **đầu** bằng tuyến tính tốn **1** phép so sánh, tìm giá trị **cuối** tốn **1 000 000**, còn tìm nhị phân luôn **20** phép.

### 1.2. Tìm tuyến tính: trung thực về chi phí

```python
def tim_tuyen_tinh(ds, x):
    for i, gia_tri in enumerate(ds):
        if gia_tri == x:
            return i
    return -1


diem = [88, 48, 87, 94, 30, 48, 84, 78, 16, 52]
print(tim_tuyen_tinh(diem, 94), tim_tuyen_tinh(diem, 99))   # 3 -1
```

Không có gì phải xấu hổ về hàm này: nó là lựa chọn **đúng** khi dữ liệu chưa sắp, khi bạn chỉ được duyệt **một lượt** (iterator/generator của Bài 07 Track 02 — không có `ds[i]` để nhảy), hoặc khi tìm một lần. Chi phí của nó phụ thuộc **x nằm ở đâu**, nên nói "tuyến tính" thì phải nói là trung bình hay xấu nhất: xấu nhất `n`, trung bình `n/2` nếu mọi vị trí đều khả năng như nhau.

### 1.3. Tìm nhị phân, và tiên đề của nó

```python
def ti_moi_nhi_phan(cot_khoa, x):
    """Tien de: cot_khoa PHAI tang dan. Tra ve chi so, hoac -1."""
    trai, phai = 0, len(cot_khoa)
    while trai < phai:
        giua = (trai + phai) // 2
        if cot_khoa[giua] < x:
            trai = giua + 1
        else:
            phai = giua
    return trai if trai < len(cot_khoa) and cot_khoa[trai] == x else -1


da_sap = [16, 30, 48, 48, 52, 78, 84, 87, 88, 94]
print([ti_moi_nhi_phan(da_sap, x) for x in (16, 84, 94, 50)])   # [0, 6, 9, -1]
```

**Bất biến** (cái luôn đúng trước mỗi vòng lặp): *"nếu `x` có trong `cot_khoa`, vị trí của nó nằm trong nửa đoạn `[trái, phải)`"*. Vì vậy:

- `trái < phải` là điều kiện đúng: đoạn còn rỗng thì hết việc;
- `trái = giua + 1` và `phai = giua` là hai dòng **cắt bỏ phần đã loại**; viết `phai = giua - 1` là có thể bỏ sót, viết `trái = giua` là lặp vô hạn;
- mỗi vòng giảm kích thước đoạn đi **một nửa**, nên số vòng là `⌈log2 n⌉` — đúng 20 cho một triệu phần tử (đo ở mục 1.1, và khớp `math.ceil(math.log2(1_000_000)) = 20`).

Tiên đề "đã sắp" không phải lời khuyên, nó là **điều kiện tiền quyết**. Cùng dữ liệu nhưng chưa sắp (đo thật):

```text
cột chưa sắp: [88, 48, 87, 94, 30, 48, 84, 78, 16, 52]
  diem  88: nhi phan= -1 | chi so that=0
  diem  48: nhi phan= -1 | chi so that=1
  diem  94: nhi phan= -1 | chi so that=3
```

Không có exception nào. Hàm chỉ **trả `-1` cho dữ liệu có thật** — và `-1` là một câu trả lời trông hoàn toàn hợp lệ.

### 1.4. `bisect`: mô-đun chuẩn làm đúng việc đó, nhưng trả lời một câu khác

```python
from bisect import bisect_left, bisect_right

lap = [1, 2, 2, 2, 2, 5, 8]
for x in (1, 2, 3, 5, 9):
    print(x, bisect_left(lap, x), bisect_right(lap, x), bisect_right(lap, x) - bisect_left(lap, x))
```

```text
1 0 1 1
2 1 5 4
3 5 5 0
5 5 6 1
9 7 7 0
```

Tài liệu mô tả `bisect_left`: *"Locate the insertion point for x in a to maintain sorted order."* — nghĩa là nó trả về **nơi chèn**, không phải "có hay không". Ba hệ quả thực dụng, đều thấy ở bảng trên:

- `x` có thật khi `vi_tri < len(a)` **và** `a[vi_tri] == x` (hàng `x = 3`: vị trí 5 nhưng `a[5] = 5`);
- `bisect_right − bisect_left` = **số lần xuất hiện** (hàng `x = 2`: bốn lần) mà không cần duyệt;
- với dữ liệu có trùng, chọn `left` hay `right` quyết định bạn đang đứng ở **đầu** hay **cuối** cụm trùng — thứ mà bài "tìm hạng" ở ví dụ tổng hợp sẽ dùng.

Còn `insort`: tài liệu nói rõ *"`insort()` functions are O(n) because the logarithmic search step is dominated by the linear time insertion step."* — tìm thì `O(log n)`, nhưng **chèn vào list** phải dời phần tử.

Một chi tiết hay bị nói nhầm (kể cả trong tài liệu nội bộ): **`bisect` có tham số `key`**, chữ ký 3.11 là `bisect_left(a, x, lo=0, hi=len(a), *, key=None)`, thêm từ Python 3.10. Nhưng tài liệu cũng ghi thẳng *"the key function is not applied to the `x` value"* — `key` chỉ chạy trên **phần tử của `a`**, còn `x` phải được đưa vào **đã ở cùng miền**. Đã đo trên cột giảm dần `[94, 88, 87, 84, 78, 52, 48, 48, 30, 16]`: `bisect_left(diem, -84, key=lambda g: -g)` cho **3** (đúng vị trí của 84), còn `bisect_left(diem, 84, key=lambda g: -g)` cho **10** — không lỗi, chỉ sai. Ví dụ đầy đủ ở Lỗi thường gặp số 8.

### 1.5. Vì sao vẫn nên tự viết một lần, rồi dùng `bisect`

Viết tay để sở hữu **bất biến** ở mục 1.3; đó là thứ không module nào viết hộ bạn được trong đầu. Nhưng code chạy thật nên dùng `bisect_left`/`bisect_right`: nó đã được kiểm tra về biên, nó là chuẩn mà đồng nghiệp đọc là hiểu, và nó giữ semantics "điểm chèn" thống nhất trong cả nhóm. Quy tắc: **thuật toán tự viết để học, thư viện chuẩn để ship**.

### 1.6. Sắp xếp: ba điều phải biết trước khi tin vào `sorted`

```python
ds = [3, 1, 2]
print(ds.sort(), ds)              # None [1, 2, 3]
print(sorted([3, 1, 2]))          # [1, 2, 3]
```

- `list.sort()` **đổi tại chỗ và trả `None`**; `sorted()` trả list mới và giữ nguyên bản gốc. Quên chỗ này là nguồn của lỗi `AttributeError: 'NoneType' object has no attribute ...` khi bạn viết `ds = ds.sort()`.
- `key` được gọi **đúng một lần cho mỗi phần tử** (HOW TO của tài liệu nói rõ), nên `sorted(ds, key=ham_nang)` rẻ hơn nhiều so với việc gọi lại hàm đó trong mỗi phép so sánh.
- **"Sorts are guaranteed to be stable"** — tài liệu HOW TO viết nguyên văn như vậy: hai bản ghi cùng key giữ nguyên thứ tự tương đối. Mục 1.7 sẽ chứng minh bằng dữ liệu, không bằng lời.
- Và `sorted` không sắp được những thứ **không so sánh được**: `sorted([(1, "a"), ("b", 2)])` raise `TypeError: '<' not supported between instances of 'str' and 'int'` (đã đo). Thông báo nói về `str`/`int` chứ không nói "phần tử thứ hai" — đọc nó là phải tự lần ra vị trí.

### 1.7. Ổn định: bằng chứng thay vì lời hứa

Bảng học viên `(mã, điểm)`, sắp theo **điểm giảm dần**, hòa điểm thì giữ thứ tự xuất hiện:

```python
HOC_VIEN = [("A", 88), ("B", 48), ("C", 87), ("D", 94), ("E", 30),
            ("F", 48), ("G", 84), ("H", 78), ("I", 16), ("J", 52)]

mot_key = sorted(HOC_VIEN, key=lambda hv: hv[1], reverse=True)
hai_lan = sorted(sorted(HOC_VIEN, key=lambda hv: hv[0]), key=lambda hv: hv[1], reverse=True)
print([hv[0] for hv in mot_key[:8]])
print(hai_lan[:8] == mot_key[:8])
```

```text
['D', 'A', 'C', 'G', 'H', 'J', 'B', 'F']
True
```

Hai điều đáng để ý:

- `B` (48) đứng trước `F` (48) ở **cả hai** cách: đó chính là "ổn định" — cùng key thì giữ thứ tự cũ. Cách hai-lần-sắp đạt được tie-break theo mã **nhờ** tính ổn định, không nhờ may mắn;
- `reverse=True` **đảo thứ tự của key**, không đảo các phần tử hòa nhau. Muốn "điểm giảm dần, mã tăng dần" bằng một lần gọi, vẫn phải dùng key tuple `(-diem, ma)` như ví dụ tổng hợp.

### 1.8. Ba thuật toán tay, mỗi cái một lý do tồn tại

Mỗi thuật toán dưới đây có **một invariant** và một **phạm vi dùng** — đó là lý do chúng tồn tại, không phải vì giáo trình bảo học.

```python
def chen(ds):
    """Invariant: a[:i] luôn đã sắp. Cắm a[i] vào đúng chỗ."""
    a = ds[:]
    so_sanh = 0
    for i in range(1, len(a)):
        giua = a[i]
        j = i - 1
        while j >= 0:
            so_sanh += 1
            if a[j] <= giua:
                break
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = giua
    return a, so_sanh


def chon(ds):
    """Invariant: a[:i] đã sắp VÀ mọi phần tử ở đó <= mọi phần tử phía sau."""
    a = ds[:]
    for i in range(len(a) - 1):
        nho_nhat = i
        for j in range(i + 1, len(a)):
            if a[j] < a[nho_nhat]:
                nho_nhat = j
        if nho_nhat != i:
            a[i], a[nho_nhat] = a[nho_nhat], a[i]
    return a


def tron(ds):
    """Invariant: hai nửa đã sắp, và gộp bằng cách lấy phần tử nhỏ nhất còn lại."""
    if len(ds) <= 1:
        return ds
    nua = len(ds) // 2
    trai, phai = tron(ds[:nua]), tron(ds[nua:])
    ket, i, j = [], 0, 0
    while i < len(trai) and j < len(phai):
        if trai[i] <= phai[j]:
            ket.append(trai[i]); i += 1
        else:
            ket.append(phai[j]); j += 1
    return ket + trai[i:] + phai[j:]


voi = [8, 3, 5, 1, 7, 2, 6, 4]
print(chen(voi)[0] == sorted(voi), chon(voi) == sorted(voi), tron(voi) == sorted(voi))   # True True True
```

Đo chi phí thật của `chen` (số phép so sánh):

| Dữ liệu `n = 1 000` | `chen` so sánh | `n(n−1)/2` |
|---|---:|---:|
| đã sắp, chỉ đổi hai phần tử cuối | **1 000** | 499 500 |
| sắp ngược hoàn toàn | **499 500** | 499 500 |

- **chen (insertion sort)**: `O(n²)` xấu nhất nhưng **`O(n)` khi dữ liệu gần có trật tự** — đúng tình huống bảng điểm được cập nhật từng dòng. Nó cũng là lý do timsort (thứ Python dùng) nhanh: HOW TO nói *"it can take advantage of any ordering already present in a dataset"*.
- **chon (selection sort)**: luôn `~n²/2` so sánh, nhưng **số lần đổi chỗ ≤ n−1** — có giá trị khi đổi chỗ đắt hơn so sánh nhiều (file, thiết bị ghi chậm). Không phải thuật toán "để dạy"; là thuật toán của một **mô hình chi phí khác**.
- **trộn (merge sort)**: `O(n log n)` **đảm bảo cả ở trường hợp xấu nhất**, ổn định, và là kiểu duy nhất trong ba cái mở được sang dữ liệu **lớn hơn RAM** (chia nhỏ, sắp từng mảnh, gộp). Cái giá: bộ nhớ phụ `O(n)`.

Cả ba đều trả `True` khi so với `sorted(...)` — và đó là loại test bạn phải viết trước khi tin một thuật toán tự viết.

### 1.9. Test một thuật toán sắp xếp bằng invariant, không bằng ví dụ đẹp

Ba bất biến của mọi hàm sắp đúng, trên một **họ** dữ liệu sinh tự chọn:

1. kết quả **đã sắp** (`all(ket[i] <= ket[i+1] ...)`);
2. kết quả **cùng đa tập phần tử** với đầu vào: `sorted(ket) == sorted(ds)`, kèm `len(ket) == len(ds)`. (Viết `sorted(ket) == sorted(ket)` thì luôn đúng với mọi output, kể cả output sai — một phép kiểm như thế không kiểm gì.) Đã đo: `chen([8, 3, 5, 1, 7, 2, 6, 4])` cho `[1, 2, 3, 4, 5, 6, 7, 8]` → `sorted(ket) == sorted(ds)` là `True`; đổi một phần tử thành `99`, hoặc bỏ sót một phần tử, hoặc thêm một phần tử trùng → cùng trả `False`.
3. với dữ liệu có trùng và có key, **thứ tự tương đối của các phần tử bằng nhau** được giữ (tính ổn định).

Sinh dữ liệu biên theo cách này sẽ bắt được lỗi mà dữ liệu "đẹp" không bao giờ bắt: rỗng, một phần tử, hai phần tử bằng nhau, đã sắp sẵn, sắp ngược, toàn bộ giống nhau.

### 1.10. Heap: lấy top-k mà không sắp cả bảng

Heap là một **list** được dùng như cây nhị phân. Tài liệu định nghĩa bất biến bằng một dòng: *"Heaps are arrays for which `a[k] <= a[2*k+1]` and `a[k] <= a[2*k+2]` for all k, counting elements from 0."* Nghĩa là `heap[0]` luôn là phần tử nhỏ nhất — còn phần tử lớn thì **không** có gì đảm bảo thứ tự giữa chúng.

```python
import heapq

diem = [88, 48, 87, 94, 30, 48, 84, 78, 16, 52]
heap = []
for x in diem:
    heapq.heappush(heap, x)
print([heapq.heappop(heap) for _ in range(3)])       # [16, 30, 48]
print(heapq.nsmallest(3, diem), heapq.nlargest(3, diem))   # [16, 30, 48] [94, 88, 87]
```

- `heapify` đổi một list thành heap **trong thời gian tuyến tính** (tài liệu: *"in-place, in linear time"*); `heappush`/`heappop` chỉ đi dọc đường từ lá lên gốc, nên `O(log n)` vì **chiều cao cây là `log n`** — đây là suy luận từ cấu trúc, không phải con số đo được.
- `nlargest`/`nsmallest` tồn tại đúng để bạn **không** viết `sorted(diem)[:3]`; với `k` nhỏ và `n` khổng lồ, đó là difference giữa `O(n log k)` và `O(n log n)`.
- Muốn "phổ biến nhất" thì không có heap sẵn: `Counter(diem).most_common(3)` (Bài 09 Track 02) mới là công cụ.

### 1.11. Khi nào vẫn phải dùng `sorted()` trong production

Ba tình huống mà bạn **nên** sắp cả bảng, dù nó "không tối ưu":

- bạn cần **toàn bộ thứ tự** chứ không chỉ top-k;
- `n` đủ nhỏ để `O(n log n)` không là gì, và một dòng `sorted(..., key=...)` dễ đọc hơn mọi cấu trúc phụ;
- bạn cần **đọc lại nhiều lần** và thứ tự là một phần của định dạng (file xuất báo cáo, ảnh chụp bảng xếp hạng) — lúc đó bảng đã sắp *là* dữ liệu.

"Tối ưu" sai chỗ còn đắt hơn chậm: nó tạo ra code mà chỉ người viết hiểu. Hãy chọn theo **hình dạng truy vấn** (mục 1.1), không chọn theo cảm giác ngầu.

### 1.12. Bảng quyết định

| Việc của bạn | Dùng | Vì sao |
|---|---|---|
| tìm một lần trong dữ liệu chưa sắp | duyệt tuyến tính / `in` | không đủ số lần để hoàn vốn sắp |
| tìm nhiều lần, dữ liệu đứng yên | một lần `sorted` + `bisect_left` | `O(log n)` mỗi lần tìm, có sẵn trong chuẩn |
| cần số lần xuất hiện của một giá trị | `bisect_right − bisect_left` | hai phép `O(log n)`, không duyệt |
| chèn liên tục vào danh sách đã sắp | `insort`, nhưng nhớ `O(n)` mỗi lần chèn | tìm nhanh, dời chỗ chậm |
| top-k với `k` nhỏ, `n` lớn | `heapq.nlargest/nsmallest` | `O(n log k)` |
| đếm "nhiều nhất", không phải "lớn nhất" | `Counter.most_common(k)` | đó là bài toán tần suất |
| dữ liệu gần như đã sắp | `sorted()` (bên trong là timsort) | HOW TO nói nó tận dụng trật tự có sẵn |
| dữ liệu không vừa RAM | chia nhỏ + `tron` từng phần | merge sort sống được ở chế độ ngoài bộ nhớ |

Sợi dây nối sang Bài 01: mọi lựa chọn trên đây là một dòng chi phí `T(n)` bạn phải tự viết được; sợi dây nối sang Bài 04: `bisect` làm việc trên list đã sắp, còn **cây tìm kiếm** (bài sau) làm cùng việc đó khi dữ liệu **thay đổi liên tục**.
