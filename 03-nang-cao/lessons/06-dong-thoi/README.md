# Bài 06 — Đồng thời (Concurrency)

> Track: Nâng cao (Advanced) · Bài 06

## 🎯 Mục tiêu bài học
- Phân biệt **đồng thời** (nhiều việc dang dở) và **song song** (nhiều việc chạy trên nhiều nhân), và dùng đúng cặp khái niệm **chờ / tính** khi chọn mô hình.
- Dùng được `threading.Thread` + `start()` + `join(timeout=…)` + `is_alive()` mà **không** để lại thread mồ côi hay lời chờ vô hạn.
- Chứng minh một race condition bằng **lịch trình ĐỌC–TÍNH–GHI**, không bằng "chạy là thấy sai"; và hiểu vì sao "chạy đúng năm lần" không phải bằng chứng.
- Đặt `Lock` quanh đúng đoạn bất biến, hiểu cái giá (vùng được khóa thành tuần tự) và hai điều kiện để lock có nghĩa: **mọi** chỗ chạm dữ liệu đều cùng một lock.
- Phân biệt `queue.Queue` với `deque` ở đúng chỗ khác nhau: khóa và chờ — và biết `queue.Empty` + timeout là công cụ chống treo.
- Làm việc với `Process` trên Windows/spawn một cách **tự giác an toàn**: guard `__main__`, target cấp module pickle được, đọc `exitcode`, và hiểu vì sao object của cha không đổi khi con sửa.
- Dùng `Pool.map` đúng một ý của nó (chia input, giữ thứ tự kết quả) và biết hai giới hạn: vật hóa kết quả và phí khởi động.
- Trả lời câu "thread hay process?" bằng **bốn con số**: phí chờ, phí tính, phí khởi động, phí serialize — không bằng khẩu hiệu.

## 🧩 Điều kiện cần
Bài này **mới hẳn** về khái niệm: chưa bài nào trong hai track trước nói tới thread, tiến trình, GIL hay race. Những thứ sau được dùng lại nhưng **không** dạy lại:

| Đã học ở | Dùng để |
|---|---|
| Bài 04 (Track 03) | `deque` làm hàng đợi một luồng — đem ra **đối chiếu** với `queue.Queue`, không học lại |
| Bài 05 (Track 03) | "ai đang sửa object mà không phải chủ của nó?" — câu hỏi mà mọi race trong bài này là một dạng khuếch đại |
| Bài 05 (Track 03) | ranh giới vật hóa — dùng cho `Pool.map` trả kết quả về một list |
| Bài 01 (Track 03) | chi phí đến từ cấu trúc; hằng số nào là phí khởi động, hằng số nào là phí mỗi việc |
| Bài 03 (Track 02) | `try/except` + `finally` — vì sao `with lock:` an toàn khi có exception |
| Bài 11 (Track 02) | pytest: fixture, parametrize, và tính tái lập của một phép đo — còn framing "bất biến" mà bài này dùng thì lấy từ Bài 03/Bài 04 (Track 03) |
| Bài 12 (Track 01), Bài 04 (Track 02) | `__init__`/`self`, pickle được hay không là chuyện "thuộc về module nào" |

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
- Cho một đoạn code, bạn nói được nó **chờ** hay **tính**, và hệ quả lựa chọn theo đúng cặp đó — mà không cần nhắc tới "nhanh hơn".
- Viết được một lịch trình xen kẽ chứng minh race trên đoạn `x = x + 1`, và giải thích vì sao kết quả chạy đúng cũng không bác bỏ được lịch trình đó.
- Chỉnh sửa một chương trình đa luồng sao cho: không có `join()`/`get()` vô hạn, mọi thread đều được kiểm tra `is_alive()`, và kết quả được kiểm bằng **tập hợp/số đếm** chứ không bằng thứ tự in.
- Viết được một module spawn-safe từ đầu (hàm cấp module, guard `__main__`, `exitcode` được đọc) và giải thích được vì sao lambda làm hỏng nó.
- Giải thích `Pool.map` bằng đúng hai ý: thứ tự kết quả theo thứ tự input, và hai cái giá phải trả.
- Làm xong tối đa bài bạn thấy vừa sức trong [Bài tập Dễ](bai-tap/de.md); các bài [Trung bình](bai-tap/trung-binh.md) và [Khó](bai-tap/kho.md) có thể làm dần trong vài buổi.

## 🪄 Vì sao bài này xuất hiện lúc này

Track 02 đã nói "đọc file theo lô, đừng đọc từng dòng" và Bài 04 cho bạn `deque` để làm hàng đợi — nhưng tất cả những thứ đó diễn ra trong **một luồng, một thế giới**. Chủ đề của bài này không nằm ở chỗ đó: nó bắt đầu ngay khi có **hai kẻ cùng chạm vào một object**.

Không có bài nào trước đây dạy bạn ba khái niệm ở đây: GIL (và phạm vi của nó — chỉ là đặc điểm của CPython), race condition, và sự cô lập giữa các tiến trình. Có đúng hai chỗ *chạm* vào, và cả hai đều là chỗ bài này phải trả lời cho dứt:

- Bài 05 vừa kết luận "mặc định: dựng rồi trả về; chỉ sửa tại chỗ khi một mình bạn sở hữu". Câu hỏi "còn ai đang giữ object này không?" ở Bài 05 là câu hỏi về **thiết kế**; ở bài này nó là câu hỏi về **sự sống còn của dữ liệu**, vì "còn ai" giờ bao gồm cả những thread bạn không nhìn thấy.
- Bài 05 còn dạy bạn nhìn **ranh giới vật hóa**; `Pool.map` của bài này là một ranh giới vật hóa trá hình trong một API trông rất stream.

Và bài này chọn đúng vị trí của nó vì một lý do sư phạm: đây là lần đầu trong lộ trình mà **kết quả không còn là một hàm đơn định của input**. Bài 01 đã dạy bạn nghi ngờ nhãn `O(1)`; bài 03 dạy bạn nghi ngờ "một con số hợp lệ nhưng sai"; sang đây, hai lời gọi *giống hệt nhau* có thể cho hai kết quả — thứ mà cả Big-O lẫn invariant của Bài 03 đều không mô tả được. Đó cũng là bước chuẩn bị duy nhất đủ mạnh để bước sang Bài 07, nơi bạn đạt được đồng thời mà **không có** race: một luồng, và mọi chỗ chia sẻ nằm trong tầm mắt của bạn.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/15-10-2026/bai06.py`). **Mọi** chương trình đa luồng của bạn phải có timeout — kể cả khi thử nghiệm.
- Đánh dấu `[x]` bài này trong `PROGRESS.md` **sau khi** bạn tự làm bài tập, không phải sau khi đọc lý thuyết.
- Bài trước: [Bài 05 — Lập trình hàm & tối ưu bộ nhớ](../05-lap-trinh-ham-va-toi-uu-bo-nho/README.md)
- Bài tiếp theo: [Bài 07 — Bất đồng bộ (Async)](../07-bat-dong-bo/README.md)
- Quay lại lộ trình: [Track 03 — Nâng cao](../../README.md)
