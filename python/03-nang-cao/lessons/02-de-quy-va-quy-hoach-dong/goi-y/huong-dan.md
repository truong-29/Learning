# Bài 02 — Gợi ý hướng dẫn

> Track: Nâng cao (Advanced) · Bài 02

Trang này **không cho lời giải sẵn**. Mỗi bài chỉ gợi mở hướng đi, câu hỏi nên tự trả lời, và cạm bẫy cần tránh để bạn **tự viết** code. Hãy tự làm trước khi đọc xuống.

## Dễ

**Bài 1 — Base case ở đâu, bước ở đâu**
- Đọc hàm như đọc hợp đồng: chỉ vào dòng trả về **không kèm lời gọi** — đó là base case; dòng còn lại phải chỉ ra được **điều gì nhỏ đi**.
- Chạy `list(range(5000))` là một phép đo, không phải một tai nạn: hãy ghi lại nguyên văn thông báo để còn so với các bài sau.
- Câu hỏi để tự trả lời: độ sâu của hàm này là bao nhiêu theo `len(ds)`? So với cách `len` nhìn danh sách thì khác nhau ở đâu?

**Bài 2 — Viết trước, chạy sau**
- Đánh số các lần gọi trước khi in: lần gọi nào in `>` của mình, lần gọi nào in `<`? Lời gọi **chưa return** thì phần sau nó chưa tới lượt.
- Nếu đáp án của bạn có các cặp `>` `<` xen kẽ nhau, bạn đang tưởng tượng hàm in xong rồi mới gọi tiếp — kiểm tra lại thứ tự hai dòng.
- Ở biến thể: đừng sửa công thức, chỉ đổi chỗ một dòng `print`. Vậy điều gì thật sự thay đổi — logic hay **thời điểm**?

**Bài 3 — Vì sao nó chắc chắn dừng**
- Với mỗi lần gọi, viết cặp `(a, b)` bạn nhận được; so `b` mới với `b` cũ. Có bất đẳng thức nào luôn đúng ở đây không?
- Hai câu hỏi biên (`(5, 0)` và `(0, 5)`) không giống nhau: một cái chạm base case ngay, cái kia thì không. Chạy rồi trả lời base case đang **xử lý** hay đang **che** trường hợp thứ hai.
- Nếu bạn muốn viết vòng lặp thay thế, nó cần bao nhiêu biến?

**Bài 4 — Sáu mươi bảy lời gọi, hay bao nhiêu khóa?**
- Thêm bộ đếm vào **dòng đầu tiên** của hàm, không phải dòng cuối — lý do thuộc mục 1.3.
- Memo của bạn nên tra trước hay sau khi kiểm base case? Một trong hai thứ tự tạo ra số lời gọi nhỏ hơn; chạy cả hai và so.
- Khi in `sorted(nho)`, hãy đọc **hai đầu** của danh sách khóa: đầu dưới có gì mà đề bài không nhắc tới không? Đó là hệ quả của dòng nào trong hàm?
- Câu kết: nếu số trạng thái **có nghĩa** là `t+1` mà cache lại nhớ `t+3` khóa, thì "hàng triệu lời gọi" đến từ đâu — từ số trạng thái, hay từ số **đường đi** tới trạng thái?

**Bài 5 — Đọc lời khai của cache**
- `hits` là bằng chứng của việc **không tính lại**; nó không phải bằng chứng của việc **tính đúng**. Đọc hai con số đó như đọc hai câu khác nhau.
- Liệt kê mọi thứ quyết định kết quả của `con_viec`. Cái nào không nằm trong ngoặc đơn của tham số?
- Ba hướng sửa có ba đánh đổi khác nhau (độ phức tạp gọi lại, bộ nhớ, và quyền được sai). Chọn một và nói vì sao loại hai kia.

## Trung bình

**Bài 1 — Thêm một luật, đổi một trạng thái**
- Bài cũ chỉ cần "còn bao nhiêu bậc". Bây giờ câu trả lời còn phụ thuộc điều gì nữa? Một cách tự nhiên, thông tin đó chính là **tham số thứ hai** của hàm.
- Đừng code khi chưa viết được transition trên giấy. Nếu không viết nổi, bạn đang định nghĩa sai bài toán.
- Câu "khác nhau từ `t` nào": hãy liệt kê các cách đi tới `t = 3`, và xem trong số đó có cách nào **đã** vi phạm luật chưa. Đó là lý do bảng vẫn giống nhau tới tận lúc đó.

**Bài 2 — JSON lồng và hai câu hỏi về hình dạng**
- Base case ở đây là "không phải dict, không phải list". Vậy một **giá trị vô hướng** đóng góp bao nhiêu vào số khóa, và bao nhiêu vào độ sâu?
- `max()` trên một danh sách rỗng sẽ nói gì với bạn? Chạy thử **một lần** để lấy nguyên văn, rồi mới quyết định cách chặn nó — có hai cách hợp lệ, mỗi cách một kiểu đọc.
- Bài "tìm đường dẫn" cho bạn thấy điều gì về thứ mà mỗi lời gọi đệ quy phải **mang về**?

**Bài 3 — Tham lam, quy hoạch động, và chỗ chúng chia tay**
- Với `[1, 3, 4]` và `6`: hãy viết ra giấy cách mà DP tìm được 2 đồng. Tham lam đã "cam kết" điều gì quá sớm?
- Công thức đếm vòng lặp: vòng ngoài chạy bao nhiêu lần, vòng trong chạy bao nhiêu lần? Tích của chúng là thời gian; còn **bộ nhớ** là cái gì đang bị bỏ quên trong câu hỏi đó?
- Câu hỏi tham lam an toàn: một phát biểu đúng thường có dạng "mọi trường hợp" hoặc "tồn tại một bộ phản ví dụ". Bạn đang chứng minh loại nào, và bằng gì?

## Khó

**Bài 1 — Làm phẳng, và cái bẫy tự tham chiếu**
- Base case của hàm này vẫn còn nguyên khi danh sách tự tham chiếu. Vậy điều gì đã không giảm? Phát biểu lại điều kiện dừng mà bạn đã viết ở Bài 02 mục 1.6 (đại lượng giảm) cho trường hợp này.
- Chạy phép thử vòng lặp vô hạn đó trong một file tạm, đừng chạy trong REPL bạn đang dùng để làm việc khác.
- Ý "cần thêm thông tin gì": có hai hướng kinh điển — nhớ **những gì đã ghé**, hoặc chặn **độ sâu**. Mỗi hướng đổi chi phí thành gì? Chọn một và nói vì sao đủ.

**Bài 2 — Memo đúng cơ chế, sai state**
- So sánh hai bảng số bằng mắt ở `t = 4`: sai 3, đúng 6. Hàm `cach_sai_1d` đã **bỏ** lựa chọn nào? Bạn không cần đọc lại đề bài để trả lời — hãy đọc chính dòng `nho[con] = ...`.
- Bài toán mà nó đang giải thật là gì? Viết một câu, không viết code.
- Câu test giữ hành vi: một test chỉ cần **một** giá trị nhỏ mà hai bản khác nhau là đủ; tìm giá trị nhỏ nhất mà bạn chứng minh được bằng tay.
- Ý mở rộng: mỗi điều kiện "nhớ bước trước" thêm bao nhiêu **giá trị** vào state? Nhân hay cộng?

**Bài 3 — Bộ nhớ là ràng buộc, không phải chi tiết**
- Bất biến của bản giữ ba số: "sau vòng lặp thứ `h`, ba biến đang chứa …". Viết câu đó trước khi code, rồi code sẽ ra.
- Vì sao top-down không vứt được bảng: ở thời điểm trả lời `cach(t)`, lời gọi nào còn **đang chờ** kết quả của lời gọi nào?
- Phần ước lượng byte: đừng đổi đơn vị bằng cảm giác. Nhân ba con số (`số ô`, `kích thước một ô`, và thứ bạn đang thật sự chứa trong ô đó), rồi nói rõ ô nào là ước lượng của bạn và ô nào là số đo.
- Câu thiết kế "top 3 gần nhất": bài này là họ hàng của `deque(maxlen=...)` ở Bài 09 (Track 02) nhưng có một chỗ khác nhau mà bạn phải gọi tên được, nếu không phát biểu `O(1)` của bạn sẽ sai.
