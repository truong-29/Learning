# Bài 02 — Gợi ý hướng dẫn

> Track: Trung cấp (Intermediate) · Bài 02

Trang này **không cho lời giải sẵn** và cũng **không viết hộ biểu thức mà đề bài yêu cầu bạn tự viết**. Gợi ý chỉ nói bạn nên xem lại mục nào, kiểm tra dữ liệu gì, và câu hỏi nào nên tự trả lời. Hãy bí thật sự rồi mới đọc.

## Dễ

**Bài 1 — `tinh_tong(*so)`**
- `*so` cho bạn một **kiểu dữ liệu** mà `sum()` đã làm việc được từ Bài 07 Track 01. Câu hỏi cần trả lời: đó là kiểu gì?
- Trường hợp không truyền gì: Python có tạo tuple rỗng không, hay để `so` bằng `None`? Thêm một dòng in kiểu và độ dài trong lúc thử, rồi xóa đi khi đã chắc.

**Bài 2 — `dau_tien(*args)`**
- Bạn cần biết "có bao nhiêu tham số" **trước** khi chạm phần tử đầu. Công cụ nào đã học trả lời được câu đó trên tuple?
- Cạm bẫy: chỉ số ngoài phạm vi trên tuple rỗng thuộc cùng một họ lỗi bạn đã gặp với list ở Bài 07 Track 01.

**Bài 3 — `gop_thong_tin(**thong_so)`**
- Kết quả là list **chuỗi**, còn dữ liệu của bạn nằm trong dict theo từng cặp. Bạn cần duyệt dict bằng cách nào để có cả hai vế cùng lúc?
- Thứ tự: dict có giữ đúng thứ tự bạn truyền vào không, và điều đó nghĩa là bạn có cần sắp xếp gì thêm không?
- Cạm bẫy: không phải mọi value đều là chuỗi.

**Bài 4 — Đoán hành vi khi unpack**
- Với mỗi dòng, tự trả lời hai câu: hàm kia khai nhận **mấy** tham số, và dòng này đưa vào **mấy** giá trị sau khi tháo `*`?
- Thừa và thiếu là **hai lỗi khác nhau** — hãy đọc tên lỗi để phân biệt cách Python mô tả mỗi bên.
- Có một dòng không lỗi nhưng kết quả không phải phép tính số học. Hãy nhớ lại phép `*` với list ở Bài 07 Track 01 trước khi đoán kết quả.

**Bài 5 — Đổi `def` thành `lambda`**
- Phần sau dấu `:` của `lambda` phải là **một biểu thức** — tưởng tượng bạn đang viết tiếp phần ngay sau `return`.
- Một trong bốn hàm cần hai thao tác liên tiếp; hỏi: chúng có ghép thành một biểu thức duy nhất được không?
- Câu hỏi về hàm dùng ở 5 nơi: so sánh những gì `def` mang lại mà `lambda` không có. Gợi ý: khi lỗi xảy ra, tên nào xuất hiện trong traceback?

## Trung bình

**Bài 1 — `sap_xep(danh_sach, khoa, giam_dan=False)`**
- Câu hỏi thiết kế: `key` cần **một giá trị** hay **một hàm**? Khi khóa được chứa trong một **biến**, việc liệt kê từng khóa bằng `if/elif` còn cần thiết không?
- Phần tử là dict; để lấy dữ liệu **theo một khóa nằm trong biến**, bạn dùng cú pháp nào?
- `giam_dan` nên được "dịch" sang tham số nào của `sorted`?
- Kiểm chứng: đề bài yêu cầu **list mới**. So độ dài và nội dung danh sách gốc trước và sau khi gọi để chắc chắn nó còn nguyên.

**Bài 2 — Một helper, hai cách dùng**
- a) `map` trả về cái gì, và bạn phải làm gì để có list? Xem lại lỗi thường gặp số 1.
- b) Trước khi viết lambda, trả lời: thao tác nào của chuỗi **tự gom** nhiều khoảng trắng thành một? Sau khi có các mảnh, bạn nối lại bằng gì, và mỗi mảnh cần biến đổi gì để viết hoa đúng chữ cái đầu?
- b) Lambda đo độ dài: nó đo chuỗi **trước** hay **sau** khi làm sạch?
- c) Viết cả hai cách rồi tự so: với lambda ngắn thì cách nào gọn hơn? Helper bắt đầu có giá trị khi nào — hãy nghĩ tới tình huống bạn phải dùng lại cùng một quy trình ở nhiều nơi, hoặc muốn đặt tên cho một bước.

**Bài 3 — `the_thong_tin(**du_lieu)`**
- Ba câu hỏi trước khi viết: duyệt dict theo cặp bằng cách nào? Phần tử nào **không** được giữ? Mỗi phần tử được giữ phải biến thành cái gì?
- Đề bài nói kết quả rỗng là hợp lệ. Hãy tự hỏi comprehension có cần một nhánh `if` riêng cho trường hợp đó không.
- Câu hỏi phụ về `""`: nó có phải `None` không? Nếu bạn muốn bỏ qua nó nữa, thì điều kiện hiện tại thiếu về **ý nghĩa kiểm tra**, không thiếu về cú pháp — thiếu việc kiểm tra cái gì?

## Khó

**Bài 1 — Ba tiêu chí, hai chiều**
- Đọc lại mục 1.7, phần `key` trả về tuple: thứ tự các thành phần trong tuple quyết định điều gì?
- Với từng trong ba tiêu chí, tự trả lời: giá trị nào được đưa vào tuple, và tiêu chí nào cần "đảo" so với chiều tự nhiên của Python?
- Câu hỏi `reverse=True`: nó tác động lên **một** tiêu chí hay **tất cả**? Từ đó suy ra có dùng được ở đây không.
- Câu hỏi về phủ định trên chuỗi: đừng đoán — chạy thử và đọc kỹ dòng lỗi. Lỗi đó chỉ ra giới hạn nào của mẹo "lấy số đối"?
- Kiểm chứng bằng dữ liệu: in dãy tên sau khi sắp, đừng chỉ nhìn bằng mắt.

**Bài 2 — Pipeline bằng `*args`**
- `*buoc_xu_ly` gom những thứ có **kiểu** gì? Bạn lặp trên nó như lặp trên cấu trúc nào đã học?
- Câu hỏi trung tâm: qua mỗi vòng, biến giữ kết quả nên được **gán lại** hay chỉ cần gọi hàm? Nếu gọi mà không giữ thì mất gì?
- Trường hợp không có bước nào: vòng lặp chạy mấy lần, và giá trị trả về ra sao? Có cần nhánh `if` riêng không?
- Ba bước của đề bài tương ứng ba phép biến đổi quen thuộc — hãy liệt kê công cụ cho từng bước (đo trung bình, làm tròn, dựng chuỗi) trước khi viết.
- Tự mở rộng: nếu một bước muốn trả về **nhiều** giá trị cho bước sau duyệt, thiết kế hiện tại còn đúng không? Đó là dấu hiệu của nội dung Bài 07.

**Bài 3 — Ghép nhiều tiêu chí**
- Bước 1: để lương cao hơn trở thành "nhỏ hơn" theo chiều tự nhiên của Python, giá trị số bạn trả về phải như thế nào? Với tên, chiều tự nhiên đã đúng chưa?
- Bước 2, ý tưởng chủ đạo là **trang trí – sắp xếp – gỡ trang trí**: thay vì bảo `sorted` cách so sánh, bạn tự dựng một danh sách mà việc sắp theo **chiều tự nhiên** đã cho đúng thứ tự mong muốn. Câu hỏi cần trả lời: mỗi phần tử của danh sách trung gian phải chứa những gì để (a) so sánh được theo cả hai tiêu chí, (b) vẫn lấy lại được bản ghi gốc sau khi sắp?
- Vì sao bản ghi gốc phải nằm ở **vị trí thứ ba** của bộ ba chứ không phải vị trí đầu?
- Ràng buộc "không được xuất hiện tên trường" buộc mọi hiểu biết về dữ liệu đi vào hàm qua đường nào?
- Biến thể một tiêu chí: đọc lại mục 1.7, phần tuple so **từ trái sang phải**. Hai người **bằng lương** thì sau khi so tiêu chí đầu, vị trí **tiếp theo** mà Python đem ra so là vị trí nào, và ô đó đang chứa **kiểu dữ liệu** gì? Hãy chạy biến thể đó trên dữ liệu thật rồi đọc kỹ dòng lỗi, đừng đoán từ lỗi.
- Câu hỏi so sánh hai cách viết: một bên giao hàm so sánh cho `sorted` qua `key`, một bên tự dựng danh sách trung gian rồi mới sắp. Bên nào tạo thêm dữ liệu tạm? Bên nào đọc gần gũi hơn khi chỉ có một tiêu chí? Trả lời bằng quan sát của chính bạn khi chạy cả hai.
