# Bài 02 — Bài tập

> Track: Nâng cao (Advanced) · Bài 02
> Độ khó: Trung bình (Medium)

Ba bài dưới đây ghép đệ quy/memo với dữ liệu thật của các bài trước: cấu trúc lồng (Bài 06 Track 02), ràng buộc nghiệp vụ, và quyết định "chọn cái nào để ghi nhớ". Ở cả ba bài, **state và transition phải được viết ra bằng lời trước khi code** — đó là phần được chấm, không phải phần in ra đúng số. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Thêm một luật, đổi một trạng thái.** Bài cũ: lên `t` bậc, mỗi bước 1–3 bậc, đếm số cách. Nay thêm luật an toàn: **không được bước 2 bậc hai lần liên tiếp**.
   - Bảng tham chiếu đã đo trên máy soạn bài:
     ```text
     thường   : [1, 1, 2, 4, 7, 13, 24, 44, 81, 149, 274, 504, 927]
     cam 2-kep: [1, 1, 2, 4, 6, 11, 20, 34, 60, 106, 185, 325, 571]
     ```
   - Viết bằng lời ba thứ **trước khi code**: state của bạn là gì (nó phải chứa thêm thông tin nào so với bài cũ?), transition, và base case.
   - Cài đặt bằng đệ quy có memo, in 13 giá trị đầu như trên và so. Hai bảng **bắt đầu khác nhau ở `t` nào**, và vì sao lại khác đúng từ đó chứ không sớm hơn?
   - Trả lời: số trạng thái phân biệt bây giờ là bao nhiêu theo `t`? Nếu luật đổi thành "không được bước **1** bậc ba lần liên tiếp", state của bạn thay đổi thế nào — viết lại, đừng code lại từ đầu.

2. **JSON lồng và hai câu hỏi về hình dạng.** Cho:
   ```python
   DON = {
       "ma": "DH-01",
       "khach": {"ten": "An", "dia_chi": {"thanh_pho": "Ha Noi", "quan": "Cau Giay"}},
       "mon": [{"ten": "Ao", "sl": 2}, {"ten": "Quan", "sl": 1}],
   }
   ```
   - Viết `dem_khoa(d)` đếm **tổng số khóa** ở mọi cấp, và `do_sau(d)` trả độ sâu lồng tối đa (một giá trị vô hướng có độ sâu 0). Máy soạn bài: `11` khóa và độ sâu `3`.
   - Base case của hai hàm này là gì, và nó ứng với loại dữ liệu nào? Kiểm bằng ba input biên: `42`, `[]`, `{"a": {}}` (đã đo: `do_sau(42)` = `0`; `dem_khoa([])` = `0`; `dem_khoa({"a": {}})` = `1`).
   - Trả lời: `do_sau` dùng `max([...])` với danh sách rỗng — bạn đã xử lý chỗ đó thế nào, và nếu bỏ/quên nó thì lỗi là gì (chạy thử để lấy nguyên văn thông báo)?
   - Mở rộng (không bắt buộc): viết `tim_khoa(d, ten)` trả về **đường dẫn** dạng `("khach", "dia_chi", "quan")` nếu thấy, `None` nếu không. Vì sao bài này "tự nhiên" là đệ quy trong khi bài tổng-list ở Easy 1 thì không?

3. **Tham lam, quy hoạch động, và chỗ chúng chia tay.** Cho bài "đổi `muc` thành số **đồng xu ít nhất**, với các mệnh giá cho trước":
   ```python
   def tham_lam(menh_gia, muc):
       con, dem = muc, 0
       for m in sorted(menh_gia, reverse=True):
           while con >= m:
               con -= m
               dem += 1
       return dem if con == 0 else None
   ```
   - Với bộ mệnh giá `[1, 3, 4]` và `muc = 6`: chạy `tham_lam`, rồi viết một hàm `dp_min(menh_gia, muc)` theo đúng quy trình state–transition–base và chạy. Máy soạn bài: tham lam trả **3**, DP trả **2**.
   - Tìm **một** bộ mệnh giá mà tham lam trả **đúng** bằng DP, và một bộ mà tham lam trả `None` trong khi DP tìm ra lời giải. Đưa ra lập luận (không phải "chạy thử thấy") cho trường hợp thứ hai.
   - Đếm số lượt lặp trong vòng trong của `dp_min` cho `[1, 5, 10, 25]`, `muc = 30` (máy soạn bài: **120**). Viết con số đó theo `m` (số mệnh giá) và `S` (`muc`), rồi nói đó là thời gian hay bộ nhớ — và ô nào trong bảng là bằng chứng của trục còn lại.
   - Trả lời: bài toán này có "lựa chọn tham lam" nào để bạn có thể chứng minh là an toàn không? Nếu không tìm ra, điều đó nói gì về vì sao phải DP?
