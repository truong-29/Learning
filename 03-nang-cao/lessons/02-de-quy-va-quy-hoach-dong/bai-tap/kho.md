# Bài 02 — Bài tập

> Track: Nâng cao (Advanced) · Bài 02
> Độ khó: Khó (Hard)

Ba bài sau chấm **lập luận về mô hình**, không phải số dòng code: một hàm đệ quy đúng vẫn có thể sai vì state chọn sai; một memo đúng vẫn có thể không dùng được vì nó không trả nổi bộ nhớ; và một cấu trúc dữ liệu tự tham chiếu sẽ chỉ cho bạn thấy giới hạn thật của đệ quy. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Làm phẳng, và cái bẫy tự tham chiếu.**
   ```python
   def lam_phang(ds):
       ket = []
       for x in ds:
           if isinstance(x, list):
               ket.extend(lam_phang(x))
           else:
               ket.append(x)
       return ket
   ```
   - Chạy với `[1, [2, [3, [4]], 5], [[6]]]` (máy soạn bài: `[1, 2, 3, 4, 5, 6]`). Viết base case và đại lượng giảm bằng lời.
   - Thêm một tham số trả về **độ sâu lớn nhất** đã gặp (bản nâng cấp vẫn phải trả list phẳng như cũ — thêm một giá trị thứ hai trong tuple).
   - Bây giờ dựng một danh sách **tự tham chiếu**: `a = [1, [2]]; a[1].append(a)`, rồi gọi `lam_phang(a)`. Chạy và chép nguyên văn thông báo lỗi. Trả lời ba câu: (a) đây có phải "quên base case" không — base case của hàm này rõ ràng tồn tại mà?; (b) điều kiện "bài toán con nhỏ hơn và hữu hạn" đã bị vi phạm ở đâu; (c) cần thêm thông tin gì để hàm dừng được, và nó đổi chi phí thành gì (đừng viết code đầy đủ — chỉ nêu và vì sao đủ).

2. **Memo đúng cơ chế, sai state.** Đây là bài "không được bước 2 bậc hai lần liên tiếp" của phần Trung bình, nhưng có người đã memo hóa theo mỗi `t`:
   ```python
   # ❌ Cố ý sai: bảng chỉ theo `con`, trong khi luật phụ thuộc bước trước
   def cach_sai_1d(t):
       nho = {0: 1}

       def quy(con):
           if con in nho:
               return nho[con]
           if con < 0:
               return 0
           nho[con] = quy(con - 1) + quy(con - 3)
           return nho[con]

       return quy(t)
   ```
   - Chạy 13 giá trị đầu. Máy soạn bài:
     ```text
     sai 1D : [1, 1, 1, 2, 3, 4, 6, 9, 13, 19, 28, 41, 60]
     dung 2D: [1, 1, 2, 4, 6, 11, 20, 34, 60, 106, 185, 325, 571]
     ```
   - Hàm trên **không hề gọi** nhánh bước-2 nào. Tìm dòng đó và giải thích: nó đang âm thầm trả lời **bài toán nào khác**? Phát biểu bài toán đó bằng một câu.
   - Trả lời: vì sao lỗi này **không thể** bị bắt bởi một test "kết quả có phải số không", và cần loại test nào để bắt được nó? Viết (bằng lời, không cần code) một test giữ hành vi cho `t = 4`.
   - Mở rộng: đếm **khóa thực sự nằm trong cache** của bản 2 chiều đúng, bằng `len(nho)` ngay sau một lời gọi. Máy soạn bài, với khóa `(con, buoc_truoc)` và hai base case (`con == 0`, `con < 0`) trả lời trực tiếp không qua cache: `t = 12` cho **31** khóa, `t = 10` cho **25**, `t = 8` cho **19**. Không phải `t+1`, cũng không phải `4·(t+1)` — suy ra công thức theo `t` từ ba điểm đó rồi kiểm lại bằng `t = 6`. Trả lời tiếp: nếu thêm luật "không được bước 1 bậc hai lần liên tiếp" **cùng lúc** với luật cũ thì hệ số nào trong công thức của bạn đổi, và hệ số nào giữ nguyên? (Đừng đoán: chạy rồi so — và nhớ rằng bản 1 chiều ở đầu bài chỉ nhớ `t+1` khóa vì nó **không** cache cho `con < 0`.)

3. **Bộ nhớ là ràng buộc, không phải chi tiết.** Cho bài đếm cách lên thang máy (bước 1–3).
   ```python
   def cach_bang(t):
       bang = [0] * (t + 1)
       bang[0] = 1
       for h in range(1, t + 1):
           bang[h] = sum(bang[h - bac] for bac in (1, 2, 3) if h - bac >= 0)
       return bang[t]
   ```
   - Viết `cach_lan(t)` **chỉ giữ ba số hạng trước** (không có list nào độ dài `t`), và chứng minh nó cho cùng kết quả với `cach_bang` trên toàn bộ `t` từ 0 đến 40 (máy soạn bài: `23837527729` tại `t = 40`).
   - Trả lời ba câu: (a) vì sao **đệ quy top-down** của cùng bài này không thể bỏ bảng memo của nó, còn bản bottom-up thì bỏ được — khác nhau nằm ở thông tin nào tại thời điểm cần trả lời?; (b) với state hai chiều kiểu "còn `i` món, còn `S` đồng" (bài Trung bình 3), dung lượng bảng là gì theo `n` và `S`, và bao nhiêu **byte** thì một bảng 5 triệu ô là "quá nhiều" — ước lượng của bạn phải dựa trên số đo, không dựa vào cảm giác; để bạn không phải đoán mò, đây là số đo trên chính máy này: `sys.getsizeof(0)` là **28**, `sys.getsizeof([0] * 10000)` là **80056**; (c) nếu chỉ được giữ **một** số nguyên, bạn còn trả lời được câu hỏi nào và mất câu hỏi nào?
   - Thiết kế (phần khó nhất, chấm cao nhất): người dùng muốn "top 3 giá trị `t` gần nhất" mỗi khi `t` tăng 1, với bộ nhớ không đổi. Phát biểu **bất biến** của cấu trúc phụ bạn giữ, và chứng minh mỗi thao tác là `O(1)` theo đúng nghĩa của Bài 01 (chia đều, không phải luôn luôn).
