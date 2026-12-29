# Bài 01 — Gợi ý hướng dẫn

> Track: Trung cấp (Intermediate) · Bài 01

Trang này **không cho lời giải sẵn** và cũng **không viết hộ biểu thức mà đề bài yêu cầu bạn tự viết**. Mỗi gợi ý chỉ nói bạn nên xem lại điều gì, nên kiểm tra dữ liệu nào, và câu hỏi nào nên tự trả lời trước. Hãy bí thật sự rồi mới đọc.

## Dễ

**Bài 1 — Bình phương**
- Xem lại mục 1.2: bài này thuộc dạng comprehension **không có** phần lọc. Câu hỏi cần trả lời: biểu thức đặt trước `for` phải tính từ cái gì?
- Cạm bẫy: kết quả của comprehension chỉ tồn tại nếu bạn **gán** nó cho biến.
- Tự kiểm tra: số phần tử của kết quả so với `len(so)` nói lên điều gì?

**Bài 2 — Lọc theo điều kiện**
- Hãy dịch cụm "từ 18 trở lên" sang một phép so sánh, rồi tự hỏi `>` hay `>=` mới đúng.
- Bài này yêu cầu **bớt** phần tử, nên `if` đứng ở vị trí nào trong hai vị trí đã học (1.3 so với 1.4)?
- Tự kiểm tra: đếm tay trên dữ liệu đề bài, so với độ dài kết quả.

**Bài 3 — Chữ cái đầu, không trùng**
- Muốn lấy ký tự đầu của một chuỗi, bạn đã học cách nào ở Track 01?
- Phân biệt ba dấu mở: `[]`, `{}`, `{a: b}` — cái nào cho ra **set**?
- Câu hỏi "vì sao ít phần tử hơn" nằm ở tính chất nào của set (Bài 08 Track 01)? Hãy trả lời bằng ngôn ngữ của mình.

**Bài 4 — Đảo ngược dict**
- Để có cả key lẫn value trong một vòng duyệt dict, bạn cần phương thức nào của dict?
- Kết quả là dict nên phần đầu của comprehension phải có dạng **một cặp** — cặp đó lấy gì làm key, lấy gì làm value so với bản gốc?
- Tự kiểm tra: độ dài kết quả. Nếu nó ngắn hơn dict gốc, dữ liệu đầu vào đã có đặc điểm gì?

**Bài 5 — Đọc và đoán**
- Đừng vội chạy. Với mỗi biểu thức, trả lời hai câu: **cặp ngoặc** nào bao quanh nó, và biến lặp đi qua nguồn nào?
- Với `range(4)`: hãy tự liệt kê các giá trị mà Python sinh ra, thay vì đoán kết quả cuối.
- Dòng `b` và dòng `d` chỉ khác nhau một ký tự — hãy tìm xem ký tự đó đổi **kiểu** kết quả thế nào.
- Câu hỏi phụ về `len()` chỉ trả lời được nếu bạn phân biệt được "dựng xong tất cả rồi đưa ra" và "sinh từng cái khi cần".

## Trung bình

**Bài 1 — Bảng xếp loại**
- Tách bài thành hai vật phẩm riêng: một `def` thuần túy trả về chuỗi xếp loại, và một phần duyệt dict. Đừng trộn `print` vào hàm xếp loại.
- Câu hỏi thiết kế: phần lọc "những bạn Giỏi" nên lọc trên **dict dữ liệu ban đầu** hay trên **kết quả đã xếp loại**? Hai cách khác nhau ở số lần gọi hàm.
- Tự kiểm tra: đếm số bạn phải xuất hiện ở kết quả thứ hai.

**Bài 2 — Đếm chữ cái**
- Hãy tự trả lời: nếu duyệt **từng ký tự của chuỗi** làm key, điều gì xảy ra với các ký tự lặp lại? Từ đó suy ra tập key nên lấy từ đâu.
- Trước khi đếm, hai bên (key và chuỗi đem đếm) cần được đưa về cùng một dạng nào?
- Phần kiểm chứng tổng: bạn đã có công cụ nào để cộng toàn bộ giá trị của một dict (Bài 07, 08)?
- Cạm bẫy: kết quả của phép kiểm tra tổng lệch 0 một cách "đẹp" thường có một nguyên nhân rất cụ thể về hoa/thường.

**Bài 3 — Tách tên file và phần mở rộng**
- a) Với một chuỗi dạng `a/b/c`, cách nào cho bạn đoạn cuối mà không cần đếm dấu `/`?
- b) "có chứa dấu chấm" — bạn cần một phép biến đổi hay một phép **kiểm tra sự tồn tại**?
- c) Hãy tự chạy riêng `split(".")` trên phần tử cuối của danh sách và nhìn kết quả. Điều đó có phá vỡ giả định nào của cách viết "lấy phần tử cuối sau khi split" không?
- Khi đã thấy vấn đề, quay lại mục 1.4: bài này cần **chọn giá trị** hay **lọc phần tử**? Đề bài yêu cầu mọi file đều có mặt — chi tiết đó quyết định lựa chọn.
- Tự kiểm tra: độ dài dict so với độ dài danh sách tên file.

## Khó

**Bài 1 — Chuyển vị ma trận**
- Trước khi viết comprehension, hãy trả lời: phần tử đầu tiên của kết quả gồm những giá trị nào, và chúng nằm ở **vị trí nào** của các hàng gốc?
- Comprehension lồng có hai `for` — `for` nào ứng ra "duyệt cột", `for` nào ứng với "lấy từ từng hàng"?
- Câu hỏi a: thay vì đoán lỗi, hãy tạo một ma trận có hàng ngắn rồi truy cập ngoài phạm vi một phần tử. Python phàn nàn về **chỉ số** hay về **đối tượng**?
- Câu hỏi b: bạn vừa quan sát được một giả định ngầm. Hãy nghĩ tới một đại lượng nào đó của từng hàng mà nếu **tất cả các hàng cùng một giá trị** thì dữ liệu đều; rồi hỏi: làm sao thu được tập hợp các giá trị đó bằng đúng một comprehension?

**Bài 2 — Gom nhóm theo lớp**
- Hãy trả lời câu hỏi thiết kế trước: dict comprehension của bạn nên lặp trên **cái gì** để mỗi nhóm chỉ được tính một lần?
- Với mỗi nhóm, danh sách thành phần tử được lấy bằng cách nào từ danh sách gốc?
- Cạm bẫy: một phần tử của `phan_lop` không phải là một chuỗi. Khi duyệt, bạn lấy được mấy giá trị cùng lúc, và điều đó xảy ra nhờ cú pháp nào đã học ở Bài 08?
- Phần đếm sĩ số: kết quả mong muốn là dict hay list các cặp? Điều đó quyết định bạn dùng dấu ngoặc nào.

**Bài 3 — Đối chiếu hai nguồn**
- Ba comprehension của bài chỉ khác nhau ở hai câu hỏi: **nguồn lặp là tập nào**, và **điều kiện giữ lại nói về tập nào**. Hãy lập bảng ba dòng tự điền trước khi viết code.
- Với `diem_hop_le`: dữ liệu bạn cần (điểm) nằm ở nguồn nào, còn điều kiện "thuộc lớp" kiểm tra trên nguồn nào?
- Câu hỏi hiệu năng: thay vì trả lời "nhanh hơn", hãy tự hỏi khi kiểm tra `x not in <list>` thì Python phải làm bao nhiêu phép so sánh, và với `<set>` thì khác chỗ nào.
- Câu hỏi về cái mất: list giữ những thông tin nào mà set không giữ? Hãy nghĩ tới một báo cáo in theo thứ tự danh sách lớp — nó còn đúng sau khi đổi sang set không?
