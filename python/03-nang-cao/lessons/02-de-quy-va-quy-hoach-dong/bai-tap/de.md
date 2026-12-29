# Bài 02 — Bài tập

> Track: Nâng cao (Advanced) · Bài 02
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý: hai nhánh của một hàm đệ quy, thứ tự vào–ra, vì sao nó dừng, memo nằm ở phạm vi nào, và cache trả lời bằng chứng cứ gì. Với các bài "đoán trước", hãy viết đáp án ra giấy **trước khi chạy**. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Base case ở đâu, bước ở đâu.** Cho:
   ```python
   def dem_chu(ds):
       """Đếm số phần tử của một danh sách phẳng, bằng đệ quy."""
       if not ds:
           return 0
       return 1 + dem_chu(ds[1:])
   ```
   - Chỉ vào **từng dòng** và gọi tên: dòng nào là base case, dòng nào là bước đệ quy, đại lượng nào giảm ở mỗi bước.
   - Chạy với `[]`, `[1]`, `[1, 2, 3]`. Rồi chạy với `list(range(5000))` và chép **nguyên văn** thông báo lỗi.
   - Trả lời: cùng phép đếm đó, `len(ds)` và `sum(1 for _ in ds)` có bị lỗi tương tự không? Vì sao? Kết luận một câu về việc **độ sâu** phụ thuộc vào cái gì.

2. **Viết trước, chạy sau.** Cho:
   ```python
   def ve(n):
       if n == 0:
           print("  base")
           return
       print(f"> {n}")
       ve(n - 1)
       print(f"< {n}")


   ve(3)
   ```
   - Viết ra giấy **đúng** 7 dòng mà bạn nghĩ sẽ được in ra (gồm cả `base`).
   - Chạy và so. Nếu lệch, chỉ ra lệch ở dòng thứ mấy và bạn đã tưởng tượng thứ tự nào sai.
   - Biến thể: chuyển `print(f"> {n}")` xuống **sau** lời gọi `ve(n - 1)` và giữ nguyên dòng `<`. Chạy rồi trả lời: dãy số đi lên hay đi xuống, và vì sao chỉ đổi chỗ một dòng mà đổi hết?

3. **Vì sao nó chắc chắn dừng.** Cho:
   ```python
   def ucln(a, b):
       if b == 0:
           return a
       return ucln(b, a % b)
   ```
   - Chạy với `(48, 18)`, `(17, 5)`, `(1000, 750)`; trên máy soạn bài ba kết quả là `6`, `1`, `250`.
   - Trả lời ba câu: (a) base case là điều kiện nào; (b) **đại lượng nào giảm ở mỗi bước**, và giảm theo bất đẳng thức nào (đừng nói "vì nó nhỏ đi", hãy chỉ ra phép so sánh); (c) gọi `ucln(5, 0)` và `ucln(0, 5)` có phải là cùng một câu trả lời không — chạy để kiểm chứng, rồi nói base case có đang "che" một trường hợp nào không.

4. **Sáu mươi bảy lời gọi, hay bao nhiêu khóa?** Cho hàm đếm cách lên thang máy (bước 1–3):
   ```python
   def so_cach(t):
       if t <= 0:
           return 1 if t == 0 else 0
       return sum(so_cach(t - bac) for bac in (1, 2, 3))
   ```
   - Chạy `so_cach(22)`. Trên máy soạn bài kết quả là `410744`.
   - Thêm một dict `nho` để memo hóa hàm **đó** (đừng đổi công thức), và đếm số lần vào hàm bằng một biến toàn cục.
   - Trả lời: số lời gọi trước/sau là bao nhiêu, dict `nho` của bạn **thực sự nhớ bao nhiêu khóa** (in `len(nho)` sau một lời gọi), và **vì sao** con số đó là cỡ `t` chứ không phải cỡ số lời gọi. Đọc kỹ `sorted(nho)`: với hàm này, số khóa **lớn hơn** `t+1` — tìm hai khóa không có trong đề bài và giải thích chúng đến từ dòng nào. Kết luận một câu: memo đã mua gì và trả bằng gì.

5. **Đọc lời khai của cache.** Cho:
   ```python
   from functools import cache

   LUONG = {"An": 2}


   @cache
   def con_viec(ten):
       return LUONG[ten] > 0


   print(con_viec("An"))
   LUONG["An"] = 0
   print(con_viec("An"), con_viec.cache_info())
   ```
   - Đoán hai dòng in ra **trước khi chạy**, rồi chạy để đối chiếu. Máy soạn bài in dòng thứ hai là `True` kèm `hits=1`.
   - Trả lời: lỗi nằm ở hàm, ở `@cache`, hay ở cách bạn dùng hàm? Chỉ ra **một** sửa đổi nhỏ cho mỗi hướng (đưa dữ liệu vào tham số, bỏ cache, hoặc dựng lại cache) và nói đánh đổi của từng hướng.
