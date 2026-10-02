# Bài 10 — Gợi ý hướng dẫn

> Track: Trung cấp (Intermediate) · Bài 10

Trang này **không cho lời giải sẵn**. Mỗi bài chỉ gợi mở hướng đi, câu hỏi nên tự trả lời, và cạm bẫy cần tránh để bạn **tự viết** code. Hãy tự làm trước khi đọc xuống.

## Dễ

**Bài 1 — Ba hàm, một mẫu**
- Viết bảng 4×3 trước khi chạy, và ghi rõ chỗ nào bạn **không chắc**. Sau khi chạy, chỗ không chắc đó là thứ đáng giá nhất của bài.
- Có một chuỗi mà `match` và `fullmatch` khác nhau. Với chuỗi đó, `search` đứng về phía nào, và điều đó nói gì về vai trò thật của `search`?
- Dòng `"456-7890-1"`: nếu đây là ô nhập trên form, bạn muốn hàm nào được gọi — và thông báo gửi lại người dùng nên nói gì?

**Bài 2 — Tiếng Việt và cờ `ASCII`**
- Trước khi chạy, đoán **số phần tử** của mỗi list. Đoán sai ở con số nào thì đó là chỗ bạn chưa hiểu `\w`.
- `Counter.most_common(3)` của hai bản cho hai đáp án khác nhau; hỏi: "đơn vị đếm" của mỗi bản là gì?
- Câu cuối: nếu bảng đếm của bạn có một phần tử là `'H'`, phần tử đó đến từ ký tự nào trong câu gốc?

**Bài 3 — Ba hình dạng của `findall`**
- In `type(kq[0]).__name__` thay vì nhìn bằng mắt; hình dạng list là thứ **do mẫu quyết định**, không do bạn muốn.
- Ý "sửa một mẫu": bạn đang cần giữ nhóm để làm gì? Nếu không cần nội dung nhóm, có loại ngoặc nào gom mà không giữ không (mục 1.5)?
- Kiểm tra kết quả cuối cùng bằng **hai** con số khác nhau: `len(kq)` đếm **số đoạn khớp**, còn `len(kq[0])` (khi phần tử là tuple) đếm **số nhóm**. Chạy ba biến thể mẫu và tự trả lời: thêm một nhóm thì con số nào đổi, con số nào đứng yên?

**Bài 4 — Thẻ và tính tham ăn**
- Hai mẫu sau cho cùng kết quả trên dữ liệu gọn; để phân biệt, hãy tạo dữ liệu **có dấu `<` ở giữa** rồi chạy lại.
- Câu hỏi nên tự trả lời: mẫu nào trong ba mẫu **tự dừng** khi gặp ký tự không mong muốn, mà không cần tin vào cấu trúc đối xứng?
- Trên text **nhiều dòng**, hai mẫu `.*` và `.*?` còn cho kết quả như trên một dòng không? Chạy thử trước khi trả lời (mục 1.8, `DOTALL`).

**Bài 5 — `split` hai bộ ngăn cách**
- Đếm: list thứ hai dài hơn list thứ bao nhiêu phần tử, và các phần tử thừa **là gì**? So với số lần ký tự ngăn cách xuất hiện trong chuỗi.
- Ý "`.strip()` từng phần tử": `.strip()` làm được gì và **không** làm được gì với một phần tử chỉ chứa ngăn cách?
- Câu mở rộng: thử `"a,,b"` với `str.split` và với `re.split(r",", ...)`. Hai cách xử lý "ngăn cách liên tiếp" khác nhau chỗ nào — và cái nào nguy hiểm hơn cho dữ liệu nhập?

## Trung bình

**Bài 1 — Hình dạng đúng chưa chắc là giá trị đúng**
- Dùng `fullmatch`, không phải `match` (Bài 10 mục 1.3). Nếu bạn đang dùng `match`, chính nó là lỗi đầu tiên cần sửa.
- Bảng ba nhóm: viết bảng **trước**, rồi để code điền vào. Khi `date` raise, đọc kỹ thông báo — nó cho bạn biết tầng nào đã hỏng (ngày hay tháng).
- Câu (a): hãy nghĩ tới người gọi hàm. Họ cần biết "chuỗi này sai" hay cần biết "sai ở bước nào"?
- Câu (b): nới mẫu để chấp `"1/2/2026"` sẽ làm thay đổi **tập hợp chuỗi hợp lệ** — tức là dữ liệu cũ đã lưu theo luật cũ đang được đọc bằng luật mới. Nói rõ hậu quả đó trước khi chọn.

**Bài 2 — Trích biên lai một dòng**
- Mẫu của bạn khớp hay không là một câu hỏi; mẫu khớp **nhầm dòng nào** là một câu hỏi khác. Hãy in, với từng dòng, `repr` của toàn bộ nhóm.
- Dòng `SL:` trống: nếu bạn dùng `\d+` thì dòng đó rơi vào nhánh "không khớp"; nếu dùng `\d*` thì khớp nhưng cho giá trị rỗng. Hai thiết kế đó dẫn tới hai loại lỗi phía sau — chọn một và nói vì sao.
- `int()` trên cái bạn vừa lấy: chạy và đọc lỗi. `ValueError` hay `TypeError`, và thông báo đang phàn nàn về **chuỗi rỗng** hay về **kiểu None**?
- Câu "quyết định đặt ở đâu": regex có nên biết nghiệp vụ không? Hãy trả lời bằng một câu duy nhất và giữ nó làm chú thích cho hàm.

**Bài 3 — Che thông tin cá nhân, có kiểm soát**
- Trước hết, viết **một** pattern cho **một** loại, kiểm chứng riêng nó (in `findall` trên từng dòng), rồi mới xếp ba cái chồng lên nhau. Che cùng lúc ba loại bằng một mẫu là con đường ngắn nhất tới mục 1.7.
- Yêu cầu "giữ 3 chữ số cuối" nghĩa là template phải chứa cả phần giữ lẫn phần che. Template có nhóm viết bằng gì cho an toàn (mục 1.9)?
- Ý chứng minh bằng con số: hãy in thêm một con số nữa — số ký tự số **bên trong** phần bị che. Chỉ so tổng trước/sau sẽ cho bạn kết luận gì, và kết luận gì là **quá xa**?
- Bẫy ba bước: mỗi bước chỉ đổi **một** thứ (bỏ bộ ký tự, rồi thêm cờ). Nếu một bước bạn đổi hai thứ, bạn sẽ không biết cái nào gây ra cái gì — Bài 07 và Bài 09 đã tập thói quen này.
- Ý NFD: `VAN_BAN` có dấu ở dòng hai. Đưa nó qua `normalize("NFD", ...)` rồi chạy **từng** pattern của bạn trên cả hai bản và so kết quả. Câu hỏi quyết định không nằm ở NFD mà ở **pattern của bạn chạm loại ký tự nào**: chữ số/ASCII thuần, hay chữ có dấu. Đừng presuppose một chiều — nếu hai bản cho cùng một kết quả, hãy nói vì sao pattern đó miễn nhiễm.

## Khó

**Bài 1 — Tám kết quả, bốn điều bất ngờ**
- Mỗi dòng A–H phải được giải thích bằng cách **chạy một phép biến thể**, không bằng cách suy luận trong đầu. Biến thể nhỏ nhất có thể: bỏ một dấu ngoặc, đổi một lượng từ, thêm một cờ.
- Với **A**: hỏi "mẫu của tôi được phép ăn những ký tự nào?" rồi nhìn vào chuỗi gốc và đếm xem nó cắt ở đâu.
- Với **B/C**: phần tử thừa xuất hiện **đúng bằng** số lần ngăn cách. Chi tiết đó đủ để chỉ mặt thủ phạm — một loại dấu ngoặc trong Bài 10 mục 1.5.
- Với **D**: `sub` không làm việc trên "cả chuỗi" mà trên "từng lần khớp". Hỏi: mỗi lần khớp, nhóm 1 dài mấy ký tự?
- Với **E**: sau khi khớp cặp đầu, phần còn lại bắt đầu từ đâu? Vẽ hai vạch trên chuỗi `"1234"` là thấy ngay.
- Ý "nguy hiểm nhất nếu ở trong code validate": chọn theo **tác hại** (dữ liệu sai lọt vào DB) chứ không theo độ bất ngờ. Bảo vệ lựa chọn của bạn bằng một ví dụ chuỗi.
- Đừng chép lại kết quả mà bạn **đoán**: tám dòng A–H của đề bài chỉ là mã nguồn để chạy, không phải đáp án. Output của **bạn** mới là bằng chứng — nếu khác với trí nhớ của bạn, nói rõ khác ở dòng nào.

**Bài 2 — Bộ kiểm tra nhiều định dạng, hai tầng lỗi**
- Bảng mẫu đặt đầu file là hợp đồng của hàm. Trước khi viết nhân, hãy liệt kê **5 tên dạng** và từng pattern của nó, rồi chạy riêng từng pattern trên 3 chuỗi (1 hợp lệ, 2 không hợp lệ).
- `ma_don`: chuỗi nào khớp `SP-\d+` mà bạn **không** muốn chấp nhận? Con số trong mẫu đến từ đâu?
- `sothap` là bài toán khó nhất ở đây: cùng một dấu `.` và `,` nhưng **vai trò ngược nhau** so với kiểu Mỹ. Viết hợp đồng bằng lời trước, rồi dịch sang mẫu; đừng sửa mẫu cho tới khi mẫu "khớp" — hãy sửa hợp đồng.
- Hai tầng lỗi: ai đó gọi hàm này cần phân biệt được "chuỗi rác" và "chuỗi đẹp nhưng vô nghĩa". Thiết kế của bạn lộ điều đó ra bằng **tên lớp lỗi**, hay bằng một field trong exception (Bài 03 §1.6)?
- Câu "chuôi trở thành mẫu": nếu bạn làm vậy, hãy chạy với `"0[9]12"` và xem điều gì xảy ra; rồi với `"[a-"`. Kết quả cho bạn biết vì sao `re.escape` đứng ở cửa nào.
- Câu cuối: `aaa@bbb` có phải email hợp lệ không — theo regex, theo nghiệp vụ, và theo RFC? Ba câu trả lời khác nhau thì nên chọn câu nào làm **hợp đồng của hàm**?

**Bài 3 — Máy đếm từ có hợp đồng**
- Viết danh sách **năm** trường hợp mà đề bài đã cho (cà-phê, 2026-10-05, SP-12, `áo,`, `"đừng"`), mỗi cái kèm kết quả bạn **muốn**. Đó là hợp đồng; code chỉ là cách thực thi nó.
- `str.lower()` và `re.IGNORECASE` không phải hai cách của cùng một việc: một cái tạo **chuỗi mới**, một cái đổi **luật so khớp**. Khác biệt hiện ra khi bạn cần in kết quả — từ gốc trong `Counter` là của ai?
- Tiếng Việt thì `lower()` **không** đổi độ dài: chạy `print(len("Áo".lower()), len("Ế".lower()))` mà xem (2 và 1). Nhưng có ký tự đổi một thành hai — chạy tiếp `print(len("İ".lower()), repr("İ".lower()))`. Từ hai con số đó, tự trả lời: `len()` của một từ sau khi `lower()` còn đo cái gì, và chuyện đó ảnh hưởng thế nào tới phép chuẩn hóa NFC/NFD bạn sắp làm ở ý kế?
- Chứng minh NFC/NFD: in `len(kq_nfc)` và `len(kq_nfd)` và `sum(counter_nfc.values())`/`sum(...nfd...)`. Con số nào phải **bằng nhau**, con số nào được phép khác?
- Câu so với `split()`: nếu `split()` sai, hãy chỉ ra **đúng một** từ mà nó sai; rồi tự hỏi trong dự án nào cách sai đó vẫn chấp nhận được (gợi ý: chi phí bảo trì một mẫu không ai đọc được, Bài 10 mục 1.1).
