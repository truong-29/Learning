# Bài 07 — Gợi ý hướng dẫn

> Track: Trung cấp (Intermediate) · Bài 07

Trang này **không cho lời giải sẵn**. Mỗi bài chỉ gợi mở hướng đi, câu hỏi nên tự trả lời, và cạm bẫy cần tránh để bạn **tự viết** code. Hãy tự làm trước khi đọc xuống.

## Dễ

**Bài 1 — Máy mới hay máy cũ?**
- Tự hỏi với từng biểu thức: object bên trong `iter(...)` là **container** hay **iterator**?
- `is` so sánh cái gì — giá trị hay identity? (Bài 04 đã tách hai khái niệm này.)
- Hai dòng nào trong năm dòng chứng minh "iterator trả lại chính nó"?
- Câu hỏi phụ: `list(may)` đã làm gì với `may` mà `list(ds)` không làm được với `ds`?

**Bài 2 — Tự viết `for`**
- `for` ẩn ba việc (mục 1.1). Bạn đang phải viết lại cả ba — việc thứ ba nằm ở cấu trúc nào của Bài 11/03?
- Khi bỏ `try/except`, lỗi bay ra là gì, và nó nói với bạn điều gì về cách `for` kết thúc?
- In bốn dòng mà không có `try/except`: `next` có dạng nào nhận **hai** tham số? (mục 1.3)

**Bài 3 — Hàm đi ngược**
- Phần tử cuối của list có chỉ số là gì? Chỉ số đầu là gì? Bước của `range` đi ngược thì ra sao?
- Trước khi code, trả lời: hàm của bạn `return` hay `yield`? Hai lựa chọn đó cho `type(...)` khác nhau — kiểm chứng bằng cách in `type(ket_qua_goi_ham)`.
- Câu "hai lần gọi": object tạo ra **lúc nào**? Một dòng `return` hay `yield` quyết định chuyện đó.

**Bài 4 — Thứ tự in của generator**
- Vẽ hai cột: "code của bạn chạy" và "code của generator chạy". Kẻ một dòng thẳng đứng ngay tại vị trí `yield` đầu tiên và tự hỏi gì nằm bên trái, gì nằm bên phải.
- Mẹo chẩn đoán: generator chỉ nhích khi có người **gọi** `next`/`for`/`list`. Với mỗi dòng in, hỏi "dòng này cần ai nhích?"
- Câu về dòng `C`: nó nằm **sau** `yield` cuối, vậy cần mấy lần nhích để tới đó?
- Sau khi chạy, nếu kết quả khác dự đoán: đừng sửa dự đoán — sửa **cái giả định** về thời điểm thân hàm chạy.

**Bài 5 — Cái gì được, cái gì không**
- Mỗi dòng: object đang là **generator** hay **list**? Hai thứ đó có cùng bộ kỹ năng không?
- Ba dòng cuối của bài là ba cách "lấy dữ liệu ra khỏi" generator — cái nào làm cạn, cái nào không?
- Câu thay thế `len`: thay vì hỏi "có bao nhiêu", hãy đếm **trong khi** lấy. Công cụ nào của Bài 07 Track 01 làm được?
- Câu thay thế chỉ số: `for` + `enumerate` + một lệnh dừng sớm (Bài 05 Track 01) mô phỏng được `bam[0]` không?

## Trung bình

**Bài 1 — Hai chiếc máy đếm**
- Hai class chỉ khác nhau ở **một** method. Hãy viết xong cả hai rồi đặt cạnh nhau và đọc phần khác biệt đó.
- `sum(d)` và `for x in d` cùng dùng giao thức nào? Vậy sau khi `sum` chạy, trạng thái của object ở class thứ nhất là gì?
- Câu "nói gì với người dùng": bạn đang mô tả **hạn dùng** hay đang sửa code? Hai hướng đó dẫn tới hai tài liệu khác nhau — thử viết cả hai rồi chọn.
- Nếu cần "duyệt lại được", thứ phải đổi là cách `__iter__` **trả về** gì.

**Bài 2 — Ba tầng, một lượt, không sửa dữ liệu gốc**
- Mỗi tầng chỉ nên làm **một** việc, và nhận đầu vào là "một chuỗi bản ghi". Hãy viết chữ ký của ba hàm trước khi viết thân.
- Tầng đổi kiểu: ô hỏng đi đâu? Hai lựa chọn (nhảy qua / nhả kèm thông báo) khác nhau ở chỗ người gọi có biết gì không — chọn một và giữ nguyên quyết định đó ở cả bài.
- Tầng "thêm trường": đừng gán vào dict đang có. Bài 02 (Track 01) và Bài 02 (Track 02) mỗi nơi đã cho bạn một bài học về "trả về mới" so với "sửa tại chỗ" — tra lại trước khi code.
- Bằng chứng laziness: nguồn in ra khi sinh phần tử. Bạn cần **mấy** lần in trước khi dòng kết quả đầu tiên xuất hiện?
- Câu "gọi pipeline hai lần": một generator đã cạn thì sao? Trả lời bằng cách tạo ra nó ở đâu — lúc gọi hàm hay lúc dựng pipeline?

**Bài 3 — Cắt theo lô, và cái giá của nó**
- Hai hiện tượng cần tách bạch: `read(4)` lấy 4 **cái gì**, và file trên đĩa nặng bao nhiêu **byte**? Bài 06 đã cho bạn công cụ đo.
- Ghép lô thành dòng: bạn giữ gì giữa hai lô, và bạn biết "dòng kết thúc" bằng dấu hiệu nào?
- Trường hợp `kich_co_lo` bằng 1: còn gì trong lô mà không còn ở các lô khác?
- Câu hỏi bộ nhớ: dữ liệu bạn giữ giữa hai lô phụ thuộc vào `kich_co_lo`, hay phụ thuộc vào **dòng dài nhất** trong file? Tìm một file làm lộ ra điều đó.

## Khó

**Bài 1 — Tự viết `noi` và `chat`**
- Câu hỏi loại trừ: những cách viết nào sẽ dựng list trung gian mà bạn không được phép dùng?
- `noi` cần mấy vòng lặp lồng, và khi một nguồn cạn thì chuyện gì xảy ra với nguồn kế tiếp?
- `chat`: công cụ nào của Bài 05 (Track 01) dừng một vòng lặp **ngay**, và điều kiện dừng của bạn nên kiểm tra **trước** hay **sau** khi lấy phần tử? Hai lựa chọn khác nhau ở đúng một triệu chứng — hãy thiết kế phép thử để phân biệt chúng.
- Câu "nguồn ở trạng thái nào khi `chat` dừng": generator đang làm gì tại thời điểm đó? Dùng `a`, `b` có in ấn để trả lời bằng quan sát, không phải bằng suy luận.
- Câu so với `list(a) + list(b)`: khác nhau nằm ở **thời điểm** mỗi phần tử ra đời. Hãy tạo một nguồn in ra để thấy cả hai cách in những dòng nào.

**Bài 2 — Nén chạy-dài trên một stream**
- Liệt kê **trạng thái** bạn buộc phải giữ giữa hai lần `yield`. Danh sách đó chính là thiết kế của bạn; nếu nó dài hơn hai mục thì ràng buộc bộ nhớ đã bị vi phạm.
- Bạn biết một dải kết thúc vào lúc nào? Tại lúc đó bạn đã "nhìn" thấy mấy phần tử của dải kế tiếp, và phần tử đó sẽ đi đâu trong lần `yield` kế?
- Có một dải **không bao giờ** được kích hoạt bởi quy tắc "thấy giá trị khác" — dải nào, và vì sao? Đây là chỗ dễ sai nhất của bài, hãy thử riêng nó bằng một nguồn có đúng một phần tử.
- Ràng buộc "chỉ nhìn trước một": dùng nguồn in ấn (như bài 1) và đếm số lần in. Phép thử nào chứng minh bạn không lấy quá?
- Tiền đề "đã sắp nhóm": nếu nó sai thì kết quả vẫn **chạy** nhưng vô nghĩa. Trong ba chỗ (người gọi / `nen` / hàm kiểm tra riêng), chỗ nào nên mang trách nhiệm, và bạn sẽ biết rằng mình chọn sai bằng triệu chứng nào?
- Câu `list(nen(nen(...)))`: chạy trước khi trả lời, và đọc **kiểu** của mỗi phần tử mà tầng ngoài nhận được.

**Bài 3 — Mổ xẻ một pipeline điểm**
- Trước khi sửa, trả lời một câu quyết định mọi thứ: trong `loc_theo_mon`, thân hàm chạy **lúc gọi** hay **lúc có người lấy**? Dựa vào đâu bạn biết chắc (đừng dựa vào tên hàm)?
- Triệu chứng đầu tiên của bạn là `TypeError` nói về "chuỗi". Hãy truy ngược: `list()` đã được đưa object kiểu gì, và `list()` của một dict trả ra cái gì? (Bài 08 Track 01 đã dùng tính chất này.)
- Mỗi vòng chỉ sửa **một** chỗ, rồi chạy. Nếu một vòng bạn sửa hai chỗ, bạn sẽ không biết lỗi nào đã chết.
- `ZeroDivisionError` xuất hiện sau khi pipeline chạy được: đó là dấu hiệu hai tầng đang **dùng chung một lượt đọc**. Câu hỏi để chọn chỗ sửa: "thiếu dữ liệu" là lỗi của người dùng, của hàm tính, hay của thiết kế pipeline?
- Câu "thêm một dòng vào `DIEM`": chọn một thay đổi để bộ đếm và danh sách **không** cùng nói về một tập dữ liệu — bạn sẽ thấy triệu chứng gì?
