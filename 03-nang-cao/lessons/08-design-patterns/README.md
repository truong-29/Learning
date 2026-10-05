# Bài 08 — Design Patterns

> Track: Nâng cao (Advanced) · Bài 08

## 🎯 Mục tiêu bài học
- Phát biểu được design pattern như một **giao dịch**: vấn đề thiết kế nào đáng trả cái giá về độ phức tạp mà pattern thêm vào — và ngược lại.
- Đi hết thang bậc của Strategy: **hàm** → **dict hàm** → **class**, và chỉ ra được **điều kiện nào** (state riêng + số phép) đẩy bạn lên bậc cao hơn.
- Nhận ra thiết kế Strategy **đã hỏng** qua đúng một dấu hiệu: caller phân nhánh theo *loại* chiến lược (`isinstance`).
- Viết factory function + registry, trong đó khóa hỏng raise exception **có tên nghiệp vụ** và giữ lại nguyên nhân qua `raise ... from`.
- Nói được registry là **state có chủ sở hữu**: mutation đổi hành vi của mọi lời gọi tương lai, nên phải là hợp đồng có chủ đích chứ không phải tác dụng phụ của import.
- Cài Observer bằng **list callback** và phát biểu ba hợp đồng của nó bằng số liệu đo được: số lần gọi, thứ tự, và hành vi khi một callback raise.
- Giải thích vì sao **không** dùng `abc`/`Protocol`/`dataclass`/class rỗng cho những bài toán mà một hàm đã thỏa hợp đồng.
- Từ chối có luận cứ: với Singleton, Service Locator, Abstract Factory, Builder, Adapter, Template Method — nói được *dòng code cụ thể nào* sẽ chứng minh chúng cần thiết, hoặc không.

## 🧩 Điều kiện cần
Bài này **mới** ở chỗ nó hỏi "pattern có đáng không", nhưng mọi cơ chế nó dùng đều đã học. Không dạy lại:

| Đã học ở | Dùng để |
|---|---|
| Bài 02 (Track 02) | hàm như một giá trị, `sorted(key=)` — nền của "chiến lược là một object gọi được" |
| Bài 03 (Track 02) | exception tự đặt + `raise ... from` và `__cause__` — đúng chỗ khóa registry không hợp lệ |
| Bài 04 (Track 02) | `__init__`/`self`, `==` vs `is` — để đọc `a is b` trong phần Singleton |
| Bài 08 (Track 02) | decorator: **ở đó** đã có "đăng ký" như một ứng dụng; bài này chỉ tham chiếu, không cài decorator-đăng-ký |
| Bài 07 (Track 02) | cơ chế iterator / duyệt list — còn **hành vi khi danh sách bị sửa giữa lúc duyệt** thì chưa bài nào dạy, nên Bài 08 tự đo ở mục 1.8 |
| Bài 05 (Track 03) | "hàm này có sửa thứ nó không nhận không?" và default mutable — cùng họ lỗi với registry/state cấp module |
| Bài 04 (Track 03) | dict làm khóa, hash — để đọc registry như một dict bình thường |
| Bài 11 (Track 02) | pytest: viết test cho hành vi — dùng để kiểm bất biến N-callback → N-lần-gọi |
| Bài 12 (Track 02) | subcommand `argparse`: hình dạng "mỗi lệnh một hàm" — Command **đã xuất hiện** ở đó, không cần pattern thứ tư |

## 📚 Mục lục bài học
1. [Kiến thức cơ bản](1-ly-thuyet.md)
2. [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md)
3. [Lỗi thường gặp](3-loi-thuong-gap.md)
4. Bài tập theo cấp độ:
   - [Dễ (Easy)](bai-tap/de.md) — 5 bài
   - [Trung bình (Medium)](bai-tap/trung-binh.md) — 3 bài
   - [Khó (Hard)](bai-tap/kho.md) — 3 bài
5. [Gợi ý hướng dẫn](goi-y/huong-dan.md)

## ✅ Thế nào là hoàn thành
- Cho một đoạn `if/elif` chọn công thức tính, bạn nói được nó **đã** là Strategy hay chưa, và bản refactor nào là đủ (đáp án không bao giờ là "thêm một class").
- Viết được một registry + factory mà thêm cách tính mới **không sửa** chỗ gọi, và chứng minh bằng hai lần chạy cho cùng kết quả.
- Chỉ ra được trong code của người khác một `isinstance` làm hỏng tách rời, và sửa bằng cách **đổi hợp đồng gọi** chứ không thêm nhánh.
- Phát biểu ba hợp đồng của `LangNghe` bằng số liệu: đo được số lần gọi, thứ tự, và ai không chạy sau khi một callback raise.
- Từ chối được một đề xuất "dùng Singleton/DI/Abstract Factory đi" bằng **một câu** có chỉ ra triệu chứng thật hoặc thiếu triệu chứng.
- Làm xong tối đa bài bạn thấy vừa sức trong [Bài tập Dễ](bai-tap/de.md); các bài [Trung bình](bai-tap/trung-binh.md) và [Khó](bai-tap/kho.md) có thể làm dần trong vài buổi.

## 🪄 Vì sao bài này xuất hiện lúc này

Sáu bài trước đã trang bị đủ *ngôn ngữ* để đọc code như một hệ thống quyết định: Big-O (Bài 01) để biết cái gì đắt, cấu trúc dữ liệu (Bài 04) để biết cái gì nhanh, hàm và bất biến (Bài 05) để biết ai sở hữu dữ liệu, đồng thời và async (Bài 06–07) để biết thời gian chờ nằm ở đâu. Thứ duy nhất chưa được nói tới là: **khi nào một cách tổ chức code đáng thêm vào**.

Đó là lý do bài này đặt ở giữa Track 03 chứ không ở cuối: nó là bài **cuối cùng** về "cách chia code" trước khi Bài 09 mở nắp máy ra nhìn cơ chế. Và nó cố ý không phải một danh mục GoF, vì với đúng ba họ được dạy, phần lớn "pattern" trong Python thật thu về thành một hàm, một dict, hoặc một list callback — thứ mà Bài 02 đã cho bạn từ lâu. Cái mới ở đây không phải cú pháp, mà là **thói quen hỏi giá**: pattern nào cũng có bảng giá của nó, và mục 1.9 liệt kê những món mà học viên (và tài liệu trên mạng) thường trả mà không nhận lại được gì.

Còn một lý do thực chiến: `isinstance` trong caller, `None` trả về cho khóa không hợp lệ, registry bị sửa trong test, subscriber bị chèn giữa lúc thông báo — đó là bốn chỗ hỏng rất phổ biến, và cả bốn đều trông "đúng mẫu thiết kế" cho tới khi có người thêm loại thứ năm.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/20-10-2026/bai08.py`). Mỗi lần thêm một lựa chọn mới, **đếm số dòng phải sửa** — đó là con số của bài này.
- Đánh dấu `[x]` bài này trong `PROGRESS.md` **sau khi** bạn tự làm bài tập, không phải sau khi đọc lý thuyết.
- Khi đọc tài liệu/design review gặp tên pattern khác, dùng câu của mục 1.1: *vấn đề nào trong code của tôi biến mất?*
- Bài trước: [Bài 07 — Bất đồng bộ (Async)](../07-bat-dong-bo/README.md)
- Bài tiếp theo: [Bài 09 — Python sâu](../09-python-sau/README.md)
- Quay lại lộ trình: [Track 03 — Nâng cao](../../README.md)
