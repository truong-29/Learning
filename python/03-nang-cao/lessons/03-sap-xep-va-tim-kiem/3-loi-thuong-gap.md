# Bài 03 — Lỗi thường gặp

> Track: Nâng cao (Advanced) · Bài 03

## ⚠️ Lỗi thường gặp

Chín mục dưới đây đều đã chạy trên Python 3.11.9 (Windows). Nhóm 1–3 là **tìm kiếm** (dữ liệu sai tiền đề, biên sai một đơn vị, hiểu nhầm kết quả), 4–6 là **sắp xếp** (trả về gì, đảo gì, so sánh gì), 7–9 là **chi phí** (đoán bậc theo tên thuật toán, quên cột tra, tin "một phép là xong"). Ba mục nguy hiểm nhất (1, 5, 8) **không báo lỗi nào cả** — chúng chỉ trả về một con số hợp lý và sai.

---

### 1. Tìm nhị phân trên dữ liệu **chưa** sắp

```python
# ❌ Cố ý sai: thuật toán đúng, dữ liệu sai
def ti_moi_nhi_phan(ds, x):
    trai, phai = 0, len(ds)
    while trai < phai:
        giua = (trai + phai) // 2
        if ds[giua] < x:
            trai = giua + 1
        else:
            phai = giua
    return trai if trai < len(ds) and ds[trai] == x else -1


chua_sap = [88, 48, 87, 94, 30, 48, 84, 78, 16, 52]
print(ti_moi_nhi_phan(chua_sap, 88), ti_moi_nhi_phan(chua_sap, 48))   # -1 -1
```

**Triệu chứng:** `-1` cho cả hai giá trị **có thật** (chỉ số thật là 0 và 1). `bisect_left` trên cùng dữ liệu còn tích cực hơn: trả `10` và `0`, tức "vị trí chèn" vô nghĩa.

**Vì sao sai:** thuật toán chỉ loại được một nửa đoạn khi biết nửa nào không chứa đáp án — điều đó cần thứ tự. Không có thứ tự thì mỗi bước "loại" là một lần **vứt mất đáp án**.

**Cách nghĩ để tự sửa:** biến tiền đề thành **chữ trong code**: tên hàm/nhắc tới `da_sap`, docstring ghi "Tien de: ds tang dan", và một phép kiểmdebug: `assert all(ds[i] <= ds[i + 1] for i in range(len(ds) - 1))`. Một dòng kiểm `O(n)` đổi lấy việc không bao giờ phải đoán vì sao kết quả sai.

---

### 2. Quên `+1`: vòng lặp không bao giờ dừng

```python
# ❌ Cố ý sai: trai = giua thay vi giua + 1
def xoay_mai(ds, x):
    trai, phai = 0, len(ds)
    vong = 0
    while trai < phai:
        vong += 1
        if vong > 200:
            return vong
        giua = (trai + phai) // 2
        if ds[giua] < x:
            trai = giua
        else:
            phai = giua
    return -1


S = [1, 3, 5, 7, 9, 11]
print(xoay_mai(S, 3), xoay_mai(S, 11))   # 201 201
```

**Triệu chứng:** trong bài demo có chốt an toàn nên ta thấy `201`; trong code thật, đó là một tiến trình treo.

**Vì sao sai:** khi `ds[giua] < x` mà `giua == trai` (xảy ra vì `//` làm tròn xuống), `trai = giua` **không thu** đoạn lại — hai biến đứng nguyên. Cặp `trai = giua + 1` / `phai = giua` tồn tại để mỗi vòng **chắc chắn** giảm độ dài đoạn.

**Cách nghĩ để tự sửa:** viết ra bất biến, rồi kiểm tra từng nhánh: "sau dòng này, đoạn `[trai, phai)` có ngắn hơn không?". Một dòng không làm đoạn ngắn hơn là bug, kể cả khi nó trông đối xứng với dòng bên cạnh.

---

### 3. Đọc `bisect_left` như "tìm thấy"

```python
from bisect import bisect_left

da_sap = [16, 30, 48, 48, 52, 78, 84, 87, 88, 94]
vi_tri = bisect_left(da_sap, 50)
print(vi_tri, da_sap[vi_tri])   # 4 52
```

**Triệu chứng:** không lỗi; hàm trả `4`, và `da_sap[4]` là `52`.

**Vì sao sai:** tài liệu mô tả rõ đó là *"insertion point"* — nơi **chèn** vào để giữ thứ tự. `50` không tồn tại, và vị trí chèn vẫn hoàn toàn hợp lệ.

**Cách nghĩ để tự sửa:** mọi lần dùng `bisect_*` đều đi kèm hai dòng: kiểm biên (`vi_tri < len(ds)`) rồi kiểm giá trị (`ds[vi_tri] == x`). Quên một trong hai là tạo ra lỗi kiểu 1: dữ liệu "có" câu trả lời đẹp nhưng sai.

---

### 4. `ds = ds.sort()` — gán mất kết quả

```python
# ❌ Cố ý sai
ds = [3, 1, 2]
ds = ds.sort()
print(ds)
```

**Triệu chứng:**

```text
None
```

và lần gọi sau đó nổ `AttributeError: 'NoneType' object has no attribute 'index'` (hoặc `"..." not in None` → `TypeError`, tùy chỗ bạn dùng).

**Vì sao sai:** `list.sort()` sắp **tại chỗ** và trả `None` — đó là thiết kế có chủ đích để bạn không nhầm rằng có hai danh sách. `sorted()` mới là hàm trả list mới.

**Cách nghĩ để tự sửa:** chọn một trong hai dòng và đứng hẳn về phía nó: `ds.sort()` khi không cần bản gốc, `bang = sorted(hoc_vien, key=...)` khi cần. Đừng viết `ds = ds.sort()` — kiểu lỗi mà một test biên cũng bắt được (Bài 11 Track 02).

---

### 5. Nghĩ rằng `reverse=True` sẽ "đảo cả tie-break"

```python
HOC_VIEN = [("A", 88), ("B", 48), ("F", 48), ("D", 94)]
print([ma for ma, _ in sorted(HOC_VIEN, key=lambda hv: hv[1], reverse=True)])
print([ma for ma, _ in sorted(HOC_VIEN, key=lambda hv: (-hv[1], hv[0]))])
```

```text
['D', 'A', 'B', 'F']
['D', 'A', 'B', 'F']
```

**Triệu chứng:** kết quả giống nhau — và đó chính là cái bẫy: bạn **không** thấy vấn đề cho tới khi tie-break phải là `Z trước A`.

**Vì sao sai:** `reverse=True` đảo **kết quả của key**, còn các phần tử có key bằng nhau vẫn giữ **thứ tự tương đối ban đầu** (tính ổn định, mục 1.7). Nên "điểm giảm dần, mã **giảm** dần" không tồn tại dưới dạng `reverse=True` với key `(-diem, ma)` — nó cần `(-diem, -ma)` kiểu số, hoặc `sorted(..., key=...)` hai lần, hoặc đảo list sau khi sắp theo `(diem, ma)`.

**Cách nghĩ để tự sửa:** viết tie-break bằng **key**, đừng bằng chiều đảo. Và luôn tự hỏi: "hai bản ghi bằng nhau thì cái nào phải đứng trước?" — câu trả lời cho câu đó mới là thiết kế.

---

### 6. Sắp một list chứa hai kiểu không so sánh được

```python
# ❌ Cố ý sai
try:
    print(sorted([1, "2", 3]))
except TypeError as e:
    print("TypeError:", e)
```

```text
TypeError: '<' not supported between instances of 'str' and 'int'
```

**Vì sao sai:** `sorted` so sánh **phần tử với phần tử** khi không có `key`. JSON đọc vào (Bài 06 Track 02) là nguồn điển hình của chuyện này: cùng một cột mà có cả `3` và `"3"`.

**Cách nghĩ để tự sửa:** một trong hai chỗ: chuẩn hóa **ở cửa đọc** (chuyển kiểu một lần, như Bài 06 đã dạy) hoặc cho `key` quyết định cách so (`key=str` — nhưng nói rõ với người đọc rằng bạn đang sắp theo chuỗi, vì `"10" < "9"`). Nếu muốn báo lỗi nghiệp vụ thay vì để `TypeError` lọt ra, đó là việc của Bài 03 (Track 02): tự định nghĩa exception và nêu dữ liệu phạm luật trong thông báo.

---

### 7. Đặt tên hàm là "sort" rồi đoán bậc

```python
# 🔧 Dem so sanh cua insertion sort tren hai loai du lieu
def chen(ds):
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
    return so_sanh


n = 1000
gan_sap = list(range(n))
gan_sap[-1], gan_sap[-2] = gan_sap[-2], gan_sap[-1]
dao_nguoc = list(range(n, 0, -1))
print(chen(gan_sap), chen(dao_nguoc))   # 1000 499500
```

**Triệu chứng:** cùng một hàm, hai con số **1 000** và **499 500** — gấp nhau ~500 lần.

**Vì sao sai:** "thuật toán sắp xếp" không phải một lớp chi phí. Insertion sort là `O(n)` với dữ liệu gần có trật tự và `O(n²)` với dữ liệu đảo ngược; timsort của Python cũng ăn theo chính tính chất đó (HOW TO: nó tận dụng "any ordering already present"). Kết luận bậc phải đi kèm **hình dạng dữ liệu vào**.

**Cách nghĩ để tự sửa:** khi viết `O(...)`, viết thêm điều kiện: "với input đã sắp sẵn thì …, với input ngược thì …". Đó cũng là bài học của Bài 01: chi phí là hàm của dữ liệu, không phải của tên hàm.

---

### 8. Cột hiển thị một chiều, cột để tra một nẻo

**Triệu chứng:** trong ví dụ tổng hợp, nếu ta `bisect_left` thẳng trên `cot_diem_giam` (giảm dần) thì mọi kết quả trả về là `0` hoặc `len` — vì tiền đề "tăng dần" đã bị vi phạm, và `bisect` **không kiểm tra** điều đó.

**Vì sao sai:** `bisect` chỉ định nghĩa trên một thứ **tăng dần** của chính cái được so sánh. Muốn tra theo chiều giảm, có ba cách hợp lệ:

1. dựng cột tăng dần riêng (như ví dụ) — cách đơn giản nhất và không có bẫy;
2. tự viết vòng nhị phân với dấu so sánh đảo (`cot_khoa[giua] > x` thay vì `<`) — đã đo trên `diem`: `84 → 3`, `48 → 6`, `50 → 6`;
3. dùng `key=` của chính `bisect` — có sẵn từ **Python 3.10** và chữ ký 3.11 ghi rõ `bisect_left(a, x, lo=0, hi=len(a), *, key=None)`:

```python
from bisect import bisect_left, bisect_right

diem = [94, 88, 87, 84, 78, 52, 48, 48, 30, 16]      # giam dan
print(bisect_left(diem, -84, key=lambda g: -g))       # 3
print(bisect_right(diem, -48, key=lambda g: -g)
      - bisect_left(diem, -48, key=lambda g: -g))      # 2
```

**Nhưng `key=` có một chỗ ngã mà tài liệu nói thẳng:** *"the key function is **not** applied to the `x` value."* Nghĩa là `x` bạn đưa vào phải **đã ở cùng miền** với key của các phần tử. Cùng cột trên:

```python
from bisect import bisect_left

diem = [94, 88, 87, 84, 78, 52, 48, 48, 30, 16]
print(bisect_left(diem, -84, key=lambda g: -g))       # 3
print(bisect_left(diem, 84, key=lambda g: -g))        # 10
```

Hai dòng cuối là cùng một cột, cùng một hàm, chỉ khác **miền của `x`**: dòng đầu ra `3` (đúng), dòng sau ra `10` — không exception, không cảnh báo.

**Cách nghĩ để tự sửa:** viết tên biến theo tiền đề: `cot_tra_tang_dan`, `bang_hien_thi_giam_dan`. Hai biến, hai chiều, không ai đoán nhầm — kể cả bạn sau hai tuần. Nếu chọn `key=`, hãy gọi nó bằng một cái tên nhắc rằng miền đã đổi: `khoa = lambda g: -g`, rồi chỉ truyền `-x`.

---

### 9. Tìm một lần, sắp cả bảng

```python
# ❌ Cố ý sai: "cứ sắp cho chắc rồi tìm"
diem = [88, 48, 87, 94, 30, 48, 84, 78, 16, 52]
in_bang = sorted(diem)               # O(n log n)
ket_qua = 94 in in_bang              # O(log n)
print(ket_qua)                        # True
```

**Triệu chứng:** kết quả đúng, và bạn vừa trả `O(n log n)` cho **một** câu hỏi mà `94 in diem` trả lời bằng `O(n)` — không cần thêm bộ nhớ nào.

**Vì sao sai:** sắp để tìm chỉ có lãi khi **tổng số lần tìm** đủ lớn để hoàn vốn. Với một lần tìm, sắp xếp luôn lỗ (thời gian và cả bộ nhớ bản sao).

**Cách nghĩ để tự sửa:** đếm số câu hỏi trước khi chọn công cụ. Một câu hỏi → duyệt; nhiều câu hỏi trên cùng dữ liệu đứng yên → sắp một lần rồi `bisect`; dữ liệu thay đổi từng giờ → đó là đất của cây (Bài 04) hoặc `dict`, không phải của `bisect` + `insort` (`O(n)` mỗi lần chèn, như tài liệu đã nói).

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
