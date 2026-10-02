# Bài 12 — Gợi ý hướng dẫn

> Track: Trung cấp (Intermediate) · Bài 12

Trang này **không cho lời giải sẵn**. Mỗi bài chỉ gợi mở hướng đi, câu hỏi nên tự trả lời, và cạm bẫy cần tránh để bạn **tự viết** code. Hãy tự làm trước khi đọc xuống.

## Dễ

**Bài 1 — Dựng lại, rồi chạy lại**
- Chép output **trước khi** đọc tiếp gợi ý; phần được chấm là những gì máy bạn in ra, không phải những gì bạn nhớ.
- Câu hỏi "file nào đổi trên đĩa": chạy `liet-ke` hai lần rồi so **kích thước file** và **số lần xuất hiện `ngay_xong`**. Lệnh nào tạo ra khác biệt?
- `No module named 'bao_tri'` không phải chuyện ngẫu nhiên: nó lặp lại chính xác Bài 05 §1.9. Hãy chạy `pwd` (hoặc `cd`) và `python -m pytest` để xem pytest nghĩ `rootdir` là đâu.

**Bài 2 — Ai gọi ai**
- Đếm bằng công cụ tìm kiếm của editor, đừng đếm bằng mắt: kết quả đếm bằng mắt thường sai ở dòng chú thích và trong docstring.
- Câu "dữ liệu đi qua hàm nào theo thứ tự": bắt đầu từ dòng lệnh bạn vừa gõ, lần theo tên hàm — `main → … → …`. Nếu chuỗi của bạn có một hàm vừa đọc file vừa in kết quả, bạn đã vẽ nhầm tầng.
- Ý "thêm `print` vào `ghi()`": trả lời bằng cách chạy suite **sau khi** thêm, rồi xóa đi. Định nghĩa "pytest có nói gì không" cho chặt trước khi chạy — pytest **giữ lại** output của test và chỉ in nó trong báo cáo của test **fail**. Đây là hành vi của pytest, không phải của Python, và các bài trước chưa dạy chỗ này: đừng đoán theo Python, hãy chạy và đọc `python -m pytest --help` (nhóm option `capture`) để biết cách tắt cơ chế giữ output nếu bạn muốn thấy ngay.

**Bài 3 — Ba exit code, hai luồng**
- Kiểm luồng bằng cách tắt một trong hai: `2>NUL` hoặc `2>/dev/null`. Lệnh nào vẫn in ra khi bạn tắt stderr? Lệnh nào im lặng?
- Hãy ghi lại **cả** dòng thông báo, không chỉ mã. Mã 2 của ai và mã 1 của ai nằm ngay trong **hình dáng** thông báo (chữ "usage:" đến từ đâu?).
- Câu "dựa vào đâu bạn biết": câu trả lời tốt có chứa một file và một hàm tên cụ thể trong dự án, không chứa "em đoán".

**Bài 4 — `--hom-nay` tồn tại vì lý do gì**
- Chạy ba lần trên **cùng một** file, và giữ file đó nguyên (sao lưu trước nếu lo).
- Lần ba (không `--hom-nay`) in ra ngày nào? So ngày đó với ngày trong file `p.json` của bạn — nó đến từ tham số, từ file, hay từ chỗ khác?
- Câu test: một test so sánh với `date.today()` sẽ có số phận gì sau 30 ngày? Trả lời bằng cách chỉ ra **dòng assert** nào sẽ đỏ, không bằng cách nói "test sẽ hỏng".

**Bài 5 — Một trường mới, ba tầng**
- Thứ tự làm: viết test cho nhân trước (nó fail ngay vì thiếu tham số — đó là bằng chứng, không phải thất bại), rồi sửa nhân, rồi sửa CLI, rồi sửa test CLI.
- Nếu bạn phải sửa `luu.py`, hãy tự hỏi: `json.dump` có cần biết trường mới không? Câu trả lời quyết định việc bạn có đang chia tầng đúng không.
- Ý "bỏ default": dữ liệu cũ không có key mới; `p["don_vi"]` và `p.get("don_vi")` khác nhau đúng ở chỗ đó. Test round-trip của bạn có đi qua dòng cũ không? Nếu không, nó đang không kiểm tra gì?

## Trung bình

**Bài 1 — Lệnh `dang-lam`**
- Đừng viết lại logic: `lam_xong` đã trả `(bool, danh_sach_mới)`; hàm mới của bạn nên có cùng hình dạng, nếu không CLI sẽ phải đối xử khác nhau với hai việc giống nhau.
- Thiếu đối số: hãy để argparse làm việc đó, và **đừng** viết `if not args.ma`. Thử để xem nó tự báo gì, rồi ghi lại mã thoát — đó là một trong ba mã bạn phải giải thích.
- Câu "vì sao không sửa `luu.py`": vì sao bạn **tin** là không cần sửa? Kiểm chứng bằng cách chạy round-trip `them → dang-lam → doc file` và nhìn JSON trên đĩa.
- Câu "danh sách trạng thái nằm ở đâu": hiện nó được viết ra ở **mấy** chỗ? Nếu hai chỗ, chúng sẽ lệch nhau vào ngày nào?

**Bài 2 — Xóa có kiểm soát**
- Cờ xác nhận: hình phạt cho sự thiếu cẩn thận phải nằm ở **CLI** (nơi con người gõ lệnh), không ở nhân (nơi test gọi). Nếu nhân đòi cờ, test của bạn sẽ phải giả vờ là người dùng.
- Bug sinh mã: trước khi sửa, chạy đúng dãy `them, them, xoa, them` và in **danh sách mã**.output đó là chứng cứ; sửa xong, chạy lại cùng dãy và so.
- Test "xoa" phải cô lập: `tmp_path` cho mỗi test, vì `xoa` thay đổi đĩa. Nếu suite của bạn chỉ xanh khi chạy theo thứ tự, đó là Lỗi thường gặp số 7 đang mở lại.
- Câu "giữ hay vứt `ngay_xong`": hai lựa chọn dẫn tới hai loại hợp đồng khác nhau cho người đọc file sau này. Chọn theo điều bạn muốn **test** bắt được.

**Bài 3 — Hai định dạng, một nhân**
- CSV không có kiểu lồng: nếu một ngày `thiet_bi` chứa dấu phẩy, `csv.writer` sẽ xử lý — bạn không cần tự làm. Chính ca đó là **Trung bình số 2** của Bài 06 (field chứa dấu phẩy), nên nếu chưa nhớ kết quả, chạy lại bài đó thay vì đoán.
- Chỗ khó không phải ghi, mà là **khóa thừa** (`ngay_xong`) và **khóa thiếu**. Hãy viết bảng "json → csv mất gì, csv → json thiếu gì" trước khi code; bảng đó chính là docstring của hàm.
- Chứng minh "nhân không đổi": chạy `python -m pytest` và so `collected` với con số cũ. Nếu bạn phải sửa test của nhân để làm bài này, nói rõ vì sao.
- Câu "chuẩn hóa ở đâu": chuẩn hóa là **biến đổi dữ liệu**, và nhân là nơi biến đổi sống. Tầng lưu chỉ nên biết đường dẫn và định dạng.

## Khó

**Bài 1 — Ba triệu chứng, một dự án**
- Mỗi triệu chứng phải được **dựng lại** trước khi bạn dám kết luận. Bài này **không** cho bạn sửa ba file đó, nên bản dựng lại chính là phần được chấm. Ba bộ dựng lại rẻ nhất ở đây: một test với ngày truyền tay, một lời gọi qua `thuc_thi` (hoặc subprocess) đọc `.code` của `SystemExit`, và một dãy `them/xoa/them` in danh sách mã.
- (X1): ai trong dự án đang gọi đồng hồ? Tìm bằng cách liệt kê `today()` rồi đọc **tầng** chứa nó — luật tầng (mục 1.2) sẽ nói cho bạn biết chỗ đó có phạm luật không.
- (X2): "CI xanh" nghĩa là gì với CI? Nó nhìn **mã thoát**, không nhìn stdout. Hãy tìm chỗ nào trong `main`/`lenh` có thể biến `SystemExit(ma)` thành "không có gì xảy ra", và nhớ cây thừa kế của `SystemExit` (mục 1.4).
- (X3): trùng mã chỉ xảy ra khi không gian mã **co lại** — tìm chỗ nào giả định "đếm được là sinh được". Và chú ý: `lam_xong` từ chối khi trùng là **đúng**, nên lỗi không nằm ở `lam_xong`.
- Cái test mà đề bài đòi ở (X1) phải cho **hai kết quả khác nhau trên hai bản code** — chạy nó trên bản gốc và trên bản đang chạy, chép cả hai. Một test xanh trên cả hai bản chưa phân biệt được gì, và đó là loại test trang trí.

**Bài 2 — Cửa vào thứ hai**
- `--xuat json` là **trình bày**, nên nó phải nằm ở `lenh.py`. Nếu bạn thấy mình động tới `nhan.py`, dừng và hỏi: nghiệp vụ nào thay đổi? (Không có nghiệp vụ nào thay đổi — đó là toàn bộ bài tập.)
- Cờ mới phải có mặc định, và mặc định đó là hợp đồng với script cũ. Test nào bảo vệ mặc định đó? Nếu chưa có, viết nó trước.
- `chay_vong(bo_lenh)`: hình dạng tham số chính là thứ bạn đã quen (`thuc_thi` nhận list tham số). Đừng thiết kế một DSL mới; cái bạn cần là "nhiều lần gọi, một chỗ đọc stdin".
- Ý "đảo thứ tự ba dòng": kết quả khác nhau là **đúng**, vì `xoa/lam-xong` phụ thuộc dữ liệu đã có. Hãy assert theo cặp `(ma, van_ban)` của từng dòng; đừng assert "file có đúng một phiếu" — đó là test trạng thái đĩa, loại test Bài 11 đã cảnh báo.
- Câu "thêm trường `thoi_gian`": đếm số file phải sửa, rồi so với cách bạn sẽ làm nếu hàm in ngay trong nhân. Chênh lệch đó chính là lãi của việc chia tầng, và nó có kỳ hạn: nếu tầng của bạn chỉ có một cửa vào, nó là chi phí chứ không phải lãi.

**Bài 3 — Nuốt dữ liệu ngoài**
- Lập bảng sáu loại hỏng **trước khi viết code**, mỗi dòng một cột: loại / ví dụ trong dữ liệu / sửa được không / nếu từ chối thì thông báo nói gì. Bảng đó là thiết kế; `chuan_hoa` chỉ là cách viết lại nó bằng Python.
- "Sửa được thì sửa" phải có ranh giới rõ: `strip()` và `"Mo" → "mo"` là suy đoán **hợp lý**; `01/10/2026 → 2026-10-01` thì không (Bài 09 §1.4 đã đo: đọc `"10/01/2026"` bằng `%d/%m/%Y` cho ra **1 tháng 10**, một ngày hoàn toàn hợp lệ — hai ngày cùng hợp lệ, một trong hai là sai). Ghi ranh giới đó vào docstring.
- `2026-13-05`: hãy chạy `date.fromisoformat` trước khi quyết định, và đọc thông báo lỗi thật (nó thuộc tầng "giá trị", không thuộc tầng "dạng").
- Idempotence: viết test gọi `chuan_hoa` hai lần và so kết quả bằng `==`. Một hàm "chỉ sửa" rất dễ vi phạm cái này (thí dụ thêm hậu tố mỗi lần chạy) — chính test đó mới phát hiện được.
- Lô hỏng: hai chiến lược (nhập phần tốt / từ chối cả lô) khác nhau ở **ai chịu trách nhiệm sửa dữ liệu**. Chọn, ghi vào docstring, và viết một test cho mỗi chiến lược để sau này đổi cũng không im lặng.
- Câu "ai là nơi duy nhất biết ngày nào tồn tại": nếu câu trả lời của bạn là "regex", hãy đọc lại Bài 09 §1.4. Regex mô tả **hình dạng**; lịch không nằm trong module `re`.
