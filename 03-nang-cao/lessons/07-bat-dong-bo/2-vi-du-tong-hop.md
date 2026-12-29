# Bài 07 — Ví dụ minh họa tổng hợp

> Track: Nâng cao (Advanced) · Bài 07

Chín khối công việc nhỏ xếp lên nhau bằng asyncio: gọi-vs-chạy, tuần tự-vs-xếp lịch, thứ tự kết quả của `gather`, hai cách đối xử với lỗi của `gather` và `TaskGroup`, trạng thái thật của một lệnh hủy, `asyncio.timeout`, kẻ phá loop, và lý do phải giữ reference của task. Chỉ stdlib, không mạng, **mọi chỗ chờ đều có hạn**. Chạy trên CPython 3.11.9 (Windows 10); transcript dưới đây **giống hệt nhau** qua các lần chạy — các con số thời gian tuyệt đối (không in ra) thì dao động.

```python
# xep_hang.py
"""Xếp đặt công việc không đồng thời — asyncio, chỉ stdlib, mọi chỗ chờ đều có hạn.

Chạy:  python xep_hang.py
"""

import asyncio
import time
from time import perf_counter

DA_CHAY = []


async def tam(giay, nhan, doi=None):
    await asyncio.sleep(giay)
    if doi is not None:
        doi.append(nhan)
    return nhan


def ngu_thuan(giay, nhan):
    """Ham dong bo thuan tuy: khong biet gi ve event loop."""
    time.sleep(giay)
    return nhan


async def vong_blocking(giay, nhan):
    return ngu_thuan(giay, nhan)      # ❌ cố ý: gọi đồng bộ bên trong coroutine


async def main():
    print("=== 1. Goi ham async chua phai la chay no ===")
    DA_CHAY.clear()
    doi_tuong = tam(0.01, "A", DA_CHAY)
    print(" type:", type(doi_tuong).__name__, "| la coroutine:", asyncio.iscoroutine(doi_tuong))
    print(" DA_CHAY ngay sau khi goi:", DA_CHAY)
    await doi_tuong
    print(" DA_CHAY sau khi await   :", DA_CHAY)

    print("\n=== 2. Tuan tu vs xep lich ===")
    t0 = perf_counter()
    await tam(0.3, "a")
    await tam(0.3, "b")
    dt_tuan_tu = perf_counter() - t0
    t0 = perf_counter()
    kq = await asyncio.gather(tam(0.3, "a"), tam(0.3, "b"))
    dt_xep = perf_counter() - t0
    print(" ket qua:", kq, "| tuan tu ~ 2 lan ben hon:", dt_tuan_tu > 1.5 * dt_xep)

    print("\n=== 3. gather: thu tu hoan thanh khac thu tu ket qua ===")
    log = []
    kq3 = await asyncio.gather(tam(0.5, "cham", log), tam(0.1, "nhanh", log), tam(0.3, "vua", log))
    print(" thu tu hoan thanh (log)  :", log)
    print(" thu tu ket qua (gather)   :", kq3, "| theo dau vao:", kq3 == ["cham", "nhanh", "vua"])

    print("\n=== 4. gather khi mot task loi: nhung task khac CHUA bi cancel ===")
    log.clear()

    async def loi(nhan):
        await asyncio.sleep(0.05)
        raise ValueError("loi " + nhan)

    try:
        await asyncio.gather(loi("A"), tam(0.4, "B", log))
    except ValueError as e:
        print(" bat duoc:", type(e).__name__ + ":", e)
    print(" log ngay sau loi:", log)
    await tam(0.5, "cho")
    print(" log sau khi cho them:", log, "-> B van chay tiep")

    print("\n=== 5. TaskGroup: loi gộp, va phe con lai bi cancel ===")
    log.clear()
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(loi("X"))
            tg.create_task(tam(0.4, "Y", log))
    except ExceptionGroup as eg:
        print(" type:", type(eg).__name__, "| so loi:", len(eg.exceptions), "| loi:", [str(x) for x in eg.exceptions])
    print(" log:", log, "-> Y bi cancel, khong ghi duoc")

    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(loi("P"))
            tg.create_task(loi("Q"))
    except ExceptionGroup as eg:
        print(" hai loi ->", type(eg).__name__, "| ten:", sorted(str(x) for x in eg.exceptions))

    print("\n=== 6. Cancellation: xin huy khong lam ngay ===")
    t = asyncio.create_task(tam(5, "dai"))
    await tam(0.05, "chot")
    print(" truoc cancel: done =", t.done(), "| cancelled =", t.cancelled())
    print(" gia tri cua cancel():", t.cancel())
    print(" ngay sau cancel(): cancelled =", t.cancelled(), "| done =", t.done())
    try:
        await t
    except asyncio.CancelledError:
        print(" await task -> CancelledError")
    print(" sau khi await: cancelled =", t.cancelled(), "| done =", t.done())
    print(" CancelledError la Exception?", issubclass(asyncio.CancelledError, Exception),
          "| la BaseException?", issubclass(asyncio.CancelledError, BaseException))

    print("\n=== 7. asyncio.timeout ===")
    try:
        async with asyncio.timeout(0.3):
            await tam(3, "khong kip")
    except TimeoutError:
        print(" TimeoutError ben ngoai voi bao (builtins.TimeoutError)")
    print(" dung yen: khong phai cho 3s")

    print("\n=== 8. Blocking sync call lam treo ca loop ===")
    t0 = perf_counter()
    kq_block = await asyncio.gather(vong_blocking(0.2, "b1"), vong_blocking(0.2, "b2"), tam(0.05, "nho"))
    dt_block = perf_counter() - t0
    t0 = perf_counter()
    kq_thread = await asyncio.gather(asyncio.to_thread(ngu_thuan, 0.2, "b1"),
                                     asyncio.to_thread(ngu_thuan, 0.2, "b2"),
                                     tam(0.05, "nho"))
    dt_thread = perf_counter() - t0
    print(" du 3 ket qua ca hai ben:", len(kq_block) == len(kq_thread) == 3, "| giong nhau:", sorted(kq_block) == sorted(kq_thread))
    print(" ban blocking cham hon ro ret (ti le > 1.5):", dt_block > 1.5 * dt_thread)
    print(" (thoi gian tuyet doi la quan sat may, khong phai noi dung bai)")

    print("\n=== 9. create_task phai giu reference ===")
    chay = []

    async def ghi(nhan):
        await asyncio.sleep(0.02)
        chay.append(nhan)

    tasks = [asyncio.create_task(ghi(str(i))) for i in range(5)]
    await asyncio.gather(*tasks)
    print(" so task hoan thanh:", len(chay), "| du 5 (khong hoi thu tu):", sorted(chay) == ["0", "1", "2", "3", "4"])
    print("\nOK xep_hang")


asyncio.run(main())
```

### Chạy thật

```bash
python xep_hang.py
```

```text
=== 1. Goi ham async chua phai la chay no ===
 type: coroutine | la coroutine: True
 DA_CHAY ngay sau khi goi: []
 DA_CHAY sau khi await   : ['A']

=== 2. Tuan tu vs xep lich ===
 ket qua: ['a', 'b'] | tuan tu ~ 2 lan ben hon: True

=== 3. gather: thu tu hoan thanh khac thu tu ket qua ===
 thu tu hoan thanh (log)  : ['nhanh', 'vua', 'cham']
 thu tu ket qua (gather)   : ['cham', 'nhanh', 'vua'] | theo dau vao: True

=== 4. gather khi mot task loi: nhung task khac CHUA bi cancel ===
 bat duoc: ValueError: loi A
 log ngay sau loi: []
 log sau khi cho them: ['B'] -> B van chay tiep

=== 5. TaskGroup: loi gộp, va phe con lai bi cancel ===
 type: ExceptionGroup | so loi: 1 | loi: ['loi X']
 log: [] -> Y bi cancel, khong ghi duoc
 hai loi -> ExceptionGroup | ten: ['loi P', 'loi Q']

=== 6. Cancellation: xin huy khong lam ngay ===
 truoc cancel: done = False | cancelled = False
 gia tri cua cancel(): True
 ngay sau cancel(): cancelled = False | done = False
 await task -> CancelledError
 sau khi await: cancelled = True | done = True
 CancelledError la Exception? False | la BaseException? True

=== 7. asyncio.timeout ===
 TimeoutError ben ngoai voi bao (builtins.TimeoutError)
 dung yen: khong phai cho 3s

=== 8. Blocking sync call lam treo ca loop ===
 du 3 ket qua ca hai ben: True | giong nhau: True
 ban blocking cham hon ro ret (ti le > 1.5): True
 (thoi gian tuyet doi la quan sat may, khong phai noi dung bai)

=== 9. create_task phai giu reference ===
 so task hoan thanh: 5 | du 5 (khong hoi thu tu): True

OK xep_hang
```

### Đọc lại từng chỗ thiết kế

**Mục 1 là nguồn của nửa số bug async.** `tam(0.01, "A", DA_CHAY)` trả về object, không trả về kết quả; bằng chứng là `DA_CHAY` vẫn `[]`. Người mới viết `await asyncio.gather(tam(...))` mà không `async def` nào chờ, hoặc gọi hàm async rồi… quên, sẽ có một chương trình "chạy xong, không in gì, không lỗi" — đúng hình 1 ở đây trước dòng `await`.

**Mục 2 in một bất đẳng thức, không in giây.** "`tuan tu ~ 2 lan ben hon: True`" là thứ đáng đưa vào test: nó nói quan hệ (`tổng` vs `max`) mà không phụ thuộc máy. Trên máy soạn bài, hai con số tuyệt đối là `0,62s` và `0,31s` — quan sát, không phải nội dung.

**Mục 3 chứng minh hai câu hỏi khác nhau có hai câu trả lời khác nhau.** `log` = `['nhanh', 'vua', 'cham']` (ai xong trước), `kq3` = `['cham', 'nhanh', 'vua']` (đúng thứ tự bạn đưa vào `gather`). Nếu bạn cần **kết quả song ánh với input** — ví dụ "mỗi URL trả về status của chính nó" — thì `gather` cho cái đó miễn phí. Thứ tự trong `log` ở đây **ổn định chỉ vì** các độ trễ được chọn phân tầng rõ ràng; đó là chủ ý của người viết demo, không phải bảo đảm của `asyncio`.

**Mục 4 và 5 là cặp đối chứng trung tâm của bài.** Cùng một tình huống "một việc lỗi, một việc đang chạy dở":
- `gather`: exception bay lên ngay, nhưng `B` **không** bị hủy — bằng chứng là `log` trống lúc in, rồi có `['B']` sau khi chờ thêm. Tài liệu nói nguyên văn: *"won't be cancelled and will continue to run"*.
- `TaskGroup`: `Y` **bị** hủy (`log` vẫn `[]` sau khi group thoát), và lỗi được **gộp** thành `ExceptionGroup` — kể cả khi chỉ có **một** lỗi (`so loi: 1`).
Đây là chỗ bạn phải chọn theo câu hỏi nghiệp vụ: "tôi muốn có báo cáo lỗi + biết chắc không còn việc nào sống" → `TaskGroup`; "tôi muốn đủ mọi kết quả, lỗi cũng là một kết quả" → `gather(..., return_exceptions=True)`.

**Mục 6 dạy cách đọc trạng thái.** `cancel()` trả `True` nhưng `cancelled()` vẫn `False` — vì tài liệu nói `CancelledError` được ném *"on the next cycle of the event loop"*. Phải có một nhịp (`await t`) thì sự thật mới hiện. Kèm theo đó là cái bẫy `except Exception`: `CancelledError` **không** phải `Exception` (đo được `False`), nên code "bắt mọi lỗi" của bạn sẽ không nhân nuốt lệnh hủy — thường là điều bạn muốn.

**Mục 7 đổi hành vi chờ vô hạn thành một exception có tên.** `asyncio.timeout(0.3)` hủy coroutine bên trong, tự tiêu `CancelledError`, và ném `TimeoutError` ra **ngoài** khối `async with` — nên `except` phải đặt ngoài. Đây là công cụ chống treo rẻ nhất trong bài.

**Mục 8 là mục đáng nhớ nhất.** Cùng ba việc, hai kết quả: để `time.sleep` trong coroutine thì tổng thời gian là **tổng** (loop bị chiếm, việc `0.05s` phải xếp hàng sau); đưa nó sang `asyncio.to_thread` thì là **max**. Dòng in cuối nhắc đúng quy ước của bài: con số tuyệt đối là chuyện của cái máy.

**Mục 9 nhắc điều tài liệu dặn:** loop chỉ giữ **weak reference** tới task; `tasks = [...]` rồi `gather(*tasks)` là cách gọn để vừa giữ vừa chờ. Và so bằng `sorted(chay)` vì đây là năm task **độc lập** — đòi hỏi thứ tự sẽ tạo ra một test đỏ mà code không sai.

### Ba điều ví dụ này vừa chặn bạn mắc

1. **Gọi coroutine ≠ chạy coroutine**: luôn có `await` (hoặc `create_task` + chờ) ở đâu đó.
2. **`gather` và `TaskGroup` không thay thế nhau**: một cái quản lý *kết quả*, một cái quản lý *vòng đời*.
3. **Một lời gọi đồng bộ chậm không phải "task chậm"** — nó là cả vòng lặp đứng; hoặc `await` một API async, hoặc `to_thread` nếu đó là việc chờ.

Tự thử thêm (không bắt buộc): bọc mục 3 bằng `async with asyncio.timeout(0.2):` rồi chạy — chuyện gì xảy ra với `cham` (0,5 s)? Sau đó đổi `gather` thành `TaskGroup` và chạy lại mục 4: dòng `log sau khi cho them` in ra gì, và vì sao nó đổi?

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
