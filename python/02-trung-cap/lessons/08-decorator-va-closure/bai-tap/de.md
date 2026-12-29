# Bài 08 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 08
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý: closure, `nonlocal`, binding muộn, hoặc `@` = gán lại. Các bài "đoán trước" chỉ có giá trị nếu bạn viết đáp án ra giấy **rồi mới** chạy. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Nhà máy giảm giá.** Viết `tao_giam(ty_le)` trả về **một hàm** nhận `gia` và trả giá đã giảm.
   - Kiểm chứng: `tao_giam(0.2)(100)` cho `80`.
   - Dùng hàm vừa sinh làm `key` cho `sorted` trên một list các dict `{"ten": ..., "gia": ...}` để lấy thứ tự **giá sau giảm tăng dần**.
   - Trả lời 2 câu: `a = tao_giam(0.1)` và `b = tao_giam(0.1)` có phải cùng một hàm không (thử bằng `a is b`, Bài 04 đã tách `==` và `is`)? Và `ty_le` sống ở đâu sau khi `tao_giam` đã return?

2. **Thứ tự in của hai hàm lồng.** Cho:
   ```python
   def ngoai(text):
       print("1", text)

       def noi():
           print("2", text)
           return len(text)

       print("3")
       return noi


   lay = ngoai("python")
   print("4")
   print(lay())
   ```
   - Viết ra đúng thứ tự các dòng in ra.
   - Chạy kiểm tra. Nếu sai, chỉ ra giả định nào của bạn về "lúc nào thân hàm chạy" là sai.
   - Trả lời: `noi` lấy `text` từ đâu, trong khi `ngoai` đã kết thúc?

3. **Decorator đầu tay.** Viết `ghi_ten(f)` sao cho mỗi lần gọi hàm được bọc, in ra `goi: <tên hàm>` rồi trả về **đúng kết quả** của hàm gốc.
   - Bọc một hàm `tinh(x)` có docstring, chạy và in `tinh.__doc__` cùng `tinh.__name__`.
   - Thêm `@functools.wraps(f)` vào wrapper, chạy lại và so hai lần in.
   - Trả lời: trước khi thêm `wraps`, tên thật của object mà bạn đang gọi là gì, và điều đó ảnh hưởng gì tới traceback?

4. **Ba hàm, một con số.** Cho:
   ```python
   he_so = []
   for i in range(3):
       def ham(x):
           return x * i
       he_so.append(ham)

   print([round(h(10)) for h in he_so])
   ```
   - Đoán kết quả **trước khi chạy**, rồi chạy.
   - Sửa bằng **hai** cách khác nhau đã học ở mục 1.5, kiểm chứng kết quả là `[0, 10, 20]`.
   - Trả lời: bản gốc sai vì closure giữ **cái gì** — biến hay giá trị? Và vì sao viết `lambda x: x * i` thay vì `def` vẫn cho kết quả y hệt?

5. **Đọc thì được, gán thì không.** Bốn mẫu dưới đây **đứng riêng lẻ** (mỗi mẫu một file, chạy độc lập) — đừng dán cả bốn vào cùng một file, vì mẫu (d) sai cú pháp nên các mẫu khác sẽ không chạy được. Dự đoán dòng nào chạy được, dòng nào lỗi (và lỗi gì), rồi chạy **từng mẫu một**:
   ```python
   # (a)
   def tao_a():
       n = 5
       def lay():
           return n
       return lay


   # (b)
   def tao_b():
       n = 5
       def doi():
           n = n + 1
           return n
       return doi


   # (c)
   def tao_c():
       n = 5
       def doi():
           nonlocal n
           n = n + 1
           return n
       return doi


   # (d)
   def tao_d():
       def doi():
           nonlocal m
           m = 1
           return m
       return doi
   ```
   - Với (b): lỗi xảy ra lúc **định nghĩa** hay lúc **gọi**? Chạy để chứng minh, và giải thích vì sao Python biết trước rằng `n` là biến địa phương.
   - Với (d): sửa cho chạy được theo **hai** hướng khác nhau (một hướng dùng `nonlocal` đúng chỗ, một hướng không dùng closure nữa).
