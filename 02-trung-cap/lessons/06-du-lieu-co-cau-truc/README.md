# Bài 06 — Dữ liệu có cấu trúc

> Track: Trung cấp (Intermediate) · Bài 06

## 🎯 Mục tiêu bài học
- Nói được **kiểu nào của Python đi qua JSON an toàn**, kiểu nào bị đổi, kiểu nào nổ — và vì sao.
- Dùng `csv.reader` / `csv.DictReader` / `csv.DictWriter` mà không phải đoán số cột.
- Biết vì sao `encoding="utf-8"` và `newline=""` là một phần của việc đọc/ghi dữ liệu, không phải trang trí.
- Đặt một bước **chuyển kiểu** riêng sau khi đọc, và tách nhánh lỗi theo Bài 03.
- Chọn được JSON / CSV / JSON Lines cho một tình huống thật, và kiểm chứng round-trip bằng `==`.

## 🧩 Điều kiện cần
| Đã học ở | Dùng để |
|---|---|
| Bài 10 (Track 01) | `open`, `with`, các chế độ `r`/`w`/`a`, `json.dump`/`json.load` cơ bản |
| Bài 08 (Track 01) | dict, `.get()`, key |
| Bài 07 (Track 01) | `enumerate`, chỉ số, slice |
| Bài 02 (Track 01) | ép kiểu `int()`/`float()` — bước bắt buộc sau khi đọc CSV |
| Bài 11 (Track 01) + Bài 03 (Track 02) | `try`/`except` nhiều nhánh, tách "thiếu file" khỏi "nội dung hỏng" |
| Bài 01 (Track 02) | comprehension để dựng danh sách đã chuẩn hóa |
| Bài 02 (Track 02) | `sorted(key=)` cho top-N và sắp ổn định theo key |
| Bài 04 (Track 02) | class của bạn tự chuyển thành dict (`to_dict`) và ngược lại |
| Bài 05 (Track 02) | `import csv`, `import json` — và vì sao đừng đặt tên file trùng hai module này |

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
- Giải thích được vì sao `json.loads(json.dumps(x))` có thể **không bằng** `x` mà không báo lỗi.
- Đọc một file CSV thật (có dòng thiếu ô, có field chứa dấu phẩy) và in ra được **đúng kiểu** cho từng ô.
- Với một dữ liệu bất kỳ, bạn trả lời được: chỗ này hỏng thì người dùng nhận câu gì.

## 🪄 Vì sao bài này xuất hiện lúc này
Bài 05 cho bạn chỗ để **đặt** code. Bài này cho bạn thứ để **đổ vào** chỗ đó: dữ liệu thật. Điểm khác biệt căn bản so với Track 01: ở Track 01 bạn viết `json.dump` rồi đọc lại ngay trong cùng chương trình, mọi thứ còn "thuần Python". Dữ liệu thật thì không — nó đến từ người khác, qua file, qua mạng, và có dòng thiếu cột, ô rỗng, dấu phẩy trong ghi chú. Hầu hết lỗi của chương trình xử lý dữ liệu nằm ở **chỗ giao nhau** giữa văn bản và object, nên chỗ đó đáng được học tử tế một lần.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/05-10-2026/bai06/`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` sau khi tự làm bài tập.
- Bài trước: [Bài 05 — Module & Package](../05-module-va-package/README.md)
- Bài tiếp theo (lộ trình): **Bài 07 — Iterator & Generator**
- Quay lại lộ trình: [Track 02 — Trung cấp](../../README.md)
