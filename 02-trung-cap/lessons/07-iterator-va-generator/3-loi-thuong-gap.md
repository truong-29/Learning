# Bài 07 — Lỗi thường gặp

> Track: Trung cấp (Intermediate) · Bài 07

## ⚠️ Lỗi thường gặp

Đoạn ❌ là **cố ý sai**; đoạn 🔧 là **chạy được nhưng sai ý**. Điểm chung của cả bài: generator **im lặng** — nó không in gì, không tính gì cho tới khi có người lấy, nên "không thấy gì" có tới bốn nguyên nhân khác nhau.

---

### 1. Dùng lại cùng một generator cho vòng thứ hai

```python
def sinh():
    yield 1
    yield 2


g = sinh()
print([x for x in g])          # [1, 2]
print([x for x in g])          # 🔧 lượt hai
```

**Triệu chứng:**

```text
[1, 2]
[]
```

**Vì sao sai:** generator là **iterator**, không phải container. Luật của protocol (mục 1.2): một khi đã `StopIteration` thì mãi mãi `StopIteration`. `for` không "reset" gì cả — nó chỉ gọi `iter()` trên object, và `iter()` của một iterator trả lại **chính nó** (mục 1.4).

**Cách nghĩ để tự sửa:** nếu cần hai lượt, hoặc (a) gọi lại hàm sinh ra generator, hoặc (b) làm cho object của bạn **duyết lại được** bằng cách viết `__iter__` là generator function (xem mục 1.9 và lỗi số 7).

---

### 2. 🔧 Gọi hàm rồi tưởng nó đã chạy

```python
def in_loi():
    print("  (da chay)")
    yield 1


in_loi()                       # 🔧 "cho nó chạy"
print("  (khong co gi o tren)")
```

**Triệu chứng:** dòng `  (da chay)` **không** xuất hiện.

**Vì sao sai:** với generator function, lời gọi hàm chỉ **tạo** generator object; thân hàm chưa chạy một dòng nào (mục 1.6). Đây là khác biệt lớn nhất so với hàm thường.

**Cách nghĩ để tự sửa:** nếu hàm có tác dụng phụ (ghi file, in, gọi API) thì phải có người **tiêu thụ**: `list(...)`, `for ... in ...`, hoặc `sum(...)`. Nếu không ai tiêu thụ, thiết kế của bạn sai ngay từ đầu — đừng nhét tác dụng phụ vào generator mà hãy trả về một hàm thường.

---

### 3. `return` giữa chừng rồi ngạc nhiên vì mất phần sau

```python
# ❌ Cố ý sai
def tron_tra():
    yield 1
    return 2
    yield 3


print(list(tron_tra()))
```

**Triệu chứng:**

```text
[1]
```

**Vì sao sai:** `return` trong generator **kết thúc** luôn quá trình sinh giá trị (giá trị của `return` được đưa vào `StopIteration.value`, thứ mà `for` và `list()` đều ẩn đi). Nó không "trả thêm một phần tử".

**Cách nghĩ để tự sửa:** muốn **dừng sớm** thì `return` là đúng — nhưng phải hiểu là không có gì được đưa ra thêm. Muốn bỏ qua một phần tử thì dùng `continue` trong vòng lặp sinh giá trị. Muốn "trả lời cuối cùng" khác với dữ liệu, hãy để nó ở chỗ khác, đừng nhét vào generator.

---

### 4. `next()` tay mà không dự phòng

```python
may = iter([1])
next(may)
next(may)                    # ❌ StopIteration bay ra ngoài
```

**Triệu chứng:** `StopIteration` — và nếu bạn gọi `next()` bên trong một vòng `while` của **chính mình** (như `dem_phan_tu` ở mục 1.3), chương trình sập thay vì dừng êm.

**Vì sao sai:** bên trong `for`, `StopIteration` bị bắt hộ bạn. Khi bạn gọi `next()` tay, không có ai bắt.

**Cách nghĩ để tự sửa:** nếu "hết" là câu trả lời hợp lệ, dùng `next(may, duyet_nhat)`. Nếu "hết" là điều không được phép xảy ra, hãy để nó nổ — nhưng nổ ở chỗ bạn kiểm soát được (mục 1.3, và nguyên tắc bắt lỗi của Bài 03).

---

### 5. Đối xử iterator như list: `len()` và chỉ số

```python
bam = (i for i in range(3))
print(len(bam))
```

```python
bam = (i for i in range(3))
print(bam[0])
```

**Triệu chứng:**

```text
TypeError: object of type 'generator' has no len()
TypeError: 'generator' object is not subscriptable
```

**Vì sao sai:** generator không biết trước nó có bao nhiêu phần tử — muốn biết thì phải tính, mà tính là tiêu thụ.

**Cách nghĩ để tự sửa:** nếu cần độ dài, độ dài phải đến từ **nguồn** (một hằng số, `len(list_cua_ban)`, hoặc `enumerate` để đếm trong khi duyệt). Nếu cần phần tử thứ k, hãy duyệt tới đó bằng `enumerate` + `break`, đừng viết `bam[k]`.

---

### 6. 🔧 `list(...)` "cho tiện" — và mất luôn lý do dùng generator

```python
def xu_ly(x):
    print(f"  xu ly {x}")
    return x


def tach_ds(n):
    for i in range(n):
        yield xu_ly(i)


print("EAGER:", len(list(tach_ds(3))))
print("LAZY:")
bam = tach_ds(3)
print("  chua lay:", next(bam))
```

**Triệu chứng:**

```text
  xu ly 0
  xu ly 1
  xu ly 2
EAGER: 3
LAZY:
  xu ly 0
  chua lay: 0
```

Dòng `  xu ly 0` thứ hai in ra **trước** `chua lay: 0` vì `print(..., next(bam))` phải tính `next(bam)` trước khi in — cùng hiện tượng đã giải thích ở mục 1.8.

**Vì sao sai:** dòng `len(list(...))` đã buộc cả ba phần tử được tính **trước khi** in `EAGER`, trong khi ở phần lazy chỉ một phần tử được tính. Với `range(3)` thì vô hại; với file 2 triệu dòng thì đó là toàn bộ bộ nhớ. Generator chỉ giúp khi bạn **không** gom tất cả.

**Cách nghĩ để tự sửa:** tự hỏi "chỗ này có cần nhìn thấy tất cả cùng lúc không?" — `sorted`, `list`, `len`, `in` (lần hai) đều là dấu hiệu "có cần tất cả". Nếu cần tất cả, dùng list thẳng từ đầu cho dễ đọc; generator lúc đó chỉ là trang trí.

---

### 7. Viết `__iter__` trả `self` cho một thứ đáng lẽ là container

```python
class DemMotLuot:
    def __init__(self, den):
        self.i = 0
        self.den = den

    def __iter__(self):
        return self

    def __next__(self):
        if self.i >= self.den:
            raise StopIteration
        self.i += 1
        return self.i


a = DemMotLuot(3)
print(list(a), list(a))
```

**Triệu chứng:**

```text
[1, 2, 3] []
```

**Vì sao sai:** object này mang trạng thái duyệt trên chính nó, nên nó là **iterator** — một lượt. Nhưng người dùng gọi nó là "cái đếm" và tưởng duyệt lại được (đúng như mục 1.4).

**Cách nghĩ để tự sửa:** chọn một trong hai: hoặc nói rõ "đây là một lượt đọc" (và người dùng phải tạo lại khi muốn đọc nữa), hoặc đổi `__iter__` thành generator function — mỗi lần duyệt nhận một máy mới:

```python
class DemDuocLuot:
    def __init__(self, den):
        self.den = den

    def __iter__(self):
        i = 0
        while i < self.den:
            i += 1
            yield i


b = DemDuocLuot(3)
print(list(b), list(b))        # [1, 2, 3] [1, 2, 3]
```

---

### 8. 🔧 Bỏ generator giữa chừng rồi mong file đóng ngay

```python
def dong_cua(ten):
    with open(ten, encoding="utf-8") as f:
        try:
            for dong in f:
                yield dong.strip()
        finally:
            print("  (don ve)")


with open("m.txt", "w", encoding="utf-8") as f:
    f.write("a\nb\nc\n")

g = dong_cua("m.txt")
print(next(g))                 # lấy một dòng rồi... quên g
print("  ...")
g.close()                      # 🔧 nếu không có dòng này?
print("  sau close")
```

**Triệu chứng:** `  (don ve)` chỉ in ra tại dòng `close()`. Nếu bạn không đóng, nó in vào **một lúc nào đó** khi object bị dọn — không phải tại dòng code tiếp theo.

**Vì sao sai:** generator giữ `with` của bạn sống treo ở điểm `yield`. Tài liệu có nói `close()` sẽ được gọi khi generator bị thu gom, nhưng "khi nào bị thu gom" không phải thứ bạn nên mang đi phụ thuộc (đặc biệt khi còn tham chiếu, vòng lặp cha, hoặc exception đang giữ object).

**Cách nghĩ để tự sửa:** nếu người gọi có quyền bỏ dở giữa chừng, thì **chủ động** dọn: `close()`, hoặc để tài nguyên nằm trong `with` ở tầng gọi (ngoài cùng), hoặc thiết kế hàm trả về dữ liệu đã đọc xong thay vì generator.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
