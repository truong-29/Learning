# Bài 11 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 11
> Độ khó: Trung bình (Medium)

Ba bài dưới đây phối pytest với các bài trước: fixture/`tmp_path` + file (Bài 06), `parametrize` + regex (Bài 10), và viết test **trước** khi có hàm (Bài 03, Bài 09). Ở cả ba bài, hãy chép **dòng `collected` và exit code** ở mỗi mốc — đó là bằng chứng, không phải phụ lục. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Dữ liệu sạch cho từng test.** Cho module:
   ```python
   # nhat_ky.py
   import json


   def ghi(danh_sach, duong_dan):
       with open(duong_dan, "w", encoding="utf-8") as f:
           json.dump(danh_sach, f, ensure_ascii=False)


   def doc(duong_dan):
       with open(duong_dan, encoding="utf-8") as f:
           return json.load(f)
   ```
   - Viết fixture `ban_ghi` trong `conftest.py` trả về **một list mới** gồm hai dict (`ma`, `sl`). Giải thích bằng một câu vì sao fixture không được trả về một list module-level dùng chung (mục 1.9).
   - Viết ba test: (a) round-trip ghi rồi đọc ra bằng nhau; (b) đọc file **không tồn tại** phải raise đúng lớp (mục 1.6 + Bài 03 §1.2 — `FileNotFoundError`); (c) `doc` trả về list các dict, và **key nào** có mặt trong phần tử đầu.
   - Cả ba test đều chạm file: dùng `tmp_path`, mỗi test một đường dẫn. Chứng minh **sự độc lập** bằng cách: chạy ba test riêng lẻ bằng `::` đích danh, rồi chạy cả suite, và so exit code.
   - Thêm một test cố tình ghi vào cùng `tmp_path / "nhat_ky.json"` **hai lần** trong một test và đọc lại. Nó có fail không? Điều đó nói gì về việc `tmp_path` bảo vệ bạn **khỏi ai**?
2. **Tám ca kiểm tra, một hàm test.** Cho validator (Bài 10):
   ```python
   # ma_lich.py
   import re

   MA = re.compile(r"LH-\d{4}-\d{2}")


   def hop_le(chuoi):
       return bool(MA.fullmatch(chuoi))
   ```
   - Bảng trường hợp: `LH-2026-05` ✓, `LH-2026-5` ✗, `lh-2026-05` ✗, `LH-2026-05 ` ✗ (một khoảng trắng cuối), `LH-20260-5` ✗, `LH-0000-00` ✓?, `XLH-2026-05` ✗, `LH-2026-05\n` ✗ (newline cuối).
   - Viết **tám** hàm test riêng, chạy, quen tay — rồi nén lại thành **một** `parametrize`. Chạy `-v` và in ra tám id.
   - Với `LH-2026-05\n` và `LH-2026-05 `: kết quả có làm bạn bất ngờ không? Chạy thêm `repr(chuoi)` và giải thích bằng Bài 10 (mục 1.3: `fullmatch` so với `search`; mục 1.7–1.8: neo `^`/`$` và ca `$` vẫn khớp **trước newline cuối** — đã đo ở đó).
   - Dùng `-k` để chỉ chạy các ca **fail**, rồi dùng `-x` và `--lf` trên suite có hai ca fail: mỗi lệnh để lại output gì, và exit code bao nhiêu?
   - Trả lời: nếu một ngày ai đó thêm `re.MULTILINE` vào mẫu, ca kiểm tra **nào** trong bảng của bạn sẽ đổi kết quả, và bạn đã có test để chặn thay đổi đó chưa?
3. **Viết test trước, chạy đỏ, rồi mới code.** Đặc tả (docstring) của một hàm chưa tồn tại:
   ```python
   # dich_thoi.py  (chưa viết gì)
   """Đọc "2 gio 15 phut" -> số phút (int).
   - Chuỗi rỗng hoặc thiếu số -> ValueError của riêng bạn.
   - "0 phut" -> 0. "24 gio" -> 1440.
   """
   ```
   - Bước 1: viết **bốn** test theo đặc tả (một cho `"2 gio 15 phut"`, một cho `"0 phut"`, một cho `"24 gio"`, một cho `"hai gio"` phải raise `ValueError`). Chạy. Chép nguyên văn phần pytest báo — lỗi nằm ở **khâu nào** (thu thập hay chạy)?
   - Bước 2: viết hàm tối thiểu để cả bốn pass. Chạy, in exit code.
   - Bước 3: thêm ca thứ năm, `"1 gio 60 phut"`. Bạn **đòi** gì ở hàm — 120, hay `ValueError`? Chọn, viết test, và nếu fail thì dùng `python -m pytest --pdb` để xem giá trị trung gian, rồi quyết định: sửa test hay sửa hàm? Ghi lại lý do bằng một câu.
   - Trả lời: ở bước 1, bạn vừa học được gì về hàm từ việc test **chưa chạy nổi**? So với cách "viết hàm trước rồi test sau", cái nào cho bạn nhiều thông tin hơn về đặc tả?
