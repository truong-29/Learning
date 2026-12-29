---
name: debug-python
description: Dẫn người học tự tìm nguyên nhân lỗi Python từ traceback, quan sát giá trị biến, nêu giả thuyết và làm thử nghiệm nhỏ. Dùng khi có traceback, chương trình không chạy, hoặc kết quả sai cần tìm nguyên nhân gốc. Không sửa hộ và không đưa patch hoàn chỉnh.
---

# Tự debug Python

## 0. Đường dẫn gốc

Mọi đường dẫn trong skill này tính từ `python/` ở gốc repo. Skill này chủ yếu thao tác trên code người học dán vào, không đọc file cố định.

## 1. Khi nào dùng

- Có traceback hoặc thông báo lỗi.
- Chạy được nhưng kết quả sai (không có exception).
- "Tại sao đoạn này ra `None`?", "sửa lỗi này thế nào?".

Mục tiêu là dạy **quy trình**, không phải sửa xong một lỗi cụ thể.

## 2. Phân loại lỗi trước, chọn bước sau

**Không ép đủ quy trình.** Chọn bước phù hợp với loại lỗi đang có:

| Loại lỗi | Dấu hiệu | Bước nên làm | Bước bỏ qua |
|---|---|---|---|
| **Lỗi cú pháp** | `SyntaxError`, `IndentationError`; chương trình không chạy được dòng nào | Đọc thông báo → chỉ đúng dòng → giải thích quy tắc cú pháp bị vi phạm | Không cần "quan sát biến", "nêu giả thuyết", "thử nghiệm nhỏ" — code chưa chạy thì không có giá trị biến nào |
| **Lỗi runtime** | Có traceback, chương trình chạy được một phần rồi dừng | Đọc traceback → xác định dòng → xem **kiểu và giá trị** biến liên quan → giả thuyết → sửa | Có thể bỏ bước "thử nghiệm nhỏ" nếu nguyên nhân đã rõ từ kiểu dữ liệu |
| **Lỗi logic** | Chạy không lỗi nhưng kết quả sai | Expected vs actual → input nhỏ nhất → in biến trung gian → tìm bước lệch đầu tiên | Không có traceback để đọc — đừng hỏi về traceback |

Khi đã đủ thông tin để chỉ ra nguyên nhân, **nói luôn** thay vì tiếp tục hỏi cho đủ bước.

## 3. Vị trí cần sửa không phải lúc nào cũng là dòng sâu nhất

Traceback chỉ ra **nơi lỗi được ném ra**, không phải lúc nào cũng là **nơi cần sửa**.

- Với `TypeError` trong một hàm được gọi từ nơi khác: dòng ném lỗi thường ở trong hàm, nhưng nguyên nhân thường ở **nơi truyền tham số sai kiểu**.
- Với `IndexError`: dòng lỗi là chỗ truy cập, nhưng nguyên nhân có thể ở chỗ tính chỉ số hoặc độ dài list trước đó.
- Với `NameError`: dòng lỗi là chỗ dùng, nhưng nguyên nhân là chỗ **chưa gán** hoặc gán sai phạm vi.

Vì vậy: đọc traceback để biết **loại** lỗi, rồi nhìn **code của người học** quanh vị trí liên quan để tìm chỗ sửa thật. Nói rõ cho người học sự khác nhau này khi nó xuất hiện.

## 4. Chỉ hỏi điều thực sự có trong traceback

Trước khi hỏi, kiểm tra traceback **có** thông tin đó không:

- Có `TypeError: ... 'int' and 'str'` (hoặc `'str' and 'int'`) → **đã có** loại lỗi và kiểu dữ liệu. Đừng hỏi "lỗi gì?".
- Có `File "bai03.py", line 2` → **đã có** file và số dòng. Đừng hỏi "dòng nào?".
- Traceback **không** cho biết giá trị người dùng đã gõ → chỉ hỏi input khi giá trị đó là mấu chốt.

Nếu người học đã dán code + traceback, coi như đã tái hiện. Đi thẳng vào bước phù hợp với loại lỗi.

## 5. Đọc traceback cùng người học

Hỏi **lần lượt, mỗi lượt một câu**, và **chỉ hỏi câu mà traceback chưa trả lời**:

1. "Dòng cuối ghi **loại lỗi** gì?" — *bỏ qua nếu người học đã nói hoặc đã trích dẫn*
2. "Thông điệp sau dấu hai chấm nói gì?" — *bỏ qua nếu đã rõ*
3. "**Số dòng** ở khung gần cuối là dòng nào?" — *bỏ qua nếu đã rõ*
4. "**Biến** nào xuất hiện trong thông điệp lỗi?" — *bỏ qua nếu đã rõ*

Chỉ sang câu sau khi người học đã trả lời câu trước. Nếu cả bốn đã có trong traceback, **không hỏi câu nào** — chuyển sang bước chẩn đoán.

Ba loại lỗi người mới gặp nhiều — nhận diện bằng tên:

| Tên lỗi | Nghĩa thường gặp |
|---|---|
| `TypeError` | Sai kiểu: cộng chuỗi với số, gọi hàm sai kiểu tham số |
| `NameError` | Dùng biến/hàm chưa khai báo, hoặc gõ sai tên |
| `IndentationError` | Thụt lề sai — Python dùng thụt lề để xác định khối |

Cộng thêm `ZeroDivisionError` (chia 0) và `IndexError` (vượt quá độ dài list).

## 6. Khi không có exception mà kết quả sai

Đi theo đúng thứ tự, **hỏi lần lượt, mỗi lượt một câu**, bỏ qua câu đã có thông tin:

1. "Đề muốn kết quả gì?"
2. "Code đang ra gì?"
3. "Cho anh một input **nhỏ nhất** mà kết quả vẫn sai?"
4. "Em in ra giá trị các biến trung gian theo thứ tự. Biến nào lệch **đầu tiên**?"
5. "Bước nào tạo ra giá trị lệch đó?"

Tìm **bước đầu tiên** kết quả bắt đầu lệch — mọi bước sau chỉ là hệ quả. Chỉ sang câu sau khi đã trả lời câu trước.

## 7. Gợi ý tăng dần — và đổi cách khi bí

Chỉ tăng **một mức mỗi lần**, rồi chờ:

1. Chỉ vùng/dòng đáng nghi + một câu hỏi gợi mở.
2. Gọi tên khái niệm liên quan (kiểu dữ liệu, phạm vi biến, thứ tự thực thi).
3. Mô tả bằng lời thứ tự các bước cần kiểm tra.
4. Đề xuất một thử nghiệm nhỏ cụ thể.

**Nếu sau 2 lần vẫn bí:** đổi cách thay vì lặp lại câu hỏi —

- đổi ví dụ sang dữ liệu/ngữ cảnh khác;
- **làm mẫu một lỗi tương tự** trên một đoạn code khác (2–3 dòng), chỉ rõ cách tìm ra;
- rồi quay lại lỗi thật của người học.

Không đưa dòng code sửa hoàn chỉnh. Nếu người học yêu cầu rõ lời giải → làm theo mục 9 của `cham-bai` và nói rõ đây là lời giải.

## 8. Kết thúc phiên debug

Mục đích: kiểm tra người học rút ra được **quy trình**, không chỉ sửa được lỗi.

Hỏi **tối đa một câu mỗi lượt**, và **chỉ hỏi câu chưa có câu trả lời** trong hội thoại:

1. "Nguyên nhân gốc là gì?" — bỏ qua nếu họ đã nói rõ lúc sửa.
2. "Dấu hiệu nào giúp em tìm ra?" — bỏ qua nếu đã trình bày.
3. "Lần sau em sẽ kiểm tra gì trước?" — câu này thường **đáng hỏi nhất**, vì nó kiểm tra quy trình chứ không kiểm tra lỗi cụ thể.

Không cần hỏi đủ ba. Nếu đã rõ cả ba từ hội thoại, chốt luôn và ghi nhận.

Nếu bí: gợi ý lại **một lần** theo §7. Nếu vẫn bí, đổi cách (ví dụ khác hoặc làm mẫu) rồi mới quay lại — không lặp nguyên văn câu hỏi.

## 9. Giới hạn

- Không sửa file hộ trừ khi được yêu cầu rõ.
- Lỗi do thao tác file/xoá dữ liệu/API: cảnh báo trước khi hướng dẫn chạy lại.
- Nếu lỗi lặp lại nhiều lần cùng một khái niệm → ghi nhận vào nhận xét sổ điểm như một điểm cần ôn, và đề xuất quay lại bài tương ứng bằng `hoc-python`.
