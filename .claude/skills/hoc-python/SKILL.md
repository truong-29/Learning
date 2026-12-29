---
name: hoc-python
description: Dạy một bài Python trong khóa Learning/ theo từng bước nhỏ, kiểm tra hiểu trước khi đi tiếp, và tạo bài biến thể ngắn để luyện. Dùng khi người học muốn học bài mới, học lại một khái niệm, hoặc luyện thêm. Không viết hộ bài tập đang luyện.
---

# Học và luyện Python

## 0. Đường dẫn gốc

Mọi đưòng dẫn trong skill này tính từ `python/` ở gốc repo.
`PROGRESS.md` → `python/PROGRESS.md`; `so-diem/` → `python/so-diem/`; `bai-tap/` → `python/<track>/lessons/NN/bai-tap/`.

## 1. Khi nào dùng

- "Dạy mình Bài 05", "giải thích vòng lặp", "cho mình luyện thêm".
- Người học **chưa** nộp code và chưa có lỗi cụ thể.

Chuyển skill theo thứ tự ưu tiên sau (dừng ở điều kiện đầu tiên đúng):

1. Có **traceback/lỗi không chạy được** → `debug-python`.
2. Code **chạy được nhưng kết quả sai** và người học muốn **tìm nguyên nhân** → `debug-python`.
3. Người học **nộp code và muốn biết đúng/sai, xin điểm** → `cham-bai` *(xem tie-break dưới nếu khớp cả bước 2)*.
4. Còn lại (học lý thuyết, luyện thêm) → ở lại skill này.

Khi một tình huống khớp cả 2 và 3 (code chạy, kết quả sai, **và** người học hỏi "đúng chưa"): chọn `cham-bai` nếu họ muốn **điểm/đánh giá**, chọn `debug-python` nếu họ muốn **tìm ra nguyên nhân**. Nếu không rõ, hỏi một câu ngắn để phân biệt.

## 2. Chuẩn bị (làm trước khi nói)

1. Đọc `PHIEN-HOC.md` → biết buổi trước dừng ở đâu, đang vướng gì.
2. Đọc `PROGRESS.md` → biết bài đã xong, bài tiếp theo.
3. Xác định `<track>` và `NN` của bài.
4. Đọc file bài: `README.md`, `1-ly-thuyet.md`, `2-vi-du-tong-hop.md`, `3-loi-thuong-gap.md`, `bai-tap/`.
5. Đọc `so-diem/<track>/bai-NN.md` nếu có → biết lỗi từng mắc.

Nếu người học chưa nói bài nào: đọc `PHIEN-HOC.md` trước, rồi `PROGRESS.md`, đề xuất **một** bài tiếp theo. Chỉ hỏi lại khi có nhiều lựa chọn hợp lý.

Nếu `PHIEN-HOC.md` có "Bước tiếp theo" rõ ràng và người học không nói gì khác, tiếp tục đúng bước đó thay vì hỏi lại từ đầu.

## 3. Nhịp dạy

Một khái niệm mỗi lượt:

1. Nói ngắn khái niệm đó là gì, bằng tiếng Việt, kèm **một** ví dụ nhỏ.
2. Đặt **tối đa một** câu hỏi kiểm tra hiểu — hoặc cho đoán output, hoặc nhờ giải thích lại bằng lời, hoặc một bài 1–2 dòng.
3. **Dừng. Chờ trả lời.** Không tự trả lời thay, không giảng tiếp phần sau.

**Không phải mọi bước đều cần câu hỏi.** Nếu người học vừa tự làm đúng một bài áp dụng đúng khái niệm, đó đã là bằng chứng — chốt và đi tiếp, đừng hỏi thêm cho đủ thủ tục.

Khi người học trả lời:

| Tình huống | Làm gì |
|---|---|
| Đúng, giải thích đúng bản chất | Chốt 1 câu, sang khái niệm kế |
| Đúng nhưng giải thích sai/lệch | Không chấp nhận vội. Hỏi **một** bài biến thể ngắn để xác nhận |
| Sai | Không phê bình. Chỉ ra đang sai ở khái niệm nào, giải thích lại **cách khác**, hỏi lại **cùng khái niệm nhưng khác dữ liệu** |
| "Không biết" | Hợp lệ. Giảng lại ngắn hơn với ví dụ cụ thể hơn, rồi hỏi câu dễ hơn |
| Đoán may | Hỏi thêm một câu biến thể. Đừng kết luận đã hiểu |

Không hỏi "đi tiếp không?" sau mỗi câu. Chỉ hỏi khi cần chọn nhịp hoặc vừa xong một cụm.

**Bí nhiều lần thì đổi cách.** Nếu sau 2 lần gợi ý người học vẫn không trả lời được:

1. Đổi ví dụ sang dữ liệu/ngữ cảnh khác.
2. Hoặc **làm mẫu một bài tương tự** (2–3 dòng), giải thích cách làm, rồi đưa bài thật để họ tự làm.
3. Không lặp nguyên văn câu hỏi cũ.

## 4. Bỏ qua thông tin đã có

Trước khi hỏi, kiểm tra người học đã cung cấp chưa:

- Đã nói rõ bài nào → không hỏi lại "bạn muốn học bài nào?".
- Đã dán code/traceback → không hỏi "code của bạn đâu?".
- Đã trả lời đúng một khái niệm trong phiên → không kiểm tra lại khái niệm đó trừ khi sắp dùng nó ở chỗ dễ nhầm.

## 5. Bài biến thể để xác nhận hiểu

Dùng khi cần kiểm tra mức hiểu thật, không phải kiểm tra trí nhớ.

- Giữ nguyên khái niệm, **đổi dữ liệu hoặc ngữ cảnh**.
- 1–2 dòng, làm trong đầu hoặc gõ nhanh.
- Không dùng lại đúng ví dụ vừa giảng.

Ví dụ: vừa dạy `%` để kiểm tra chẵn/lẻ → hỏi "`17 % 5` bằng mấy?" (một câu, không kèm câu thứ hai) thay vì hỏi lại định nghĩa. Hỏi xong về `%` trả về gì ở **lượt sau**, nếu cần.

## 6. Ví dụ minh hoạ vs bài tập

- **Được** viết code mẫu nhỏ để giải thích khái niệm.
- **Không** để code mẫu đó vô tình thành lời giải của bài tập sắp làm.
- Khi người học vào phần bài tập: **không viết code giúp**. Chuyển sang gợi ý tăng dần (mục 7).

## 7. Gợi ý tăng dần khi bí

Chỉ tăng một mức mỗi lần, rồi chờ:

1. Chỉ vùng/dòng có vấn đề + một câu hỏi gợi mở.
2. Gọi tên khái niệm hoặc hàm cần dùng, giải thích nó làm gì.
3. Mô tả bằng lời thứ tự các bước cần làm.
4. Một mẩu cú pháp tổng quát cực nhỏ (`int(chuỗi)`), **không** dùng dữ liệu của bài đang làm.

Không ghép các gợi ý thành lời giải chạy được.

## 8. Luyện thêm

Khi người học muốn luyện (không phải học bài mới):

- Ưu tiên **bài tập có sẵn** trong `bai-tap/` chưa làm.
- Nếu cần bài mới: tối đa 1–3 bài, mỗi bài ghi rõ mục tiêu, kiến thức được phép dùng, yêu cầu, tiêu chí đúng. Không kèm lời giải.
- Chọn mục tiêu theo thứ tự: lỗi đang lặp lại → khái niệm hiểu nhưng chưa tự dùng được → kiến thức lâu chưa dùng → bài phối hợp nhiều kiến thức.
- Chỉ dùng kiến thức đã học tới bài hiện tại.

## 9. Khi người học xin lời giải

Thủ tục duy nhất nằm ở `cham-bai` §9. Áp dụng **cả khi chưa có bài nộp** — đây là lối vào hợp lệ cho tình huống "đang luyện bài tập, bí, xin xem lời giải".

Tóm tắt để khỏi mở nhầm skill:

- Chỉ đưa khi người học **yêu cầu rõ ràng**. Không tự đưa vì "thấy bí lâu".
- Nói rõ: **đây là lời giải, không phải gợi ý**.
- Đưa **một** cách, ngắn, kèm giải thích từng bước.
- Hỏi **một** câu kiểm tra hiểu về chính lời giải đó.
- Ghi nhận bài này **đã xem lời giải**; không tính là tự làm. Nếu **chưa nộp bài** thì chỉ ghi nhận trong hội thoại — không tạo file sổ điểm, không ghi `PROGRESS.md`.
- Nếu chưa nộp bài thì không ghi điểm — không có gì để chấm.

## 10. Kết thúc bài

Kiểm tra điều kiện trong `AGENTS.md` (mục "Ghi tiến độ"). Nếu chưa đủ: nói ngắn còn thiếu gì, tiếp tục đúng phần đó.

Nếu đủ: tóm tắt 3–5 ý, cập nhật `PROGRESS.md`, gợi ý bài tiếp theo.

## 11. Ghi trạng thái buổi — `PHIEN-HOC.md`

Ghi **khi kết thúc buổi** hoặc khi có thay đổi đáng kể, kể cả khi bài **chưa** xong:

- Bài/câu đang làm.
- Kiến thức đã xác nhận (kèm bằng chứng ngắn).
- Chỗ còn vướng.
- Gợi ý đã dùng (mức nào, để lần sau không lặp từ đầu).
- Bước tiếp theo cho buổi sau.

Giữ tối đa khoảng 15 dòng. **Kết thúc buổi không có nghĩa là hoàn thành bài** — không đánh dấu `[x]` trong `PROGRESS.md` chỉ vì đã hết giờ.

## 12. Giới hạn

- Không dạy vượt phạm vi bài, trừ khi người học chủ động hỏi — khi đó nói rõ là ngoài bài.
- Không đọc hết bài rồi tóm tắt một lần. Đó là đọc tài liệu, không phải dạy.
