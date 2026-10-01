# Bài 05 — Gợi ý hướng dẫn

> Track: Trung cấp (Intermediate) · Bài 05

Trang này **không cho lời giải sẵn**. Mỗi bài chỉ gợi mở hướng đi, câu hỏi nên tự trả lời, và cạm bẫy cần tránh để bạn **tự viết** code. Hãy tự làm trước khi đọc xuống.

## Dễ

**Bài 1 — Ba kiểu gọi một hàm**
- Sau mỗi kiểu import, tự liệt kê: tên nào vừa xuất hiện trong phạm vi file này? Lời gọi hàm vì thế có dấu chấm hay không?
- `__name__` của một module được import là gì so với tên file (bỏ phần mở rộng)? Xem lại mục 1.2.
- `import ... as` thay đổi điều gì trong module, và thay đổi điều gì ở phía bạn?
- Câu hỏi về `*`: một người đọc file của bạn tuần sau sẽ mất thông tin gì?

**Bài 2 — Đoán thứ tự in**
- Vẽ quan hệ import trước khi đoán: `app.py` chạm file nào đầu tiên, file đó lại chạm file nào?
- Mỗi dòng `nap ...` chỉ in **một** lần trong cả lượt chạy. Chi tiết nào trong mục 1.2 giải thích chuyện đó?
- Câu hỏi phụ về dòng in cuối cùng: nó đến từ một lệnh `import` hay từ một lời gọi hàm?
- Muốn `menu.py` im lặng khi bị import: bạn phải dời dòng `print` ra khỏi vùng nào của file? Nói rõ cách đó khác "xóa dòng print" ở điểm nào.

**Bài 3 — Module của bạn hay module chuẩn**
- Triệu chứng là `AttributeError`, **không phải** `ModuleNotFoundError`. Điều đó nói gì về việc Python đã tìm thấy *một* file nào đó?
- Trong cây file có gì khiến bạn nghi ngay từ đầu?
- Bạn cần một dòng cho biết Python **thực sự** nạp file nào: thuộc tính nào của module (mục 1.2) trả lời được?
- Sau khi đổi tên, còn thứ gì trên đĩa có thể làm lần chạy kế tiếp dùng lại code cũ?

**Bài 4 — Sắp xếp quy trình môi trường**
- Lệnh nào *sinh ra* `.venv`, lệnh nào làm cho `pip` và `python` trỏ vào `.venv`? Thứ tự của hai việc đó đổi được không?
- Một dòng trong sáu dòng không phải lệnh thật — đối chiếu với bảng lệnh kích hoạt ở mục 1.8 (chú ý phần mở rộng file).
- Dòng nào tạo `requirements.txt`, và dòng nào **dùng** nó? Hai việc đó có giống nhau không?
- Câu hỏi cuối: `requirements.txt` là quy ước của công cụ nào — Python hay `pip`? (mục 1.8 có nói rõ)

**Bài 5 — Hai module đòi nhau**
- Chạy **từng chiều một**, mỗi chiều một lần `python -c` riêng. Đừng nhập hai lệnh trong cùng một process.
- Với mỗi thông báo lỗi, chỉ ra hai thứ: module nào "đang nạp dở", và tên nào bị đòi. Với mỗi chiều, tự hỏi: file nào bắt đầu chạy trước, và tại thời điểm bị đòi thì tên đó đã được định nghĩa chưa?
- Sau khi sửa `bao_cao.py`, chạy lại **cả hai chiều** rồi mới kết luận. Một bên đổi thì đủ chưa?
- Câu hỏi file thứ ba: phần nào mà **cả hai** module cùng cần, nên không thuộc về riêng ai?

## Trung bình

**Bài 1 — Chia một file thành ba module**
- Bước 0: chạy bản gốc và chép output ra giấy. Đây là thước đo duy nhất để biết bạn chia xong có làm hỏng gì không.
- Ba câu hỏi để cắt file: cái gì *là dữ liệu*? cái gì *tính ra giá trị*? cái gì *in ra*? Mỗi câu trả lời là một ứng viên module.
- Ai cần ai: `hien_thi` cần kết quả của `tinh`, vậy `tinh` có cần `hien_thi` không? Điều đó quyết định chiều import.
- Vì sao entry nên chạy bằng `-m`? Mục nào của bài đã so sánh hai cách chạy?
- Kiểm chứng phần ghi chú: đặt một lệnh `import thu_vien.hien_thi` ở file khác và xem file nào được chạy trước module bạn gọi.

**Bài 2 — Mặt tiền của package**
- Người dùng viết `from thu_vien import sach_chua_doc`. Vậy tên đó phải có **trong namespace của package** — nghĩa là ai phải import ai?
- Viết dòng đó theo mẫu nào ở mục 1.6? Nó chạy lúc nào và do ai kích hoạt?
- Câu hỏi `thu_vien.tinh...`: chạy thật rồi hãy trả lời. Nếu được, submodule đó được gắn vào package từ thời điểm nào?
- Tình huống gây hại: tưởng tượng `import thu_vien.tinh` là lệnh **đầu tiên** trong một process. Viết ra thứ tự từng file được chạy, rồi so với thông báo lỗi (đọc kỹ tên module "đang nạp dở").
- Ghi chú: mặt tiền đổi sự thuận tiện lấy cái gì — hãy nghĩ tới chuyện có 20 hàm và một người cần tìm hàm nằm ở file nào.

**Bài 3 — Thứ tự nạp module**
- Chốt một nguyên tắc để đoán: `import` chạy file **đúng tại vị trí dòng import**, và `-m` có một file được chạy **trước cả dòng đầu tiên** của module chính — file nào?
- Viết dãy dự đoán ra giấy, chạy, rồi so. Nếu khác, đừng sửa dãy dự đoán: hãy chỉ ra **giả thuyết nào** của bạn đã sai.
- Khi dời `import nhap_kho.kho` lên đầu `chay.py`: thứ tự đổi vì lý do trùng với lý do của `__init__.py`, hay vì lý do khác?
- Câu ghi chú: các dòng `print` đó nên nằm trong cấu trúc nào đã học ở mục 1.5?

## Khó

**Bài 1 — Thiết kế cấu trúc cho app ghi chú**
- Bắt đầu bằng câu hỏi tách lớp: "nếu xóa hết `print`, phần nào vẫn chạy và vẫn trả kết quả?" — đó là ứng viên cho phần nghiệp vụ.
- Ràng buộc một chiều nên được **kiểm chứng bằng hành động**: import module tính toán trong một file trắng, xem có gì in ra không. Không in gì là một dấu hiệu tốt.
- Với hai chỗ "cố ý không tách": hãy chọn chỗ mà tách ra chỉ tạo thêm một file vài dòng. Rồi mô tả *dấu hiệu* nào (thêm chức năng gì, thêm bao nhiêu dòng) sẽ khiến bạn đổi ý.
- Câu về lệnh `xoa`: hình dung thay đổi nhỏ nhất có thể. File nào buộc phải đổi, file nào **không** chạm tới — và cấu trúc nào khiến danh sách đó ngắn?
- Câu về test: bạn chưa học công cụ test, nên hãy trả lời bằng so sánh hai cách làm việc: "gọi hàm rồi so kết quả" với "chạy cả chương trình rồi đọc màn hình". Cách nào cho phép thử một trường hợp xấu mà không phải gõ ba lệnh?

**Bài 2 — Bốn cách chạy, bốn số phận**
- Với **mỗi** dòng A–D, trả lời hai câu **tách biệt**: `sys.path[0]` là gì ở lần chạy đó, và thư mục hiện hành của terminal là gì. Đừng dùng chung một lời giải thích.
- Phép thử rẻ: thêm `print(sys.path[0])` vào đầu `app.py` (chỉ để chẩn đoán, rồi xóa). Còn thư mục hiện hành thì nhìn ngay ở dấu nhắc terminal của bạn.
- Trường hợp B là chỗ nên đào sâu: một lệnh mà phần import **thành công** nhưng phần đọc file **thất bại**. Hai việc đó đang dùng hai "mốc" khác nhau — chỉ mặt chúng trong câu trả lời.
- Câu "hai cách": một cách nằm ở **thói quen chạy** (quy ước với người dùng), một cách nằm ở **dữ liệu đưa vào lúc chạy**. Bài này không cần API mới; nếu bạn thấy cần chép một đường dẫn tuyệt đối vào code, hãy dừng và nghĩ lại.
- Ghi chú: vì sao `sys.path[0]` là công cụ chẩn đoán nhanh hơn việc đọc lại cả cây thư mục?

**Bài 3 — Mổ xẻ một project không chịu chạy**
- Làm theo vòng: chạy → đọc **dòng đầu tiên** của traceback (nó kể tên file nào?) → ghi nghi ngờ của bạn → thử một sửa đổi nhỏ → chạy lại. Kết quả của vòng sau có thể lộ một lỗi khác mà vòng trước chưa nhìn thấy.
- Trước khi sửa bất kỳ dòng import nào, trả lời: "lệnh `python -m quan_ly.chay` đặt gì lên đầu `sys.path`, và `python quan_ly/chay.py` thì đặt gì?" Hai lỗi bạn sẽ gặp đều quay về câu trả lời này.
- Với mỗi file trong cây, tự hỏi: khi chạy lệnh này, Python có thể thấy file đó **bằng tên gì**? Có tên nào nên thuộc về Python nhưng đang thuộc về project này không?
- Câu "chạy được nhưng chưa đúng ý": đếm số dòng in ra và so với yêu cầu hai dòng. Chênh lệch đó đến từ vùng nào của file?
- Câu hỏi về quy ước đặt tên: một giải pháp có thể nằm ở **tên package**, không phải ở nội dung code; nói rõ đánh đổi khi đổi tên.
- Phần ghi lại từng vòng được chấm, không phải số lần thử sai.
