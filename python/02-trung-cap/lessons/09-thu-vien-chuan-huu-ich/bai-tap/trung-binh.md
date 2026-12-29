# Bài 09 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 09
> Độ khó: Trung bình (Medium)

Ba bài dưới đây phối hợp **hai đến ba** thứ đã học ở bài này với nhau (và với Bài 02, Bài 03, Bài 06, Bài 07). Điểm chấm không phải "ra con số", mà là **bạn nói được luật mình đã chọn** và **kiểm chứng luật đó bằng chạy thử**. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Giờ công, và một dòng nghi ngờ.** Cho:
   ```python
   CONG = [
       ("An",   "01/10/2026 08:00", "01/10/2026 17:00"),
       ("Binh", "01/10/2026 17:00", "02/10/2026 01:30"),
       ("An",   "02/10/2026 08:00", "02/10/2026 12:00"),
       ("Chi",  "10/01/2026 08:00", "10/01/2026 16:00"),
   ]
   ```
   - Khai báo **rõ** mẫu bạn dùng (`%d/%m/%Y %H:%M` hay `%m/%d/%Y %H:%M`) rồi tính giờ công mỗi người bằng `Counter`. Chạy và in `most_common()`.
   - Ca của Binh vắt qua nửa đêm. Nếu ai đó tính "độ dài ca" bằng cách trừ **giờ** cho **giờ** (`time(1,30) - time(17,0)`), chuyện gì xảy ra? Chạy thử và ghi lại thông báo lỗi, rồi nói cách bạn đã tránh nó.
   - Mỗi dòng ở trên có **hai** cột ngày (`vào`, `ra`), không phải một. Với mẫu bạn chọn, **cả hai** cột của dòng "Chi" rơi vào tháng nào, và dòng đó có gì bất thường so với ba dòng kia? (Gợi ý: nhìn dữ liệu, không nhìn code.)
   - Viết một **kiểm tra nghiệp vụ**: nếu ngày đọc được nằm ngoài khoảng mà bảng công này mô tả, `raise ValueError` với thông báo nói rõ **dòng nào** và **vì sao** (Bài 03 §1.4, §1.6). Dòng "Chi" có bị chặn không?
   - Trả lời: nếu đảo sang mẫu kia, tổng giờ của từng người đổi hay không? Chạy để kiểm chứng, và kết luận **một câu** về việc ai phải là người quyết định mẫu ngày.

2. **Một cuộc hẹn, ba cách nhìn.** Cho:
   ```python
   from datetime import datetime, timezone, timedelta
   MUI_VN = timezone(timedelta(hours=7))
   hen = datetime(2026, 3, 8, 9, 0, tzinfo=MUI_VN)
   ```
   - In `hen` và `hen.astimezone(timezone.utc)`. Hai dòng này có phải **cùng một khoảnh khắc** không — bạn biết chắc bằng cách nào chứ không phải bằng cách nhìn số?
   - Dùng `ZoneInfo` (venv của bạn cần `tzdata` — Bài 05 §1.8, Bài 09 mục 1.6) để in cuộc hẹn đó ở `America/New_York` và `Europe/London`, kèm `tzname()` của mỗi bên. Ngày hiển thị ở New York có **trùng ngày** với Hà Nội không?
   - Ngược lại: `gio_ny = datetime(2026, 3, 8, 9, 0, tzinfo=ZoneInfo("America/New_York"))`. In `gio_ny.astimezone(timezone.utc)` và `gio_ny.replace(tzinfo=timezone.utc)`. Sai lệch bao nhiêu giờ, và dòng nào là **sai**? Giải thích bằng mục 1.6.
   - Giờ chồng nhau: `mu = datetime(2026, 11, 1, 1, 30, tzinfo=ZoneInfo("America/New_York"))`. In `mu.utcoffset()`, `mu.tzname()`, rồi bản `mu.replace(fold=1)`. Cuối cùng chạy **hai phép so sánh** này và chép kết quả:
     - `mu == mu.replace(fold=1)`
     - `mu.astimezone(timezone.utc) == mu.replace(fold=1).astimezone(timezone.utc)`
   - Trả lời: hai kết quả đó có mâu thuẫn không? Rút ra **một quy tắc làm việc** để không bao giờ nhầm "cùng khoảnh khắc" với "cùng chữ hiển thị".

3. **Chia tuần, và cái giá của một dấu `[]`.** Cho:
   ```python
   ngay_truc = ["2026-10-01", "2026-10-04", "2026-10-05", "2026-10-11", "2026-10-12"]
   ```
   - Đổi mỗi chuỗi thành `date`, rồi tính **thứ Hai của tuần chứa nó** bằng `d - timedelta(days=d.weekday())`. In mỗi ngày kèm `weekday()` và thứ tự tương ứng trong `["T2","T3","T4","T5","T6","T7","CN"]`.
   - Đếm số ca theo tuần bằng `Counter` — không được có dòng nào `= 0`.
   - Bây giờ viết lại bằng `defaultdict(list)` để **gom** (không chỉ đếm) các ngày vào từng tuần. Trong bản `defaultdict`, hãy cố tình dùng `[]` để "thử" xem một tuần chưa có trong danh sách (ví dụ tuần của `2026-12-25`) rồi in `len()`. So với `Counter` cùng phép thử đó.
   - Lấy **ba tuần gần nhất** bằng `itertools.islice` trên một iterator đã sắp, và nói vì sao `islice` ở đây không tiết kiệm được gì so với `sorted(...)[-3:]`.
   - Trả lời: nếu đổi dữ liệu thành 50.000 ngày, cách nào (`Counter` theo tuần / `defaultdict(list)` / `groupby` trên dữ liệu đã sắp) giữ bộ nhớ nhỏ nhất, và bạn **chứng minh** điều đó bằng gì mà không cần đo thời gian?
