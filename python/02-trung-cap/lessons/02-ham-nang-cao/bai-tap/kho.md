# Bài 02 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 02
> Độ khó: Khó (Hard)

Ba bài khó hơn bằng **cách thiết kế hàm**, không bằng số dòng gõ. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Ba tiêu chí, hai chiều.** Cho:
   ```python
   nguoi = [
       {"ten": "An",   "diem": 8.5, "tuoi": 19},
       {"ten": "Binh", "diem": 9.0, "tuoi": 21},
       {"ten": "Chi",  "diem": 8.5, "tuoi": 18},
       {"ten": "Dong", "diem": 9.0, "tuoi": 20},
   ]
   ```
   Viết **một** lời gọi `sorted` (dùng `lambda` làm `key`) sao cho kết quả là: điểm **cao hơn** đứng trước; hai người **bằng điểm** thì tên **A trước Z sau**; vẫn bằng tên thì người **ít tuổi hơn** đứng trước.
   - Kết quả mong đợi: tên theo thứ tự `['Binh', 'Dong', 'An', 'Chi']` (kiểm tra bằng cách in `ten` của từng phần tử).
   - Ghi chú 2–4 câu: vì sao `reverse=True` **không** phải lời giải ở đây? Điều gì xảy ra nếu bạn viết `key=lambda x: (-x["diem"], -x["ten"], x["tuoi"])`, và lỗi đó nói gì về cách đảo chiều tiêu chí là chuỗi?

2. **Pipeline bằng `*args`.** Viết hàm `nuoi_duoi(gia_tri, *buoc_xu_ly)`:
   - nhận một giá trị ban đầu và **bất kỳ** số hàm xử lý nào;
   - áp lần lượt từng hàm, kết quả của bước trước là đầu vào của bước sau;
   - trả về giá trị cuối cùng.
   Sau đó, **chỉ dùng lambda**, tạo ba bước và chạy pipeline trên dữ liệu:
   ```python
   so_le = [1, 3, 5, 7, 9, 11]
   ```
   Chuỗi ba bước: (i) tính trung bình cộng của list, (ii) làm tròn về số nguyên, (iii) đổi thành chuỗi `"Ket qua: <so>"`.
   - Kiểm chứng: gọi `nuoi_duoi(so_le)` **không** có bước nào phải trả về chính `so_le`.
   - Ghi chú: vòng lặp bên trong `nuoi_duoi` lặp trên cái gì, và vì sao `gia_tri` phải được gán lại mỗi vòng?

3. **Ghép nhiều tiêu chí mà không viết cứng tên trường nào.** Dùng lại `nhan_vien` ở [Bài tập Trung bình số 1](trung-binh.md). Yêu cầu:
   - viết **hai** hàm tiêu chí độc lập bằng `def` (không dùng `lambda` ở bước này): `theo_luong_giam(hv)` trả về một giá trị số sao cho lương **cao hơn** thì giá trị **nhỏ hơn**, và `theo_ten_tang(hv)` trả về giá trị để so sánh tên A trước Z;
   - viết `sap_xep_khep(danh_sach, khoa_1, khoa_2, so_luong=None)` trả về list đã sắp theo `khoa_1`, tie-break bằng `khoa_2`, rồi cắt lấy `so_luong` phần tử đầu nếu có. **Ràng buộc**: trong hàm **không** được xuất hiện tên trường nào (`"luong"`, `"ten"`…) — mọi thông tin về tiêu chí phải đi qua hai tham số hàm. Gợi ý hướng đi: **trang trí – sắp xếp – gỡ trang trí** (dựng list các bộ `(giá_trị_khoa_1, giá_trị_khoa_2, bản_ghi)` bằng comprehension, sắp list đó rồi lấy lại bản ghi);
   - gọi `sap_xep_khep(nhan_vien, theo_luong_giam, theo_ten_tang, 3)` và kiểm tra kết quả.
   - **Ba câu hỏi ghi chú** (3–5 câu, đây là phần được chấm):
     - Vì sao `bản_ghi` được đặt ở **vị trí cuối** của bộ `(giá_trị_1, giá_trị_2, bản_ghi)` thay vì đầu tiên? Trong một lần sắp **đúng**, bản ghi có cần đem ra so sánh không — và điều gì phải xảy ra với các tiêu chí phía trước thì Python mới chạm tới nó?
     - Bỏ tiêu chí thứ hai để bộ ba thành cặp `(giá_trị_1, bản_ghi)`, rồi chạy trên đúng dữ liệu đã cho (hai người **bằng lương**: `An` và `Chi`). Xem lại mục 1.7, phần tuple so từ trái sang phải. Hãy **đoán trước** Python sẽ so cái gì ở bước này rồi chạy để kiểm tra: lỗi `TypeError` nhận được **không** đến từ `int()` hay từ chuỗi — vậy hai vế bị đem ra so sánh là cái gì, và vì sao việc `An` với `Chi` **bằng lương** lại đẩy Python đi tiếp sang vị trí kế thay vì dừng ở tiêu chí đầu? Nêu **một** cách chỉnh đặc tả sắp xếp để tình huống đó không xuất hiện (không cần dựng lại kiến trúc hàm).
     - Cách "trang trí – sắp xếp – gỡ trang trí" khác gì so với viết `key=lambda hv: (...)` ngay trong `sorted`? Hãy nêu một tình huống mỗi cách rõ ràng hơn cách còn lại.
