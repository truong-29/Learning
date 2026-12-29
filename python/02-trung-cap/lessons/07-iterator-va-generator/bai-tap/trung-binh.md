# Bài 07 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 07
> Độ khó: Trung bình (Medium)

Ba bài ghép iterator protocol, pipeline generator và cách `read()` cắt dữ liệu. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Hai chiếc máy đếm.** Viết hai class:
   - `DemMotLuot(den)`: `__init__` cất trạng thái duyệt, `__iter__` trả `self`, `__next__` raise `StopIteration` khi hết;
   - `DemDuocLuot(den)`: chỉ có `__init__` và `__iter__`, mà `__iter__` là một generator function sinh ra `1..den`.
   Chạy trên mỗi class **cùng một dãy phép**: `sum(obj)`, rồi `list(obj)`, rồi `for x in obj: print(x)`.
   - Ghi lại 6 kết quả và giải thích từng cái bằng một câu.
   - Trả lời: cái nào hợp để gọi là "container", cái nào là "một lượt đọc"? Nếu người dùng của bạn viết `sum(d)` rồi `for x in d`, bạn buộc phải chọn cách nào — và vì sao?
   - Với `DemMotLuot`, một người dùng than "số học sai": `sum(d)` cho 6, `sum(d)` lần hai cho 0. Bạn sẽ nói gì với họ, và đổi gì trong **tài liệu dùng** (chứ không chỉ trong code)?

2. **Ba tầng, một lượt, không sửa dữ liệu gốc.** Cho:
   ```python
   hoa_don = [
       {"khu": "nam", "tien": "120", "da_xu_ly": True},
       {"khu": "bac", "tien": "abc", "da_xu_ly": True},
       {"khu": "nam", "tien": "80", "da_xu_ly": False},
       {"khu": "nam", "tien": "300", "da_xu_ly": True},
       {"khu": "bac", "tien": "10", "da_xu_ly": True},
   ]
   ```
   Viết ba generator function nối được với nhau:
   - `da_xong(chuoi_bam)`: chỉ giữ bản ghi `da_xu_ly` là `True`;
   - `doi_tien(chuoi_bam)`: mỗi bản ghi đi vào phải được đổi `tien` sang `int`; ô đổi không được thì **nhả ra một thông báo lỗi** (một chuỗi, hoặc một cặp — tùy bạn thiết kế) và không được làm pipeline chết;
   - `ghi_chec(chuoi_bam)`: sinh ra bản ghi **mới** có thêm `"chec"` bằng 5% của `tien`, **không** được làm thay đổi dict trong `hoa_don`.
   - Tính tổng `tien` theo khu bằng **đúng một lượt** duyệt pipeline, và in kết quả lỗi đã thu được.
   - Kiểm chứng hai điều bằng in ấn: (1) trước khi bạn lấy phần tử đầu tiên, không có `doi_tien` nào chạy; (2) `hoa_don` gốc còn nguyên — in `hoa_don[0]` sau khi pipeline đã chạy xong.
   - Trả lời: nếu ai đó gọi pipeline **hai lần** trên cùng một object thì sao, và bạn sẽ tổ chức code thế nào để người dùng không té?

3. **Cắt theo lô, và cái giá của nó.** Tạo file rồi đọc theo lô:
   ```python
   with open("tho.txt", "w", encoding="utf-8") as f:
       f.write("Phở Ế abc\nhang hai dai\n")

   with open("tho.txt", encoding="utf-8") as f:
       lo = list(iter(lambda: f.read(4), ""))
   print(lo)
   ```
   - Chạy và ghi lại kết quả. Lô đầu chứa **4 ký tự** (`'Phở '`), nhưng bốn ký tự đó chiếm **6 byte** khi lưu ở UTF-8 — vì `ở` và `Ế` mỗi chữ cần 3 byte. Cùng phép so sánh trên **cả dòng đầu**: 9 ký tự nhưng 13 byte. Vì sao `read(4)` đếm theo **ký tự** mà không theo byte? (Bài 06 mục 1.4 đã cho thấy dấu tiếng Việt bị đổi thành `\u1EBE` khi ghi JSON — cùng một bài học: văn bản và byte không phải cùng một thứ.)
   - Số byte của **cả file** còn phụ thuộc ký tự xuống dòng, nên đừng coi nó là một hằng số: trên Windows (dòng kết thúc `\r\n`) file này là **29 byte**, trên các hệ dùng `\n` là **27 byte**. Điều đó ảnh hưởng gì tới việc bạn ghép các lô lại thành dòng?
   - Đọc lô bằng 4 ký tự rồi ghép lại thành từng **dòng hoàn chỉnh**: viết hàm `dong_tu_lo(ten_file, kich_co_lo)` trả về một generator các dòng (không tính ký tự xuống dòng trong nội dung dòng). Không dùng `readlines()`.
   - Kiểm chứng: viết thêm hàm `doc_bang_for(ten_file)` đọc bằng `for dong in f` (cách của Bài 10, Track 01) và bỏ ký tự xuống dòng. Hai danh sách kết quả phải **bằng nhau**. Với `kich_co_lo` bằng 1, 4 và 100, phép kiểm chứng còn đúng không?
   - Trả lời 2 câu: lô **cắt đôi** thứ gì, và bạn giữ lại bao nhiêu dữ liệu giữa hai lô? Khi nào bộ nhớ của hàm bạn vượt quá `kich_co_lo`?
