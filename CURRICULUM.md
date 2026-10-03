# CURRICULUM

> Registry cho curriculum được sinh động. Không ghi điểm chi tiết ở đây.

## Current state

- Current track: `01-co-ban`
- Active segment: theo curriculum Cơ bản hiện có
- Next-generation status: `track-03-segment-1-generated` — nội dung Track 02 Bài 01–12 đã sinh và đóng băng; Track 03 mới có **Segment 1 (Bài 01–04)**, chưa tới lượt học. Học viên vẫn đang ở Track 01.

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

### 03-nang-cao / Segment 1
- Status: planned
- Reason generated: Người dùng yêu cầu mở rộng corpus Track 03 (approval tường minh: "oke triển khai Segment 1 Track 03"). Thứ tự và title lấy nguyên từ `03-nang-cao/README.md` (Bài 01 Độ phức tạp & Big-O · 02 Đệ quy & Quy hoạch động · 03 Sắp xếp & Tìm kiếm · 04 Cấu trúc dữ liệu); không redesign roadmap, không sinh Bài 05+.
- Readiness evidence: Không dựa trên `TRACK_READY`. Học viên vẫn ở Track 01 (`PROGRESS.md`: 2/12 bài, không ô Track 02/03 nào được đánh dấu), nên đây là **corpus sinh trước**. `02-trung-cap` Bài 01–12 đã sinh xong nhưng chưa học; `day-bai-python` chỉ dùng Segment này sau khi Track 01 → Track 02 thật sự hoàn thành.
- Prerequisites: Track 01 (điều kiện, vòng lặp, list/dict/set, chuỗi, `try`/`except`, class); Track 02 Bài 01–12 (trọng tâm 02 `sorted(key=)`, 04 `__eq__`/`__repr__`, 07 iterator protocol, 08 memoization `ghi_nho`, 09 `Counter`/`deque`, 11 test & docstring). Trong segment: Bài 02 **tự dạy đệ quy từ đầu** trước khi tới memo/DP (không có lesson bridge riêng); Bài 03 dùng `heapq`/`bisect` đã dạy trong chính bài; Bài 04 dùng đệ quy (Bài 02), `sorted`/`bisect`/`heapq` (Bài 03) và `__iter__` (Bài 07 Track 02). Không bài nào đòi Bài 05+.
- Lessons/projects: `03-nang-cao/lessons/01-do-phuc-tap-va-big-o`, `02-de-quy-va-quy-hoach-dong`, `03-sap-xep-va-tim-kiem`, `04-cau-truc-du-lieu` — 4 lesson × 8 file = 32 file; 44 bài tập (20 Dễ / 12 Trung bình / 12 Khó).
- Research sources: Tài liệu Python **3.11** (`docs.python.org/3.11`, bản 3.11.17) chỉ những trang thật sự dùng: HOW TO sorting (ổn định, `key` gọi đúng một lần, timsort tận dụng trật tự có sẵn), `bisect` (chữ ký `bisect_left(a, x, lo=0, hi=len(a), *, key=None)`, `key` thêm từ 3.10, *"the key function is not applied to the `x` value"*, `insort` là `O(n)`), `collections` (deque: hai đầu `O(1)`, ở giữa `O(n)`), `heapq` (bất biến `a[k] <= a[2*k+1]`, `heapify` tuyến tính), `sys` (giới hạn đệ quy để bảo vệ C stack), Data Model mục 3.3.1 (hợp đồng `__hash__`, `__bool__` fallback sang `__len__`). Kiểm chứng runtime trên **CPython 3.11.9 (Windows)** cho từng nhóm claim: đếm vòng/nhánh `log2` và `ceil(log2)`, sizing list 56→568 (8 lần đổi vùng), `sys.getsizeof`, `RecursionError` + depth đo thật (998/996-repeated), `functools.cache` `cache_info()`, bảng DP 1–3 bậc và ca memo-sai-state 1D vs 2D, `bisect_left/right` trên dữ liệu trùng và chưa sắp, stability có key bằng nhau, `nlargest`/`insort` chi phí, heap merge nhiều trang, `sys.setrecursionlimit` khi hạ xuống 300, giao thức container (`in` fallback `__iter__` rồi `__getitem__`, `ValueError: __len__() should return >= 0`, `__getitem__` nhận `slice`/số âm), `TypeError: unhashable type`, hash không nhất quán với `__eq__`, key khả biến thành dữ liệu ma, `hash()` chuỗi đổi theo tiến trình (`PYTHONHASHSEED`), và bảng 1000 khóa × 5 hàm băm (1 000 → 500 500 phép so sánh). Vòng chỉnh sửa P-035 đo thêm: `bisect_left(cot_giam, -84, key=lambda g: -g)` = **3** so với `84` cùng key = **10** (chứng minh `x` không đi qua `key`), `len(nho)` top-down bài thang máy = `t+3` (khóa `-1`, `-2`) so với bảng bottom-up `t+1` (23/27/29 so với 21/25/27 tại `t = 20/24/26`; `currsize` và `len(nho)` cùng 29), memo 2 chiều `t = 12/10/8` cho **31/25/19** khóa còn bản 1 chiều chặn `con < 0` cho đúng `t+1`, hai dãy `cach_loi` vs `cach_dp` chỉ lệch tại `t = 1`, bộ đếm "xem xét phần tử" của Medium 1 Bài 01 cho **40** (13+27) và **9**, mô hình chép chuỗi `55/5 050/500 500` là **kết quả của bộ đếm mô hình** trong khi wall-time `+` trên CPython 3.11 chỉ gấp ~4,5 lần khi `n` gấp 4, và `sys.getsizeof(No(1))` ổn định 56 byte nhưng `__dict__` dao động 288/280/272/88 trên cùng máy. QA fence: 152 fence trong corpus = 107 python + 41 text + 4 bash; 107 fence Python được compile và chạy, 0 SyntaxError, 4 fence raise **có nhãn ❌ cố ý**; output các chương trình ví dụ được so khớp từng dòng bằng cách chạy lại.
- Notes: Không `challenge/`, không `project-task/`, không solution/answer key, không validator/test artifact. Giữ convention **5/3/3** của Track 02 cho Track 03 S1. `03-nang-cao/README.md` **không đổi** (roadmap vẫn là source of truth); Bài 04 tham chiếu Bài 05 bằng chữ dạng lộ trình, không link tới lesson chưa tồn tại. CPython target 3.11.9: đã quét và không dùng API >3.11 (`itertools.batched`, `Path.walk`, `typing.override`, `except*`, `tomllib`, `graphlib`). Sinh corpus **không** đổi tiến độ học viên — `PROGRESS.md` giữ nguyên từng byte.
