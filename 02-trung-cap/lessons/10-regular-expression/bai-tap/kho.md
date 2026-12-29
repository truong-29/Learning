# Bài 10 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 10
> Độ khó: Khó (Hard)

Ba bài đòi **giải thích bằng cơ chế** rồi **chứng minh bằng chạy thử**, không phải "chỉnh cho nó in ra đúng". Đề bài chỉ cho triệu chứng; nguyên nhân là phần của bạn. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Tám kết quả, bốn điều bất ngờ.** Chạy nguyên văn đoạn sau và ghi lại output của chính bạn:
   ```python
   import re
   VAN = "SP-12; 2026-10-05; ma don 'ao, the nhat'"
   print("A:", re.findall(r"\d+", VAN))
   print("B:", re.split(r"[;,]\s*", VAN))
   print("C:", re.split(r"([;,])\s*", VAN))
   print("D:", repr(re.sub(r"(\d)", r"[\1]", "12")))
   print("E:", re.findall(r"(\d)(\d)", "1234"))
   print("F:", re.match(r"\w+", VAN))
   print("G:", re.findall(r"'([^']+)'", VAN))
   print("H:", re.fullmatch(r"\w+", "ma don"))
   ```
   Bốn dòng sau là nơi người ta thường đoán sai. Với **từng** dòng, trả lời ba ý: *Python đã làm gì*, *mảnh nào của mẫu chịu trách nhiệm*, và *muốn được kết quả "như trông đợi" thì mẫu phải viết lại thế nào* (viết lại mẫu, chạy, in kết quả mới):
   - **A**: vì sao ngày `2026-10-05` cho ba phần tử chứ không phải một?
   - **B** và **C**: hai list khác nhau ở đâu, phần tử thừa đến từ đâu, và vì sao `C` dài hơn `B` đúng số lần ngăn cách xuất hiện?
   - **D**: vì sao kết quả là `'[1][2]'` chứ không phải `'[12]'`? Nhóm ở đây được xây lại mỗi lần `sub` nhảy một ký tự — chỗ nào trong mẫu nói lên điều đó?
   - **E**: vì sao `'1234'` (bốn ký tự) chỉ cho **hai** tuple chứ không phải ba?
   - Còn lại: giải thích `F`, `G`, `H` mỗi cái bằng **một** câu, và chọn ra một dòng mà bạn cho là *nguy hiểm nhất* nếu nó xuất hiện trong code validate dữ liệu. Vì sao?
2. **Bộ kiểm tra nhiều định dạng, hai tầng lỗi.** Viết `kiem_tra(dang, chuoi)` với bảng mẫu đặt ở đầu file (dict `{"dang": pattern}`), hỗ trợ **năm** dạng:
   | dạng | ví dụ hợp lệ | ví dụ **không** hợp lệ |
   |---|---|---|
   | `ma_don` | `SP-12`, `SP-2026-0087` | `sp-12`, `SP-12x`, `SP-` |
   | `sdt` | `0912345678`, `0912.345.678`, `0912 345 678` | `912345678`, `091234567`, `0912.345.6789` |
   | `email` | `an@shop.vn`, `binh.x@cong-ty.vn` | `an@`, `@shop.vn`, `a b@shop.vn` |
   | `ngay` | `01/02/2026`, `29/02/2028` | `31/02/2026`, `1/2/2026`, `2026-02-01` |
   | `sothap` | `1.234,50` và `12500` (kiểu Việt: dấu chấm phân tách nghìn, dấu phẩy thập phân) | `1,234.50`, `.5`, `1.2.3` |
   - Hàm phải phân biệt **hai tầng**: *sai hình dạng* (regex không khớp) và *sai giá trị* (khớp hình dạng nhưng vô nghĩa — ngày là nơi duy nhất buộc bạn dùng `datetime`/`date`, Bài 09). Trả về/ raise sao cho người gọi biết được mình rơi vào tầng nào.
   - Định nghĩa **hai** lớp exception của bạn (Bài 03 §1.6), ví dụ một lớp "sai hình dạng" và một lớp "sai giá trị", mỗi lớp mang theo `dang`, `chuoi`, và **mẫu đã dùng**. Với `ngay`, dùng `raise ... from` khi để lỗi của `date` lọt ra (Bài 03 §1.5).
   - Không được để `chuoi` biến thành một phần của **mẫu**: nếu làm thế, `"0[9]12"` từ người dùng sẽ làm gì pattern của bạn? Chạy thử một trường hợp để trả lời, và chỉ ra chỗ nào phải dùng `re.escape` (Bài 10, Lỗi thường gặp số 5).
   - Kiểm chứng: chạy qua **đúng 26 ô mà bảng trên tạo ra** — đếm lại: 11 chuỗi cột "hợp lệ" và 15 chuỗi cột "không hợp lệ". In bảng `dạng | chuỗi | kết quả | tầng lỗi` cho 26 dòng đó. Bảng đó là phần được chấm.
   - Trả lời: `sdt` và `email` của bạn có **chấp nhận thứ vô nghĩa** không (ví dụ `0000.000.000`, `aaa@bbb`)? Nếu có, đó là lỗi của regex hay của thiết kế, và bạn sửa bằng cách nào mà không biến mẫu thành một khối không đọc được?
3. **Máy đếm từ có hợp đồng.** Viết `dem_tu(van_ban)` trả về `Counter` số lần mỗi từ xuất hiện, trên dữ liệu tiếng Việt có dấu, với các **quyết định thiết kế** sau phải được ghi rõ và kiểm chứng:
   - "Một từ" là gì với: `cà-phê` (gạch nối), `2026-10-05` (số-and-gạch), `SP-12`, `áo,` (dấu phẩy dính liền), `"đừng"` (trong ngoặc kép)? Chọn một hợp đồng, viết thành chú thích, và chứng minh bằng chính các chuỗi đó.
   - Hoa/thường: `Counter` của `["Áo", "áo", "ÁO"]` phải ra `{'áo': 3}`. Làm bằng `str.lower()` hay bằng `re.IGNORECASE`? Chạy cả hai cách trên tiếng Việt và chỉ ra chỗ chúng **không** giống nhau (gợi ý: `str.lower()` đổi thông tin gì mà regex không đổi).
   - Dạng Unicode: chuẩn hóa NFC ở cửa đọc (Bài 10 mục 1.11). Chứng minh bằng cách cho vào hai bản NFC và NFD của cùng một đoạn, rồi in `len(counter)` của từng bản — nếu hai con số khác nhau thì máy đếm của bạn chưa đạt.
   - Không được dùng `re.ASCII` (vì sao đã đo ở Lỗi thường gặp số 7).
   - Cuối cùng, so với cách không regex: `Counter(van_ban.lower().split())` trên cùng dữ liệu. Đếm xem hai cách khác nhau ở **những từ nào**, và nói bằng một câu vì sao cách `split()` vẫn có thể là lựa chọn đúng trong một dự án cụ thể.
