# Bài 04 — Gợi ý hướng dẫn

> Track: Nâng cao (Advanced) · Bài 04

Trang này **không cho lời giải sẵn**. Mỗi bài chỉ gợi mở hướng đi, câu hỏi nên tự trả lời, và cạm bẫy cần tránh để bạn **tự viết** code. Hãy tự làm trước khi đọc xuống.

## Dễ

**Bài 1 — Một đầu hay hai đầu**
- Đọc từng dòng như đọc hợp đồng: thao tác này chạm **đầu nào** của cấu trúc? Stack và queue khác nhau chỉ ở câu đó.
- `pop()` và `pop(0)` chỉ khác một tham số. Hãy tìm phép tính đã sinh ra con số ở mục 1.3, thay vì nhớ nó.
- Câu "deque có phải list tốt hơn không": tự tìm **một** câu hỏi mà list trả lời nhanh hơn, rồi đọc lại câu tài liệu được trích ở mục 1.3 để kiểm cảm giác của bạn.

**Bài 2 — Đứt xích**
- Vẽ ba ô và hai mũi tên ra giấy **trước** khi chạy. Thao tác bạn sắp làm đổi mũi tên nào?
- Node 3 không biến mất khỏi bộ nhớ. Thứ biến mất là gì?
- Nếu class còn giữ `so_luong`, sau thao tác đó thì `len()` và `duyet()` là **hai nguồn sự thật** đang cãi nhau — cái nào nói sai, và vì sao không ai báo?
- Ý mở rộng: mũi tên đi ngược thì `while current is not None` kết luận được gì?

**Bài 3 — Python gọi cái nào trước**
- Mỗi phép của Python có một "cửa" riêng: `in`, `len()`, `if obj:`, `for`. Cửa nào dẫn tới dunder nào?
- Đoạn in ra chính là bằng chứng — hãy đọc nó theo thứ tự thay vì đoán lại đáp án.
- Khi bạn xóa `__contains__`, `in` không báo lỗi gì cả. Dựa vào **số dòng** được in ra để trả lời câu "nó đi bao xa".

**Bài 4 — Đếm lá, và base case nói dối**
- `if not cay` đúng trong trường hợp nào, và còn trường hợp nào nữa mà nó không phân biệt được?
- Chạy `dem_la({})`. Con số đó là **hệ quả của dòng nào** trong hàm của bạn?
- Trước khi sửa code, chốt nghĩa bằng docstring: "lá là …". Không có định nghĩa thì không có đáp án sai.
- Câu về thư mục rỗng: bạn đang sửa **hàm** hay đang sửa **nghĩa**?

**Bài 5 — Ba khóa, bốn bucket**
- Dựng bảng bằng tay: độ dài từng khóa, `% 4`, bucket nào nhận ai. Code chỉ để kiểm.
- "Phải so sánh mấy lần" — nhớ đếm cả lần so với chính nó.
- Hai hàm băm có cùng số bucket nhưng khác chi phí. Nhìn **phân bố**, không nhìn tổng.

## Trung bình

**Bài 1 — Hàng đợi phải duyệt lại được**
- Bài 07 (Track 02) đã chia thế giới thành hai loại: container và iterator. `__iter__` của mỗi loại **trả về** cái gì?
- Bất biến bạn chọn nên được kiểm **sau từng thao tác**, không phải sau cùng — một chuỗi 20 thao tác trộn là đủ để bắt lỗi khó.
- Với hành vi khi hàng đợi rỗng: `deque` đã làm gì (mục 1.3), và `None` trả về sẽ gây ra loại bug nào mà exception không gây ra? Bài 03 có một bài học rất gần chuyện này.

**Bài 2 — Cây tìm kiếm**
- Kết quả duyệt trung tiện cho bạn một phép kiểm mạnh hơn "nhìn có vẻ đúng": nó so với cái gì?
- `log2 16 = 4` đứng ở đâu giữa hai con số **6** và **16** mà bạn vừa đo? Câu trả lời đúng nên nói về **trường hợp nào**, và dữ liệu của bạn có thuộc trường hợp đó không?
- Vì sao tìm một giá trị **không có** vẫn phải đi hết đường? Tại bước cuối, thông tin nào bạn còn, và thông tin nào không bao giờ có?
- Khi so với `bisect`, tách bạch hai câu hỏi: "tra nhanh hơn" và "chịu được ghi". Mỗi ứng viên thắng ở một câu.

**Bài 3 — Đồ thị bạn**
- "Đủ hai chiều" phải viết được thành một điều kiện kiểm bằng một dòng. Hãy viết điều kiện đó **trước**, rồi chạy nó trên mọi cạnh trong `CANH`.
- `toi_duoc` cần hai vật: một hàng đợi và một thứ nữa. Thiếu thứ hai thì vòng `while` kết thúc khi nào?
- Đếm chi phí bằng hai câu hỏi: mỗi **đỉnh** được đưa vào hàng đợi tối đa mấy lần, mỗi **cạnh** được xét tối đa mấy lần?
- `da_ghe` là set hay list — câu `ke in da_ghe` nằm ở vị trí nào trong cấu trúc lặp lồng?

## Khó

**Bài 1 — Stack có min**
- Bất biến phải nói được cho **mọi thời điểm**, không chỉ cho lúc bạn tiện test.
- Bản một biến: hãy thử với đúng ba số và hai lần `lay()`. Thứ mất đi là thứ gì, và vì sao không lấy lại được từ stack chính?
- Hai bản (stack song song / stack một danh sách cặp) đều `O(1)`. Khác nhau nằm ở **ai phải nhớ gì** tại thời điểm `lay()`, và ở số object được tạo.
- Ý mở rộng: min và max có tính chất "nhìn đỉnh là đủ"; trung bình thì không. Vì sao? Chính sự khác nhau đó quyết định thao tác nào phải trả `O(n)`.

**Bài 2 — Bảng băm biết xóa**
- Viết ra điều `dat` **hứa** bằng một câu, rồi chạy từng bản và hỏi: bản nào giữ lời hứa, bản nào phá, và phá ở nhánh nào?
- Vì sao `lay("ab")` vẫn đúng trong bản đánh dấu? Câu trả lời nằm ở thứ Python phải làm **trước khi** so sánh `==`.
- Khi tra một khóa **không có**, bản đánh dấu trả lời sau bao nhiêu bước — và "bao nhiêu" đó tăng theo cái gì nếu người dùng xóa rồi thêm cùng một khóa cả nghìn lần?
- Quy tắc tái thiết: nên kích hoạt theo số mồ hay theo tổng độ dài chuỗi? Dùng cách lập luận mà Bài 01 đã dùng cho `append` để bảo vệ con số của bạn, và nói rõ **từng** thao tác đắt hay **chia đều** đắt.
- Ý về hàm băm theo độ dài: đừng tính bảng mới; đọc lại **cột cuối** của bảng ở mục 1.7 và chỉ ra dòng nào trong bảng đó là hình ảnh của tình huống này.

**Bài 3 — Một cấu trúc hai câu hỏi**
- Sau một phép chèn tại chỉ số `i`, hãy hỏi: hạng của **những ai** còn đúng trong dict của bạn? Đếm bằng một dòng, đừng đếm bằng cảm giác.
- Đừng chỉ nhìn phép tìm. `insort` làm gì **sau khi** đã biết chỉ số, và tài liệu `bisect` (trích ở Bài 03) đã nói thẳng điều đó chưa?
- `n(n−1)/2` là con số của Bài 04 ở mục 1.3 với `pop(0)`. Ở đây số nhỏ hơn một nửa — vì vị trí chèn trung bình nằm ở đâu trong cột?
- Hòa điểm: quy tắc bạn chọn phụ thuộc **thứ tự nào** — thứ tự dữ liệu đi vào, hay thứ tự sau khi sắp? Kiểm bằng cách đổi thứ tự input và chạy lại; Bài 03 mục 1.7 cho bạn ngôn ngữ để gọi tên hiện tượng.
- Phần cập nhật điểm: đếm **số thao tác** trên cột đã sắp mà một lần `ghi` buộc bạn làm, rồi suy ra chi phí.
- Bảng bốn cột (`ghi`, `hang_cua`, `top_k`, bộ nhớ phụ) là phần chấm cao nhất. Viết bảng trước khi viết code; nếu làm ngược lại, code sẽ quyết định hộ bạn kết luận.
