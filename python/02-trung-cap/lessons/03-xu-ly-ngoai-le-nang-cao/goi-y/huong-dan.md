# Bài 03 — Gợi ý hướng dẫn

> Track: Trung cấp (Intermediate) · Bài 03

Trang này **không cho lời giải sẵn** và **không liệt kê hộ danh sách lỗi mà đề bài yêu cầu bạn tự tìm**. Gợi ý chỉ đặt câu hỏi, chỉ mục cần đọc lại, và gợi ý dữ liệu nên quan sát. Hãy tự làm rồi mới đọc.

## Dễ

**Bài 1 — Ba cách đọc một object lỗi**
- Ba dòng lỗi thuộc ba lớp khác nhau bạn đã gặp ở Bài 11 Track 01. Hãy tự nối mỗi dòng với đúng một lớp trước khi viết `except`.
- Câu hỏi để tự kiểm chứng: `e.args` là kiểu gì khi lỗi chỉ có một thông báo? Độ dài tuple đó là bao nhiêu ở mỗi case?
- Với riêng lỗi "không tìm thấy key", hãy in `str(e)` và `e.args[0]` cạnh nhau rồi hỏi: ký tự nào xuất hiện ở cái này mà không xuất hiện ở cái kia, và vì sao? Kết luận "giống nhau" chỉ đúng nếu bạn tự kiểm tra đủ ba dòng.

**Bài 2 — Đoán cây thừa kế**
- Đừng học thuộc cả cây. Hãy suy từ **ý nghĩa tên**: lỗi nào thuộc họ "không tìm thấy", lỗi nào thuộc họ "phép toán", lỗi nào thuộc họ "hệ thống file"?
- Trong sáu biểu thức có một cặp là **đảo ngược** của nhau. Tìm cặp đó rồi trả lời: `issubclass(A, B)` hỏi điều gì, và nó liên quan thế nào tới việc `except B:` có bắt được A không?
- Kiểm chứng bằng cách in đủ sáu kết quả trong một lần chạy — kể cả những cái bạn đoán đúng.

**Bài 3 — Thứ tự `except`**
- a) Trước khi trả lời, hãy tự hỏi: hai lớp lỗi trong đề có quan hệ cha–con không? Nếu có, Python dừng ở nhánh nào khi cả hai đều khớp được?
- b) Ràng buộc của câu này là **không đổi nội dung**. Vậy thứ gì còn có thể đổi?
- c) Muốn một nhánh duy nhất phủ cả hai, bạn phải chọn lớp ở vị trí nào trong quan hệ cha–con? Và đánh đổi là gì — hãy kể ra hai tình huống thực tế mà lớp đó gom chung?

**Bài 4 — Exception của riêng bạn**
- Câu hỏi về thân class: docstring có được tính là một statement không? Điều đó quyết định bạn có cần viết gì thêm không.
- Khi `raise`, phần bạn đặt trong ngoặc sẽ xuất hiện lại ở đâu trên object lỗi? Ai là nơi nên ghép thông báo — chỗ ném hay chỗ bắt?
- Điểm tự kiểm tra: cố tình để hàm ném một lỗi **khác loại** rồi xem chương trình hành xử thế nào. Kết quả nào chứng tỏ bạn đã bắt đúng phạm vi, kết quả nào chứng tỏ bạn đang che lỗi?

**Bài 5 — Giữ nguyên nhân bằng `from`**
- a) Chạy mà không có `from`, rồi đọc **kỹ** dòng chữ Python in giữa hai khối lỗi. Câu đó khẳng định quan hệ nhân quả, hay chỉ mô tả hai sự kiện nối tiếp nhau? Chép lại đúng nguyên văn.
- b) Để có quan hệ nhân quả tường minh, hai thứ cần xuất hiện: đối tượng lỗi gốc phải được **giữ lại**, và lời `raise` mới phải **nói rõ** nó bắt nguồn từ đâu. Thiếu một trong hai thì `__cause__` không có giá trị như mong đợi.
- c) Làm lại với `from None` rồi in `__cause__`. So với câu (a): lần này traceback còn cho bạn thấy lỗi gốc không, và khi nào việc đó là chủ ý tốt?

## Trung bình

**Bài 1 — File thiếu khác nội dung hỏng**
- Câu hỏi thiết kế: hai việc trong hàm này có thể hỏng vì những nguyên nhân **khác nhau** không? Nếu có, chúng có nên chia sẻ một khối `try` không?
- Với key không có: dữ liệu của bạn là dict, nhưng người dùng đang nghĩ về "file". Bảng ở mục 1.4 gợi lớp lỗi nào cho tình huống này, và bạn có quyền **chủ động** ném nó không?
- Với nội dung hỏng: `int()` tự ném gì? Bạn muốn người gọi nhận lỗi kỹ thuật đó hay lỗi nghiệp vụ của mình?
- Câu hỏi `except Exception`: nó đứng ở đâu trong quan hệ cha–con với hai nhánh kia, và nếu nó đứng trên thì hai nhánh dưới còn cơ hội nào không?

**Bài 2 — Báo cáo mọi lỗi của một bản ghi**
- Hãy trả lời ba câu trước khi viết: bạn lặp trên **danh sách trường bắt buộc** hay trên **dict bản ghi**? Vì sao một trong hai lựa chọn đó mới bắt được trường chưa từng tồn tại? Và làm sao kiểm tra "thiếu hoặc để trống" mà không gây lỗi khi tra key?
- Điều kiện giữ lại một thông báo nên diễn đạt nghiệp vụ ("không có dữ liệu"), không phải cơ chế truy cập.
- Đề bài nói hàm **không** ném lỗi. Vậy mọi đường đi của nó kết thúc bằng gì?
- Phần `nap_hoa_don`: khi nào thì ném, và thông báo gộp nên được dựng từ danh sách bằng công cụ nào đã học ở Bài 09 Track 01?
- Câu hỏi ghi chú: đừng trả lời chung chung. Hãy tưởng tượng người dùng sửa xong một lỗi và submit — điều gì xảy ra với hai cách thiết kế?

**Bài 3 — `finally` và `return`**
- Đừng đoán theo cảm tính; hãy trả lời ba câu hỏi định hướng:
  - `finally` chạy **trước** hay **sau** khi biểu thức của `return` được tính? Và "giá trị nào được trả về" là quyết định ở dòng nào?
  - Ở `demo(True)`, dòng `return` nào đã được chọn trước khi `finally` chạy?
  - Ở `demo_dung_tinh()`, có **hai** lệnh `return` cùng hướng tới người gọi. Theo bạn cái nào có quyền lực cuối cùng, và điều đó xảy ra với cái kia?
- Sau khi chạy, hãy ghi lại câu trả lời cho: "nếu `finally` vừa dọn dẹp vừa trả kết quả, người đọc hàm sẽ bị đánh lừa ở điểm nào?"

## Khó

**Bài 1 — Thiết kế cây lỗi cho module**
- Bắt đầu từ hai câu hỏi, không phải từ code: ba họ sự cố này có điểm chung nào để đặt dưới **một** lớp gốc? Chúng khác nhau ở **bước nào** của quá trình xử lý dòng?
- Với ràng buộc khoảng 1..100: hãy tự quyết định xem "sai kiểu" và "sai khoảng" là một hay hai nhánh, rồi viết một câu bảo vệ quyết định đó. Không có đáp án bắt buộc.
- Thông báo lỗi tốt trả lời được câu hỏi nào của người dùng? Liệt kê dữ liệu mà mỗi loại lỗi nên mang.
- Câu hỏi về lớp mới: cơ chế khiến caller bắt lớp gốc cũng nhận lớp mới chính là cơ chế bạn đã học ở mục 1.2. Hãy dùng đúng cơ chế đó để giải thích, rồi tự tìm một tình huống mà sự "tự động" này làm bạn **mất** thông tin.

**Bài 2 — Ghi log rồi để lỗi đi tiếp**
- Câu hỏi trung tâm: sau khi log, làm sao để lỗi **vẫn đi lên** mà không bị coi là đã xử lý? Có ba cách viết `raise` khác nhau — hãy thử cả ba và quan sát.
- Với mỗi biến thể, trả lời: traceback còn giữ được **dòng xảy ra lỗi gốc** không? Loại lỗi ở tầng trên cùng là gì? Người gọi ở trên bắt được lớp nào?
- `raise` một mình, `raise e`, và `raise ... from e` khác nhau ở **đối tượng được ném** và ở **mối quan hệ nhân quả được ghi lại**. Hãy tự lập bảng so sánh ba cột đó từ kết quả chạy thật.
- Câu hỏi về biến thể đầu tiên: khi tầng trên bắt một lớp quá rộng, điều gì xảy ra với việc "lỗi đã được thông báo chưa"? So với việc để lỗi đi thẳng lên thì bạn còn lại gì trong traceback?

**Bài 3 — Mổ xẻ đoạn code hỏng**
- Đừng tìm lỗi theo dòng; hãy dựng **bảng**: mỗi dòng trong `try` có thể sinh ra những **họ lỗi** nào? Đếm xem bạn tìm được bao nhiêu họ.
- Câu hỏi cho nhánh `except`: nó được viết theo cách **chủ đích** hay cách **quét sạch**? Có thứ gì nó bắt mà **không phải** lỗi dữ liệu không — thử nghĩ tới tín hiệu dừng chương trình.
- Câu hỏi cho kết quả: nhìn vào một phần tử của `ket_qua`, người đọc có phân biệt được "dòng này hỏng" với "dòng này hợp lệ và có giá trị 0" không? Nếu không, thiết kế đang thiếu thông tin gì?
- Câu hỏi cho dòng `raise` duy nhất trong `try`: nó có đủ để người gọi biết **dòng nào** và **vì sao** không? Nó đang dùng lớp lỗi nào, và lớp đó nói lên điều gì?
- Tự kiểm chứng sau khi viết lại: cho vào dữ liệu một dòng **hợp lệ có giá trị 0** và một dòng **thiếu dấu phân cách**, rồi chỉ ra kết quả nào cho phép bạn phân biệt ngay lập tức.
