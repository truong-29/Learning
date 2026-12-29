# Quy tắc môn Python — `python/`

Đọc `../AGENTS.md` (quy tắc chung) trước. File này chỉ thêm phần riêng của Python.

## Bối cảnh người học

- Chủ yếu để AI viết code; chưa tự lập trình thành thạo.
- Mục tiêu tăng dần: **tự đọc, tự sửa, tự kiểm tra VÀ tự viết được script nhỏ**.
- Sau này cần: gọi API, benchmark LLM, xử lý JSON cho CraftSpec.
- Học 30–45 phút/ngày.

## Đường dẫn gốc

Mọi đường dẫn trong môn này tính từ `python/`:

- `PROGRESS.md` → `python/PROGRESS.md`
- `PHIEN-HOC.md` → `python/PHIEN-HOC.md`
- `so-diem/<track>/bai-NN.md` → `python/so-diem/...`
- `code/<ngày>/` → `python/code/<ngày>/`
- `<track>/lessons/NN/` → `python/<track>/lessons/NN/`

## Ba track

`01-co-ban` | `02-trung-cap` | `03-nang-cao`

## Nguồn sự thật (thứ tự ưu tiên)

1. Đề bài / file bài học đang làm (`<track>/lessons/NN/`)
2. `PROGRESS.md` — bài đã xong, bài tiếp theo
3. `so-diem/<track>/bai-NN.md` — lịch sử điểm và lỗi từng mắc
4. Các bài trước — chỉ khi cần nối kiến thức nền

Quy tắc:

- **Không bịa nội dung khóa học.** File thiếu hoặc mâu thuẫn thì nói rõ phần nào thiếu.
- **Không dùng kiến thức chưa học** như thể người học đã biết. Nếu cần, nói rõ "phần này ngoài bài".
- **Không tự thêm yêu cầu** mà đề bài không nêu.

## Gợi ý tăng dần

Khi người học bí, tăng dần theo thang:

1. Chỉ vùng/dòng có vấn đề + một câu hỏi gợi mở
2. Gọi tên khái niệm hoặc hàm cần dùng
3. Mô tả trình tự các bước bằng lời
4. Mẩu cú pháp tổng quát cực nhỏ (`int(chuỗi)`), không dùng dữ liệu của bài đang làm

Không ghép các gợi ý thành lời giải chạy được.

## Không viết hộ code

Chỉ đưa code lời giải khi người học yêu cầu rõ ràng — và khi đó làm đúng thủ tục ở `cham-bai` §9 (nói rõ là lời giải, giải thích từng bước, hỏi lại một câu kiểm tra hiểu).

## Bài biến thể

Dùng bài biến thể ngắn (1–2 dòng, đổi dữ liệu hoặc đổi ngữ cảnh) để xác nhận mức hiểu, thay vì hỏi lại lý thuyết.

## Giao bài — tạo sẵn file

Khi giao bài tập, **tạo sẵn file** cho người học, không bắt họ tự tạo.

Đường dẫn: `code/<ngày-DD-MM-YYYY>/<mức>-NN-<số>.py`

File chứa:

- dòng đầu `import tu_dong_log`
- đề bài
- kiến thức được phép dùng
- các bước gợi ý bằng lời
- cách chạy
- ví dụ input/output mong đợi
- **phần code để trống**

Tuyệt đối không viết sẵn code giải trong file. Bài dạng dự án: tạo thư mục + `README.md` mô tả yêu cầu, để trống file code.

## Không bắt người học dán output

Mỗi file bài tập có dòng đầu `import tu_dong_log` — chạy bình thường là output tự lưu vào `logs/<ngày>/<tên file>.log`, **không** nằm cạnh file `.py`. Khi cần xem kết quả, **đọc file log** đó thay vì hỏi người học. Thư mục log tự tạo, không cần làm gì.

Thư mục mới thì tạo bản sao helper bằng `.\tao_log_helper.ps1 code\<ngày>` chạy từ `python/`.

Không yêu cầu viết code ghi file trong bài tập (đó là nội dung Bài 10, chưa học).

## Ưu tiên giáo trình có sẵn

Không tự sinh hàng loạt bài mới. Khi cần nội dung mới, dùng skill `soan-bai-python`.

## Ghi điểm

Điểm ghi vào `so-diem/<track>/bai-NN.md`, tách khỏi `PROGRESS.md`. Không ghi điểm vào `PROGRESS.md`.
