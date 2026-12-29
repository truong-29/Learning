# Bài 01 — Độ phức tạp & Big-O

> Track: Nâng cao (Advanced) · Bài 01

## 🎯 Mục tiêu bài học
- Thay câu "cái này nhanh hơn" bằng câu "**số thao tác tăng theo cái gì**", và chứng minh bằng con số đếm được chứ không bằng cảm giác.
- Đếm được chi phí của vòng lặp lồng — phân biệt **nối tiếp thì cộng, lồng nhau thì nhân**.
- Biết vì sao hằng số và số hạng bậc thấp bị bỏ trong Big-O, và **k nào thì hằng số đó quay lại phá bạn**.
- Nêu được chi phí của các thao tác Python hay dùng (`in`, slicing, `append`, `pop(0)`, `sorted`, nối chuỗi) **kèm lý do**, không kèm bảng nhãn.
- Phân biệt ba loại "nhanh": luôn luôn `O(1)`, trung bình `O(1)`, và amortized `O(1)`.
- Tách hai trục: thời gian và **bộ nhớ phụ** — và nói được bộ nhớ phụ tăng theo số dòng hay theo số nhãn.
- Chọn cấu trúc/chiến lược theo ràng buộc (`n`, `k`, một lượt duyệt, kết quả phải deterministic) và nói rõ đánh đổi.

## 🧩 Điều kiện cần
Bài này không cần kiến thức mới nào ngoài những gì bạn đã có:

| Đã học ở | Dùng để |
|---|---|
| Bài 05 (Track 01) | vòng lặp `for`/`while`, `range` — đối tượng của phép đếm |
| Bài 07 (Track 01) | list: `append`, slicing, `sum`/`min`/`max`, `in` |
| Bài 08 (Track 01) | dict/set và `.get()` — hai cách giữ thông tin đã biết |
| Bài 01 (Track 02) | comprehension và set để loại trùng |
| Bài 07 (Track 02) | iterator và luật "một lượt" — ràng buộc của bài Khó 2 |
| Bài 09 (Track 02) | `Counter`/`defaultdict`/`deque` — chất liệu để **phân tích**, không phải để học lại |
| Bài 11 (Track 02) | viết test giữ hành vi khi bạn tối ưu một hàm |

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
- Cho một đoạn code có vòng lặp lồng, bạn viết được **tổng** rồi kết luận bậc, và nói ra được cái gì bị bỏ (hằng số, số hạng bậc thấp).
- Chỉ ra được **ba** chỗ chi phí `O(n)` ẩn trong một đoạn code không có dòng `for` nào, kèm lý do.
- Giải thích được "amortized `O(1)`" khác "luôn luôn `O(1)`" bằng một ví dụ tự đếm (gợi ý: `append`).
- Với hai cách viết cùng cho một kết quả, bạn đưa ra được **một bảng số do chính bạn đếm** làm bằng chứng — và nói được điều gì thay đổi nếu `k` tăng theo `n`.
- Làm xong tối đa bài bạn thấy vừa sức trong [Bài tập Dễ](bai-tap/de.md); các bài [Trung bình](bai-tap/trung-binh.md) và [Khó](bai-tap/kho.md) có thể làm dần trong vài buổi.

## 🪄 Vì sao bài này xuất hiện lúc này
Mười hai bài của Track 02 đã cho bạn nhiều con số phức tạp: `deque` thêm/bớt hai đầu "xấp xỉ `O(1)`", `list.pop(0)` là `O(n)`, `Counter` đổi vòng đếm thành một dòng. Bài đó dạy **dùng công cụ**; ở đó bạn tin bảng tài liệu.

Bài này dạy thứ ngược lại: **tự suy ra**, và không tin nhãn. Cụ thể, ba chuyện Track 02 chưa từng làm sẽ làm bạn sai ở đây — (1) coi `O(n)` là một lời phán quyết thay vì một phát biểu về giới hạn khi `n` lớn; (2) nhìn một vòng `for` mà không thấy vòng quét đang ẩn bên trong `x not in danh_sach`; (3) nghĩ chi phí là một trục, trong khi thời gian và bộ nhớ phụ có thể tăng theo **hai đại lượng khác nhau** (`n` và số nhãn).

Đây cũng là bài đầu tiên mà **không có API mới**. Không thêm hàm nào để thuộc; chỉ có một cách nhìn code mà bạn sẽ dùng trong suốt phần còn lại của track — và trong mọi buổi phỏng vấn.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/05-10-2026/bai01.py`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` **sau khi** bạn tự làm bài tập, không phải sau khi đọc lý thuyết.
- Bài trước: [Bài 12 — Dự án Trung cấp](../../../02-trung-cap/lessons/12-du-an-trung-cap/README.md)
- Bài tiếp theo: [Bài 02 — Đệ quy & Quy hoạch động](../02-de-quy-va-quy-hoach-dong/README.md)
- Quay lại lộ trình: [Track 03 — Nâng cao](../../README.md)
