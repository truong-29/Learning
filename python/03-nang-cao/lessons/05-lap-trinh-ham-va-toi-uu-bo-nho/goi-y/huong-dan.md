# Bài 05 — Gợi ý hướng dẫn

> Track: Nâng cao (Advanced) · Bài 05

Trang này **không cho lời giải sẵn**. Mỗi bài chỉ gợi mở hướng đi, câu hỏi nên tự trả lời, và cạm bẫy cần tránh để bạn **tự viết** code. Hãy tự làm trước khi đọc xuống.

## Dễ

**Bài 1 — Đứng ở đâu thì vỡ.**
- Chạy được cả hai dòng không có nghĩa hai dòng làm cùng một việc: hãy liệt kê **thứ mà bản có `list(...)` phải giữ** mà bản kia không phải giữ.
- Câu "20 triệu dòng" nên trả lời bằng một đại lượng (số dòng đồng thời sống), không bằng cảm giác "sẽ chậm".
- Trong ví dụ tổng hợp, chỗ nào **cần** nhìn lại toàn bộ dữ liệu? Đó chính là chỗ vật hóa hợp lệ.

**Bài 2 — Bốn class, một câu hỏi.**
- Bất biến của quy tắc: `__dict__` xuất hiện ở class nào, và ở class con thì do **ai** quyết định?
- Kết quả đo được có thể ngược kỳ vọng: class **con** không khai báo gì lại có dict, trong khi class cha thì không. Đừng cãi với số liệu — hãy tìm mắt xích nào trong chuỗi thừa kế không khai báo `__slots__`.
- Câu mở rộng: một phép kiểm nào (chạy được trong test, không cần đo byte) sẽ tố giác việc subclass lấy lại dict?

**Bài 3 — Tên nào được gán.**
- Trước khi chạy, viết danh sách **những tên được phép** của từng class; gán ngoài danh sách thì chuyện gì xảy ra?
- Hai thông báo `AttributeError` khác nhau về chữ: một cái nói "no attribute", cái kia nói "can't set attribute". Sự khác nhau đó là của **cơ chế** nào?
- Ba phát biểu (a)/(b)/(c): chọn một và bác hai bằng **một câu mỗi cái**, dẫn chứng là phép đo bạn vừa chạy.

**Bài 4 — Phép đo nông.**
- Câu hỏi đúng để tự trả lời: "phép đo này nhìn thấy cái gì, và cái gì nằm **sau một mũi tên** thì nó không nhìn thấy?"
- Một câu trích docs đáng giá hơn ten dòng suy đoán — tìm đúng câu đó ở mục 1.5.
- Khi đề nghị "đo tổng", có hai hướng: tự đi đệ quy, hoặc dùng công cụ thật. Hướng nào thuộc bài này, hướng nào thuộc Bài 10?

**Bài 5 — Bốn hàm, một câu phân loại.**
- Đừng đọc từng dòng code; đọc **ai sở hữu object được sửa**.
- Phép thử "hai lần cùng input" rất mạnh nhưng không phải toàn năng: có loại rò mà nó mù. Tìm hàm nào thuộc loại đó và vì sao.
- Docstring hợp đồng phải nói được: input bị đổi hay không, output là object mới hay object dùng lại.

## Trung bình

**Bài 1 — Hai biểu diễn, một bảng số.**
- Đọc bảng theo **chiều** và theo **cái có/không tồn tại để đo**; con số tuyệt đối không phải là kết luận.
- Khi có 1 triệu instance, cái gì nhân lên? Hãy chỉ đích danh đối tượng bị nhân lên đó.
- Phản biện "dùng `__slots__` cho mọi class": một câu về tính mở rộng, một câu về bằng chứng. Viết hai câu **trước** khi chọn.
- Test bất biến mà không so byte thì kiểm được gì? Gợi ý: một tính chất boolean, không phải số học.

**Bài 2 — Đường ống giữ mấy dòng sống.**
- Bất biến phải viết được thành: "sau khi yield một nhóm, số dòng đang giữ là …". Nếu câu đó cần đến `n` (tổng dòng) thì bạn chưa làm đúng.
- Phép so sánh `dem` của hai bản là bằng chứng về **hành vi**; `max = 3` là bằng chứng về **chi phí**. Đừng lẫn hai loại bằng chứng.
- Ý (c): cả hai bản đều có thể chết, nhưng chết **vì lý do khác nhau** — tìm ra chỗ đứng của mỗi lý do.
- Ý `sorted(...)`: liệt kê ba thứ mà stream không cho bạn, rồi xem `sorted` cần thứ nào.

**Bài 3 — Quyền sở hữu quyết định.**
- Với mỗi ca, tự hỏi: "cuối hàm này, còn ai **đang nhìn** object đó không?" — câu trả lời quyết định, không phải tốc độ.
- Vế `O(k)` mỗi lời gọi: nhân với số lời gọi rồi kết luận bằng định nghĩa ở Bài 01 mục về tổng.
- Câu về `del`: bộ nhớ giảm khi **không còn ai** tham chiếu. Hãy vẽ chiều tham chiếu trước khi trả lời.

## Khó

**Bài 1 — Top-k trong bộ nhớ chặn.**
- Trước khi code, phát biểu bất biến của buffer: nó luôn chứa bao nhiêu phần tử, và chứa **thứ gì** so với phần đã đi qua?
- Hai con số 444 376 và 200 byte là *quan sát shallow*: dùng chúng để nói về **vật thể bị giữ**, không phải về chi phí thật của cả quá trình.
- Dữ liệu biên: thay vì viết ba trường hợp tay, có cách nào **sinh** cả ba từ một khuôn không?
- Ý mở rộng (tổng số dòng, số nhãn phân biệt): cái nào cần *đếm*, cái nào cần *giữ*? Hai thứ đó có chi phí bộ nhớ rất khác nhau.
- Câu "nguồn đã là list": trả lời bằng **phần bạn cắt được** (bản sao/sắp xếp) và **phần bạn không cắt được** (nguồn).

**Bài 2 — Refactor biểu diễn node.**
- Số liệu `[True, True, True]` là thật. Nhiệm vụ của bạn là giải thích nó, không phải bẻ cong lý thuyết cho khớp kỳ vọng: tìm mắt xích thiếu trong chuỗi thừa kế.
- Muốn `__slots__` có hiệu lực thì điều kiện phải đặt ở **đâu** trong chuỗi class? (Một câu thôi.)
- Test chung cho ba class: tham số hóa bằng chính class. Test đó **cố ý** không kiểm điều gì — nói rõ đó là điều gì thì mới tính là hiểu bài.
- Phần thiết kế 3 triệu node: tách ba câu — chi phí thật nằm ở đâu, bằng chứng nào cần trước khi đổi, và rủi ro nào mở ra cho subclass sau này. Đừng trả lời cả ba bằng chữ "nhanh hơn".

**Bài 3 — Ba chỗ rò trong một module.**
- Mỗi hàm một câu: object trả về **thuộc về ai**?
- `dem_ma`: so với khuôn `dem_ma` ở mục 1.2 — cùng một cơ chế, vậy ở đây nó bị **dòng nào** che đi, và dòng đó chạy lúc nào?
- Hàm nào sửa thứ *không nằm trong tham số*? Đó là tiêu chí duy nhất để chia "phải sửa" khỏi "chỉ cần ghi hợp đồng".
- Chiến lược test: cần thứ gì để hai test không nhìn thấy nhau? Nếu chiến lược của bạn phụ thuộc thứ tự chạy, đó là dấu hiệu còn rò — biến nó thành triệu chứng, không phải đặc điểm.
- Ý Big-O: có hai cách thoát `O(n·m)`: một cách đổi **dữ liệu trả về**, một cách đổi **quyền sở hữu**. Nêu tên từng cách bằng một câu.
- Câu chốt về thread: rò nào trở thành race, rò nào chỉ là khó đọc? Muốn phân biệt, hỏi "có bao nhiêu kẻ đang **cùng ghi** vào một chỗ?".
