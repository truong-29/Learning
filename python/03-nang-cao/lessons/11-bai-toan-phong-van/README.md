# Bài 11 — Bài toán phỏng vấn

> Track: Nâng cao (Advanced) · Bài 11

## 🎯 Mục tiêu bài học
- Chạy được **quy trình mười bước** trên một đề chưa có dòng code nào: đọc đề → chốt hợp đồng input/output → nhận hình dạng bài → brute force baseline → tìm phần bị tính lại → phát biểu bất biến → chọn cấu trúc đã học → suy độ phức tạp → cài → kiểm biên.
- Nhận diện **sáu họ bài** và cấu trúc tương ứng của chúng: tra theo khóa / đếm tần suất, quét có trật tự (tìm nhị phân + hai con trỏ), cửa sổ trượt + tổng tích lũy, ngăn xếp/queue, heap và top-k, cây/đồ thị.
- Tự dựng hai kỹ thuật **chưa bài nào dạy tên** nhưng đã đủ nguyên liệu: **hai con trỏ** (mục 1.3) và **cửa sổ trượt / prefix** (mục 1.4).
- Trình bày độ phức tạp bằng **số thao tác và công thức**, không bằng giây: nói được `n`, `k`, `V`, `E` và chỉ ra vòng lặp nào sinh ra số hạng nào.
- Chọn và **bảo vệ** một cách giải trước các phương án hợp lý khác, bằng số phép — bao gồm cả việc từ chối: nói "cái này cần cấu trúc chưa học, và với ràng buộc đã cho thì BFS là đủ".
- Viết ra **bất biến** của thuật toán thành một câu tiếng Việt, và dùng nó để bắt lỗi mà test thông thường không bắt được.
- Đóng dấu **hợp đồng output**: đơn nhất, duyệt được, hay chuẩn hóa — và nếu chuẩn hóa thì nêu tiêu chí phụ để kết quả không phụ thuộc thứ tự input.
- Dùng DP và tham lam **đúng vai trò**: DP là reuse của Bài 02 (state/transition/base), tham lam là một mệnh đề phải chứng minh hoặc phải có phản ví dụ.

## 🧩 Điều kiện cần
Bài này không dạy cấu trúc mới. Nó dạy **cách chọn**, nên mọi nguyên liệu đều phải đã có:

| Đã học ở | Dùng để |
|---|---|
| Bài 01 (Track 03) | đếm thao tác theo `n`; "lồng nhau thì nhân"; `O(1)` của bảng băm là **trung bình**; thời gian và bộ nhớ là hai trục |
| Bài 02 (Track 03) | state / transition / base, memo và bottom-up; Bài tập Trung bình 3 đã cho thấy tham lam và DP chia tay nhau ở đâu |
| Bài 03 (Track 03) | bất biến tìm nhị phân; `bisect_right − bisect_left` = số lần xuất hiện; `sorted(key=)` ổn định và tuple so từ trái sang phải; heap và `O(n log k)` của top-k |
| Bài 04 (Track 03) | stack với bất biến ngoặc; `deque`; đồ thị dict kề, BFS, `visited`, thành phần liên thông; `BangBaTam` — đổi cấu trúc là đổi số phép so sánh; điều kiện hashable của khóa |
| Bài 05 (Track 03) | vì sao bộ nhớ phụ là một trục thật: `list(...)` phá ngay một pipeline `O(1)` |
| Bài 09 (Track 02) | `Counter` / `defaultdict` cho họ đếm; `itertools.accumulate` cho prefix; `deque(maxlen=…)` cho cửa sổ chặn |
| Bài 10 (Track 03) | kỷ luật bằng chứng: không ngưỡng giây, không ngưỡng byte — bài này thay phép đo bằng **số thao tác** |

## 📚 Mục lục bài học
1. [Kiến thức cơ bản](1-ly-thuyet.md) — mười bước, sáu họ, hai cây cầu nối, hợp đồng output
2. [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md) — một đề đi trọn mười bước, transcript không có giây
3. [Lỗi thường gặp](3-loi-thuong-gap.md) — chín cách sai mà code vẫn chạy
4. Bài tập theo cấp độ:
   - [Dễ (Easy)](bai-tap/de.md) — 5 bài, mỗi bài một họ
   - [Trung bình (Medium)](bai-tap/trung-binh.md) — 3 bài, tự viết bất biến và độ phức tạp
   - [Khó (Hard)](bai-tap/kho.md) — 3 bài, chọn và bảo vệ phương án
5. [Gợi ý hướng dẫn](goi-y/huong-dan.md)

## ✅ Thế nào là hoàn thành
- Làm hết [Bài tập Dễ](bai-tap/de.md) và với mỗi bài nói được **một câu bất biến** + (bài 1, bài 3) **hai con số độ phức tạp**.
- Với một đề lạ bất kỳ, chỉ ra được trong ba phút: hợp đồng input/output, họ nào trong sáu họ, và brute force của nó giá bao nhiêu phép.
- Chạy được hai cây cầu nối: viết một vòng hai con trỏ trên dãy đã sắp và dịch một cửa sổ cỡ cố định bằng một phép cộng một phép trừ — **không** cần đọc lại lý thuyết.
- Bắt được một lỗi "đủ số dòng nhưng sai thành viên" bằng dữ liệu biên, không bằng cách nhìn code: hòa điểm ở biên `k`, toàn số âm, `k > n`, đồ thị có chu trình.
- Nói rõ một đề thuộc kiểu output nào trong ba kiểu, và nếu là chuẩn hóa thì nêu được tiêu chí phụ làm kết quả **độc lập với thứ tự input**.
- Với ba bài [Khó](bai-tap/kho.md): bảo vệ lựa chọn bằng số phép, và nói được ít nhất một điều nằm **ngoài** phạm vi bài này (mục 1.12) kèm lý do nền tảng.
- Làm tới đâu hay tới đó — nhưng mỗi bài đã làm phải có đủ: hai ví dụ chạy đúng, bất biến viết ra, độ phức tạp nêu đúng biến, và ca adversarial đã chạy thật.

## 🪄 Vì sao bài này xuất hiện lúc này

Mười bài trước dạy bạn **viết và hiểu** code. Bài này dạy việc duy nhất chưa bài nào đặt lên trước: đứng trước một đề **chưa tồn tại thành code**, và vẫn đi tới một kết luận có bằng chứng.

Sự khác biệt với Bài 10 là chủ ý, và cần nói thẳng. Ở Bài 10, chương trình đã chạy: bạn đo, bạn thấy tên hàm và `ncalls`, bạn đổi một thứ và đo lại. Ở đây **không có gì để đo** — chương trình chưa tồn tại. Loại bằng chứng còn lại là cấu trúc vòng lặp và chi phí của cấu trúc dữ liệu, tức là đúng cái Bài 01 đã dạy mà chưa lần nào bắt bạn *dùng để quyết định*. Ai quen Bài 10 sẽ trượt ở đây theo kiểu rất cụ thể: mở `time.perf_counter` trên 200 phần tử rồi kết luận "thế này nhanh hơn". Hai bài đều đúng, nhưng trên hai đối tượng khác nhau.

Về lộ trình: bảng chủ đề của track này ghi bài 11 là luyện đề phỏng vấn mức Medium/Hard theo chủ đề, và cái tên hay được nêu ra cho chủ đề đó là **LeetCode**. Bài này cố ý **không** lấy đề từ đó: mọi đề ở đây tự soạn, tự chứa, chạy và kiểm bằng đúng những gì repo đã dạy, không cần tài khoản, không cần trang nào, không cần một judge nào chấp nhận. Roadmap nói "luyện theo chủ đề" — ở đây chủ đề là sáu họ ở mục 1.2–1.7, và đó mới là thứ mang đi được.

Cũng chủ ý: bài này **không** dạy quay lui, trie, bitmask, union-find, sweep line hay đường đi ngắn nhất có trọng số. Không phải vì chúng khó, mà vì corpus này chưa dựng nền cho chúng — mục 1.12 ghi lại từng cái kèm lý do. Một giáo trình luyện phỏng vấn mà âm thầm dùng DP hai chiều phức tạp hay monotonic stack như thể "ai cũng biết" là một giáo trình đang dạy bằng cách học thuộc.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/05-11-2026/bai11.py`). Mỗi đề nộp **bốn thứ**: hàm, bất biến, độ phức tạp, và ca biên đã chạy.
- Đề nào làm được mà không giải thích được bất biến: coi như chưa làm.
- Làm xong bài này thì sang [Bài 12 — Dự án lớn tổng hợp](../12-du-an-lon-tong-hop/README.md): toàn bộ quy trình ở đây (hợp đồng, bất biến, độ phức tạp, output chuẩn hóa) sẽ được dùng để dựng một dự án thật.
- Bài trước: [Bài 10 — Hiệu năng & Profiling](../10-hieu-nang-va-profiling/README.md)
- Quay lại lộ trình: [Track 03 — Nâng cao](../../README.md)
