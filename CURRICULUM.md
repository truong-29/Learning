# CURRICULUM

> Registry cho curriculum được sinh động. Không ghi điểm chi tiết ở đây.

## Current state

- Current track: `01-co-ban`
- Active segment: theo curriculum Cơ bản hiện có
- Next-generation status: `track-02-segment-3-generated` — nội dung Track 02 Bài 01–12 đã sinh và đăng ký ở dưới, chưa tới lượt học; corpus Track 02 khép lại, nhưng học viên vẫn đang ở Track 01

## Generated segments

Entry do `sinh-lo-trinh-python` thêm khi `coordinator` kết luận đủ readiness (`TRACK_READY` / `BRIDGE_REQUIRED`), hoặc khi người dùng yêu cầu rõ ràng mở rộng corpus (chế độ sinh hàng loạt). Theo mẫu:

```text
### <track> / <segment>
- Status: planned | active | completed
- Reason generated:
- Readiness evidence:
- Prerequisites:
- Lessons/projects:
- Research sources:
- Notes:
```

### 02-trung-cap / Segment 1
- Status: planned
- Reason generated: Người dùng yêu cầu mở rộng corpus Track 02 (Batch 3 — Segment 1). Thứ tự và title lấy nguyên từ `02-trung-cap/README.md`; không redesign roadmap.
- Readiness evidence: Không dựa trên `TRACK_READY`. Học viên hiện ở Track 01 (`PROGRESS.md`: 2/12 bài), nên đây là **corpus sinh trước**, chưa tới lượt học. `day-bai-python` chưa dùng Segment 1 cho tới khi Track 01 xong.
- Prerequisites: Track 01 Bài 04–12; trọng tâm Bài 06 (hàm), 07 (list/slice/`sum`/`min`/`max`), 08 (dict/set), 09 (chuỗi), 11 (`try`/`except`/`raise`), 12 (class, kế thừa sơ bộ).
- Lessons/projects: `02-trung-cap/lessons/01-comprehensions`, `02-ham-nang-cao`, `03-xu-ly-ngoai-le-nang-cao`, `04-oop-nang-cao` — 4 lesson × 8 file = 32 file; 44 bài tập (20 Dễ / 12 Trung bình / 12 Khó).
- Research sources: Sinh từ kiến thức nội tại của mô hình. Các phát hiện chỉnh sửa sau đó đã được kiểm chứng bằng runtime Python 3.11 (hành vi exception, `**` unpacking, `@property`, output ví dụ); **chưa** đối chiếu tài liệu Python chính thức.
- Notes: Segment 1 chỉ gồm Bài 01–04 (Bài 05–08 xem entry Segment 2 bên dưới). Không tạo `challenge/`, `project-task/`, solution file hay answer key. Nội dung đã lưu là source of truth — không regenerate âm thầm.

### 02-trung-cap / Segment 2
- Status: planned
- Reason generated: Người dùng yêu cầu mở rộng corpus Track 02 (Batch 3 — Segment 2: Bài 05 → 08). Thứ tự và title lấy nguyên từ `02-trung-cap/README.md`; không redesign roadmap, không sinh Bài 09+.
- Readiness evidence: Không dựa trên `TRACK_READY`. Học viên vẫn ở Track 01 (`PROGRESS.md`: 2/12 bài), nên đây là **corpus sinh trước**, chưa tới lượt học. Segment 1 đã commit (`14345ba`) và đóng băng — không sửa.
- Prerequisites: Track 01 (trọng tâm Bài 06 hàm, 07 list/`enumerate`, 08 dict/set, 10 file + JSON cơ bản, 11 `try`/`except`, 12 class); Track 02 Bài 01–04. Trong segment: Bài 05 chỉ dùng ≤ Bài 04, Bài 06 ≤ Bài 05, Bài 07 ≤ Bài 06, Bài 08 ≤ Bài 07.
- Lessons/projects: `02-trung-cap/lessons/05-module-va-package`, `06-du-lieu-co-cau-truc`, `07-iterator-va-generator`, `08-decorator-va-closure` — 4 lesson × 8 file = 32 file; 44 bài tập (20 Dễ / 12 Trung bình / 12 Khó).
- Research sources: Kiến thức nội tại của mô hình, có đối chiếu **tài liệu Python chính thức** (`docs.python.org/3`: tutorial Modules/Scopes, reference Import system & Execution model & compound/simple statements, library `venv`/`installing`/`json`/`csv`/builtins/stdtypes/datamodel/`functools`, FAQ Programming) — và kiểm chứng lại bằng **runtime Python 3.11.9**: 152 fence Python của 32 file được compile (4 fence cố ý sai cú pháp, có nhãn ❌), ví dụ tự chứa được chạy thật và so từng dòng output.
- Notes: Bài 09–12 xem entry Segment 3 bên dưới. Không `challenge/`, không `project-task/`, không solution/answer key. Bài 08 dùng từ "Decorator" để tránh nhầm với kỹ thuật "trang trí – sắp xếp – gỡ trang trí" (decorate–sort–undecorate) đã đặt tên ở Bài 02.

### 02-trung-cap / Segment 3
- Status: planned
- Reason generated: Người dùng yêu cầu mở rộng corpus Track 02 (Batch 3 — Segment 3: Bài 09 → 12, segment cuối của track). Thứ tự và title lấy nguyên từ `02-trung-cap/README.md`; không redesign roadmap, không sinh Bài 13+, không sinh Track 03.
- Readiness evidence: Không dựa trên `TRACK_READY`. Học viên vẫn ở Track 01 (`PROGRESS.md`: 2/12 bài, mọi ô Track 02 chưa đánh dấu), nên đây là **corpus sinh trước**, chưa tới lượt học. Segment 1 (`14345ba`) và Segment 2 (`4c1a4dd`) đã commit và đóng băng — không sửa.
- Prerequisites: Track 01 (trọng tâm Bài 06 hàm, 07 list/`enumerate`, 08 dict/`.get()`, 09 chuỗi, 10 file + JSON, 11 `try`/`except`, 12 class/`__init__`); Track 02 Bài 01–08. Trong segment: Bài 09 chỉ dùng ≤ Bài 08, Bài 10 ≤ Bài 09, Bài 11 ≤ Bài 10, Bài 12 ≤ Bài 11. Mảnh chưa học ở trước đều được dạy cầu nối trong bài: `zoneinfo`+`tzdata` (Windows), `unicodedata` NFC/NFD, `argparse` subcommand, `pathlib` trong `tmp_path`, `raise SystemExit` thay `sys.exit`.
- Lessons/projects: `02-trung-cap/lessons/09-thu-vien-chuan-huu-ich`, `10-regular-expression`, `11-testing-va-debugging`, `12-du-an-trung-cap` — 4 lesson × 8 file = 32 file; 44 bài tập (20 Dễ / 12 Trung bình / 12 Khó). Bài 12 là bài dự án nhưng vẫn nằm trong bundle 8 file chuẩn — không tạo `project-task/`.
- Research sources: Kiểm kê lại độc lập bằng CPython 3.11.9 trên 32 file: 168 fence Python được trích; compile tĩnh thành công 168/168, 0 SyntaxError. Runtime sau chỉnh sửa đo các ca ZoneInfo có/không có tzdata, islice, literal dấu gạch chéo, Pattern.search(pos/endpos), 26 ô Hard 2, ma trận pytest 8.2.2 hai layout × hai lệnh, Hard 1 Bài 11 qua collection/lần 1/lần 2 cùng các mã thoát đã sửa, ví dụ pdb tính giờ, và X1–X3 Hard 1 Bài 12; suite/dự án được dựng trong thư mục tạm. Vòng chỉnh sửa P-030 đo thêm: ba `date(...)` ngoài range (đều `ValueError`, không "dời tháng"), `calendar.monthrange` cho luật cộng tháng (kèm ca kẹp 2026-02-28 và 2028-02-29), `replace(tzinfo)` × `astimezone` trên toàn chương trình Bài 09 (output **giống hệt nhau** trên máy UTC+7) và ca bất biến độ dài 10.0, `pytest` capture mặc định so với `-s`, `collected 1 item` của hai hàm trùng tên (test sống sót **fail**, không pass), wrap của `argparse` theo `COLUMNS` (81 ký tự gãy ở 80 cột), và `UnicodeEncodeError` thật của redirect (`\u01a1` = `ơ`, 0 byte ghi được). Đây là inventory compile và danh sách ca runtime đã đo, không khẳng định mọi fence được chạy riêng lẻ. Tài liệu Python 3.11 chính thức đối chiếu cho datetime, re, itertools, zoneinfo; pytest 8.2.x chính thức đối chiếu exit code; hành vi C strftime và locale đối chiếu docstring + Windows runtime.
- Notes: Chưa sinh Bài 13+ và chưa sinh Track 03. Không `challenge/`, không `project-task/`, không solution/answer key, không `4-debug-lab.md`. Hành vi phụ thuộc nền tảng đều dán nhãn rõ (Windows: `strftime("%:z")`/`"%-d"` raise, `zoneinfo` cần `tzdata`, redirect stdout theo locale `cp1252`). Track 02 **xong corpus** không có nghĩa là học viên xong Track 02 — `day-bai-python` vẫn chờ Track 01.
