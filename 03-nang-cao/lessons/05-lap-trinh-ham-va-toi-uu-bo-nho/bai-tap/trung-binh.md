# Bài 05 — Bài tập

> Track: Nâng cao (Advanced) · Bài 05
> Độ khó: Trung bình (Medium)

Ba bài dưới đây ghép biểu diễn dữ liệu với đo đạc và với các bài trước: Big-O của Bài 01, generator pipeline của Bài 07 (Track 02), node của Bài 04, và test/docstring của Bài 11 (Track 02). **Không bài nào yêu cầu bạn nhớ một con số byte** — con số để bạn đọc *chiều*. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Hai biểu diễn, một bảng số.** Cho:
   ```python
   import sys


   class DiemThuong:
       def __init__(self, x, y, nhan):
           self.x, self.y, self.nhan = x, y, nhan


   class DiemDinh:
       __slots__ = ("x", "y", "nhan")

       def __init__(self, x, y, nhan):
           self.x, self.y, self.nhan = x, y, nhan
   ```
   - Điền bảng **4 dòng × 3 cột** bằng cách đoán, rồi chạy để sửa: `hasattr(o, "__dict__")`, `sys.getsizeof(o)`, `sys.getsizeof(o.__dict__)` (nếu có). Máy soạn bài: `DiemThuong` → `True`, `56`, `296`; `DiemDinh` → `False`, `56`, *không tồn tại để đo*.
   - Đọc bảng theo **chiều**, không theo giá trị tuyệt đối: chỗ nào `__slots__` cắt được, chỗ nào nó **không** cắt được? Vì sao hai con số `56` bằng nhau mà bạn vẫn có lý do để nói bản slots nhẹ hơn khi có 1 triệu instance?
   - Kiểm chứng điều vừa nói bằng một phép đo **khác loại**: dựng 20 000 instance mỗi class rồi đếm `sum(1 for o in nhom if hasattr(o, "__dict__"))` cho từng nhóm. Hai con số đó nói được điều gì, và chúng **chưa** nói được điều gì (gợi ý: dung lượng thật của một dict per-instance)?
   - Trả lời câu phản biện: "vậy dùng `__slots__` cho mọi class đi". Bảo vệ hoặc bác bỏ bằng **hai** câu: một về tính linh hoạt (thêm field, subclass), một về bằng chứng (khi nào thì con số đó đáng để đổi lấy).
   - Viết **một** test (tên hàm bắt đầu bằng `test_`) giữ bất biến của `DiemDinh` mà không so với bất kỳ số byte nào.

2. **Đường ống giữ mấy dòng sống.** Cho bản đang vật hóa:
   ```python
   SO_DONG = 50_000


   def dong():
       for i in range(SO_DONG):
           yield f"pm-{i % 7}", i % 101


   def dem_theo_nhom(ds):
       nhom = list(ds)                       # <- ranh giới vật hóa
       dem = {}
       for ma, _ in nhom:
           dem[ma] = dem.get(ma, 0) + 1
       return len(nhom), dem
   ```
   - Viết `ghep_n(ds, n, thong_ke)` **không** `list(...)`: gom từng nhóm `n` dòng, `yield` từng nhóm, và ghi vào `thong_ke` hai đại lượng `max` (số dòng sống lớn nhất) và `nhom`. Máy soạn bài với `n = 3`: `nhom = 16667`, `max = 3`, tổng phần tử đi qua `= 50000`, số khóa `= 7`.
   - Kiểm **hành vi giống hệt** bản vật hóa bằng một phép so sánh duy nhất trên `dem` (đừng in ra rồi nhìn). Vì sao phép so sánh đó là bằng chứng, còn `max = 3` là bằng chứng cho một chuyện khác?
   - Trả lời ba câu: (a) bộ nhớ phụ của bản stream là gì theo `n` (không theo `SO_DONG`); (b) `n = 3` có phải lúc nào cũng chọn được không — cần thông tin gì thêm từ bài toán; (c) nếu `SO_DONG` là 50 triệu và `n = 3`, bản cũ chết ở đâu, bản mới chết ở đâu (cả hai đều có thể chết — nói cho đúng chỗ nào)?
   - Đổi đề một chút: giữ nguyên pipeline nhưng thêm `sorted(...)` ở cuối để output theo nhóm tăng dần. Phép vật hóa mới này **có bắt buộc không**? Trả lời bằng cách chỉ ra bạn cần những gì mà stream không cho bạn.

3. **Quyền sở hữu quyết định, không phải tốc độ.** Bốn tình huống, mỗi tình huống một quyết định *sửa tại chỗ* hay *dựng bản mới*. Với mỗi ca: chọn, viết bất biến bằng một câu, và viết chi phí theo `k` (kích thước dữ liệu) và `n` (số lời gọi).
   - (a) Bộ đếm tần suất trong một vòng lặp duy nhất, do hàm tạo ra và không ai khác giữ tham chiếu.
   - (b) Danh sách bản ghi được truyền vào từ module khác, nơi nó **đã** được gắn vào một biến module khác.
   - (c) Bản ghi dùng làm **khóa** trong `dict` để tra cứu nhanh (Bài 04 đã nói vì sao khóa phải hash được).
   - (d) Buffer của một đường ống stream mà bạn đã chứng minh được "tại mọi thời điểm chỉ ≤ 3 dòng sống".
   - Máy soạn bài (để bạn không phải đoán mò): với (b), `r1 = luu("a", 1)` rồi `r2 = luu("b", 2)` trên một hàm trả về dict module-level cho `r1 is r2 == True` — tức hai "kết quả" mà người gọi tưởng là riêng biệt thật ra là một chỗ.
   - Trả lời: ca nào mà chọn "dựng bản mới" đổi `O(1)` lấy `O(k)` **mỗi lời gọi**, và khi nào cái `O(k)` đó thành `O(n·k)` — dùng đúng ngôn ngữ của Bài 01 (mục nào cho phép bạn kết luận?).
   - Câu khó nhất: ca (d) — nếu bạn `del` một phần tử của buffer trong khi vẫn giữ tham chiếu tới toàn bộ danh sách nguồn, bộ nhớ có thực sự giảm không? Trả lời bằng lập luận về **ai đang tham chiếu ai**, và nói rõ bạn sẽ đo bằng cách nào (đừng hứa một con số).
