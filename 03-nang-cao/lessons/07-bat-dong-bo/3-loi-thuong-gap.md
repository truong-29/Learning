# Bài 07 — Lỗi thường gặp

> Track: Nâng cao (Advanced) · Bài 07

Chín mục dưới đây đã chạy trên CPython 3.11.9 (Windows 10), **mọi ví dụ đều có điểm ra**. Nhóm 1–4 là **không hiểu mô hình chờ**, 5–7 là **hủy và timeout**, 8–9 là **kết quả và thứ tự**. Hai mục đắt nhất (1 và 6) im lặng: program "chạy xong", chỉ có điều chẳng việc nào chạy.

---

### 1. Gọi coroutine mà không chờ — chương trình "chạy xong" mà không làm gì

```python
import asyncio

DUYET = []


async def ghi(nhan):
    await asyncio.sleep(0.01)
    DUYET.append(nhan)


async def main():
    ghi("A")            # ❌ Cố ý sai: dung object roi bien mat
    await ghi("B")
    print(DUYET)         # ['B']


asyncio.run(main())
```

**Triệu chứng:** `['B']` — một kết quả mất tích, và nếu mọi dòng đều như thế thì chương trình in ra *không gì cả* trong 0,00 s. Nếu bạn chạy với warning bật, sẽ thấy `RuntimeWarning: coroutine 'ghi' was never awaited` (đã gặp thật khi soạn bài này).

**Vì sao sai:** `ghi("A")` chỉ **dựng** một coroutine object rồi vứt nó đi. Tài liệu: *"simply calling a coroutine will not schedule it to be executed"*. Không có thread nào bị "chạy nền" — không có gì được đưa vào loop cả.

**Cách nghĩ để tự sửa:** muốn chạy thì `await`; muốn chạy **đồng thời** thì `asyncio.create_task(...)` và giữ reference (lỗi số 8), hoặc đưa thẳng vào `gather`. Và vì bug này im lặng, hãy để **kết quả** tự tố giác: sau khi chờ, in/kiểm số lượng việc đã xong (`len(DUYET)`) thay vì tin rằng "không lỗi là tốt".

---

### 2. `time.sleep` trong coroutine: một người ngủ, cả nhà đứng

```python
import asyncio
import time
from time import perf_counter


def viec_dong_bo():
    time.sleep(0.2)                 # ❌ Cố ý sai: blocking call trong async
    return "xong"


async def mot_luot():
    t0 = perf_counter()
    await asyncio.gather(viec_dong_bo_async(), viec_dong_bo_async(), asyncio.sleep(0.05))
    return perf_counter() - t0


async def viec_dong_bo_async():
    return viec_dong_bo()


async def main():
    ket_qua = await mot_luot()
    print(ket_qua > 0.4)      # True   -> gan = TONG 0.2+0.2+0.05, khong phai max


asyncio.run(main())
```

**Triệu chứng:** thời gian của "ba việc đồng thời" bằng **tổng** thời gian từng việc. Các task không lỗi, chỉ là không bao giờ được chạy.

**Vì sao sai:** một luồng thực thi, và nó đang bị `time.sleep` giữ. Không có `await` nào được chạm tới, nên loop không có cơ hội đổi việc. Đây là khác biệt căn bản giữa "chờ kiểu async" (nhường) và "chờ kiểu đồng bộ" (chiếm).

**Cách nghĩ để tự sửa:** ba lựa chọn theo đúng bản chất việc: (a) chờ → dùng API async (`asyncio.sleep`, client async); (b) chỉ có API đồng bộ và đó là việc **chờ I/O** → `asyncio.to_thread(...)`; (c) đó là việc **tính nặng** → đừng đưa vào async, dùng `Pool` (Bài 06). Tài liệu của `to_thread` nói đúng phạm vi: *"primarily intended to be used for executing IO-bound functions/methods that would otherwise block the event loop"*.

---

### 3. Viết `await A(); await B()` rồi hỏi "sao không nhanh hơn"

```python
import asyncio
from time import perf_counter


async def tam(giay):
    await asyncio.sleep(giay)


async def main():
    t0 = perf_counter()
    await tam(0.2)
    await tam(0.2)
    tuan_tu = perf_counter() - t0

    t0 = perf_counter()
    await asyncio.gather(tam(0.2), tam(0.2))
    xep_lich = perf_counter() - t0
    print(tuan_tu > 1.5 * xep_lich)      # True


asyncio.run(main())
```

**Triệu chứng:** chương trình "async" chạy đúng bằng bản tuần tự. Máy soạn bài: `0,42s` vs `0,21s`.

**Vì sao sai:** `await` thứ nhất **chạy xong hẳn** rồi tới `await` thứ hai. Đồng thời không đến từ việc viết `async def`; nó đến từ việc hai coroutine **cùng được đưa vào loop** trước khi ai chờ kết quả.

**Cách nghĩ để tự sửa:** đọc code của mình theo câu hỏi *"việc B bắt đầu ở dòng nào?"*. Nếu câu trả lời là "sau khi A xong", bạn chưa đồng thời hóa gì cả. Sửa: `gather(...)`, hoặc `create_task` cho cả hai rồi chờ (mục 1.6).

---

### 4. Quên rằng `Task.cancel()` chỉ là **lời yêu cầu**

```python
import asyncio


async def main():
    t = asyncio.create_task(asyncio.sleep(5))
    await asyncio.sleep(0.05)
    print(t.cancel())                      # True   -> "toi da xin"
    print(t.cancelled(), t.done())          # False False   -> van chua!
    try:
        await t
    except asyncio.CancelledError:
        pass
    print(t.cancelled(), t.done())          # True True


asyncio.run(main())
```

**Triệu chứng:** code "hủy rồi dùng kết quả" chạy tiếp như chưa có gì; hoặc ngược lại, code `if t.cancel(): break` rồi đoán task đã chết.

**Vì sao sai:** tài liệu: *"`cancel()` arranges for a `CancelledError` exception to be thrown into the wrapped coroutine **on the next cycle of the event loop**"* — và vì coroutine có thể **nuốt** yêu cầu, `cancel()` *không bảo đảm* task bị hủy. Giá trị trả về chỉ có nghĩa "yêu cầu đã được ghi nhận".

**Cách nghĩ để tự sửa:** sau khi xin hủy, **một trong hai**: `await` task (hoặc `gather`) để trạng thái ổn định rồi mới kiểm `cancelled()`/`done()`; hoặc dùng `asyncio.timeout` (mục 6) để không phải tự làm quản lý vòng đời hủy.

---

### 5. `except Exception` trong coroutine — và lệnh hủy bị nuốt mất

```python
import asyncio


async def thu():
    try:
        await asyncio.sleep(5)
    except Exception as e:                  # khong bat duoc CancelledError
        print("  Exception:", type(e).__name__)
        return "di duong bat loi"
    return "xong"


async def main():
    t = asyncio.create_task(thu())
    await asyncio.sleep(0.05)
    t.cancel()
    try:
        await t
    except asyncio.CancelledError:
        print("  ben ngoai: CancelledError")


asyncio.run(main())
```

**Triệu chứng:** trên máy soạn bài, dòng `Exception:` **không in ra** — tức `except Exception` không hề thấy lệnh hủy; nếu bạn đổi thành `except BaseException:` hoặc `except asyncio.CancelledError: ... return "xong"` thì hành vi đổi hoàn toàn.

**Vì sao sai:** tài liệu: *"Changed in version 3.8: `CancelledError` is now a subclass of `BaseException` rather than `Exception`"* (đã kiểm: `issubclass(CancelledError, Exception)` → `False`). Asyncio dùng chính exception này làm **tín hiệu điều khiển**; nuốt nó = nói dối loop rằng việc đã xong bình thường.

**Cách nghĩ để tự sửa:** trong `except` rộng, nếu bạn bắt `CancelledError` (cố ý hay vô tình) thì **re-raise** — tài liệu nói gần như mọi trường hợp đều phải thế. Và đừng dùng `except BaseException` như một thói quen dọn dẹp.

---

### 6. Bắt `TimeoutError` **bên trong** khối `async with asyncio.timeout(...)`

```python
import asyncio


async def main():
    async with asyncio.timeout(0.2):
        try:
            await asyncio.sleep(5)
        except TimeoutError:
            print("  (a) khong in ra")
        except asyncio.CancelledError:
            print("  (b) ben trong la CancelledError")
            raise
    # TimeoutError sinh ra luc THOAT khoi `async with`


try:
    asyncio.run(main())
except TimeoutError as e:
    print("  ngoai khoi:", type(e).__name__, type(e) is TimeoutError)
```

**Triệu chứng:** `except TimeoutError` đặt bên trong **không** bắt được cú timeout của chính khối này (code "xử lý timeout" của bạn vì thế chết non). Máy soạn bài in `(b)` rồi `ngoai khoi: TimeoutError True`.

**Vì sao sai:** tài liệu mô tả đúng cơ chế: context manager *"will cancel the current task and handle the resulting `asyncio.CancelledError` internally, **transforming it into a `TimeoutError` which can be caught and handled"*. Sự biến đổi đó xảy ra trong `__aexit__` — tức **lúc thoát khối**. Bên trong, thứ bạn nhận là `CancelledError`.

**Cách nghĩ để tự sửa:** `try` **bọc** khối `async with`, `except TimeoutError` đặt **ngoài** khối. Đó cũng là hình thức `asyncio.timeout` được thiết kế để dùng, và vì `TimeoutError` ở đây chính là builtin (đã kiểm `type(e) is TimeoutError` → `True`), bạn không cần import gì thêm.

---

### 7. `asyncio.run()` đặt ở giữa chương trình đang chạy

```python
import asyncio


async def mot_viec():
    return 1


async def ngoai():
    try:
        asyncio.run(mot_viec())        # ❌ Cố ý sai: run() trong loop dang chay
    except RuntimeError as e:
        print(type(e).__name__ + ":", e)


asyncio.run(ngoai())
```

**Triệu chứng:** `RuntimeError: asyncio.run() cannot be called from a running event loop` (nguyên văn đã đo). Phiên bản khó chịu hơn của cùng lỗi này là chạy trong notebook/REPL, nơi đã có loop.

**Vì sao sai:** `asyncio.run` tạo loop **mới** và sở hữu vòng đời của nó — nên nó chỉ dành cho **cửa vào** chương trình, đúng một lần, ở chỗ không có loop nào đang chạy.

**Cách nghĩ để tự sửa:** `await` thay vì `run` khi bạn đã ở trong coroutine; và giữ kỷ niệm "một chương trình, một `asyncio.run` ở `main`". (`asyncio.Runner` — cách viết cho chương trình cần nhiều phase — nằm ngoài phạm vi bài này.)

---

### 8. Tạo task rồi không giữ reference

```python
import asyncio

da_xong = []


async def ghi(nhan):
    await asyncio.sleep(0.01)
    da_xong.append(nhan)


async def main():
    for i in range(50):
        asyncio.create_task(ghi(str(i)))        # khong ai giu lai
    await asyncio.sleep(0.2)
    print(len(da_xong))                          # 50  (lan chay nay)


asyncio.run(main())
```

**Triệu chứng:** lần chạy này in `50` — và đó **chính là** cái bẫy. Không có gì đảm bảo lần chạy tới, máy khác, hay một loop có thêm việc nặng, cũng ra `50`: tài liệu gọi đích danh hiện tượng *"A task that isn't referenced elsewhere may get garbage collected at any time, even before it's done"*.

**Vì sao sai:** loop chỉ giữ **weak reference** tới task. Không có reference nào khác thì task có thể bị GC giữa chừng. Đây không phải race kiểu Bài 06: không có hai kẻ ghi, mà là một kẻ **bị vứt**. Và có một cách mất kết quả khác, im lặng y hệt: khi `main` return, `asyncio.run` dọn loop và **hủy những task còn pending** — đã đo, `da_xong` vẫn `[]` kể cả khi `main` không `await` gì cả.

Nhưng **đừng** giải thích cái `[]` đó bằng "task chưa chạy". Probe với hai list tách rời — một append **trước** `await` đầu tiên, một append **sau** nó — cho kết quả ổn định ba lần chạy liên tiếp trên CPython 3.11.9:

```text
STARTED  : ['0', '1', '2', '3', '4']
COMPLETED: []
```

tức cả năm task **đã được xếp lịch, đã bắt đầu, đã chạy tới điểm nhường đầu tiên**, rồi bị hủy **ngay tại** điểm nhường đó trong lúc runner dọn dẹp. Phần không bao giờ xảy ra là phần **sau** điểm nhường — nên `[]` là bằng chứng của "chưa xong", không phải của "không chạy".

Câu được bảo đảm (đây là hợp đồng, không phải trật tự thời gian trên máy bạn): `create_task` thì schedule; một task đã được schedule **có thể đã bắt đầu** trước khi runner dọn; điều bạn mất khi không `await` là **không được bảo đảm nó chạy xong**, chứ không phải "nó không chạy". Bài tập Dễ 2 bắt bạn đo đúng chỗ này: ca có `await viec_b()` cho `[2]`, ca append đặt sau `await` cho `[]` — cùng một cơ chế dọn dẹp, khác nhau ở **dòng ghi nằm trước hay sau điểm nhường**.

**Cách nghĩ để tự sửa:** trong phạm vi bài này, cách an toàn nhất là **đừng để task lẻ loi**: đưa hết vào `gather(...)`, hoặc dùng `TaskGroup` (nó giữ và chờ toàn bộ, *"All tasks are awaited when the context manager exits"*). Nếu bạn thật sự cần "bắn rồi quên", đó là chủ đề nâng cao nằm ngoài chặng này.

---

### 9. Dùng `gather` như thể nó là `TaskGroup` (và ngược lại)

```python
import asyncio

log = []


async def loi():
    await asyncio.sleep(0.05)
    raise ValueError("bug")


async def cham(nhan):
    await asyncio.sleep(0.4)
    log.append(nhan)


async def main():
    try:
        await asyncio.gather(loi(), cham("A"))
    except ValueError:
        pass
    print("ngay sau gather:", log)                # ngay sau gather: []
    await asyncio.sleep(0.5)
    print("sau khi cho cho xong:", log)           # sau khi cho cho xong: ['A']
    log.clear()
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(loi())
            tg.create_task(cham("B"))
    except ExceptionGroup:
        pass
    print("sau TaskGroup:", log)                  # sau TaskGroup: []


asyncio.run(main())
```

**Triệu chứng:** bốn dòng in ra kể trọn câu chuyện: `[]` → `['A']` → `[]`. Ngay sau `gather`, `A` **chưa xong** (chứ không phải đã bị hủy); chờ thêm một nhịp thì nó tự ghi vào `log`. Còn `TaskGroup` thì thoát với `log` **rỗng**: `B` thật sự bị hủy. Người viết thường hoặc bất ngờ vì "gather sao không hủy", hoặc tưởng `gather(return_exceptions=True)` đã "dọn dẹp" giúp mình.

**Vì sao sai:** hai hợp đồng khác nhau, tài liệu nói tách bạch:
- `gather`: lỗi đầu tiên bay lên, *"Other awaitables … **won't be cancelled** and will continue to run"*; `return_exceptions=True` chỉ đổi cách **trình bày** lỗi (lỗi nằm trong list), **không** đổi số phận của các task khác.
- `TaskGroup`: lỗi đầu tiên (không phải `CancelledError`) khiến *"the remaining tasks in the group are cancelled"*, và group chờ **mọi** task rồi mới thoát; lỗi được gộp thành `ExceptionGroup` **kể cả khi chỉ có một lỗi** (đã kiểm `len(eg.exceptions) == 1`).

**Cách nghĩ để tự sửa:** chọn theo câu hỏi, không theo thói quen. *"Cho tôi kết quả theo thứ tự input"* → `gather`. *"Đảm bảo không còn việc nào sống khi tôi thoát"* → `TaskGroup`. Nếu bạn cần cả hai (kết quả theo input **và** vòng đời chặt), đó là lúc đọc lại mục 1.8 và nhận rằng hai công cụ đó đang làm hai việc khác nhau trong cùng một hàm.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
