# Bài 06 — Bài tập

> Track: Nâng cao (Advanced) · Bài 06
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý: việc của bạn *chờ* hay *tính*; ai chờ ai; `Queue` khác `deque` ở chỗ nào; `exitcode` kể chuyện gì; và chỗ nào thật sự cần lock. Không bài nào bắt bạn đoán **thứ tự in**. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Chờ hay tính.** Đọc bốn đoạn và phân loại mỗi đoạn: *blocking I/O*, *CPU-bound*, hay *cả hai*.
   ```python
   # (1)
   def doc_file(ds):
       return [open(f).read() for f in ds]              # 5 000 file


   # (2)
   def tong_binh_phuong(ds):
       return sum(x * x for x in ds)                    # 5 000 000 số


   # (3)
   def goi_api(mot_danh_sach_url):
       return [requests_get(u) for u in mot_danh_sach_url]   # moi lan ~0.2 s


   # (4)
   def doc_va_tinh(f):
       data = open(f).read()
       return sum(int(x) for x in data.split())
   ```
   - Với mỗi đoạn: nói **thứ đang bị chờ** và **thứ đang bị chiếm**.
   - Đoạn (4) thuộc loại nào — và điều đó quyết định gì nếu bạn cho nó vào `Pool`?
   - Trả lời: nếu chỉ được chọn **một** mô hình cho cả bốn đoạn, chọn mô hình nào cho ba đoạn đầu? Bảo vệ bằng một câu, không bằng tên công nghệ.

2. **Ai đang chờ ai.** Cho:
   ```python
   import threading
   import time

   kq = []


   def lam(n):
       time.sleep(0.05 * n)
       kq.append(n)


   a = threading.Thread(target=lam, args=(1,))
   b = threading.Thread(target=lam, args=(4,))
   a.start()
   b.start()
   a.join(timeout=5)
   print(list(kq), b.is_alive())
   b.join(timeout=5)
   print(list(kq), b.is_alive())
   ```
   - Đoán hai dòng in ra, rồi chạy. Máy soạn bài: `[1] True` rồi `[1, 4] False`.
   - Trả lời: `a.join()` đã chờ những gì — và `b` có nằm trong đó không?
   - Sửa thành **một vòng lặp** chờ hết, không cần biết tên từng biến thread.
   - Câu chốt: nếu bỏ `timeout=5` và `lam(4)` gặp `time.sleep` của một việc I/O thật (0,3 s thay vì 0,05 s), kết quả có đổi không? Điều gì sẽ đổi nếu `lam` bị treo vĩnh viễn?

3. **`Queue` hay `deque`.** Điền bảng 6 dòng (nhu cầu → dụng cụ), rồi kiểm bằng cách chạy:
   - một luồng, cần lấy ở đầu và thêm ở cuối bằng `popleft()` + `append()`;
   - nhiều thread cùng lấy việc, **không được** có hai thread lấy cùng một phiếu;
   - cần báo "hết việc" bằng exception có timeout;
   - cần `maxlen` cho vùng đệm cố định;
   - producer chậm hơn consumer, và bạn muốn consumer **chờ** chứ không lặp lại vô ích;
   - cần duyệt lại toàn bộ danh sách chờ nhiều lần.
   - Chạy **bốn** phép trên cấu trúc rỗng và chép đúng kết quả. Máy soạn bài (CPython 3.11.9): `list().pop(0)` → `IndexError: pop from empty list`; `deque().popleft()` → `IndexError: pop from an empty deque`; `deque().pop()` → cùng câu `IndexError` đó; `Queue().get(timeout=0.2)` → `queue.Empty`.
   - Chạy thêm phép thứ năm để thấy hai họ API **không cùng kiểu tham số**: `deque().pop(0)` raise gì? Máy soạn bài: `TypeError: deque.pop() takes no arguments (1 given)` — `deque` xóa theo **đầu**, không xóa theo **chỉ số** (đọc lại mục 1.7).
   - Trả lời: vì sao `queue.Empty` là `Exception` (kiểm bằng `issubclass`) mà không cùng loại với `IndexError` của `deque`, và hai cái khác nhau ở **nghĩa** nào — "không có gì để lấy" so với "đã chờ đủ lâu mà vẫn không có gì"?

4. **Bốn con số của `exitcode`.** Nối mỗi giá trị với đúng tình huống: `None`, `0`, `1`, `-9`.
   - Máy soạn bài đã dựng hai ca thật: một con chạy hết hàm → `0`; một con `raise ValueError("loi ben con")` không bắt → `1` (traceback của con nằm ở stderr của con, không xuất hiện như exception của cha).
   - Trả lời: vì sao `None` **không phải** "thất bại" mà lại là thứ dễ bị đọc nhầm nhất?
   - Đã đo: khi con raise, `p.join(timeout=30)` vẫn trả về bình thường và in ra `1`. Nếu bạn không in `exitcode`, program của bạn báo gì?
   - Câu mở rộng: muốn con **trả về** kết quả chứ không chỉ mã lỗi, bài này cho bạn công cụ nào (đọc lại mục 1.9), và công cụ đó có giới hạn gì?

5. **Chỗ nào cần lock.** Cho:
   ```python
   KHO = {}
   VERSION = [0]


   def tru(ma, n):
       hien_tai = KHO.get(ma, 0)      # A - DOC
       KHO[ma] = hien_tai + n          # B - GHI
       VERSION[0] = VERSION[0] + 1     # C - DOC + GHI
   ```
   - Hai lần gọi `tru` chạy đồng thời: **những cặp dòng nào** có thể xen kẽ nhau để kết quả cuối vẫn là số lần gọi đúng nhưng `KHO[ma]` thì sai? Liệt kê bằng ký hiệu A/B/C, không cần code.
   - Bất biến nào dễ vỡ hơn: "`VERSION[0]` bằng số lời gọi đã hoàn thành", hay "mỗi phần tử `KHO` phản ánh đúng các phép đã yêu cầu"? Chọn và giải thích bằng lịch trình của bạn.
   - Nếu phải đặt **một** lock, phạm vi nhỏ nhất mà bạn chấp nhận là từ đâu đến đâu — và vì sao nhỏ hơn nữa thì không đủ?
   - Câu phản biện: nếu `KHO` chỉ có **một** thread ghi, lock còn cần không? Trả lời bằng một câu về **số kẻ ghi đồng thời**, không bằng khẩu hiệu.
