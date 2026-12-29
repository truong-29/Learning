# Bài 11 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 11
> Độ khó: Khó (Hard)

Ba bài sau đòi **thiết kế để test được**, **chẩn đoán từ triệu chứng**, và **bằng chứng bằng exit code**. Đề bài chỉ cho triệu chứng; việc tìm nguyên nhân là của bạn — hints không liệt kê lỗi. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Suite xanh nhưng không có răng.** Đồng nghiệp gửi bạn một file test kèm module của nó. Module `thu_moc/phieu.py` cung cấp đúng hai hàm: `tong_tien(danh_sach_dict)` (cộng `sl * dg` từng dòng, trả về một số) và `doc_phieu(duong_dan)` (đọc JSON, trả dict có khóa `ma`). File test, nguyên văn:
   ```python
   # tests/test_phieu.py
   import json

   from thu_moc.phieu import doc_phieu, tong_tien


   def kiem_tra_tong_tien():
       assert tong_tien([{"dg": 10, "sl": 2}]) == 20


   class TestDocPhieu:
       def __init__(self):
           self.duong_dan = "phieu.json"

       def test_doc_class(self):
           assert doc_phieu(self.duong_dan)["ma"] == "P-1"


   def test_doc_danh_sach():
       with open("danh_sach.json", encoding="utf-8") as f:
           assert json.load(f)[0]["ma"] == "P-1"


   def test_ghi_danh_sach():
       du_lieu = [{"ma": "P-1", "dg": 5, "sl": 1}]
       with open("danh_sach.json", "w", encoding="utf-8") as f:
           json.dump(du_lieu, f)


   def test_tong_rong():
       assert tong_tien([]) == 0


   def test_tong_rong():
       assert tong_tien([{"dg": 1, "sl": 1}]) == 1
   ```
   Ba triệu chứng đã được ghi nhận **trên đúng file này** (mục 1.2–1.3, 1.9 giải thích cơ chế; con số cụ thể là của lần chạy thật):
   - **(X1)** "Tôi đếm trong file có **năm** chỗ `assert`. Vậy mà pytest báo `collected 3 items`. Và tôi có một `assert ... == 20` **không bao giờ chạy** mà vẫn xanh."
   - **(X2)** "Trong thư mục sạch: `1 failed, 2 passed, 1 warning` với `FileNotFoundError: [Errno 2] No such file or directory: 'danh_sach.json'`. Chạy **ngay lần thứ hai** không xóa gì: `3 passed, 1 warning`."
   - **(X3)** "Suite gọi `tong_tien` với đúng hai loại input. Nó không hề kiểm tra `sl * dg`, chỉ kiểm tra `dg`."
   - Nhiệm vụ của bạn, theo **từng** triệu chứng:
     - (X1) giải thích bằng **mấy** cơ chế khác nhau? (Đừng dừng ở một.) Với mỗi cơ chế, chỉ mặt một dòng code, và **chứng minh** nó thật bằng một lệnh: `--co -q` để đếm, `::` đích danh để chạy lẻ, hoặc xóa/sửa duy nhất một chỗ rồi chạy lại.
     - (X2) tìm dòng nào tạo ra trạng thái trên đĩa, dòng nào tiêu thụ trạng thái đó; sau đó sửa để test chạy lẻ cũng xanh mà **không** cần thư mục sạch (một thay đổi nhỏ, không xóa test).
     - (X3) thêm **hai** ca kiểm tra cho `tong_tien` phủ được `sl * dg` (một ca chỉ có `dg` sẽ lộ ra), và một test cho `doc_phieu` với dữ liệu dựng trong test chứ không phụ thuộc file có sẵn.
   - Chạy lại suite sau khi sửa và chép: dòng `collected`, dòng cuối, exit code.
   - Trả lời ba câu: (a) triệu chứng nào **dừng** được chương trình của bạn, triệu chứng nào chỉ làm bạn **tin sai**? (b) `except Exception` trong code nghiệp vụ có phát hiện được (X1) không, và vì sao? (c) Trong ba cơ chế của (X1), cơ chế nào để lại một **warning** mà người ta hay bỏ qua, và warning đó nói gì?
2. **Hàm không test được vì nó nhìn đồng hồ.** Cho:
   ```python
   # bao_tri.py
   from datetime import datetime, timedelta, timezone

   MUI = timezone(timedelta(hours=7))
   NGUONG_PHUT = 90


   def can_nhac(moc_gan_nhat):
       """True nếu lần bảo trì gần nhất đã quá NGUONG_PHUT phút so với 'bây giờ'."""
       return (datetime.now(MUI) - moc_gan_nhat) > timedelta(minutes=NGUONG_PHUT)
   ```
   - Viết **một** test cho `can_nhac` với mốc `2026-10-01 08:00+07:00`. Chạy và giải thích bằng **kết quả chạy của bạn** vì sao test này không thể tin được: nó kiểm được điều gì, và nó phụ thuộc vào cái gì mà bạn không kiểm soát?
   - Sửa `bao_tri.py` để hàm **nhận thời điểm hiện tại như tham số** (mặc định lấy từ đồng hồ), không dùng thư viện mới, không dùng mock. Viết lại test cho **năm** mốc bằng `parametrize`, có ít nhất: đúng ngưỡng, thiếu một phút, thừa một phút, mốc **naive** (không có `tzinfo`), và mốc ở múi **khác** nhưng cùng khoảnh khắc.
   - Hai ca cuối buộc bạn phải quyết định hành vi: hàm sẽ raise gì, và test của bạn **đòi** đúng lớp đó (Bài 03 + mục 1.6). Chép thông báo fail nếu bạn để lọt, và sửa cho khớp.
   - Trả lời: thiết kế "truyền đồng hồ vào" đổi cái gì để lấy cái gì? Nêu **một** chỗ trong dự án thật mà cách này gây phiền, và cách người ta xử lý chỗ đó (chỉ nêu, không code).
3. **Ba triệu chứng, một module, không được dùng `print`.** Cho module (có lỗi, nhưng không nói lỗi ở đâu):
   ```python
   # gop_hoa_don.py
   import re
   from collections import Counter
   from datetime import datetime, timedelta, timezone

   MUI = timezone(timedelta(hours=7))
   MA = re.compile(r"HĐ-(\d{3})")


   def tach_ma(chuoi):
       """Trả về số nguyên mã mặt hàng trong chuỗi, hoặc None nếu không có."""
       return int(MA.search(chuoi).group(1))


   def tong_tien(danh_sach):
       du = Counter()
       for ban in danh_sach:
           du[ban["ma"]] += ban["sl"] * ban["dg"]
       return du


   def qua_han(moc, hien_tai):
       return (hien_tai - moc) > timedelta(days=30)
   ```
   Ba hành vi được báo cáo là sai:
   - **(Y1)** `tach_ma("không có mã")` không trả `None` như docstring, mà làm **chết cả vòng lặp** xử lý dòng.
   - **(Y2)** chạy `kq = tong_tien([{"ma": "A1", "sl": 2, "dg": 10}, {"ma": "B2", "sl": 1, "dg": 5}])` rồi `sum(kq)` — bạn nhận về một thứ **không phải** tổng tiền. Cách hỏng đổi theo **loại key**: thử lại với cùng dữ liệu nhưng `"ma": 1` và `"ma": 2`, xem lần này `sum(kq)` trả lời câu hỏi nào. Chép lại cả hai kết quả trước khi sửa gì.
   - **(Y3)** `qua_han(moc_naive, hien_tai_aware)` raise `TypeError` trong khi docstring chỉ nói "so sánh hai mốc".
   - Ràng buộc: **cấm thêm `print`** vào module. Với mỗi hành vi, dùng `breakpoint()` (hoặc `python -m pytest --pdb` nếu bạn đã viết test) để quan sát, và ghi lại: lệnh bạn gõ, giá trị pytest/pdb in ra, kết luận.
   - Với mỗi cái, viết **một** test pin hành vi đúng (test phải **fail trước khi sửa** — chép exit code ở cả hai mốc: trước và sau khi sửa module).
   - Trả lời: ở (Y2), hàm module có lỗi hay docstring/hợp đồng có lỗi? Có **hai** cách sửa; nêu đánh đổi của từng cách và chọn một, với lý do hướng tới người gọi hàm (Bài 12 sẽ gọi hàm này).
