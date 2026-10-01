# Bài 07 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 07
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý: iterable vs iterator, `next`, `yield`, hay "generator có chạy hay chưa". Với bài "đoán trước", viết đáp án ra giấy trước khi chạy — đây là bài mà chạy thử *sau* khi đoán mới có giá trị. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Máy mới hay máy cũ?** Cho:
   ```python
   ds = [10, 20, 30]
   may = iter(ds)
   ```
   Không chạy, đoán kết quả của **năm** biểu thức (đúng/sai, hoặc giá trị):
   - `iter(ds) is iter(ds)`
   - `iter(may) is may`
   - `next(may)`
   - `list(may)`
   - `list(ds)`
   - Chạy để kiểm tra. Rồi trả lời: hai cái nào trong năm biểu thức trên chứng minh "list cho máy mới, iterator chỉ trả lại chính nó"?

2. **Tự viết `for`.** Cho `may = iter(["a", "b"])`:
   - Dùng `while True` + `next(may)` + `try/except StopIteration` để in từng phần tử rồi dừng.
   - Bỏ khối `try/except` đi và chạy lại: chuyện gì xảy ra, và `for` đã làm gì hộ bạn?
   - Không dùng `try/except`, in **bốn** dòng từ máy chỉ có **hai** phần tử, dòng thứ ba và tư hiển thị `"het"`. Gợi ý: dạng hai tham số của `next` (mục 1.3).

3. **Hàm đi ngược.** Viết generator function `di_nguoc(danh_sach)` trả về các phần tử từ cuối về đầu, **không** dùng `danh_sach[::-1]` (dạng cắt lát này dựng list mới) — dùng `range` và chỉ số (Track 01) rồi `yield` từng cái.
   - Trả lời 3 câu: gọi `di_nguoc([1, 2, 3])` có in/tính gì không? `type(...)` của kết quả gọi hàm là gì? Vì sao giữ **một** object rồi `list()` hai lần lại cho kết quả khác nhau?
   - Kiểm chứng lại theo hướng ngược: gọi `di_nguoc(ds)` **hai lần** (tạo hai object) và in cả hai kết quả. Chỗ nào trong code đảm bảo mỗi lần gọi là một "lượt đọc" mới?

4. **Thứ tự in của generator.** Cho:
   ```python
   def sinh():
       print("A")
       yield 1
       print("B")
       yield 2
       print("C")


   print("X")
   bam = sinh()
   print("Y")
   print(next(bam))
   print("Z")
   print(list(bam))
   ```
   - Viết ra **đúng thứ tự tám** dòng in ra.
   - Chạy để kiểm tra. Nếu sai, chỉ rõ bạn đã giả định sai điều gì về *thời điểm* thân hàm chạy.
   - Dòng `C` có in ra không, và in ra khi nào? Giải thích bằng ý "tạm dừng ngay tại `yield`".

5. **Cái gì được, cái gì không.** Cho `bam = (i * 2 for i in range(4))`. Dự đoán **năm** dòng sau chạy được hay gây lỗi, và lỗi nào:
   ```python
   len(bam)
   bam[0]
   next(bam)
   for x in bam:
       print(x)
   sum(1 for x in bam)
   ```
   - Chạy **từng dòng trong một script riêng** (mỗi script tạo lại `bam` từ đầu), vì mỗi dòng đều làm `bam` cạn dần.
   - Với mỗi dòng gây lỗi, viết một cách thay thế cho cùng mục tiêu, **chỉ dùng** `next`/`for`/`enumerate`/`sum`.
   - Trả lời: chạy `for x in bam` xong rồi thì `sum(1 for x in bam)` còn cho 4 không? Chạy thử để kiểm chứng, và giải thích.
