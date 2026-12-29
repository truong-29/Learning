# Bài 01 — Lỗi thường gặp

> Track: Trung cấp (Intermediate) · Bài 01

## ⚠️ Lỗi thường gặp

Mỗi mục dưới đây gồm **triệu chứng**, **vì sao sai** và **cách nghĩ để tự sửa**. Đoạn code đánh dấu ❌ là đoạn **cố ý sai** để bạn đọc triệu chứng — đừng copy vào bài làm.

---

### 1. Tưởng comprehension sửa luôn list gốc

**Triệu chứng:** chương trình in ra kết quả đúng ở dòng đầu, nhưng sang dòng sau dữ liệu "biến mất" hoặc không đổi như mong đợi.

```python
so = [1, 2, 3]
# ❌ Cố ý sai: dòng dưới KHÔNG nhân đôi list so
[x * 2 for x in so]
print(so)   # [1, 2, 3] — vẫn nguyên, không phải [2, 4, 6]
```

**Vì sao sai:** comprehension là một **biểu thức**, nó tạo và trả về list mới. Nếu bạn không gán kết quả vào biến, nó bị bỏ đi ngay.

**Cách nghĩ để tự sửa:** hỏi "kết quả này tôi đựng ở đâu?" → `kq = [...]`, hoặc dùng luôn trong `print(kq)`.

---

### 2. Nhầm `if` lọc với `if ... else` chọn giá trị

**Triệu chứng:** muốn đổi số lẻ thành 0 nhưng lại bị mất phần tử; hoặc muốn lọc mà kết quả vẫn đủ số phần tử.

```python
so = [1, 2, 3, 4]
# ❌ Cố ý sai: muốn [0, 2, 0, 4] nhưng lại viết if sau for
a = [x for x in so if x % 2 == 0]
print(a)   # [2, 4] — mất 2 phần tử

# ❌ Cố ý sai: muốn lọc chẵn nhưng lại viết if ... else
# (dòng này hợp lệ về cú pháp, chỉ sai ý định)
b = [x if x % 2 == 0 else 0 for x in so]
print(b)   # [0, 2, 0, 4] — vẫn đủ 4 phần tử
```

**Vì sao sai:** hai vị trí `if` là hai tính năng khác nhau. `if` sau `for` **quyết định có lấy phần tử không**; `if ... else` trước `for` **quyết định viết gì** cho phần tử đã chắc chắn được lấy.

**Cách nghĩ để tự sửa:** đếm xem kết quả *nên* có bao nhiêu phần tử. Ít hơn nguồn → cần lọc. Bằng nguồn → cần chọn giá trị.

---

### 3. Dùng `()` với comprehension rồi đối xử như list

**Triệu chứng:** `TypeError: 'generator' object is not subscriptable` hoặc `TypeError: object of type 'generator' has no len()`.

```python
gen = (x * x for x in [1, 2, 3])
# ❌ Cố ý sai: generator không đánh chỉ số được
# print(gen[0])          # TypeError
# print(len(gen))        # TypeError
```

**Vì sao sai:** `(...)` quanh comprehension tạo **generator**, không phải tuple, không phải list. Generator chỉ "xuất hiện" từng giá trị một khi có thứ tiêu thụ nó (`for`, `sum`, `list`…).

**Cách nghĩ để tự sửa:** bạn có thật sự cần giữ lại để dùng nhiều lần không? Nếu có → dùng `[...]` hoặc chuyển hẳn `list(gen)`. Nếu chỉ tính tổng/lớn nhất một lần → giữ nguyên generator, bỏ `len()`.

---

### 4. Generator "cháy" một lần rồi hết

**Triệu chứng:** lần in đầu có dữ liệu, lần in thứ hai trả về `0`, `""` hoặc rỗng, dù code y hệt.

```python
gen = (x for x in [1, 2, 3])
print(sum(gen))   # 6
print(sum(gen))   # 0 — generator đã cạn
```

**Vì sao sai:** generator là dòng dữ liệu dùng một lần, không phải hộp chứa. Sau khi bị tiêu thụ, nó không tự nạp lại.

**Cách nghĩ để tự sửa:** nếu cần duyệt hai lần, tạo generator **hai lần** (viết lại biểu thức) hoặc chuyển thành list ngay từ đầu.

---

### 5. Quên biến lặp sau khi comprehension kết thúc

**Triệu chứng:** `NameError: name 'x' is not defined`.

```python
so = [1, 2, 3]
kq = [x * 2 for x in so]
# ❌ Cố ý sai: x không còn tồn tại ở ngoài comprehension
# print(x)   # NameError
```

**Vì sao sai:** biến lặp của comprehension chỉ sống **bên trong** comprehension mà thôi (khác với `for` thông thường, nơi biến vẫn còn sau vòng lặp).

**Cách nghĩ để tự sửa:** cái bạn cần sau vòng lặp là **kết quả** (`kq`), không phải phần tử cuối. Muốn dùng lại giá trị cuối thì lấy `kq[-1]` hoặc dùng `for` thông thường.

---

### 6. Comprehension lồng: đặt sai thứ tự hai `for`

**Triệu chứng:** `TypeError: list indices must be integers or slices, not list`.

```python
ma_tran = [[1, 2], [3, 4]]
# ❌ Cố ý sai: đảo thứ tự hai for
# kq = [dong[gia_tri] for gia_tri in ma_tran for dong in ma_tran]
# -> TypeError: list indices must be integers or slices, not list
```

**Vì sao sai:** hai `for` được đọc **ngoài trước, trong sau** theo đúng thứ tự vòng lặp lồng. Viết ngược thì biến dùng làm chỉ số lại đang giữ cả một list — Python lấy một list làm index nên trả `TypeError`, **không phải** `IndexError`: phần tử chưa hề được truy cập ngoài phạm vi, mà kiểu của chỉ số đã sai ngay từ đầu.

**Cách nghĩ để tự sửa:** viết lại bằng `for` thông thường trước cho chắc, rồi "dời" từng `for` sang comprehension theo đúng thứ tự:

```python
ma_tran = [[1, 2], [3, 4]]

kq = []
for dong in ma_tran:
    for gia_tri in dong:
        kq.append(gia_tri)

# thành:
kq = [gia_tri for dong in ma_tran for gia_tri in dong]
print(kq)   # [1, 2, 3, 4]
```

---

### 7. Dict comprehension vô tình đè key

**Triệu chứng:** dict kết quả **ít phần tử hơn** số lần lặp, dữ liệu bị thiếu.

```python
diem = [("An", 7), ("Binh", 9), ("An", 4)]
# ❌ Cố ý sai: hai phần tử cùng key "An"
d = {ten: g for ten, g in diem}
print(d)   # {'An': 4, 'Binh': 9} — điểm 7 của An đã bị đè
```

**Vì sao sai:** mỗi key trong dict chỉ giữ **một** giá trị; gán key đã có sẽ ghi đè.

**Cách nghĩ để tự sửa:** dữ liệu của bạn có cho phép trùng key không? Nếu có, comprehension gộp là sai công cụ — phải cộng dồn bằng `for` với `d.get(ten, 0) + g`, hoặc dùng comprehension kết hợp `sum` trên tập key riêng biệt (như bước 5 của [ví dụ tổng hợp](2-vi-du-tong-hop.md)).

---

### 8. Cố nhồi mọi thứ vào một comprehension

**Triệu chứng:** code chạy được nhưng bạn (và người khác) phải đọc 3 lần mới hiểu; muốn sửa thêm một điều kiện là phải viết lại cả dòng.

*Mảnh code trích từ một chương trình lớn hơn (`mon_an` là danh sách món ăn, mỗi món có danh sách người gọi kèm tuổi và thành tiền) — đoạn này minh họa hình dạng biểu thức, **không chạy độc lập**.*

```python
# ❌ Cố ý sai về mặt thiết kế: 3 lớp for + 2 điều kiện + if/else trong một dòng
kq = [f"{m['mon']}" for m in mon_an for p in m["nguoi_an"] if p["tuoi"] > 18 if p["thanh_tien"] > 0 for _ in [0]]
```

**Vì sao sai:** comprehension chỉ thắng vòng lặp khi nó **đọc nhanh hơn**. Khi số nhánh điều kiện và số lớp lặp tăng, nó trở thành chỗ khó ẩn lỗi hơn cả vòng lặp.

**Cách nghĩ để tự sửa:** tách thành nhiều bước có tên gợi ý (`hop_le`, `da_thanh_toan`, `mon_phu_hop`), mỗi bước một comprehension đơn giản.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
