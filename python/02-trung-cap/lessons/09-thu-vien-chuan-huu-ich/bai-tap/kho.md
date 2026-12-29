# Bài 09 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 09
> Độ khó: Khó (Hard)

Độ khó ở đây đến từ **chẩn đoán**, **quyết định thiết kế** và **ranh giới bộ nhớ** — không từ lượng gõ. Ba bài đều cho dữ liệu nhỏ để bạn chạy được trong một phút; điều được chấm là bảng ghi chép và lập luận của bạn. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Ba triệu chứng, ba vòng sửa.** Cho file `thong_ke.py` sau (nguyên văn, chưa sửa gì):
   ```python
   from collections import defaultdict
   from datetime import datetime
   from itertools import groupby

   DONG = [
       ("An",   "2026-10-01T20:00", "2026-10-02T06:00"),
       ("Binh", "2026-10-02T06:00", "2026-10-02T14:00"),
       ("Chi",  "2026-10-03T08:00", "2026-10-03T16:00"),
       ("An",   "2026-10-02T14:00+07:00", "2026-10-02T20:00+07:00"),
   ]

   def doc(dong):
       return [(nv, datetime.fromisoformat(v), datetime.fromisoformat(r)) for nv, v, r in dong]

   ghi = doc(DONG)

   gio = defaultdict(float)
   for nv, v, r in sorted(ghi, key=lambda x: x[1]):
       gio[nv] += (r - v).total_seconds() / 3600

   if gio["Du_phong"]:
       print("co Du_phong")
   print(dict(gio))

   for ngay, nhom in groupby(ghi, key=lambda x: x[1].date()):
       print(ngay, len(list(nhom)))
   ```
   Chạy và ghi lại theo **từng vòng**; mỗi vòng chỉ sửa **một** chỗ, rồi chạy lại toàn bộ file (đây là phần được chấm, không phải file cuối):
   - **Vòng 1:** chép nguyên văn thông báo lỗi. Lỗi xảy ra ở dòng nào, và hai object bị đem ra so là ai?
   - **Vòng 2:** sau một chỗ sửa, bảng giờ công in ra **mấy** người? So với `DONG` thì dư/thiếu bao nhiêu, và dòng nào trong file tạo ra chỗ dư đó?
   - **Vòng 3:** các dòng in theo ngày xuất hiện thế nào — có ngày nào lặp lại không, và vì sao `groupby` lại cắt như vậy dù dữ liệu không thiếu dòng nào?
   - Khi cả ba đã sửa, kết quả phải là: `{'An': 16.0, 'Binh': 8.0, 'Chi': 8.0}` và ba dòng ngày `2026-10-01 1`, `2026-10-02 2`, `2026-10-03 1`. Chạy để kiểm chứng bạn đã đạt.
   - Trả lời ba câu: (a) triệu chứng nào **dừng** chương trình, triệu chứng nào chỉ **làm sai số liệu**? (b) Một trong ba lỗi biến mất **chỉ vì đổi một kiểu dữ liệu** — lỗi nào, và đổi thành gì? (c) Vì sao không lỗi nào trong ba lỗi bị `except` của Bài 03 bắt được?

2. **Bảng công có chính sách.** Viết `bang_cong(dong, thang)` với các **ràng buộc** sau; mỗi ràng buộc là một quyết định bạn phải tự chọn rồi ghi thành một dòng chú thích ngắn trong code để người đọc sau biết luật:
   - Dòng dữ liệu vào có **hai** kiểu ngày lẫn lộn: `"2026-10-01T20:00"` (ISO, không ghi múi) và `"01/10/2026 20:00"` (ngày/tháng/năm). Một hàm đọc duy nhất phải chấp nhận đúng hai kiểu đó; kiểu khác là **lỗi nghiệp vụ**.
   - Múi giờ: khai báo một `timezone` cố định duy nhất cho toàn bảng. Không được để `tzinfo=None` lọt ra khỏi hàm đọc.
   - Một số dòng có `ra` **trước** `vao` (người ghi quên đổi ngày). `timedelta` âm là lúc bạn phải ra luật: hoặc `raise`, hoặc coi là ca xuyên đêm. Chạy thử `datetime(2026, 10, 2, 6) - datetime(2026, 10, 2, 20)` và chép lại cả `repr` lẫn `total_seconds()` — hai con số đó buộc bạn viết luật bằng **phút**, không bằng giờ.
   - Trả về **ba** thứ: tổng giờ mỗi người (`Counter`), số ca mỗi tuần (tuần tính từ thứ Hai — mục 1.2 vừa đo xong `weekday()`, và Trung bình 3 là bản luyện riêng chỗ này), và danh sách dòng bị loại kèm **lý do** (không phải danh sách dòng hợp lệ).
   - Bộ nhớ: mỗi người chỉ giữ **3 ca gần nhất** (`deque(maxlen=3)`); không được có container nào lớn lên theo số dòng **ngoài** các thứ bị chặn bởi số người/số tuần.
   - Lỗi: định nghĩa một lớp exception riêng (Bài 03 §1.6 — lỗi của bạn phải mang tên của bạn) và đưa **mã dòng** cùng **chuỗi gốc** vào chính thông báo raise, như §1.6 đã làm với giá trị phạm luật; dùng `raise ... from` (Bài 03 §1.5) khi để `ValueError` của `strptime` lọt ra ngoài.
   - Kiểm chứng: chạy với `DONG` gồm 4 dòng tốt + 2 dòng hỏng (một dòng sai kiểu ngày, một dòng `ra < vao`). In bảng kết quả. Trả lời: vì sao hàm trả về "dòng bị loại + lý do" thay vì chỉ in lời warning ra màn hình, và người dùng nào của hàm này sẽ đọc danh sách đó?
   - Mở rộng có chủ đích: nếu sang tháng sau là tháng **2**, luật "cùng số ngày" của mục 1.2 hỏng ở dòng nào? [Lỗi thường gặp](../3-loi-thuong-gap.md) số 1 giải quyết bằng `calendar.monthrange`; ở đây hãy sửa mà **không dùng** `calendar` — mục đích không phải là khoe mẹo, mà là nói ra được bạn đang phải tự tính cái gì (số ngày của tháng đích, và năm nhuận).Viết xong code thì dùng chính `calendar.monthrange` để **đối chứng** kết quả của hàm bạn.

3. **Một lượt, và ranh giới của nó.** Cho một dòng dữ liệu lớn **không được phép** dựng thành list:
   ```python
   def nguon():
       """Mô phỏng stream: mỗi dòng là một ca trực; ngày lặp vòng nên KHÔNG theo thứ tự thời gian."""
       for i in range(10000):
           ngay = 1 + (i % 25)
           gio = 6 + (i % 12)
           yield {"thang": 10, "ngay": ngay, "vao": gio,
                  "ra": gio + 8, "nv": "An" if i % 3 else "Binh"}
   ```
   Bốn kết quả cần tính: (A) tổng giờ lũy kế của toàn stream; (B) số ca theo **người**; (C) số ca theo **tuần**; (D) khoảng nghỉ dài nhất giữa hai ca liên tiếp **của cùng một người**.
   - Đọc kỹ `nguon()` trước khi code: thứ tự `ngay` thế nào, và có dòng mà `ra` **vượt 24 giờ**. Bạn xử lý chuyện đó ở tầng nào — ghi luật bằng một dòng chú thích.
   - Với mỗi cái, trả lời **trước khi code**: cần bao nhiêu bộ nhớ khi stream có 10 triệu dòng — không đổi, đổi theo số dòng, hay đổi theo số **nhãn**?
   - Code phần làm được **trong một lượt duyệt** (một `for` trên `nguon()`). Dùng `nonlocal` (Bài 08 §1.3) hoặc một list đếm để chứng minh `nguon()` chỉ bị chạm **đúng một lần**, và in số dòng đã đọc.
   - Phần (C): nếu bạn định `sorted(...)` rồi `groupby`, bạn vừa dựng lại cả stream. Nói cho được **hai** lựa chọn còn lại và đánh đổi của từng cái.
   - Phần (D): `pairwise` ở đây cần điều kiện gì ở dữ liệu vào để kết quả có nghĩa (gợi ý: mục 1.11, luật 1)? Nếu `nguon()` **không** bảo đảm điều kiện đó thì bạn phải làm gì, và chi phí thật là gì?
   - Trả lời: gọi pipeline **hai lần** trên cùng một object `nguon()` thì gì xảy ra ở lần hai? Chạy thử để xác nhận, và nêu một cách thiết kế để người dùng gọi hàm của bạn **không** tự bắn vào chân (không cần viết code đầy đủ cách đó — chỉ nêu và vì sao).
