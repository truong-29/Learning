# Bài 06 — Gợi ý hướng dẫn

> Track: Nâng cao (Advanced) · Bài 06

Trang này **không cho lời giải sẵn**. Không gợi ý nào ở đây nói "chọn thread" hay "chọn process" thay bạn, và không gợi ý nào chỉ chỗ đặt lock. Nếu bí, hãy đọc đúng số mục được dẫn.

## Dễ

**Bài 1 — Chờ hay tính.**
- Câu hỏi duy nhất đáng trả lời cho mỗi đoạn: "trong lúc đoạn này chưa xong, **CPU có rảnh không**?"
- Đoạn (4) có cả hai: hãy nói cái nào **dài hơn**, vì quyết định phụ thuộc cái đó chứ không phụ thuộc tên hàm.
- Với câu "chọn một mô hình cho cả bốn đoạn": nếu bạn không nói được phí nào trả **một lần** và phí nào trả **mỗi việc**, bạn đang đoán.

**Bài 2 — Ai đang chờ ai.**
- `join()` là lời gọi của **một** đối tượng. Hãy tự hỏi nó thuộc về ai trước khi tin rằng "chờ xong hết".
- Đoán kết quả bằng cách vẽ hai đường thời gian của `lam(1)` và `lam(4)` thay vì đoán số.
- Câu "bỏ timeout": khác nhau giữa "chờ lâu" và "chờ vô hạn" nằm ở đâu trong API bạn đã học? (Gợi ý: tham số nào, và kiểm gì sau đó.)

**Bài 3 — `Queue` hay `deque`.**
- Chia bảng làm hai cột theo câu hỏi: "**mấy** luồng đang chạm vào cấu trúc này?"
- Hai exception khác nhau không phải chuyện ngẫu nhiên: một cái nói "cấu trúc rỗng", cái kia nói "tôi đã chờ đủ lâu".
- Ô "duyệt lại nhiều lần": cấu trúc nào trong hai cái cho bạn làm điều đó **mà không lấy mất** phần tử?

**Bài 4 — Bốn con số của `exitcode`.**
- `None` trả lời câu hỏi **gì** (đã kết thúc chưa), không trả lời câu hỏi **sao** (kết thúc thế nào).
- Đọc lại định nghĩa trong tài liệu: exception không bắt được ở con cho ra số nào, và bị tín hiệu giết cho ra số nào?
- Câu "trả về kết quả": công cụ nào trong bài này đã làm việc đó, và nó đổi cái giá gì (gợi ý: mục 1.9 nói hai giới hạn)?

**Bài 5 — Chỗ nào cần lock.**
- Viết được lịch trình A/B/C **trên giấy** trước khi nghĩ tới code: nếu bạn chưa liệt kê được một cặp xen kẽ, đó vẫn là phỏng đoán.
- Chỗ hay bỏ sót là dòng C: nó trông "vô tội" vì chỉ tăng một biến đếm, nhưng nó là ĐỌC–GHI của **một trạng thái chia sẻ khác**.
- "Phạm vi nhỏ nhất" không đo bằng số dòng code; đo bằng **đơn vị bất biến** — hai thao tác nào bắt buộc phải thành một khối?
- Câu phản biện "một thread ghi": đổi câu hỏi từ "đã có lock chưa" thành "có mấy kẻ ghi cùng chạm vào cùng dữ liệu". Trả lời xong thì bạn nói được luôn: lock ở đó mua gì, và trả phí gì.

## Trung bình

**Bài 1 — Cái đếm biết nói dối.**
- Trước khi code, viết bất biến bằng một câu; cả bài này chỉ kiểm một câu đó.
- Bản 1 "đúng" không làm bản 2 "sai": hãy tìm **điều kiện** mà bộ lập lịch cần để cắt giữa ĐỌC và GHI, và xem `time.sleep(0)` đã thay đổi điều kiện đó thế nào.
- Câu (b): `sleep(0)` không tạo ra bug; nó thay đổi **xác suất bị quan sát**. Phân biệt hai thứ đó là toàn bộ ý của bài.
- Test của bạn nên kiểm **kết quả cuối** và **số lời gọi**, không kiểm "có mất không".

**Bài 2 — Nhà kho và hai người lấy hàng.**
- Sentinel không phải "một tín hiệu cho cả lớp": nó là vé ra, mỗi người một vé.
- Nếu bạn append kết quả vào list chung thay vì dùng queue kết quả, bạn vừa đưa vào bài một race **không liên quan gì** tới đề bài — phát hiện bằng cách nào?
- So sánh bằng `sorted(...) == sorted(...)` ở đây là đang kiểm gì, và đang **cố ý** không kiểm gì?
- Ý `deque` + hai worker: tách ba câu hỏi ra riêng cho **từng thao tác** (một phép ở đầu) và cho **cả đoạn code** (hai bước kề nhau). Tài liệu chỉ bảo đảm cái nào trong hai cái đó?
- Câu "worker làm gì khi rỗng": đừng trả lời bằng "thì lặp lại"; đếm xem một vòng lặp lại vô ích tiêu tốn gì mà `get(timeout=…)` không tiêu tốn.

**Bài 3 — Khám spawn-an-toàn.**
- Với mỗi dòng được đánh số, hỏi: "dòng này chạy lúc import module hay lúc chạy main?" — con của bạn chỉ làm cái đầu tiên.
- Sửa không cần sáng tạo: hàm cấp module + mọi lời gọi nằm sau guard. Cái khó là **giải thích vì sao** đủ.
- Câu Linux/Windows: hãy dựa vào một câu duy nhất trong tài liệu ở mục 1.8, đừng dựa vào kinh nghiệm "trên máy tôi chạy được".
- Mở rộng class: đoán trước khi chạy, và nếu kết quả ngược đoán, tìm xem **định nghĩa nào** con nhìn thấy được khi import lại.

## Khó

**Bài 1 — Bốn workload, bốn quyết định.**
- Mỗi ô trong bảng chỉ có ý nghĩa khi bạn nói được nó đo cái gì **chung** với các ô khác (cùng số việc? cùng dữ liệu?).
- W1 chậm gấp ~5 lần khi đổi sang `Pool`: hãy tách hai khoản mục 1.9 đã gọi tên, rồi xem khoản nào tăng theo số lần chờ.
- Điều kiện "file 200 MB": cái gì giờ là nút cổ chai — CPU, RAM, hay băng thông? Trả lời xong thì một cột trong bảng không còn nghĩa; chỉ ra cột nào.
- Câu "chỉ một thay đổi trong cách chia việc": đây là ý tưởng về **gộp việc**, không phải API mới. Gợi ý duy nhất: đếm số lần trả phí khởi động, đừng đếm số việc.

**Bài 2 — Hai trường, một lịch trình.**
- Lịch trình của bạn phải **chỉ ra được** dòng nào của thread A nằm giữa hai dòng nào của thread B. Nếu không viết được như vậy, đó chưa phải lịch trình.
- Bất biến tốt là bất biến kiểm được **sau mỗi lời gọi**, không chỉ sau cùng.
- Thiết kế hai lock: đưa chính lịch trình của bạn vào đó và xem nó còn chạy được không. Đừng trả lời bằng cảm giác "hai lock thì an toàn hơn".
- Ý "cấm lock": một cấu trúc trả lời bằng cách **gom về một chủ**, một cấu trúc trả lời bằng cách **tách thế giới**. Mỗi cái đổi gì trong bảng chi phí của bạn?

**Bài 3 — Bộ chia việc không treo.**
- Vẽ hai hàng đợi trước khi code, và ghi rõ ai put/ai get ở mỗi cái — đây là chỗ program của bạn sẽ treo nếu vẽ sai.
- `maxsize`: bất biến đến từ chính tham số, nên đừng đi đo nó bằng cảm giác. Hiện tượng người phát việc bỗng chậm lại khi hàng đợi đầy đã được **đặt tên** ở mục 1.7.1 — việc của bạn là nói rõ ai đang chặn ai, và chặn ở lời gọi nào trong code của bạn.
- Câu "200 việc, 3 worker, maxsize = 6": trả lời bằng lập luận từ bất biến, rồi kiểm chứng bằng cách in độ dài hàng đợi lớn nhất (một con số đo được không thay thế lập luận, và ngược lại).
- Shutdown là một **giao thức**, không phải một dòng `join()`: đếm số vé ra theo số người nhận, và báo cáo `(số kết quả, is_alive, exitcode)`.
- Ý worker gặp dữ liệu hỏng: chiến lược nào khiến **báo cáo cuối** của bạn tự đủ để phát hiện mất việc? Viết báo cáo đó thành một dòng kiểm được bằng test.
