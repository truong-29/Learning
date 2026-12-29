# Bài 10 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 10
> Độ khó: Trung bình (Medium)

Ba bài ghép `re` với dữ liệu thật và với các bài trước (Bài 06 dict/JSON, Bài 09 `datetime`/`Counter`, Bài 03 lỗi nghiệp vụ). Điểm chấm là **phân loại được lỗi** và **chứng minh bằng con số**, không phải "có in ra gì đó". Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Hình dạng đúng chưa chắc là giá trị đúng.** Cho:
   ```python
   ngay = ["01/02/2026", "31/02/2026", "1/2/2026", "2026-02-01", "30/02/2026", "32/01/2026"]
   ```
   - Viết một mẫu `fullmatch` chấp nhận đúng dạng `dd/mm/yyyy` (hai chữ số cho ngày và tháng). Chạy trên sáu chuỗi và ghi lại list kết quả.
   - Với những chuỗi **qua được** mẫu, dựng `date` thật (Bài 09 §1.2–1.3) để kiểm tra giá trị. Chỗ nào mẫu nói "đúng" mà `date` nói "sai"? Chép nguyên văn thông báo lỗi.
   - Phân loại sáu chuỗi thành ba nhóm: *sai hình dạng*, *đúng hình dạng nhưng vô nghĩa*, *hợp lệ*. Bảng phân loại là phần được chấm.
   - Trả lời: (a) có nên để `ValueError` của `date` lọt ra ngoài, hay bắt và đổi thành thông báo của bạn? Vì sao, theo Bài 03 §1.5–1.6. (b) Nếu ai đó đưa `"1/2/2026"`, bạn **nới mẫu** hay **từ chối**? Nêu hậu quả của từng lựa chọn với dữ liệu đã lưu trước đó.
2. **Trích biên lai một dòng.** Cho:
   ```python
   BIEN_LAI = """MA:SP-12; SL:3; DG:12500
   MA:SP-7; SL:10; DG:9000
   MA:SP-99; SL:; DG:5000
   SL:2; DG:8000
   MA:SP-5; SL:4; DG:15000; GHI:khuyen mai
   """
   ```
   - Viết **một** pattern có nhóm **có tên** để lấy `ma`, `sl`, `dg` từ một dòng, và dùng `finditer`/`search` cho từng dòng. Dòng nào không khớp thì **giữ lại kèm số dòng và nguyên văn** (đừng in lời khuyên, đừng `pass`).
   - Tính thành tiền `sl * dg` cho các dòng hợp lệ. Dòng thứ ba (`SL:` trống) cho bạn kết quả kiểu gì? Chạy thử và đọc lỗi.
   - Gom kết quả vào `Counter` theo `ma` và vào `defaultdict(list)` theo **độ dài phần số của mã** — dữ liệu trên chỉ có hai loại: `SP-5`/`SP-7` (một chữ số) và `SP-12`/`SP-99` (hai chữ số) — dùng lại công cụ Bài 09.
   - Trả lời: vì sao `sl` ở dòng 3 **không phải** `0` mà là `None`/chuỗi rỗng? Kiểm chứng bằng cách in `repr(...)` của từng nhóm. Nếu nghiệp vụ của bạn coi "trống" là `0`, quyết định đó nên đặt ở đâu: trong mẫu, hay sau mẫu?
3. **Che thông tin cá nhân, có kiểm soát.** Cho:
   ```python
   VAN_BAN = """Khach A: 0912.345.678, mail an@shop.vn, CCCD 079123456789
   Khach B: 0903 111 222, mail binh.x@cong-ty.vn, không có CCCD
   Dong nay khong co gi can che: 12:30 va 2026-10-05
   """
   ```
   - Che số điện thoại và CCCD bằng **hai** pattern riêng; email chỉ che phần tên (`an@…` → `***@shop.vn`).
   - Yêu cầu: vẫn giữ lại **3 chữ số cuối** của số điện thoại để người đọc nhận ra khách. Muốn vậy, chuỗi thay thế phải là template có nhóm (`\g<…>`) hoặc một **hàm** đưa vào `sub` — chọn một và giải thích vì sao chọn.
   - Chứng minh **không che quá mức** bằng con số, không bằng mắt: đếm tổng số ký tự số trong `VAN_BAN` trước và sau khi che, và đếm số `@`. Hai cặp số đó nói lên điều gì, và điều gì **không** nói lên?
   - Bẫy có chủ đích, ba bước: chạy `r"\d[\d. -]+\d"` trên `VAN_BAN` (ghi lại bốn kết quả — có một kết quả **không** phải thông tin cá nhân); đổi thành `r"\d.+\d"` rồi chạy tiếp; cuối cùng thêm `re.DOTALL`. Ba bước cho ba độ hỏng khác nhau — hãy mô tả mỗi độ hỏng bằng một câu (gợi ý: mục 1.7, mục 1.8).
   - Trả lời: nếu văn bản ở dạng NFD (Bài 10 mục 1.11) thì các pattern của bạn còn nguyên vẹn không? Kiểm chứng bằng `unicodedata.normalize` trên chính `VAN_BAN`.
