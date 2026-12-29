# Bài 02 — Lỗi thường gặp

> Track: Trung cấp (Intermediate) · Bài 02

## ⚠️ Lỗi thường gặp

Mỗi mục gồm **triệu chứng**, **vì sao sai**, **cách nghĩ để tự sửa**. Đoạn đánh dấu ❌ là đoạn **cố ý sai** để bạn đọc triệu chứng — đừng dùng làm bài làm.

---

### 1. Quên bọc `list(...)` quanh `map`/`filter`

**Triệu chứng:** in ra `<map object at 0x000001F2A3B4C400>` thay vì danh sách kết quả.

```python
so = [1, 2, 3]
kq = map(lambda x: x * 2, so)
print(kq)      # <map object at 0x...> — không phải [2, 4, 6]
print(list(kq))   # [2, 4, 6]
```

**Vì sao sai:** `map`/`filter` trả về object **lười**, giống generator ở Bài 01. Nó chưa tính gì cả cho tới khi bị tiêu thụ.

**Cách nghĩ để tự sửa:** hỏi "kết quả này mình có cần thấy/liều lại không?" → cần thì `list(...)`. Nếu chỉ dùng một lần trong `for` thì khỏi bọc cũng được, vì `for` tự tiêu thụ.

---

### 2. Truyền **kết quả** của hàm thay vì **chính hàm**

**Triệu chứng:** `TypeError: len() takes exactly one argument (0 given)` — lỗi xảy ra **ngay dòng gọi `sorted`**, trước khi việc sắp xếp kịp bắt đầu.

```python
ho = ["b", "abc", "a"]
# ❌ Cố ý sai: len() được tính NGAY tại chỗ truyền, không chờ sorted gọi nó
# print(sorted(ho, key=len()))   # TypeError: len() takes exactly one argument (0 given)

print(sorted(ho, key=len))       # ['b', 'a', 'abc'] — đúng: truyền chính hàm, chưa gọi
```

**Vì sao sai:** đối số của một lời gọi được **tính hết trước khi** lời gọi đó chạy. Viết `key=len()` nghĩa là "hãy gọi `len()` ngay bây giờ, rồi đưa kết quả cho `key`" — mà `len()` không có đối số nên fail tại chỗ. Viết `key=len` chỉ đưa **bản thân hàm**; chính `sorted` sẽ gọi nó với từng phần tử.

Lưu ý thứ tự lỗi: `TypeError` ở đây đến từ `len` thiếu tham số, **không phải** từ `sorted`. Nếu hàm kia gọi được mà không lỗi (ví dụ `key=str.upper("abc")`), bạn sẽ nhận một giá trị vô nghĩa và `sorted` lại báo lỗi theo kiểu khác — cùng một nguyên nhân: bạn đưa **kết quả** thay vì **hàm**.

**Cách nghĩ để tự sửa:** `key=` cần một công thức "từ một phần tử sinh ra giá trị so sánh". Nếu bạn vừa gõ `()` ngay sau tên hàm trong `key=`, gần như chắc chắn sai: đọc thông báo lỗi và tự hỏi "lỗi này xảy ra lúc nào — lúc chuẩn bị sắp xếp, hay lúc đang so sánh hai phần tử?".

---

### 3. Viết `return` trong `lambda`

**Triệu chứng:** `SyntaxError: invalid syntax`.

```python
# ❌ Cố ý sai: lambda chỉ chứa biểu thức
# f = lambda x: return x * 2
```

**Vì sao sai:** phần sau dấu `:` của `lambda` phải là **một biểu thức**; giá trị của nó **tự động** là kết quả trả về. `return` là câu lệnh, không phải biểu thức.

**Cách nghĩ để tự sửa:** nếu bạn cảm thấy cần `return`, `if/else` nhiều nhánh, hay một dòng `print` — đó là dấu hiệu nên đổi sang `def`.

---

### 4. Nhầm `*` lúc khai báo với `*` lúc gọi

**Triệu chứng:** hàm nhận được **một tuple chứa cả list** thay vì các phần tử trải ra.

```python
def tong(*so):
    print(so)      # xem bên dưới
    return sum(so)

danh_sach = [1, 2, 3]

tong(danh_sach)        # so = ([1, 2, 3],)  → TypeError khi sum
print(tong(*danh_sach))  # so = (1, 2, 3)   → 6
```

**Vì sao sai:** ở khai báo, `*` **gom vào**; ở nơi gọi, `*` **tháo ra**. Quên `*` khi gọi thì cả list trở thành **một** tham số.

**Cách nghĩ để tự sửa:** nhìn `type(so)` ngay dòng đầu hàm trong lúc debug. Nếu thấy tuple mà phần tử đầu lại là list → bạn quên unpack.

---

### 5. Đặt tham số thường sau `*args` rồi truyền theo vị trí

**Triệu chứng:** `TypeError: tien() missing 1 required keyword-only argument: 'don_vi'`.

```python
def tien(teu, *args, don_vi):
    return teu

# ❌ Cố ý sai: don_vi sau *args bắt buộc truyền bằng tên
# print(tien(5, 6, "VND"))
print(tien(5, 6, don_vi="VND"))   # OK
```

**Vì sao sai:** sau `*args`, mọi tham số "nuốt" tham số vị trí còn lại, nên thứ tự sau đó **không còn nghĩa**. Python buộc những tham số ấy được truyền bằng tên (keyword-only).

**Cách nghĩ để tự sửa:** đây không phải lỗi để sửa bằng cách bỏ `*args`, mà là **đặc tính** để khai thác: `don_vi=` trở thành tham số tùy chọn rõ ràng, không thể truyền nhầm theo vị trí.

---

### 6. Đưa vào `**` những key hàm không nhận

**Triệu chứng:** `TypeError: phieu() got an unexpected keyword argument 'ten hang'`.

```python
def phieu(ten, gia):
    return f"{ten}: {gia}"

d = {"ten hang": "Ao", "2": 50000}
# ❌ Cố ý sai: 'ten hang' là key hợp lệ về kiểu chuỗi nhưng hàm không nhận nó
# print(phieu(**d))   # TypeError: unexpected keyword argument 'ten hang'

ok = {"ten": "Ao", "gia": 50000}
print(phieu(**ok))     # Ao: 50000
```

**Vì sao sai:** `**` tháo dict thành các tham số **theo tên**, và tên đó phải khớp với tham số hàm đang chờ. Ở đây `phieu` chỉ nhận `ten` và `gia`.

Ba quy tắc cần phân biệt cho đúng (đừng gộp làm một):

| Tình huống | Kết quả thật |
|---|---|
| Key **không phải chuỗi** (`{1: 2}`) | `TypeError: keywords must be strings` — kể cả khi hàm có `**kwargs` |
| Key là chuỗi nhưng **hàm không khai nhận** tham số đó | `TypeError: ... got an unexpected keyword argument '<key>'` — xảy ra **kể cả khi key là một identifier hoàn hảo** như `"zz"` |
| Hàm có `**kwargs` và key là chuỗi | Nhận được, **không cần** key là identifier hợp lệ: `**{"a b": 1}` cho `{'a b': 1}` |

Điểm hay bị hiểu sai: `**kwargs` **không đòi** tên key phải viết được như biến. Cái nó đòi là key phải là **chuỗi**. Ràng buộc "phải là identifier hợp lệ" chỉ xuất hiện khi bạn muốn gọi bằng cú pháp viết tay `ham(ten="Ao")`, hoặc khi hàm **không** có `**kwargs`.

**Cách nghĩ để tự sửa:** khi dữ liệu thô từ file/web có key lạ, hãy tự hỏi hàm đích có `**kwargs` không. Có thì thường chỉ cần key là chuỗi; không thì **đừng unpack** — truyền thẳng dict vào và truy cập bằng `d["ten hang"]`, hoặc chuẩn hóa key trước bằng một comprehension.

---

### 7. Đối xử với `args` như list

**Triệu chứng:** `AttributeError: 'tuple' object has no attribute 'append'`.

```python
def ghi(*args):
    # ❌ Cố ý sai: args là tuple, không sửa được
    # args.append("them")
    da_danh = list(args)      # chuyển thành list nếu cần sửa
    da_danh.append("them")
    return da_danh

print(ghi(1, 2))   # [1, 2, 'them']
```

**Vì sao sai:** `*args` luôn là **tuple** (bất biến — đã học ở Bài 07 Track 01). `**kwargs` thì luôn là **dict**.

**Cách nghĩ để tự sửa:** cần thêm/bớt phần tử → `list(args)`. Chỉ cần duyệt và tính → dùng thẳng tuple, đừng chuyển đổi thừa.

---

### 8. Lạm dụng `lambda` nhiều tầng

**Triệu chứng:** code chạy, nhưng phải đọc hai ba lần; muốn thêm một điều kiện là phải viết lại cả dòng.

```python
du_lieu = [{"ten": "  nguyen  "}, {"ten": "a"}, {"ten": ""}]
# ❌ Cố ý sai về thiết kế: lambda lồng + điều kiện dài
ket_qua = list(map(lambda t: (t["ten"].strip().title() if t["ten"] and len(t["ten"]) > 1 else "khong ro"), du_lieu))
```

**Vì sao sai:** `lambda` chỉ mạnh khi nó **dài một dòng và dễ đọc**. Khi đã phải dùng `if/else` lồng với nhiều điều kiện, phần thân biểu thức trở thành chỗ khó ẩn lỗi hơn cả `def`.

**Cách nghĩ để tự sửa:** tách ra thành `def ten_ham(t): ...` rồi `map(ten_ham, du_lieu)`; hoặc bỏ hẳn `map` và viết comprehension nhiều dòng cho dễ đọc.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
