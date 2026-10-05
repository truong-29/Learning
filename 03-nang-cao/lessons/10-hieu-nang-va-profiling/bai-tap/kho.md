# Bài 10 — Bài tập

> Track: Nâng cao (Advanced) · Bài 10
> Độ khó: Khó (Hard)

Ba bài chấm **kỷ luật đo**: bạn phải chọn đích tối ưu từ bằng chứng, từ chối một phép đo sai một cách có lý do, và nói được cái bạn **đổi** lấy cái bạn **được**. Không bài nào yêu cầu kết luận "nhanh gấp N"; không bài nào có ngưỡng giây hay ngưỡng byte. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Bốn ứng viên, một bằng chứng.** Module của bạn có bốn chỗ nghi ngờ:
   - (A) một hàm `tra_ten(kho, ten)` dùng `for` duyệt list để tìm một mã, gọi 200 000 lần;
   - (B) một vòng lặp dựng `list(d)` ở mỗi lần lặp để kiểm `in`;
   - (C) một hàm `tinh_phí(x)` được gọi 30 000 lần với cùng **năm** giá trị `x` lặp lại;
   - (D) một pipeline dựng toàn bộ 500 000 dòng vào list rồi mới lọc.

   Dùng profiler và/hoặc `tracemalloc` để **xếp hạng** bốn ứng viên theo chi phí thật trên **một** workload cố định của bạn (không cần workload của tôi). Với mỗi ứng viên, ghi: đích nào trong bốn đích của mục 1.5, bằng chứng là cột nào (`ncalls` / `cumtime` / delta theo dòng), và giả thuyết sửa.
   - Chọn **một** để sửa trước. Bảo vệ lựa chọn bằng **hai** con số đếm được (ví dụ `ncalls`, số khóa, số dòng vào) — không dùng chữ "nhiều nhất" mà không có số.
   - Sửa xong, chạy lại **một** phép đo và **một** phép kiểm hành vi. Viết cả hai thành hai dòng, và giải thích vì sao thiếu một trong hai thì bài chưa xong.
   - Câu phản-biện: (C) là memoization — bài 02 đã dạy. Ở đây nó **đáng** hay **không đáng**? Trả lời bằng profiler của bạn (`ncalls` của hàm đó là bao nhiêu) chứ không bằng "cache thường nhanh hơn". Cache đó đổi gì trong ảnh chụp `tracemalloc`?
   - Phần khó nhất: nếu (A) và (D) **cùng lúc** biến mất khỏi bảng xếp hạng sau khi bạn sửa (B), điều đó kết luận gì về thứ tự tối ưu — và nó có phải "B chậm nhất" không?

2. **Từ chối một phép đo.** Đồng nghiệp gửi ba mảnh evidence, mỗi mảnh trông rất hợp lý. Với **từng** mảnh: nói nó đang định chứng minh gì, chỉ ra **một** lỗi làm kết luận không đứng được, và đề xuất phép đo thay thế đúng mà vẫn khả thi.
   - (i) "`sum(x*x for x in data)` chạy 1,9 s; `sum(map(lambda x: x*x, data))` chạy 1,1 s trong `cProfile` của tôi → dùng `map`."
   - (ii) "Tôi đo `timeit` với `number=1, repeat=1`, ra 0,004 s → nhanh gấp 200 lần bản cũ (0,8 s)."
   - (iii) "`sys.getsizeof(bang)` = 184 byte, nên bảng tra của tôi gần như miễn phí."
   - Với (ii): viết lại **bốn** tham số của phép đo đúng, và giải thích vì sao hai bản được so phải dùng chung cả bốn.
   - Với (iii): dùng `tracemalloc` để đổi câu hỏi "object này to không?" thành câu hỏi đúng hơn — câu nào?
   - Chấm theo độ nghiêm trọng: lỗi nào trong ba mảnh **nguy hiểm nhất** vì nó im lặng (kết luận vẫn có vẻ hợp lý), và vì sao? Gợi ý: một trong ba cái nằm ở việc **chọn dụng cụ**, không ở việc chọn tham số.
   - Câu chốt: khi nào bạn được phép nói "không tối ưu nữa"? Trả lời bằng tình huống cụ thể, có số đếm (ví dụ: sau khi `ncalls` đầu bảng giảm còn … và `cumtime` của nhánh đó không còn ở đầu).

3. **Đổi thời gian lấy bộ nhớ — và ngược lại, có báo cáo.** Chọn **một** trong hai trade-off và làm tới nơi tới chốn:
   - **T1:** pipeline sinh dữ liệu (generator, không vật hóa) ↔ bản dựng list rồi dùng nhiều lần.
   - **T2:** cache kết quả (`dict` nhớ theo khóa) ↔ tính lại mỗi lần.
   - Trình bày: (a) hợp đồng hành vi — hai bản phải trả **cùng** kết quả cho cùng input, kiểm bằng một dòng so sánh; (b) phía **thời gian** — `timeit.repeat` cả hai, trình bày bằng quan hệ, không bằng giây; (c) phía **bộ nhớ** — `tracemalloc` với `compare_to("lineno")`, trình bày bằng "dòng cấp phát lớn nhất có thuộc file này không" và "delta dương hay không", không trình bày byte.
   - Nói rõ **cái đổi**: T1 đổi "giữ cả cụm" lấy "đi qua một lần"; T2 đổi "nhớ thêm" lấy "tính ít hơn". Phát biểu của bạn phải có điều kiện về **số lần dùng lại** (đọc lại Bài 05: tiết kiệm chỉ thật khi *nguồn* cũng được sinh lười).
   - Vẽ (bằng lời) đường ranh giới: ở dữ liệu như thế nào thì T1/T2 **thua**? Nói bằng hai biến bạn điều khiển được khi đo (`số dòng`, `số lần dùng lại`), và kiểm bằng hai phép đo chứ không bằng tranh luận.
   - Phần khó nhất: một bạn khác đề xuất giải pháp thứ ba — "dùng `asyncio` để ghi song song". Bài này đã dạy cách trả lời: **đích nào** trong bốn đích (mục 1.5) mà asyncio không chạm vào, và bạn cần phép đo nào để chứng minh điều mình nói thay vì cãi nhau bằng ý kiến?
