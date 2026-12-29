# Bài 10 — Kiến thức cơ bản

> Track: Nâng cao (Advanced) · Bài 10
> Nguyên tắc của cả bài: **không có con số thời gian nào trong transcript**. Mọi số in ra là boolean, tên hàm, hoặc số đếm. Time/giây chỉ xuất hiện dưới nhãn *quan sát trên máy soạn bài*.

## 📖 1. Kiến thức cơ bản

### 1.1. Quy trình sáu bước — và nó là nội dung, không là phần dẫn

```text
measure  →  locate bottleneck  →  form hypothesis  →  change ONE thing
        →  measure again  →  verify behaviour unchanged
```

Hai chỗ dễ bỏ nhất trong chuỗi này là hai chỗ quan trọng nhất:

- **`change ONE thing`**: đổi hai thứ cùng lúc thì kết quả (dù nhanh lên) không dạy bạn gì — bạn không biết cái nào có công.
- **`verify behaviour unchanged`**: tối ưu làm đổi kết quả là **bug**, không phải "nhanh hơn". Bài này luôn kiểm bằng so sánh output, không bằng mắt.

Và lý do bài này không dạy "mẹo tăng tốc": mẹo chỉ đúng khi bạn đã biết *điểm nghét nằm đâu*. Không có phép đo, mọi mẹo là phỏng đoán — và phỏng đoán thì Bài 01 đã dạy cách nghi ngờ từ lâu.

### 1.2. `timeit`: đo một mảnh code, không đo cả thế giới

```python
from timeit import repeat

kq = repeat("sum(range(1000))", number=200, repeat=5)
print(len(kq), all(x > 0 for x in kq), max(kq) >= min(kq), min(kq) < max(kq))   # 5 True True True
```

Bốn điều đã đo, tương ứng bốn quy tắc:

1. `repeat` trả **một list có `repeat` phần tử** — tài liệu: *"This is a convenience function that calls the timeit() repeatedly, returning a list of results."* Bạn **nhìn cả list**, không lấy một số rồi kết luận.
2. Các lần đo **không giống nhau** (`min < max`). Tài liệu giải thích tại sao và nên làm gì: *"measurements can be affected by other programs running on the same machine, so the best thing to do when accurate timing is necessary is to repeat the timing a few times and use the best time."*
3. **"best time" ≠ "thời gian thật"**. `min()` là một *cận dưới xấp xỉ ít bị nhiễu nhất trên máy này, lúc này* — không phải hằng số của code, không phải thứ để assert. Hai câu sau là hai câu khác nhau: "lần nhanh nhất là X" (mô tả phép đo) và "code này chạy X" (tuyên bố phổ quát).
4. `setup` **không nằm trong vùng đo**, và chạy **một lần cho mỗi lần đo**, không cho mỗi vòng lặp. Đã đo: với `number=1000` và ba lần đo, phần setup chạy đúng **3** lần; và nếu stmt dùng biến chỉ có trong setup mà bỏ setup đi thì `NameError` — chứng tỏ setup là một miền riêng.

GC cũng là một phần của cơ chế, không phải chi tiết bên lề: tài liệu nói rõ *"By default, timeit() temporarily turns off garbage collection during the timing."* Đã đo bằng cách gọi `gc.isenabled()` **từ bên trong** vùng đo: kết quả là `[False]`, và sau phép đo thì `gc.isenabled()` lại `True`. Hệ quả thực dụng: nếu bạn đo code kích hoạt vòng GC lớn, `timeit` đang đo một thế giới hơi khác thế giới thật của bạn.

`Timer.autorange()` là công cụ chọn **số vòng** chứ không phải chọn **kết luận**: tài liệu — *"calls timeit() repeatedly so that the total time >= 0.2 second, returning the eventual (number of loops, time taken for that number of loops)"*. Đã đo: trả về `(số_vòng, thời_gian)` với `số_vòng > 0` và tổng thời gian `>= 0.2`. Nó tồn tại để bạn khỏi đoán `number` — đó là toàn bộ việc nó làm.

CLI `python -m timeit -n 1000 -r 5 "sum(range(1000))"` có thật và tiện khi thử nhanh, nhưng bài này **không** coi nó là một nhánh giáo trình riêng: cùng một hợp đồng (nhiều lần, nhìn cả list), một cách gọi.

### 1.3. `cProfile` + `pstats`: máy chỉ đường, không phải cân

Quy trình chuẩn, đúng thứ tự:

```python
from cProfile import Profile
from pstats import Stats

prof = Profile()
prof.enable()
# ... workload_that_co_nhieu_ham ...
prof.disable()

Stats(prof).strip_dirs().sort_stats("cumulative").print_stats(10)
```

Ba cột phải đọc đúng, theo nguyên văn tài liệu:

| Cột | Tài liệu định nghĩa | Đọc sai phổ biến |
|---|---|---|
| `ncalls` | *"for the number of calls"* | coi nó như "độ đắt" |
| `tottime` | *"total time spent in the given function (and excluding time made in calls to sub-functions)"* | cộng `tottime` của cha và con rồi nhân đôi |
| `cumtime` | *"the cumulative time spent in this and all subfunctions (from invocation till exit)"* | tưởng nó là thời gian "của riêng hàm này" |

Hai chi tiết hay gặp trong output thật:

- Dòng có `ncalls` dạng `3/1`: tài liệu — *"the function recursed. The second value is the number of primitive calls and the former is the total number of calls"*. Không recurse thì chỉ in một số.
- **Profiler không phải cái cân.** Tài liệu nói thẳng: *"The profiler modules are designed to provide an execution profile for a given program, not for benchmarking purposes (for that, there is `timeit` for reasonably accurate results). This particularly applies to benchmarking Python code against C code: the profilers introduce overhead for Python code, but not for C-level functions, and so the C code would seem faster than any Python one."* Đây là lý do bài này **cấm** kết luận "`len` nhanh gấp N lần vòng lặp Python" từ số liệu profiler: bạn đang so hai đối tượng chịu ảnh hưởng khác nhau của chính công cụ đo.

Đo thật trên một workload bốn hàm (một hàm được gọi trong vòng lặp 400 lần):

```text
ham duoc goi trong bao cao: ['chay', 'diem_nang', 'chuan_hoa', 'dem_ky']
xep theo cumulative -> hang dau: chay
diem_nang: tottime = 0.143  cumtime = 0.642   -> cumtime >= tottime: True
ncalls cua chuan_hoa: 401
```

Ba con số an toàn để nói: **tên hàm**, **số lần gọi** (`401`), **quan hệ** `cumtime >= tottime`. Hai con số không an toàn để *so sánh giữa các máy*: `0.143` và `0.642` — chúng chỉ có nghĩa trong cùng một lần chạy, và được đưa ra ở đây chỉ để minh họa cách đọc cột.

`pstats` còn nhiều thứ (`runctx`, `dump_stats`, `print_callers`, `SortKey`, …) — bài này **không** dùng; xem mục 1.7.

### 1.4. `tracemalloc` và `sys.getsizeof`: hai câu hỏi khác nhau

Bài 05 đã chỉ ra rằng `getsizeof` là phép đo **nông**. Bài 10 đo thêm một ca minh họa cho chính cái nông đó: `sys.getsizeof` của một list chứa 20 000 chuỗi chỉ báo `173 016`, trong khi riêng tổng độ dài nội dung của các chuỗi đã là `5 333 400` — tức `getsizeof(object)` **nhỏ hơn** tổng những thứ nó trỏ tới (số liệu của một lần chạy trên máy soạn bài, không phải hằng số).

`tracemalloc` trả lời câu khác hoàn toàn. Tài liệu: *"The tracemalloc module is a debug tool to trace memory blocks allocated by Python."* Flow tối thiểu:

```python
import tracemalloc

tracemalloc.start()
snap_truoc = tracemalloc.take_snapshot()
giu = [list(range(200)) for _ in range(300)]          # DONG_NGUON nay se xuat hien
current, peak = tracemalloc.get_traced_memory()
snap_sau = tracemalloc.take_snapshot()
so_sanh = snap_sau.compare_to(snap_truoc, "lineno")
tracemalloc.stop()

print(current > 0, peak >= current, sum(s.size_diff for s in so_sanh) > 0)   # True True True
```

Bốn điều đã đo: `current > 0`; `peak >= current` (tài liệu định nghĩa `get_traced_memory()` trả *"(current: int, peak: int)"* — peak là *cực đại đã chạm*, không phải mức hiện tại); **tổng delta dương**; và nhóm thống kê lớn nhất trỏ đúng **dòng source** đã cấp phát — trong `do_dan.py`, `str(so_sanh[0])` mang tên file **đang chạy** và dòng của nó (kiểm bằng `os.path.basename(__file__)`, không bằng một cái tên cứng).

Giới hạn phải nói trước khi ai đó dùng nó như `top`:

- Nó theo dõi **allocation do Python thực hiện**. Tài liệu về domain: *"tracemalloc uses the domain `0` to trace memory allocations made by Python. C extensions can use other domains to trace other resources."* → **không phải RSS của process**, không phải "toàn bộ bộ nhớ máy đang dùng cho tiến trình này".
- Nó **có overhead**: *"Storing more frames increases the memory and CPU overhead of the tracemalloc module."* Đây là lý do `tracemalloc.start(10)` không phải "bật 10 lần mạnh hơn" mà là *chụp nhiều frame hơn để đọc traceback — và trả thêm giá*.

Và nguyên tắc của cả bài áp dụng luôn ở đây: **không có ngưỡng byte nào trong bài tập**. "Delta dương", "dòng source xuất hiện", "peak ≥ current" là những phát biểu đúng trên mọi máy; "hàm này tốn 2,1 MB" thì không.

### 1.5. Bốn đích tối ưu, mỗi đích một bằng chứng

| Đích | Triệu chứng đo được | Cách sửa (không đổi hành vi) | Bài nào đã cho công cụ |
|---|---|---|---|
| **1. Thuật toán / cấu trúc dữ liệu** | `ncalls` của một hàm helper = **401** cho 400 vòng lặp; vòng lồng `O(n·m)` | đổi cấu trúc tra (`set`/`dict`) — không đổi số lượng việc | Bài 01 (Big-O), Bài 03 (search/sort), Bài 04 (dict/set) |
| **2. Vật hóa lặp lại** | `list(d)` xuất hiện **trong** thân vòng lặp | dùng `in` trực tiếp trên dict, hoặc dựng list một lần | Bài 05 (ranh giới vật hóa) |
| **3. Việc bị tính lại** | cùng một giá trị được tính ở cả hai nhánh | tính một lần, lưu vào biến cục bộ | Bài 02 (memo — nhưng **không** dạy lại ở đây) |
| **4. Cấp phát không cần thiết** | `tracemalloc` chỉ một dòng cấp phát chiếm phần lớn delta | sinh dữ liệu (generator) hoặc tái dùng buffer | Bài 05 (pipeline chặn bộ nhớ) |

Cả bốn đều **không phải mẹo cú pháp**. Chúng là bốn cách "làm ít việc hơn", và mỗi dòng trong bảng đều chỉ vào một bài trước — đây chính là chỗ Bài 01/03/04/05 quay lại có ích nhất.

Một ví dụ đo được cho đích 1+2, với `timeit.repeat` (nhìn cả list, không kể giây):

```python
from timeit import repeat

DONG = [f"kh-{i % 40}" for i in range(4000)]


def cham(dong):
    ket = {}
    for ma in dong:
        if ma in list(ket):                 # vat hoa moi vong
            ket[ma] += 1
        else:
            ket[ma] = 1
    return ket


def nhanh(dong):
    ket = {}
    for ma in dong:
        ket[ma] = ket.get(ma, 0) + 1        # mot dict, khong vat hoa
    return ket


print(len(cham(DONG)), len(nhanh(DONG)), cham(DONG) == nhanh(DONG))   # 40 40 True
```

Dòng in ra là **bằng chứng hành vi không đổi** (40 khóa, hai dict bằng nhau). Cái *nhanh hơn* là quan sát trên máy soạn bài; cái *đúng như cũ* mới là điều kiện.

### 1.6. Caching: chỉ là một ứng dụng dưới profiler

Không dạy lại memoization ở đây (Bài 02 đã làm). Điều bài này thêm: **cache là một quyết định đo được**, không phải Reflex. Thêm `dict` cache vào một hàm nghĩa là: nhớ thêm state, đổi profile bộ nhớ (`tracemalloc` sẽ chỉ ra dòng cấp phát của cache), và đổi chi phí mỗi lần gọi. Dùng profiler để xem hàm nào đáng cache; dùng `tracemalloc` để xem cache đắt đến đâu; rồi **kiểm hành vi không đổi** bằng cách so output như mục 1.5.

### 1.7. Bảng dụng cụ — và danh sách để dành

| Câu hỏi | Dụng cụ | Không dùng cái này |
|---|---|---|
| Mảnh code này mất bao lâu, dao động ra sao? | `timeit.repeat` (nhìn cả list) | `cProfile` |
| Trong cả chương trình, **chỗ nào** ngốn thời gian? | `cProfile` + `pstats.sort_stats("cumulative")` | kết luận so sánh Python↔C |
| Ai gọi hàm này, bao nhiêu lần? | cột `ncalls`, `cumtime` | — |
| Dòng nào cấp phát? | `tracemalloc` + `compare_to("lineno")` | `sys.getsizeof` đơn lẻ |
| Object này *tự nó* to cỡ nào? | `sys.getsizeof` (nông) | suy ra dung lượng cả cụm |
| Code có đúng như trước không? | so output / test bất biến | nhìn log rồi tin |

**Bài này không dùng** (để dành, không cần cho bài tập): `pstats` nâng cao (`runctx`, `create_stats`, `dump_stats`, `print_callers`, `print_callees`, `SortKey`), subclass của `profile`, `sys.setprofile`, `tracemalloc` nâng cao (`Filter`, `Domain`, `reset_peak`, cấu hình traceback sâu, biến môi trường `TRACEMALLOC`), CLI `python -m timeit` làm nhánh giáo trình riêng, nội bộ GC, `asyncio`/threading (chuyện của Bài 06–07).

Sợi dây nối ba bài cuối: Bài 08 hỏi *có đáng thêm hình thức không*, Bài 09 giải thích *mỗi dấu chấm đắt ở chỗ nào về cơ chế*, và Bài 10 đưa cho bạn cái thước để biến cả hai thành quyết định có bằng chứng. Một `__getattribute__` chặn mọi thứ (mục 1.7 của Bài 09) giờ không còn là "nghe có vẻ chậm" — Bài tập Khó 2 của chính bài đó bắt bạn đếm xem nó còn ăn thêm những truy cập nội bộ nào.
