# Bài 10 — Gợi ý hướng dẫn

> Track: Nâng cao (Advanced) · Bài 10

Trang này **không đưa con số và không chọn đích tối ưu thay bạn**: không gợi ý nào nói "hàm nào đắt nhất", "chọn (A) hay (D)", "cache chỗ đó", và không gợi ý nào nêu tỉ số tốc độ hay số byte. Mỗi gợi ý chỉ trả lại một câu hỏi về **phép đo** và một số mục để đọc lại.

## Dễ

**Bài 1 — Bốn phát biểu, bốn số phận.**
- Với mỗi phát biểu, hỏi đúng một câu: "phép đo này có **chứa** thông tin để kết luận điều đó không?" (d) là câu hỏi về **thiết kế phép đo**, không về tốc độ.
- Với (b): bạn cần bỏ đúng một từ và thêm đúng một cụm nhãn. Tìm từ đó.
- Số lần đo và số vòng trong một lần đo là hai thứ khác nhau — phát biểu nào trong bốn cái dùng nhầm?

**Bài 2 — Hai cột, hai câu trả lời.**
- Đọc lại định nghĩa **nguyên văn** của `tottime` và `cumtime` (mục 1.3). Mỗi câu hỏi của bài chỉ được trả lời bằng một trong hai định nghĩa đó.
- Câu "60 lần" là quan hệ giữa **hai cột của cùng một dòng** — nó mô tả cấu trúc gọi, không mô tả tốc độ. Nói tiếp một câu về cấu trúc đó.
- `ncalls` trả lời kiểu câu nào mà `cumtime` trả lời không được? Viết câu của bạn ở dạng "hàm … được gọi … lần".

**Bài 3 — Profiler hay benchmark.**
- Với mỗi tình huống, chỉ chọn sau khi trả lời: "câu hỏi này có liên quan gì tới **tuyệt đối** không?" Có → dụng cụ nào của bài cho phép nói về tương đối?
- (d) không phải chuyện tốc độ: nó là chuyện **hành vi không đổi**. Dụng cụ nào trong bài này thực sự kiểm được điều đó?
- (e): đừng vội phán "đúng/sai". Hỏi "hai bên có bị dụng cụ đo tác động **như nhau** không?" — tài liệu có một câu trả lời sẵn cho bạn.

**Bài 4 — Setup nằm ở đâu.**
- Chạy thử: `timeit("dau_vao", setup="import random; dau_vao = [1, 2, 3]", number=5)` rồi đọc lại `stmt` của bạn và đếm số lần dòng `stmt` chạm vào việc dựng dữ liệu.
- `number` lớn lên làm gì với thời gian một lần đo, và `repeat` lớn lên làm gì với **độ tin** của kết luận? dụng cụ nào sinh ra để khỏi phải chọn `number` bằng cảm giác?
- Câu hỏi thật của ý cuối: hai tham số đó đo **hai trục** nào?

**Bài 5 — Nông hay sâu.**
- Trước khi đo, dự đoán theo hình dạng: object nào có nhiều object con hơn? `getsizeof` có nhìn thấy phần đó không (đọc lại Bài 05)?
- Với `tracemalloc`: bạn cần **hai** snapshot, không phải một — và bạn cần chỉ định nhóm theo gì để ra **dòng source**?
- Kết luận "RAM tiến trình" nằm ngoài hai dụng cụ này. Chỉ đúng câu tài liệu về domain làm giới hạn.

## Trung bình

**Bài 1 — Tìm điểm nghét trong một workload nhiều hàm.**
- Trích **tên** và `ncalls` trước, thời gian sau. Nếu bảng của bạn chỉ có thời gian, bạn đang làm lại lỗi số 3–4 của trang Lỗi thường gặp.
- Giả thuyết tốt có dạng "[hàm] đắt vì [cơ chế]" với cơ chế **đo được** — số lần gọi, hoặc việc làm lại bên trong. Nếu cơ chế của bạn là "vì Python chậm", viết lại.
- Sau khi đổi một thứ: nhìn `ncalls` của helper. Nó đổi bao nhiêu lần thì giả thuyết của bạn có bao nhiêu bằng chứng.
- Câu "vì sao `chay` đầu bảng mà không tự thân đắt nhất": trả lời bằng tên hai cột, không bằng lập luận.

**Bài 2 — So sánh công bằng.**
- Viết bốn tham số ra **trước** khi chạy. Nếu hai bản của bạn không cùng bốn giá trị đó, bạn chưa so sánh, bạn đang kể hai câu chuyện.
- Chạy lần hai là phần khó nhất của bài: kết luận nào của bạn vẫn còn nguyên sau lần hai, kết luận nào cần đổi **một từ**?
- `repeat` nhiều lên đổi cái gì trong danh sách kết quả, và `number` nhiều lên đổi cái gì? Một trong hai cái đó đổi **kết luận quan hệ** của bạn, cái kia thì không — tìm ra cái nào.
- Câu cuối: phát biểu của bạn có đang vô tình trở thành **ngưỡng** cho người khác không?

**Bài 3 — `getsizeof` hay `tracemalloc`.**
- Mỗi câu hỏi của bài này có một từ khóa: "riêng object" ↔ "ai cấp phát". Gán dụng cụ theo từ khóa, đừng theo thói quen.
- Ca `del` ngay sau khi dựng: ba số (current/peak/delta) không giống nhau về **cái chúng nhớ được**. Cái nào nhớ cái đã giải phóng?
- Trước khi viết kết luận, tự kiểm: "kết luận này có phụ thuộc máy không?" Nếu có, nó là quan sát — và phải mang nhãn đó.
- Câu domain: tài liệu nói Python allocations ở domain nào, và điều đó loại kết luận nào ra khỏi phạm vi bài?

## Khó

**Bài 1 — Bốn ứng viên, một bằng chứng.**
- Xếp hạng bằng **một** workload duy nhất và giữ workload đó cho tới cuối bài. Đổi workload giữa chừng = đổi luôn thứ hạng.
- Mỗi ứng viên ứng với một đích trong mục 1.5. Nếu hai ứng viên cùng một đích, bạn đang nhìn hai triệu chứng của cùng một bệnh — hoặc chưa đọc kỹ.
- Chọn một để sửa trước: bảo vệ bằng **số đếm** (`ncalls`, số khóa, số dòng), không bằng tính từ.
- Với (C): trước khi cache, tìm `ncalls` thật của hàm đó **trên workload của bạn**. Cache có đáng ở `ncalls` nào thì chưa có dữ kiện ở đây để trả lời — đo, rồi hãy quyết.
- Câu "cả A và D biến mất sau khi sửa B": hiện tượng đó nói về **thứ tự** đo-để-làm-gì, không phải về B. Viết lại kết luận cho đúng tầm của nó.

**Bài 2 — Từ chối một phép đo.**
- Với mỗi mảnh: viết ra **kết luận mà người đo muốn nói**, rồi hỏi "phép đo này có chứa thông tin đó không, và chỉ nó thôi không?"
- (i): lỗi nằm ở **dụng cụ** hay ở **dữ liệu**? Hai chuyện đó khác nhau và bạn phải nói đúng cái.
- (ii): đếm xem có bao nhiêu lần đo được thực hiện. So sánh hai con số 0,004 và 0,8 có hợp lệ không nếu mỗi bên chỉ có một lần đo?
- (iii): "gần như miễn phí" là kết luận về **cái gì**? Dụng cụ nào trả lời được câu đó (mục 1.4 có hai ứng viên).
- Câu "nguy hiểm nhất vì im lặng": một trong ba mảnh có kết luận **nghe vẫn đúng** — đó chính là dấu hiệu. Tìm mảnh đó bằng cách hỏi "nếu tôi tin nó, tôi sẽ sai ở bước nào sau này?"
- Câu chốt "khi nào dừng": điều kiện dừng phải viết được bằng **số** từ báo cáo của bạn, không bằng cảm giác "đủ nhanh rồi".

**Bài 3 — Đổi thời gian lấy bộ nhớ.**
- Chọn trade-off **trước khi** nghĩ đến code. Phần (a) — hành vi không đổi — là điều kiện vào cửa; làm nó thành một dòng kiểm được.
- Với mỗi phía (b) và (c), tự hỏi: "kết luận này có đứng vững trên máy khác không?" Nếu không, đổi nó thành quan hệ hoặc boolean.
- Đường ranh giới: bạn có **hai biến điều khiển được** (số dòng, số lần dùng lại). Giữ một biến cố định khi đổi biến kia — nếu không, bạn đang lặp lại đúng lỗi của Bài 2.
- Câu asyncio: đừng trả lời bằng ý kiến. Đích nào trong bốn đích liên quan tới **số việc đang chờ cùng lúc** và đích nào liên quan tới **số thao tác**? dụng cụ nào của bài 06–07 nằm ở đích kia?
