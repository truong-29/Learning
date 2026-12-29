# Bài 07 — Kiến thức cơ bản

> Track: Nâng cao (Advanced) · Bài 07
> Mọi số thời gian là **quan sát trên CPython 3.11.9 / Windows 10 / máy soạn bài**. Bài này không cần biết thread/process/Lock/`queue.Queue`: chỉ cần khái niệm **chờ** và **tính** của Bài 06.

## 📖 1. Kiến thức cơ bản

### 1.1. Async đổi cái gì so với tất cả những gì bạn đã có

Suốt sáu bài trước, một lời gọi hàm là một lời gọi hàm: nó chạy hết đời rồi trả kết quả. Async thêm đúng một khả năng: **một lời gọi có thể tạm dừng giữa chừng để việc khác chạy, rồi tiếp tục đúng chỗ nó dừng**.

| | Tuần tự | Thread (Bài 06) | Async (bài này) |
|---|---|---|---|
| Ai quyết định **khi nào** chuyển việc | hết việc mới tới việc sau | bộ lập lịch, **bất kể bạn đang ở dòng nào** | tại các điểm `await` bạn tự đặt |
| Bao nhiêu luồng thực thi | 1 | nhiều | **1** |
| Race trên object Python | không | **có** | không có ai cắt giữa hai dòng lệnh của bạn |
| Giá phải trả | không có đồng thời | lock, GIL, serialize | **toàn bộ chương trình phải biết nhường** — một chỗ không nhường là cả vòng lặp đứng |

Chữ "không có race" ở trên không miễn phí: nó đúng vì **không có ai chen vào giữa hai dòng code của bạn**, và cái giá là nếu bạn chặn dòng code đó (ngủ bằng `time.sleep`, gọi một hàm đồng bộ chậm) thì **mọi người khác cũng đứng** — xem mục 1.11.

### 1.2. Coroutine function và coroutine object là hai thứ khác nhau

Tài liệu nói rõ sự nhập nhằng này: *"the term 'coroutine' can be used for two closely related concepts: a coroutine function: an `async def` function; a coroutine object: an object returned by calling a coroutine function"*, và quan trọng nhất: *"Note that simply calling a coroutine will not schedule it to be executed"*.

```python
import asyncio

DA_CHAY = []


async def tam(giay, nhan):
    await asyncio.sleep(giay)
    DA_CHAY.append(nhan)


doi_tuong = tam(0.01, "A")
print(type(doi_tuong).__name__, asyncio.iscoroutine(doi_tuong))   # coroutine True
print(DA_CHAY)                                                    # []


async def main():
    await doi_tuong
    print(DA_CHAY)                                                # ['A']


asyncio.run(main())
```

Ba điều đã đo: gọi `tam(...)` trả về một **object** (in `repr` của nó có dạng `<coroutine object tam at 0x…>` — địa chỉ đổi mỗi lần chạy, đừng ghi vào tài liệu như transcript), **thân hàm chưa chạy** (`DA_CHAY` vẫn rỗng), và chỉ `await` mới làm nó chạy. Đây là lý do `asyncio.run(main())` tồn tại: `main()` chỉ *dựng* coroutine, `run` mới *chạy* nó.

Hệ quả gặp ngay khi mới viết: một coroutine object **không được await và cũng không được giao cho vòng lặp** (bằng `create_task`, mục 1.6) thì không chạy — và `asyncio` sẽ nhắc bằng `RuntimeWarning: coroutine '…' was never awaited` (đã gặp thật khi viết ví dụ của bài này). Chú ý chỗ dễ ngược: một task **đã** được `create_task` thì **có thể đã chạy dở** dù bạn không await nó; cái bạn mất khi không await là **không được bảo đảm nó chạy xong**, chứ không phải "thấy nó không chạy" (mục 1.6 và Lỗi thường gặp số 8 đo rõ hai phần này).

### 1.3. Event loop, vừa đủ để đoán đúng hành vi

Mô hình để dùng trong bài này:

- Có **một** vòng lặp sự kiện. Nó giữ một danh sách việc đang chờ (task) và đồng hồ.
- Một task chạy **cho tới khi** nó gặp `await` mà việc phía sau chưa xong; tại đó nó **tra quyền điều khiển** cho vòng lặp.
- Vòng lặp chọn việc khác đã sẵn sàng, chạy nó tới lượt `await` kế tiếp, cứ thế.

Ba kết luận thao tác được:

1. **Hai task có thể đan nhau**, nên đừng viết code phụ thuộc thứ tự in của chúng. Cái được bảo đảm (mục 1.7) là thứ tự **kết quả** của `gather`, không phải thứ tự hoàn thành.
2. **Một chỗ không chịu nhường thì cả vòng lặp tắc** — đó là mục 1.11, và là lỗi số 1 của bài này.
3. `await` **không** có nghĩa "chờ xong việc này rồi mới cho ai chạy"; nó nghĩa là "tôi chưa cần CPU, ai cần thì chạy".

Chúng ta không mở rộng thêm: chuyện `asyncio` dùng selector hay IOCP, loop nào chạy ở đâu, nằm ngoài phạm vi chặng này.

### 1.4. Cây cầu `async with` (học trước khi dùng)

Hai công cụ của bài này (`asyncio.timeout`, `asyncio.TaskGroup`) đều là **asynchronous context manager**, nghĩa là bạn phải viết `async with`. Tài liệu: *"An asynchronous context manager is a context manager that is able to suspend execution in its enter and exit methods."* — tức `__aenter__`/`__aexit__` của nó có thể `await`.

```python
import asyncio

async def main():
    async with asyncio.timeout(1):        # dung async with vi no co the cho khi ket thuc khoi
        await asyncio.sleep(0.1)
    print("xong")                         # xong


asyncio.run(main())
```

Hai quy tắc:

- `async with` **chỉ được dùng trong** `async def`. Tài liệu: *"It is a SyntaxError to use an async with statement outside the body of a coroutine function."*
- So với `with` thường (dùng suốt từ Bài 10 Track 01 — đọc/ghi file): cùng ý nghĩa "vào/ra có đảm bảo", khác chỗ phần "vào/ra" **được phép chờ**.

Đừng nhầm với `async for` (duyệt async iterable) — bài này không dùng tới nó.

### 1.5. Tuần tự và xếp lịch: hai dòng code, hai bức tranh thời gian

```python
import asyncio
from time import perf_counter


async def tam(giay, nhan):
    await asyncio.sleep(giay)
    return nhan


async def main():
    t0 = perf_counter()
    await tam(0.3, "a")
    await tam(0.3, "b")
    tuan_tu = perf_counter() - t0

    t0 = perf_counter()
    await asyncio.gather(tam(0.3, "a"), tam(0.3, "b"))
    xep_lich = perf_counter() - t0
    print(tuan_tu > 1.5 * xep_lich)      # True


asyncio.run(main())
```

Bản trên máy soạn bài: `0.62s` cho tuần tự, `0.31s` cho `gather` — **gấp đôi**, đúng bằng `0.3 + 0.3` so với `max(0.3, 0.3)`. Hai việc chờ **đồng thời** nên tổng thời gian là **max**, không phải **tổng**. Đây không phải "tối ưu tốc độ" kiểu Bài 01: số thao tác CPU gần như không đổi, chỉ là thời gian chờ được **xếp chồng**.

Và chỗ dễ nhầm: `gather(tam(...), tam(...))` **đã** xếp lịch cả hai ngay khi gọi `gather` — nếu bạn viết `await A(); await B()` theo đúng nghĩa đen, B **không** bắt đầu cho tới khi A xong.

### 1.6. `asyncio.create_task`: xếp lịch trước, chờ sau

Tài liệu: *"Wrap the coro into a Task and schedule its execution. Return the Task object."* — và một cảnh báo quan trọng:

> **Important:** *"Save a reference to the result of this function, to avoid a task disappearing mid-execution. The event loop only keeps weak references to tasks. A task that isn't referenced elsewhere may get garbage collected at any time, even before it's done."*

```python
import asyncio

chay = []


async def ghi(nhan):
    await asyncio.sleep(0.02)
    chay.append(nhan)


async def main():
    tasks = [asyncio.create_task(ghi(str(i))) for i in range(5)]   # GIU tasks, khong bo tay
    await asyncio.gather(*tasks)
    print(len(chay), sorted(chay))                                  # 5 ['0', '1', '2', '3', '4']


asyncio.run(main())
```

Ba ý: `create_task` = "dàn xếp cho việc này bắt đầu khi vòng lặp rảnh"; trả về một **Task** (một object tương lai, có `done()`, `cancelled()`, `cancel()`); và `gather(*tasks)` chỉ là cách convenient để chờ nhiều task — nên giữ `tasks` trong biến, đúng như tài liệu dặn.

Một chi tiết kiểm chứng được và đáng biết: `chay` ở trên **không** được so bằng dãy. Năm task có độ trễ bằng nhau, nên thứ tự hoàn thành không phải thứ tự input. Muốn so, hoặc `sorted(...)`, hoặc đọc kết quả từ `gather` (mục 1.7) — cái đó mới theo thứ tự input.

### 1.7. `asyncio.gather`: kết quả theo **đầu vào**, hoàn thanh theo **thực tế**

Tài liệu nói một câu gọn: *"The order of result values corresponds to the order of awaitables in `aws`."* Đã đo với ba việc ngủ **ngược** độ dài:

```python
import asyncio

log = []


async def ghi(giay, nhan):
    await asyncio.sleep(giay)
    log.append(nhan)
    return nhan


async def main():
    kq = await asyncio.gather(ghi(0.5, "cham"), ghi(0.1, "nhanh"), ghi(0.3, "vua"))
    print(log)    # ['nhanh', 'vua', 'cham']
    print(kq)     # ['cham', 'nhanh', 'vua']


asyncio.run(main())
```

`log` (thứ tự hoàn thành) và `kq` (thứ tự kết quả) **khác nhau** — và cả hai đều đúng. Đây là chỗ bài 06 phải nhờ `sorted()` còn bài này có một bảo đảm thật sự: `kq[0]` luôn là kết quả của awaitable **đầu tiên** bạn đưa vào, bất kể nó xong cuối.

Chuyện lỗi (đã đo):

- Mặc định, exception **đầu tiên** bay lên người chờ `gather`, và — chỗ hay bị hiểu nhầm — *"Other awaitables in the `aws` sequence **won't be cancelled** and will continue to run."*. Đo được: sau khi `gather` raise, task còn lại vẫn chạy nốt và ghi tiếp vào `log`.
- Với `return_exceptions=True`, lỗi được **đối xử như kết quả**: nằm trong list đúng vị trí, và các việc khác vẫn chạy đủ. Đủ cho "thu thập báo cáo lỗi"; **không** có nghĩa là vòng đời của chúng được quản lý.

### 1.8. `asyncio.TaskGroup` (mới trong 3.11): quản lý **vòng đời**, không phải gom kết quả

Tài liệu: *"All tasks are awaited when the context manager exits"*, và: *"The first time any of the tasks belonging to the group fails with an exception other than `asyncio.CancelledError`, the remaining tasks in the group are cancelled. No further tasks can then be added to the group."* Rồi: *"…those exceptions are combined in an `ExceptionGroup` or `BaseExceptionGroup` (as appropriate) … which is then raised."*

```python
import asyncio

log = []


async def loi(nhan):
    await asyncio.sleep(0.05)
    raise ValueError("loi " + nhan)


async def thanh(nhan):
    await asyncio.sleep(0.4)
    log.append(nhan)


async def main():
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(loi("X"))
            tg.create_task(thanh("Y"))
    except ExceptionGroup as eg:
        print(type(eg).__name__, [str(x) for x in eg.exceptions])   # ExceptionGroup ['loi X']
    print(log)                                                      # []


asyncio.run(main())
```

Bốn điểm đã đo, đặt cạnh `gather` cho rõ sự **không** giống nhau:

| | `gather` | `TaskGroup` |
|---|---|---|
| Việc khác khi có lỗi | vẫn chạy tiếp | **bị cancel** |
| Lỗi trả về | lỗi đầu tiên (hoặc list lẫn kết quả nếu `return_exceptions=True`) | **ExceptionGroup**, kể cả khi chỉ có **một** lỗi (đo được: `len(eg.exceptions) == 1`) |
| Vòng đời task | bạn tự chờ | group chờ **hết mọi task** rồi mới thoát `async with` |
| Thêm task giữa chừng | tùy ý | **không** sau khi có lỗi |

`gather` trả lời câu *"cho tôi các kết quả, theo thứ tự input"*; `TaskGroup` trả lời câu *"đảm bảo tôi không bỏ lại task nào đang sống"*. Đừng coi hai cái là một.

Và vì `ExceptionGroup` là subclass của `Exception` khi toàn bộ lỗi bên trong là `Exception` (đã kiểm `isinstance(eg, Exception)` → `True`), bạn bắt được bằng `except ExceptionGroup as eg` — **bài này không dùng** `except*`, và bạn cũng không cần nó ở đây.

### 1.9. Hủy (cancellation): xin chứ không cưỡng chế

Tài liệu về `Task.cancel()`: *"This arranges for a `CancelledError` exception to be thrown into the wrapped coroutine **on the next cycle of the event loop**"*, và coroutine *"can … deny the request by suppressing the exception"*, nên *"`Task.cancel()` does not guarantee that the Task will be cancelled"*. Đã đo nguyên văn chuỗi trạng thái:

```python
import asyncio


async def main():
    t = asyncio.create_task(asyncio.sleep(5))
    await asyncio.sleep(0.05)
    print(t.done(), t.cancelled())        # False False
    print(t.cancel())                     # True   = "loi nay da duoc ghi vao danh sach"
    print(t.cancelled(), t.done())        # False False   <-- van chua!
    try:
        await t
    except asyncio.CancelledError:
        print("bi huy")                    # bi huy
    print(t.cancelled(), t.done())        # True True


asyncio.run(main())
```

Bốn kết luận thao tác được:

1. `cancel()` trả `True` nghĩa là **yêu cầu đã được ghi nhận**, không phải việc đã chết. Ngay sau đó `cancelled()` vẫn `False` — vòng lặp chưa kịp chạy một nhịp.
2. Chỉ sau khi **await** task (hoặc sau một nhịp loop) trạng thái mới thành `cancelled() == done() == True`.
3. `asyncio.CancelledError` **không phải** `Exception` con: đã đo `issubclass(CancelledError, Exception)` → `False`, `issubclass(..., BaseException)` → `True` (tài liệu: *"Changed in version 3.8: CancelledError is now a subclass of BaseException rather than Exception"*). Hệ quả thực tế: `except Exception:` **không** bắt được nó — thường là điều bạn muốn, vì nuốt `CancelledError` là phá vỡ cơ chế hủy.
4. Hủy chỉ tác dụng **tại điểm nhường**. Một coroutine đang `time.sleep(3)` hoặc gọi API đồng bộ chậm thì `cancel()` không làm gì được — xem mục 1.11 và Lỗi thường gặp số 4.

Tài liệu cũng dặn: khi bắt `CancelledError` để dọn dẹp thì *"In almost all situations the exception must be re-raised."*

### 1.10. `asyncio.timeout`: chặn chờ vô hạn, bằng timeout

`asyncio.timeout` (mới trong 3.11) là async context manager. Tài liệu mô tả cơ chế: *"the context manager will cancel the current task and handle the resulting `asyncio.CancelledError` internally, transforming it into a `TimeoutError` which can be caught and handled."*

```python
import asyncio


async def main():
    try:
        async with asyncio.timeout(0.3):
            await asyncio.sleep(3)
    except TimeoutError:
        print("het gio")          # het gio


asyncio.run(main())
```

Ba ý:

- `TimeoutError` ở đây **chính là** `TimeoutError` builtin (đã kiểm `type(e) is TimeoutError` → `True`), không phải exception riêng của `asyncio`.
- `except` phải đặt **bên ngoài** khối `async with` (bắt trong khối thì không thấy gì, vì exception được sinh ra *bởi* việc thoát khối).
- Timeout áp dụng cho **đoạn code trong khối**, kể cả `gather`/`TaskGroup` bọc bên trong — đây là cách tử tế nhất để một chỗ chờ không âm thầm biến thành chờ vô hạn. Điều kiện: vòng lặp phải **lấy lại được quyền điều khiển** thì timeout mới nổ; nếu loop đang bị một hàm đồng bộ chiếm (mục 1.11), `asyncio.timeout` cũng phải chờ.

Bài này **không** dùng `wait_for`, `asyncio.Queue`, `as_completed` — xem mục 1.12.

### 1.11. Kẻ phá loop: công việc đồng bộ đứng giữa

Đây là **lỗi trung tâm** của async, và nó đo được:

```python
import asyncio
import time
from time import perf_counter


def ngu_thuan(giay, nhan):
    time.sleep(giay)          # dong bo, khong biet gi ve event loop
    return nhan


async def goi_thuan(giay):
    return ngu_thuan(giay, "thuan")


async def main():
    t0 = perf_counter()
    await asyncio.gather(goi_thuan(0.2), goi_thuan(0.2), asyncio.sleep(0.05))
    blocking = perf_counter() - t0
    t0 = perf_counter()
    await asyncio.gather(asyncio.to_thread(ngu_thuan, 0.2, "a"),
                         asyncio.to_thread(ngu_thuan, 0.2, "b"),
                         asyncio.sleep(0.05))
    thread = perf_counter() - t0
    print(blocking > 1.5 * thread)                            # True


asyncio.run(main())
```

Quan sát trên máy soạn bài (thời gian **tuyệt đối dao động giữa các lần chạy**, nên nó không phải nội dung bài học): bản blocking cỡ **0,45–0,47 s** — tức `0,2 + 0,2 + 0,05`, cái `sleep(0.05)` async phải chờ *sau* vì loop bị chiếm; bản `to_thread` cỡ **0,21 s** — tức `max(0,2; 0,05)`. Cùng ba việc, khác nhau ở **ai được nhường**.

Ghép với bảng ở mục 1.5, bức tranh đầy đủ là:

| Việc của bạn | Dụng cụ | Vì sao |
|---|---|---|
| chờ kiểu I/O, và **có** API async | `await` thẳng, `gather`/`TaskGroup` | vòng lặp được nhường |
| chờ kiểu I/O, chỉ có API **đồng bộ** | `asyncio.to_thread(...)` | đẩy việc chờ ra ngoài loop để loop không tắc |
| **tính** pure-Python, nặng | `Pool.map` (Bài 06) | `to_thread` không giúp: CPython 3.11 vẫn một thread chạy bytecode Python tại một thời điểm |
| tính nhẹ, nằm lẫn trong code async | cứ `await` tuần tự | phí chuyển còn lớn hơn việc |

Tài liệu của `to_thread` tự nó nói đúng giới hạn: *"This coroutine function is primarily intended to be used for executing IO-bound functions/methods that would otherwise block the event loop."* — dùng nó để *né* CPU-bound work là dùng sai.

### 1.12. Bảng quyết định — và danh sách để dành

| Muốn gì | Dùng |
|---|---|
| chạy một việc async | `asyncio.run(main())` (một lần, ở cửa vào chương trình) |
| biến "gọi là chạy ngay" thành "gọi là dựng việc" | hiểu coroutine **function** vs **object** (1.2) |
| nhiều việc chờ chồng lên nhau | `asyncio.gather(...)` |
| kết quả theo thứ tự input, việc khác vẫn chạy khi một việc lỗi | `gather(..., return_exceptions=True)` |
| không bỏ lại task sống, và lỗi gom một chỗ | `async with asyncio.TaskGroup()` |
| đừng chờ mãi | `async with asyncio.timeout(...)` |
| gọi code đồng bộ mà không chặn loop | `asyncio.to_thread(...)` (cho việc chờ, không phải việc tính) |
| song song thật cho CPU | Bài 06 (`Pool`), không phải bài này |

**Bài này không học** (để dành, và không cần cho bài tập): `asyncio.Runner`, `wait_for`, `as_completed`, `asyncio.Queue`, `shield`, `uncancel`, `asyncio.wait`, `add_reader`, transports/protocols, `run_coroutine_threadsafe`, networking/subprocess APIs, HTTP/aiohttp, `except*`.

Sợi dây nối lại Bài 06: ở đó kẻ cắt giữa hai dòng lệnh của bạn là bộ lập lịch, và bạn chống bằng `Lock`; ở đây không ai cắt — nhưng cũng vì thế, **mỗi chỗ bạn quên nhường** trở thành chỗ cả hệ thống đứng. Đó là lý do lỗi số 1 của bài này không phải race, mà là `time.sleep`.
