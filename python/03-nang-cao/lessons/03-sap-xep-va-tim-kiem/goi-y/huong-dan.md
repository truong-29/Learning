# Bài 03 — Gợi ý hướng dẫn

> Track: Nâng cao (Advanced) · Bài 03

Trang này **không cho lời giải sẵn**. Mỗi bài chỉ gợi mở hướng đi, câu hỏi nên tự trả lời, và cạm bẫy cần tránh để bạn **tự viết** code. Hãy tự làm trước khi đọc xuống.

## Dễ

**Bài 1 — Nhị phân đi mấy bước?**
- Ghi lại độ dài khoảng `[trai, phai)` sau mỗi vòng thay vì chỉ đếm số vòng: dãy đó giảm theo quy luật nào?
- `x = 0` và `x = n` không đi cùng một nhánh. Nhánh nào đưa bạn về rỗng **sớm hơn**, và vì sao?
- Câu hỏi để tự trả lời: phát biểu đúng nên nói về **số lần chia đôi để khoảng rỗng**, chứ không phải một phép bằng số. Con số `⌈log2 n⌉` là cận trên hay giá trị luôn đúng?

**Bài 2 — Hai hàm, một chỗ đứng.**
- Với `x = 3` (không có trong list), nếu hai hàm trả về **cùng một** chỉ số thì hiệu của chúng là bao nhiêu, và điều đó có nghĩa gì cho câu "đếm số lần xuất hiện"?
- Đừng nhớ công thức: viết vòng `sum(...)` để so, rồi nhìn xem `bisect_left` đứng ở đâu trong vùng các phần tử nhỏ hơn `x`.
- Tự hỏi: hai hàm chỉ khác nhau khi nào — khi `x` vắng mặt hay khi `x` có mặt?

**Bài 3 — Ai trả về cái gì.**
- Nếu đoán chưa chắc, in thêm kiểu của `a` rồi hãy kết luận.
- Câu "vì sao `sort()` trả `None`": chuyện gì xảy ra với **hai biến cùng trỏ vào một list** nếu nó trả về một list mới? Đó là bug hay là thiết kế?

**Bài 4 — Một key, hai tiêu chí.**
- Tuple key giải quyết hai chiều trái nhau vì mọi thành phần đều "đảo được quan hệ" theo cùng một cách. Hãy kiểm xem điều đó còn đúng khi thành phần cần đảo là **chuỗi** không.
- Bản hai lần sắp: thử **đảo thứ tự hai lần sắp** và xem kết quả có đổi không. Nếu đổi, bạn vừa tự tìm ra quy tắc.
- Chạy với `[("F", 48), ("B", 48)]`: phần nào của đáp án đến từ key, phần nào đến từ tính ổn định?

**Bài 5 — Một câu hỏi, đáng sắp không?**
- Chi phí sắp chỉ "hoàn vốn" qua một phép chia: tổng chi phí trên số câu hỏi. Viết đúng hai dòng đó rồi mới chọn.
- Với `insort`: một phép tìm và một phép dời chỗ không đắt như nhau. Cái nào áp đảo, và vì sao tài liệu lại nói thẳng như vậy?

## Trung bình

**Bài 1 — Hai lỗi trong cùng một hàm.**
- Trước khi nhìn code, tự viết bất đẳng thức phải giữ sau mỗi vòng lặp. Rồi chỉ vào dòng `trai = ...` và hỏi: nó có **thu nhỏ** khoảng không khi `phai == trai + 1`?
- Thử với dữ liệu **hai** phần tử — chỗ vỡ thường xuất hiện ở khoảng ngắn nhất, không phải dài nhất.
- Vòng kiểm tự động phải bao quát cả giá trị nằm ngoài mọi khoảng (`x` nhỏ hơn phần tử đầu, lớn hơn phần tử cuối).
- Câu "thêm một dòng": có hai cách hợp lệ (kiểm bằng `all(...)`, hoặc nêu tiền đề trong docstring và test). Mỗi cách đổi chi phí thành gì?

**Bài 2 — Ba phép đếm, không phép nào duyệt.**
- Mỗi hàm cần chỉ số nào: nơi `x` nên đứng nếu nó là phần tử **nhỏ nhất** trong vùng bằng nó, hay nơi nó nên đứng nếu là phần tử **lớn nhất**?
- `sum(1 for ...)` trên cùng dữ liệu là cách nhanh nhất để biết bạn đã chọn đúng hàm chưa — đừng tin mắt.
- Cột toàn giá trị bằng nhau là phép thử biên đúng nghĩa: hai chỉ số có còn khác nhau không, và `dem_trong_khoang(a, b)` với `a == b` phải trả gì?

**Bài 3 — Chọn thuật toán theo dữ liệu thật.**
- Với dữ liệu gần có trật tự, mỗi phần tử mới của `chen` phải lùi bao nhiêu ô? Còn với dữ liệu sắp ngược?
- Seed là một phần của phép đo vì nó buộc hai bản so sánh chạy trên **cùng** dữ liệu; không có seed thì con số của bạn không tái lập được.
- Ba tiêu chí (gần trật tự, bộ nhớ phụ, độ dễ đọc): viết một dòng cho mỗi dòng **trước khi** chọn. Chọn mà chưa viết là chọn bằng cảm giác.

## Khó

**Bài 1 — Gom `p` trang đã sắp.**
- Viết bất biến bằng lời trước khi code: heap đang chứa **cái gì**, và ngay sau một lần lấy ra thì thao tác nào khôi phục bất biến?
- Chỗ dễ vỡ không nằm trong vòng chính mà ở **lúc nạp khởi tạo**: một trang rỗng thì đẩy gì vào heap?
- Con số `80` là tích của hai số — hãy tìm ra hai số đó, rồi tổng quát hóa cho `p` và `k`.
- Chiều cao của heap `p` phần tử là gì theo `p`? Mỗi thao tác đi từ lá lên gốc chạm bao nhiêu tầng, và mỗi tầng cần bao nhiêu phép so sánh? Đó là lập luận, không phải số đo.
- Câu "giá trị trơ": sau khi lấy ra, thông tin nào không còn tồn tại để bạn biết **hút tiếp từ đâu**?

**Bài 2 — Đếm cặp theo tổng.**
- Bất đẳng thức `x + y < S` viết lại thành điều kiện gì trên `y`? Chính dạng đó mới quyết định bạn gọi hàm nào.
- Trường hợp `[0] * 1000` là phép thử trung thực nhất cho lựa chọn của bạn: nếu hai bản khác nhau ở đó, lỗi nằm ở **một từ** trong tên hàm được gọi.
- `T(n)` của bản một vòng có mấy số hạng? Số hạng nào trả **một lần**, số hạng nào trả **n lần**? Với `n = 1 000 000` thì số hạng nào giết bạn?
- Ý "bằng đúng `T`": hai chỉ số bạn lấy ra mô tả **hai biên của một đoạn**, không phải hai vị trí — vẽ đoạn đó trên giấy trước khi viết code.

**Bài 3 — Ba tiêu chí, hai chiều.**
- Quy tắc sắp nhiều lần: viết danh sách tiêu chí theo thứ tự ưu tiên giảm dần, rồi đọc danh sách **ngược** — đó chính là thứ tự bạn phải sắp.
- Trong bản gộp hai tiêu chí phụ thành một lần, hãy trả lời bằng một câu: lần sắp đầu có key gồm những gì thì **tiêu chí nào đang thật sự thắng** khi hòa tiền?
- Câu "không có đường exit một key": hãy để ngôn ngữ trả lời hộ bạn bằng cách thử đổi dấu một chuỗi.
- Test tối thiểu: cần bao nhiêu bản ghi để hai bản sắp **khác** nhau? Cần bao nhiêu để chúng **không thể** khác nhau? Bắt đầu từ 2 và tăng dần — bài này chấm ở chỗ bạn chứng minh được con số của mình là nhỏ nhất.
