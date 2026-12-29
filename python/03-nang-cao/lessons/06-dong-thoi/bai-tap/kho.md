# Bài 06 — Bài tập

> Track: Nâng cao (Advanced) · Bài 06
> Độ khó: Khó (Hard)

Ba bài sau chấm **lập luận về chi phí và lịch trình**, không chấm số dòng: chọn mô hình cho một workload có số liệu; chứng minh một race bằng lịch trình chứ không bằng kết quả; và thiết kế một bộ chia việc không treo. Không bài nào bắt bạn đoán thứ tự in, và không bài nào yêu cầu "số lần mất bao nhiêu". Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Bốn workload, bốn quyết định.** Bảng dưới là số **đo trên máy soạn bài** (CPython 3.11.9, Windows 10, 8 logical CPU) — quan sát, không phải định luật:
   | Workload | Tuần tự | Thread | `Pool` |
   |---|---:|---:|---:|
   | W1: 8 việc chờ 0,3 s mỗi việc | — | **0,30 s** | **1,55 s** |
   | W2: 8 việc CPU nhỏ | **0,07 s** | — | **0,87 s** |
   | W3: 8 việc CPU lớn | **0,16 s** | **0,16 s** | — |
   | W4: 16 việc CPU lớn | **0,45 s** | — | **0,35 s** |
   - Với từng dòng, giải thích **bằng cơ chế** (ai chờ, ai bị chặn, phí nào trả một lần), không bằng "nhanh hơn/chậm hơn". Vì sao W1 dùng `Pool` lại **chậm gấp ~5 lần** trong khi nó cũng có 8 việc?
   - Điều kiện bị đổi: giờ mỗi việc của W2 phải **đọc một file 200 MB** rồi trả về một con số. Mô hình nào bạn chọn, và con số nào trong bảng trở nên vô nghĩa? Chỉ ra một **tài nguyên** khác giờ là nút cổ chai.
   - W3 không có ô `Pool` vì bạn chưa đo: hãy đoán ô đó lớn hơn hay nhỏ hơn `0,16 s`, rồi **đo thật** và giải thích nếu đoán sai. Kết luận nào của mục 1.5 bị thử thách ở đây?
   - Viết ra **một** câu cho mỗi ô rỗng mà bạn không đo: bạn sẽ cần dữ liệu gì để không phải đoán?
   - Phần khó nhất: với W4, tách hai con số — thời gian dựng rạp (khởi động worker + pickle) và thời gian diễn. Bạn có thể làm gì với **chỉ một** thay đổi trong cách chia việc để rạp bớt ăn, mà không đổi số worker?

2. **Hai trường, một lịch trình.** Một bảng điểm chia sẻ có hai trường phải luôn khớp nhau:
   ```python
   DIEM = {"An": 10}
   SOPHAN = {"An": 1}          # so lan cong da duoc ghi vao DIEM["An"]
   ```
   - Viết lịch trình (dạng bảng sáu hàng như mục 1.4) của **hai** lời gọi `cong(ma, n)` xen kẽ nhau để kết thúc với `DIEM["An"]` và `SOPHAN["An"]` **mâu thuẫn** (điểm đã cộng hai lần, số lần cộng mới ghi một). Nêu rõ từng bước ĐỌC/TÍNH/GHI của mỗi thread.
   - Bất biến nào đã bị phá? Viết nó thành **một** câu mà một test có thể kiểm sau mỗi lời gọi.
   - Một đồng nghiệp đề nghị: "khóa `DIEM` khi sửa `DIEM`, khóa `SOPHAN` khi sửa `SOPHAN`" — tức hai lock riêng. Lịch trình của bạn có còn phá được bất biến không? Trả lời bằng cách **chỉ lại lịch trình** vào thiết kế hai-lock đó.
   - Nếu **cấm** dùng lock, kể **hai** cấu trúc khác nhau cho cùng bài toán mà race biến mất: một cấu trúc đổi *ai sở hữu dữ liệu*, một cấu trúc đổi *mô hình tiến trình*. Với mỗi cấu trúc: nói rõ cái giá (bộ nhớ phụ, serialize, hay chi phí chờ) và khi nào cái giá đó không đáng.
   - Câu chốt: điều gì trong bài này làm bạn **hết** tin vào tiêu chí "chạy ba lần ra kết quả giống nhau"?

3. **Bộ chia việc không treo.** Thiết kế `phat_viec(danh_sach, so_worker)`:
   - N worker nhận việc qua `queue.Queue`; kết quả được trả về qua **một queue kết quả** (không ghi vào list chung);
   - hàng đợi việc bị chặn ở `maxsize` nhỏ (ví dụ `so_worker * 2`) — giải thích **bất biến bộ nhớ** mà `maxsize` mang lại và hiện tượng tên nó là gì khi producer nhanh hơn worker;
   - shutdown: main gửi đủ tín hiệu kết thúc, join với timeout, và **báo cáo** `(số_kết_quả, exitcode/is_alive)` thay vì im lặng;
   - mọi `get`/`join` có timeout, và có một đường ra cho mỗi đường vào.
   - Trả lời bằng số: với 200 việc, 3 worker, `maxsize = 6` — queue việc **nhiều nhất** bao nhiêu phần tử? Lập luận của bạn dựa trên cái gì: kết quả đo hay bất biến của `maxsize`?
   - Kiểm hành vi: chạy hai lần với `so_worker = 1` và `so_worker = 4`, và khẳng định **cùng một tập** kết quả. Vì sao so bằng tập hợp chứ không bằng dãy — và trong bài nào của Track 03 bạn đã phải trả lời câu này rồi?
   - Đổi thiết kế: thay `Queue` bằng `deque` + một `Lock` bọc quanh mọi thao tác. Đúng hay sai, và **đúng** theo nghĩa nào? Trả lời bằng hai câu: một về tính đúng đắn, một về cái bạn mất (và cái tên của tính chất mà `Queue` mang lại — đọc lại mục 1.7).
   - Phần khó nhất: một worker gặp dữ liệu hỏng và raise. ba chiến lược — (a) để nó chết, (b) bắt exception và ghi một kết quả lỗi, (c) `Pool` + `exitcode` — khác nhau ở **đâu** trong báo cáo cuối cùng, và chiến lược nào khiến bạn **không biết** mình mất bao nhiêu việc nếu không đếm kết quả? Chọn một và bảo vệ bằng một bất biến kiểm được bằng test.
