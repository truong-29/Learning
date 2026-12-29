# Bài 01 — Bài tập

> Track: Nâng cao (Advanced) · Bài 01
> Độ khó: Khó (Hard)

Ba bài sau không chấm "code có chạy không"; chúng chấm **lập luận**: một con số phải đến từ đâu, một phát biểu `O(...)` phải có điều kiện nào đi kèm, và một hàng đợi phải có **bất biến** gì để bạn được phép nói chi phí của nó. Mọi số liệu in ra trong đề đều đã đo trên CPython 3.11.9 — bạn có quyền không tin và đo lại. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Hai hàm cùng "tuyến tính", hai số phận khác nhau.** Cho hai cách đếm số người dùng khác nhau trong một log (`dem_quet` viết tay chính là `x not in da`, nhưng đếm được số phép so sánh):
   ```python
   def dem_quet(ds):
       """Vong trong la `x not in da` viet tay de dem phep so sanh."""
       da, so = [], 0
       for x in ds:
           for t in da:
               so += 1
               if t == x:
                   break
           else:
               so += 1
               da.append(x)
       return so, len(da)


   def dem_set(ds):
       da, so = set(), 0
       for x in ds:
           da.add(x)
           so += 1
       return so, len(da)
   ```
   Trong đó `ds` là `n` dòng và `k` là số nhãn **phân biệt** (`ds = [f"U{i % k}" for i in range(n)]`).
   - Đoán trước khi chạy: ở `n = 1 000`, hai hàm chênh nhau bao nhiêu lần khi `k = 50`? Còn khi `k = 1 000`?
   - Chạy cho bốn cặp `(n, k)`: `(1000, 50)`, `(100 000, 50)`, `(1000, 1000)`, `(100 000, 1000)`. Trên máy soạn bài: `dem_quet` theo thứ tự là **25 500**, **2 550 000**, **500 500**, **50 050 000**, trong khi `dem_set` luôn đúng bằng `n` — tức tỉ số là **25,5× ; 25,5× ; 500,5× ; 500,5×**.
   - Trả lời ba câu: (a) viết chi phí của `dem_quet` theo **cả** `n` và `k`; (b) vì sao **nhân `n` lên 100 lần không đổi tỉ số**, trong khi **nhân `k` lên 20 lần thì đổi hẳn**? (c) có được kết luận "`dem_set` luôn nhanh hơn" không — đưa ra **một** bộ dữ liệu mà hai hàm gần như bằng nhau; rồi dùng chính giá trị `len(da)` mà hai hàm trả về để nói xem về **bộ nhớ** chúng khác nhau ở đâu và không khác nhau ở đâu.
   - Kết luận: câu nào trong bốn phát biểu sau mô tả **đúng nhất** `dem_quet`, và vì sao? `O(n²)` · `O(n·k)` · `O(n)` với hằng số lớn · "không kết luận được nếu chưa nói `k` là gì".

2. **Báo cáo "top 3 nhãn đến từ đầu" trên một stream.** Điểm khởi đầu (chạy đúng, nhưng giữ lại mọi thứ):
   ```python
   def top_ba(dong):
       """`dong` la mot iterable cac chuoi nhan."""
       dem = {}
       da_xem = []
       for nhan in dong:
           da_xem.append(nhan)                 # de lan sau con biet thu tu?
           dem[nhan] = dem.get(nhan, 0) + 1
       sap = sorted(dem, key=lambda t: (-dem[t], t))
       return sap[:3], len(da_xem)
   ```
   Ràng buộc của bài (đây là phần được chấm, không phải trang trí):
   - dữ liệu là **một lượt duyệt** (iterator của Bài 07 — đọc xong là hết, không quay lại được);
   - bộ nhớ phụ phải là `O(k)` theo **số nhãn phân biệt**, không được có danh sách nào dài theo số dòng;
   - kết quả phải **deterministic**: hòa số lượt thì lấy theo thứ tự từ điển nhỏ hơn (đúng quy tắc `key` ở trên);
   - sau mỗi bước `them(nhan)`, câu hỏi "top 3 hiện tại là gì?" phải trả lời được bằng chi phí **không đổi** theo số dòng đã đọc.
   - Viết lại hàm thỏa bốn ràng buộc trên; nêu **bất biến** mà cấu trúc phụ của bạn luôn giữ (đừng mô tả code — hãy phát biểu cái gì luôn đúng), và chứng minh bằng bất biến đó rằng mỗi thao tác có chi phí như bạn đã tuyên bố.
   - Trả lời: bộ đếm `dem` đã là `O(k)`; vậy dòng `da_xem` mua cho bạn cái gì, và bạn đã thay nó bằng gì? Nếu `k` **không** bị chặn (mỗi dòng một nhãn), giải pháp của bạn còn `O(k)` bộ nhớ — lúc đó nói rõ giới hạn thật sự của bài toán, đừng hứa "đã hết bộ nhớ".
   - Kiểm chứng: chạy trên `["A"] * 40 + ["B"] * 30 + ["C"] * 30 + ["D"] * 5` với hai phiên bản và so kết quả.

3. **Hàng đợi hai list, và chỗ mà "O(1) mỗi lần" sụp đổ.** Cho hàng đợi naive:
   ```python
   class HangDoiList:
       def __init__(self):
           self.ds = []

       def them(self, x):
           self.ds.append(x)

       def lay(self):
           return self.ds.pop(0) if self.ds else None
   ```
   - Xây `HangDoiHaiList` bằng **đúng hai list** (`vao` và `ra`), không dùng `deque`, không dùng kiến thức chưa học. Phải giữ nguyên thứ tự FIFO, và `lay` trả `None` khi rỗng.
   - Đơn vị chi phí của bài này là **một phần tử bị chép sang ô nhớ khác = 1**. Theo đó: `append` = 0 (tạm bỏ qua chuyện cấp phát lại — mục 1.8 đã tách riêng việc đó), `pop()` ở đuôi = 0, `pop(0)` trên list độ dài `L` = `L − 1`, và `danh_sach[::-1]` độ dài `L` = `L`.
   - Bọc cả hai lớp bằng bộ đếm theo đơn vị đó, rồi chạy **hai kịch bản** với `m = 1000`:
     - *khoi – loai*: 1 000 lần `them` rồi 1 000 lần `lay`;
     - *xen ke*: `them`, `lay`, `them`, `lay`, … 1 000 cặp.
     Trên máy soạn bài: khoi–loại là **499 500** (naive) so với **1 000** (hai list); xen kẽ là **0** so với **1 000**.
   - Giải thích bằng **bất biến** — mỗi phần tử bị chép tối đa bao nhiêu lần trong suốt vòng đời của nó? — chứ không bằng một ví dụ đơn lẻ; rồi phát biểu chi phí amortized của `them`/`lay` **cho từng kịch bản**.
   - Trả lời: vì sao cùng một cặp cấu trúc lại cho hai bảng số ngược nhau như vậy (kịch bản thứ hai, bản "tệ" lại là bản hai list)? Điều đó nên thay đổi **cách bạn mô tả độ phức tạp** của một hàm trong code review ra sao?
   - Mở rộng (không bắt buộc): đo lại kịch bản *xen ke* nhưng cứ `them` **hai** lần rồi mới `lay` một lần. Bảng số của bạn ra sao, và phát biểu "mỗi phần tử bị chép tối đa một lần" còn đúng không?
