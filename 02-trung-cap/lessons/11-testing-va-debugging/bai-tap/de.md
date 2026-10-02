# Bài 11 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 11
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý: quy ước thu thập, đọc `collected`, assert rewriting, `approx`/`raises`, và sáu lệnh pdb. Bài này **phải chạy lệnh** — đọc suông không dạy bạn gì. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Từ một hàm đến một suite.** Cho:
   ```python
   # tinh_thu.py
   def tong_le_chang(danh_sach):
       return sum(x for x in danh_sach if x % 2 == 1)
   ```
   - Tạo cây `du_an/` (mục 1.2), đặt `tinh_thu.py` vào package `thu_muc/` kèm `__init__.py`, viết `tests/test_tinh_thu.py` với **hai** hàm test: một cho `[1, 2, 3]`, một cho `[]`.
   - Chạy `python -m pytest` và chép nguyên văn ba dòng: `collected …`, dòng file, dòng cuối.
   - Sau đó **đổi tên** một trong hai hàm test thành `kiem_tra_danh_sach_trong()`, chạy lại và chép `collected …`.
   - Trả lời: suite của bạn còn kiểm tra bao nhiêu hành vi? Điều gì trong output cho bạn biết điều đó, và có dòng nào **báo lỗi** không?
2. **Ba kiểu đặt tên, ba số phận.** Tạo ba file trong `tests/`:
   ```text
   tests/test_a.py       # có def test_one(): assert True
   tests/b_test.py       # có def test_two(): assert True
   tests/kiem_c.py       # có def test_three(): assert True
   ```
   - Không chạy: đoán số test được thu thập cho **từng** file, rồi đoán con số của `python -m pytest` chạy cả thư mục.
   - Kiểm chứng bằng `python -m pytest --co -q` (chỉ thu thập, không chạy). Chép output.
   - Trả lời: `--co` có chạy test không — bạn biết điều đó bằng cách nào? Vì sao `b_test.py` được thu thập dù không bắt đầu bằng `test_`?
3. **Ba mức traceback.** Viết một test fail với hai chuỗi khác nhau (mục 1.4), rồi chạy ba lần:
   - `python -m pytest tests/test_trong_tro.py`
   - `python -m pytest tests/test_trong_tro.py --tb=line`
   - `python -m pytest tests/test_trong_tro.py --tb=native`
   - Trả lời: ba output mỗi cái cho bạn **mấy** thông tin (dòng nào hỏng / giá trị hai vế / diff hai bên)? Vì sao `--tb=native` là lựa chọn sai khi bạn debug test của mình, dù nó "giống Python nhất"?
4. **Float và lỗi.** Cho:
   ```python
   def trung_binh(danh_sach):
       return sum(danh_sach) / len(danh_sach)
   ```
   - Viết `test_khong_phai_so_chot` với `assert trung_binh([0.1, 0.2]) == 0.15`, chạy, đọc kỹ dòng `E assert …`.
   - Sửa test bằng `pytest.approx`, chạy lại cho xanh.
   - Viết `test_danh_sach_trong` dùng `with pytest.raises(ZeroDivisionError):`, chạy.
   - Viết **tiếp** `test_danh_sach_trong_kiem_valueerror` cũng với danh sách rỗng nhưng đòi `ValueError`. Chép nguyên văn thông báo fail, và trả lời: hai lần fail này khác nhau ở câu hỏi nào mà bạn phải trả lời?
5. **Sáu lệnh pdb, một lần đi.** Cho hàm có một lỗi **lệch một** (off-by-one) mà mắt khó thấy:
   ```python
   # dem_gio.py
   def so_gio_trong_ngay(bat_dau, ket_thuc):
       """Số giờ trọn vẹn giữa hai mốc, làm tròn xuống."""
       so_gio = (ket_thuc - bat_dau).total_seconds() // 3600
       breakpoint()
       return int(so_gio) + 1


   from datetime import datetime
   print(so_gio_trong_ngay(datetime(2026, 10, 1, 8), datetime(2026, 10, 1, 16)))
   ```
   - Chạy `python dem_gio.py`. Tại dấu nhắc, theo thứ tự: `ll` · `p so_gio` · `p (ket_thuc - bat_dau)` · `n` · `c`.
   - Chép transcript (đường dẫn rút gọn được, giá trị thì **không**). Bốn giá trị bạn sẽ thấy là `8.0`, `datetime.timedelta(seconds=28800)`, dòng `--Return--` kèm `->9`, và dòng in cuối cùng — nếu bạn thấy khác, hãy ghi lại đúng cái bạn thấy.
   - Vì sao ý cuối phải là `c` chứ không phải `q`? Chạy lại một lần nữa kết thúc bằng `q` và so sánh: lần nào cho bạn **kết quả cuối** của hàm?
   - Trả lời: `p so_gio` và `n` cho bạn thấy hai thứ gì khác nhau, mà một dòng `print(so_gio)` đặt trong file không cho? Lỗi nằm ở dòng nào, và bạn sẽ viết **một** test pytest nào để nó không bao giờ quay lại?
