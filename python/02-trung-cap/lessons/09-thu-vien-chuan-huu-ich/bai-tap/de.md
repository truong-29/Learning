# Bài 09 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 09
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý: phép thời gian nào hợp lệ, `Counter` khác `defaultdict` ở chỗ nào, `namedtuple` bất biến ra sao, `deque(maxlen=...)` chặn bộ nhớ thế nào. Luôn **đoán trước rồi mới chạy** — nhóm bài này có nhiều chỗ "in ra trông hợp lý nhưng sai". Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Ba cặp, ba số phận.** Viết từng biểu thức ra rồi chạy **từng cái một** (dùng `try/except` để không mất các dòng sau):
   - `date(2026, 3, 15) + timedelta(days=10)`
   - `date(2026, 3, 15) + timedelta(hours=30)`
   - `datetime(2026, 3, 15, 20, 0) - datetime(2026, 3, 15, 6, 30)`
   - `time(22, 0) - time(9, 0)`
   - `timedelta(hours=50)`
   - `timedelta(hours=50).total_seconds() / 3600`
   - Trả lời: những cặp kiểu nào **cộng/trừ được** với nhau, cặp nào không, và dòng nào trong sáu dòng trên **âm thầm cho kết quả mà bạn không mong**? Vì sao `timedelta(hours=50)` in ra `2 days, 2:00:00`? Chạy thêm `.days`, `.seconds` và `total_seconds()/3600` của nó — ba con số đó mỗi cái trả lời một câu hỏi khác nhau, và cái nào **không tồn tại** để trả lời "bao nhiêu giờ"?

2. **Ba chuỗi, một ngày.** Cho:
   ```python
   chuoi = ["2026-11-05", "05/11/2026", "2026-W45-4"]
   ```
   - Chạy `datetime.fromisoformat(s)` cho **từng** chuỗi rồi chia ba chuỗi thành hai nhóm: **parse được** và **bị từ chối**. Đừng đoán số lượng — trên 3.11.9 nhóm thứ hai chỉ có **một** dòng, nên câu hỏi cần trả lời không phải "ba thông báo khác nhau ra sao" mà là "dòng bị từ chối thuộc họ lỗi nào".
   - Chép nguyên văn thông báo lỗi của dòng bị từ chối, rồi so với thông báo bạn nhận được ở `%m/%d/%Y` trong mục 1.4: hai cái **cùng lớp exception** nhưng kể hai chuyện khác nhau — hãy nói rõ mỗi chuyện.
   - Với chuỗi bị từ chối, dùng `strptime` đúng mẫu để đọc được nó.
   - Trả lời: `2026-11-05` và `2026-W45-4` có phải **cùng một ngày** không? Kiểm chứng bằng cách in cả hai object. Đổi ô tuần thành `2026-W45-3` thì lệch bao nhiêu ngày? Nếu một nguồn dữ liệu của bạn ghi kiểu tuần ISO, bạn cần nói gì với người viết nguồn đó?

3. **`Counter` hay `defaultdict`?** Viết **hai** vòng đếm cho cùng dữ liệu:
   ```python
   phong = ["ky_thuat", "ky_thuat", "ban_hang", "ky_thuat", "nha_bao"]
   ```
   - Bản A dùng `Counter`: sau khi đếm, đọc thêm `c["khong_ton_tai"]` rồi in `len(c)` và `"khong_ton_tai" in c`.
   - Bản B dùng `defaultdict(int)`: làm đúng y như vậy — đọc `d["khong_ton_tai"]`, in `len(d)` và `"khong_ton_tai" in d`.
   - Trả lời: hai số `len()` có bằng nhau không? Vì sao? Nếu báo cáo của bạn in "mỗi phòng ban: số lượt", bản nào sẽ xuất hiện một dòng `khong_ton_tai: 0`, và vì sao?

4. **Vòng tròn bốn ô.** Cho:
   ```python
   ma_lo = ["L01", "L02", "L03", "L04", "L05", "L06"]
   ```
   - Đưa lần lượt vào `deque(maxlen=4)` bằng một vòng `for`, in `deque` **sau mỗi lần** `append`.
   - Thử ba việc và chép nguyên văn kết quả/thông báo lỗi: `d[0]`, `d[0:2]`, `d + ["L07"]`.
   - Trả lời: ở thời điểm cuối, hai mã nào đã bị đẩy ra? Muốn có danh sách để sắp xếp thì làm một bước gì? Vì sao `maxlen=4` là một **hứa hẹn về bộ nhớ** chứ không chỉ là một tiện ích (gợi ý: Bài 07 mục 1.7)?

5. **Bản ghi cứng đầu.** Cho:
   ```python
   from collections import namedtuple
   Phieu = namedtuple("Phieu", ["ma", "so_luong", "don_gia"])
   p = Phieu("A01", 3, 12500)
   ```
   - Gõ ba dòng sau và chép **đúng** thông báo lỗi từng dòng (đừng đoán tên lỗi):
     `p.so_luong = 5` · `p._replace(gia=100)` · `Phieu("A02")`
   - In `p._asdict()`, rồi cho nó qua `json.dumps` (Bài 06) và in lại.
   - Sắp `[Phieu("B", 1, 9), Phieu("A", 2, 9), Phieu("A", 1, 5)]` theo `so_luong` rồi theo `ma` (Bài 02 §1.7) — in kết quả.
   - Trả lời: cái giá của bất biến ở đây là gì, và đổi lại bạn được gì khi **gõ sai tên cột** so với dùng dict?
