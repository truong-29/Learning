# Bài 12 — Bài tập

> Track: Nâng cao (Advanced) · Bài 12
> Độ khó: Khó (Hard)

Ba bài khó của dự án không cái nào yêu cầu viết thêm một tầng kiến trúc. Chúng yêu cầu ba thứ mà chỉ dự án mới buộc bạn làm: **chạy trọn một vòng tối ưu có bằng chứng**, **mở một khả năng mới mà không mở phạm vi**, và **từ chối đúng lúc với đúng lý do**. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

---

1. **Một vòng tối ưu trọn vẹn.** *(mục 1.11 + toàn bộ Bài 10)*

   Đây là bài **duy nhất** trong dự án yêu cầu chạy đủ sáu bước của Bài 10 trên code của `tim_cuu`.

   - **Sáu bước, theo đúng thứ tự, mỗi bước để lại một dòng trong báo cáo của bạn:**
     đo → xác định chỗ → nêu giả thuyết → đổi **một** thứ → đo lại → kiểm hành vi không đổi.
   - **Dữ liệu:** tự dựng một workload có **bật** số đủ lớn để đo (ví dụ dựng `TAI_LIEU` gồm hàng trăm bản ghi **cùng hình dạng**, đúng như mục "Một vòng đo, trên đúng hình dạng dữ liệu này" của ví dụ tổng hợp). Nói rõ `n` bạn dùng.
   - **Bằng chứng được chấp nhận:**
     - **tên hàm** xuất hiện đầu bảng theo `cumtime`;
     - **`ncalls`** của ít nhất hai hàm, kèm một quan hệ giải thích được (ví dụ `ncalls = số tài liệu`, hoặc `= số tài liệu × số term`);
     - **số thao tác** đếm được bằng code của chính bạn;
     - một **quan hệ boolean** cho hành vi: `truoc == sau`, `len(truoc) == len(sau)`.
   - **Bằng chứng bị từ chối:** giây làm điều kiện đúng/sai; byte làm ngưỡng; "nhanh hơn rõ rệt"; profiler dùng như benchmark; `getsizeof` dùng như dung lượng; kết luận so sánh Python với C.
   - **Nếu bạn dùng `timeit.repeat`:** `number` và `repeat` có số nhỏ và phải được nêu; kết quả trình bày bằng **cấu trúc** (mấy lần đo, bao nhiêu giá trị phân biệt, toàn bộ dương), và `min()` chỉ được gọi là **cận dưới xấp xỉ ít bị nhiễu trên máy này lúc này**.
   - **Nếu bạn dùng `tracemalloc`:** chỉ được nói tới **dòng nguồn** cấp phát và hướng delta; không được gọi đó là RAM của tiến trình.
   - **Đổi MỘT thứ.** Đổi hai thứ cùng lúc thì dù kết quả có tốt lên, vòng đo của bạn không dạy bạn gì — và người review không biết tin cái nào.
   - **Nộp:** sáu dòng tương ứng sáu bước, hàm trước và sau, và bộ test chạy **trước** và **sau** với cùng kết quả.

   Câu hỏi bắt buộc: giả thuyết của bạn có dạng *"[hàm] đắt vì [cơ chế]"* với cơ chế **đo được** không, hay nó là "vì Python chậm"? Nếu sau khi đổi mà `ncalls` của hàm đó **không đổi**, bạn vừa có thêm bằng chứng gì?

2. **Tìm theo tiền tố, không thêm cấu trúc mới.** *(mục 1.5 + Bài 03 mục 1.4)*

   Thêm khả năng "tài liệu nào có term **bắt đầu bằng** `chuoi`" vào `tim_cuu`, trong khi **chỉ** được dùng những gì đã học.

   - **Được dùng:** `sorted`, `bisect.bisect_left`, so sánh chuỗi, `startswith`, `set`/`dict`, registry chiến lược và cơ chế `choices` đã có.
   - **Không được dùng, và không được "viện":** trie, cấu trúc tiền tố tối thiểu (LCP), cây tìm kiếm tổng quát, một thư viện nào mới, hay một họ thuật toán chưa học ở Bài 11 mục 1.12.
   - **Hợp đồng:**
     - input là **một** tiền tố đã đi qua **đúng** hàm chuẩn hóa của dự án (`thanh_lieu`);
     - output vẫn là các dòng `ten`, `so_lan`, `xep_hang` theo **thứ tự chuẩn đã chốt**;
     - không term nào khớp → `"khong co"` + mã exit `1` (giống hệt `tim` thông thường);
     - ba lệnh cũ (`dap-mo`, `tim`, `bao-cao`) phải **pass nguyên vẹn** — nộp kèm kết quả chạy test.
   - **Ba ca biên phải chạy và báo cáo:**
     - tiền tố rỗng, và tiền tố chỉ toàn dấu câu;
     - tiền tố **không** qua chuẩn hóa (gõ `"Bao"` trong khi term trong chỉ mục là `"báo"`) — kết quả là gì, và đó là lỗi hay là hợp đồng?
     - hai term mà một là tiền tố của cái kia (`"kho"` và `"khoan"`), cùng tồn tại trong chỉ mục.
   - **Độ phức tạp:** tự suy từ hai con số bạn thật sự làm: sắp bao nhiêu phần tử một lần, và mỗi truy vấn đọc bao nhiêu phần tử. Nói rõ cái gì là `O(log ...)`, cái gì là `O(...)` theo **số term khớp**, và vì sao tổng không quay về "duyệt lại toàn bộ chỉ mục mọi lần".
   - **Thiết kế:** tiền tố là **một chiến lược trong registry** hay **một lớp nằm dưới** mọi chiến lược? Chọn một, và bảo vệ bằng đúng tiêu chí "caller không phân nhánh theo kiểu" của Bài 08 mục 1.6.

   Nộp: hàm mới, ba ca biên đã chạy, kết luận độ phức tạp, và **một dòng** nói về cái bạn *không* dựng — vì sao với bộ dữ liệu của dự án này nó không cần thiết.

3. **Ba điểm trong pipeline: thread, process, asyncio, hay không.** *(Bài 06 + Bài 07 — chỉ lập luận, không code)*

   Một reviewer đề xuất tăng tốc `tim_cuu` bằng đồng thời. Bạn phải trả lời cho **ba điểm** trong pipeline. Bài này **không** cho phép viết một dòng `threading`/`multiprocessing`/`asyncio` nào; sản phẩm duy nhất là **một bảng**.

   **Ba điểm:**

   - **(1)** Đọc `du_lieu.json` từ đĩa và `json.load` nó.
   - **(2)** Dựng chỉ mục đảo cho toàn bộ tài liệu đã nằm trong bộ nhớ.
   - **(3)** Chạy 200 truy vấn đã có sẵn trong bộ nhớ và ghi từng kết quả ra một file riêng.

   **Bảng nộp — đúng 3 hàng × 4 cột:**

   | # | Điểm pipeline | Quyết định (thread / process / asyncio / không) | Bằng chứng | Cái giá / đánh đổi |
   |---|---|---|---|---|
   | (1) | đọc + parse một file | | | |
   | (2) | dựng chỉ mục, CPU thuần | | | |
   | (3) | 200 truy vấn + ghi file | | | |

   - **Cột "Bằng chứng" là cột được chấm.** Mỗi ô phải trỏ về **một sự kiện đã có trong chương trình**: một con số đã đo ở Bài 06 hoặc Bài 07, một câu tài liệu **có đóng phạm vi** ("trên CPython 3.11"), hoặc chi phí mà chính dự án của bạn đếm được. Không ô nào được chỉ bằng tính từ.
   - **Cấm tuyệt đối:** mọi phát biểu đại loại "Python không chạy được nhiều luồng", "GIL làm mọi thứ chậm", "thread vô dụng". Bài 06 mục 1.5 đã đặt phát biểu GIL **trong phạm vi CPython 3.11** và đã đo một hiện tượng cụ thể; nếu ô của bạn rộng hơn cái đã đo, nó sai.
   - **Ba phân biệt phải xuất hiện đâu đó trong bảng của bạn** (không nhất thiết ở đủ cả ba hàng): **chờ** khác **tính** (Bài 06 mục 1.2); phí khởi động + phí serialize của process (Bài 06 mục 1.9 và Lỗi thường gặp số 9); "một chỗ không chịu nhường thì cả vòng lặp tắc" (Bài 07 mục 1.3).
   - **Đánh đổi phải nói thật:** với một file sáu tài liệu, câu trả lời đúng nhất có thể là "không làm gì cả, vì phần việc quá nhỏ so với phí dựng rạp". Nói điều đó **kèm số** chứ không kèm cảm giác.

   Nộp thêm **ba câu**, mỗi câu trỏ đúng một mục đã học:

   - (a) Nếu point (2) thật sự là điểm nghẽn trên dữ liệu lớn, hướng nào của Bài 06 là hợp lý **trước** khi nghĩ tới song song? Trả lời bằng một câu về **thuật toán/cấu trúc dữ liệu**, trích Bài 10 mục 1.5.
   - (b) `asyncio` mua được gì ở đây, và phải trả bằng cái gì về **hình dạng code**? Trả lời bằng câu trích giới hạn đã ghi ở Bài 07 mục 1.11.
   - (c) Điểm nào trong ba điểm **không** có tính chất "một chỗ chặn thì tất cả đứng", và vì sao điều đó quyết định câu trả lời?

---

## Tiêu chí chấm của ba bài

| Bài | Đạt khi | Không đạt khi |
|---|---|---|
| H1 | sáu bước có đủ sáu dòng bằng chứng, và `truoc == sau` | có "nhanh hơn" mà không có số đếm; hoặc đổi hai thứ một lúc |
| H2 | lệnh cũ nguyên vẹn, độ phức tạp tự suy được, không import mới | dựng cây tiền tố; hoặc kết luận bằng "nhanh hơn"; hoặc làm sai `va`/`hoac` |
| H3 | mỗi ô bằng chứng trỏ về một sự kiện có thật và **đúng phạm vi** | khái quát hóa GIL quá cái đã đo; hoặc chọn "không" mà không có số |

Bài H3 có một bẫy mà nhiều người rơi: **câu trả lời đúng cho cả ba hàng có thể là "không"**. Điều đó không làm bài dễ hơn — nó làm phần khó chuyển sang chỗ khác: bạn phải chứng minh được **tại sao** phần việc quá nhỏ, bằng những con số mà Bài 06 và Bài 07 đã đo, chứ không phải bằng cảm giác "máy tôi đủ nhanh".
