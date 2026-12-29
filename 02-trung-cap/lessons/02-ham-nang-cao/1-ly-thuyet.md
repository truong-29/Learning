# Bài 02 — Kiến thức cơ bản

> Track: Trung cấp (Intermediate) · Bài 02

## 📖 1. Kiến thức cơ bản

### 1.1. Nhắc lại nhanh: hàm nhận tham số thế nào

```python
def chao(ten, loi="Xin chào"):
    return f"{loi}, {ten}!"

print(chao("An"))            # Xin chào, An!
print(chao("Binh", "Chao"))  # Chao, Binh!
```

Phần này đã chắc ở Bài 06 (Track 01). Bài hôm nay bắt đầu từ câu hỏi: *làm sao viết một hàm nhận 2 tham số, hoặc 20 tham số, đều chạy được?*

### 1.2. `*args` — gom các tham số vị trí

Khi khai báo tham số cuối cùng dạng `*ten`, Python **gom mọi tham số vị trí còn lại** vào một **tuple**.

```python
def tong(*so):
    print(type(so))     # <class 'tuple'>
    return sum(so)

print(tong(1, 2))        # 3
print(tong(1, 2, 3, 4))  # 10
print(tong())            # 0  — không truyền gì thì so là tuple rỗng
```

Tên `args` chỉ là quy ước; cái tạo ra hành vi là dấu `*`. Nhưng hãy dùng `*args` cho dễ đọc, và dùng tên gợi ý nghĩa (`*so`, `*diem`) khi nó mang đúng một loại dữ liệu.

Kết hợp tham số thường với `*args`:

```python
def gioi_thieu(ten, *so_thich):
    print(f"{ten} thích: {', '.join(so_thich)}")

gioi_thieu("An", "bóng đá", "đọc sách", "nấu ăn")
```

`ten` lấy phần tử đầu, phần còn lại vào `so_thich`. Nếu bạn gọi `gioi_thieu("An")` thì `so_thich` là tuple rỗng — chương trình vẫn chạy, chỉ in ra chuỗi rỗng.

### 1.3. `**kwargs` — gom các tham số theo tên

`**ten` ở đầu khai báo gom mọi tham số dạng `key=value` còn lại vào một **dict**.

```python
def mo_ta(**thong_tin):
    print(type(thong_tin))   # <class 'dict'>
    for k, v in thong_tin.items():
        print(f"  {k}: {v}")

mo_ta(ten="An", tuoi=18, lop="12A")
#   ten: An
#   tuoi: 18
#   lop: 12A
```

`**kwargs` hữu ích khi bạn **không muốn liệt kê trước** mọi tùy chọn — ví dụ hàm ghi log, hàm tạo bản ghi, hàm nhận cấu hình.

Dùng cả bốn loại trong một khai báo, theo đúng thứ tự:

```python
def ham(vi_tri, mac_dinh=1, *args, **kwargs):
    print(vi_tri, mac_dinh, args, kwargs)

ham("A", 2, 3, 4, canh="x", phong="y")
# A 2 (3, 4) {'canh': 'x', 'phong': 'y'}
```

Thứ tự bắt buộc: **tham số vị trí → tham số mặc định → `*args` → `**kwargs`**. Nếu `*args` xuất hiện trước một tham số thường, thì tham số sau nó chỉ còn có thể truyền **bằng tên**.

### 1.4. Unpack khi gọi: `*list` và `**dict`

Dấu `*`/`**` còn có nghĩa thứ hai — **tháo** một list/dict ra thành từng tham số khi gọi:

```python
def tinh_hcn(dai, rong):
    return dai * rong

kich_thuoc = [5, 3]
thong_so = {"rong": 3, "dai": 5}

print(tinh_hcn(*kich_thuoc))      # 15 — tương đương tinh_hcn(5, 3)
print(tinh_hcn(**thong_so))       # 15 — tương đương tinh_hcn(dai=5, rong=3)
```

Điểm dễ lẫn: cùng một dấu `*`, nhưng ở **nơi khai báo** là *gom vào*, ở **nơi gọi** là *tháo ra*.

### 1.5. Hàm là một giá trị

Ở Track 01 bạn đã quen: `x = 5`, `x = "chuỗi"`, `x = [1, 2]`. Trong Python, **hàm cũng là một giá trị**:

```python
def binh_phuong(x):
    return x * x

f = binh_phuong      # KHÔNG có dấu () — đây là gán hàm, không phải gọi hàm
print(f(4))          # 16
```

Vì là giá trị, hàm truyền được vào hàm khác:

```python
def binh_phuong(x):
    return x * x

def ap_dung(ham_xu_ly, danh_sach):
    return [ham_xu_ly(x) for x in danh_sach]

print(ap_dung(binh_phuong, [1, 2, 3]))    # [1, 4, 9]
```

`ap_dung` không biết bạn muốn tính gì — người gọi mang logic tới. Đây là ý tưởng đứng sau `key`, `map`, `filter` bên dưới.

### 1.6. `lambda` — hàm ngắn viết một dòng

`lambda tham_so: biểu_thức_trả_về` tạo một hàm vô danh. Cách dùng **đúng mục đích** của nó là truyền ngay tại chỗ gọi:

```python
so = [1, 2, 3, 4]
print(sorted(so, key=lambda x: -x))   # [4, 3, 2, 1]
```

Còn nếu bạn cần một hàm **có tên** để dùng lại, hãy viết `def` — đây mới là style chuẩn:

```python
def binh_phuong(x):
    return x * x

print(binh_phuong(5))   # 25
```

Về mặt **cơ chế**, `binh_phuong = lambda x: x * x` cũng cho ra một hàm giống hệt: gán một hàm vô danh cho biến rồi gọi biến đó vẫn chạy được. Nhưng Python **không khuyến nghị** viết vậy — hàm vô danh khi gán cho biến sẽ mất đi lợi thế duy nhất của nó (viết ngắn tại chỗ), còn `def` cho bạn tên trong traceback, docstring và một dòng dễ đọc. Hãy coi phép gán đó là minh họa cơ chế, không phải kiểu mẫu để bắt chước.

Hai tính chất cần nhớ của `lambda`:
- chỉ chứa **một biểu thức**, giá trị của biểu thức đó **tự động** là kết quả trả về (không viết `return`);
- **không có tên** nếu bạn không gán nó cho biến.

Dùng `lambda` khi hàm chỉ là *một bước xử lý tạm*, ngay tại chỗ gọi.

### 1.7. `sorted` với `key=` — hàm tự chọn tiêu chí

`sorted(danh_sach)` sắp xếp tăng dần theo chính giá trị. Nhưng thường bạn cần sắp theo **một chiều khác**:

```python
ho_ten = ["Nguyen Van A", "Bi", "Tran Gia Vien"]

# Sort theo độ dài chuỗi: key là một hàm nhận 1 phần tử, trả về giá trị để so sánh
theo_do_dai = sorted(ho_ten, key=lambda t: len(t))
print(theo_do_dai)   # ['Bi', 'Nguyen Van A', 'Tran Gia Vien']

# Sắp giảm dần
tho = sorted(ho_ten, key=lambda t: len(t), reverse=True)
print(tho)           # ['Tran Gia Vien', 'Nguyen Van A', 'Bi']
```

Hiểu đúng bản chất: `key` **không đổi dữ liệu**, nó chỉ nói cho `sorted` *dùng giá trị nào để so sánh* từng phần tử.

Sắp xếp dict theo value là ví dụ hay gặp:

```python
diem = {"An": 7, "Binh": 9, "Chi": 4}
sap_theo_diem = sorted(diem.items(), key=lambda cap: cap[1])
print(sap_theo_diem)   # [('Chi', 4), ('An', 7), ('Binh', 9)]
```

**`key` có thể trả về một tuple** để sắp theo nhiều tiêu chí, tie-break từ trái sang phải:

```python
cong_viec = [("rua bat", 3, 10), ("sua code", 1, 2), ("doi email", 3, 5)]

# Ưu tiên độ khẩn cấp nhỏ trước (1 = khẩn nhất), rồi tới thời gian ước tính ngắn nhất
kq = sorted(cong_viec, key=lambda cv: (cv[1], cv[2]))
print(kq)   # [('sua code', 1, 2), ('doi email', 3, 5), ('rua bat', 3, 10)]
```

Python so tuple từng vị trí: `(1, 2)` nhỏ hơn `(3, 5)` vì 1 < 3; `(3, 5)` nhỏ hơn `(3, 10)` vì vị trí đầu bằng nhau nên xét vị trí hai. Muốn một tiêu chí **đảo chiều**, chỉ cần lấy phủ định nếu là số (`-x`) — với chuỗi thì dùng `reverse=True` cho **toàn bộ** sắp xếp, không đảo được từng tiêu chí riêng.

#### Điều kiện ngầm khi nhét bản ghi vào tuple để sắp

Một cách viết hay gặp ở bài tập: thay vì giao `key`, bạn tự dựng danh sách trung gian dạng `(tiêu_chí_1, tiêu_chí_2, bản_ghi)`, sắp danh sách đó, rồi lấy lại bản ghi. Hai thành phần đầu sinh ra **để so sánh**; thành phần cuối sinh ra **để truy lại** dữ liệu gốc, không phải để so sánh.

Ba điều cần nhớ:
- tuple được so **từ trái sang phải**;
- thành phần sau **chỉ** được đem ra so khi **mọi** thành phần trước nó **bằng nhau**;
- vì vậy phần đứng trước bản ghi phải **tự phân biệt đủ** các phần tử. Nếu hai bản ghi bằng nhau ở **tất cả** tiêu chí phía trước, Python buộc phải so chính cái bản ghi đó — và dict thì không so sánh nhỏ hơn/lớn hơn được:

```python
sorted([(-30, {"ten": "An"}), (-30, {"ten": "Chi"})])
# TypeError: '<' not supported between instances of 'dict' and 'dict'
```

Đây không phải lỗi của `sorted` cũng không phải lỗi của dict — nó là hậu quả của việc để một thứ **không so sánh được hơn/kém** lọt vào **vùng được so sánh** của bộ key.

### 1.8. `map` và `filter`

```python
so = [1, 2, 3, 4, 5]

nhan_3 = list(map(lambda x: x * 3, so))
print(nhan_3)          # [3, 6, 9, 12, 15]

lon_hon_2 = list(filter(lambda x: x > 2, so))
print(lon_hon_2)       # [3, 4, 5]
```

Cả hai trả về **object lười** (giống generator ở Bài 01): phải bọc `list(...)` mới thấy được nội dung, và dùng một lần thì cạn.

Bảng đối chiếu với kiến thức Bài 01 — ba cách cùng một kết quả:

| Cách viết | Khi nào hợp |
|---|---|
| `[x * 3 for x in so]` | mặc định, đọc gọn nhất |
| `list(map(binh_phuong, so))` | khi đã **có sẵn hàm** và muốn áp dụng nó |
| `list(filter(lambda x: x > 2, so))` | khi tiêu chí lọc là một hàm có sẵn |

Nếu phải viết `lambda` dài để dùng `map`, khả năng cao comprehension đọc tốt hơn.

### 1.9. Chọn `def` hay `lambda`

| Tình huống | Nên dùng |
|---|---|
| Hàm có `if/elif` nhiều nhánh, hoặc nhiều hơn một dòng xử lý | `def` |
| Hàm được dùng lại ở nhiều nơi | `def` (có tên, có docstring) |
| Hàm chỉ dùng một lần làm `key=` hoặc `map()` | `lambda` |
| Cần `print`/gán biến/phép gán trong thân | `def` (lambda không làm được) |

_lambda không chứa câu lệnh, chỉ chứa biểu thức._

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md)
