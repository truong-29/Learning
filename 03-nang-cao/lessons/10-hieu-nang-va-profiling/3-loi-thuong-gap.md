# Bài 10 — Lỗi thường gặp

> Track: Nâng cao (Advanced) · Bài 10

Chín lỗi dưới đây là chín cách **kết luận vượt quá phép đo**. Mọi số in ra là boolean hoặc số đếm; các con số thời gian chỉ xuất hiện dưới nhãn *quan sát trên máy soạn bài*.

---

### 1. Đo một lần rồi kết luận

```python
from timeit import repeat

lan = repeat("sum(range(2000))", number=100, repeat=5)
print(len(lan), all(x > 0 for x in lan), len(set(round(x, 9) for x in lan)) >= 1)
# 5 True True
```

**Triệu chứng:** "tôi chạy rồi, nó 0,8 ms" — một con số, một kết luận, không có lần thứ hai.

**Vì sao sai:** `repeat` trả **cả một list** chính vì các lần đo khác nhau khi máy có việc khác. Tài liệu hướng dẫn đúng hành vi ngược lại: *"...repeat the timing a few times and use the best time."* Lấy một phần tử của list là lấy **mẫu** rồi gọi nó là **đo**.

**Cách nghĩ để tự sửa:** nói ra `number` và `repeat` của bạn cùng lúc (đó là hai tham số khác nhau: số vòng trong một lần đo, và số lần đo). Kết luận chỉ nói về thứ bạn nhìn: cả list.

---

### 2. "`min()` là thời gian thật của hàm này"

```python
from timeit import repeat

lan = repeat("sum(range(2000))", number=100, repeat=5)
print(min(lan) <= max(lan), min(lan) > 0)     # True True
```

**Triệu chứng:** một con số được chép vào tài liệu thiết kế, rồi thành ngưỡng trong test.

**Vì sao sai:** `min()` là **cận dưới xấp xỉ** — lần ít bị nhiễu nhất *trên máy này, trong lúc này*. Nó không phải hằng số của code: đổi `number`, đổi dữ liệu vào, đổi bản Python, hay chỉ thêm tiến trình khác, là đổi.

**Cách nghĩ để tự sửa:** phát biểu bằng **quan hệ** ("bản B thấp hơn bản A trên cùng phép đo, cùng dữ liệu, cùng máy") hoặc bằng boolean; nếu cần một con số, gắn nhãn *quan sát* và nói rõ nó không phải điều kiện đúng/sai.

---

### 3. Dùng profiler làm cân: so Python với C bằng `cProfile`

```python
from cProfile import Profile

prof = Profile()
prof.enable()
sum(range(1000))                    # C function
dong = [x for x in range(1000)]     # Python loop
prof.disable()
print("da do:", len(prof.getstats()) > 0)     # da do: True
```

**Triệu chứng:** "hàm C nhanh gấp N lần vòng lặp Python, em đo profiler rồi".

**Vì sao sai:** tài liệu nói thẳng hệ quả này: *"the profilers introduce overhead for Python code, but not for C-level functions, and so the C code would seem faster than any Python one"*. Bạn không đo hai đối tượng bằng cùng một thước — bạn đo một bên **có** gắn thêm đồng hồ.

**Cách nghĩ để tự sửa:** profiler để **tìm chỗ** (tên hàm, số lần gọi,_cumulative_ tương đối giữa các hàm Python với nhau). Muốn so sánh tốc độ hai mảnh code, dùng `timeit` với cùng dữ liệu và nhiều lần đo.

---

### 4. Đọc `tottime` như thể nó đã gồm con, rồi cộng dồn hai nơi

```python
class Demo:
    def __init__(self):
        self.gia_tri = 0

    def cha(self):
        self.con()
        self.con()

    def con(self):
        self.gia_tri += 1


d = Demo(); d.cha()
print(d.gia_tri)                    # 2
```

**Triệu chứng:** "hàm cha tốn 0,9 s, hàm con tốn 0,5 s, vậy cha tự thân tốn 0,4 s" — đúng, nếu may mắn; và sai một cách hệ thống khi có ba tầng trở lên hoặc có đệ quy.

**Vì sao sai:** định nghĩa tài liệu: `tottime` là *"total time spent in the given function (**and excluding time made in calls to sub-functions**)"*, còn `cumtime` là *"the cumulative time spent in this and all subfunctions"*. Hai cột **không cùng loại**: một cái đã trừ con, một cái gồm con. Lấy `cumtime(cha) − cumtime(con)` không phải `tottime(cha)`.

**Cách nghĩ để tự sửa:** quyết định "hàm này tự thân đắt ở đâu" bằng `tottime`; quyết định "toàn bộ nhánh này đắt đến đâu" bằng `cumtime`. Và đọc cả hai cột của cùng một dòng thay vì chọn một.

---

### 5. Thấy `ncalls = 1` là kết luận "hàm này rẻ"

```python
def mot_lon(dong):
    return [x * x for x in dong]


print(len(mot_lon(range(100000))) == 100000)     # True
```

**Triệu chứng:** bảng xếp hạng `cumulative` để hàm A lên đầu, và bạn nói "A chỉ được gọi **1** lần mà".

**Vì sao sai:** `ncalls` nhỏ + `cumtime` đầu bảng = chính xác cái bạn cần biết: **một lần gọi nhưng bên trong làm rất nhiều việc** (hoặc gọi một helper hàng nghìn lần). `ncalls` là cột để *giải thích* `cumtime`, không phải để phủ định nó.

**Cách nghĩ để tự sửa:** đọc cặp (`ncalls`, `cumtime`) như một câu: "được gọi N lần, chiếm T tích lũy". N=1 và T lớn là một kết luận rất cụ thể: chỗ cần soi là **bên trong** hàm đó, không phải tần suất gọi nó.

---

### 6. Quên `setup` — hoặc tưởng `setup` chạy mỗi vòng

```python
from timeit import timeit

DEM = []


def setup():
    DEM.append(1)
    return "data = [1, 2, 3]"


timeit("len(data)", setup=setup(), number=1000)
print("so lan setup chay:", len(DEM))          # so lan setup chay: 1
```

**Triệu chứng:** hai chiều sai khác nhau: (a) dựng danh sách 100 000 phần tử ngay trong `stmt`, rồi "đo thuật toán" — bạn vừa đo cả việc dựng dữ liệu; (b) tin rằng setup chạy 1000 lần vì `number=1000`.

**Vì sao sai:** `setup` là miền riêng và chạy **một lần cho mỗi lần đo**, không cho mỗi vòng. Đã đo: `number=1000` nhưng setup chạy **1** lần cho một lời gọi `timeit`.

**Cách nghĩ để tự sửa:** dữ liệu vào đặt trong `setup` (hoặc `globals`), code cần đo đặt trong `stmt`. Và khi đổi `number`, đừng đổi luôn `repeat`: đó là hai trục khác nhau (số vòng / số lần đo).

---

### 7. `getsizeof` = dung lượng, hoặc `tracemalloc` = RAM của process

```python
import sys

trong = [list(range(200)) for _ in range(300)]
print(sys.getsizeof(trong) < sum(sys.getsizeof(x) for x in trong))   # True
```

**Triệu chứng:** "danh sách này tốn 2,7 KB" được chép vào tài liệu; hoặc "bật `tracemalloc` là đo được bộ nhớ tiến trình".

**Vì sao sai:** hai lỗi ngược nhau trên cùng một trục. `getsizeof` chỉ đếm phần **trực thuộc object** (Bài 05 đã gọi nó là phép đo nông — dòng in ở trên chính là bằng chứng: cái list nhỏ hơn tổng những thứ nó trỏ tới). `tracemalloc` thì chỉ theo dõi **allocation do Python thực hiện**: *"tracemalloc uses the domain `0` to trace memory allocations made by Python. C extensions can use other domains to trace other resources"* — nên nó không phải RSS, không gồm những gì C cấp phát ngoài domain đó.

**Cách nghĩ để tự sửa:** muốn *hình dạng* → `getsizeof` (so sánh hai object cùng kiểu). Muốn *ai đang cấp phát* → `tracemalloc.compare_to(..., "lineno")`. Muốn *toàn bộ* → công cụ hệ thống, nằm ngoài phạm vi bài này — và nói rõ là ngoài phạm vi, đừng gọi con số của hai công cụ kia là "bộ nhớ dùng".

---

### 8. Ngưỡng thời gian trong test

```python
from time import perf_counter

t0 = perf_counter()
sum(range(100000))
dt = perf_counter() - t0
print(dt > 0, dt < 10)     # True True   <- hai tuyen bo khong cung loai
```

**Triệu chứng:** CI đỏ vì `assert dt < 0.05`, trong khi thuật toán không đổi chút nào.

**Vì sao sai:** một phép đo **tuyệt đối** làm điều kiện đúng/sai thì gắn test với tải máy, bản Python, và đồng hồ của người chạy. Bài 11 (Track 02) đã dạy test kiểm **hành vi**; ở đây hành vi là "kết quả giống nhau", còn tốc độ là **quan hệ** giữa hai bản trên cùng phép đo.

**Cách nghĩ để tự sửa:** test assert `ket_qua_truoc == ket_qua_sau` và các bất biến (`len`, `sum`), **không** assert giây. Nếu thật sự cần theo dõi hiệu năng, để nó ở một phép đo có nhãn *observation* và không chặn merge bằng nó.

---

### 9. Đổi hai thứ một lúc (và tối ưu khi chưa đo)

```python
def truong_thanh(dong):
    bang = {}
    for ma in dong:
        bang[ma] = bang.get(ma, 0) + 1
    cache = {}                                   # (2) them cache
    return {k: v for k, v in sorted(bang.items())}     # (1) doi ca thu tu tra ve


dau_vao = ["b", "a", "b"]
ket_qua = truong_thanh(dau_vao)
print(list(ket_qua) == ["a", "b"], sum(ket_qua.values()) == 3)     # True True
```

**Triệu chứng:** "nhanh hơn rồi nhé" — và kết quả trả về đã đổi thứ tự, không ai để ý vì cả hai dòng print đều `True`.

**Vì sao sai:** hai thay đổi trong một lần sửa ("thêm cache" + "sắp xếp đầu ra") nghĩa là phép đo sau không quy được công cho ai; và thay đổi thứ tự là **đổi hành vi**, loại lỗi mà bước cuối của quy trình (1.1) tồn tại để bắt. Lưu ý: đoạn mã này **không raise gì cả** — nó chỉ im lặng đổi hợp đồng, nên không thể dựa vào "chạy không lỗi" làm bằng chứng.

**Cách nghĩ để tự sửa:** trước khi đổi, ghi lại output của bản cũ bằng một phép so sánh thật (không phải `print` rồi nhìn): `assert dict_cu == dict_moi` cho cùng dữ liệu, và nếu thứ tự là một phần hợp đồng thì so cả `list(dict)`. Mỗi lần chỉ đổi một thứ; đo; rồi mới đổi cái tiếp theo.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
