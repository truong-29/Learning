# Bài 07 — Bất đồng bộ (Async)

> Track: Nâng cao (Advanced) · Bài 07

## 🎯 Mục tiêu bài học
- Phân biệt **coroutine function** và **coroutine object**: gọi một hàm `async def` không khởi động gì cả, và bạn chứng minh điều đó bằng `type(...)` cùng một list tác dụng phụ.
- Dùng đúng **mô hình tinh thần** của event loop: một luồng, một danh sách việc đang chờ, và `await` nghĩa là "tôi chưa cần CPU" chứ không phải "chờ xong việc này".
- Chọn được giữa `await` tuần tự, `asyncio.gather` và `asyncio.TaskGroup` theo **câu hỏi** (kết quả theo input / không bỏ lại task sống), không theo thói quen.
- Nói được điểm khác nhau **về hành vi** giữa `gather` và `TaskGroup` khi một việc lỗi: ai bị hủy, lỗi đến tay bạn dạng nào, `return_exceptions=True` đổi cái gì và **không** đổi cái gì.
- Hiểu `Task.cancel()` là **lời yêu cầu**: đọc đúng ba trạng thái (`cancel()` / `cancelled()` / `done()`) và biết vì sao code đồng bộ đứng giữa thì không hủy được.
- Chặn mọi chỗ chờ vô hạn bằng `async with asyncio.timeout(...)`, và biết `except` phải đặt ở **đâu** mới bắt được `TimeoutError`.
- Nhận ra **kẻ chiếm loop** — công việc đồng bộ không có điểm nhường — trong một chương trình trộn, và sửa bằng `asyncio.to_thread` **cho việc chờ**, đồng thời nói được vì sao nó không nhân đôi sức tính.
- Trình bày kết quả đo bằng **quan hệ** (gấp mấy lần, lớn hơn hay không) thay vì bằng một con số giây cố định.

## 🧩 Điều kiện cần
Bài này **mới hẳn** về API, nhưng không mới về câu hỏi: nó là câu trả lời thứ ba cho cùng một vấn đề Bài 06 vừa nêu ("nhiều việc dang dở"). Những thứ sau được dùng lại nhưng **không** dạy lại:

| Đã học ở | Dùng để |
|---|---|
| Bài 06 (Track 03) | cặp khái niệm **chờ / tính** và phạm vi của giới hạn GIL trong CPython — đây là tiêu chí để quyết định chỗ nào `await`, chỗ nào đưa ra ngoài loop |
| Bài 07 Track 02 (iterator & generator) | trực giác "hàm dừng giữa chừng rồi chạy tiếp **đúng chỗ đã dừng**" — dùng để **đối chiếu**, vì ở đây trực giác đó đánh lừa bạn về *ai* hồi tiếp (xem mục "Vì sao bài này xuất hiện lúc này") |
| Track 01 Bài 10, Bài 03 Track 02 | `with` và `try/finally` → cây cầu `async with` (mục 1.4) và việc `CancelledError` phải được re-raise |
| Bài 03 Track 02 | exception "lạ" đến từ đâu: `ExceptionGroup` là một object bạn inspect được, không phải thông điệp để đọc lướt |
| Bài 01 (Track 03) | chi phí nằm ở đâu: async **không** giảm số thao tác, nó xếp chồng thời gian chờ |
| Bài 05 (Track 03) | ranh giới vật hóa và cái giá của "dựng tất cả cùng lúc" — dùng cho ý tưởng **giới hạn số việc đang sống** trong bài Khó 3 |
| Bài 11 (Track 02) | pytest và tính tái lập của phép đo; kiểu kiểm bằng **bất biến** thì Bài 03/Bài 04 (Track 03) đã dùng — bài này có rất nhiều thứ **không** xác định, và ta chỉ kiểm phần được bảo đảm |

## 📚 Mục lục bài học
1. [Kiến thức cơ bản](1-ly-thuyet.md)
2. [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md)
3. [Lỗi thường gặp](3-loi-thuong-gap.md)
4. Bài tập theo cấp độ:
   - [Dễ (Easy)](bai-tap/de.md) — 5 bài
   - [Trung bình (Medium)](bai-tap/trung-binh.md) — 3 bài
   - [Khó (Hard)](bai-tap/kho.md) — 3 bài
5. [Gợi ý hướng dẫn](goi-y/huong-dan.md)

## ✅ Thế nào là hoàn thành
- Với một lời gọi `ham_async()`, bạn chỉ ra được nó **dựng** việc hay **chạy** việc, và viết hai dòng kiểm chứng không cần đồng hồ.
- Viết được ba phiên bản cho cùng hai việc chờ (`await` tuần tự / `gather` / `TaskGroup`) và nói được **ai** bắt đầu ở dòng nào — mà không cần đoán thứ tự in.
- Giải thích được vì sao `gather` trả kết quả theo thứ tự input **dù** việc cuối xong trước, và vì sao điều đó không đúng cho thứ tự hoàn thành.
- Đưa ra một bảng trạng thái hủy cho một task (`cancel()` → `cancelled()` → `done()`) ở ba thời điểm, và giải thích khoảng cách giữa hai thời điểm đầu.
- Sửa được một chương trình async bị treo vì một `time.sleep` đứng giữa, và trình bày bằng chứng bằng **tỉ số** chứ không bằng giây.
- Viết được chương trình async mà **mọi** đường chờ đều có hạn (`asyncio.timeout`, `join`/`get` kiểu chờ vô hạn không xuất hiện), kể cả khi thử nghiệm.
- Làm xong tối đa bài bạn thấy vừa sức trong [Bài tập Dễ](bai-tap/de.md); các bài [Trung bình](bai-tap/trung-binh.md) và [Khó](bai-tap/kho.md) có thể làm dần trong vài buổi.

## 🪄 Vì sao bài này xuất hiện lúc này

Chỗ dễ nhầm nhất của bài này không phải API mới, mà là một API **cũ** trông giống hệt: Track 02 Bài 07 đã cho bạn generator — một hàm dừng ở `yield`, giữ nguyên trạng thái, và chạy tiếp đúng chỗ nó dừng khi có người hỏi tiếp. Coroutine cũng dừng giữa chừng và cũng tiếp tục đúng chỗ cũ, nên trực giác generator sẽ kéo bạn tới hai kết luận **sai**:

- *Ai hồi tiếp?* Generator được hồi tiếp bởi **người gọi** pulling giá trị kế tiếp. Coroutine được hồi tiếp bởi **vòng lặp sự kiện**, khi tài nguyên nó chờ đã sẵn sàng — người gọi của bạn có thể đã chạy sang việc khác từ lâu.
- *Dừng để làm gì?* `yield` dừng để **trả một giá trị**. `await` dừng để **giao quyền điều khiển**, kể cả khi chẳng có giá trị nào được trả (`await asyncio.sleep(1)`).

Và vì sao phải đặt bài này **sau** Bài 06 chứ không phải trước? Vì Bài 06 mới đưa ra câu hỏi mà async là câu trả lời thứ ba: khi có nhiều việc dang dở, hoặc bạn cắt thời gian chờ bằng bộ lập lịch (thread, kèm race và lock), hoặc bạn xếp chồng chúng trong một luồng (async, kèm điều kiện tất cả phải biết nhường). Không có Bài 06, bạn không có cách nào nói *tại sao* async lại không có race — nó sẽ chỉ là một cú pháp lạ. Đặt ngược lại cũng hỏng: Bài 06 có `Lock`, `queue.Queue` và tiến trình, còn bài này cố ý **không** dùng cái nào; nếu học async trước, bạn dễ tưởng "hủy" và "đồng thời" là chuyện ngẫu nhiên thay vì hai hợp đồng có điều kiện.

Cái giá của lựa chọn này được nói thẳng từ đầu: một luồng có nghĩa là **không ai chen giữa hai dòng code của bạn**, và cũng có nghĩa **một chỗ quên nhường thì cả nhà đứng**. Đó là lý do lỗi số 1 của bài này không phải race mà là `time.sleep`.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/15-10-2026/bai07.py`). **Mọi** chương trình async của bạn phải có `asyncio.timeout` — kể cả đoạn thử nghiệm, vì async treo là treo **cả** chương trình.
- Đánh dấu `[x]` bài này trong `PROGRESS.md` **sau khi** bạn tự làm bài tập, không phải sau khi đọc lý thuyết.
- Khi đọc error message lạ trong bài này (`TimeoutError` rỗng, `ExceptionGroup`, `CancelledError`): kiểm bằng `type(...)`, `isinstance(...)` và `len(exc.exceptions)`, đừng kiểm bằng chuỗi mô tả.
- Bài trước: [Bài 06 — Đồng thời](../06-dong-thoi/README.md)
- Bài tiếp theo: [Bài 08 — Design Patterns](../08-design-patterns/README.md)
- Quay lại lộ trình: [Track 03 — Nâng cao](../../README.md)
