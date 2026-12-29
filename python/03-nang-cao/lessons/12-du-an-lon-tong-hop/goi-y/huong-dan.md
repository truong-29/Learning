# Bài 12 — Gợi ý hướng dẫn

> Track: Nâng cao (Advanced) · Bài 12

Trang này **không đưa đáp án thiết kế**. Không gợi ý nào nói tên chế độ thứ tư, không gợi ý nào chọn giúp bạn list hay set, không gợi ý nào chỉ điểm nghẽn, không gợi ý nào viết công thức cắt cho bài tiền tố, và không gợi ý nào nói hàng nào trong bảng Khó 3 nên trả lời "không". Mỗi gợi ý chỉ trả lại một **câu hỏi về bất biến hoặc về bằng chứng**, kèm mục cần đọc lại.

## Dễ

**Bài 1 — `thanh_lieu` — hợp đồng chuẩn hóa.**
- Thứ tự của hai phép biến đổi là một phần của hợp đồng: chuẩn hóa **rồi mới** tách, hay tách rồi mới chuẩn hóa? Với dữ liệu đã cho, hai thứ tự khác nhau ở đâu?
- Hàm của bạn có đường nào chạm tới `open`, `print`, hoặc một biến module không? Nếu có, đó là lỗi của **hình dạng** hàm chứ không của logic.
- Ca rỗng và ca "chỉ có dấu câu" cho ra cùng một kết quả — nhưng đó là **một** kết quả hay **hai** test? Viết cả hai.
- Đọc lại Bài 10 Track 02 mục 1.6 (`findall` và cái bẫy nhóm) và Bài 09 Track 01 mục 1.4 (method chuỗi trả về chuỗi mới).

**Bài 2 — `them_vao_index` — giữ bất biến chỉ mục.**
- Trước khi sửa gì, chép lại ba bất biến ở đề thành ba dòng test **chưa chạy được**. Đó là thứ sẽ giữ bạn khi đổi cách cài đặt.
- "Thêm" mà phải dựng lại toàn bộ chỉ mục thì Bài 05 mục 1.2 đã gọi tên chi phí đó là gì?
- Nếu bạn chọn "trả về chỉ mục mới": hai cấu trúc cùng tồn tại có làm test nào của bạn trở nên mơ hồ không? Nếu bạn chọn "sửa tại chỗ": ai còn nhìn thấy object cũ?
- Kiểm tra "đọc một khóa chưa có" bằng một dòng in ra `len(chi_muc)` **trước** và **sau**. Cái gì đổi?

**Bài 3 — `--che-do` — một cờ, một chiến lược.**
- Hợp đồng giữa các chiến lược là gì: cùng tên hàm, hay cùng **hình dạng hành vi** (nhận gì, trả gì)? Bài 08 mục 1.6 đã trả lời — hãy trích lại bằng một câu.
- Nếu dispatch của bạn cần biết tên cụ thể của một chiến lược thì sao? Đó là dấu hiệu thiết kế hỏng, hay chỉ là một dòng `if` vô hại? Tự kiểm bằng cách đếm số chỗ phải sửa khi thêm chế độ thứ năm.
- Cờ `--che-do` nhận giá trị mới từ đâu? Có hai nguồn sự thật trong code của bạn không?
- Exit code 2 đến từ đâu trong dự án — từ code của bạn hay từ argparse? Nói rõ để khỏi viết một dòng kiểm tra thừa.

**Bài 4 — Không có kết quả không phải dữ liệu hỏng.**
- Với mỗi tình huống, hỏi theo ba trục: **ai raise**, **người dùng thấy gì**, **mã exit nào**. Nếu hai tình huống trùng cả ba trục, bạn chưa phân biệt được chúng.
- `except Exception` ở `main()` gộp mấy số phận thành một? Số phận nào bị mất tích?
- Test nào của bạn sẽ **vẫn xanh** nếu ai đó nuốt lỗi? Viết lại nó để nó đỏ khi lỗi bị nuốt.
- Đọc lại Bài 03 Track 02 mục 1.7 (chỉ bắt những lỗi bạn biết cách đối xử) và Bài 12 Track 02 mục 1.4 (bảng mã exit).

**Bài 5 — Tối ưu phải giữ nguyên hành vi.**
- Với mỗi ứng viên, đừng hỏi "nó nhanh hơn không". Hỏi: "**hành vi nào của nó trên dữ liệu nào sẽ khác đi?**" Nếu bạn không chỉ ra được một dữ liệu, bạn chưa trả lời.
- Một cấu trúc "đã có thứ tự" khác với một kết quả "có thứ tự chuẩn" ở chỗ nào? Hai cái đó có phải là một không?
- Bạn cần một dòng assert nào để mọi lần tối ưu sau **buộc** phải chứng minh? Hình dạng của nó đã có ở Bài 10 (mục nào?).
- Đây là bài nhận diện: đừng dựng vòng đo ở đây. Vòng đo là Khó 1.

## Trung bình

**Bài 1 — Chiến lược thứ tư, không sửa caller.**
- Viết hợp đồng của chiến lược mới **trước** khi viết hàm: nhận gì, trả gì, `so_lan` được định nghĩa thế nào. Nếu bạn không viết được ba dòng đó, bạn chưa có chiến lược — bạn có một hàm.
- Đếm số chỗ phải sửa: nếu nhiều hơn "một dòng thêm vào registry", thì chỗ nào đang biết tên chế độ?
- Test của bạn có phân biệt được "registry có 4 khóa" và "registry có 4 khóa nhưng hai khóa trỏ cùng một hàm" không? Ô nào trong registry là thứ bạn đang kiểm?
- Đọc lại Bài 08 mục 1.3 (thêm một dòng registry, caller không đổi một ký tự) và mục 1.7 (ai sở hữu registry). Tên chế độ và cách dựng nó là **phần việc của bạn**, không phải của gợi ý này.

**Bài 2 — Postings: list hay set.**
- Chọn **một** thao tác rồi mới chọn cấu trúc. Nếu bạn đang so sánh "cả hai cách chứa" mà chưa có thao tác, bạn đang so hai thứ không cùng đơn vị.
- Đơn vị chi phí của bạn là gì: phép so sánh, phép tra, hay phép dời phần tử? Viết ra, rồi đếm **thật** trên cùng một dữ liệu.
- Hai cách cho cùng một **tập** kết quả — nhưng tập đó in ra theo thứ tự nào? Chỗ nào quyết định?
- Bộ nhớ phụ: thêm một cấu trúc phụ để đổi lấy thao tác rẻ hơn thì ai trả? Bài 01 mục 1.9 và Bài 05 mục 1.4 đã đặt câu hỏi đó hai lần.
- Kết luận của bạn phải có dạng "[A] rẻ hơn ở [X] vì [cơ chế], đắt hơn ở [Y]" — nếu mất mệnh đề "vì", nó là sở thích chứ không phải phân tích.

**Bài 3 — Báo cáo giống nhau từng byte.**
- Liệt kê **mọi** chỗ một thứ tự có thể lọt vào báo cáo: key của dict, phần tử của array, thứ tự duyệt khi dựng. Đếm được mấy chỗ?
- `sort_keys` sắp cái gì và **không** sắp cái gì? Bài 06 Track 02 mục 1.4 đã nói rõ ràng; kiểm lại bằng một dòng code của bạn.
- Hai file cùng nội dung khác thứ tự mảng: bạn **muốn** báo cáo giống nhau hay khác nhau? Quyết định đó là thiết kế, không phải kỹ thuật. Nếu chọn "giống", bạn đang vứt bỏ thông tin gì?
- Vì sao test hai-lần-chay vẫn có giá trị khi thứ tự chèn của dict vốn đã ổn định? Gợi ý: một test kiểm **tính chất**, không kiểm **hành vi hiện tại của một implementation**.

## Khó

**Bài 1 — Một vòng tối ưu trọn vẹn.**
- Chạy bước "đo" **trước** khi có giả thuyết. Nếu bạn đã biết chỗ sửa, bạn không còn đo — bạn đang xác nhận.
- Giả thuyết của bạn có chứa một **cơ chế đo được** không? "Đắt vì bị gọi nhiều" đo bằng `ncalls`; "đắt vì cấp phát lại" đo bằng gì? "Vì Python chậm" đo bằng gì?
- Trước khi đổi, chép ra: số dòng thay đổi, và **một** dòng kiểm hành vi. Nếu hai thứ cùng đổi, kết luận thuộc về cái nào?
- Đo lại mà `ncalls` không đổi thì bạn vừa học được gì? (Đây là câu hỏi về bằng chứng, không về tốc độ.)
- Đọc lại đúng sáu bước ở Bài 10 mục 1.1 và quy tắc "không ngưỡng byte" ở mục 1.4. Tên hàm và `ncalls` là của bạn; bài này không cho trước.

**Bài 2 — Tìm theo tiền tố, không thêm cấu trúc mới.**
- Khi nào thì "tìm trong một danh sách đã sắp" tốt hơn "duyệt tất cả"? Bài 03 mục 1.3 đã có bất biến; bài này hỏi bạn **dùng** nó trên khóa của dict chứ không phải trên list số.
- Tiền tố khớp với những term nằm ở đâu trong một danh sách term **đã sắp**? contiguous hay rải rác — và câu trả lời đó quyết định bao nhiêu phần tử bạn cần nhìn.
- Chỗ dễ sai nhất: nhập của bạn chưa đi qua hàm chuẩn hóa. Test nào bắt được, và test nào đang âm thầm giả định giúp người dùng?
- Đặt câu hỏi thiết kế: tiền tố là **một chiến lược ngang hàng** với ba chiến lược kia, hay là **cách sinh ra danh sách term** rồi giao cho chiến lược cũ? Hai đáp án dẫn tới hai chỗ sửa rất khác nhau; chọn theo tiêu chí "caller không biết tên" của Bài 08.
- Không có cấu trúc mới nào ở đây là đáp án đúng — nếu bạn cảm thấy cần một cây, hãy đọc lại danh sách cấm trong đề.

**Bài 3 — Ba điểm trong pipeline: thread, process, asyncio, hay không.**
- Với **từng** hàng, hỏi đúng một câu: "ở đây, thời gian trôi vì CPU không kịp, hay vì đang **chờ**?" Hai câu trả lời dẫn tới hai hướng khác nhau, và Bài 06 mục 1.2 đã đặt câu hỏi đó.
- Ô "Bằng chứng" chỉ hợp lệ khi nó trỏ về: một con số đã đo trong Bài 06/07, một câu tài liệu **có phạm vi**, hoặc một chi phí mà chính dự án của bạn đếm được. "Vì GIL" đứng một mình **không** phải bằng chứng — nó phải kèm phạm vi và kèm cái đã đo.
- Phần việc của bạn nhỏ tới mức nào? So nó với **phí dựng rạp** đã đo ở Bài 06 (mục 1.9 và Lỗi thường gặp số 9). Nếu không nhớ con số, đừng chép lại: hãy tự tính lại theo đơn vị "phần việc của tôi có mấy mục".
- Hàng nào có thể trả lời "không"? Bài này **không** nói cho bạn. Nhưng nếu cả ba hàng cùng một lý do giống hệt nhau, nhiều khả năng bạn chưa tách được **chờ** khỏi **tính**.
- Với câu (c): tính chất "một chỗ chặn thì tất cả đứng" thuộc về mô hình nào trong ba mô hình bạn đang chọn? Nó loại trừ những đáp án nào?
