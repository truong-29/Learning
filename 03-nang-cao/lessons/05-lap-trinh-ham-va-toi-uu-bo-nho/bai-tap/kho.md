# Bài 05 — Bài tập

> Track: Nâng cao (Advanced) · Bài 05
> Độ khó: Khó (Hard)

Ba bài sau chấm **lập luận về biểu diễn và hợp đồng**: một đường ống phải chứng minh được nó giữ ít dòng sống; một refactor phải giữ hành vi mà không được đổi hợp đồng; và một module phải bị buộc tội đúng chỗ. Không bài nào cần API lạ, không bài nào cần nhớ số byte. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Top-k trong bộ nhớ chặn.** Cho stream các cặp `(nhãn, số_lần)`:
   ```python
   DU_LIEU = [("alpha", 3), ("beta", 9), ("gamma", 9), ("delta", 1),
              ("epsilon", 7), ("zeta", 9), ("eta", 2)]
   ```
   Quy tắc nghiệp vụ: lấy **top 3** theo `số_lần` giảm dần; hòa thì `nhãn` tăng dần. Máy soạn bài: `['beta', 'gamma', 'zeta']`.
   - Bản ngây thơ: `sorted(dong, key=...)[:3]`. Trả lời ba câu: nó giữ bao nhiêu dòng trong RAM; `T(n)` của nó theo `n` (số dòng) và `k`; và vì sao với `n = 50 000` thì `sys.getsizeof(list(...))` là **444 376** byte (đã đo) mà `sys.getsizeof(generator)` chỉ **200** byte — hai con số đó có nghĩa là gì và **không** có nghĩa là gì?
   - Viết `top_k(dong, k)` duyệt stream **một lượt** và tại mọi thời điểm giữ nhiều nhất `k + c` bản ghi với `c` không đổi theo `n` (không `sorted` toàn bộ, không `list(...)`). Nói **bất biến** của buffer trước khi viết code.
   - Kiểm cả hai bản trùng nhau trên `DU_LIEU` **và** trên ít nhất ba dữ liệu biên: toàn bộ bằng nhau, `n < k`, `k = 1`. Bạn có bắt buộc phải viết cả ba dữ liệu đó không, hay có cách sinh tổng quát?
   - Mở rộng (phần khó nhất): cùng một lượt duyệt, phải trả về **cả** `(top 3, tổng số dòng, số nhãn phân biệt)`. Cái nào trong ba thứ đó không được phép làm buffer phình theo `n`, và vì sao? Trả lời bằng chi phí bộ nhớ phụ, không bằng tên cấu trúc.
   - Nếu nguồn **đã** là một list có sẵn (đọc cả file vào rồi mới stream), thì `top_k` của bạn tiết kiệm được gì — nói chính xác, đừng nói "tiết kiệm bộ nhớ"?

2. **Refactor biểu diễn node mà không đổi hành vi.** Cho cấu trúc của Bài 04:
   ```python
   class NodeThuong:
       def __init__(self, gia_tri, ke=None, cha=None):
           self.gia_tri, self.ke, self.cha = gia_tri, ke, cha
   ```
   - Viết `NodeDinh` dùng `__slots__` cho đúng ba tên, và `NodeMo(NodeDinh)` không khai báo gì thêm. Điền bảng đoán `hasattr(o, "__dict__")` cho `NodeThuong(1)`, `NodeDinh(1)`, `NodeMo(1)`, rồi chạy. Máy soạn bài: `[True, True, True]` — **cả ba** đều `True`.
   - Trả lời: vì sao `NodeDinh` vẫn có `__dict__` dù nó khai báo `__slots__`? (Đọc lại mục 1.6, nhưng chú ý: ở đây **class cha** mới là nguồn của vấn đề.) Sửa bằng cách nào mà vẫn giữ `NodeThuong` cho nơi khác dùng?
   - Với mỗi class trong bảng, cho biết phép gán nào thành công và phép gán nào raise `AttributeError`: `.gia_tri = 5`, `.ten = "x"`. Chép nguyên văn thông báo lỗi (nếu có).
   - Viết **một** test duy nhất chạy trên cả ba class, chứng minh hành vi đi–duyệt–trả-về không đổi (gợi ý: dùng một hàm nhận class làm tham số). Test đó **không** kiểm điều gì, và vì sao điều đó là đúng?
   - Thiết kế: bạn có 3 triệu node hình dạng cố định, mỗi node được sinh ra rồi chết trong 20 ms. `__slots__` có đáng dùng không? Trả lời bằng **ba** ý: chi phí thật đang nằm ở đâu, bằng chứng nào bạn cần trước khi đổi, và rủi ro thiết kế nào bạn vừa mở ra cho người subclass sau này.

3. **Ba chỗ rò trong một module.** Cho:
   ```python
   CACHE = {}
   TONG = [0]


   def ghi(ma, gia_tri):
       CACHE[ma] = gia_tri
       return CACHE


   def dem_ma(ma, so_lan=[]):
       so_lan.append(ma)
       return len(so_lan)


   def cong_them(x):
       TONG[0] += x
       return TONG[0]
   ```
   - Máy soạn bài: `dem_ma("a")`, `dem_ma("a")`, `dem_ma("b")` trả về lần lượt `1 2 3` — ba lần gọi "độc lập trên giấy" cho ba kết quả khác nhau, đúng cơ chế đã đo ở mục 1.2 (cái list mặc định tích lũy `['a', 'a', 'b']`); `ghi("a", 1)` rồi `ghi("b", 2)` trả về **hai tên của cùng một dict** (`is` → `True`), và `CACHE` sau đó là `{'a': 1, 'b': 2}`. Giải thích từng hiện tượng bằng **một** câu, chỉ mặt đúng dòng.
   - Với mỗi hàm, viết lại **hợp đồng** thành một dòng docstring: hàm được phép đổi gì, không được đổi gì, trả về object mới hay dùng lại. Sau đó xếp loại: hàm nào *có thể* giữ nguyên nếu hợp đồng được viết rõ, hàm nào *bắt buộc* phải sửa — và vì sao?
   - Thiết kế test: viết bằng lời (không code) **một** chiến lược chạy test sao cho nếu ai đó đưa trở lại một trong ba rò, test đỏ. Chiến lược của bạn có phụ thuộc thứ tự test không — và nếu có, điều đó tốt hay xấu?
   - Trả lời bằng Bài 01: hàm sửa `TONG` mỗi lần gọi là `O(1)`; hàm trả về `dict(CACHE)` để an toàn là `O(m)` với `m = len(CACHE)`. Nếu bạn gọi 100 000 lần trên cache 100 000 khóa, `T(n)` của phương án an toàn là gì, và có **hai** cách khác nhau để tránh `O(n·m)` mà vẫn giữ bất biến "người gọi không sửa được kho của mình" — nêu hai cách đó bằng một câu mỗi cách.
   - Câu mở (chấm cao nhất): trong Bài 06, nhiều thread sẽ gọi cùng một hàm đếm. Hãy nói **trước** một câu: kiểu rò nào trong ba kiểu trên sẽ còn nguy hiểm hơn khi có thread, và kiểu rò nào trở nên vô hại?
