# Bài 04 — Bài tập

> Track: Nâng cao (Advanced) · Bài 04
> Độ khó: Khó (Hard)

Ba bài sau chấm **thiết kế và bất biến**: một stack phải trả lời thêm một câu hỏi mà không chậm đi; một bảng băm phải cho phép **xóa** mà không phá vỡ điều tra cứu đang dựa vào; và một cấu trúc phải trả lời **hai** câu hỏi trái ngược nhau trên dữ liệu đổi từng phút. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Stack có kèm câu hỏi "nhỏ nhất lúc này là bao nhiêu".** Xây `Ngan` với **ba** thao tác: `them(x)`, `lay()`, và `nho_nhat()` — cả ba phải `O(1)` theo **nghĩa của Bài 01** (không phải "nhanh trên dữ liệu nhỏ").
   - Chuỗi thao tác chuẩn để nghiệm thu (giá trị `nho_nhat()` do **định nghĩa** "min của nội dung stack hiện tại", không phụ thuộc cách bạn cài đặt):
     ```text
     them 5, them 3, nho_nhat -> 3
     them 8, nho_nhat         -> 3
     lay,    nho_nhat         -> 3
     lay,    nho_nhat         -> 5
     lay                      -> stack rong
     ```
     Máy soạn bài (bản cài đặt tham chiếu bằng `min(STK)` trực tiếp): `3`, `3`, `3`, `5` đúng theo bảng trên.
   - Viết **bất biến** của cấu trúc phụ bạn giữ, dạng "ở mọi thời điểm, phần tử đang ở đỉnh của … là min của …". Test của bạn phải chứng minh được bất biến đó, không chỉ chứng minh bốn con số trên.
   - Phương án "chỉ giữ **một** biến `min_hien_tai`" trông rất rẻ: `lay()` khi `min_hien_tai == x` thì biến đó còn đúng không? Cho một ví dụ ba số chứng minh nó sai, rồi chỉ ra **thứ tự** thao tác ngắn nhất làm nó sai.
   - So hai bản: (a) stack chính + stack phụ song song; (b) một stack duy nhất chứa cặp `(gia_tri, min_tren_dinh)`. Cùng chi phí thời gian, khác nhau ở **số object được tạo** và ở độ dễ đọc của `lay()`. Bạn ship bản nào, và nói rõ đánh đổi bằng **một** câu.
   - Mở rộng (phần khó nhất): thêm `lon_nhat()` cũng `O(1)`. Chi phí bộ nhớ của bạn giờ là gì theo `n`? Nếu người dùng đòi cả `thong_ke()` (min, max, trung bình) thì có thao tác nào bắt buộc thành `O(n)` không — và trung bình **của stack** có phải thứ mà `nho_nhat()` học được không?

2. **Bảng băm phải biết xóa.** Bắt đầu từ `BangBaTam` ở mục 1.7 (chuỗi bucket, `dat`, `lay`) và thêm `xoa(k)`.
   - Hai chiến lược: **(A) rút gọn chuỗi** — tìm rồi `pop` phần tử khỏi list của bucket; **(B) đánh dấu** — thay phần tử đó bằng một "mồ" (marker). Máy soạn bài trên bucket chứa `[('ab','AB'), ('cd','CD'), ('ef','EF')]`:
     - bản (A) sau `xoa("cd")`: `[('ab','AB'), ('ef','EF')]`, và `lay("cd")` raise `KeyError` ✓; chèn tiếp `("gh","GH")` cho `[('ab','AB'), ('ef','EF'), ('gh','GH')]`.
     - bản (B) sau khi đánh dấu `"cd"` rồi chèn `("xy","XY")`: `[('ab','AB'), (None, None), ('ef','EF'), ('xy','XY')]`; `lay("ab")` **vẫn** trả `AB`, `lay("cd")` vẫn `KeyError`. Nhưng `dat("cd", "CD2")` — thay vì **ghi đè** như bản (A) — lại **append**: bucket thành **5** phần tử.
   - Trả lời ba câu bằng lập luận, không bằng chạy thử: (a) vì sao `lay("ab")` còn đúng trong bản (B) trong khi bucket đã dài thêm? (b) bất biến nào của hàm `dat` ("key đã tồn tại thì ghi đè, không thêm bản ghi thứ hai") đã bị phá ở bản (B), và phá ở **dòng nào** trong logic của bạn? (c) nếu người dùng lặp lại "xóa rồi chèn" 1000 lần trên cùng một khóa, chuỗi bucket tăng theo cái gì, và chi phí tra cứu trở thành gì so với bảng mục 1.7?
   - Thiết kế **một quy tắc tái thiết** (rebuild) cho bản (B): khi nào thì gom lại một bucket, khi nào thì gom lại **toàn bộ** bảng? Viết chi phí của mỗi lần tái thiết và chứng minh rằng với quy tắc của bạn, `n` thao tác trộn `dat`/`xoa` vẫn rẻ — dùng đúng lập luận **amortized** mà Bài 01 đã dạy cho `append`, chứ không phải khẳng định "nó nhanh".
   - Tiền đề băm: hàm `len(k) % 8` khiến mọi khóa cùng độ dài nằm cùng bucket. Với dữ liệu là tên file luôn có phần mở rộng 3 ký tự (`.csv`, `.pdf`, `.png`), phát biểu điều gì xảy ra với **`xoa`** chứ không phải với `dat`: độ dài trung bình của chuỗi thay đổi ra sao khi bạn xóa và thêm xen kẽ, và con số nào trong bảng mục 1.7 là hình ảnh gần nhất của tình huống đó?

3. **Một cấu trúc, hai câu hỏi, dữ liệu đổi từng phút.** Bảng điểm thi được cập nhật liên tục và trang web cần trả lời **hai** loại câu hỏi: `hang_cua(ten)` (hạng của một người, phải nhanh) và `top_k(k)` (danh sách k người đầu, trả về theo thứ tự).
   - Ba ứng viên thiết kế:
     - **(i)** một cột điểm giữ **đã sắp** bằng `insort_left` (Bài 03) + một dict `{ten: hang}` dựng lại sau mỗi lần chèn;
     - **(ii)** một list các cặp `(ten, diem)` giữ nguyên thứ tự chèn, mỗi lần hỏi thì `sorted(...)` rồi mới trả lời;
     - **(iii)** `heapq.nlargest(k, ...)` cho `top_k`, kết hợp dict cho `hang_cua`.
   - Đo **số lần dời phần tử** của (i): chèn lần lượt `[88, 48, 87, 94, 30, 48, 84, 78, 16, 52]` vào cột rỗng, máy soạn bài được **30**; với `n = 1000` giá trị `random.Random(4).shuffle(list(range(1000)))`, máy soạn bài được **254 569** (xấp xỉ `n(n−1)/4 = 249 750` — giải thích vì sao là `n²/4` chứ không phải `n²/2`).
   - Trả lời bằng lập luận (phần chấm chính): sau một phép chèn tại chỉ số `i`, có bao nhiêu phần tử trong dict `{ten: hang}` trở nên **sai**? Suy ra chi phí thật của `ghi(...)` ở thiết kế (i), và chỉ ra rằng "mỗi thao tác `O(log n)` vì `bisect` `O(log n)`" là một kết luận **thiếu** — thiếu chỗ nào?
   - Hòa điểm: cột `[94, 88, 87, 84, 78, 52, 48, 48, 30, 16]`. Hai người cùng 48 thì hạng là gì — `7` và `7`, hay `7` và `8`? Chọn một quy tắc, viết nó thành docstring, và cho biết quy tắc đó có **phụ thuộc thứ tự chèn** không (đọc lại mục 1.7 Bài 03 về tính ổn định để trả lời).
   - Cập nhật điểm: `ghi("An", diem_moi)` khi `An` đã có điểm cũ. Với thiết kế (i), bạn phải làm **mấy** thao tác trên cột đã sắp, và chi phí là gì? Đây là chỗ `bisect` của Bài 03 lộ giới hạn — phát biểu giới hạn đó bằng một câu có chữ "dữ liệu thay đổi".
   - Quyết định: `n = 100 000`, 1 lượt ghi mỗi giây, mỗi trang load hỏi `top_10` và `hang_cua` **một** lần. Bạn ship thiết kế nào (được phép trộn), và viết bảng chi phí **bốn cột**: `ghi`, `hang_cua`, `top_k`, bộ nhớ phụ.
