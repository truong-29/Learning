# Đáp án — Mô-đun 16: Mô tả lỗi

> Mở sau khi đã tự làm. Mỗi đáp án gắn với **phiên + bước + số câu** trong bài gốc.

## Phiên 16.1 · Bước 3 — Điền 12 từ vựng lỗi

Đề bài (`module-16.md`, phiên 16.1, Bước 3) — **nguyên văn 12 câu**. Bảng từ trong bài: *bug, error, crash, fail, freeze, expected, actual, reproduce, step, environment, severity, workaround*.

| # | Câu gốc | Đáp án | Vì sao |
|---:|---|---|---|
| 1 | I can ___ the problem on my laptop. | **reproduce** | "tái hiện" — làm lại được lỗi |
| 2 | The app ___ when I open the camera. | **crashes** *(hoặc "freezes")* | "sập" hoặc "treo". Bài yêu cầu phân biệt: câu 2 vs câu 11 |
| 3 | ___: the total price is 100,000 VND. | **Expected** *(hoặc **Actual** — xem ghi chú)* | Nhãn **mong đợi**. Chỉ đúng khi 100.000 là giá **đúng ra phải hiện** |
| 4 | ___: the total price is 90,000 VND. | **Actual** *(hoặc **Expected** — xem ghi chú)* | Nhãn **thực tế**. Chỉ đúng khi 90.000 là giá **hệ thống thật sự hiện** |
| 5 | The build ___ because one test is red. | **fails** | Build **thất bại** |
| 6 | Please write the ___ to reproduce. | **steps** | "các bước". **Không** điền "steps to reproduce" — sẽ thành *…steps to reproduce to reproduce* (lặp) |
| 7 | ___ 2: click the "Save" button. | **Step** | "Bước 2" |
| 8 | This bug only happens in one ___. | **environment** | "môi trường" cụ thể |
| 9 | I set the ___ to high because users cannot log in. | **severity** | "mức độ nghiêm trọng" |
| 10 | As a ___, you can use the old page. | **workaround** | "cách xử lý tạm" |
| 11 | The screen ___ for five seconds, then it works again. | **freezes** | "treo" nhưng chưa tắt — khác "crash" |
| 12 | The page shows an ___ in red. | **error** | "thông báo lỗi" hiển thị |

**Hai cặp phải phân biệt (theo tiêu chí bài):**

- **Câu 2 vs câu 11** — *crash* (tắt hẳn) vs *freeze* (treo rồi hồi). Câu 2 chấp nhận cả hai vì "when I open the camera" có thể sập hoặc treo; câu 11 bắt buộc "freezes" vì "then it works again".
- **Câu 3 vs câu 4** — *expected* (mong đợi) vs *actual* (thực tế). Chỉ đúng khi gắn với **kịch bản có dữ kiện** ở mục dưới; đề gốc không nói giá nào đúng nên **không** có một thứ tự cố định.

**Câu 3 và câu 4 — đề thiếu ngữ cảnh, đọc kỹ:**

Đề chỉ đưa hai con số, **không nói** con số nào là giá đúng. Vì vậy **hai kịch bản đều hợp lệ**:

| Kịch bản | Câu 3 | Câu 4 |
|---|---|---|
| Giá đúng là 100.000 (ví dụ: bảng giá ghi 100.000) | **Expected** | **Actual** |
| Giá đúng là 90.000 (ví dụ: đang có khuyến mãi 10%) | **Actual** | **Expected** |

Cách chấm: **nhận cả hai** nếu người học nêu được kịch bản. Ghi vào sổ là *"đề mở ngữ cảnh"*. Nếu người học đổi chỗ mà không nêu lý do, hỏi lại một câu — đó là **chưa nêu ngữ cảnh**, không phải sai kiến thức.

Bài học thật ở đây: khi báo lỗi, **luôn ghi giá đúng là bao nhiêu**, không chỉ ghi hai con số.

**Biến thể chấp nhận:** câu 6 **chỉ** "steps" (không thêm "to reproduce" — sẽ lặp). Câu 9 có thể viết "severity level".

## Phiên 16.2–16.6 — bài mở

Các phiên sau giao viết báo lỗi hoàn chỉnh, tự soạn. Tiêu chí ở cuối mỗi phiên trong bài gốc; xem thêm `bai-luyen/05-bao-loi.md`.
