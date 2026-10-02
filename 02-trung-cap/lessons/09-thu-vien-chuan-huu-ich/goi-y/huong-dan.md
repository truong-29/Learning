# Bài 09 — Gợi ý hướng dẫn

> Track: Trung cấp (Intermediate) · Bài 09

Trang này **không cho lời giải sẵn**. Mỗi bài chỉ gợi mở hướng đi, câu hỏi nên tự trả lời, và cạm bẫy cần tránh để bạn **tự viết** code. Hãy tự làm trước khi đọc xuống.

## Dễ

**Bài 1 — Ba cặp, ba số phận**
- Mỗi dòng chỉ **một** phép; chạy riêng từng dòng (hoặc bọc `try/except`) để một dòng hỏng không che các dòng sau.
- Dòng nào in ra **cùng một ngày** với ngày bạn đưa vào? Đó là dấu hiệu của một loại `timedelta` bị `date` bỏ rơi — đọc lại mục 1.2.
- `.seconds` và `total_seconds()/3600` không cùng trả lời một câu hỏi. Với `timedelta(hours=50)`, mỗi cái trả lời gì, và vì sao một cái **không thể** trả lời "bao nhiêu giờ"?

**Bài 2 — Ba chuỗi, một ngày**
- Số dòng bị từ chối là một **kết quả đo**, không phải giả định: đừng bắt đầu bằng "ba chuỗi cho ba thông báo lỗi". Chạy trước, đếm sau, rồi mới mô tả.
- Họ thông báo lỗi thứ hai mà bài muốn bạn so đến từ `strptime`, không từ ba chuỗi trên: một bên nói về *dạng chuỗi*, một bên nói về *giá trị*. Đọc nguyên văn cả hai rồi mới kết luận.
- Câu hỏi ISO tuần: bạn không cần thuộc công thức — hãy in cả hai object và so. Rồi tự đổi một chữ số và xem lệch bao nhiêu.
- Vì sao `strptime` cần bạn mà `fromisoformat` thì không? (Gợi ý: mục 1.4, đoạn "dễ tính".)

**Bài 3 — `Counter` hay `defaultdict`?**
- Chạy **đúng cùng** một phép thử trên hai bản: đọc một key chưa từng có, rồi in `len()` và `key in d`.
- Hai số `len()` khác nhau có nghĩa là một trong hai object **đã đổi** sau câu lệnh đọc. Hãy in `len()` ngay **trước** và **ngay sau** phép đọc đó để bắt quả tang.
- Tài liệu của `defaultdict` mô tả ba bước xảy ra khi key vắng mặt; trong ba bước đó, bước nào gây ra chuyện bạn vừa thấy?

**Bài 4 — Vòng tròn bốn ô**
- In `deque` **sau mỗi lần** `append`, kể cả những lần đầu khi nó còn chưa đầy — repr của nó tự nói `maxlen` và thứ tự.
- Khi bị đẩy ra, phần tử nào mất? Kiểm tra bằng cách đoán trước rồi so với kết quả in.
- Hai phép ở ý thứ ba chắc chắn raise. Đừng sửa cú pháp của chúng: thông báo lỗi đang dạy bạn một giới hạn thiết kế của `deque`, không phải của code bạn.

**Bài 5 — Bản ghi cứng đầu**
- Chép **nguyên văn** ba thông báo lỗi, đừng chép tên lỗi rồi đoán. Ba lỗi đó đến từ ba chỗ khác nhau trong cùng một câu chuyện "gõ sai".
- Phép sắp: bạn cần tuple hai thành phần trong `key` (Bài 02 §1.7). Nếu kết quả thứ tự không như mong, nhìn lại thành phần **thứ hai** của tuple key có thật sự được dùng không.
- Câu trả lời về "gõ sai tên cột": so sánh ba việc — `p.ten_sai`, `p["ten_sai"]` trên dict thường, và `p.get("ten_sai")`. Cái nào im lặng?

## Trung bình

**Bài 1 — Giờ công, và một dòng nghi ngờ**
- Viết mẫu bạn chọn thành một **hằng** ở đầu file. Khi cần đổi, bạn đổi một chỗ và mọi con số phải đổi theo — đó là phép thử cho việc bạn có thật sự "chọn mẫu" hay không.
- Ý về `time - time`: hãy chạy đúng phép đó và đọc thông báo lỗi. Nó không phải lỗi cú pháp của bạn; nó là mô hình dữ liệu sai.
- Câu "dòng Chi bất thường": đừng soi code. Soi **giá trị ngày** mà bạn vừa parse ra, rồi hỏi "nó có thuộc cùng tháng với ba dòng kia không?".
- Kiểm tra nghiệp vụ: lỗi bạn raise nên trả lời được ba điều — dòng nào, chuỗi gốc là gì, luật nào bị phạm (Bài 03 §1.6).
- Ý cuối: nếu tổng giờ từng người **không** đổi khi đảo mẫu, điều đó nói gì về việc dùng dữ liệu này để "kiểm tra xem mẫu đúng chưa"?

**Bài 2 — Một cuộc hẹn, ba cách nhìn**
- "Biết chắc cùng khoảnh khắc" bằng chứng chứ không bằng mắt: quy về **cùng một** `tzinfo` rồi so, hoặc so `timestamp()`. Lưu ý `timestamp()` trên object naive giả định múi của **máy** — đó là lý do nó không an toàn ở đây.
- Ngày hiển thị ở New York có thể **khác** ngày ở Hà Nội. Kiểm tra bằng `.date()` của hai object, không phải bằng cảm giác.
- Cặp `replace`/`astimezone`: hai dòng đó in ra hai kết quả khác nhau bao nhiêu giờ, và con số đó có trùng với `utcoffset()` của New York hôm đó không? Nếu trùng, bạn vừa tự chứng minh `replace` chỉ đổi nhãn.
- Phần `fold`: hai phép so sánh cho hai kết quả **trái nhau**. Đừng kết luận Python sai — hãy nhìn xem mỗi phép so sánh đang so **thứ gì** (chữ hiển thị, hay khoảnh khắc), và viết quy tắc làm việc của bạn sao cho chỉ dùng **một** trong hai cách đó.

**Bài 3 — Chia tuần, và cái giá của một dấu `[]`**
- "Thứ Hai của tuần chứa nó": bạn cần `weekday()` của `date`, không phải của `datetime` — và `timedelta(days=...)` trừ lùi. In thử một ngày để xem hiệu số có đúng là thứ Hai không (`weekday()` của kết quả phải bằng 0).
- Bản `Counter` và bản `defaultdict` phải được thử bằng **cùng** một key lạ; nếu không thì bạn đang so hai thứ khác nhau.
- `islice` trên gì thì mới "tiếp tục chỗ cũ"? Xem lại mục 1.11 và chú ý rằng `sorted` đã trả về **list**, không phải iterator.
- Câu 50.000 ngày: hãy đếm theo **nhãn** (số tuần, số người) chứ không theo số dòng, và nói con số bạn đếm được bằng cách nào mà không cần đồng hồ đo thời gian.

## Khó

**Bài 1 — Ba triệu chứng, ba vòng sửa**
- Vòng 1: traceback kết thúc ở một dòng `for ... in sorted(...)`. Câu hỏi cần trả lời không phải "sửa gì" mà "**hai object nào** đang bị đem ra so", và chúng khác nhau ở **chữ gì** (`tzinfo`). Hãy in `row[1].tzinfo` cho từng dòng trước khi sửa bất cứ gì.
- Mỗi vòng chỉ sửa **một** chỗ. Nếu một vòng bạn sửa hai chỗ, vòng sau bạn sẽ không biết triệu chứng nào đã chết vì đâu.
- Vòng 2: bảng giờ công có nhiều người hơn dữ liệu. Tìm dòng nào trong file **đọc** một key bằng `[]` mà không hề ghi gì vào đó. Đổi kiểu dữ liệu là một lựa chọn; đổi cách đọc là lựa chọn khác — hai cách đó không giống nhau về số dòng code sửa.
- Vòng 3: các section ngày lặp lại, và dữ liệu không thiếu dòng nào. Vậy `groupby` thấy gì mà bạn không thấy? (Gợi ý: nó chỉ gom phần tử **liền kề**.) Kiểm tra bằng cách in key của từng dòng **theo thứ tự** rồi nhìn, thay vì đọc code.
- Câu (a): một trong ba lỗi **dừng** chương trình, hai lỗi còn lại chỉ làm sai số liệu. Cái nào là cái dừng, và vì sao? Câu (c): `except Exception` có cứu được bạn ở hai lỗi im lặng không?
- Trước khi coi là xong, so output của bạn với bộ số liệu đề bài đưa ra — tự gõ ra từng dòng, đừng chép.

**Bài 2 — Bảng công có chính sách**
- Thứ tự làm việc: viết **hàm đọc** trước và cô lập nó bằng ba chuỗi thử (một ISO, một ngày/tháng/năm, một chuỗi rác). Chỉ khi hàm đọc ra `datetime` aware mọi nhánh, hãy viết hàm tính.
- `timedelta` âm: `repr` của nó tiết lộ điều bạn cần biết — phần `days` mang dấu, phần `seconds` thì không. Viết luật bằng phút sẽ miễn nhiễm chi tiết đó.
- Có hai cách "chấp nhận hai kiểu ngày": thử lần lượt, hoặc nhìn **dạng** chuỗi rồi chọn. Mỗi cách có một cái giá về lỗi; hãy nói giá đó trước khi chọn.
- Danh sách dòng bị loại: nghĩ tới người gọi hàm này ở Bài 12 (một CLI). Họ in ra, hay im lặng, hay exit code khác 0?
- Câu tháng 2: lỗi lộ ra ở **ngày** chứ không ở tháng. Bạn cần một luật cho trường hợp "ngày không tồn tại ở tháng đích" — và luật đó phải viết được bằng `date(...)` với `try/except ValueError`, không cần module nào mới.

**Bài 3 — Một lượt, và ranh giới của nó**
- Phân loại trước khi code, bằng một câu hỏi duy nhất: "kết quả này **nhớ** bao nhiêu thứ, và con số đó có tăng theo số dòng không?". Viết bảng 4 dòng (A/B/C/D) ra giấy trước.
- Bằng chứng "một lượt": bộ đếm phải tăng ở **nơi sinh ra dữ liệu** (`nguon`), không phải ở nơi tiêu thụ. Nếu bạn đếm ở nơi tiêu thụ, bạn đang chứng minh một chuyện khác.
- Phần (C): dữ liệu vào **không** sắp theo ngày, và bạn không được `list()` cả stream. Còn lại hai hướng — một hướng đổi **hợp đồng** của hàm (đòi dữ liệu đã sắp), một hướng đổi **chi phí** (giữ một container nhỏ theo nhãn). Nói rõ bạn chọn hướng nào và đánh đổi gì; đừng cố làm cả hai không tốn gì.
- Phần (D): `pairwise` chỉ cho hiệu có nghĩa khi hai phần tử kề nhau **theo thời gian thật**, không phải kề nhau trong stream. Hãy kiểm chứng bằng cách in ba cặp đầu tiên của stream gốc và nhìn ngày của chúng.
- Câu gọi hai lần: chạy thử, đừng nhớ. Nếu lần hai im lặng trả về kết quả rỗng/thiếu, đó là luật nào của Bài 07? Cách thiết kế "không tự bắn vào chân" luôn có dạng: **đừng trả object đã ăn** — hãy trả thứ mà mỗi lần dùng đều khởi động lại được; bạn chỉ cần nêu nguyên tắc đó và vì sao nó đủ.
