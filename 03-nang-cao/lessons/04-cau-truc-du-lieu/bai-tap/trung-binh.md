# Bài 04 — Bài tập

> Track: Nâng cao (Advanced) · Bài 04
> Độ khó: Trung bình (Medium)

Ba bài dưới đây ghép cấu trúc tự viết với các bài trước: giao thức iterator của Bài 07 (Track 02), test giữ bất biến của Bài 11 (Track 02), "duyệt theo invariant" của Bài 03, và chi phí theo Bài 01. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Hàng đợi phải duyệt lại được.** Xây `HangDoiKham` bọc một `deque`, gồm `them(x)`, `lay()` (lấy phần tử cũ nhất), `__len__`, `__iter__`.
   - Viết `__iter__` sao cho **hai phép duyệt liên tiếp trên cùng một hàng đợi cho cùng kết quả** mà không làm mất phần tử nào. Chạy: `hd = HangDoiKham(); [hd.them(x) for x in "ABC"]`, rồi in `list(hd)` **hai lần**, rồi in `len(hd)`.
   - Kiểm bất biến bằng code, không bằng mắt: sau **mỗi** thao tác (cả `lay()`), `len(hd)` phải bằng `sum(1 for _ in hd)`. Viết vòng lặp thực hiện phép kiểm đó cho một chuỗi 20 thao tác trộn `them` và `lay`.
   - Bây giờ cố tình làm hỏng: đổi `__iter__` thành `return self`, và thêm `__next__` lấy một phần tử khỏi `deque` bên trong (hết thì raise `StopIteration`). Chạy lại **hai lần** `list(hd)` liên tiếp và ghi lại hiện tượng. Giải thích bằng **một luật** đã học ở Bài 07 (Track 02) — không phải bằng "nó bị hết".
   - Quyết định thiết kế (chọn một, và viết test cho lựa chọn của bạn): khi hàng đợi rỗng, `lay()` nên **trả `None`**, **raise**, hay **trả kèm cờ báo hết**? Dẫn chứng: `deque.popleft()` khi rỗng làm gì (đã đo ở mục 1.3), và bài học nào của Bài 03 (mục "kết quả hợp lệ nhưng sai tiền đề") áp dụng được ở đây.
   - Trả lời chi phí: `them`, `lay`, `len`, `for x in hd` mỗi thứ tốn bao nhiêu theo `n`? Phép nào **không** phải `O(1)` và vì sao điều đó có thể là chuyện bình thường?

2. **Cây tìm kiếm: invariant, độ sâu, và chỗ nó thua `bisect`.** Dùng `Node`/`chen`/`trung_tieu`/`do_sau` của mục 1.5, viết thêm `so_buoc_tim(root, x)` đếm số node đã ghé khi tìm.
   - Chèn 16 giá trị đã xáo trộn theo seed: `random.Random(3).shuffle(list(range(1, 17)))` → `ds_xao`. Kiểm **bất biến BST bằng kết quả duyệt**: `trung_tieu(goc) == sorted(ds_xao)`. Máy soạn bài: `ds_xao` là `[5, 12, 11, 14, 13, 4, 7, 1, 2, 16, 15, 6, 3, 9, 10, 8]`, phép so sánh trả `True`, `do_sau` là **6**.
   - Chèn cùng 16 giá trị **theo thứ tự tăng dần**. Máy soạn bài: `do_sau` là **16**. Hai cây có cùng tập giá trị — vì sao chiều cao khác nhau 10 đơn vị, và `log2 16 = 4` đứng ở đâu trong hai con số đó?
   - Đo `so_buoc_tim` trên cả hai cây cho `x = 1`, `x = 16`, và `x = 999` (không có trong cây). Máy soạn bài: cây xáo trộn là **3**, **4**, **4**; cây tăng dần là **1**, **16**, **16**. Vì sao hai cây **không cùng** số bước cho cùng một `x`, và vì sao `x = 999` vẫn phải đi hết đường?
   - So với Bài 03: dựng `ds = sorted(ds_xao)` rồi tra bằng `bisect_left`. Với **một** bảng đứng yên, ai thắng? Với bảng mà mỗi phút chèn thêm một điểm thi, ai thắng? Trả lời bằng chi phí **chèn** của mỗi bên, không bằng cảm giác "cây nghe hiện đại hơn".
   - Viết bằng lời **một** test (không cần code) bắt được lỗi "nhánh phải chèn sang nhánh trái" mà không cần biết đáp án đúng là bao nhiêu.

3. **Đồ thị bạn của một lớp.** Cho danh sách cạnh vô hướng:
   ```python
   CANH = [("An", "Binh"), ("Binh", "Cuong"), ("An", "Cuong"), ("Dung", "Ha"), ("Ha", "Le")]
   ```
   - Viết `them_canh(hinh, a, b)`, trong đó `hinh` là một dict mà mỗi giá trị là một `set` hàng xóm, sao cho cạnh luôn có **đủ hai chiều**. Sau khi nạp `CANH`, in ra `{dinh: sorted(hinh[dinh]) for dinh in sorted(hinh)}`. Máy soạn bài:
     ```text
     {'An': ['Binh', 'Cuong'], 'Binh': ['An', 'Cuong'], 'Cuong': ['An', 'Binh'], 'Dung': ['Ha'], 'Ha': ['Dung', 'Le'], 'Le': ['Ha']}
     ```
   - Viết `toi_duoc(hinh, bat)` bằng BFS (`deque` + `set` đã ghé). Máy soạn bài: từ `An` là `['An', 'Binh', 'Cuong']`, từ `Dung` là `['Dung', 'Ha', 'Le']`, và **2** thành phần liên thông trên **6** đỉnh.
   - Thêm cạnh `("Cuong", "Dung")` rồi đếm lại thành phần. Máy soạn bài: **1**. Phát biểu **bất biến** mà `them_canh` giữ (bằng một câu, có chữ "nếu và chỉ nếu" hoặc tương đương), và cho biết nếu quên một chiều thì `toi_duoc` trả lời sai ở ca nào — chạy thử để kiểm, đừng chỉ lập luận.
   - Chi phí: viết `T(V, E)` của `toi_duoc` và của phép kiểm `ke in da_ghe`. Nếu `da_ghe` là một **list** thay vì set, cấu trúc nào bên trong list đã làm việc đó chậm đi (gọi tên bài đã học)?
   - Mở rộng (không bắt buộc): "bạn của bạn" là `sorted({y for x in hinh["An"] for y in hinh[x]})`. Chạy và giải thích vì sao `An` có thể xuất hiện trong danh sách đó, và bạn có muốn loại nó không.
