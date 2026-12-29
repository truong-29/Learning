# Bài 01 — Kiến thức cơ bản

> Track: Trung cấp (Intermediate) · Bài 01

## 📖 1. Kiến thức cơ bản

### 1.1. Vấn đề của "tạo list rỗng rồi append"

Ở Track 01, để lấy bình phương của các số 1..5 bạn viết:

```python
kq = []
for x in [1, 2, 3, 4, 5]:
    kq.append(x * x)

print(kq)   # [1, 4, 9, 16, 25]
```

Đoạn trên mô tả **từng bước**: khởi tạo rỗng, lặp, thêm từng phần tử. Nhưng thứ bạn thực sự muốn nói chỉ là: *"Tập kết quả là bình phương của mỗi số"*. Comprehension nói đúng câu đó:

```python
kq = [x * x for x in [1, 2, 3, 4, 5]]
print(kq)   # [1, 4, 9, 16, 25]
```

### 1.2. List comprehension — cú pháp gốc

Mẫu cú pháp (đây là **khuôn**, không phải code để chạy):

```text
[kết_quả for biến in nguồn_lặp]
```

Cú pháp đọc từ **phải sang trái** ở phần nguồn: `for x in so` nghĩa là "với mỗi x trong so", còn `x * x` ở đầu là "thành phần nào được đưa vào kết quả".

```python
so = [3, 7, 1, 9, 4]

lon_hon_5 = [x for x in so if x > 5]
print(lon_hon_5)          # [7, 9]

do_dai = [len(t) for t in ["ha noi", "da nang", "hue"]]
print(do_dai)             # [6, 6, 3]
```

Comprehension **tạo ra list mới**, không thay đổi list gốc:

```python
goc = [1, 2, 3]
nhan_doi = [x * 2 for x in goc]
print(goc)         # [1, 2, 3]  — gốc vẫn nguyên
print(nhan_doi)    # [2, 4, 6]
```

### 1.3. `if` ở cuối — lọc phần tử

`if` đặt **sau** phần `for` quyết định phần tử nào được lấy:

```python
so = [1, 2, 3, 4, 5, 6]
chan = [x for x in so if x % 2 == 0]
print(chan)   # [2, 4, 6]
```

Bạn có thể nối nhiều điều kiện bằng `and`/`or`:

```python
so = [1, 2, 3, 4, 5, 6, 7, 8]
chan_lon_hon_4 = [x for x in so if x % 2 == 0 and x > 4]
print(chan_lon_hon_4)   # [6, 8]
```

### 1.4. `if ... else` ở đầu — chọn giá trị thay thế

Đây là điểm dễ nhầm nhất của bài. `if` đặt **trước** phần `for` không loại bỏ phần tử, mà **chọn viết gì** cho mỗi phần tử:

```python
so = [1, 2, 3, 4]
ket_qua = ["chẵn" if x % 2 == 0 else "lẻ" for x in so]
print(ket_qua)   # ['lẻ', 'chẵn', 'lẻ', 'chẵn']
```

Đặt cạnh nhau để thấy sự khác biệt:

```python
so = [1, 2, 3, 4]

a = [x for x in so if x % 2 == 0]              # LỌC: chỉ giữ phần tử chẵn
b = [x if x % 2 == 0 else 0 for x in so]       # CHỌN: đủ 4 phần tử, lẻ thành 0

print(a)   # [2, 4]
print(b)   # [0, 2, 0, 4]
```

Quy tắc nhớ: **muốn bớt số phần tử → `if` sau `for`. Muốn đổi giá trị của phần tử → `if ... else` trước `for`.**

### 1.5. Dict comprehension

Thay cặp `for` + `ten_dict[key] = value` bằng:

```python
so = [1, 2, 3, 4]
binh_phuong = {x: x * x for x in so}
print(binh_phuong)   # {1: 1, 2: 4, 3: 9, 4: 16}
```

Duyệt dict bằng `items()` để lấy cả key lẫn value:

```python
diem = {"An": 7, "Binh": 9, "Chi": 4}
dat = {ten: diem[ten] for (ten, diem_tb) in diem.items() if diem_tb >= 5}
print(dat)   # {'An': 7, 'Binh': 9}
```

Đoạn trên hơi thừa (viết `diem[ten]` trong khi đã có `diem_tb`); dạng gọn là:

```python
dat = {ten: diem_tb for ten, diem_tb in diem.items() if diem_tb >= 5}
```

Đảo ngược key/value của dict là một ứng dụng hay gặp:

```python
ma_hoc_sinh = {"An": "A01", "Binh": "B02"}
dao = {ma: ten for ten, ma in ma_hoc_sinh.items()}
print(dao)   # {'A01': 'An', 'B02': 'Binh'}
```

> ⚠️ Nếu nhiều key cho ra cùng một value, khi đảo ngược **chỉ còn một** cặp — các value trùng nhau sẽ đè lên nhau.

### 1.6. Set comprehension

Cú pháp giống dict nhưng **chỉ có phần giá trị**, không có `:`:

```python
tu = ["apple", "banana", "cherry", "avocado"]
chu_cai_dau = {t[0] for t in tu}
print(len(chu_cai_dau))            # 3  — 'a' xuất hiện 2 lần nhưng chỉ còn 1
print(sorted(chu_cai_dau))         # ['a', 'b', 'c']
```

Set **không hứa thứ tự** nào khi in ra: cùng một set có thể hiển thị theo thứ tự khác nhau giữa các lần chạy. Nếu bạn cần một kết quả in ra ổn định để so sánh hoặc để in, hãy bọc trong `sorted(...)` như trên — đừng dựa vào thứ tự xuất hiện trong list gốc.

Set tự loại trùng, nên đây là cách nhanh để lấy **tập hợp các giá trị riêng biệt**:

```python
so = [1, 2, 2, 3, 3, 3, 4]
binh_phuong_khong_trung = {x * x for x in so}
print(sorted(binh_phuong_khong_trung))   # [1, 4, 9, 16]
```

`sorted(...)` nhận một tập/list và **trả về list đã sắp xếp tăng dần** (không đổi dữ liệu gốc). Set vốn không có thứ tự, muốn in ra ổn định thì phải `sorted` trước.

Và để kiểm tra nhanh sự tồn tại (kiểm tra trong set nhanh hơn nhiều trong list dài):

```python
ten = ["An", "Binh", "Chi"]
da_xong = {"Binh"}
chua_xong = [t for t in ten if t not in da_xong]
print(chua_xong)   # ['An', 'Chi']
```

### 1.7. Generator expression — không tạo list trong bộ nhớ

Thay dấu `[]` bằng `()`, bạn có một **generator**: nó sinh từng giá trị khi cần, không dựng cả list.

```python
so = [1, 2, 3, 4, 5]
tong = sum(x * x for x in so)     # không cần cặp ngoặc đơn khi là tham số duy nhất
print(tong)   # 55
```

Điểm khác biệt quan trọng: generator **không phải list**. Nó không cho bạn đánh chỉ số, không dùng được `len()`, và đi một lượt rồi thì hết:

```python
gen = (x * x for x in [1, 2, 3])
print(sum(gen))    # 14
print(sum(gen))    # 0  — generator đã "cháy" hết ở dòng trên
```

Khi nào dùng: khi bạn chỉ cần **tiêu thụ** kết quả một lần (tổng, lớn nhất, nhỏ nhất, kiểm tra có tồn tại). Khi cần dùng đi dùng lại hoặc cần xem từng phần tử, dùng list comprehension.

> 👉 Bản chất generator liên quan đến `yield` sẽ được học đầy đủ ở **Bài 07 — Iterator & Generator**. Ở bài này bạn chỉ cần biết cách *viết* và *dùng đúng chỗ* của nó.

### 1.8. Comprehension lồng nhau

Có thể đặt nhiều `for` trong một comprehension. Thứ tự viết **giống thứ tự lồng vòng lặp**:

```python
ma_tran = [[1, 2, 3], [4, 5, 6]]

# Tương đương:
# kq = []
# for dong in ma_tran:
#     for gia_tri in dong:
#         kq.append(gia_tri)
kq = [gia_tri for dong in ma_tran for gia_tri in dong]
print(kq)   # [1, 2, 3, 4, 5, 6]
```

Dùng để **làm phẳng** (flatten) danh sách nhiều lớp:

```python
lop = {
    "A": ["An", "Binh"],
    "B": ["Chi", "Dong"],
}
tat_ca = [ten for danh_sach in lop.values() for ten in danh_sach]
print(tat_ca)   # ['An', 'Binh', 'Chi', 'Dong']
```

Hai `for` trở lên bắt đầu khó đọc. Nếu bạn phải nghĩ lâu mới hiểu lại chính mình, hãy quay về vòng lặp thông thường.

### 1.9. Khi nào KHÔNG nên dùng comprehension

| Tình huống | Nên làm gì |
|---|---|
| Thân xử lý dài, có nhiều `if/elif`, hoặc phải in/gọi hàm phụ | dùng `for` bình thường |
| Cần `break`/`continue` với logic phức tạp | dùng `for` bình thường |
|Vòng lặp chỉ để tích lũy vào một dict đã có | dùng `for` và gán `dict[key] = ...` |
| Comprehension 3 lớp `for` trở lên | tách thành nhiều bước có tên biến rõ ràng |

Comprehension tốt là comprehension **đọc một lần là hiểu**, không phải comprehension ngắn nhất.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md)
