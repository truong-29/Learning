# Bài 06 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 06
> Độ khó: Trung bình (Medium)

Ba bài phối hợp JSON/CSV với Bài 01 (comprehension), Bài 02 (`sorted(key=)`), Bài 03 (tách nhánh lỗi) và Bài 04 (class). Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Class của bạn đi qua JSON rồi trở về.** Xây class `GhiChu` theo Bài 04:
   - có `@property noi_dung` **từ chối** chuỗi rỗng và chuỗi chỉ toàn khoảng trắng (`ValueError`);
   - có `to_dict()` và một cách dựng lại từ dict — dùng `@staticmethod` hoặc `@classmethod` (chú thích ở mục 1.6 giải thích hai cái khác nhau thế nào);
   - dữ liệu thử: ba ghi chú, trong đó có một ghi chú chứa dấu tiếng Việt.
   - Ghi danh sách đó ra `ghi_chu.json` rồi đọc lại thành **danh sách object**, và in `repr`/`str` của object đầu tiên (dùng `__repr__` của Bài 04).
   - Kiểm chứng round-trip bằng cách so sánh **dữ liệu**, không so object: nếu bạn muốn `g1 == g2` chạy đúng khi hai object cùng nội dung, cần thêm gì (Bài 04 đã nói về một cái giá của `__eq__`)?
   - Trả lời 2 câu: (1) nếu hàm dựng-từ-dict gán thẳng vào `self._noi_dung` thay vì đi qua thuộc tính công khai, chuyện gì xảy ra với quy tắc cấm chuỗi rỗng? (2) Nếu file chứa một ghi chú **rỗng**, người dùng của hàm đó nhận lỗi nào, và bạn muốn họ nhận lỗi gì?

2. **CSV → JSON Lines, kèm hồ sơ lỗi.** Cho file dữ liệu bán hàng (bạn tự tạo để thử), trong đó có ít nhất:
   - một dòng thiếu cột `so_luong`;
   - một dòng có `so_luong` không phải số;
   - một dòng có `ghi_chu` **chứa dấu phẩy** (thử thách về quoting — hãy tạo nó bằng `csv.writer`, không ghép chuỗi thủ công);
   - một dòng hoàn toàn bình thường.
   Viết hàm `chuyen_dong(ten_file)` trả về **hai** danh sách: bản ghi hợp lệ và thông báo lỗi (mỗi thông báo có **số dòng**). Yêu cầu:
   - không dùng `except Exception`; họ thiếu file và họ nội dung phải đi hai nhánh khác nhau;
   - mỗi bản ghi hợp lệ là dict có `ten`, `so_luong` (kiểu `int`), `ghi_chu`;
   - ghi kết quả ra `sach.jsonl`: mỗi dòng một object hợp lệ, dùng `ensure_ascii=False`;
   - đọc lại `sach.jsonl` từng dòng và in tổng `so_luong`.
   - Ghi chú 3–4 câu: vì sao dòng chứa dấu phẩy vẫn còn nguyên sau một vòng ghi–đọc, và chỗ nào trong code bảo vệ nó?

3. **Cùng dữ liệu, khác kiểu.** Cho hai nguồn mô tả cùng ba đơn hàng:
   ```python
   import json

   tu_json = json.loads('[{"ma": "H1", "tien": 30}, {"ma": "H2", "tien": 12}, {"ma": "H3", "tien": 7}]')

   tu_csv_dinh = '''ma,tien
   H3,7
   H1,30
   H2,12
   '''
   ```
   - Ghi `tu_csv_dinh` ra file `don.csv` (đúng bộ đôi tham số đã học ở mục 1.7), rồi đọc file đó bằng `csv.DictReader`.
   - In kết quả so sánh trực tiếp `tu_csv == tu_json`. Giải thích **hai** lý do độc lập khiến nó cho `False`, mỗi lý do thuộc một nguyên nhân khác nhau (một cái về kiểu, một cái về thứ tự).
   - Chuẩn hóa để `==` trả về `True`, bằng cách dựng **một hàm chuẩn hóa** dùng cho cả hai nguồn. Kiểm chứng lại bằng cách in `type(...)` của một ô sau chuẩn hóa.
   - Ghi chú: nếu ngày mai JSON gửi `tien` dưới dạng chuỗi `"30"`, hàm chuẩn hóa của bạn có cứu được phép so sánh không, và ai nên là người phát hiện ra chuyện đó?
