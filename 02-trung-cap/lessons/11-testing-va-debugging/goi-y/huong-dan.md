# Bài 11 — Gợi ý hướng dẫn

> Track: Trung cấp (Intermediate) · Bài 11

Trang này **không cho lời giải sẵn**. Mỗi bài chỉ gợi mở hướng đi, câu hỏi nên tự trả lời, và cạm bẫy cần tránh để bạn **tự viết** code. Hãy tự làm trước khi đọc xuống.

## Dễ

**Bài 1 — Từ một hàm đến một suite**
- Cấu trúc thư mục lấy nguyên mục 1.2; nếu `import` hỏng, đọc lại Bài 05 §1.9 trước khi nghi code của bạn.
- Chép **đúng ba dòng** output, đừng tóm tắt. Hai lần chạy chỉ khác nhau một cái tên — sự khác nhau nằm ở dòng nào?
- Câu hỏi để tự trả lời: suite "xanh" và suite "có kiểm tra" là hai chuyện khác nhau; bằng chứng nào trong output phân biệt được hai chuyện đó?

**Bài 2 — Ba kiểu đặt tên**
- `--co` không chạy test; hãy kiểm chứng điều đó bằng cách đặt một `assert False` trong một test rồi chạy `--co` và chạy thường.
- Trong ba file, có một file pytest không thèm nhìn. So tên file với tên file, không so với nội dung.
- Vì sao người ta đặt `tests/` riêng mà không để test cạnh module? Gợi ý: mục 1.3 và việc bạn phải đoán xem gì được thu thập.

**Bài 3 — Ba mức traceback**
- Chạy cả ba lệnh trên **cùng một** test fail. Đây là bài so output, không phải bài sửa code.
- Một mức cho bạn giá trị của hai vế; một mức chỉ cho vị trí; một mức làm pytest thôi giúp bạn. Chỉ mặt từng cái trong output của bạn.
- Câu hỏi phụ: khi nào `--tb=line` là lựa chọn **đúng** (gợi ý: suite 300 test, bạn chỉ muốn biết có gì hỏng)?

**Bài 4 — Float và lỗi**
- Đọc dòng `E assert …` và tự trả lời: pytest đang so hai cái gì với nhau — kết quả hàm, hay biểu diễn nhị phân của 0.15?
- `pytest.approx` không làm phép tính "đúng hơn"; nó đổi **câu hỏi** bạn đang đòi. Nói lại câu hỏi mới bằng một câu.
- Hai test `raises`: cùng một thân `with`, hai cách hỏng khác nhau. Thông báo fail của mỗi cái cho bạn biết mình đang thiếu loại gì — lỗi của code hay kỳ vọng của test?

**Bài 5 — Sáu lệnh pdb**
- Đây là bài duy nhất trong giáo trình mà bạn được phép gõ lệnh vào terminal của một chương trình **đang chạy**. Nếu thấy lạ, đó là bình thường.
- `ll` trả lời "tôi đang ở đâu", `p` trả lời "thứ này là gì", `n` trả lời "sau dòng này thì sao". Thứ tự ba lệnh đó là thứ tự một người debug nên hỏi.
- `p` in ra **kiểu** của biểu thức chứ không chỉ số — dùng điều đó để phân biệt `8` và `8.0` và `"8"`.
- Câu hỏi thiết kế test: lỗi là `+ 1` thừa hay `//` sai chỗ? Một test với số giờ **lẻ** (7 giờ 30 phút) phân biệt được hai giả thuyết đó không? Hãy trả lời trước khi viết test.

## Trung bình

**Bài 1 — Dữ liệu sạch cho từng test**
- Fixture trả object dựng mới = mỗi test một bản. Nếu fixture trả một biến module, ai sẽ là người sửa nó trước?
- `tmp_path` được pytest dựng **cho từng test**; vậy nó bảo vệ bạn khỏi "hai test cùng ghi một chỗ", chứ không bảo vệ bạn khỏi **một test ghi hai lần**. Kiểm chứng điều đó bằng chính test (d) và đọc lại kết quả của bạn.
- Test "file không tồn tại": đừng bắt lỗi rồi in. Hãy đòi lớp lỗi bằng `pytest.raises` và đọc thông báo nó đưa ra.
- Chạy một test đích danh bằng `::` là kỹ năng bạn sẽ dùng cả đời: nếu suite chỉ xanh khi chạy **cả cụm**, bạn có phụ thuộc thứ tự — xem mục 1.9.

**Bài 2 — Tám ca kiểm tra, một hàm test**
- Bước "viết tám hàm rồi nén" là có chủ đích: khi nén, bạn phải trả lời pytest lấy **id** từ đâu. Chạy `-v` và đọc id của từng ca.
- Hai ca có khoảng trắng/newline cuối: `repr(chuoi)` là bước bắt buộc, không phải bước trang trí. Kết luận nằm ở Bài 10 mục 1.3 (`fullmatch`) và 1.7–1.8 (neo `$`, và ca `$` vẫn khớp trước newline cuối).
- Bảng của bạn phải có ít nhất một ca mà **đúng hình dạng nhưng vô nghĩa** — ca đó sau này là ca bị bỏ sót khi ai đó "nới" mẫu regex.
- `-x` và `--lf` trả lời hai câu khác nhau ("dừng ở đâu" và "chạy lại cái gì"). So exit code của từng lệnh — chúng khác nhau không, và vì sao?

**Bài 3 — Viết test trước**
- Lỗi ở bước 1 không phải lỗi test. Đọc xem pytest gọi khâu nào là khâu hỏng (thu thập hay chạy), và exit code mấy.
- Viết bốn test xong, hãy để nguyên ba test **đỏ** và chỉ làm một test xanh. Đó là cách duy nhất để biết suite của bạn thật sự đang kiểm cái gì.
- Ca "1 gio 60 phut": đây là quyết định thiết kế, không phải bug. Hãy ghi quyết định vào docstring **trước khi** sửa code — nếu không, ba tháng sau bạn sẽ sửa code cho khớp test, tức là để test quyết định nghiệp vụ.
- `--pdb` ở bước 3 sẽ dừng ngay tại dòng assert. Một lệnh `p` ở đó trả lời nhanh hơn năm dòng print.

## Khó

**Bài 1 — Suite xanh nhưng không có răng**
- Bài này **cấm đoán mò**: mọi kết luận phải có một lệnh đứng sau. Bộ ba lệnh đủ dùng là `--co -q` (pytest kê khai nó thấy bao nhiêu test), `::` đích danh (chạy lẻ một test), và `du -sha`/`ls` kiểu của Windows (`dir`) để thấy file nào xuất hiện sau một lần chạy.
- Với (X1): đừng dừng ở cơ chế đầu tiên bạn tìm thấy. Phép đếm của bạn: số `assert` trong file, số test pytest **kê khai**, số test ở dòng cuối báo cáo — ba chỗ lệch nhau là ba manh mối. Có một cơ chế để lại **warning** ngay trong output; đọc kỹ dòng đó xem nó tự gọi tên thủ phạm thế nào.
- Với (X2): một test **đọc** thứ mà một test khác **để lại** trên đĩa là phụ thuộc mà bạn không thấy trong code. Thử tách rời: chạy lẻ test đọc bằng `::` trong thư mục sạch — kết quả có giống khi chạy cả file không? Sửa theo hướng test tự tạo dữ liệu của nó (fixture hoặc `tmp_path`), không phải theo hướng "chạy đúng thứ tự".
- Với (X3): tự viết một ca mà bạn **đoán là** suite hiện tại sẽ bỏ sót; nếu nó vẫn xanh sau khi bạn sửa module, bạn chưa tìm ra lỗ hổng của test, chỉ mới tìm ra chỗ an toàn.
- Ý "class test khi nào đáng dùng": trả lời bằng ràng buộc (bạn cần gì mà fixture không cho?), đừng trả lời bằng cú pháp.

**Bài 2 — Hàm không test được vì nó nhìn đồng hồ**
- Bước 1 là thật: hãy để test fail theo cách tự nhiên nhất (chạy hai lần cách nhau vài phút nếu cần) và **chép lại** hai kết quả. Đó là bằng chứng cho phần thiết kế.
- "Truyền đồng hồ vào" nghĩa là gì trong phạm vi bạn đã học? Chỉ cần một tham số, một giá trị mặc định (Bài 02 §1.1–1.3) — không cần thư viện nào mới.
- Năm mốc nên chọn theo trục: thiếu/ngưỡng/thừa (một trục), và naive/aware/khác múi (trục thứ hai). Nếu năm ca của bạn cùng một trục, bạn mới test một nửa hàm.
- Hai ca cuối sẽ ép bạn quyết định: hàm raise gì, và `pytest.raises` có bắt đúng lớp đó không (Bài 03 §1.2). Ghi cả thông báo fail lẫn thông báo sau khi sửa.
- Câu đánh đổi: hàm bây giờ có hai cách gọi; người dùng nào sẽ gọi sai? Mô tả một tình huống cụ thể trong dự án thật, và cách người ta thường làm (tầng gọi truyền thẳng mốc thời gian xuống — chứ không đọc đồng hồ ở tầng sâu).

**Bài 3 — Ba triệu chứng, không được dùng `print`**
- Ràng buộc "cấm print" là có chủ đích: pdb cho bạn thấy **kiểu** và **giá trị** ngay tại dòng đó, mà không đổi file. Nếu bạn thấy mình muốn sửa file để quan sát, đó là dấu hiệu đang đi sai hướng.
- (Y1): pdb dừng ở đâu thì hỏi ở đó — `p` chính cái expression mà docstring hứa là an toàn. Kết luận nên viết bằng một câu: "hàm giả sử X, nhưng X có thể là Y".
- (Y2): object trả về **không phải** dict thường theo nghĩa "cộng các giá trị lại". Dùng `p type(kq).__name__` và `p sum(...)` ở hai biến thể key để thấy hai cách hỏng. Sau đó mới quyết định: đổi kiểu trả về, hay đổi hợp đồng và ghi rõ trong docstring?
- (Y3): bài này chính là Bài 09 mục 1.5 đội lốt bug — thông báo lỗi tự nó nói ai naive, ai aware.
- Test "fail trước khi sửa" là điểm chốt: với mỗi hành vi, chép exit code **hai lần** (trước/sau). Nếu bạn không thấy cặp 1→0, bạn chưa chứng minh được gì, chỉ mới làm cho nó chạy.
- Câu hỏi cho Bài 12: hàm này sẽ được CLI gọi; nếu nó trả một thứ mà người gọi phải biết mẹo mới dùng đúng, thì hợp đồng đặt ở đâu — code, docstring, hay test?
