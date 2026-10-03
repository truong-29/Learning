# Bài 01 — Bài tập

> Track: Nâng cao (Advanced) · Bài 01
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý: đếm thao tác thay vì đoán, nối tiếp khác lồng, chi phí ẩn trong hàm không có `for`, amortized khác "luôn luôn rẻ", và bộ nhớ phụ tăng theo cái gì. Luôn **viết con số bạn đoán ra giấy trước khi chạy** — nhóm bài này chỉ có giá trị khi bạn bị bất ngờ. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Ba đoạn code, ba cái máy đếm.** Cho:
   ```python
   def a(n):
       so = 0
       for i in range(n):
           so += 1
       for i in range(n):
           so += 1
       return so


   def b(n):
       so = 0
       for i in range(n):
           for j in range(n):
               so += 1
       return so


   def c(n):
       so = 0
       for i in range(n):
           for j in range(i):
               so += 1
       return so
   ```
   - Điền bảng **3 dòng × 4 cột** (`n = 10, 100, 1000, 10 000`) bằng các con số bạn **đoán**, trước khi chạy.
   - Chạy để lấy số thật (thêm bộ đếm vào từng hàm, hoặc bọc `so` như trên), sửa lại bảng.
   - Trả lời: vì sao `a` và `b` cùng dùng hai vòng `for` mà lại khác bậc? Vì sao `c` bằng một nửa `b` nhưng **không** khác bậc? Viết mỗi câu trả lời bằng đúng **một** câu.

2. **Xếp hạng theo tốc độ tăng trưởng.** Cho năm biểu thức chi phí (không phải code):
   ```text
   T1 = n
   T2 = n * n
   T3 = 1000 * n
   T4 = n * n / 2
   T5 = n + 5000
   ```
   - Xếp theo thứ tự **tăng chậm nhất → nhanh nhất** khi `n` rất lớn.
   - Với **từng** cặp bạn cho là "sát nhau", đưa ra một phép kiểm bằng số: chọn hai giá trị `n` và chỉ ra tỉ số chi phí khiến thứ tự không đảo được nữa.
   - Trả lời: ở `n = 10`, thứ tự có giống không? Kết luận **một câu** về việc Big-O trả lời câu hỏi nào và không trả lời câu hỏi nào.

3. **Không có `for` nào trong dòng này.** Cho:
   ```python
   ds = list(range(1000))
   ket_qua = sum(ds) + (999 in ds) + len(ds[100:]) + len(sorted(ds))
   ```
   - Không chạy: ước lượng **tổng số phần tử bị nhìn/sao chép**, cộng từng phần.
   - Chạy thử và in `ket_qua` để chắc chắn kết quả đúng; rồi thay từng phần bằng một phiên bản không quét toàn bộ (nếu có thể) và nói bạn đổi gì.
   - Trả lời: phần nào trong bốn phần **bắt buộc** phải `O(n)` với mọi cách viết, và phần nào chỉ `O(n)` vì cách chọn cấu trúc dữ liệu?

4. **Giá thật của `append`.**
   ```python
   import sys

   ds = []
   doi = 0
   truoc = sys.getsizeof(ds)
   for i in range(200):
       ds.append(i)
       sau = sys.getsizeof(ds)
       if sau != truoc:
           doi += 1
           truoc = sau
   print(doi)
   ```
   - Chạy và ghi lại `doi`. Sau đó đổi vòng lặp thành `for i in range(200): ds = ds + [i]` và giải thích vì sao **bây giờ** mỗi lần thêm đều phải chép.
   - Trả lời: "amortized `O(1)`" hứa điều gì, và **không** hứa điều gì? Kèm một câu: những con số `sys.getsizeof` ở trên có phải cam kết của ngôn ngữ Python không — vì sao có, vì sao không?

5. **Bộ nhớ phụ tăng theo cái gì.** Ba cách đếm số nhãn khác nhau trên cùng dữ liệu:
   ```python
   def theo_list(ds):
       ket = []
       for x in ds:
           if x not in ket:
               ket.append(x)
       return len(ket)


   def theo_set(ds):
       return len(set(ds))


   du_lieu_lap = ["A"] * 2000
   du_lieu_khac = [str(i) for i in range(2000)]
   ```
   - Chạy cả hai hàm trên cả hai dữ liệu. Thời gian của chúng chênh nhau ở đâu, và **bộ nhớ phụ** (số phần tử bị giữ lại) của mỗi hàm trên mỗi dữ liệu là bao nhiêu?
   - Trả lời: gọi `n` là số dòng và `k` là số nhãn phân biệt — viết chi phí thời gian và bộ nhớ của từng hàm theo `n` và `k`.
   - Kết luận một câu: trường hợp nào `theo_list` **không** tệ hơn `theo_set` về bộ nhớ, và vì sao điều đó không làm nó thành lựa chọn tốt?
