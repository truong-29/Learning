# Bài 10 — Bài tập

> Track: Nâng cao (Advanced) · Bài 10
> Độ khó: Trung bình (Medium)

Ba bài yêu cầu bạn làm **cả vòng** measure → locate → hypothesis → change one → measure → verify, và trình bày kết luận bằng tên hàm, số đếm và quan hệ — không bằng giây, không bằng byte. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Tìm điểm nghét trong một workload nhiều hàm.** Cho bốn hàm (dán nguyên vào file của bạn, đừng đổi):

   ```python
   def chuan_hoa(dong):
       return [x.strip().lower() for x in dong]


   def dem_ky(du_lieu):
       dem = {}
       for x in chuan_hoa(du_lieu):
           dem[x] = dem.get(x, 0) + 1
       return dem


   def diem_nang(du_lieu):
       tong = 0
       for _ in range(400):
           for x in chuan_hoa(du_lieu):
               tong += len(x)
       return tong


   def chay(du_lieu):
       dem_ky(du_lieu)
       diem_nang(du_lieu)
       return len(du_lieu)
   ```

   - Bao `chay(du_lieu)` bằng `cProfile.Profile()` + `pstats` với `strip_dirs()` và `sort_stats("cumulative")`, rồi trích **tên** các hàm và `ncalls` của từng hàm (đừng in cả bảng). Máy soạn bài: cả bốn tên `chay`, `diem_nang`, `chuan_hoa`, `dem_ky` đều xuất hiện; dòng đầu theo cumulative là `chay`; `ncalls` của `chuan_hoa` **401**.
   - Từ dữ liệu đó, viết **một** giả thuyết theo mẫu "chỗ đắt là … vì …" — giả thuyết phải chỉ ra được **tên hàm** và **một cơ chế** (số lần gọi hay việc bên trong), không được chứa chữ "nhanh hơn".
   - Đổi **một** thứ theo giả thuyết. Chạy lại trích xuất. Trả lời hai câu: `ncalls` của `chuan_hoa` đổi thành gì, và `cumtime` còn đứng đầu là hàm nào?
   - Kiểm hành vi: `chay(du_lieu)` phải trả **cùng một giá trị** trước và sau. Viết phép kiểm đó thành một dòng, và nói vì sao nó là dòng quan trọng nhất trong bài.
   - Vì sao `chay` đứng đầu cumulative **không** có nghĩa `chay` tự thân đắt nhất? Trả lời bằng đúng hai cột tài liệu đã định nghĩa.

2. **So sánh công bằng, rồi nói điều được phép nói.** Với hai bản của cùng một việc (bản lồng `O(n·m)` và bản một dict như trong `do_dan.py`):
   - Ghi **bốn** tham số của phép đo trước khi đo: `stmt`, `setup`, `number`, `repeat`. Hai bản phải dùng **bốn** giá trị này như nhau, khác nhau đúng một chỗ.
   - Đo bằng `timeit.repeat`, và chỉ trình bày: độ dài list, "tất cả dương", "bao nhiêu giá trị phân biệt", và **quan hệ** giữa `min` hai bên. **Không** viết giây vào kết luận.
   - Chạy lại **một lần nữa** ở một thời điểm khác (mở thêm vài ứng dụng, hoặc đơn giản là chờ). Quan hệ còn như cũ không? Nếu không, kết luận của bạn ở bước trên cần sửa chữ nào?
   - Viết câu kết luận cuối cùng dưới dạng **một** phát biểu có điều kiện ("trên máy này, với dữ liệu này, số vòng này, …") — và câu thứ hai nói rõ phát biểu đó **không** cho phép điều gì (assert trong CI? chọn thuật toán cho dữ liệu gấp 100 lần? both?).
   - Câu bẫy: nếu bạn đổi sang `repeat=15` và `number` tăng gấp đôi, cái nào trong hai thay đổi đó có thể làm **kết luận quan hệ** thay đổi, và vì sao?

3. **`getsizeof` hay `tracemalloc` — chọn đúng cái cho đúng câu.** Cho cùng một object:
   ```python
   cum = {"ds": [[i for i in range(200)] for _ in range(300)]}
   ```
   - Câu A: "riêng cái dict `cum` chiếm bao nhiêu?" — dụng cụ nào, và con số đó nói được gì về 300 list bên trong?
   - Câu B: "đoạn code nào đang cấp phát nhiều nhất?" — dụng cụ nào, và bạn giới hạn phạm vi đo ở đâu (trước/sau dòng nào)?
   - Đo A và B trên máy của bạn. Trình bày **toàn bộ** bằng boolean/quan hệ: `getsizeof(cum) < sum(getsizeof(x) for x in cum["ds"])`, "dòng cấp phát nằm trong file này", "tổng delta dương", "peak ≥ current". Không in byte.
   - Thêm một vòng `for` dựng 100 000 tuple ngắn rồi `del` ngay. Phép đo `tracemalloc` nào (current/peak/delta) bắt được dấu vết của việc đó, và vì sao? Đây là chỗ `peak` khác `current` một cách có nội dung.
   - Vì sao **không** được kết luận "toàn bộ tiến trình tốn X MB" từ hai phép đo này? Trích đúng câu tài liệu về domain.
