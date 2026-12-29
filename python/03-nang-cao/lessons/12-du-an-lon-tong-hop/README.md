# Bài 12 — Dự án lớn tổng hợp

> Track: Nâng cao (Advanced) · Bài 12

## 🎯 Mục tiêu bài học
- Dựng **một hệ thống nhỏ hoàn chỉnh** — `tim_cuu`: đọc một file JSON, lập chỉ mục đảo, trả lời truy vấn theo ba chế độ, in bảng kết quả có **thứ tự chuẩn**, và ghi báo cáo **byte-identical**.
- Chia chương trình thành **bốn trách nhiệm** (`nhan` / `luu_tru` / `lenh` / `tests`) và giữ **chiều phụ thuộc** bằng được: lõi thuần không biết gì về file, CLI là biên duy nhất chạm `print` và `raise SystemExit`.
- Viết và giữ **hợp đồng**: input một đường dẫn; output theo `so_lan` giảm dần rồi `ten` tăng dần; ba mã exit `0` / `1` / `2` mỗi mã một nghĩa.
- Phân biệt **ba họ lỗi** thay vì gộp một: file không tồn tại (`FileNotFoundError`, biên ngoài), dữ liệu không dùng được (`DuLieuHong` — JSON sai cú pháp **hoặc** bản ghi sai hợp đồng, lỗi parse gốc được giữ trong `__cause__`), và **"không có tài liệu nào khớp"** — một kết quả nghiệp vụ hợp lệ, không phải dữ liệu hỏng.
- Dùng lại Strategy và registry của Bài 08 cho `--che-do` ở đúng bậc (hàm + dict), và **từ chối** nghi thức: không interface ceremony, không DI, không plugin.
- Kiểm dự án bằng **ba loại test** đã học: test lõi trên giá trị trả về, test CLI trên tuple `(ma, van_ban)`, test boundary trên đúng loại exception — không bắt stdout.
- Chạy **một** vòng tối ưu theo Bài 10: đo → chỗ nghẽn → giả thuyết → đổi một thứ → đo lại → hành vi không đổi, với bằng chứng là tên hàm, `ncalls`, số thao tác và boolean.
- Nói được cái mình **cố ý không làm** — và vì sao.

## 🧩 Điều kiện cần
Đây là bài tổng hợp, không phải bài dạy API mới. Mọi thứ cần đã có:

| Đã học ở | Dùng để |
|---|---|
| Bài 01 (Track 03) | chi phí của `in` trên list vs set; thời gian và bộ nhớ là hai trục; không kết luận bậc từ một phép đo |
| Bài 03 (Track 03) | `sorted(key=)` với tuple so từ trái sang phải; `bisect_left` cho bài tiền tố |
| Bài 04 (Track 03) | bảng băm và điều kiện của khóa; `set` cho giao/hợp |
| Bài 05 (Track 03) | dựng lại vs sửa tại chỗ; ranh giới vật hóa; `__slots__` nếu thật sự cần |
| Bài 08 (Track 03) | Strategy ba bậc, registry có chủ sở hữu, "caller phân nhánh theo kiểu là dấu hiệu hỏng", và danh sách pattern bị từ chối |
| Bài 09 (Track 03) | `property` / `__len__` / `__slots__` nếu tự nhiên; và bậc thang cái-giá của ba cửa ngõ tạo class để **không** dùng chúng ở đây |
| Bài 10 (Track 03) | toàn bộ kỷ luật đo cho phần hiệu năng: `cProfile` + `pstats`, `timeit.repeat`, `tracemalloc`, không ngưỡng giây/byte |
| Bài 11 (Track 03) | quy trình mười bước, hợp đồng output, bất biến — dùng để **thiết kế** thay vì để giải đề |
| Bài 06 Track 02 | `json.dump`/`load`, và `sort_keys=True` — "hai lần ghi cùng dữ liệu cho ra cùng một chuỗi" |
| Bài 09 Track 02 | `Counter` / `defaultdict` / `setdefault` khi dựng chỉ mục |
| Bài 10 Track 02 | `re.findall` và nhóm `[...]` — token-hóa tiếng Việt |
| Bài 11 Track 02 | fixture, `parametrize`, `tmp_path`, `pytest.raises`, chạy `python -m pytest` từ gốc dự án |
| Bài 12 Track 02 | subcommand `argparse`, bảng mã exit, `thuc_thi` trả `(ma, van_ban)`, `raise SystemExit(ma)` |

## 📚 Mục lục bài học
1. [Kiến thức cơ bản](1-ly-thuyet.md) — hợp đồng, bốn trách nhiệm, ba lớp lỗi, cái gì cố ý không có
2. [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md) — `tim_cuu` dựng đầy đủ, CLI chạy được thật, transcript không có giây
3. [Lỗi thường gặp](3-loi-thuong-gap.md) — chín cách đổi hợp đồng mà không đổi kết quả
4. Bài tập theo cấp độ:
   - [Dễ (Easy)](bai-tap/de.md) — 5 bài, mỗi bài một mảnh của dự án
   - [Trung bình (Medium)](bai-tap/trung-binh.md) — 3 bài mở rộng mà không phá hợp đồng cũ
   - [Khó (Hard)](bai-tap/kho.md) — 3 bài: một vòng đo trọn vẹn, một khả năng mới không thêm cấu trúc, một quyết định từ chối
5. [Gợi ý hướng dẫn](goi-y/huong-dan.md)

## ✅ Thế nào là hoàn thành
- Chạy được **ba lệnh** của dự án trên fixture sáu bản ghi, và giải thích được từng dòng trong transcript của [ví dụ tổng hợp](2-vi-du-tong-hop.md).
- Chỉ ra được **chiều phụ thuộc** trong code của mình bằng một câu cho mỗi lớp: lớp nào gọi lớp nào, và chỗ nào in ra.
- Với một tính năng mới, nói được **mấy dòng cũ phải sửa** — và chứng minh bằng diff, không bằng lời.
- Có ít nhất **sáu test** chia đều ba biên: lõi (không I/O), CLI (trên tuple), boundary (đúng loại exception).
- Làm xong [Bài tập Dễ](bai-tap/de.md); các bài [Trung bình](bai-tap/trung-binh.md) và [Khó](bai-tap/kho.md) là việc của nhiều buổi, không phải của một buổi.
- Viết được **năm dòng "dự án này không có"**: concurrency, DB, logging/config, plugin/DI, metaclass và descriptor tự viết — mỗi dòng kèm một lý do tham chiếu đúng bài.

## 🪄 Vì sao bài này xuất hiện lúc này

Mười một bài trước, mỗi bài có một chủ đề và một bộ bài tập. Bài này không có chủ đề mới: nó có **một sản phẩm**, và sản phẩm thì không chấm theo từng khái niệm — nó chấm bằng câu hỏi "cái gì đổi khi bạn sửa một chỗ?".

Đó là lý do bài này đứng sau Bài 11 chứ không đứng trước. Bài 11 dạy bạn **đóng hợp đồng** cho một hàm chưa tồn tại: input gì, output gì, kiểu xác định nào, bất biến ra sao. Dự án cuối track chỉ là **hợp đồng cho nhiều hàm cùng lúc**, và giữa chúng. Không có Bài 11 thì sinh viên thiết kế bằng cách copy cấu trúc thư mục từ một dự án trên mạng; có Bài 11 thì câu hỏi đầu tiên là "`tim` trả gì khi không có kết quả, và ai kiểm điều đó?".

Vì sao vẫn giữ quy mô **nhỏ**? Bởi vì mọi lỗi đáng học ở đây đều không cần dữ liệu lớn: thứ tự output, ba lớp lỗi bị gộp, dispatch bằng `if`/`elif`, `sort_keys` quên bật, `print` đặt sai tầng. Bốn mươi nghìn tài liệu chỉ làm những lỗi đó **to hơn**, không làm chúng **khác đi**. Và một dự án nhỏ thì **đo được** bằng Bài 10 mà không cần một dàn môi trường.

## 🏁 Chấm hết lộ trình của Track 03

Toàn bộ 12 bài của track đã được soạn. Điều đó có nghĩa là **bản đồ** đã đủ, không có nghĩa là bạn đã đi xong:

- thứ tự học vẫn do coordinator quyết định theo `PROGRESS.md`, và trạng thái hiện tại của bạn **không thay đổi** vì bài này tồn tại;
- bài này là bài cuối của track: **không có Bài 13**, và **không có "Bài tiếp theo"** ở cuối trang;
- những chủ đề hay bị đòi thêm (API/DB/logging/packaging, concurrency trong dự án, các họ thuật toán ngoài sáu họ của Bài 11) **đứng ngoài lộ trình hiện tại**. Chúng không bị cấm vĩnh viễn — chúng chưa được duyệt, và chưa có nền trong chính corpus này;
- làm xong Bài 12 nghĩa là bạn có một sản phẩm nhỏ để **đưa cho người khác review**, và đó là kỹ năng duy nhất ở đây chưa từng có bài tập riêng.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/06-11-2026/tim_cuu/`). Báo cáo sinh ra khi chạy thì để **ngoài** thư mục bài học.
- Trước khi hỏi "giờ học gì tiếp": xem `PROGRESS.md` và để coordinator quyết.
- Bài trước: [Bài 11 — Bài toán phỏng vấn](../11-bai-toan-phong-van/README.md)
- Quay lại lộ trình: [Track 03 — Nâng cao](../../README.md)
