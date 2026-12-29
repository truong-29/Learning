# Bài 04 — Gợi ý hướng dẫn

> Track: Trung cấp (Intermediate) · Bài 04

Trang này **không cho lời giải sẵn** và **không liệt kê hộ danh sách lỗi mà đề bài yêu cầu bạn tự tìm**. Gợi ý chỉ đặt câu hỏi, chỉ mục cần đọc lại, và gợi ý dữ liệu nên quan sát. Hãy tự làm rồi mới đọc.

## Dễ

**Bài 1 — Kế thừa và override**
- Hai câu hỏi để tự trả lời trước khi đoán kết quả: class nào trong số này **không** tự viết method đó? Khi Python không thấy method ở class của object, nó đi tìm ở đâu?
- Phần `thoi_gian`: có **hai** định nghĩa cho cùng một tên. Hãy dự đoán định nghĩa nào thắng khi object thuộc về class nào, rồi kiểm tra bằng cách in thuộc tính đó ngay trên class (không qua object).
- Với `super()` trong `BanhNuong`: chuỗi cuối cùng được dựng từ kết quả của ai, và của ai thêm vào?

**Bài 2 — `super().__init__`**
- Câu hỏi thiết kế: trong `__init__` của con, phần nào thực ra **của cha** và phần nào chỉ con mới có?
- Hãy để ý xem có `self` nào bạn phải tự truyền vào `super()` không — so với cách gọi thẳng tên class.
- Với method `mo()`: bạn muốn **thay** chuỗi của cha hay **dùng** chuỗi của cha rồi nối thêm? Hai lựa chọn đó dẫn tới hai cách viết rất khác.

**Bài 3 — `@property` chặn giá trị**
- a) Trước khi chạy, hãy lần theo dấu: dòng gán nào trong `__init__` sẽ kích hoạt phần nào của class? Lỗi phát sinh ở dòng nào và được **nêu** ở dòng nào — hai cái đó có trùng nhau không?
- b) Điều kiện thứ hai nên đặt trước hay sau điều kiện thứ nhất, và điều đó đổi gì trong thông báo người dùng nhận được? Thử một giá trị vi phạm cả hai để quan sát.
- c) Nếu `__init__` ghi thẳng vào biến đệm, thì "chốt" còn tác dụng ở thời điểm nào nữa không? Đây chính là điểm mà mục 1.8 gọi là "luật được áp dụng ngay từ lúc tạo object".

**Bài 4 — `__str__` cho người dùng**
- a) Chạy thử và chép nguyên văn. Dạng mặc định chứa những thành phần nào?
- b) `__str__` phải **trả về** cái gì? Nếu thân hàm chỉ in mà không trả về, Python sẽ phàn nàn ra sao — hãy thử cố tình làm vậy một lần.
- c) F-string cần một chuỗi. Hãy tự kiểm tra bằng cách đổi nội dung `__str__` rồi chạy lại dòng f-string: kết quả thay đổi theo không?

**Bài 5 — `==` và `is`**
- a) Chưa có `__eq__`, thì `==` đang dùng cách so sánh của ai? Hai lời gọi dựng object riêng biệt cho ra cùng một object không?
- b) Sau khi viết `__eq__`, hãy chạy **cả hai** phép so sánh lần nữa. Cái nào đổi, cái nào không đổi, và vì sao?
- c) Câu hỏi này cần chạy thật. Đọc tên lớp lỗi và tên loại trong thông báo: nó có liên quan gì tới việc dict phải biết tìm object ở đâu không? Hãy quay lại mục lỗi thường gặp số 7 cùng bài để đối chiếu cách diễn đạt.

## Trung bình

**Bài 1 — Đa hình cho phí thanh toán**
- Ba câu hỏi thiết kế: phần nào **giống nhau** ở cả ba hình thức (đó là việc của class cha)? Phần nào chỉ một hình thức có (đó là việc của chính nó)? Và class cha có cần biết tên các class con không?
- `in_phi` bị ràng buộc một vòng lặp — vậy nó còn được phép hỏi điều gì về từng phần tử? Liệt kê các câu hỏi dạng "hãy tự tính đi".
- Với mức phí "tối thiểu": có công cụ nào trong Python cho phép diễn đạt "a nhưng không dưới b" trong một biểu thức?
- Kiểm chứng ràng buộc "thêm class thứ tư không sửa `in_phi`": viết xong, hãy thử thêm thật — nếu bạn buộc phải sửa `in_phi`, thiết kế đang rò rỉ chỗ nào?

**Bài 2 — Exception có dữ liệu và `super()`**
- a) Đừng trả lời lý thuyết suông. Hãy comment dòng `super().__init__(...)` đi, chạy lại, in `str(e)`, rồi so với phiên bản có nó. Câu hỏi cần trả lời: thông báo nào là **thông điệp nghiệp vụ bạn cố ý viết**, thông báo nào chỉ là **dữ liệu thô** mà Python tự trưng ra khi không có thông điệp nào?
- b) Con thêm trường riêng thì phần việc của con là gì, và phần việc nào nên **trả về** cho cha? Có đoạn nào bạn đang chép lại từ cha mà lẽ ra không cần?
- c) Một class không có gì ngoài docstring thì thân của nó có được tính là rỗng không? Nó thừa hưởng những gì? Liên hệ: ở Bài 03 bạn đã viết exception kiểu này — bây giờ bạn giải thích được **vì sao** nó chạy chưa?
- d) Property gọi lúc nào trong vòng đời object — khi tạo, khi đọc, hay khi in? Nếu dữ liệu ngay từ đầu đã sai thì chuyện gì xảy ra ở dòng nào?

**Bài 3 — `__eq__` cho bản ghi**
- a) Hãy viết ra giấy một câu định nghĩa "hai bản ghi này là MỘT giao dịch" trước khi code. Trong định nghĩa đó, `so_luong` có vai trò gì? Nếu hai bản ghi cùng mã nhưng khác số lượng được coi là trùng, bạn sẽ mất gì khi khử trùng?
- b) So nhiều trường một lúc: có cách nào gộp chúng thành một giá trị so sánh duy nhất thay vì nối nhiều điều kiện?
- c) Chạy đủ bốn phép so sánh và ghi lại kết quả **kèm lỗi** (nếu có). Câu hỏi: ở trường hợp so với `tuple`, vì sao không có `AttributeError` dù code của bạn có chạm tới thuộc tính? Hãy nghĩ tới vai trò của tín hiệu "tôi không so sánh được với cái này".
- d) Sau khi `don_gia` được bảo vệ, hãy liệt kê **mọi** cách để tích ra 0. Có cách nào là dữ liệu hoàn toàn hợp lệ không? Điều đó có nghĩa là kết quả 0 tự nó cho phép kết luận "có lỗi" không?

## Khó

**Bài 1 — Tái cấu trúc class "phẳng"**
- Bài này cho sẵn một class rẽ nhánh theo một **chuỗi**. Câu hỏi mở đường: mỗi nhánh `if` tương ứng với loại object nào? Nếu mỗi loại tự trả lời câu hỏi của chính nó thì chuỗi `if` còn lý do tồn tại ở đâu?
- Tự hỏi tiếp: sau khi chuyển xong, còn cần lưu "loại" trong object không? Việc mất đi một trường như thế nói lên điều gì?
- Ràng buộc "thêm loại thứ tư không sửa chỗ cũ": hãy thử thật nghiêm túc. Nếu bạn phải sửa class cha, tức là có thông tin riêng của một loại đang bị đặt nhầm chỗ.
- Câu hỏi về `"Phuc Vu"` (viết hoa): đừng trả lời trừu tượng. Chạy thử dữ liệu đó trên bản cũ, rồi tạo cùng dữ liệu đó ở bản mới và quan sát **lỗi đến sớm hay muộn**, và ở dòng nào.

**Bài 2 — Ngưỡng và thuộc tính class**
- Ràng buộc "`can_nhap()` chỉ có một định nghĩa, ở cha" nghĩa là cha cần một dữ liệu mà con cung cấp. Câu hỏi: con nên cung cấp bằng cách **làm** hay bằng cách **khai**?
- Hãy thử nghiệm hai phép gán mà đề bài hỏi và in giá trị sau mỗi lần, trên **hai object khác nhau**. Hiện tượng "che" xuất hiện ở phép nào? Nó giống cơ chế nào bạn đã gặp ở ví dụ thẻ khách hàng (mục `loai`)?
- Câu hỏi "nếu ngưỡng không được đổi": hãy kiểm chứng bằng chính code trước khi đề xuất giải pháp.
- Nếu bạn định dùng property chỉ đọc để khóa ngưỡng, hãy trả lời luôn: nó có khóa được việc gán trên **class** không?

**Bài 3 — Sửa ba lỗi trong một họ class**
- Đề bài nói có đúng ba lỗi, và một mục được đánh dấu (A) **chưa chắc** là lỗi. Hãy bắt đầu bằng việc trả lời câu hỏi đó trước: có dòng nào trong code **sửa đổi** thứ nằm ở (A) không? Câu trả lời quyết định (A) là lỗi hay chỉ là rủi ro tiềm ẩn.
- Với (B): tạo hai object, tác động lên object đầu, rồi in trạng thái object thứ hai. Đó là kiểm chứng được yêu cầu ở cuối bài — hãy làm nó **trước khi** sửa, để thấy triệu chứng thật.
- Với (C): dựng object con rồi gọi `print` lên nó. Lỗi nêu tên thuộc tính nào, và thuộc tính đó lẽ ra được tạo ở đâu? So sánh vị trí dòng báo lỗi với vị trí dòng bạn nghi ngờ.
- Với (D): chạy và đọc tên lỗi. Hãy trả lời: lỗi này xảy ra **mấy lần** cho cùng một phép gán, và hai chỗ nào trong class đang tự gọi lẫn nhau?
- Chỉ khi đã quan sát đủ bốn triệu chứng, hãy sửa. Sau khi sửa, chạy lại **cả ba** kiểm chứng trong đề — kiểm chứng nào vẫn fail thì bạn còn sót lỗi tương ứng.
