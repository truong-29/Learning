# Bài 07 — Bài tập

> Track: Nâng cao (Advanced) · Bài 07
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý: gọi ≠ chạy, object ≠ kết quả, `await` nhường ở đâu, `gather` trả lời câu hỏi nào, và trạng thái thật của một lệnh hủy. Không bài nào cần tới thread/Lock/`queue.Queue`. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Object hay kết quả.** Cho:
   ```python
   DU = []


   async def ghi(n):
       await asyncio.sleep(0.01)
       DU.append(n)
   ```
   - Không chạy: viết kiểu và nội dung in ra của bốn dòng:
     `x = ghi(1)` → `type(x).__name__` và `list(DU)`; `await x` → `list(DU)`; `y = ghi(2)` rồi `await y` → `list(DU)`.
   - Chạy để kiểm. Máy soạn bài: `coroutine` với `[]`; rồi `[1]`; rồi `[1, 2]`.
   - Trả lời: vì sao `x` **không** phải "một công việc đang chạy trong nền"? Dựa vào đâu bạn biết chắc `DU` chưa đổi?
   - Trả lời: `asyncio.run(ghi(3))` có hợp lệ không, và nó khác `await ghi(3)` ở chỗ nào?

2. **Việc nào chưa từng được giao.** Bốn cách viết một chương trình ba việc (`viec_a`, `viec_b`, `viec_c` đều là coroutine function):
   - (i) `await viec_a(); await viec_b(); await viec_c()`
   - (ii) `await asyncio.gather(viec_a(), viec_b(), viec_c())`
   - (iii) `asyncio.create_task(viec_a()); await viec_b()`
   - (iv) `async with asyncio.TaskGroup() as tg: tg.create_task(viec_a()); tg.create_task(viec_b())`
   - Với mỗi cách: trả lời ba câu — **mấy** việc được đưa vào loop? việc nào **không được chờ**? thứ tự kết quả có xác định không?
   - Cách nào để lại công việc mà **không ai giữ reference**? Chuyện gì có thể xảy ra với nó (dựa vào câu nào trong tài liệu, không phải vào cảm giác)?
   - Chạy (iii) với `viec_a` ghi `1` vào một list sau `sleep(0.2)`, `viec_b` ghi `2` sau `sleep(0.05)`, rồi in list **sau khi `asyncio.run` trả về**. Máy soạn bài, ba lần chạy liên tiếp: `[2]`. Trả lời đủ bốn ý: việc nào **được await trực tiếp** nên ghi kịp; việc nào **đã được xếp lịch và đã bắt đầu chạy** (kịp đi tới `sleep` của chính nó) nhưng chưa tới dòng ghi; **ai** dọn nó khi `main` về; và vì sao kết luận "`create_task` mà không await thì chẳng chạy gì" là **sai**.
   - Giữ reference (`t = asyncio.create_task(viec_a())`) rồi in `t.done()`, `t.cancelled()` sau khi `asyncio.run` trả về. Máy soạn bài: `True True`. Nếu trong `viec_a` bạn đặt `except asyncio.CancelledError: …` và `finally: …`, hai dấu vết hiện ra đủ — chứng cớ trực tiếp rằng nó **có** chạy, rồi bị hủy **tại điểm nhường**.
   - Thêm ở cuối `main` một dòng `await asyncio.sleep(0.25)`: list đổi thành gì (máy soạn bài: `[2, 1]`), và đổi vì điều gì — cách `create_task` hoạt động khác đi, hay **cách bạn chờ** khác đi?

3. **Ba kết quả, hai thứ tự.** Cho:
   ```python
   async def tam(giay, nhan):
       await asyncio.sleep(giay)
       return nhan
   ```
   - Viết `await asyncio.gather(tam(0.4, "cham"), tam(0.05, "nhanh"), tam(0.2, "vua"))`. Đoán list kết quả **và** thứ tự hoàn thành, rồi chạy để kiểm hai danh sách đó (dùng một `log` append trong `tam`).
   - Máy soạn bài: kết quả `['cham', 'nhanh', 'vua']`. Trả lời: vì sao `kq[1]` chắc chắn là `"nhanh"` mà không cần biết việc nào xong trước?
   - Trả lời: nếu bạn đổi sang `TaskGroup` + đọc `task.result()`, bảo đảm "theo thứ tự input" còn tự động như `gather` không, và bạn phải làm gì để có nó?
   - Câu chốt: bài nào trong hai bài gần đây (03, 04) đã cho bạn một công cụ để **kiểm** thứ tự mà không tin cảm giác? Nêu tên công cụ.

4. **Chỉ ra kẻ chiếm loop.** Trong mỗi đoạn, tìm **đúng một** dòng khiến cả loop đứng, và xếp loại nó là *chờ* hay *tính*:
   ```python
   # (a)
   async def tai(ds):
       return [open(f).read() for f in ds]


   # (b)
   async def tinh_tong(ds):
       return sum(x * x for x in ds)          # 5 000 000 phan tu


   # (c)
   async def cho_ty():
       time.sleep(1)
       return "xong"


   # (d)
   async def cho_vua_phai():
       await asyncio.sleep(1)
       return "xong"
   ```
   - Đoạn nào nên đưa sang `asyncio.to_thread`, đoạn nào **không** nên — và dựa vào câu nào của tài liệu `to_thread`?
   - Đoạn (b): `await` thêm có cứu được gì không? Trả lời bằng một câu về việc ai đang giữ CPU (liên hệ phạm vi CPython 3.11 đã nói ở Bài 06).
   - Nếu (a) là "500 file nhỏ trên đĩa nhanh", có bắt buộc phải sửa không? Nêu tiêu chí bạn dùng để quyết định.

5. **Bảng trạng thái của một lời hủy.** Cho:
   ```python
   import asyncio


   async def main():
       t = asyncio.create_task(asyncio.sleep(3))
       await asyncio.sleep(0.02)
       # ... do ba thoi diem, moi khi thay doi thi them mot dong print


   asyncio.run(main())
   ```
   - Điền bảng 3 dòng × 2 cột (`done()`, `cancelled()`) tại: (a) ngay sau `create_task` + một nhịp `sleep`; (b) ngay sau `t.cancel()`; (c) sau khi `try: await t except asyncio.CancelledError: pass`.
   - Chạy để kiểm. Máy soạn bài: (a) `False False`; `t.cancel()` trả `True`; (b) `False False`; (c) `True True`.
   - Trả lời: vì sao giữa (b) và (c) có một khoảng cách, trong khi `cancel()` đã trả `True`? Dựa vào câu nào trong tài liệu?
   - Nếu `asyncio.sleep(3)` được thay bằng `time.sleep(3)` bên trong một coroutine, `t.cancel()` trả lời gì và chuyện gì xảy ra sau `await t`? Câu trả lời của bạn là **đoán có lập luận** — bài Khó 2 sẽ bắt bạn đo.
