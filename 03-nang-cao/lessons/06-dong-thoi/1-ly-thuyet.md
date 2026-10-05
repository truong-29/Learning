# Bài 06 — Kiến thức cơ bản

> Track: Nâng cao (Advanced) · Bài 06
> Mọi con số thời gian và mọi kết quả "mất bao nhiêu phép đếm" trong bài này là **quan sát trên CPython 3.11.9 / Windows 10 / 8 logical CPU / máy soạn bài**. Chúng không phải cam kết của ngôn ngữ, và cũng không phải thứ bạn phải nhớ.

## 📖 1. Kiến thức cơ bản

### 1.1. Hai câu hỏi dễ bị gộp làm một

| Câu hỏi | Tên | Thuộc về |
|---|---|---|
| "Nhiều việc đang **dang dở** cùng lúc?" | **đồng thời** (concurrency) | cấu trúc chương trình — cách bạn xếp việc |
| "Nhiều việc đang **chạy** trên nhiều nhân cùng lúc?" | **song song** (parallelism) | phần cứng + cách runtime đặt việc lên nhân |

Một chương trình async của bài sau là đồng thời nhưng (thường) một luồng thực thi. Một `Pool(8)` tính tám hàm khác nhau là cả hai. Gộp hai khái niệm này là nguồn của mọi phán quyết sai kiểu "dùng thread cho nhanh".

### 1.2. Việc của bạn thuộc loại nào

```python
def viec_io(name):          # chờ: đọc file, gọi API, đọc socket
    time.sleep(0.2)         # giả lập chờ
    return name.upper()


def viec_cpu(i):            # tính: không chờ ai cả
    tong = 0
    for k in range(300_000):
        tong += k * k
    return tong % 7
```

Chìa khóa là **trong lúc chờ, có ai cần CPU không**. Việc `sleep`/đọc đĩa/đọc mạng: không. Việc vòng lặp `for`: có, và nó cần đúng một cái bàn tính. Toàn bộ quyết định thread-vs-process ở mục 1.8 suy ra từ hai dòng này.

### 1.3. Thread: API tối thiểu của bài này

Chỉ bốn thứ: `threading.Thread`, `start()`, `join()`, và `threading.Lock`.

```python
import threading

kq = set()
khoa = threading.Lock()


def cong_viec(i):
    with khoa:
        kq.add(i * i)


may_moc = []
for i in range(5):
    t = threading.Thread(target=cong_viec, args=(i,))
    t.start()
    may_moc.append(t)
for t in may_moc:
    t.join(timeout=10)
print([t.is_alive() for t in may_moc], sorted(kq))   # [False, False, False, False, False] [0, 1, 4, 9, 16]
```

Bốn điều cần đọc kỹ:

1. `start()` **không chờ** việc xong; nó xin cho việc bắt đầu. Người chờ là `join()`.
2. Tài liệu: *"`join()` … blocks the calling thread until the thread whose `join()` method is called terminates"*, và *"As `join()` always returns `None`, you must call `is_alive()` after `join()` to decide whether a timeout happened"*. Vì vậy `join(timeout=…)` + kiểm `is_alive()` là cách thoát an toàn — **đừng bao giờ `join()` trần trong code có nguy cơ treo**.
3. `join()` trên chính thread đang chạy raise `RuntimeError`; `join()` trước khi `start()` cũng là lỗi.
4. **Không có thứ tự in ấn nào được bảo đảm.** Kết quả ở đây là `set` và `sorted` — tức *tập hợp*, không phải *dãy*. Đó là cách đúng để kiểm chứng program đa luồng (và cũng là cách đề bài này sẽ kiểm bạn).

### 1.4. Vì sao thread nguy hiểm: chúng nhìn chung một thế giới

Thread trong cùng một tiến trình chia sẻ **toàn bộ** object của tiến trình đó. Không serialize, không copy — đó là lợi thế (truyền dữ liệu lớn miễn phí) và cũng là cái bẫy.

Xét ba dòng quen thuộc:

```python
dem = 0
...
dem += 1          # ĐỌC  ->  CỘNG  ->  GHI
```

`dem += 1` trông là một thao tác, nhưng ở tầng thi hành nó là ba bước: đọc giá trị hiện tại, tính giá trị mới, ghi giá trị mới. Hai thread **cài răng lược** như sau là đủ:

| Bước | Thread 1 | Thread 2 | `dem` |
|---|---|---|---:|
| 1 | đọc `dem` → 5 | — | 5 |
| 2 | — | đọc `dem` → 5 | 5 |
| 3 | tính `5 + 1` = 6 | — | 5 |
| 4 | — | tính `5 + 1` = 6 | 5 |
| 5 | ghi `dem = 6` | — | 6 |
| 6 | — | ghi `dem = 6` | **6** |

Sáu bước, hai lần tăng, kết quả 6 — **một lần tăng đã bay hơi**, không exception, không log. Đây là *race condition*: kết quả phụ thuộc **thứ tự interleaving** của các bước, không phụ thuộc code.

Chứng minh của bài này là cái bảng trên, **không phải** "chạy là thấy sai". Chạy chỉ là minh họa:

```python
# 4 thread x 20 000 vong, moi vong: doc -> time.sleep(0) -> ghi
# 6 lan chay tren may so bai, 6 ket qua khac nhau:
#   20 081 | 20 000 | 20 086 | 20 098 | 20 072 | 20 002
#   (ky neu khong mat: 80 000  ->  lan mat it nhat: 59 902 phep tang)
```

Và đây là chỗ phải thành thật: khi vòng lặp **không** có `time.sleep(0)` (tức không tự mở cửa sổ lập lịch), cả 5 lần chạy 800 000 phép đếm trên máy này đều cho đúng `800000`. Không mất gì cả. Điều đó **không** có nghĩa là không có race — nó chỉ có nghĩa là bộ lập lịch của CPython (`sys.getswitchinterval()` mặc định `0.005` s) ít khi cắt đúng giữa ĐỌC và GHI. Một chương trình đúng phải đúng **với mọi** interleaving có thể, không phải với interleaving mà máy bạn tình cờ chọn.

### 1.5. GIL, nói cho đúng phạm vi

Trên **CPython 3.11**, tài liệu ghi: *"CPython implementation detail: In CPython, due to the Global Interpreter Lock, only one thread can execute Python code at once (even though certain performance-oriented libraries might overcome this limitation)."*

Đọc cho đúng ba lớp nghĩa:

1. **Không phải** "thread không bao giờ chạy cùng lúc": các thread vẫn tồn tại song song, vẫn chờ I/O song song, và code giải phóng GIL (phần lớn C extension, và các phép chờ) vẫn chạy song song thật.
2. **Không phải** "Python không dùng được nhiều nhân": tài liệu khuyên *"If you want your application to make better use of the computational resources of multi-core machines, you are advised to use `multiprocessing`"* — với **pure-Python CPU-bound work** trên CPython, nhiều tiến trình thường là đường đi tới nhiều nhân.
3. **Không phải** định luật vật lý: đây là đặc điểm implementation của CPython. Một interpreter khác (hoặc CPython free-threaded ở bản tương lai) có luật khác — đó là lý do mọi phát biểu GIL trong bài này đều đóng khung *"trên CPython 3.11"*.

Đo được, để bạn không đoán: 8 việc `viec_cpu` chạy tuần tự và chạy bằng 8 thread cho thời gian **như nhau** (máy soạn bài: `0.16s` và `0.16s`, tức ~20 ms mỗi việc ở cả hai bên). Không tăng tốc, không tai nạn — chỉ là GIL + một bàn tính.

### 1.6. Lock: không làm code nhanh hơn, làm bất biến đúng

```python
import threading
import time

SO_VIEC = 20_000
KHOA = threading.Lock()


def tang_co_khoa(so_chung):
    for _ in range(SO_VIEC):
        with KHOA:                 # == KHOA.acquire() / try / finally KHOA.release()
            tam = so_chung["dem"]
            time.sleep(0)
            so_chung["dem"] = tam + 1


if __name__ == "__main__":
    so = {"dem": 0}
    may_moc = [threading.Thread(target=tang_co_khoa, args=(so,)) for _ in range(4)]
    for t in may_moc:
        t.start()
    for t in may_moc:
        t.join(timeout=60)
    print(so["dem"], so["dem"] == 4 * SO_VIEC)     # 80000 True
```

Tài liệu cho biết `Lock` có *"two basic methods, `acquire()` and `release()`"*, `acquire()` sẽ *"blocks until a call to `release()` in another thread changes it to unlocked"*, và *"with some_lock:"* tương đương `acquire()` + `try/finally: release()`. Cái cuối này quan trọng về an toàn: exception bên trong khối `with` vẫn nhả lock.

Ba phát biểu đúng và một phát biểu sai thường gặp:

- Đúng: **Lock biến ba bước thành một đoạn không bị chen** — nó bảo vệ *bất biến* ("`dem` bằng số phép tăng đã hoàn thành").
- Đúng: đã đo — với `time.sleep(0)` ở giữa, bản có Lock cho **80 000** ở cả 3 trial, trong khi bản không khóa cho các số khác nhau và nhỏ hơn nhiều.
- Đúng: Lock có giá. Vùng được bảo vệ trở thành tuần tự; nếu bạn khóa cả vòng lặp lớn, bạn chỉ còn một thread chạy có ích.
- **Sai**: "thêm Lock là hết race". Lock chỉ có tác dụng khi **mọi** chỗ chạm vào dữ liệu đều lấy cùng một lock. Hai hàm cùng sửa `CACHE` mà một hàm quên `with` thì vẫn hỏng như thường.

### 1.7. `queue.Queue` — không phải `deque` có mùi thread

Bài 04 đã dùng `collections.deque` làm hàng đợi. Đây là một thứ khác, cùng tên "queue" nhưng khác nghề:

| | `collections.deque` | `queue.Queue` |
|---|---|---|
| Dùng cho | một luồng, cấu trúc dữ liệu | nhiều luồng, kênh liên lạc |
| Hợp đồng phối hợp giữa các luồng | **không có hợp đồng chờ**: từng phép ở hai đầu thì thread-safe (xem câu tài liệu bên dưới), nhưng `deque` không bao giờ *chờ giúp bạn* — không `timeout`, không exception báo "đã chờ mà không có gì" | có sẵn: khóa + chờ + tín hiệu rỗng/đầy — tài liệu: *"The `Queue` class in this module implements all the required locking semantics."* |
| Lấy phần tử | `popleft()` (đầu) hoặc `pop()` (cuối) | `get()` — không có khái niệm "đầu" cho consumer |
| Rỗng thì | `IndexError: pop from an empty deque` (đã đo cho cả `popleft()` và `pop()`) | `get()` chờ; với `timeout` thì raise `queue.Empty` |
| Xóa theo chỉ số | **không có**: `deque().pop(0)` → `TypeError: deque.pop() takes no arguments (1 given)` | không phải việc của queue |
| Chèn đầu/cuối | `O(1)` hai đầu | FIFO: *"In a FIFO queue, the first tasks added are the first retrieved."* |

Chữ "thread-safe" ở hàng thứ hai có phạm vi **rạch ròi**, và đây là chỗ hay bị đọc quá tay. Tài liệu: *"Deques support thread-safe, memory efficient appends and pops from either side of the deque with approximately the same O(1) performance in either direction."* — tức điều được bảo đảm là **từng phép thêm/bớt ở đầu**, không phải **cả đoạn code** bạn viết xung quanh chúng. Hai dòng `x = d[0]` rồi `d.popleft()` là **hai** thao tác, không phải một giao dịch; giống hệt bài học ĐỌC–TÍNH–GHI ở mục 1.4. Vì vậy: `deque` không "không an toàn", và cũng không phải `Queue` chỉ là `deque` có khóa — cái `Queue` bán thêm là **ngữ nghĩa chờ** (blocking, `timeout`, `Empty`/`Full`) cho producer/consumer, thứ mà một cấu trúc dữ liệu không có.

Hai họ API khác nhau ngay ở câu lệnh lấy phần tử, và đó không phải chuyện chính tả: `list` có `pop(0)` **theo chỉ số** (`list().pop(0)` → `IndexError: pop from empty list`), còn `deque` chỉ xóa ở **hai đầu** — tài liệu nói vì sao: *"Indexed access is O(1) at both ends but slows to O(n) in the middle. For fast random access, use lists instead."*

```python
import queue

h_doi = queue.Queue()
h_doi.put("hd-1")
print(h_doi.get(timeout=5))            # hd-1
try:
    h_doi.get(timeout=0.2)
except queue.Empty:
    print("rong -> Empty")             # rong -> Empty
```

Tài liệu mô tả `get(..., timeout)`: *"If timeout is a positive number, it blocks at most timeout seconds and raises the `Empty` exception if no item was available within that time."* — đây chính là công cụ **chống treo** của bài này: đừng `get()` vô hạn trong code cần thoát.

### 1.7.1. Hàng đợi có trần: `maxsize` và `queue.Full`

`Queue(maxsize=n)` với `n` dương là hàng đợi **chặn số phần tử đang chờ**. Tài liệu: *"maxsize is an integer that sets the upperbound limit on the number of items that can be placed in the queue. Insertion will block once this size has been reached, until queue items are consumed. If maxsize is less than or equal to zero, the queue size is infinite."*

Hệ quả trực tiếp: khi hàng đợi đầy, `put()` của producer **tự chậm lại** cho tới khi consumer lấy bớt. Hiệu ứng "người tiêu dùng ghìm tốc độ người phát việc" đó có tên là **backpressure** (áp suất ngược từ phía tiêu thụ) — bài này gọi tên nó một lần ở đây, và chỉ ở đây. Muốn biết ngay thay vì chờ, dùng `put(..., timeout=…)` hoặc `put(..., block=False)` và bắt `queue.Full` — người anh em ngược chiều của `queue.Empty`:

```python
import queue

q = queue.Queue(maxsize=1)
q.put("hd-1")
print(q.full())                         # True
try:
    q.put("hd-2", timeout=0.2)
except queue.Full:
    print("day -> Full")                # day -> Full
```

`Queue()` không tham số có `maxsize=0`, tức **không trần**: đã đo `Queue().full()` → `False` ngay cả khi đã put, nên "hàng đợi của tôi đầy chưa" chỉ là câu hỏi có nghĩa khi bạn tự đặt trần.

Và một bug thật, đã gặp ngay khi viết ví dụ tổng hợp: **một sentinel cho hai consumer** thì một consumer ngồi chờ tới timeout và chết bằng `queue.Empty` trong thread của nó (đã quan sát). Cách sửa: đếm cho đúng — bao nhiêu người nhận thì bấy nhiêu tín hiệu kết thúc.

### 1.8. Process: một thế giới riêng, có phí cầu đường

```python
import multiprocessing as mp

DANH_SACH_CHA = ["cha"]


def con_sua_ban_rieng(danh_sach):
    danh_sach.append("be")


if __name__ == "__main__":
    p = mp.Process(target=con_sua_ban_rieng, args=(DANH_SACH_CHA,))
    p.start()
    p.join(timeout=30)
    print(p.exitcode, DANH_SACH_CHA)      # 0 ['cha']
```

Bốn bài học đo được từ đúng bốn giá trị in ra:

1. **`DANH_SACH_CHA` không đổi.** Tiến trình con có interpreter và vùng nhớ riêng; object nó nhận được là **bản sao do pickle tạo ra**, không phải object của cha. Đây là điểm khác biệt thiết kế với thread — và là lý do tài liệu không coi fork-COW là "shared memory" cho mục đích lập trình.
2. **`exitcode == 0`** khi `run()` kết thúc bình thường; **`None`** khi chưa terminate (đã kiểm: in trước `join()` ra `None`); **`1`** khi con raise exception không bắt được (đã kiểm — traceback in ra stderr của con, cha vẫn chạy tiếp); negative nếu bị tín hiệu giết.
3. **Windows chỉ có `spawn`.** Đã đo: `get_all_start_methods()` → `['spawn']`. Tài liệu: *"On Windows only 'spawn' is available"*, và spawn là mặc định trên Windows/macOS. Hệ quả trực tiếp: con phải **import lại module của bạn**, nên (a) mọi thứ đặt ở cấp module sẽ chạy lại trong con, và (b) code tạo process phải nằm trong `if __name__ == "__main__":` — nếu không, con import lại và lại spawn tiếp, một cái máy sinh con vô hạn. Tài liệu nói ngắn gọn: *"Functionality within this package requires that the `__main__` module be importable by the children."*
4. **Target phải pickle được, và là hàm cấp module.** Đã đo hai kiểu thất bại:

```python
import pickle

try:
    pickle.dumps(lambda: 1)
except Exception as e:
    print(type(e).__name__)                    # PicklingError
```

(``mp.Process(target=lambda: …)`` báo đúng lỗi trên ở phía cha, qua cùng một con đường pickle.)

(Phần `0x…` là địa chỉ bộ nhớ, **thay đổi mỗi lần chạy** — đừng bao giờ chép nó vào tài liệu như một transcript.) Còn hàm định nghĩa **bên trong** khối `__main__` thì cha không báo gì; con chết khi unpickle:

```python
# trong con:  AttributeError: Can't get attribute 'ham_cuc_bo' on <module '__mp_main__' from '...'>
# o cha:      p.join() xong -> p.exitcode == 1
```

Hai bài học thực chiến: **mọi target là hàm cấp module**, và **luôn kiểm `exitcode` sau `join()`** — nếu không, một con chết âm thầm vẫn trông như "chạy xong".

### 1.9. `Pool.map`: một ý tưởng duy nhất

Khi có **nhiều input** cho **cùng một hàm**, `Pool.map` là hình co lại của bài toán: chia việc, gom kết quả.

```python
import multiprocessing as mp
import time

HO_SO = ["a.pdf", "b.pdf", "c.pdf", "d.pdf"]


def con_lam_viec(name):
    time.sleep(0.05)
    return name.upper()


if __name__ == "__main__":
    with mp.Pool(4) as bo:
        print(bo.map(con_lam_viec, HO_SO))     # ['A.PDF', 'B.PDF', 'C.PDF', 'D.PDF']
```

Đã đo hai điều: kết quả **theo thứ tự input**, kể khi các việc *hoàn thành* theo thứ tự khác (dữ liệu thử: cho mỗi việc ngủ **ngược** với chỉ số — `Pool.map` vẫn trả `[0, 1, 2, …, 7]`). Đó là điểm phân biệt với `imap_unordered`, mà bài này **không** dùng.

Hai giới hạn phải nói trước khi bạn yêu nó:

- `map` **gom toàn bộ kết quả vào một list** trong RAM cha — với kết quả lớn, đó là vật hóa (Bài 05 vừa dạy bạn nhận ra chỗ này).
- Có **phí khởi động + serialize**: 16 việc CPU nhỏ trên máy này mất `0.45s` tuần tự và `0.35s` với `Pool(4)` — gấp chưa tới 1,5 lần dù có 4-8 nhân, vì mỗi worker là một Python mới phải dựng lên. Với việc nhỏ, process pool **thua** là bình thường, không phải lỗi.

### 1.10. Chọn theo hình dạng công việc

| Tình huống | Đường đi | Vì sao |
|---|---|---|
| Nhiều việc chờ (file/mạng), giữ trong một tiến trình | `Thread` + `join(timeout=…)` | chờ là chính, GIL không cản lúc chờ |
| Cùng lúc, nhưng phải **đưa việc cho nhau** | `queue.Queue` | có khóa, có `Empty`/timeout để không treo |
| Sửa dữ liệu chung từ nhiều thread | `Lock` quanh **đoạn read-modify-write** | bất biến, không phải tốc độ |
| Hàng nghìn phép tính pure-Python, nhiều input | `Pool.map` | nhiều interpreter → nhiều nhân |
| Việc quá nhỏ so với startup | để tuần tự | phí cầu đường ăn hết lợi nhuận |
| Cần chạy ở Linux *và* Windows | `Process` + guard `__main__` + target cấp module | spawn-safe ở mọi nền tảng |

Bài này **không** học: `concurrent.futures`, `mp.Queue`/`Pipe`/`Manager`/`shared_memory`, `Event`/`RLock`/`Semaphore`/`Condition`/`Timer`, `threading.local`, daemon-thread design, `signal`, `os.fork`, `set_start_method`, và các chủ đề free-threading. Tất cả đều nằm ngoài phạm vi 3.11 của chặng này.

Sợi dây nối sang Bài 07: async giải quyết **cùng họ vấn đề chờ** bằng cách khác hẳn — một luồng, và bạn chủ yếu nhường quyền chạy tại các điểm `await`. Sợi dây nối sang Bài 05: mọi race trong bài này đều là dạng khuếch đại của một câu duy nhất — *"ai đang sửa object mà không phải chủ của nó?"*
