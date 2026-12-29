# Bài 07 — Gợi ý hướng dẫn

> Track: Nâng cao (Advanced) · Bài 07

Trang này **không cho lời giải sẵn**: không khối code nào để chép, không gợi ý nào nói "dùng `gather`" hay "dùng `TaskGroup`" thay bạn. Mỗi gợi ý chỉ hỏi lại **một câu hỏi** mà bài này đã trả lời ở mục được dẫn. Nếu bí, đọc đúng số mục.

## Dễ

**Bài 1 — Object hay kết quả.**
- Câu hỏi định mệnh: "dòng `ghi(1)` có làm thân hàm chạy không?" — đáp án nằm ở một câu nguyên văn trong mục 1.2, không nằm ở cảm giác.
- Để biết `DU` chưa đổi mà không cần in, có **hai** cách kiểm: nhìn list, và nhìn `type(...).__name__` của object. Bài này muốn bạn dùng cả hai.
- Câu `asyncio.run` vs `await`: khác nhau ở **ai** dựng vòng lặp, không ở việc nào chạy.

**Bài 2 — Việc nào chưa từng được giao.**
- Đếm theo hàng: mỗi cách có mấy lời gọi tạo coroutine, mấy lời gọi đưa việc vào loop, mấy lời gọi **chờ**. Ba con số đó thường khác nhau, và chính chỗ lệch nhau là nội dung câu trả lời.
- Ý "không ai giữ reference": đừng suy luận từ "thường là nó vẫn chạy". Đọc lại đoạn Important trong mục 1.6 và trả lời bằng đúng cơ chế vòng lặp giữ task kiểu gì.
- Hai số liệu `[2]` và `[]` không mâu thuẫn nhau: cả hai đều là **cùng một cơ chế dọn dẹp**. Câu hỏi để phân biệt chúng là dòng ghi nằm **trước hay sau** điểm nhường đầu tiên, chứ không phải "task có chạy không".

**Bài 3 — Ba kết quả, hai thứ tự.**
- Vẽ hai mũi tên: một mũi tên "thứ tự bạn đưa vào", một mũi tên "thứ tự xong việc". Mục 1.7 nói cái nào được bảo đảm bằng hợp đồng.
- `kq[1]` đúng là phần tử thứ hai vì lý do **dữ liệu**, không vì lý do thời gian. Tìm câu văn trong tài liệu mà bạn đang dựa vào.
- Công cụ kiểm thứ tự: Track 03 đã cho bạn hai cách so sánh "không cần tin cảm giác" — một kiểm **đa tập** phần tử, một kiểm **dãy đã sắp xếp**. Kể tên và nói cái nào trả lời đúng câu hỏi ở đây.

**Bài 4 — Chỉ ra kẻ chiếm loop.**
- Một câu hỏi duy nhất cho mỗi dòng: "dòng này có **tra quyền điều khiển** về loop không?"
- Đoạn (b) là bẫy: nó có `sum`, tức là **tính**, và thêm `await` không thay đổi ai đang giữ CPU. Đọc lại hàng thứ ba của bảng mục 1.11.
- Câu "có bắt buộc sửa không": tiêu chí phải là một **quan sát đo được** (ai chờ ai bao lâu), không phải độ dài danh sách.

**Bài 5 — Bảng trạng thái của một lời hủy.**
- Ba thời điểm, ba câu hỏi khác nhau: "đã xin chưa" / "vòng lặp đã kịp chạy chưa" / "task đã ngã ngũ chưa".
- `cancel()` trả `True` ở thời điểm (b) nhưng `cancelled()` vẫn `False`: một câu trong mục 1.9 giải thích trọn khoảng cách đó.
- Ý thay `asyncio.sleep` bằng `time.sleep`: đây chính là chỗ bài Khó 2 bắt bạn đo, nên ở đây bạn chỉ cần **một câu lập luận** về điểm nhường.

## Trung bình

**Bài 1 — Bốn việc, hai hình dạng thời gian.**
- Trước khi đo, viết công thức bạn **đoán** cho từng cách (tổng hay max) — đó mới là cái để kiểm; giây chỉ là phương tiện.
- `ty_le ≈ 4,35` chứ không `≈ 2`: nếu con số của bạn ra `≈ 2` thì bạn đang so hai cái khác số việc.
- Cách C là phần khó: vòng `while` không `await` nghĩa là task **không nhả** loop. Hãy tìm dòng nào trong code của bạn là "thủ phạm", và nói bằng ngôn ngữ của mục 1.3.
- Khi chuyển sang test: một test kiểm `len` và `set` sẽ xanh trên mọi máy; một test kiểm `time < 0.1` sẽ đỏ trên một chiếc máy đang tải. Hãy viết cái trước.

**Bài 2 — Ba tầng bọc.**
- Ba hàng trong bảng của bạn chỉ khác nhau ở **một** câu hỏi: khi loop cắt ngang vì timeout, những việc đang sống đi đâu? Đọc mục 1.9 (hủy) rồi mới đọc mục 1.10 (timeout).
- Đừng nối (i) với kết quả của Lỗi thường gặp số 9 bằng cách "sửa" một trong hai: hai tình huống khác nhau ở **ai bị cancel**, không ở task nào dài hơn.
- `return_exceptions=True` đổi **cách trình bày**, không đổi **số phận** — hãy tìm dòng chứng minh điều đó ngay trong kết quả chạy của bạn.
- Ý nuốt `CancelledError` bên trong khối: đây là bug thật, và cái bạn mất hiện ra ở dòng `except` bên ngoài. Nói tên cơ chế mà `asyncio.timeout` dùng để biến yêu cầu hủy thành `TimeoutError`.

**Bài 3 — Sửa kẻ chiếm loop.**
- Sửa không cần sáng tạo: đúng một hàng trong bảng mục 1.11. Cái khó là **giải thích bằng một câu** vì sao `vong_khac` hết bị chen.
- Bản "tính" (câu tỉ số `1.09`) là chỗ bạn phải tự nhận ra `to_thread` **không** phải cây đũa thần: nó dời việc chờ ra khỏi loop, nó không nhân đôi CPU. Phạm vi của kết luận đó là gì — đọc lại cách bài trước phát biểu giới hạn GIL.
- Ba quyết định (a)(b)(c): đúng **một** câu thuộc bài này. Với câu không thuộc, nói tên bài chứa dụng cụ thay vì code nó ra.
- Vì sao không assert thứ tự của `vong_khac`: vì bạn chỉ có hợp đồng cho cái mà hợp đồng nói tới.

## Khó

**Bài 1 — Bốn ô lỗi.**
- Viết bảng bằng lập luận trước; nếu bạn phải chạy rồi mới điền, bạn đang kiểm tra chứ không phải suy luận.
- Cột "`log` sau khi chờ thêm" là cột quan trọng nhất: nó tách "chưa xong" khỏi "đã bị hủy". Đừng bỏ nó.
- Hai khẳng định kiểm được bằng code (`len(eg.exceptions)`, `isinstance(eg, Exception)`) là hai chỗ dễ nói sai nhất của bài này — đo, đừng nhớ.
- Câu "cần cả hai": bắt đầu bằng cách viết ra **cái thiếu** của từng ô, thay vì tìm API mới. Cái thiếu của `gather` là gì, và `TaskGroup` có bù được không?

**Bài 2 — Vòng đời của một lời hủy.**
- Ghi ba số liệu, không ghi "cảm giác": `cancel()` trả gì, trạng thái **ngay sau đó**, trạng thái **sau await**. Rất nhiều hiểu nhầm chết ở cột giữa.
- (ii) và (iv) đều cho `False` nhưng vì hai lý do khác nhau: một cái là "việc đã xong trước khi bạn kịp xin", một cái là… hãy tìm điểm khác nhau trong lifecycle.
- (v) là tình huống hợp pháp nhưng hiếm khi nên làm. Câu hỏi để tự trả lời: ai đang chờ `CancelledError` để kết thúc một cấu trúc lớn hơn bạn đang đứng trong?
- Bất biến dọn dẹp (tình huống vi) phải đúng cho **cả sáu** tình huống. Nếu bạn viết bất biến bằng từ "cancel thành công", viết lại bằng từ "đường ra".

**Bài 3 — Bộ xếp lịch theo lô, giữ thứ tự, không treo.**
- Vẽ hai list trước khi code: list input và list kết quả theo chỉ số. Toàn bộ "giữ thứ tự" nằm ở việc bạn ghi vào **chỉ số nào**, không nằm ở thứ tự hoàn thành.
- `so_lo` là hợp đồng bộ nhớ của bạn: hãy phát biểu nó thành một câu ("tại mọi thời điểm, số việc đang sống ≤ …") rồi mới chọn cấu trúc lặp.
- Chậm hơn bản không chia lô là **đo được** và **dự đoán được** — nhưng đừng trình bày giây; trình bày boolean và cái bạn đổi lấy.
- Chính sách lỗi: hai hợp đồng (A)/(B) khác nhau ở **một** chỗ — ai thấy exception. Chọn một, ghi rõ lên đầu hàm, rồi viết câu kiểm chứng minh đúng hợp đồng đó.
- Câu "chứng minh `so_lo = 2` chặn thật": con số lớn nhất bạn quan sát được chỉ là **chứng cớ**; bằng chứng là bất biến của vòng lặp lô. Hãy viết cả hai và chỉ ra cái nào là cái bạn sẽ giữ khi code đổi.
