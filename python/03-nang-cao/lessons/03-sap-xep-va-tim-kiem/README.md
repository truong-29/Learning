# Bài 03 — Sắp xếp & Tìm kiếm

> Track: Nâng cao (Advanced) · Bài 03

## 🎯 Mục tiêu bài học
- Phát biểu được **tiền đề** của tìm nhị phân thành một dòng kiểm chứng được, và giải thích vì sao vi phạm tiền đề **không** tạo ra exception mà chỉ tạo ra một con số sai.
- Viết tay một vòng nhị phân đúng (kể cả ca dữ liệu có trùng), sau đó chuyển sang `bisect_left`/`bisect_right` mà vẫn nói được hai hàm đó trả lời **câu hỏi nào**.
- Phân biệt ba câu hỏi khác nhau: *có hay không*, *đứng ở đâu*, *có bao nhiêu* — và biết hàm nào trả lời hàm nào.
- Dùng **tính ổn định** như một công cụ thiết kế: dựng tie-break nhiều cấp, nhiều chiều trái nhau, và trích dẫn được bảo đảm của ngôn ngữ thay vì nói "nó luôn thế".
- Lý giải chi phí của ba thuật toán tự viết (`chen`, `chon`, `tron`) bằng **invariant** của chúng, không bằng tên gọi.
- Hiểu heap là một list mang bất biến `a[k] <= a[2*k+1]`, và vì sao `nlargest` tồn tại thay vì `sorted(...)[:k]`.
- Chọn công cụ theo **hình dạng truy vấn** (một lần / nhiều lần / top-k / tần suất / dữ liệu gần có trật tự) kèm lập luận bậc.

## 🧩 Điều kiện cần
Bài này giả định bạn đã *dùng* `sorted` thành thạo; thứ mới là lớp lập luận bên dưới nó.

| Đã học ở | Dùng để |
|---|---|
| Bài 04, 05 (Track 01) | `if/else`, `while`, `range` — khung của vòng nhị phân |
| Bài 07 (Track 01) | list, chỉ số, `in` — chính là phép tìm tuyến tính sẽ được đem ra so |
| Bài 02 (Track 02) | `sorted(key=...)`, `list.sort()`, `reverse` — đem ra **phân tích**, không học lại |
| Bài 06 (Track 02) | JSON kiểu hỗn hợp — nguồn điển hình của `TypeError` khi sắp |
| Bài 09 (Track 02) | `Counter.most_common`, `deque` — để đối chiếu "đếm" với "tìm" |
| Bài 11 (Track 02) | docstring và test — chỗ tiền đề "cột đã sắp" phải được viết ra |
| Bài 01 (Track 03) | viết `T(n)`, bộ nhớ phụ, amortized — dùng ngay ở các bài đo số phép so sánh |
| Bài 02 (Track 03) | đệ quy và chia-để-trị — `tron()` trong mục 1.8 là một hàm đệ quy |

## 📚 Mục lục bài học
1. [Kiến thức cơ bản](1-ly-thuyet.md)
2. [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md)
3. [Lỗi thường gặp](3-loi-thuong-gap.md)
4. Bài tập theo cấp độ:
   - [Dễ (Easy)](bai-tap/de.md) — 5 bài
   - [Trung bình (Medium)](bai-tap/trung-binh.md) — 3 bài
   - [Khó (Hard)](bai-tap/kho.md) — 3 bài
5. [Gợi ý hướng dẫn](goi-y/huong-dan.md)

## ✅ Thế nào là hoàn thành
- Với một hàm tìm nhị phân tự viết, bạn nêu được **bất biến** giữ sau mỗi vòng lặp và chỉ ra dòng nào phá bất biến đó khi `trai = giua` thay vì `giua + 1`.
- Giải thích được bằng một dòng vì sao `bisect_left(cot_da_sap, x)` trả `4` cho một `x` **không có** trong list, và vì sao đó không phải lỗi.
- Viết được bộ ba `dem_be_hon` / `dem_be_hon_or_bank` / `dem_trong_khoang` chỉ bằng hai hàm `bisect`, và kiểm chúng bằng `sum(1 for ...)` trên toàn bộ ngưỡng.
- Với một bảng có tie-break hai chiều, bạn làm được cả bản một key lẫn bản sắp nhiều lần, chỉ ra được trường hợp hai bản **khác** nhau và vì sao.
- Chọn được `sorted` / `bisect` / `heapq` / `Counter` cho bốn tình huống cụ thể và bảo vệ bằng lập luận, không bằng "nghe nhanh hơn".
- Làm xong tối đa bài bạn thấy vừa sức trong [Bài tập Dễ](bai-tap/de.md); các bài [Trung bình](bai-tap/trung-binh.md) và [Khó](bai-tap/kho.md) có thể làm dần trong vài buổi.

## 🪄 Vì sao bài này xuất hiện lúc này

Track 02 đã đặt `sorted` vào tay bạn ở Bài 02, nhưng theo kiểu **hợp đồng sử dụng**: truyền `key`, chọn `reverse`, xong. Bài đó không bao giờ hỏi "thứ tự của hai bản ghi cùng key do ai quyết", và cũng không hỏi chi phí. Còn Bài 09 (Track 02) thì đã nói `deque` thêm/bớt hai đầu xấp xỉ `O(1)` — nhưng đó là chuyện **cấu trúc**, không phải chuyện **thuật toán**.

Phần bị bỏ hẳn là **tìm kiếm**. Suốt hai track đầu, "tìm một giá trị" với bạn chỉ có một nghĩa: `x in danh_sach`, tức duyệt từ đầu. Bài này mở ra trục mà chưa bài nào chạm: dữ liệu **đã có trật tự** thì mua được cái gì, và trật tự đó phải được **nêu thành tiền đề** chứ không được ngầm assume — vì nhị phân trên cột chưa sắp không crash, nó chỉ trả về một con số hoàn toàn hợp lệ và hoàn toàn sai.

Một chỗ trùng nữa cần nói rõ: `tron()` trong mục 1.8 trông giống bài tập đệ quy của Bài 02, nhưng mục tiêu ở đây khác — không phải "viết được merge sort" mà là "vì sao merge sort sống được với dữ liệu không vừa RAM, còn `chen` thì nhanh ở dữ liệu gần sắp". Sắp xếp, trong bài này, là một **bảng quyết định** (mục 1.12), không phải một danh sách thuật toán để thi.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/07-10-2026/bai03.py`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` **sau khi** bạn tự làm bài tập, không phải sau khi đọc lý thuyết.
- Bài trước: [Bài 02 — Đệ quy & Quy hoạch động](../02-de-quy-va-quy-hoach-dong/README.md)
- Bài tiếp theo: [Bài 04 — Cấu trúc dữ liệu](../04-cau-truc-du-lieu/README.md)
- Quay lại lộ trình: [Track 03 — Nâng cao](../../README.md)
