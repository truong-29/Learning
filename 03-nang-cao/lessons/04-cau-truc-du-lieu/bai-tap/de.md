# Bài 04 — Bài tập

> Track: Nâng cao (Advanced) · Bài 04
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý: chiều vào–ra của stack và queue, một con trỏ bị đứt, Python gọi đúng cái dunder nào, base case của hàm cây, và bucket của một hàm băm. **Đoán trước, chạy sau**, như mọi khi. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Một đầu hay hai đầu.** Không chạy, viết kết quả của ba dòng:
   ```python
   ngan = [1, 2, 3]
   print(ngan.pop(), ngan)

   hang_doi = [1, 2, 3]
   print(hang_doi.pop(0), hang_doi)

   from collections import deque
   d = deque([1, 2, 3])
   print(d.popleft(), list(d))
   ```
   - Chạy để kiểm. Máy soạn bài: `3 [1, 2]`, rồi `1 [2, 3]`, rồi `1 [2, 3]`.
   - Trả lời: dòng nào đang dùng list như một **stack**, dòng nào đang dùng nó như một **queue**? Dòng queue đó trả giá gì mà hai dòng kia không trả (gợi ý: mục 1.3, và con số 49 995 000)?
   - Thêm một câu: `deque` có phải là "list tốt hơn" không? Chỉ ra **một** việc mà `deque` làm chậm hơn list, và dẫn chứng tài liệu đã được trích ở mục 1.3.

2. **Đứt xích.** Ba node được nối bằng tay:
   ```python
   class No:
       def __init__(self, gia_tri, ke=None):
           self.gia_tri = gia_tri
           self.ke = ke


   giua = No(2)
   dau = No(1, giua)
   giua.ke = No(3)
   ```
   cùng hàm duyệt (đúng mẫu `duyet` ở mục 1.4):
   ```python
   def duyet(dau):
       ket = []
       current = dau
       while current is not None:
           ket.append(current.gia_tri)
           current = current.ke
       return ket
   ```
   - Đoán `duyet(dau)`, rồi chạy. Máy soạn bài: `[1, 2, 3]`.
   - Thực hiện `giua.ke = None`. **Không chạy**: danh sách nào còn được duyệt ra, và vì sao node 3 **biến mất hoàn toàn** chứ không báo lỗi? Chạy để kiểm (máy soạn bài: `[1, 2]`, độ dài `2`).
   - Trả lời: bất biến nào của cấu trúc đã bị phá? Nếu class giữ `so_luong = 3`, sau thao tác trên thì `len()` nói gì và `len(duyet(dau))` nói gì?
   - Mở rộng (ngẫu nhiên, không cần code): nếu `current.ke` trỏ ngược về `dau` thì `duyet` chạy ra sao? Đây là lỗi số 5 hay lỗi số 3 của trang Lỗi thường gặp?

3. **Python gọi cái nào trước.** Cho class tự phát hiện mọi lời gọi:
   ```python
   class PhatHien:
       def __init__(self, data):
           self.data = data

       def __contains__(self, x):
           print("  goi __contains__")
           return x in self.data

       def __len__(self):
           print("  goi __len__")
           return len(self.data)

       def __iter__(self):
           print("  goi __iter__")
           return iter(self.data)
   ```
   - Viết ra **đoạn in hoàn chỉnh** (cả thứ tự lẫn nội dung) cho chuỗi lệnh: `2 in p`, `len(p)`, `bool(p)`, `if p:`, `sum(p)` với `p = PhatHien([1, 2, 3])`.
   - Chạy. Máy soạn bài in, theo đúng thứ tự: `goi __contains__` rồi `True`; `goi __len__` rồi `3`; `goi __len__` rồi `True`; `goi __len__` rồi `vao nhanh`; `goi __iter__` rồi `6`.
   - Trả lời: phép nào **không** gọi `__iter__` dù object có `__iter__`? Vì sao `bool(p)` không cần bạn viết `__bool__`?
   - Xóa `__contains__` khỏi class (xóa hẳn dòng, không thêm gì). Chạy lại `2 in p`. Kết quả có đổi không, số dòng in ra có đổi không, và **chi phí** đổi từ gì thành gì với `data` dài 1 000 phần tử?

4. **Đếm lá, và base case nói dối.** Cây biểu diễn bằng dict lồng:
   ```python
   CAY = {"a": {}, "b": {"c": {}, "d": {}}, "e": {}}
   ```
   - Viết `dem_la(cay)` trả về số node không có con (máy soạn bài: **4**), và `dem_tat_ca(cay)` đếm mọi node kể cả gốc (máy soạn bài: **6**).
   - Chạy `dem_la({})` và `dem_la({"x": {}})`. Máy soạn bài: **1** và **1**. Dòng nào trong hàm của bạn tạo ra con số đó?
   - Trả lời: `dem_la({})` trả `1` là **đúng** hay **sai** theo định nghĩa "lá = node không có con"? Ai trả lời câu này — hàm, hay cách bạn gọi nó? Viết một dòng docstring chốt định nghĩa.
   - Nếu bạn dùng `if not cay` để nhận lá, chuyện gì xảy ra khi một thư mục rỗng **có nghĩa là "chưa có gì để đếm"**? Sửa bằng cách đổi **điều kiện**, không đổi dữ liệu.

5. **Ba khóa, bốn bucket.** Cho `ma_hoa = lambda s: len(s) % 4` và sáu khóa `["an", "uc", "my", "nhat", "han", "ly"]`.
   - Không chạy: dựng bảng `bucket -> danh sách khóa theo thứ tự chèn`. Chạy để kiểm. Máy soạn bài: bucket `0` có `['nhat']`, bucket `2` có `['an', 'uc', 'my', 'ly']`, bucket `3` có `['han']`.
   - Trả lời ba câu: bucket dài nhất độ dài bao nhiêu (máy soạn bài: **4**)? Có bao nhiêu bucket **không** dùng (trên tổng số 4)? Muốn tra khóa `"my"` thì phải so sánh mấy lần (kể cả lần so với chính nó)?
   - Kiểm bằng code: đếm tổng số phép so sánh khi tra **cả sáu** khóa. Máy soạn bài: **12**.
   - Đổi hàm băm thành `lambda s: sum(ord(c) for c in s) % 4`. Đếm lại số phép so sánh. Máy soạn bài: **9**, và số bucket có dữ liệu đổi từ **3** lên **4**. Kết luận: cùng số bucket, vì sao chi phí khác nhau, và điều đó nói gì về câu "dict là `O(1)`" của Bài 01?
