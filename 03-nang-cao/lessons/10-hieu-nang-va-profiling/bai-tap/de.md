# Bài 10 — Bài tập

> Track: Nâng cao (Advanced) · Bài 10
> Độ khó: Dễ (Easy)

Năm bài đầu **không viết code tối ưu**: chúng kiểm thứ bạn được phép **kết luận** từ một phép đo. Không bài nào đòi con số giây, không bài nào đòi số byte. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Bốn phát biểu, bốn số phận.** Với `from timeit import repeat; lan = repeat("sum(range(500))", number=200, repeat=5)`, xếp mỗi phát biểu vào **ĐÚNG / SAI / KHÔNG THỂ KẾT LUẬN TỪ PHÉP ĐO NÀY** và nói ngắn lý do:
   - (a) `len(lan) == 5`.
   - (b) `sum(range(500))` chạy trong `min(lan)` giây.
   - (c) Các lần đo cho giá trị không hoàn toàn giống nhau.
   - (d) `sum(range(500))` nhanh hơn `sum([x for x in range(500)])`.
   - Chạy để kiểm (a) và (c). Ghi lại **cấu trúc** kết quả (độ dài list, bao nhiêu giá trị phân biệt), không ghi giây.
   - Với (b): sửa phát biểu thành một câu **đúng** mà không cần đo thêm.
   - Với (d): cần thêm những gì (mấy phép đo, cùng dữ liệu, cùng `number`/`repeat`) để được quyền nói câu đó?

2. **Hai cột, hai câu trả lời.** Một bảng `pstats` (tóm tắt, không có giá trị tuyệt đối để so):

   | Function calls | tottime | cumtime |
   |---|---|---|
   | `chay` | 0,02 | 1,20 |
   | `diem_nang` | 0,90 | 1,10 |
   | `chuan_hoa` | 0,05 | 0,10 |

   - Trả lời ba câu bằng **đúng tên cột**: (i) tự thân hàm nào đắt nhất? (ii) nhánh nào chiếm nhiều nhất tính từ lúc được gọi? (iii) hàm nào đáng để đọc *bên trong* trước tiên?
   - `cumtime(chay)` lớn hơn `tottime(chay)` gần 60 lần. Điều đó nói gì về cấu trúc gọi, không phải về tốc độ?
   - Vì sao **không** được lấy `cumtime(chay) − cumtime(diem_nang)` rồi gọi kết quả là `tottime(chay)`? Chỉ ra chỗ sai theo định nghĩa tài liệu.
   - Thêm cột `ncalls` vào bảng bằng ba con số bạn tự chọn, rồi viết **một** câu kết luận mà **chỉ** `ncalls` cung cấp (gợi ý: `chuan_hoa` được gọi rất nhiều lần).

3. **Profiler hay benchmark.** Chọn dụng cụ cho năm tình huống và nói **một** lý do cho mỗi lựa chọn (`timeit`, `cProfile`+`pstats`, `tracemalloc`, hoặc "cả hai theo thứ tự"):
   - (a) Chương trình chạy chậm; bạn chưa biết chậm ở đâu.
   - (b) Cần biết hai cách viết một hàm tính phí, cách nào ít thao tác hơn trên cùng dữ liệu.
   - (c) Cần biết dòng nào đang giữ thêm nhiều object nhất.
   - (d) Cần chứng minh "bản B trả kết quả giống bản A".
   - (e) Một đồng nghiệp nói: "`len()` nhanh gấp 20 lần vòng lặp Python, em đo `cProfile`".
   - Câu chốt: tình huống nào mà dùng **sai** dụng cụ còn tệ hơn là không đo? Nói bằng một câu về *cái bạn sẽ tin sai*.

4. **Setup nằm ở đâu.** Cho:
   ```python
   from timeit import timeit

   timeit("sum([x * x for x in range(1000)])", number=100)
   ```
   - Câu này đo cái gì? Viết lại để đo **tổng của các bình phương** mà không dựng list mỗi lần, và giải thích bằng một câu vì sao hai phiên bản không so được với nhau.
   - Chạy `timeit("len(data)", setup="data = list(range(1000))", number=1000)`. Setup chạy mấy lần? Kiểm bằng một `setup` in ra dấu vết (một biến đếm), rồi ghi con số.
   - Nếu dữ liệu vào là 4 000 000 phần tử, `number` nên là bao nhiêu để một phép đo không biến thành "cafe break"? Dụng cụ nào của bài này sinh ra để khỏi phải đoán con số đó, và nó trả về gì?
   - Trả lời: `number` và `repeat` khác nhau ở trục nào, và vì sao đổi một cái không phải là đổi cái kia?

5. **Nông hay sâu.** Cho:
   ```python
   import sys

   a = list(range(1000))
   b = [[i] for i in range(1000)]
   ```
   - Dự đoán rồi đo: `sys.getsizeof(a)` vs `sys.getsizeof(b)`; và `sys.getsizeof(b)` vs `sum(sys.getsizeof(x) for x in b)`.
   - Hai phép so sánh đó cho bạn biết gì về **hình dạng**, và vì sao cả hai đều **không** trả lời "cụm này tốn bao nhiêu"?
   - Dùng `tracemalloc` để chỉ ra **dòng** tạo ra phần cấp phát lớn nhất cho `b`. In ra: tên file + boolean "đúng là file này", không in số byte.
   - Trả lời bằng một câu: vì sao `tracemalloc` không cho bạn "RAM của tiến trình", và bài này nói ngoài phạm vi ở chỗ nào (dựa vào câu tài liệu về domain)?
