# Bài 11 — Bài tập

> Track: Nâng cao (Advanced) · Bài 11
> Độ khó: Trung bình (Medium)

Ba bài dưới đây **kết hợp hai ý đã học** hoặc đòi một cây cầu nối mới (mục 1.3, 1.4). Ở cấp này bạn phải **tự viết bất biến** và **tự nêu độ phức tạp** — đề bài không còn cho khung nữa. Mỗi bài có một dữ liệu đối chứng để bạn chạy, và một ca adversarial mà bản "nghe có vẻ đúng" sẽ trượt. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

---

1. **Đếm cặp khác nhãn vượt ngưỡng.** *(họ P2 + P1 — mục 1.3 và 1.2)*

   Một roster cảm biến cho các cặp `(nhan, gia)`, chưa sắp. Cần biết có bao nhiêu **cặp vị trí** `(i, j)` với `i < j` sao cho `gia[i] + gia[j] > nguong` **và** `nhan[i] != nhan[j]` (hai số đọc từ cùng một cảm biến không được tính thành một cặp).

   - **Input:** `ds` — list các cặp `(nhan, gia)`; `nhan` là chuỗi, `gia` là số nguyên **có thể âm**; `nguong` — số nguyên.
   - **Output:** một số nguyên — số cặp thỏa cả hai điều kiện.
   - **Trùng lặp:** nhiều bản ghi cùng `gia`, và cùng `nhan`, đều hợp lệ và phải được tính đúng.
   - **Số âm:** `nguong` và `gia` đều có thể âm; nghiệm vẫn phải đếm đúng.
   - **Không có cặp nào:** `0` — đây là một kết quả hợp lệ, không phải sentinel lỗi.
   - **Rỗng / một phần tử:** `[]` → `0`; `[("A", 5)]` → `0`.
   - **Đổi chỗ:** thứ tự và nội dung `ds` của người gọi không được thay đổi — nếu bạn sắp xếp, hãy chắc chắn mình đang sắp trên một bản khác.
   - **Bất biến:** viết ra **một câu** cho phần quét theo trật tự, và một câu cho phần gán nhãn.
   - **Độ phức tạp:** thời gian theo `n` (và theo `g` = số nhãn phân biệt nếu bạn dùng nó), cộng **bộ nhớ phụ**.

   Hai ví dụ (chạy để lấy kết quả, đừng đoán):

   ```text
   dem_cap([("A", 5), ("B", 2), ("A", 9), ("C", -1), ("B", 7), ("A", 2)], 8)  -> 4
   dem_cap([("A", 5), ("B", 2), ("A", 9), ("C", -1), ("B", 7), ("A", 2)], 4)  -> 7
   ```

   Với danh sách 6 phần tử ở trên, tổng số cặp vị trí `i < j` là `15`; hãy kiểm kết quả `nguong = -5` bằng con số đó, rồi giải thích bằng **một câu** vì sao đáp án nhỏ hơn 15.

   **Ca adversarial.** Một bản chỉ sắp `ds` theo `gia` rồi đếm bằng hai con trỏ và báo cáo con số đó. Nó **đếm thừa** cái gì, và đếm thừa bao nhiêu đơn vị trên ví dụ `nguong = 8`? Trả lời bằng hai con số, không bằng tính từ.

2. **Ca máy có tổng chỉ số cao nhất.** *(họ P3 — mục 1.4)*

   Cho dãy chỉ số tiêu hao theo giờ và một ca cố định `k` giờ. Tìm tổng lớn nhất trong các cửa sổ `k` phần tử liên tiếp, kèm vị trí bắt đầu của nó.

   - **Input:** `dong` — list số nguyên (có thể âm, có thể 0); `k` — số nguyên, điều kiện tiên quyết `k >= 1`, và đề bài chỉ nói về trường hợp `k <= len(dong)`.
   - **Output:** `(tong_lon_nhat, vi_tri_dau)`; `vi_tri_dau` là chỉ mục phần tử đầu của cửa sổ.
   - **Hòa:** nếu nhiều cửa sổ cùng đạt tổng lớn nhất, lấy cửa sổ **bắt đầu sớm nhất** — đó là quy tắc chuẩn hóa của bài này, phải được viết ra chứ không được "tình cờ" đúng.
   - **Số âm:** toàn bộ dãy có thể âm; khi đó tổng lớn nhất là một số âm.
   - **Trùng lặp:** các giá trị lặp lại không ảnh hưởng gì tới định nghĩa cửa sổ.
   - **Rỗng / biên:** `k == len(dong)` → một cửa sổ duy nhất; `k == 1` → phần tử lớn nhất và chỉ mục đầu tiên của nó.
   - **Đổi chỗ:** `dong` không bị sửa.
   - **Bất biến:** phát biểu điều luôn đúng với biến `tong` **trước mỗi lần dịch cửa sổ**.
   - **Độ phức tạp:** thời gian và bộ nhớ phụ, cho **cả hai** cách bạn thử (một cách có thể dùng máy tích lũy, một cách không).

   ```text
   ca_dat_nhat([3, -1, 2, 5, -4, 6, 1, 0, 3], 3)   -> (7, 3)
   ca_dat_nhat([-5, -2, -9, -1], 2)                -> (-7, 0)
   ```

   **Ca adversarial.** Người viết `tong_max = 0` thay vì lấy cửa sổ đầu tiên sẽ báo kết quả nào cho ví dụ thứ hai, và kết quả đó **sai ở loại nào**: sai số, sai kiểu dữ liệu, hay một con số không tồn tại trong dữ liệu? Trả lời bằng một câu, và chỉ ra cách bạn sẽ dùng `ca_dat_nhat([3, -1, 2, 5, -4, 6, 1, 0, 3], 3)` để bắt lỗi đó mà không cần đọc code.

3. **Mấy cụm trạm rời nhau.** *(họ P6 — mục 1.7)*

   Với mạng trạm cho dưới dạng dict kề vô hướng, hãy đếm **số thành phần liên thông** và liệt kê kích thước của chúng.

   - **Input:** `hinh` — dict; **mọi đỉnh đều là một khóa**, giá trị là list hàng xóm (có thể rỗng). Đồ thị là vô hướng, tức `ke` trong `hinh["A"]` luôn có `A` trong `hinh[ke]` — đây là điều kiện tiền quyết, hãy kiểm nó bằng code của bạn thay vì tin lời đề.
   - **Output:** `(so_nhom, danh_sach_kich_thuoc)` với `danh_sach_kich_thuoc` là số đỉnh của từng nhóm, **sắp tăng dần**.
   - **Chuẩn hóa:** sắp danh sách kích thước, và `so_nhom == len(danh_sach_kich_thuoc)`; không được để thứ tự duyệt dict quyết định thứ tự danh sách.
   - **Đỉnh cô lập:** nhóm kích thước 1 là hợp lệ.
   - **Rỗng:** `hinh = {}` → `(0, [])`.
   - **Bất biến:** phát biểu điều gì đúng với `da_xem` **sau mỗi lần BFS kết thúc**.
   - **Độ phức tạp:** theo `V` và `E`, kèm bộ nhớ phụ; chỉ rõ vòng lặp nào đóng góp số hạng nào.

   ```text
   dem_nhom({"A": ["B","C"], "B": ["A","D"], "C": ["A"], "D": ["B","E"], "E": ["D"],
             "X": ["Y"], "Y": ["X"], "Z": []})              -> (3, [1, 2, 5])
   dem_nhom({"A": ["B"], "B": ["A"], "C": ["D"], "D": ["C"]})  -> (2, [2, 2])
   dem_nhom({"A": []})                                       -> (1, [1])
   ```

   Thêm một kiểm tra bắt buộc: `sum(kich_thuoc) == len(hinh)` trên mọi dữ liệu bạn thử. Nếu bạn định **quên** `da_xem` và chạy DFS thuần trên một đồ thị có chu trình, Bài 04 đã đo cái gì xảy ra — và nó có phải là "chậm" không?

---

## Bạn nộp gì cho ba bài này

Mỗi bài, đúng bốn thứ — không dài hơn:

- **hàm** (chạy được, in ra đúng hai ví dụ);
- **bất biến** bằng một câu tiếng Việt, không phải tên thuật toán;
- **độ phức tạp** thời gian + bộ nhớ phụ, với biến được nêu rõ;
- **câu trả lời cho ca adversarial**, bằng số hoặc bằng một dòng code chạy thật.

Thiếu mục 2 hoặc mục 4 nghĩa là bạn mới dịch đề thành code, chưa làm bài.
