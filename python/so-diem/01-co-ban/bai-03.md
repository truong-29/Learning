# Sổ điểm — Bài 03: Toán tử & Input/Output

> Track: Cơ bản (Beginner) · Ngày chấm gần nhất: 29-12-2026 · Thang điểm 10

## Tổng quan

| Mức độ | Điểm | File code |
|--------|:----:|-----------|
| Dễ (Easy) | 9 | `code/30-09-2026/easy-03-1.py` |
| Trung bình (Medium) | 10 | `code/29-12-2026/medium-03-1.py`, `medium-03-2.py`, `medium-03-3.py` |
| Khó (Hard) | 10 | `code/29-12-2026/hard-03-3.py` |

**Điểm trung bình bài: 9.83/10** (Dễ + cả 3 câu Trung bình + Khó câu 3)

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

## Trung bình — câu 2 (chu vi và diện tích hình chữ nhật)

### Lần 1 — 2026-12-29 · `code/29-12-2026/medium-03-2.py`
- Điểm code: 10/10 · Mức hỗ trợ: có gợi ý
- Hiểu: toán tử số học ✅ · so sánh ✅ · logic `and` ✅ · `input()` ✅ · f-string ✅
- Nhận xét: `chu_vi = (chieu_dai + chieu_rong) * 2` và `dien_tich = chieu_dai * chieu_rong` đúng cả hai công thức, ngoặc bao tổng trước khi nhân — chỗ dễ sai nhất mà làm đúng. Dùng `float()` cho cả hai đầu vào nên nhận được số lẻ.
- Đã kiểm 5 input: dài 5 rộng 3 → chu vi `16.0`, diện tích `15.0`; 2.5 và 4 → `13.0` / `10.0`; 1 và 1 → `4.0` / `1.0`; 10 và 0.5 → `21.0` / `5.0`. Log ghi nhận lần chạy thật của bạn với 23.5 và 23.4 → `93.8` / `549.9`, đúng.
- Tên biến rõ nghĩa: `chieu_dai`, `chieu_rong`, `chu_vi`, `dien_tich`. Câu in có nhãn tiếng Việt đầy đủ.
- Gợi ý nhỏ (không trừ điểm): đề nói "ghi rõ đơn vị trong câu in" — hiện chưa có đơn vị (cm, m...). Thêm `cm` vào chuỗi là đủ.
- Cả 3 câu Trung bình đã xong.

## Khó — câu 3 (giờ hành chính, dùng `and` + `or`)

### Lần 1 — 2026-12-29 · `code/29-12-2026/hard-03-3.py`
- Điểm code: 10/10 · Mức hỗ trợ: có gợi ý
- Hiểu: toán tử số học ✅ · so sánh ✅ · logic `and` ✅ · `or` ✅ · `input()` ✅ · f-string ✅
- Nhận xét: `(8 <= gio <= 11) or (13 <= gio <= 17)` đúng, và dùng **so sánh dây chuyền** (`8 <= gio <= 11`) thay vì viết `gio >= 8 and gio <= 11` — cách viết này gọn hơn, đúng bản chất, không phải may mắn. Ngoặc bao từng khoảng nên đọc là hiểu ngay.
- Đã kiểm 9 input: 7 → `False`, 8 → `True`, 11 → `True`, 12 → `False`, 13 → `True`, 17 → `True`, 18 → `False`, 0 → `False`, 23 → `False`. Đúng toàn bộ, kể cả 4 biên 8/11/13/17.
- Log ghi lần chạy thật của bạn: 5 → `False`, 9 → `True`, đều đúng.
- Mục tiêu `or` chuyển ⏳ → ✅. Còn `not` chưa có bằng chứng vì không bài tập nào trong bài 03 dùng tới.

## Bài học rút ra
- `input()` trả về **chuỗi**: `x * 2` với `x` là chuỗi là **lặp chuỗi**, không phải nhân số. Đã giải thích đúng bản chất ở lần kiểm tra đầu buổi 29-12.
- Thuật ngữ toán cần dứt điểm: tổng (+), hiệu (−), tích (×), **thương (÷)**, thương ≠ thưởng. Đã nhầm cụm này hai lần (Bài 02 câu "hiệu", Bài 03 câu 3).
