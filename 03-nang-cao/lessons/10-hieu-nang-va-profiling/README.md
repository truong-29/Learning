# Bài 10 — Hiệu năng & Profiling

> Track: Nâng cao (Advanced) · Bài 10

## 🎯 Mục tiêu bài học
- Chạy trọn vòng **measure → locate → hypothesis → change ONE thing → measure again → verify behaviour unchanged**, và coi hai bước "một thứ duy nhất" + "hành vi không đổi" là điều kiện, không phải nghi thức.
- Dùng `timeit.repeat` đúng cách: phân biệt `number` (số vòng trong một lần đo) với `repeat` (số lần đo), nhìn **cả list** kết quả, và hiểu `setup` chạy một lần cho mỗi lần đo chứ không cho mỗi vòng.
- Hiểu vì sao `min()` là **cận dưới xấp xỉ ít bị nhiễu**, không phải "thời gian thật" — và phát biểu kết luận bằng quan hệ thay vì bằng giây.
- Biết `timeit` tạm tắt GC trong vùng đo, và nói được hệ quả của điều đó với code cấp phát nhiều.
- Đọc `cProfile` + `pstats` đúng nghĩa ba cột `ncalls` / `tottime` / `cumtime`, và dùng `cumtime` + `ncalls` để **chỗ cần soi** chứ không để tuyên bố tốc độ.
- Nói được vì sao profiler **không phải** benchmark — đặc biệt khi so code Python với code C.
- Dùng `tracemalloc` tối thiểu (`start` → hai snapshot → `compare_to("lineno")` → `stop`) để chỉ ra **dòng source** cấp phát; phân biệt rõ với `sys.getsizeof` (nông) và với RAM tiến trình (ngoài phạm vi).
- Nhận diện bốn đích tối ưu bằng số liệu: **thuật toán/cấu trúc dữ liệu**, **vật hóa lặp lại**, **việc bị tính lại**, **cấp phát thừa** — mỗi đích trỏ về một bài đã học.
- Trình bày kết quả hiệu năng chỉ bằng boolean, tên hàm, số đếm và quan hệ; gắn nhãn *quan sát trên máy soạn bài* cho mọi con số tuyệt đối.

## 🧩 Điều kiện cần
Bài này **mới** về dụng cụ, nhưng mọi quyết định tối ưu đều mượn lập luận của bài cũ. Không dạy lại:

| Đã học ở | Dùng để |
|---|---|
| Bài 01 (Track 03) | `T(n)`, hệ số không đổi, `time.perf_counter` đã xuất hiện ở phần lỗi thường gặp của bài đó — ở đây dùng để hiểu vì sao **một** phép đo không đủ |
| Bài 03 (Track 03) | `dict`/`set` tra O(1) so với duyệt — đích tối ưu số 1 |
| Bài 04 (Track 03) | cấu trúc nào cho phép thao tác nào; `BangBaTam` ở mục 1.7 của bài đó chính là ví dụ "đổi cấu trúc = đổi số phép so sánh" |
| Bài 05 (Track 03) | ranh giới vật hóa, `getsizeof` nông, pipeline chặn bộ nhớ — Bài 05 đã **hứa** rằng `tracemalloc` thuộc bài này |
| Bài 02 (Track 03) | memoization/DP — để caching ở đây là **quyết định đo được**, không phải kỹ thuật mới |
| Bài 06–07 (Track 03) | cặp **chờ / tính** — để biết cái gì tối ưu bằng thuật toán, cái gì bằng song song/async |
| Bài 08–09 (Track 03) | 08: thêm hình thức phải trả giá; 09: `obj.ten` không miễn phí — hai lý do khiến "đo trước khi tin" là bắt buộc |
| Bài 11 (Track 02) | pytest và tính tái lập của test — chỗ đặt các assert **hành vi**, không đặt assert giây |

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
- Trình bày một phép đo `timeit` bằng **cấu trúc** (mấy lần, bao nhiêu giá trị phân biệt, toàn bộ dương) thay vì bằng giây, và nói được điều gì **không** được phép suy ra từ nó.
- Chạy được một workload nhiều hàm qua `cProfile` + `pstats`, chỉ ra **tên** hàm và **`ncalls`**, rồi viết một giả thuyết sửa có cơ chế (không dùng chữ "nhanh hơn").
- Đổi **một** thứ, đo lại, và chứng minh hành vi không đổi bằng một dòng so sánh kết quả.
- Dùng `tracemalloc` chỉ ra **dòng source** cấp phát nhiều nhất cho một đoạn code, và giải thích vì sao con số đó không phải "RAM của tiến trình".
- Phân loại được một vấn đề hiệu năng vào một trong bốn đích của mục 1.5, và nêu công cụ/bài nào đã cho cách sửa.
- Từ chối một phép đo sai (profiler làm benchmark, một lần đo, `getsizeof` làm dung lượng) bằng **một** câu chỉ đúng loại lỗi.
- Làm xong tối đa bài bạn thấy vừa sức trong [Bài tập Dễ](bai-tap/de.md); các bài [Trung bình](bai-tap/trung-binh.md) và [Khó](bai-tap/kho.md) có thể làm dần trong vài buổi.

## 🪄 Vì sao bài này xuất hiện lúc này

Chín bài trước dạy bạn viết code **đúng nghĩa**: cấu trúc dữ liệu hợp lý, hàm không rò state, đồng thời đúng chỗ, cơ chế hiểu đến tận nơi. Bài này dạy thứ duy nhất còn thiếu để làm việc thật: **biết mình đang nói về cái gì khi nói "chậm"**. Nó đứng ở cuối chuỗi ba bài cuối của chặng này vì hai lý do đối nhau.

Nó đứng sau Bài 09 vì một lý do cụ thể: không có Bài 09, "đo" sẽ bị phản đòn. Một `__getattribute__` chặn mọi thứ (Bài 09 mục 1.7) làm mỗi dấu chấm thành một cuộc phiêu lưu; một `property` thay cho attribute thường, một `__slots__` cho ba triệu node, một registry bị sửa lúc import — tất cả đều là những chỗ mà code "trông vẫn ổn" nhưng profile thì không. Và nó đứng sau Bài 08 vì lý do ngược lại: người chưa biết nghi ngờ hình thức sẽ dùng "tối ưu" như một cái cớ để thêm abstraction. Ở đây, mỗi thêm một lớp phải được trả lời bằng `ncalls` hoặc một dòng `tracemalloc`, không bằng taste.

Cái mà bài này **cố ý không cho** cũng quan trọng: không mẹo cú pháp, không "viết thế này nhanh hơn", không ngưỡng thời gian nào trong test. `timeit` có thật, `cProfile` có thật, `tracemalloc` có thật — nhưng chúng là **dụng cụ đo**, không phải thang đo giá trị. Đó cũng là lý do mọi transcript trong bài này không có giây: một giáo trình dạy đo mà bắt người học so số của máy khác thì tự mâu thuẫn.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/02-11-2026/bai10.py`). **Mọi** phép đo của bạn phải có: `number`, `repeat`, dữ liệu vào cố định, và một dòng kiểm hành vi không đổi.
- File profile sinh ra (`*.prof`, output `pstats`) để **ngoài** thư mục bài học; trong bài chỉ giữ kết luận dạng số đếm.
- Đánh dấu `[x]` bài này trong `PROGRESS.md` **sau khi** bạn tự làm bài tập, không phải sau khi đọc lý thuyết.
- Bài trước: [Bài 09 — Python sâu](../09-python-sau/README.md)
- Bài tiếp theo: [Bài 11 — Bài toán phỏng vấn](../11-bai-toan-phong-van/README.md)
- Quay lại lộ trình: [Track 03 — Nâng cao](../../README.md)
