# Bài 08 — Gợi ý hướng dẫn

> Track: Trung cấp (Intermediate) · Bài 08

Trang này **không cho lời giải sẵn**. Mỗi bài chỉ gợi mở hướng đi, câu hỏi nên tự trả lời, và cạm bẫy cần tránh để bạn **tự viết** code. Hãy tự làm trước khi đọc xuống.

## Dễ

**Bài 1 — Nhà máy giảm giá**
- Câu hỏi quyết định: hàm bên trong cần gì từ bên ngoài, và nó lấy bằng cách nào sau khi `tao_giam` đã `return`?
- `a is b` với hai hàm cùng sinh từ một nhà máy: hãy trả lời bằng chạy, đừng bằng cảm giác.
- Khi dùng làm `key`, `sorted` sẽ gọi hàm của bạn với **mấy** đối số? Đúng một — vậy chữ ký của hàm bên trong phải nhận gì?

**Bài 2 — Thứ tự in của hai hàm lồng**
- Tách làm hai cột trên giấy: "những dòng in thuộc `ngoai`" và "những dòng in thuộc `noi`". Sau đó đặt dấu hỏi: cột thứ hai chạy **khi nào**?
- Với mỗi câu `print` trong code, tự hỏi: dòng này cần ai nhích — lời gọi `ngoai(...)`, hay lời gọi `lay()`?
- Câu về `text`: nó là biến của hàm nào, và `noi` có được phép gán cho nó không?

**Bài 3 — Decorator đầu tay**
- Hai việc của wrapper theo đúng thứ tự: in, rồi **tra lại** kết quả của `f`. Hãy kiểm tra việc thứ hai có thật sự `return`.
- Trước khi bọc, hỏi: `f.__name__` là tên của ai? Sau khi bọc, in `tinh.__name__` — nó là `tinh` hay là tên wrapper?
- Câu về traceback: nếu trong hàm xảy ra lỗi, dòng traceback in tên nào, và bạn có muốn thế không?

**Bài 4 — Ba hàm, một con số**
- Trả lời câu hỏi then chốt: ba hàm `ap` có **ba** biến `ty_le`/`i`, hay **một** biến dùng chung? Dùng cách kiểm chứng nào ở mục 1.2 để phân biệt?
- Hai cách sửa ở mục 1.5 khác nhau ở "ai tạo thế giới mới": một cách dựa vào **tham số mặc định** của hàm, một cách dựa vào một **lời gọi hàm** mỗi vòng. Thử cả hai rồi so.
- Vì sao `lambda` và `def` cho kết quả giống nhau? Đọc lại câu trả lời: chúng có khác nhau ở chỗ nào trong việc **định tên** biến?

**Bài 5 — Đọc thì được, gán thì không**
- Với mỗi mẫu, tự hỏi: trong `doi`/`lay` có phép gán cho tên đó không? Chỉ một dấu `=` cũng đủ đổi số phận của cả tên đó trong hàm.
- Câu về thời điểm: (b) báo lỗi lúc nào — lúc chạy `def`, hay lúc bạn gọi hàm trả về? Hãy thiết kế một thí nghiệm in ra trước và sau lời gọi để biết chắc.
- Với (d): lỗi `nonlocal` của bạn là `SyntaxError` — nó xảy ra **trước khi** bất kỳ dòng nào chạy, nên phải đặt mẫu (d) trong một file riêng.

## Trung bình

**Bài 1 — Sổ đếm riêng cho từng hàm**
- Ba tầng của `dem_goi`: tầng nào chạy một lần cho cả module, tầng nào chạy mỗi lần gặp `@`, tầng nào chạy mỗi lần gọi hàm? State nên sống ở tầng bạn **không** muốn chia sẻ.
- Muốn người đọc lấy được sổ: hàm là object, nên gắn được thuộc tính (mục 1.4). Bạn chỉ phải chọn tên thuộc tính.
- Thí nghiệm `is`: hai dict là một hay hai? Trả lời bằng kết quả in, rồi nối với [Lỗi thường gặp](../3-loi-thuong-gap.md) số 9.
- Câu "hai hàm trùng tên": đây là lúc khóa `f.__name__` lộ điểm yếu. Đề xuất của bạn nên sửa khóa, hay sửa cách thông báo?

**Bài 2 — Ghi nhớ kết quả, và cái giá**
- Key của dict: bạn đang lấy gì từ `bx(*tl)`? `tl` có kiểu gì, và nó có nằm trong dict được không?
- Kiểm chứng "chỉ tính một lần": thêm một dòng in **trong** thân hàm chậm, đừng in trong decorator — vì sao chỗ đặt in quyết định bằng chứng?
- Trường hợp tham số là list: dict lookup làm gì trước khi so sánh giá trị? Đọc tên lỗi và nối lại Bài 08 Track 01 (set/dict key cần gì).
- Câu "100.000 tham số khác nhau": bộ nhớ của bạn tăng theo cái gì? Ai phải quyết định dừng?

**Bài 3 — Thử lại, nhưng không được nuốt**
- Đếm số lần gọi hàm gốc: dùng closure + `nonlocal` (mục 1.3), đừng dùng biến toàn cục.
- Hỏi: lần thử cuối cùng nên **trả** gì nếu vẫn hỏng? Đọc lại nguyên tắc ở [Lỗi thường gặp](../3-loi-thuong-gap.md) số 1 và Bài 03 (log rồi để lỗi đi tiếp).
- `nhat_ky` nên sống ở tầng nào để hai hàm không dùng chung? Câu trả lời giống bài 1.
- Câu "lỗi khác lớp": `except lop_loi` chỉ chặn lớp bạn liệt kê. Hãy tạo một hàm ném `ValueError` để xem decorator của bạn xử thế nào, và quyết định đó có nên là mặc định không.

## Khó

**Bài 1 — Bảng lệnh tự đăng ký**
- Trước khi viết, trả lời: `LENH` là của module hay của decorator factory? Nó nên rỗng lúc nào và đầy lúc nào?
- Decorator "đăng ký" nên **trả về** gì — object mới hay chính hàm? Một decorator không cần wrapper vẫn hợp lệ; đọc lại mục 1.6 để biết `@` đòi hỏi gì ở kết quả.
- Câu import: dùng một module thứ hai (Bài 05) để **chứng minh** điều bạn tin về lúc decorator chạy — in tên lệnh ngay trong decorator rồi import module đó.
- Câu "định nghĩa trùng tên": hãy thử thật, rồi giải thích bằng đúng một câu về việc gán tên (`f = ...`).
- Câu thứ tự: thiết kế phép thử với **một** decorator kiểm tham số + **một** decorator đăng ký, rồi gọi **hai đường** (qua `thi_hanh` và trực tiếp). Sự khác biệt nằm ở đường nào?
- Câu "tin vào `LENH`": nếu một hàm bị đăng ký rồi bị định nghĩa lại, dict còn trỏ vào phiên bản nào? Điều đó có làm thay đổi quyết định kiểm tra lại của bạn không?

**Bài 2 — Giới hạn lượt chạy bằng closure**
- State gồm những gì (ít nhất hai thứ)? Viết danh sách đó ra trước khi code; mỗi thứ phải nói được nó sống ở tầng nào.
- Chứng minh "không gọi hàm gốc": hàm đích in ra khi chạy. Đếm số dòng in, đừng nhìn giá trị trả về.
- Kiểm chứng tính độc lập bằng **hai** thể hiện decorator và bằng **một** thể hiện dùng chung — dự đoán trước rồi chạy, và giải thích bằng mục 1.2 (mỗi lời gọi factory là một thế giới).
- Câu "lặng lẽ trả kết quả cũ": hãy viết một câu mô tả tình huống mà người đọc log sẽ **tin sai**. Đó là phần được chấm, không phải câu "nên có comment".
- Câu chọn lớp lỗi: tra cây thừa kế như Bài 03 đã làm (mục 1.2 Bài 03), rồi hỏi "người gọi của lỗi này có làm được gì khác không?" — câu trả lời quyết định lớp cha.
- Câu "không thể hoạt động đúng": tìm một hàm mà việc **không gọi nó** thay đổi thế giới (ghi file, gửi email) hoặc khiến bạn phải nhớ một tham số rất to.

**Bài 3 — Mổ xẻ một module decorator**
- Mỗi vòng chỉ sửa **một** chỗ, và giữ lại output của vòng trước để so.
- Trước khi sửa, trả lời ba câu hỏi chẩn đoán: (1) `ap` và `ty_le` — có bao nhiêu `ty_le` tồn tại trên đời?; (2) `bx` của `ghi_ten` có **trả** gì không, và `print` in ra cái gì khi một hàm không trả?; (3) object được gắn vào tên `tinh_a` là hàm nào, và `__name__` của nó là gì?
- Để thấy rõ lỗi thứ nhất, in `ty_le` **bên trong** thân `ap` — nhưng lưu ý nó in ra mấy lần và vì sao.
- Câu "chỉ kiểm tra dòng thứ hai": hãy chạy từng bản sửa (một chỗ, rồi hai chỗ) và so với mục tiêu hai dòng. Lỗi nào chỉ lộ ra ở **dòng đầu tiên**?
- Câu liên hệ: với mỗi chỗ hỏng, chép một câu mô tả nguyên lý; rồi mở [Lỗi thường gặp](../3-loi-thuong-gap.md) và ghi số mục trùng. Nếu bạn thấy hai chỗ hỏng cùng một nguyên lý, đó là một dấu hiệu tốt về cách bạn đã hiểu bài.
