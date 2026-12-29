# Sổ điểm — Bài 03: Toán tử & Input/Output

> Track: Cơ bản (Beginner) · Ngày chấm gần nhất: 29-12-2026 · Thang điểm 10

## Tổng quan

| Mức độ | Điểm | File code |
|--------|:----:|-----------|
| Dễ (Easy) | 9 | `code/30-09-2026/easy-03-1.py` |
| Trung bình (Medium) | 10 | `code/29-12-2026/medium-03-1.py`, `code/29-12-2026/medium-03-3.py` |
| Khó (Hard) | — | chưa làm |

**Điểm trung bình bài: 9.5/10** (Dễ + Trung bình câu 1, 3)

## Dễ — câu 1–5

### Lần 1 — 2026-12-29 · `code/30-09-2026/easy-03-1.py`
- Điểm code: 9/10 · Mức hỗ trợ: tự làm
- Hiểu: toán tử số học ✅ · so sánh ✅ · logic `and`/`or`/`not` ⏳ · `input()` ✅ · f-string ✅
- Nhận xét: 5/5 câu đúng kết quả. `**` (câu 1), f-string chen biểu thức `{tuoi+1}` (câu 2), bộ ba `/` `//` `%` (câu 3), so sánh in `True`/`False` (câu 4), `float()` cho giá tiền và `int()` cho số lượng (câu 5) — chi tiết này chính xác.
- Lỗi trình bày: dòng 11 in nhãn "Thưởng" thay vì "Thương" (phép chia vẫn đúng). Biến `so_ngau_nhien` ở câu 4 đặt tên gây hiểu nhầm — đó là số người dùng nhập, không phải số ngẫu nhiên.
- Không trừ điểm vì `input()` chưa bọc `try/except`: đề bài không yêu cầu, xử lý lỗi thuộc Bài 11.
- Mục tiêu ⏳ còn trống: `and`/`or`/`not` chưa có câu nào dùng tới.

## Trung bình — câu 1 (đổi giây → giờ:phút:giây)

### Lần 1 — 2026-12-29 · `code/29-12-2026/medium-03-1.py`
- Điểm code: 10/10 · Mức hỗ trợ: có gợi ý
- Hiểu: toán tử số học ✅ · so sánh ✅ · logic `and`/`or`/`not` ⏳ · `input()` ✅ · f-string ✅
- Nhận xét: `gio = nhap // 3600`, `phut = (nhap % 3600) // 60`, `giay = nhap % 60` — dùng **phần dư** để tính phút, đúng là tránh được cái bẫy chính của bài. Đã kiểm bằng 7 input: 3661 → `1 giờ 1 phút 1 giây`, 3599 → `0 giờ 59 phút 59 giây`, 86399 → `23 giờ 59 phút 59 giây`, 90061 → `25 giờ 1 phút 1 giây`, 7200 → `2 giờ 0 phút 0 giây`, 0 và 59 đúng.
- Gợi ý: tên biến `nhap` hơi mờ, `tong_giay` sẽ rõ hơn. Không trừ điểm.
- Còn trống: Trung bình câu 2, toàn bộ Khó, và bằng chứng hiểu `or`/`not`.

## Trung bình — câu 3 (đủ điều kiện lái xe, dùng `and`)

### Lần 1 — 2026-12-29 · `code/29-12-2026/medium-03-3.py`
- Điểm code: 10/10 · Mức hỗ trợ: có gợi ý
- Hiểu: toán tử số học ✅ · so sánh ✅ · logic `and` ✅ · `input()` ✅ · f-string ✅
- Nhận xét: `(nhap_tuoi >= 18) and (nhap_tuoi <65)` đúng cả hai đầu mút. Đã kiểm 4 input: 18 → `True`, 64 → `True`, 17 → `False`, 65 → `False`. Ngoặc bao từng vế dễ đọc, tên biến `dieu_kien_lai_xe` rõ nghĩa.
- Gợi ý nhỏ: `nhap_tuoi <65` thiếu khoảng trắng quanh toán tử trong khi các dòng khác đều có — không trừ điểm.
- Mục tiêu `and` chuyển ⏳ → ✅. Còn `or` và `not` chưa có bằng chứng.

## Bài học rút ra
- `input()` trả về **chuỗi**: `x * 2` với `x` là chuỗi là **lặp chuỗi**, không phải nhân số. Đã giải thích đúng bản chất ở lần kiểm tra đầu buổi 29-12.
- Thuật ngữ toán cần dứt điểm: tổng (+), hiệu (−), tích (×), **thương (÷)**, thương ≠ thưởng. Đã nhầm cụm này hai lần (Bài 02 câu "hiệu", Bài 03 câu 3).
