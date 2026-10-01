# Bài 02 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 02
> Độ khó: Dễ (Easy)

Mỗi bài chỉ tập trung **một** ý. Luôn gán kết quả vào biến có tên gợi ý. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Tổng tùy ý số lượng số.** Viết hàm `tinh_tong(*so)` trả về tổng của mọi tham số (gợi ý: `sum(...)` đã học ở Bài 07 Track 01 làm việc với tuple). Gọi thử với hai, bốn và **không** tham số nào. Ghi chú trong file code: khi không truyền gì, hàm trả về bao nhiêu, và `so` lúc đó là tuple rỗng hay `None`?

2. **Lấy tham số đầu.** Viết hàm `dau_tien(*args)` trả về tham số đầu tiên, nếu không có tham số nào thì trả về `None`. Gọi với `dau_tien(9, 4, 7)` và `dau_tien()`. Cạm bẫy cần tránh: dùng `args[0]` khi `args` rỗng.

3. **Biến tham số tên thành dòng dữ liệu.** Viết hàm `gop_thong_tin(**thong_so)` trả về **list** các chuỗi dạng `"key=value"`, theo đúng thứ tự key được truyền vào (gợi ý: duyệt `.items()`). Gọi với `gop_thong_tin(ten="An", tuoi=18, lop="12A")` và in kết quả. Đây là bài trả về **dữ liệu**, không phải bài in ra màn hình rồi `return` không gì.

4. **Đoán hành vi khi unpack.** Cho:
   ```python
   def hai(thu, tv):
       return thu * tv

   so = [4, 5]
   le = [4, 5, 6]
   one = [4]
   ```
   Không chạy code. Viết ra kết quả (hoặc tên lỗi) của từng dòng: `hai(*so)`, `hai(*le)`, `hai(*one)`, `hai(so, 3)`. Sau đó chạy thử để đối chiếu. Câu hỏi thêm: dòng nào **không** gây lỗi nhưng cho kết quả **dễ gây nhầm lẫn**? Vì sao?

5. **Đổi `def` thành `lambda`.** Viết lại bốn hàm sau thành `lambda` gán vào biến cùng tên, mỗi hàm đúng một dòng:
   ```python
   def gap_2(x):
       return x * 2

   def lon_hon_10(x):
       return x > 10

   def dau(ten):
       return ten[0].upper()

   def cong_ba(a, b, c):
       return a + b + c
   ```
   Với mỗi lambda, gọi thử một lần. Câu hỏi: hàm nào trong bốn hàm trên **không** nên đổi thành lambda nếu bạn phải dùng nó ở 5 nơi khác nhau? Vì sao?
