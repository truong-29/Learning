# Bài 01 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 01
> Độ khó: Dễ (Easy)

Mỗi bài dưới đây chỉ tập trung **một** ý của comprehension. Gán kết quả vào biến có tên gợi ý, đừng chỉ in ra màn hình. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Bình phương.** Cho `so = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`. Viết list comprehension tạo list các giá trị là bình phương của từng số, gán vào biến `binh_phuong`, rồi in `binh_phuong`. Kết quả phải có đúng 10 phần tử.

2. **Lọc theo điều kiện.** Cho `tuoi = [12, 25, 8, 30, 17, 22, 15]`. Viết list comprehension lấy ra các tuổi **từ 18 trở lên**, gán vào `truong_thanh`. In xem có bao nhiêu người (`len(truong_thanh)`).

3. **Chữ cái đầu, không trùng.** Cho `ho = ["Nguyen", "Tran", "Le", "Pham", "Nguyen", "Tran"]`. Viết **set** comprehension chứa chữ cái đầu của mỗi họ. In ra và giải thích ngắn: vì sao set kết quả có ít phần tử hơn list ban đầu?

4. **Đảo ngược dict.** Cho `ma_vung = {"HN": "Ha Noi", "HNam": "Ha Nam", "DN": "Da Nang"}`. Viết dict comprehension tạo dict ngược lại, tức là `{"Ha Noi": "HN", ...}`, gán vào `dao_nguoc`. In `dao_nguoc["Da Nang"]`.

5. **Đọc và đoán.** Không chạy code. Viết ra giấy **kiểu dữ liệu** (list / dict / set / generator) và **giá trị** của từng biểu thức sau, rồi đối chiếu bằng cách chạy thử sau khi đã đoán xong:
   ```python
   a = [x for x in range(4)]
   b = {x for x in [1, 1, 2, 2, 3]}
   c = {x: x % 2 for x in range(3)}
   d = (x * 10 for x in range(3))
   ```
   Câu hỏi thêm: biểu thức nào **không thể** dùng `len()` ngay? Vì sao?
