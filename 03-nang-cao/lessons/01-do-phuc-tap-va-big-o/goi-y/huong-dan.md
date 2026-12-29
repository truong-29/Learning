# Bài 01 — Gợi ý hướng dẫn

> Track: Nâng cao (Advanced) · Bài 01

Trang này **không cho lời giải sẵn**. Mỗi bài chỉ gợi mở hướng đi, câu hỏi nên tự trả lời, và cạm bẫy cần tránh để bạn **tự viết** code. Hãy tự làm trước khi đọc xuống.

## Dễ

**Bài 1 — Ba đoạn code, ba cái máy đếm**
- Viết công thức của từng hàm trước khi bấm chạy: `a` là tổng của mấy số hạng? `b` và `c` là tổng của mấy số hạng? Đoán bằng công thức thì sai số mới có ý nghĩa.
- `c` chạy bao nhiêu lần vòng trong khi `i = 0`, khi `i = 1`, khi `i = n − 1`? Cộng lại bạn có một cái tên quen thuộc.
- Câu hỏi để tự trả lời: vì sao "bằng một nửa" mà vẫn cùng bậc — phát biểu nào ở mục 1.3–1.4 đã trả lời sẵn?

**Bài 2 — Xếp hạng theo tốc độ tăng trưởng**
- Đừng so các con số ở cùng một `n`; hãy so **tỉ số** khi `n` tăng. Đó là toàn bộ mẹo của bài này.
- `T3` và `T1` khác nhau đúng một hằng số 1000: với `n` đủ lớn, điều đó có nghĩa gì? Tìm một `n` mà ở đó `T5` còn **nhỏ hơn** `T1`, rồi giải thích bằng mục 1.6.
- Kết luận của bạn nên có dạng "tôi đang hỏi câu hỏi nào", không phải "tôi thích cái nào hơn".

**Bài 3 — Không có `for` nào trong dòng này**
- Tách dòng đó thành bốn biểu thức, ước lượng từng cái riêng rồi mới cộng. Chỗ hay sai: quên rằng `ds[100:]` **tạo list mới**.
- Với mỗi phần, tự hỏi: "nó có cách viết nào không nhìn hết dữ liệu không?" — có những việc không tồn tại cách đó, và đó là chỗ cần nhận ra.
- Đã đo ở mục 1.7: `sorted(ds, key=f)` gọi `f` đúng `n` lần. Vậy `sorted` tự nó đã là gì trước khi tính so sánh?

**Bài 4 — Giá thật của `append`**
- Chạy trước, giải thích sau. Con số `doi` in ra là dữ liệu; đừng diễn nó bằng cảm giác.
- Với bản `ds = ds + [i]`: mỗi lần gán lại, bao nhiêu phần tử bị chép? Cộng lại theo `i` từ 0 tới 199 bạn được dạng tổng nào ở mục 1.6?
- Câu hỏi về cam kết: tìm trong tài liệu chính thức (mục nào của `docs.python.org`?) một câu hứa về cỡ vùng nhớ của `list`. Nếu không tìm thấy, kết luận của bạn là gì về vị trí của các con số đó?

**Bài 5 — Bộ nhớ phụ tăng theo cái gì**
- Chạy bốn phép (hai hàm × hai dữ liệu) và ghi thành bảng 2×2. Cột nào đang hỏi thời gian, cột nào đang hỏi bộ nhớ — đừng trả lời lẫn.
- Vì sao `du_lieu_lap` là trường hợp dễ nhất trên đời cho hàm quét-nhãn? Trả lời bằng `k`, không bằng "vì nó lặp".
- Câu kết: hai hàm có cùng **lượng bộ nhớ lớn nhất** không có nghĩa là chúng cùng **chi phí**. Tìm đúng chỗ khác nhau trong code.

## Trung bình

**Bài 1 — Chín dòng, ba thiết bị, bốn mươi phép**
- Trước khi sửa, chạy `bao_cao(DONG)` và chép kết quả. Đó là hợp đồng: bản mới phải trả về **cùng một list, cùng thứ tự**, và bạn kiểm bằng `==` chứ không kiểm bằng mắt.
- Vòng thứ nhất của `bao_cao` đang làm việc mà `set`/`dict` làm hộ bạn; vòng thứ hai đang làm việc mà `Counter` làm hộ. Nhận ra điều đó là đã viết xong nửa hàm.
- Ý (b): `k` bị chặn ở 50 thì `n·k` là gì của `n`? Viết định nghĩa ra rồi kết luận, đừng dựa vào chữ "hai vòng for".
- Ý (c): nếu bỏ luôn yêu cầu thứ tự, thứ mà bạn mất là gì — và thứ mà bạn **không còn phải trả** là gì?

**Bài 2 — Lọc 12 sự kiện, và bộ nhớ giữ gì**
- 33 không phải số ngẫu nhiên: với mỗi sự kiện, bạn đã so sánh bao nhiêu lần khi nó **có** trong `TRUNG`, và bao nhiêu lần khi nó **không có**? Viết công thức theo `n`, `m` và số phần tử bị loại.
- Đổi `TRUNG` thành `["X-1"]` rồi so với công thức. Một công thức chỉ khớp một điểm dữ liệu thì chưa phải công thức.
- Câu "set đổi kết quả không": đổi ở chỗ nào thì **không** đổi, và đổi ở chỗ nào thì **có** đổi (gợi ý: thứ tự, và dữ liệu trùng nhau)?

**Bài 3 — Đoán hình dạng từ tỉ số doubling**
- Tính ba tỉ số cho mỗi hàm rồi mới đọc lại kết quả. Nếu hai tỉ số đầu đã bằng nhau, bạn cần gì ở tỉ số thứ ba?
- Khớp công thức: thử dạng `c·n^p` bằng cách lấy log hai vế — hoặc đơn giản hơn, đoán `p` từ tỉ số rồi giải `c` từ một điểm, và **kiểm cả bốn điểm**.
- Câu hỏi "vì sao doubling mạnh hơn": một con số tuyệt đối cho bạn những gì, và tỉ số mất đi những gì?
- Với `C`: nếu mỗi phần tử phải trả giá thêm đúng 1 đơn vị mỗi khi `n` gấp đôi, thì chi phí trên mỗi phần tử đang tăng theo cái gì?

## Khó

**Bài 1 — Hai hàm cùng "tuyến tính", hai số phận**
- Chạy với `k = 50` ở hai cỡ `n` trước đã; hai tỉ số bằng nhau (hoặc gần bằng) là một bằng chứng hình dạng — sau đó mới hỏi "nó bằng bao nhiêu lần `k`?".
- Ý (c): nhìn vào giá trị thứ hai mà mỗi hàm trả về. Hai hàm có đang giữ cùng một lượng thông tin không? Nếu có, thì khác nhau nằm ở **chi phí** hay ở **bộ nhớ**?
- Câu kết luận chọn một trong bốn phát biểu: loại **hai** phát biểu mà bạn không thể bảo vệ bằng con số mình vừa đo, và nói rõ vì sao loại.

**Bài 2 — Báo cáo "top 3 nhãn đến từ đầu" trên một stream**
- Trước khi code, viết bất biến của bạn dạng: "mọi lúc, cấu trúc phụ chứa …". Nếu câu đó không nói được bằng một dòng thì thiết kế chưa xong.
- `da_xem` đang mua gì? Kiểm tra kỹ: sau khi `sorted(dem, ...)`, thứ tự xuất hiện đầu tiên còn cần cho kết quả không — hay chỉ thứ tự từ điển mới cần?
- Ràng buộc "trả lời top 3 với chi phí không đổi theo số dòng" nghĩa là gì khi `k` lớn? Một cấu trúc nhỏ luôn được giữ sorted theo chính ràng buộc đó là hướng đi; bạn không cần thuật toán nào mới.
- Phần trung thực của bài: khi `k` không bị chặn thì không có phép màu. Nói rõ giới hạn đó còn tốt hơn là hứa `O(1)` sai chỗ.

**Bài 3 — Hàng đợi hai list**
- Viết bất biến trước: "mọi phần tử đang nằm ở `ra` đều cũ hơn mọi phần tử đang nằm ở `vao`". Hai list không được phép làm gì với điều đó?
- Khi nào bạn được phép đảo `vao`? Trả lời bằng một điều kiện, không bằng một chu kỳ thời gian.
- Với bộ đếm: ghi rõ bạn tính gì là "chép" ngay trong docstring, vì hai người đếm khác nhau sẽ ra hai bảng số khác nhau — và bài này chấm **lập luận từ con số**, không phải con số.
- Hiện tượng "kịch bản xen kẽ, bản hai list trả giá nhiều hơn" là thật. Đừng che nó: giải thích bằng số lần đảo, và nói vì sao nó **không** phá phát biểu amortized theo tổng số thao tác.
