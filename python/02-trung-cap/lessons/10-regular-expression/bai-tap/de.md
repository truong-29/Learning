# Bài 10 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 10
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý: ba hàm khởi đầu, `\w` với tiếng Việt, hình dạng kết quả của `findall`, tính tham ăn của `.*`, và `split`. Với các bài "đoán trước", hãy viết đáp án ra giấy **trước khi chạy** — nhóm này chỉ có giá trị nếu bạn bị bất ngờ. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Ba hàm, một mẫu.** Cho:
   ```python
   import re
   mau = r"\d{3}-\d{4}"
   chuoi = ["khong co so", "456-7890", "abc 456-7890 xyz", "456-7890-1"]
   ```
   - Không chạy: điền bảng **4 dòng × 3 cột** (`search` / `match` / `fullmatch`) bằng `True`/`False` bạn đoán.
   - Chạy để kiểm tra (gợi ý một dòng: `[bool(re.<ham>(mau, s)) for s in chuoi]`), rồi sửa bảng.
   - Trả lời: dòng nào chứng minh `match` **không** giống `fullmatch`? Dòng nào chứng minh `search` có thể trả về `True` cho một chuỗi **không hợp lệ** về nghiệp vụ?
2. **Tiếng Việt và cờ `ASCII`.** Cho:
   ```python
   import re
   cau = "Học viên lớp B đếm: áo 3, quần 2, mũ 1 cái."
   ```
   - In `re.findall(r"\w+", cau)` và `re.findall(r"\w+", cau, re.ASCII)`. Đếm số phần tử mỗi list.
   - Cho mỗi list vào `Counter` (Bài 09) và in `most_common(3)` của **hai** bản.
   - Trả lời: vì sao bản `re.ASCII` cho ra "từ" là `H` và phần tử phổ biến nhất thay đổi? Nếu bạn định đếm "sản phẩm được nhắc tới mấy lần", bản nào vô dụng, và vì sao?
3. **Ba hình dạng của `findall`.** Cho:
   ```python
   import re
   text = "SP-12 34,SP-56 78"
   ba_mau = [r"SP-\d\d \d\d", r"(SP-\d\d) (\d\d)", r"(?:SP-)(\d\d) (\d\d)"]
   ```
   - Chạy `findall` cho cả ba mẫu **trước khi** đọc tiếp: ghi lại **kiểu** của phần tử đầu tiên (`str` hay `tuple`) và độ dài list.
   - Trả lời: vì sao thêm `(` `)` lại đổi cả **hình dạng** kết quả? Trong ba mẫu trên, không mẫu nào cho `['SP-12', 'SP-56']` (list hai chuỗi, mỗi chuỗi là mã đầy đủ) — hãy **sửa một mẫu** để được đúng kết quả đó, và nói bạn đổi gì. Chạy để kiểm chứng.
4. **Thẻ và tính tham ăn.** Cho:
   ```python
   import re
   dong = "<b>a</b> <b>b</b>"
   ```
   - Ba mẫu: `r"<b>.*</b>"`, `r"<b>.*?</b>"`, `r"<b>[^<]*</b>"`. Chạy cả ba và ghi kết quả.
   - Trả lời: hai mẫu sau cho cùng kết quả — nhưng chúng nói gì với người đọc **khác nhau**? Hãy thêm vào `dong` một nội dung mà hai mẫu đó **không** còn cho cùng kết quả (ví dụ dấu `<` bên trong thẻ), chạy và trình bày kết quả.
5. **`split` hai bộ ngăn cách.** Cho:
   ```python
   import re
   truong = "ao, quan;  mu,hat  quan"
   ```
   - Tách bằng `re.split(r"[;,\s]+", truong)` và bằng `re.split(r"([;,\s]+)", truong)`. In cả hai kết quả và độ dài.
   - Trả lời: list thứ hai **dài hơn bao nhiêu**, và phần tử thừa là gì? Nếu bạn `.strip()` từng phần tử của list thứ hai thì kết quả có "trông đúng" không, và còn lại vấn đề gì?
   - Câu mở rộng (không bắt buộc): `",a,"` cho gì với mỗi cách? So với `"a,,b".split(",")` của `str`.
