# Bài 03 — Bài tập

> Track: Nâng cao (Advanced) · Bài 03
> Độ khó: Trung bình (Medium)

Ba bài dưới đây ghép tìm kiếm/sắp xếp với nhau và với các bài trước: docstring + test giữ tiền đề (Bài 11 Track 02), `Counter` và dict (Bài 09 Track 02), chi phí theo hình dạng dữ liệu (Bài 01 Track 03). Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Hai lỗi trong cùng một hàm.** Cho:
   ```python
   def tim_chuoi(ds, x):
       trai, phai = 0, len(ds)
       while trai < phai:
           giua = (trai + phai) // 2
           if ds[giua] < x:
               trai = giua
           else:
               phai = giua
       return trai if trai < len(ds) and ds[trai] == x else -1
   ```
   - Chạy `tim_chuoi([1, 3, 5, 7, 9, 11], 3)`. Trên máy soạn bài, một phiên bản có chốt an toàn 200 vòng đã phải bỏ cuộc (**201** lần lặp). Giải thích vì sao **dữ liệu đã sắp** mà hàm vẫn không trả lời được: chỉ mặt một dòng và bất đẳng thức bị vi phạm.
   - Sửa dòng đó. Rồi kiểm lại bằng cách chạy hàm trên **mọi** giá trị có trong list và mọi giá trị không có, từ `-1` đến `12`: với mỗi `x`, kết quả phải khớp `ds.index(x)` (hoặc `-1`). Viết vòng lặp kiểm tra đó bằng code, đừng kiểm bằng mắt.
   - Thêm **một dòng** để hàm không bao giờ âm thầm nhận dữ liệu chưa sắp; nói rõ dòng đó đổi chi phí của hàm thành gì.
   - Trả lời: cùng bài toán, dùng `bisect_left` thì khác gì ở (a) điều kiện vòng lặp, (b) giá trị trả về khi `x` không có?

2. **Ba phép đếm, không phép nào duyệt.** Cho `cot = [16, 30, 48, 48, 52, 78, 84, 87, 88, 94]` (đã sắp, tăng dần):
   - Viết `dem_be_hon(cot, x)`, `dem_be_hon_or_bank(cot, x)`, `dem_trong_khoang(cot, a, b)` (đoạn `[a, b)`) **chỉ dùng** `bisect_left`/`bisect_right` và `len(cot)`.
   - Kiểm cả ba trên `x` (và cặp `a, b`) chạy từ `0` đến `100` bước 2, so với `sum(1 for v in cot if ...)`. Máy soạn bài, với `x = 48`: `dem_be_hon` = **2**, `dem_be_hon_or_bank` = **4**; và với `a, b = 48, 88` thì `dem_trong_khoang` = **6**.
   - Trả lời: chi phí **một** câu hỏi của mỗi hàm là gì, và của cả bài kiểm tra 51 câu hỏi là gì? Chỉ ra chỗ bạn vừa trả `O(n)` để đổi lấy `O(log n)` mỗi câu.
   - Mở rộng (không bắt buộc): với một cột chứa **toàn bộ giá trị bằng nhau** (`[7] * 1000`), ba hàm của bạn trả lời gì? Có hàm nào bị sai không, hay cả ba đều đúng vì một lý do chung?

3. **Chọn thuật toán theo dữ liệu thật.** Bảng điểm của một lớp được cập nhật liên tục: mỗi phút có thêm một dòng, và cuối buổi cần in ra **toàn bộ** theo điểm giảm dần.
   - Dùng hàm `chen(ds)` ở Lỗi thường gặp số 7 (đếm số phép so sánh). Đo trên ba dữ liệu `n = 1000`: (i) đã sắp, chỉ đổi hai phần tử cuối; (ii) sắp ngược; (iii) ngẫu nhiên theo `random.Random(4).shuffle(list(range(1000)))` (seed để kết quả của bạn **tái lập được**). Máy soạn bài: (i) là **1 000**, (ii) là **499 500**, (iii) là **255 562**.
   - Với mỗi dữ liệu, so số phép so sánh của `chen` với `sorted(...)` — nhưng **đừng** so bằng thời gian; hãy so bằng lập luận bậc và chỉ ra phát biểu nào của Bài 01 (mục nào?) cho phép bạn kết luận.
   - Quyết định: bạn ship `chen` tự viết, `sorted`, hay `heapq.nlargest` cho ca này? Bảo vệ lựa chọn bằng **ba** tiêu chí: chi phí khi dữ liệu gần có trật tự, bộ nhớ phụ, và độ dễ đọc với người khác.
   - Trả lời: vì sao `random.Random(4)` (hoặc seed nào bạn chọn) là một phần của phép đo, không phải chi tiết rườm rà?
