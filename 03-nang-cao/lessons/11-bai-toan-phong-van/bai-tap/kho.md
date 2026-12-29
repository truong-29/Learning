# Bài 11 — Bài tập

> Track: Nâng cao (Advanced) · Bài 11
> Độ khó: Khó (Hard)

Ba bài dưới đây không có "thuật toán cần nhớ": mỗi bài đặt bạn trước **vài cách đều hợp lý** và yêu cầu bạn **chọn rồi bảo vệ** bằng số phép, bằng cấp độ phức tạp, và bằng các ca dữ liệu mà bản sai vẫn trả về kết quả có hình dạng đúng. Không bài nào đòi giây, không bài nào có ngưỡng thời gian. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

---

1. **Chọn k hồ sơ với ba tiêu chí ngược chiều.** *(họ P5 — mục 1.6)*

   Bộ phận đánh giá phải lấy `k` hồ sơ tốt nhất từ `n` hồ sơ, `k` nhỏ hơn `n` nhiều, và **bộ nhớ vùng làm việc bị chặn ở `k`**. Hồ sơ là `(ma_so, ten, diem, thoi_gian)`; `ma_so` duy nhất; `diem` có thể âm.

   **Thứ tự chuẩn của bài này:** `diem` **giảm** dần; hòa `diem` thì `thoi_gian` **tăng** dần (làm nhanh hơn là tốt hơn); vẫn hòa thì `ma_so` **tăng** dần.

   - **Input:** `ho_so` — list bộ bốn; `k` — số nguyên `>= 0`.
   - **Output:** list `k` bộ bốn theo thứ tự chuẩn trên.
   - **Kiểu output:** *chuẩn hóa* — không phải "một trong các đáp án". Ba tiêu chí ngược chiều nhau là nội dung bài, không phải chi tiết trang trí.
   - **Bất biến của vùng làm việc:** phát biểu hai câu — (i) độ dài heap **không bao giờ** vượt `k`; (ii) điều gì đúng với phần tử bị đuổi so với mọi phần tử còn lại, **theo đúng thứ tự chuẩn**.
   - **Biên bắt buộc phải chạy:** `k = 0`; `k = 1`; `k >= len(ho_so)`; `ho_so = []`; hai hồ sơ cùng `diem` **và** cùng `thoi_gian`; một nhóm hòa điểm **cắt ngang đúng biên `k`**.
   - **Đổi chỗ:** `ho_so` không bị sửa và không bị sắp tại chỗ.
   - **Độ phức tạp:** thời gian theo `n` và `k`, bộ nhớ phụ. Nói rõ `log` của **số nào**.

   ```text
   top_k([(11,"hl",90,12), (4,"ao",90,9), (7,"qu",88,3), (2,"mu",95,20),
          (9,"non",90,15), (1,"ka",60,1)], 3)
   -> [(2, 'mu', 95, 20), (4, 'ao', 90, 9), (11, 'hl', 90, 12)]

   top_k((...như trên...), 4)
   -> [(2, 'mu', 95, 20), (4, 'ao', 90, 9), (11, 'hl', 90, 12), (9, 'non', 90, 15)]
   ```

   **Phần chấm chính — ba câu, không phải code:**

   - (a) Một bản khác dùng khóa heap `(diem, thoi_gian, ma_so)` và **vẫn trả về đúng 3 dòng**. Nó có đúng không? Trả lời bằng cách chạy nó trên dữ liệu trên và chỉ ra dòng khác, hoặc chứng minh không có dòng nào khác.
   - (b) Bạn chọn heap `O(n log k)` hay "sắp rồi cắt" `O(n log n)`? Bảo vệ bằng **số phép trên một con số cụ thể** (ví dụ `n = 200 000, k = 5`), không bằng tính từ. Nếu `k = n/2`, lập luận của bạn còn đứng không?
   - (c) Điều gì đổi nếu thứ chuẩn là `diem` giảm, `thoi_gian` **giảm**? Nói bằng một câu về **chiều của khóa**, không về code.
   - (d) Vì sao kết quả của bạn không phụ thuộc thứ tự hồ sơ trong `ho_so`? Kiểm bằng cách chạy lại trên `list(reversed(ho_so))`.

2. **Đếm đoạn liên tiếp có tổng đúng bằng ngưỡng.** *(họ P1 + P3 — mục 1.2 và 1.4)*

   Cho dãy tiền vào ra của một tài khoản nội bộ (số nguyên, **có thể âm hoặc 0**) và một số `muc`. Đếm số **đoạn liên tiếp** có tổng bằng đúng `muc`.

   - **Input:** `dong` — list số nguyên; `muc` — số nguyên.
   - **Output:** một số nguyên — số đoạn `[i:j]` (`i <= j`) có tổng bằng `muc`. Đoạn độ dài 1 được tính; dãy rỗng cho kết quả `0`.
   - **Vì sao khó:** số **âm** phá mọi lập luận kiểu "tổng chỉ tăng nên thu hẹp cửa sổ được". Bạn phải chỉ ra được **cái gì** cho phép bỏ qua vòng lặp trong, khi hai con trỏ không còn dùng được.
   - **Yêu cầu:** một lượt duy nhất qua dữ liệu (`O(n)` thời gian). Bản `O(n²)` duyệt mọi điểm đầu là đúng — và là điểm xuất phát, không phải đáp án nộp.
   - **Bất biến:** viết chính xác điều luôn đúng với máy đếm của bạn **trước khi** nó ghi nhận một cộng thêm; và điều luôn đúng với biến theo dõi tổng hiện tại.
   - **Độ phức tạp:** thời gian và **bộ nhớ phụ**, nói rõ bộ nhớ phụ phụ thuộc vào cái gì (`n`, số tổng tiền tố phân biệt, hay giá trị lớn nhất của `muc`?).

   ```text
   dem_doan([1, -1, 1, -1, 1], 1)    -> 6
   dem_doan([3, 4, 7, 2, -3], 7)     -> 2
   dem_doan([0, 0, 0], 0)            -> 6
   dem_doan([-2, -1, 3, 5], 2)       -> 1
   dem_doan([1, 2, 3], 25)           -> 0
   dem_doan([], 0)                   -> 0
   dem_doan([5], 5)                  -> 1
   ```

   **Ba ca bắt buộc phải chạy và giải thích:**

   - `dong = [0, 0, 0]`, `muc = 0`: `6`, không phải `3`. Vì sao?
   - `dong = [1, 4, -3]`, `muc = 2`: đoạn nào được đếm, và đoạn đó bắt đầu ở đâu?
   - `muc = 0` với một dãy có tổng tiền tố bằng `0` ngay từ đầu: nếu phần khởi tạo máy đếm của bạn **khác** đi một phần tử, kết quả đổi thế nào? Chạy cả hai cách, rồi nói cái nào hợp lý theo định nghĩa "đoạn `[i:j]` với `i <= j`".

3. **Tham lam, quy hoạch động, và một bộ phản ví dụ.** *(lớp phủ — reuse Bài 02, mục 1.8)*

   Cửa hàng phát hành **thẻ quà tặng** theo các mệnh giá cho trước; mỗi mệnh giá dùng được nhiều lần. Cần trả đúng `muc` bằng **ít thẻ nhất**.

   - **Input:** `menh_gia` — list số nguyên dương (không nhất thiết có `1`); `muc` — số nguyên `>= 0`.
   - **Output:** số thẻ ít nhất, hoặc `None` nếu không đạt được `muc`.
   - **Ràng buộc:** bài này **không** dạy DP mới. State / transition / base của bạn phải lấy được từ đúng ngôn ngữ của Bài 02 mục 1.10, và bản cài đặt phải là bottom-up hoặc top-down memo như mục 1.11 / 1.9 đã làm.

   **Phần (a) — phát biểu.** Viết lại giải thuật tham lam thành **một mệnh đề chính xác** ("luôn chọn phần tử lớn nhất không vượt quá phần còn lại, rồi…"), và nói rõ nó khẳng định điều gì cho **mọi** bộ mệnh giá.

   **Phần (b) — phản ví dụ.** Tìm một bộ `(menh_gia, muc)` mà tham lam trả về **nhiều hơn** DP, với điều kiện bộ của bạn **khác cả hai** bộ đã có trong chương trình: `[1, 3, 4]` với `muc = 6` (Bài 02, Bài tập Trung bình 3) và `[1, 5, 8]` với `muc = 10` (mục 1.8 của bài này). In ra cả hai con số.

   **Phần (c) — DP.** Cài `dp_it_nhat(menh_gia, muc)`. Nêu state (theo biến nào), transition (một dòng công thức), và base. Kiểm `None` khi không đạt được. Ba điểm cố định để tự kiểm:

   ```text
   dp_it_nhat([1, 5, 8], 16)      -> 2
   dp_it_nhat([2, 4], 7)          -> None
   dp_it_nhat([1, 2, 5, 10], 17)  -> 3
   ```

   **Phần (d) — độ phức tạp.** Thời gian và bộ nhớ phụ theo `muc` và `len(menh_gia)`. Câu hỏi phân biệt: độ phức tạp này phụ thuộc **`n`** (số lượng đầu vào) như năm bài kia không, hay phụ thuộc vào **độ lớn của một con số**? Nói rõ hệ quả của điều đó.

   **Phần (e) — khi nào tham lam an toàn.** Có người khẳng định: *"nếu mệnh giá sau chia hết cho mệnh giá trước (sắp tăng), tham lam luôn tối ưu."*
   - Kiểm bằng code của bạn trên `menh_gia` họ chọn, với `muc` chạy từ `1` đến `60`, và in **số lượng `muc` lệch nhau** (kỳ vọng là một con số).
   - Sau đó trả lời trung thực: phép kiểm trên **chứng minh** được mệnh đề chưa, và nếu chưa thì nó thiếu cái gì?
   - Ngược lại: với một bộ mệnh giá **không** có tính chất chia hết, việc bạn tìm thấy một `muc` lệch nhau có chứng minh mệnh đề **sai** không? Hai chiều của lập luận này không đối xứng nhau — chỉ ra chỗ không đối xứng.

---

## Nộp gì

Mỗi bài: **hàm chạy được** + **hai câu bất biến** + **độ phức tạp có biến rõ ràng** + **câu trả lời cho từng ca bắt buộc**, viết bằng số hoặc bằng dòng đã chạy. Bài 3 chấm thêm một thứ: bạn gọi được **đúng tên** những gì mình đang làm (state, transition, base, phản ví dụ) — dùng lại ngôn ngữ của Bài 02, không invent từ mới.
