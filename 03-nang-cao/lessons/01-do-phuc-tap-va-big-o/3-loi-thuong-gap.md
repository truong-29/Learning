# Bài 01 — Lỗi thường gặp

> Track: Nâng cao (Advanced) · Bài 01

## ⚠️ Lỗi thường gặp

Chín lỗi dưới đây đều đã chạy trên Python 3.11.9 (Windows). Nhóm 1–3 là **đếm sai**, 4–6 là **chi phí ẩn**, 7–9 là **kết luận sai loại**. Nhóm nguy hiểm nhất là 2, 4, 5: code chạy đúng, chỉ là chạy chậm dần mà không có lỗi nào báo trước.

---

### 1. Kết luận "A nhanh hơn B" từ một phép đo

```python
# ❌ Cố ý sai: một phép đo, một kết luận
import time

so = list(range(50))
t0 = time.perf_counter()
tap = set(so)
print("xay set:", round(time.perf_counter() - t0, 6), "giay")
```

**Triệu chứng:** con số in ra (trên máy soạn bài là vài phần triệu giây, nhưng bạn sẽ ra số khác) **nhỏ đến mức vô nghĩa**, và phép đo cùng cỡ với `list` khiến nhiều người kết luận "set chậm hơn, dùng list đi".

**Vì sao sai:** `n = 50` là nơi **hằng số** thắng cuộc, và Big-O đã bỏ hằng số đi. Đúng dữ liệu đó nhưng `n = 1 000 000` thì quan đảo ngược — đã đo ở mục 1.11: ba phép `in` trên list đi từ 0,133 ms (`n = 10 000`) tới 16,56 ms (`n = 1 000 000`), còn `set` nằm quanh 0,009 ms.

**Cách nghĩ để tự sửa:** một con số thời gian không kết luận được gì. Muốn so hai cách viết, hãy chạy trên **ba cỡ `n` tăng dần** và xem **hình dạng** đường cong; hoặc bỏ hẳn thời gian, dùng bộ đếm thao tác như ví dụ tổng hợp.

---

### 2. `in` trên list nằm trong vòng lặp — `O(n²)` vô hình

```python
# ❌ Cố ý sai: "có mỗi hai vòng for ngắn"
def da_dang(ds):
    ket, so_sanh = [], 0
    for x in ds:
        for y in ket:              # day chinh la `x not in ket`
            so_sanh += 1
            if y == x:
                break
        else:
            ket.append(x)
    return len(ket), so_sanh


ds = list(range(100))
print(da_dang(ds))                    # (100, 4950)
print(len(set(ds)), len(ds))          # 100 100
```

**Triệu chứng:** 100 dòng, 100 nhãn khác nhau → **4 950** phép so sánh. Bản dùng `set` nhìn mỗi dòng đúng một lần: **100** phép.

**Vì sao sai:** `if x not in ket` trông như một dòng, nhưng nó là một vòng quét toàn bộ `ket`. Nhân lên theo số dòng đã gom → tam giác `k(k−1)/2`.

**Cách nghĩ để tự sửa:** tìm mọi chỗ có `in`, `.index()`, `.count()` mà đối tượng là **list**. Danh sách kiểm tra trước khi code: "cấu trúc này có tra cứu bằng băm không, hay bằng quét?"

---

### 3. Đếm sai vòng lồng: nhân hay cộng?

```python
def moi_cap(n):
    """Mọi cặp (i, j) với i < j."""
    so = 0
    for i in range(n):
        for j in range(i + 1, n):
            so += 1
    return so


def hai_vong_ke_tiep(n):
    so = 0
    for _ in range(n):
        so += 1
    for _ in range(n):
        so += 1
    return so


print([moi_cap(n) for n in (10, 100, 1000)])          # [45, 4950, 499500]
print([hai_vong_ke_tiep(n) for n in (10, 100, 1000)])  # [20, 200, 2000]
```

**Triệu chứng:** `moi_cap` chạy **nửa** số phép của `n²` (499 500 so với 1 000 000) và người ta hay kết luận "vậy là `O(n²/2)`, đỡ hơn".

**Vì sao sai:** `n²/2` vẫn là `O(n²)` — bỏ hằng số 1/2 là chính định nghĩa ở mục 1.4. Ngược lại `hai_vong_ke_tiep` là `2n`, vẫn `O(n)`: **nối tiếp thì cộng, lồng nhau thì nhân**.

**Cách nghĩ để tự sửa:** viết tổng ra rồi mới kết luận: `Σ_i (n − i − 1) = n(n−1)/2`. Tổng có `n²` thì là `O(n²)` dù hệ số bao nhiêu đi nữa.

---

### 4. "Code tôi không có vòng lặp" ⇒ tôi `O(1)`

```python
# ❌ Cố ý sai: không thấy `for` nào cả
ds = list(range(1000))
print(sum(ds) > 0, max(ds) == 999, ds[1:] != [], bool(sorted(ds)[:2]))   # True True True True
```

**Triệu chứng:** một dòng, không `for`, nhưng làm **bốn** việc `O(n)`: `sum` quét hết, `max` quét hết, `ds[1:]` chép 999 phần tử, `sorted` sắp 1 000 phần tử.

**Vì sao sai:** hàm builtin là **hộp đen về chi phí, không phải về độ phức tạp**. Đã đo: `sorted(ds, key=f)` gọi `f` đúng `n` lần (tài liệu HOW TO nói rõ), tức bản thân nó đã là `O(n)` trước khi tính so sánh.

**Cách nghĩ để tự sửa:** với mỗi lời gọi hàm, hỏi "nó phải nhìn bao nhiêu phần tử?". Nếu không biết, đó là câu hỏi để tra tài liệu hoặc để đo — không phải để đoán.

---

### 5. Ghép chuỗi bằng `+` trong vòng lặp

```python
# ❌ Cố ý sai: "mỗi lần thêm một ký tự, rẻ mà"
def ghep_plus(n):
    s = ""
    chep = 0
    for _ in range(n):
        s = s + "x"
        chep += len(s)          # mỗi lần cộng là chép lại CẢ chuỗi
    return chep


def ghep_join(n):
    parts = ["x"] * n
    s = "".join(parts)
    return len(parts) + len(s)


print([ghep_plus(n) for n in (10, 100, 1000)])    # [55, 5050, 500500]
print([ghep_join(n) for n in (10, 100, 1000)])    # [20, 200, 2000]
```

**Triệu chứng:** theo **mô hình đếm ký-tự-bị-chép** mà chính hàm trên instrument (`chep += len(s)`), 1 000 lần nối `+` tiêu thụ **500 500** lượt chép ký tự — đúng `n(n+1)/2`. `join` chạm 2 000.

**Ba thứ phải tách rời nhau ở đây** (đây là chỗ hay bị nói tráo):

1. **Mô hình chi phí portable**: chuỗi bất biến, nên `s + "x"` về mặt ngữ nghĩa tạo một chuỗi mới chứa toàn bộ nội dung cũ; nếu mỗi lần cộng đều chép, tổng là `n(n+1)/2` = `O(n²)`. Các con số `55 / 5 050 / 500 500` là kết quả **của mô hình đếm này** (đo bằng bộ đếm trong code), không phải số lần CPython thực sự memcpy.
2. **Quan sát runtime trên CPython 3.11.9**: nối `+` 1 000 lần khoảng **0,1 ms**, 4 000 lần khoảng **0,5 ms** — gấp ~4,5 lần khi `n` gấp 4, tức **không** ra hình `n²` trên máy này, vì CPython có tối ưu cho mẫu hình `s = s + x` khi chuỗi chỉ còn một tham chiếu. Con số dao động vài chục % giữa các lần chạy; đó là hành vi của một implementation cụ thể, không phải cam kết của ngôn ngữ, và nó biến mất khi điều kiện refcount không còn đúng.
3. **Khuyến nghị kỹ thuật**: đừng lấy (2) làm lập luận về độ phức tạp thay cho (1). Khi ghép nhiều mảnh, vẫn dùng `"".join(parts)` — nó nói rõ ý định "tổng hợp một lần", không phụ thuộc tối ưu ẩn, và người đọc không phải đoán.

**Vì sao vẫn nên sửa:** không phải vì `+` chắc chắn chậm hơn trên mọi máy, mà vì chi phí của nó **phụ thuộc vào độ dài hiện tại** thay vì không đổi. Một operation mà giá tăng theo dữ liệu đã tích lũy thì không thể coi là `O(1)` trong bất kỳ bảng chi phí nào bạn viết ở mục 1.6.

**Cách nghĩ để tự sửa:** muốn tích lũy chuỗi trong vòng lặp thì tích lũy **list các mảnh** rồi `"".join(...)` một lần. Cùng một họ lỗi: `ds = ds + [x]` trong vòng lặp cũng chép cả list mỗi lần, trong khi `ds.append(x)` thì không.

---

### 6. Coi Big-O là án chung thân cho mọi cỡ dữ liệu

```python
# ❌ Cố ý sai: "O(n^2) bị cấm"
ds = ["NV0002", "NV0000", "NV0001"]
sap = sorted(ds)                    # O(n log n) - but n = 3
```

**Triệu chứng:** không có triệu chứng lúc chạy — chỉ có code bị viết phức tạp vô ích để tránh một hàm bậc cao trên dữ liệu mười phần tử.

**Vì sao sai:** đã đo ở ví dụ tổng hợp: hai cách đếm nhãn chênh nhau **2,2 lần** ở `n = 6` và **500,5 lần** ở `n = 1 000` với kịch bản nhãn mới liên tục. Ở `n` nhỏ, hằng số và độ đơn giản quyết định; Big-O trả lời câu hỏi *khi dữ liệu lớn*.

**Cách nghĩ để tự sửa:** hỏi "dữ liệu của bài toán này có thể lên tới bao nhiêu?" — câu trả lời `n ≤ 50` cho phép chọn cách dễ đọc nhất; câu trả lời "không chặn trên" thì bắt buộc phân tích bậc.

---

### 7. Quên trục bộ nhớ (và nhầm bộ nhớ theo dòng với theo nhãn)

```python
# 🔧 Hai hàm cùng O(n) thời gian, bộ nhớ phụ rất khác
def dem_theo_nhan(ds):
    dem = {}
    for x in ds:
        dem[x] = dem.get(x, 0) + 1
    return len(dem)


ds = ["a", "b", "a", "c", "b", "a"]
print(dem_theo_nhan(ds), len({x for x in ds}), len(ds[:]), len(sorted(ds)))   # 3 3 6 6
```

**Triệu chứng:** hàm trả `3` dù ăn vào 6 dòng.

**Vì sao sai (nếu không để ý):** thời gian của hai hàm đếm là `O(n)` theo **số dòng**, nhưng bộ nhớ phụ là `O(k)` theo **số nhãn phân biệt**. Hai đại lượng này chỉ tình cờ bằng nhau trong dữ liệu thử. 10 triệu dòng của 4 nhãn thì dict vẫn 4 khóa; 10 triệu đơn hàng khác nhau thì dict thành 10 triệu khóa và bạn hết RAM trước khi hết thời gian.

**Cách nghĩ để tự sửa:** viết riêng hai dòng cho một hàm: "thời gian: …", "bộ nhớ phụ: …". Và kiểm tra xem bộ nhớ phụ tăng theo **cái gì** — theo số dòng, theo số nhãn, hay không đổi.

---

### 8. Đọc `O(1)` trong tài liệu như một cam kết tuyệt đối

```python
# ❌ Cố ý sai: tin rằng "tra dict luôn O(1)" là bất kể điều gì
d = {i: i for i in range(100)}
print(len(d), type(hash(tuple([1, 2]))).__name__)   # 100 int
```

**Triệu chứng:** không có lỗi — đó là lý do mục này nằm ở bài phân tích.

**Vì sao sai:** `O(1)` của bảng băm là **trung bình**, với giả định hàm băm phân tán tốt; trường hợp xấu (rất nhiều khóa rơi vào cùng một vùng) vẫn là `O(n)` so sánh. Tương tự, tài liệu `collections.deque` nói các thao tác thêm/bớt ở hai đầu có "**approximately the same O(1) performance**" — chữ *approximately* là phần của tài liệu, không phải của người tóm tắt. Và những con số cấp phát vùng nhớ của `list` ở mục 1.8 là **quan sát CPython**, không phải đặc trưng ngôn ngữ.

**Cách nghĩ để tự sửa:** khi trích một con số phức tạp, ghi kèm điều kiện: *trung bình hay luôn luôn?*, *tính cho thao tác nào?*, *ngôn ngữ hứa hay đúng bản CPython đo được?*

---

### 9. Nhầm "amortized `O(1)`" với "mọi lần gọi đều rẻ"

```python
# 🔧 Đếm số lần đổi vùng nhớ khi append
import sys

ds, doi_vung = [], 0
truoc = sys.getsizeof(ds)
for i in range(64):
    ds.append(i)
    sau = sys.getsizeof(ds)
    if sau != truoc:
        doi_vung += 1
        truoc = sau
print(doi_vung, len(ds))   # 8 64
```

**Triệu chứng:** 64 lần `append` nhưng **8** lần phải chuyển vùng nhớ.

**Vì sao sai:** *amortized* nghĩa là chi phí của một lần chuyển vùng (phải chép `Θ(k)` phần tử) được **chia đều** cho Θ(k) lần ghi trước nó. Từng lần cụ thể vẫn có thể là `O(n)` — và với `list.pop(0)` thì **lần nào cũng** `O(n)` vì không có chuyện "thỉnh thoảng mới phải dời".

**Cách nghĩ để tự sửa:** phân biệt ba mức: *luôn luôn rẻ* (`ds[0]`), *trung bình rẻ* (tra bảng băm), *chia đều thì rẻ* (append). Chọn sai mức khi ước lượng là cách tạo ra những hệ thống "trên giấy `O(n)`, thực tế giật đều đặn".

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
