# Bài 11 — Testing & Debugging

> Track: Trung cấp (Intermediate) · Bài 11

## 🎯 Mục tiêu bài học
- Viết được test pytest: file `test_*.py`, hàm `test_*`, `assert` trần — và hiểu vì sao pytest **viết lại** `assert` để lỗi nói được nhiều hơn.
- Đọc được kết quả chạy test: `.`/`F`, dòng summary, và **exit code** khi đưa vào script.
- Dùng `pytest.raises` cho hành vi lỗi, `pytest.approx` cho số thực, `@pytest.mark.parametrize` cho nhiều bộ dữ liệu.
- Viết fixture: dựng dữ liệu lặp lại, có teardown bằng `yield`, chia sẻ qua `conftest.py`, và dùng `tmp_path` để test file mà không đụng thư mục thật.
- Debug bằng `breakpoint()`: dừng đúng chỗ, in biến, bước từng dòng — thay cho việc rải `print` rồi xóa.
- Biết **cái gì đáng test**: hành vi nhìn thấy được qua API công khai, biên, và lỗi.

## 🧩 Điều kiện cần
| Đã học ở | Dùng để |
|---|---|
| Bài 05 (Track 02) | package, `__init__.py`, `python -m` — ba thứ quyết định `import` trong test có chạy hay không |
| Bài 02 (Track 02) | hàm là giá trị, tham số — cơ chế "pytest gọi helper giúp bạn" (fixture) |
| Bài 03 (Track 02) | lớp lỗi và `raise`: `pytest.raises` bắt đúng lớp nào |
| Bài 12 (Track 01) + Bài 04 (Track 02) | `class`, `__init__`, `self`, `__eq__` — vì sao pytest **bỏ qua** class test có `__init__`, và `assert a == b` nghĩa gì với object của bạn |
| Bài 09 (Track 02) | `datetime` aware, `timedelta`, `Counter` — dữ liệu và hàm bị test |
| Bài 10 (Track 02) | regex — hàm bị test, và các ca biên để đưa vào `parametrize` |
| Bài 06 (Track 02) | CSV/JSON — test đọc ghi file dùng `tmp_path` |

## 🧰 Cài đặt công cụ (làm trước khi đọc lý thuyết)

`pytest` **không** đi kèm Python — khác `datetime` (Bài 09) hay `re` (Bài 10) là thư viện chuẩn. Nên thứ phải cài thêm là một gói ngoài, và chuyện đó thuộc về `pip`. Làm trong venv của dự án (Bài 05 §1.8), và gọi pip qua `python -m pip` để chắc chắn đang cài vào đúng Python sẽ chạy test:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install "pytest==8.2.2"
python -m pytest --version
```

Trên macOS/Linux, dùng:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install "pytest==8.2.2"
python -m pytest --version
```

Nếu bỏ qua bước cài, lệnh đầu tiên sẽ chết ngay ở tầng Python chứ không phải tầng test (đo trong một venv vừa tạo):

```text
python -m pytest --version
... No module named pytest
```

Vì sao phải pin phiên bản trong bài này: mọi transcript console ở `1-ly-thuyet.md` và `2-vi-du-tong-hop.md` được **đo trên pytest 8.2.2**. Các quy ước thu thập, `assert` rewriting, exit code 0/1/2/4/5 và fixture scope mặc định là hành vi ổn định; nhưng **cách trình bày** output (số cột, dòng `plugins:`, đường dẫn `tests\` hay `tests/`) đổi theo phiên bản và theo máy. Nếu bạn cài bản mới hơn, hãy so sánh **thông tin** (test nào pass/fail, `collected` là bao nhiêu, exit code) thay vì so từng ký tự với transcript trong bài.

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
- Chạy được `python -m pytest` từ gốc dự án trong `2-vi-du-tong-hop.md` (suite xanh), và giải thích được vì sao quy tắc "dùng `python -m pytest`" vẫn đúng cả khi lệnh `pytest` trần cũng chạy được ở layout có `conftest.py` gốc — bằng cách dựng lại **ma trận layout có/không có `conftest.py` gốc × hai lệnh** ở mục 1.2 ngay trên máy bạn và chép lại bốn ô kết quả.
- Viết một test `parametrize` với ít nhất 4 bộ dữ liệu, chạy `-v`, và đọc được **id** của từng trường hợp trong output.
- Dùng `breakpoint()` để trả lời một câu hỏi về giá trị trung gian **mà không thêm dòng `print` nào** vào file.
- Chỉ ra được: `pytest --pdb` đưa bạn tới đúng dòng assert thất bại, và `-x` dừng ở test đầu tiên fail.

## 🪄 Vì sao bài này xuất hiện lúc này
Mười bài trước dạy bạn **viết** code Python. Bài này dạy thứ mà một dự án thật cần mà code một file không có: **bằng chứng**. Từ giờ, khi sửa Bài 09 sang Bài 10, bạn phải biết mình không làm hỏng cái gì. pytest được chọn vì nó là chuẩn thực tế của Python, vì `assert` trần viết rất nhanh, và vì fixture là cách dễ nhất để học idea "thứ này dựng hộ bạn dữ liệu sạch trước mỗi lần chạy". Phần debugger (`breakpoint()`) là kỹ năng bạn dùng suốt đời, kể cả khi không có test.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/05-10-2026/bai11.py`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` sau khi tự làm bài tập.
- Bài trước: [Bài 10 — Regular Expression](../10-regular-expression/README.md)
- Bài tiếp theo (lộ trình): **Bài 12 — Dự án Trung cấp**
- Quay lại lộ trình: [Track 02 — Trung cấp](../../README.md)
