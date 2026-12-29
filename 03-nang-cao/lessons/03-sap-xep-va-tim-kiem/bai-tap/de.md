# Bài 03 — Bài tập

> Track: Nâng cao (Advanced) · Bài 03
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý: tiền đề của tìm nhị phân, hai hàm `bisect` không giống nhau, `sorted` khác `sort` ở đâu, tie-break nằm ở đâu, và vì sao "một lần tìm" không cần sắp xếp. **Đoán trước, chạy sau**, như mọi khi. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Nhị phân đi mấy bước?**
   ```python
   def dem_vong(ds, x):
       trai, phai, vong = 0, len(ds), 0
       while trai < phai:
           vong += 1
           giua = (trai + phai) // 2
           if ds[giua] < x:
               trai = giua + 1
           else:
               phai = giua
       return vong
   ```
   - Điền bảng **3 dòng × 3 cột** (`n = 100, 1000, 10000` × `x = 0`, `x = n − 1`, `x = n`) bằng con số bạn đoán.
   - Chạy `dem_vong(list(range(n)), x)` để kiểm. Máy soạn bài: với `n = 1000`, ba câu hỏi trả về `10`, `10`, `9`.
   - Trả lời: vì sao con số **không** luôn đúng bằng `⌈log2 n⌉` (với `n = 1000` là 10), và bất đẳng thức nào mới là phát biểu đúng? Khi `x = 0`, thuật toán luôn đi về phía nào?

2. **Hai hàm, một chỗ đứng.** Cho `lap = [1, 2, 2, 2, 2, 5, 8]`.
   - Không chạy: điền bảng cho `x` lần lượt là `0, 1, 2, 3, 5, 8, 9` với ba cột: `bisect_left`, `bisect_right`, `phải_chung_quan = "x có trong list không"`.
   - Chạy để sửa bảng. Máy soạn bài cho `x = 2`: `1`, `5`, và hiệu hai cột là `4`.
   - Trả lời: với `x = 3` (không có trong list), hai cột `bisect` cho kết quả **ra sao**? Từ đó phát biểu `bisect_right − bisect_left` là đại lượng gì, và `bisect_left` một mình dùng được để đếm số phần tử **nhỏ hơn** `x` không — kiểm bằng `sum(1 for v in lap if v < x)`.

3. **Ai trả về cái gì.** Không chạy, viết kết quả của từng dòng:
   ```python
   ds = [3, 1, 2]
   a = ds.sort()
   b = sorted(ds)
   print(a, b, ds)
   ```
   - Chạy, so với đoán. Máy soạn bài: `None [1, 2, 3] [1, 2, 3]`.
   - Trả lời: nếu dòng thứ hai là `b = sorted([3, 1, 2])` thì `b` là gì, và `ds` còn là `[1, 2, 3]` không? Giải thích vì sao ngôn ngữ để `list.sort()` trả `None` thay vì trả chính list cho tiện.

4. **Một key, hai tiêu chí.** Cho:
   ```python
   HOC_VIEN = [("A", 88), ("B", 48), ("F", 48), ("D", 94), ("E", 48)]
   ```
   - Viết `sorted(...)` **một lần duy nhất** để được: điểm giảm dần, hòa điểm thì mã tăng dần. Chạy và in danh sách mã.
   - Viết bản "hai lần sắp" (tiêu chí phụ trước, tiêu chí chính sau) và kiểm hai bản bằng `==`.
   - Trả lời: trong bản của bạn, `B` và `F` (cùng 48) đứng theo thứ tự nào, và điều đó đến từ đâu — từ `reverse`, từ key, hay từ tính ổn định? Kiểm bằng cách đổi **đầu vào** thành `[("F", 48), ("B", 48)]` và chạy lại cả hai bản.

5. **Một câu hỏi, đáng sắp không?** Cho `diem = [88, 48, 87, 94, 30, 48, 84, 78, 16, 52]` và câu hỏi "có ai đạt 94 không".
   - Ba cách: `94 in diem`, `94 in sorted(diem)`, `bisect_left(sorted(diem), 94)` cộng kiểm tra phần tử. Viết ra chi phí của từng cách cho **một** câu hỏi.
   - Giờ giả sử có **10 000** câu hỏi trên cùng dữ liệu đứng yên. Viết lại chi phí và chọn cách. Chỉ rõ chỗ nào bạn vừa "trả tiền một lần để những lần sau rẻ".
   - Trả lời: nếu mỗi câu hỏi kèm một lần **chèn** điểm mới vào danh sách đã sắp, chi phí chèn là gì, và vì sao (đọc lại câu `insort` trong tài liệu `bisect`)?
