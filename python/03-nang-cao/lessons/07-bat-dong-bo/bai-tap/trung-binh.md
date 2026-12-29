# Bài 07 — Bài tập

> Track: Nâng cao (Advanced) · Bài 07
> Độ khó: Trung bình (Medium)

Ba bài dưới đây chỉ dùng API của bài này: coroutine, `await`, `create_task`, `gather`, `TaskGroup`, `asyncio.timeout`, `asyncio.to_thread`. Không bài nào cần biết thread/process/Lock/`queue.Queue`. Không bài nào bắt bạn **đoán thứ tự in** — chỗ nào không xác định, bạn sẽ **đo rồi ghi lại**. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Bốn việc, hai hình dạng thời gian.** Viết `so_sanh(so_viec=4)` so sánh hai cách chạy cùng `so_viec` việc, mỗi việc chờ `0.05 s`:
   - Cách A: `for _ in range(so_viec): await tam(0.05)` (tuần tự thật).
   - Cách B: `await asyncio.gather(*[tam(0.05) for _ in range(so_viec)])`.
   - **Không trả về giây.** Trả về một tuple `(ty_le, mot_bang_chung_minh)` với `ty_le = thoi_gian_A / thoi_gian_B` và `mot_bang_chung_minh` là `max(danh_sach_giay) < tong(danh_sach_giay)` — tức bằng chứng **cấu trúc**, không phải bằng chứng "máy tôi nhanh".
   - Máy soạn bài: `ty_le ≈ 4,35` với bốn việc chờ `0,05 s`. Trả lời: vì sao con số đó quanh **4** chứ không quanh **2**, và công thức nào (tổng / max) mô tả đúng cách A, cách B?
   - Thêm cách C: bốn việc **không có điểm nhường** — mỗi coroutine là một vòng `while` chạy `0.05 s` bằng `perf_counter()`, không `await` nào bên trong. Máy soạn bài: `ty_le` của A/C là `1.0`. Trả lời bằng một câu về *ai đang giữ vòng lặp*, và chỉ ra **dòng nào** trong cách C là lý do `gather` trở thành vô nghĩa.
   - Kiểm tính đúng đắn bằng **tập hợp/count**, không bằng thời gian: cho mỗi việc trả về một nhãn riêng, khẳng định đủ `so_viec` nhãn. Vì sao đây là test còn giá trị trên mọi máy, còn test "nhanh hơn X giây" thì không?
   - Câu chốt: một đồng nghiệp nói "chỉ cần đổi `def` thành `async def` là chương trình nhanh gấp bốn". Bạn sẽ dùng **thí nghiệm nào** ở bài này để phản biện, và phản biện bằng một câu điều kiện ("nhanh khi …, không đổi khi …")?

2. **Ba tầng bọc.** Cho đoạn code (đọc kỹ **ba** vị trí `try` khác nhau trước khi chạy):
   ```python
   import asyncio

   log = []


   async def tam(giay, nhan):
       await asyncio.sleep(giay)
       log.append(nhan)
       return nhan


   async def main():
       try:
           async with asyncio.timeout(0.3):
               await asyncio.gather(tam(0.1, "nho"), tam(3, "lon"))
       except TimeoutError as e:
           print(type(e).__name__, repr(str(e)), type(e) is TimeoutError)
       print("ngay sau:", log)
       await asyncio.sleep(0.4)
       print("sau 0.4s:", log)
   ```
   - Điền bảng 3 cột × 3 hàng (dòng = cấu hình, cột = *exception nào ra ngoài* / `log` **ngay sau** khối / `log` **sau khi chờ thêm**): (i) `gather` mặc định như trên; (ii) `gather(..., return_exceptions=True)`; (iii) `TaskGroup` với hai `create_task` thay cho `gather`.
   - Chạy cả ba. Máy soạn bài: (i) `TimeoutError ''  True`, `ngay sau: ['nho']`, `sau 0.4s: ['nho']`; (ii) cũng `TimeoutError` ra ngoài, **dòng in kết quả của `gather` không chạy**; (iii) `TimeoutError`, `['nho']`, `['nho']`.
   - Trả lời ba câu: (a) vì sao `tam(3, "lon")` **không** kịp ghi `"lon"` vào `log`, trong khi ở Lỗi thường gặp số 9 một việc chậm vẫn ghi được sau khi `gather` đã raise? (b) `return_exceptions=True` có biến `TimeoutError` thành một phần tử của list không — dựa vào dòng nào trong kết quả chạy? (c) `str(e)` rỗng có nghĩa là gì ở đây?
   - Bây giờ đặt một `try/except BaseException` **bên trong** khối `async with` và bắt `CancelledError` ở đó mà không raise lại. Máy soạn bài: trong khối in ra `CancelledError ''`, code **vẫn chạy tiếp trong khối**, và `except TimeoutError` bên ngoài **không chạy — nó không bắt được gì trong ca này**. Giải thích bằng hai câu: exception mà `asyncio.timeout` dùng để *giao việc* là gì, và cái bạn mất khi nuốt nó là gì.
   - Viết **một bất biến** cho cả ba cấu hình, dạng "khi khối kết thúc vì timeout thì …", sao cho một test kiểm được mà không cần đo thời gian.

3. **Sửa kẻ chiếm loop.** Cho chương trình (mô phỏng code có thật, chạy được, mọi chỗ chờ đều có hạn):
   ```python
   import asyncio
   import time


   def doc_file_gia(name):
       time.sleep(0.2)                    # blocking I/O: khong biet gi ve event loop
       return name.upper()


   async def tai_all(danh_sach):
       return [doc_file_gia(n) for n in danh_sach]


   async def vong_khac():
       await asyncio.sleep(0.05)
       return "minh bi chen"
   ```
   - Viết `do()` chạy `await asyncio.gather(tai_all(["a", "b"]), vong_khac())` và in **một boolean**: tổng thời gian có lớn hơn `1.5 ×` thời gian của bản đã sửa không. Máy soạn bài: `True` (bản gốc ≈ `0,4 + 0,05`, bản sửa ≈ `max(0,2; 0,05)` — xem mục 1.11).
   - Sửa `tai_all` bằng `asyncio.to_thread` **và chỉ bằng thứ trong bài này**. Chạy lại, in boolean thứ hai.
   - Trả lời: vì sao sửa xong `vong_khac` không còn bị chen? Nói rõ *ai* trả quyền điều khiển cho *ai*, và `to_thread` đã đưa việc chờ đi đâu.
   - Đổi dữ liệu: `doc_file_gia` giờ **tính** (`sum(range(3_000_000))`) rồi mới trả nhãn. Chạy bốn việc qua `to_thread` và bốn việc tuần tự. Máy soạn bài, tỉ số tuần tự/`to_thread`: `1.09`. Trả lời: `to_thread` có phải công cụ đúng cho việc **tính** không, dựa vào **câu nào** trong tài liệu của `to_thread`, và giới hạn "một thread chạy bytecode Python tại một thời điểm" bạn đã học ở bài trước được phát biểu với phạm vi nào?
   - Ba quyết định, mỗi quyết định một câu (không được dùng từ "nhanh hơn"): (a) 500 file nhỏ trên đĩa nhanh; (b) một API bên thứ ba chỉ có bản đồng bộ, mỗi lần gọi chờ 2 s; (c) bảng 5 000 000 phần tử cần bình phương từng ô. Câu nào **thuộc bài này**, câu nào **không**, và nếu không thì bạn sẽ tìm dụng cụ ở đâu?
   - Kiểm bằng kết quả, không bằng cảm giác: asserts cho "đủ 2 kết quả, đúng tập hợp" ở cả hai bản. Vì sao bạn **không** assert về thứ tự của `vong_khac` so với hai việc kia?
