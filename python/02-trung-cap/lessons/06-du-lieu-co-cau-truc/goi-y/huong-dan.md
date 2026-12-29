# Bài 06 — Gợi ý hướng dẫn

> Track: Trung cấp (Intermediate) · Bài 06

Trang này **không cho lời giải sẵn**. Mỗi bài chỉ gợi mở hướng đi, câu hỏi nên tự trả lời, và cạm bẫy cần tránh để bạn **tự viết** code. Hãy tự làm trước khi đọc xuống.

## Dễ

**Bài 1 — Chuỗi tiếng Việt đi đâu về đâu**
- Hai kết quả dài ngắn khác nhau vì một bên bị bẻ thành escape. Công cụ nào (đã dùng từ Track 01) cho bạn **con số** để so?
- Ý thứ hai là chuyện của **cặp** tham số, không phải từng tham số riêng. Mục 1.4 đã nêu cặp đó; [Lỗi thường gặp](../3-loi-thuong-gap.md) số 1 là bằng chứng chạy thật.
- Câu hỏi để tự trả lời trước khi chạy: máy của bạn dịch chuỗi ra byte theo bảng nào khi bạn **không** nói gì?

**Bài 2 — Bốn ô, bốn kiểu**
- JSON chỉ có một số họ giá trị nhất định (bảng mục 1.2). Python thì có nhiều họ hơn cho cùng một họ JSON. Câu hỏi: họ nào của Python **không** có chỗ trong bảng đó?
- `true` và `null` khác nhau ở chỗ nào trong Python? In `type(...)` của cả hai, đừng chỉ nhìn.
- Với list lồng: kiểu của **cái list** và kiểu của **phần tử bên trong** là hai câu hỏi khác nhau — kiểm chứng cả hai.

**Bài 3 — CSV không biết cộng**
- Sau khi đọc, in kiểu của **từng** ô của từng hàng, kể cả hàng tiêu đề.
- `*` làm gì khi toán hạng bên trái **không phải** số? Xem [Lỗi thường gặp](../3-loi-thuong-gap.md) số 4 rồi trả lời: kết quả của `hang[1] * 2` có phải số không?
- Cũng ký hiệu `*` đó, sau bước đổi kiểu ở ý cuối bài thì nó mang nghĩa gì — hai kết quả khác nhau ở điểm nào?
- Tài liệu nói `csv.reader` có tự đổi kiểu không (mục 1.7)? Nếu không, thì ai đổi?

**Bài 4 — Chọn đúng hàm, đúng chỗ**
- Mẹo để nhớ: chữ `s` trong tên hàm nghĩa là gì?
- Điền xong thì **cố tình** làm sai một chỗ và đọc traceback: thông báo phàn nàn về một **thuộc tính** (`.read()`) hoặc về **kiểu** của object. Mỗi loại nói với bạn điều gì về object bạn vừa đưa vào?
- Câu hỏi phụ: trong bốn chỗ, chỗ nào trả về chuỗi và chỗ nào trả về object?

**Bài 5 — Dòng thiếu ô, dòng thừa ô**
- In **nguyên cái dict** của từng dòng thay vì in từng ô — bạn sẽ thấy một key kỳ lạ.
- Hai chỗ có `None` trong kết quả không phải cùng một chuyện: một chỗ là *giá trị bị thiếu*, một chỗ là *chỗ chứa phần dư*. Chỉ mặt từng chỗ trên kết quả in của bạn.
- Dòng đầu tiên của file: `DictReader` đã làm gì với nó (mục 1.8)?
- Muốn đổi giá trị điền vào ô thiếu: tìm **đúng tên** tham số trong mục 1.8 rồi chạy lại — đừng đoán.

## Trung bình

**Bài 1 — Class của bạn đi qua JSON rồi trở về**
- Gợi ý thứ tự làm: viết `to_dict` trước, chạy một dòng `print(json.dumps([...]))`, và nhìn chuỗi đó như **hợp đồng** mà hàm dựng-ngược-lại phải đáp ứng.
- Validation chạy hay không phụ thuộc vào việc bạn đi qua **cửa nào** khi dựng lại object. Mục 1.8 của Bài 04 mô tả cơ chế setter; hãy đọc lại rồi trả lời câu (1).
- Câu về `==`: bạn đã học cách so object theo dữ liệu ở Bài 04, và bài đó cũng nêu **cái giá** đi kèm. Nếu cần nhắc, xem lại mục `__eq__` — và câu hỏi "so dữ liệu" của bài này có thể trả lời bằng cách so `to_dict()` của hai object thay vì so object.
- Câu (2): hãy phân biệt "lỗi do JSON hỏng" với "lỗi do dữ liệu vi phạm quy tắc của class".

**Bài 2 — CSV → JSON Lines, kèm hồ sơ lỗi**
- Tách ba việc, ba hàm: *đọc thô* / *xử lý một dòng* / *ghi*. Hàm xử lý một dòng là nơi quyết định "dòng này có dùng được không".
- Số dòng phải khớp với số dòng trong editor: `enumerate(..., start=?)` — tự hỏi dòng đầu tiên của file là dòng thứ mấy, và `DictReader` đã ăn mất dòng nào.
- Field chứa dấu phẩy: để `csv.writer` quyết định chuyện đặt dấu nháy, **đừng** tự ghép chuỗi. Bằng chứng là in dict đọc lại và nhìn ô đó.
- Hai họ lỗi, hai nhánh: mục 1.9 nối thẳng vào Bài 03. Thiếu file **không** phải nội dung hỏng.
- Ghi `.jsonl`: mỗi dòng tự là một JSON hoàn chỉnh — khác với ghi cả list bằng `json.dump` ở chỗ nào, và khác đó giúp gì khi một dòng hỏng?

**Bài 3 — Cùng dữ liệu, khác kiểu**
- Bước đầu tiên: in `type(...)` của **cùng một ô** ở hai nguồn. Khác biệt đầu tiên nằm ngay đó.
- Hai list các dict bằng nhau khi nào — theo nội dung hay theo thứ tự? Kiểm chứng bằng cách sắp một trong hai rồi so lại.
- Thiết kế hàm chuẩn hóa: nó nên nhận gì và trả về gì để **dùng chung** cho cả hai nguồn? Nếu bạn phải viết hai hàm, hỏi lại xem phần nào thật sự giống nhau.
- Câu ghi chú: hàm chuẩn hóa sửa được kiểu, nhưng sửa được **hợp đồng sai** không? Ai phải là người biết rằng JSON gửi chuỗi cho một ô số — người dùng, log, hay `assert`?

## Khó

**Bài 1 — Thống kê `.jsonl` mà không nạp cả file**
- Câu hỏi thiết kế, trả lời trước khi code: trong ba kết quả hàm trả về, cái nào **cố định cỡ** bất kể file có 20 hay 20 triệu dòng, và cái nào không? Cái không cố định được có thể thu nhỏ bằng cách nào (và thu nhỏ thì mất gì)?
- Đọc từng dòng: object file được dùng trực tiếp trong `for` từ Bài 10 (Track 01) — bạn không cần `readlines()`.
- Dòng hỏng: có hai chỗ có thể chặn — *trước* khi parse (nhìn chuỗi) và *sau* khi parse (bắt lỗi). Hai cách khác nhau ở điều gì, và bạn chọn một rồi bảo vệ bằng một câu.
- Gom lỗi: nhiều họ sự cố **cùng một loại** thì xử lý ở cùng một chỗ — nhưng chỉ khi bạn vẫn nói được cho người dùng biết họ nào vừa xảy ra (Bài 03 đã đặt vấn đề này).
- Top-3: Bài 02 đã cho công cụ; hỏi lại xem nó buộc bạn phải giữ gì trong bộ nhớ tại thời điểm sắp.

**Bài 2 — Chuyển hai chiều giữa bảng dẹt và cây lồng**
- Vẽ ra giấy cấu trúc lồng **mong muốn** trước khi code. Một câu hỏi quyết định mọi thứ: "thứ tự xuất hiện lần đầu" của nhóm sẽ được lưu ở đâu?
- Ghi ngược về bảng dẹt: vòng lặp lồng cần đi từ nhóm xuống item — nhưng thứ tự nào phải được giữ để file ra **ổn định**?
- Kiểm chứng: bạn có hai lựa chọn để so sánh — nội dung file (chuỗi/bytes) và cấu trúc đã đọc lại (`==`). Cái nào mạnh hơn, và mỗi cái **không** bắt được lỗi gì?
- Nhóm rỗng và dòng trùng: mỗi cái là một phép thử cho *hợp đồng* của bạn, không phải cho code. Tự hỏi "biểu diễn nào của CSV chứa được thông tin này?" Nếu không biểu diễn được, thì lời hứa "round-trip giống hệt" của bạn đang sai ở đâu — file, cấu trúc, hay hàm kiểm tra?

**Bài 3 — Mổ xẻ một pipeline CSV → JSON**
- Mỗi vòng: sửa **một** chỗ, chạy, chép nguyên văn kết quả. Danh sách "triệu chứng → nghi ngờ → thử → kết quả" là phần được chấm.
- Có chỗ hỏng **không** gây lỗi. Công cụ duy nhất để thấy nó: mở file ở chế độ đọc **byte** (`open(..., "rb").read()`) và nhìn các ký tự xuống dòng. Trên Windows, `\r\n` do `csv.writer` viết có thể gặp thêm một `\r` nữa — vì sao, mục 1.7 đã trả lời.
- Có chỗ làm **mất tin tức** chứ không làm sai kết quả: nếu hàm trả về ít dòng hơn file mà không nói gì, ai biết? Hãy thử xóa bớt dữ liệu trong `DU_LIEU` để chứng kiến.
- Chạy **hai lần liên tiếp** là phép thử cho một chi tiết bạn học từ Bài 10 (Track 01): chế độ mở file.
- Khi sửa nhánh lỗi, nhớ ràng buộc của Bài 03: một họ sự cố — một nhánh; và thông báo phải nói cho người dùng biết **dòng nào, vì sao**.
