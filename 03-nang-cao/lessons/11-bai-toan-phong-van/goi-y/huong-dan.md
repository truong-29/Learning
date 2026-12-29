# Bài 11 — Gợi ý hướng dẫn

> Track: Nâng cao (Advanced) · Bài 11

Trang này **không giải bài**. Không gợi ý nào nói "dùng cấu trúc X", không gợi ý nào viết ra bất biến của bạn, không gợi ý nào cho độ phức tạp, và không gợi ý nào đưa key sắp xếp cuối cùng. Mỗi gợi ý chỉ trả lại **một câu hỏi phải tự trả lời** và một mục để đọc lại. Nếu bạn phải đọc tới mục 1.11 của lý thuyết để biết bài thuộc họ nào, thì đó là lúc quay lại bước 3 của quy trình — không phải lúc mở trang này.

## Dễ

**Bài 1 — Mã đơn xuất hiện một lần.**
- Đếm và tồn tại là hai câu hỏi khác nhau. `x in tap` trả lời cái nào, và cái nào bạn đang cần?
- Thứ tự kết quả đến từ đâu: từ dữ liệu, từ cấu trúc bạn chọn, hay từ lúc bạn duyệt? Một trong ba cái đó là thứ bạn **phải viết ra được trong hợp đồng**.
- Bản của bạn đi qua `ma_don` mấy lần? Lần thứ hai đi trên danh sách gốc, hay trên tập khóa?
- Kiểm "không sửa input": dòng nào trong hàm của bạn có khả năng làm việc đó? Đọc lại mục 1.2 và Bài 04 mục 1.8 về điều kiện của khóa.

**Bài 2 — Bảng log đóng mở van.**
- Trước khi code, viết ba dạng sự cố thành ba dòng tiếng Việt, rồi xem dòng nào cần biết "cái gần nhất", dòng nào chỉ cần biết "có hay không".
- Nếu bạn phát hiện mình đang giữ thêm một `set` ngoài cấu trúc chính: set đó đang nhớ gì mà cấu trúc chính không nhớ được?
- Sự cố thứ ba chỉ xuất hiện **sau khi** log kết thúc. Vòng lặp của bạn có lối ra nào cho trường hợp đó không?
- Đọc lại bất biến đã được viết sẵn ở mục 1.2 của Bài 04 và đổi tên đối tượng.

**Bài 3 — Ba ứng viên sáng giá nhất.**
- Đề cho một con số mà vùng làm việc của bạn **không được vượt**. Đó là `n` hay `k`?
- Heap trong Python là min-heap: nó xuất cái **nhỏ nhất**. Vậy "cái bị đuổi" phải là cái nào trong ba cái — tốt nhất, tệ nhất, hay tùy?
- Với ca hòa điểm: nếu hai hồ sơ cùng `diem`, ai quyết định ai ở lại? Tiêu chí đó nằm trong key của bạn chưa, và **cùng chiều** chưa?
- Độ phức tạp: heap của bạn có độ cao bao nhiêu, và mỗi lần vào/ra thì số thao tác tỷ lệ với cái gì? Mục 1.10 của Bài 03 đã đặt hai con số cạnh nhau cho hai cách lấy top-k — lấy đúng cặp đó, đừng tự viết lại.

**Bài 4 — Cặp ăn khớp trong dãy đã sắp.**
- Mỗi bước của bạn **loại bỏ** một bên. Hãy nói to: tại sao phần tử vừa bị loại **không thể** nằm trong bất kỳ nghiệm nào?
- Điều kiện để hai `trai` và `phai` được coi là "hai vị trí khác nhau" là gì, và nó quyết định điều kiện vòng lặp của bạn (`<` hay `<=`)?
- Chạy trên `[2, 2, 2, 2]` với `muc = 4` trước khi tin bản của bạn đúng với trùng lặp.
- Không có nghiệm thì báo gì? Viết câu đó vào hợp đồng **trước khi** viết `return`.

**Bài 5 — Mấy bước tới trạm kia.**
- `guon == den` là trường hợp nào trong hợp đồng của bạn, và nó được xử lý trước hay sau vòng lặp?
- Bất biến của `da_xem`: một đỉnh vào đó khi nào, và nếu vào **hai lần** thì chuyện gì xảy ra trên đồ thị có chu trình? Bài 04 đã đo cái giá đó, với một con số và một exception.
- Sentinel: `-1` và `0` phải khác nhau về ý nghĩa. Kiểm trên một cặp không tới được.
- Đỉnh có list hàng xóm rỗng: nó có được duyệt không, và kết quả đúng là gì?

## Trung bình

**Bài 1 — Đếm cặp khác nhãn vượt ngưỡng.**
- Tách bài toán thành hai phần: phần nào cần **trật tự**, phần nào cần **nhãn**? Mỗi phần có một bất biến riêng — viết cả hai.
- Trong bản quét theo trật tự trên toàn bộ giá trị: mỗi bước loại một bên, và có thể tính được nhiều cặp **cùng lúc**. Trong số những cặp được tính gộp đó, có cặp nào bị đề cấm vì trùng nhãn không?
- Câu hỏi đúng để tự kiểm: "đếm thừa bao nhiêu đơn vị?" — đó là một con số, không phải một tính từ. Tính nó trên ví dụ `nguong = 8`, rồi đối chiếu với hai đáp án bạn đã chạy.
- Nhóm theo nhãn dùng công cụ nào đã có từ Track 02 (mục 1.7 và 1.8 của Bài 09)? Sắp xếp thì dùng `sorted` hay `.sort()` — và hai cái đó khác nhau ở **điều gì với dữ liệu của người gọi**?

**Bài 2 — Ca máy có tổng chỉ số cao nhất.**
- Bất biến của bạn nói về **tổng** hay về **cửa sổ**? Một trong hai phát biểu là đủ để code đúng; tìm cái nào.
- Chạy hai dữ liệu: một dãy toàn số âm, và một dãy có `0`. Nếu cả hai cho cùng một "số lớn nhất", số đó đến từ dữ liệu hay từ chỗ khởi tạo của bạn?
- Tie-break "sớm nhất" nằm ở đâu: ở điều kiện `>`/`>=`, hay ở chỗ bạn ghi lại vị trí? Viết ra, rồi kiểm bằng một dữ liệu có hai cửa sổ cùng tổng.
- Bộ nhớ phụ: cách prefix và cách cửa sổ cố định khác nhau ở trục nào? Mục 1.4 đã nói — nhưng hãy tự trả lời theo dữ liệu của bạn.

**Bài 3 — Mấy cụm trạm rời nhau.**
- `da_xem` là của **từng lượt BFS** hay của **cả chương trình**? Chọn một, rồi giải thích hậu quả cho `so_nhom`.
- Bất biến sau mỗi lượt: "mọi đỉnh đã vào `da_xem` thuộc … ". Điền chỗ trống bằng một câu, đó chính là phần khó của bài.
- Kết quả có hai thành phần: số nhóm và danh sách kích thước. Danh sách đó có thứ tự chưa? Nếu chưa, ai quyết định thứ tự — vòng lặp `for dinh in hinh` hay bạn?
- Kiểm đếm được: `sum(kich_thuoc)` phải bằng cái gì, và vì sao đó là một phép kiểm **miễn phí**?

## Khó

**Bài 1 — Chọn k hồ sơ với ba tiêu chí ngược chiều.**
- Viết thứ tự chuẩn thành **một mệnh đề so sánh**: "A tốt hơn B khi …". Sau đó hỏi: trong min-heap, "tốt hơn" phải tương ứng với key **lớn hơn** hay **nhỏ hơn**?
- Câu hỏi quyết định cả bài: phần tử bị `heappushpop` đuổi có phải là phần tử **tệ nhất** trong `k + 1` phần tử đang xét không? Kiểm bằng một ca hòa điểm ở biên `k`, không bằng lý thuyết.
- Với (b): đừng so "nhanh hơn". Đếm: mỗi phần tử đi vào heap gây bao nhiêu phép so sánh, phụ thuộc vào `k` hay `n`? Phép sắp toàn bộ thì phụ thuộc vào gì? Thay `n = 200 000` và `k = 5` vào hai biểu thức.
- Với (d): nếu kết quả của bạn đổi khi đảo thứ tự input, thì thứ tự input đang là một phần của **key** chứ không phải của dữ liệu. Tìm trường nào đang đóng vai trò đó.

**Bài 2 — Đếm đoạn liên tiếp có tổng đúng bằng ngưỡng.**
- Trước hết, bác bỏ một hướng: vì sao "thu hẹp cửa sổ khi tổng vượt ngưỡng" **không** dùng được ở đây? Trả lời bằng một dòng dữ liệu cụ thể có số âm.
- Định nghĩa **một đoạn** thông qua hai đại lượng mà bạn đã biết tích lũy (mục 1.4 của bài này; và Bài 09 Track 02 mục 1.11). Với mỗi điểm kết thúc, câu hỏi còn lại là "có bao nhiêu điểm mở đầu cho một giá trị cụ thể?" — giá trị đó là gì, và nó đã xuất hiện ở đâu trong code của bạn?
- Máy đếm của bạn ghi nhận tổng hiện tại **trước** hay **sau** khi dùng nó để tính kết quả? Hai thứ tự cho hai đáp số khác nhau — chạy `[1, 4, -3]` với `muc = 2` rồi hãy quyết.
- Bộ nhớ phụ phụ thuộc `n`, số tổng tiền tố phân biệt, hay độ lớn của `muc`? Ba câu trả lời khác nhau dẫn tới ba kết luận khác nhau.

**Bài 3 — Tham lam, quy hoạch động, và một bộ phản ví dụ.**
- Phần (a): mệnh đề của bạn phải có dạng "với **mọi** bộ mệnh giá và **mọi** `muc`…". Nếu thiếu chữ "mọi", đó chưa phải mệnh đề.
- Phần (b): để tìm phản ví dụ, đừng đoán bừa. Lấy hai hoặc ba mệnh giá bất kỳ **không** có tính chất chia hết, chạy cả hai hàm cho `muc` từ `1` đến `30`, và in ra `muc` đầu tiên lệch nhau.
- Phần (c): ba câu hỏi của Bài 02 mục 1.10, theo đúng thứ tự — state là gì, transition là gì, base ở đâu. **Không** bắt đầu từ code. State của bài này là một con số chạy trên cái gì?
- Phần (d): bài toán của bạn có bao nhiêu **state phân biệt**? So sánh con số đó với `n` của năm bài trước — rồi kết luận độ phức tạp này đo bằng cái gì.
- Phần (e): "không có `muc` lệch nào trong `1..60"`" và "mệnh đề đúng với mọi `muc`" là hai phát biểu khác nhau. Nói rõ cái nào bạn vừa chứng minh, và một phản ví dụ **một** trường hợp là đủ để bác bỏ điều gì.
