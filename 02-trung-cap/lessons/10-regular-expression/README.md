# Bài 10 — Regular Expression

> Track: Trung cấp (Intermediate) · Bài 10

## 🎯 Mục tiêu bài học
- Chọn đúng một trong ba hàm khởi đầu (`search` / `match` / `fullmatch`) cho từng việc: *tìm trong đoạn text*, *kiểm tra một mã có đúng chuẩn*.
- Đọc và viết được các mảnh lõi: `. ^ $ \d \w \s \b`, bộ ký tự `[…]` và `[^…]`, lượng từ `* + ? {m,n}`, nhánh `|`, và nhóm `( )` / `(?:…)` / `(?P<ten>…)`.
- Hiểu vì sao `findall` trả về **list chuỗi** hay **list tuple** tùy số nhóm, và vì sao `split` có thể trả về cả dấu ngăn cách.
- Dùng `sub` an toàn: raw string cho mẫu **và** cho chuỗi thay thế, `\g<name>` khi cần chèn chữ số ngay sau nhóm.
- Làm việc với tiếng Việt không bị vỡ: `re.ASCII` phá `\w` tiếng Việt ra sao, và vì sao chuỗi "Hà" NFC với "Hà" NFD **không** khớp nhau dù in ra giống hệt.
- Biết khi nào **không** dùng regex.

## 🧩 Điều kiện cần
| Đã học ở | Dùng để |
|---|---|
| Bài 09 (Track 01) | chuỗi, `.split()`, `.strip()`, `.startswith()` — để so "khi nào regex là thừa" |
| Bài 10 (Track 01) | `\n` trong chuỗi khi ghi file — bằng chứng dấu `\` được xử lý **ở tầng chuỗi**, trước khi `re` kịp thấy |
| Bài 03 (Track 02) | chọn `except` theo **lớp lỗi** và bắt hẹp (§1.7) — dùng cho `re.error` ở mục 1.12 |
| Bài 06 (Track 02) | dict/JSON — đích đến của dữ liệu sau khi khớp mẫu |
| Bài 07 (Track 02) | iterator và luật "một lượt" — `finditer` sinh match object, không sinh list |
| Bài 09 (Track 02) | `Counter`/`defaultdict` — đếm kết quả khớp; `namedtuple` — chứa bản ghi đã tách |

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
- Viết một mẫu kiểm tra mã đơn `AB-1234` bằng `fullmatch`, và chứng minh bằng chạy thử rằng `match` **chấp nhận cả** `AB-1234-dư`.
- Giải thích được kết quả của `re.findall(r"(a)(b)", "ab ab")` là **list tuple**, và sửa để nhận list chuỗi mà không đổi ý nghĩa mẫu.
- Thay `.*` tham ăn thành `.*?`, và nói được vì sao kết quả trên text nhiều dòng đổi.
- Chỉ ra bằng chứng: cùng một mẫu `\w+` chạy trên chuỗi tiếng Việt cho kết quả khác nhau khi bật `re.ASCII`, và khi chuỗi ở dạng NFD.

## 🪄 Vì sao bài này xuất hiện lúc này
Bài 09 cho bạn công cụ **đếm và tính thời gian** trên dữ liệu đã có cấu trúc. Nhưng dữ liệu thật đến dạng *văn bản*: biên lai, ghi chú khách, log, chat, file người dùng tải lên. Trước bài này bạn chỉ có `.split()` và `.find()`, là hai thứ chỉ xử lý được khi bạn **biết chính xác** ký tự ngăn cách. Regex cho bạn nói "số điện thoại trông như thế này", "mã đơn trông như thế này" — và nó là lý do `re` luôn là module bị nghi ngờ "khó đọc": bài này dạy bạn đọc nó từng mảnh một, kèm cả danh sách khi nào nên bỏ nó đi.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/05-10-2026/bai10.py`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` sau khi tự làm bài tập.
- Bài trước: [Bài 09 — Thư viện chuẩn hữu ích](../09-thu-vien-chuan-huu-ich/README.md)
- Bài tiếp theo (lộ trình): **Bài 11 — Testing & Debugging** (`pytest`, `breakpoint`)
- Quay lại lộ trình: [Track 02 — Trung cấp](../../README.md)
