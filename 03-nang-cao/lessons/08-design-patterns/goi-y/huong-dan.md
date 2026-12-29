# Bài 08 — Gợi ý hướng dẫn

> Track: Nâng cao (Advanced) · Bài 08

Trang này **không chọn thay bạn**. Không gợi ý nào nói "dùng class" hay "dùng dict", không gợi ý nào viết sẵn docstring của `bao`, và không gợi ý nào chỉ tên exception. Mỗi gợi ý chỉ trả lại **một câu hỏi** mà bài này đã trả lời ở mục được dẫn. Nếu bí, đọc đúng số mục.

## Dễ

**Bài 1 — Trigger của Strategy.**
- Câu hỏi duy nhất cho mỗi đoạn: "nó có **state riêng** không, và có **mấy phép** đọc/ghi state đó?" — hai đáp án đó quyết định bậc, không phải độ dài đoạn code.
- Đoạn bị gọi là nghi thức: hãy đếm số dòng `self.` trong thân class. Không có dòng nào thì class đang không chứa gì.
- Với câu "điều gì buộc bạn quay lại class": nếu câu trả lời là "khi cần chuẩn hóa" thì bạn đang trả lời bằng thẩm mỹ. Tìm **một thay đổi cụ thể** của đề bài.

**Bài 2 — Trigger của Factory.**
- Đếm số nhánh và đếm số nơi phải sửa khi thêm một loại. Con số nào lớn hơn?
- Dòng cuối của hàm đó là triệu chứng nặng nhất: nó biến "không biết" thành "có kết quả". Hỏi: người gọi tiếp theo sẽ làm gì với giá trị đó?
- Với `from`: đọc lại mục 1.7 — `__cause__` là object lỗi **gốc**, và đó là thứ duy nhất còn cho biết "nguyên văn KeyError nào".

**Bài 3 — Đếm callback, không đoán.**
- Bài này có **hai** câu hỏi khác nhau ghép lại: một về số lần gọi, một về object nào được dùng làm tham số mặc định. Đừng trả lời câu thứ hai bằng cách nhắc lại câu thứ nhất.
- Viết tay `log` trước khi chạy; nếu đoán sai, chỉ ra **dòng nào** tạo ra kết quả thật.
- Câu "do pattern hay do vòng lặp của bạn": tìm đúng một dòng code quyết định con số đó.

**Bài 4 — Nhận ra over-engineering.**
- Mỗi đề xuất chỉ được xét với **một** câu hỏi: "vấn đề nào trong code sẽ biến mất?" Nếu phải trả lời "sau này", đó chưa phải vấn đề.
- (ii) và (iii) bị loại bởi cùng một lý do nhưng ở hai chỗ khác nhau — nói ra khác nhau đó.
- Câu chốt: đề xuất con số nào bạn đo được bằng cách đọc code (số dòng, số class, số nơi phải sửa), không phải bằng cảm giác "gọn hơn".

**Bài 5 — Read, rồi refactor nhỏ.**
- "Không đổi gì" phải được nói bằng **dòng code**, không bằng tính từ. Chỉ ra dòng đó.
- Khi thêm cách tính có state: trước hết liệt kê **mấy phép** sẽ cùng đọc state đó. Một phép thì bậc dưới vẫn còn sống.
- Hai docstring yêu cầu ở cuối là hai loại hợp đồng khác nhau: một cái mô tả **gọi**, một cái mô tả **quyền sửa**. Đừng viết hai lần cùng một ý.

## Trung bình

**Bài 1 — Ba bậc của cùng một bài toán.**
- Muốn một hàm dùng được cho cả ba nhu cầu, hãy viết hợp đồng **trước khi** viết thân: nhận gì, trả gì. Nếu hợp đồng phải nhắc tới tên một chiến lược cụ thể thì nó chưa phải hợp đồng.
- N2 và N3 chỉ lệch nhau một đặc điểm. Tìm đúng đặc điểm đó rồi mới chọn bậc — đọc lại mục 1.4, đoạn "kiếm được chỗ đứng".
- N4: nếu bạn chọn class vì "nó trông quan trọng", hãy viết ra **state nào** và **phép thứ hai là gì**. Thiếu một trong hai là chưa đủ điều kiện của mục 1.5.
- Vòng kiểm "cùng loại kết quả": `None` có phải số không, và test nào bắt được nó?

**Bài 2 — Factory sạch, từ khóa hỏng đến hành vi có chủ đích.**
- Chạy ba ca trước khi kết luận. Điều gì **không** nổ trong ba ca đó chính là nội dung bài.
- `get(loai, lambda...)` hợp thức hóa một trạng thái nghiệp vụ. Chọn: exception có tên, hay mặc định **tường minh** qua tham số? Nêu hậu quả của mỗi lựa chọn với người gọi.
- Hai cách cô lập registry khác nhau ở chỗ bạn đổi **tham số** hay đổi **phạm vi chứa kho**. Cái nào buộc phải sửa các chỗ gọi cũ?
- Câu chốt "khi nào registry nên là tham số": tìm một tình huống mà hai test cùng lúc cần hai kho khác nhau.

**Bài 3 — Hợp đồng của một list callback.**
- Bốn test phải kiểm **bốn** tính chất độc lập: đừng để một test kiểm hai thứ rồi không biết mình vừa phát hiện gì.
- Test (d): hãy ghi lại chính xác thứ tự đã chạy, thay vì chỉ "có exception". Hợp đồng của bạn phải nói được về cái **chưa** chạy.
- Đổi policy: một `try/except` trơ trọi là mất dấu (Lỗi thường gặp số 7). Trong hợp đồng mới, "phải còn dấu vết" nghĩa là gì — kiểm bằng dòng nào?
- Câu "đăng ký trong lúc notify": bạn đã có số liệu đo rồi; câu hỏi là bạn **chọn** hợp đồng nào và viết bất biến tương ứng. Hai lựa chọn đó không cùng đúng.
- `set`/`weakref`/`logging`: mỗi cái đổi **một** phần của hợp đồng (thứ tự / vòng đời / bằng chứng lỗi). Gọi đúng cái bị đổi.

## Khó

**Bài 1 — Mở để thêm, đóng để sửa — bằng số dòng.**
- Bất biến "bốn loại cũ trả giống hệt" nên được kiểm bằng **hai lần chạy và một phép so sánh**, không bằng mắt.
- Khi nhu cầu đổi (state + phép thứ hai), hãy tìm bằng chứng trong chính đề bài: chỗ nào buộc bạn giữ thông tin **giữa hai lần gọi**?
- "Cơ học, không lời hứa": liệt kê dòng đổi. Nếu danh sách đó rỗng thì claim của bạn đã có bằng chứng.
- Câu bẫy bảng giá từ file: phân biệt "registry chứa dữ liệu" với "registry chứa hành vi". Cái nào khiến `isinstance` quay lại?
- Phần class cha: mục 1.9 đã có sẵn tiêu chí. Đếm state và đếm phép, đừng đếm số class.

**Bài 2 — Hai phương án đều đúng, một cái đáng hơn.**
- Viết bản **tối giản** cho cả hai trước. Nếu P2 dài hơn P1 gấp ba lần khi mới có hai nơi nhận tin, đó đã là dữ liệu.
- Bốn cột so sánh: mỗi ô phải trỏ về **một dòng code cụ thể** của bạn. Ô nào chỉ có tính từ là ô chưa đo.
- Câu "P1 thắng khi nào": tìm tình huống mà số bước để đọc hết luồng **quan trọng hơn** tính mở.
- Bất biến nên phát biểu được thành: "mọi nơi đăng ký đều nhận đúng một lần cho mỗi sự kiện" — kiểm bằng số đếm, không bằng log người đọc.
- Câu chốt về tên gọi: nếu bỏ chữ "Observer" mà code và test vẫn y nguyên, thì tên đó đang mang trọng lượng gì?

**Bài 3 — Từ chối một pattern, có luận cứ.**
- Với mỗi đề xuất, yêu cầu **một dòng code thật** trong module 200 dòng đó làm bằng chứng cho vấn đề. Không có dòng nào thì dừng ở đó.
- `Config`: `a is b` và mutate-then-read chứng minh điều gì, và **không** chứng minh điều gì?
- Hai chi phí của state toàn cục đã được đo ở Lỗi thường gặp số 4 và số 8; gọi đúng tên bệnh.
- Abstract Factory: triệu chứng phải đếm được hôm nay (số họ object đổi cùng lúc, số nơi phải sửa đồng thời). "Sau này có thể" không phải triệu chứng.
- Ba câu ≤ 40 từ là phần khó nhất: nếu câu của bạn có chữ "linh hoạt" mà không có con số, viết lại.
