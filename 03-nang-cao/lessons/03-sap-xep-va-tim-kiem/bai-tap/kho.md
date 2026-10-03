# Bài 03 — Bài tập

> Track: Nâng cao (Advanced) · Bài 03
> Độ khó: Khó (Hard)

Ba bài sau khó ở chỗ phải **giữ bất biến** khi ghép nhiều mảnh lại: một heap chỉ được chứa đúng một dòng của mỗi trang, một phép đếm phải phân biệt được `<` với `≤`, và ba tiêu chí trộn chiều phải cho ra đúng kết quả của một key duy nhất. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Gom `p` trang đã sắp, không chất tất cả vào RAM.** Một file log lớn được chia thành các *trang*; mỗi trang đã sắp tăng dần và được đọc vào dưới dạng một tuple. Cần lấy `k` giá trị nhỏ nhất của **toàn bộ** các trang mà không gộp rồi sắp lại.

   ```python
   TRANG = [(1, 5, 9, 40), (2, 3, 7, 20, 60), (4, 6, 8)]
   ```

   - Viết `gop_lech(cac_trang, k)` dùng `heapq`, với **bất biến**: heap chứa **đúng một** phần tử chưa xuất ra của mỗi trang.
   - Máy soạn bài trên `TRANG`: `gop_lech(TRANG, 5)` cho `[1, 2, 3, 4, 5]`, độ dài **lớn nhất** của heap trong suốt vòng lặp là **3** (bằng số trang, không phải 12), và tổng số lời gọi `heappush` + `heappop` là **10**. Hút sạch bằng `k = 12` cho `[1, 2, 3, 4, 5, 6, 7, 8, 9, 20, 40, 60]` và heap vẫn không bao giờ vượt **3**.
   - Đo lại trên `p = 8` trang, trang thứ `s` là `sorted(random.Random(s).sample(range(1000), 25))` với `s = 0..7` (tổng **200** phần tử), `k = 10`: máy soạn bài cho `[0, 13, 20, 22, 29, 29, 36, 37, 38, 41]`, heap tối đa **8**, **20** lời gọi heap.
   - Bản **không heap**: mỗi bước quét đầu của cả `p` trang để tìm giá trị nhỏ nhất. Đếm số phép so sánh: máy soạn bài được **15** cho `TRANG, k = 5` và **80** cho `p = 8, k = 10`.
   - Trả lời (ý này chiếm điểm lớn nhất): viết chi phí của hai bản theo `p`, `k`, `n`. Vì sao heap thắng khi `p` lớn — **dựa trên chiều cao của heap**, không dựa trên hai con số vừa đo? Con số **80** ở trên đến từ phép nhân nào?
   - Tiền đề và chỗ vỡ: (a) nếu một trang **rỗng** thì hàm của bạn trả lời gì, và nếu không chặn thì dòng nào explode? Kiểm bằng `[(4, 8), (), (1, 3, 9)]` — máy soạn bài: `k = 4` cho `[1, 3, 4, 8]`, `k = 10` cho `[1, 3, 4, 8, 9]`, và `[(), ()]` cho `[]`. (b) Nếu đẩy vào heap **giá trị trơ** thay vì tuple, sau một lần `heappop` thì thông tin nào đã mất khiến bất biến ở ý đầu không giữ được nữa?
   - Hòa giá trị: với `[[1, 1], [1, 1], [1, 1]]`, thứ tự ra (giá trị, số trang) trên máy soạn bài là `[(1, 0), (1, 0), (1, 1), (1, 1), (1, 2), (1, 2)]`. Kết quả đó là **tất định** hay trùng hợp? Nếu tuple trong heap là `(1, object())` hai lần thì chuyện gì xảy ra — và điều đó nói gì về yêu cầu của phần tử thứ hai?

2. **Đếm cặp theo tổng, và chỗ `<` chia tay `≤`.** Cho hai list `a`, `b` (mỗi list 1000 số) và ngưỡng `S`. Câu hỏi nghiệp vụ: có bao nhiêu cặp `(x, y)` với `x + y < S`?

   - Bản hai vòng: duyệt mọi ô. Bản một vòng: sắp `b` **một lần**, rồi mỗi `x` hỏi `bisect_left(b_da_sap, S - x)`.
   - Kiểm hai bản trên `random.Random(7)`, `randint(0, 50)`, độ dài 1000 mỗi list. Máy soạn bài: `S = 0` → **0**, `S = 20` → **97 007**, `S = 50` → **527 407**, `S = 101` → **1 000 000**, `S = 200` → **1 000 000**. Hai bản phải trùng ở **mọi** `S` bạn thử.
   - Case nhỏ để soi kỹ: `a = [3, 1, 4, 1, 5]`, `b = [9, 2, 6, 5]`, `S = 10`. Máy soạn bài: số cặp `< 10` là **12**, số cặp `≤ 10` là **16**; `bisect_left` cộng lại cho **12**, `bisect_right` cho **16**.
   - Cái bẫy nằm ở câu này: với `a = b = [0] * 1000` và `S = 0`, đáp án đúng của "`x + y < 0`" là **0**, nhưng máy soạn bài đo bản dùng `bisect_right` trả **1 000 000**. Giải thích bằng đúng một dòng: `S - x` đã trở thành gì, và `bisect_right` trên cột toàn `0` trả về chỉ số nào?
   - Chi phí: bản hai vòng chạm **1 000 000** ô. Bản bisect, đo bằng hàm đếm so sánh ở bài Easy 1 trên cột 1000 phần tử, cần **9–10** phép so sánh cho một câu hỏi (máy soạn bài: nhỏ nhất 9, lớn nhất 10 khi quét `x = -1 … 1000`), tức khoảng **10 000** cho 1000 câu hỏi khi cột 1000 phần tử, **cộng** chi phí sắp. Viết `T(n)` của từng bản, chỉ rõ hằng số nào bị bạn bỏ quên khi `n = 1 000 000`, và bản nào còn sống.
   - Tiền đề: phát biểu bất biến mà `b_da_sap` phải giữ để mọi phép `bisect` trong hàm là hợp lệ, rồi thêm **một dòng** (docstring hoặc kiểm tra) làm bất biến đó thành bắt buộc — nói rõ dòng đó đổi chi phí thành gì.
   - Mở rộng: đổi câu hỏi thành "bao nhiêu cặp có tổng **bằng đúng** `T`". Máy soạn bài trên `a`, `b` ở trên: `T = 10` → **4**, `T = 7` → **3**, `T = 99` → **0**. Hàm của bạn dùng phép trừ hai chỉ số nào, và vì sao cặp chỉ số đó lại là "độ dài đoạn" chứ không phải "vị trí"?

3. **Ba tiêu chí, hai chiều, và một key không đổi dấu được.** Báo cáo công nợ phải in theo thứ tự: **nhóm** tăng dần theo thứ tự nghiệp vụ `MI → HN → KD`; trong cùng nhóm, **số tiền giảm dần**; hòa tiền thì **tên tăng dần**; hòa cả tên thì **ngày tăng dần**.

   ```python
   CON_NO = [
       ("KD", "An", 12_000_000, "2026-03-01"),
       ("KD", "Binh", 12_000_000, "2026-01-15"),
       ("KD", "An", 12_000_000, "2026-05-20"),
       ("MI", "Tuan", 8_500_000, "2026-02-09"),
       ("MI", "Tuan", 8_500_000, "2026-04-04"),
       ("HN", "Duc", 8_500_000, "2026-06-30"),
       ("HN", "Le", 21_000_000, "2026-01-02"),
   ]
   TU_NHOM = {"MI": 0, "HN": 1, "KD": 2}
   ```

   - Viết bản **một key** (dùng `TU_NHOM` và `-`) và bản **ba lần sắp** dựa trên tính ổn định. Máy soạn bài: hai bản **bằng nhau**, và cặp (tên, ngày) in ra theo thứ tự là `[('Tuan', '2026-02-09'), ('Tuan', '2026-04-04'), ('Le', '2026-01-02'), ('Duc', '2026-06-30'), ('An', '2026-03-01'), ('An', '2026-05-20'), ('Binh', '2026-01-15')]`.
   - Giờ thử bản **hai lần sắp** kiểu "gộp hai tiêu chí phụ vào một lần": sắp theo `(ngay, ten)` trước rồi `(nhóm, -tien)`. Máy soạn bài: **không** bằng bản một key — ba mục cuối lần lượt là `Binh`, `An(03-01)`, `An(05-20)` thay vì `An`, `An`, `Binh`. Tìm đúng chỗ logic bị đảo: trong bản hai lần sắp, tiêu chí nào đang thật sự thắng khi hòa tiền?
   - Trả lời bằng một **quy tắc** (không phải một mẩu code): muốn `s1, s2, …, sm` tiêu chí phụ theo thứ tự ưu tiên giảm dần bằng kỹ thuật sắp nhiều lần, bạn phải sắp theo thứ tự nào, và mỗi lần sắp phải để `reverse` ra sao? Quy tắc đó **đúng** vì đặc tính nào của `sorted` — trích dẫn bảo đảm của ngôn ngữ mà bài đã dùng ở mục 1.7?
   - Trường hợp không có đường thoát: cần "**nhóm tăng dần, tên giảm dần**" trên `[("KD","An"), ("MI","Binh"), ("KD","Cuong"), ("MI","An"), ("KD","Binh")]`. Bản hai bước cho `[('KD','Cuong'), ('KD','Binh'), ('KD','An'), ('MI','Binh'), ('MI','An')]`; bản `reverse=True` trên key `(nhóm, tên)` cho `[('MI','Binh'), ('MI','An'), ('KD','Cuong'), ('KD','Binh'), ('KD','An')]` — hai bản **khác nhau**, và một bản sai ở đâu đó. Chỉ mặt bản sai và lỗi của nó. Vì sao không tồn tại bản một key kiểu `(-tien, ma)` cho ca này — kiểm bằng cách viết thử và chép nguyên văn lỗi?
   - Thiết kế test: viết bằng lời (không viết code) một test **tối thiểu** — số bản ghi càng ít càng tốt — mà bản hai lần sắp gộp ở trên **trượt**, còn bản ba lần sắp **đỗ**. Giải thích vì sao test của bạn giữ được bất biến chứ không chỉ giữ một output.
