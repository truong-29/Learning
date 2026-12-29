# Bài 06 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 06
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý: kiểu dữ liệu qua lại JSON, `encoding`/`ensure_ascii`, hoặc cách module `csv` trả dữ liệu về. Luôn chạy để kiểm chứng — bài này có nhiều chỗ "in ra trông hợp lý nhưng sai kiểu". Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Chuỗi tiếng Việt đi đâu về đâu.** Cho:
   ```python
   import json

   nhan_vien = {"ten": "Nguyễn Thế Ế", "tuoi": 28}
   ```
   - In `json.dumps(nhan_vien)` và `json.dumps(nhan_vien, ensure_ascii=False)`. Ghi lại **độ dài** của hai chuỗi.
   - Giả thuyết trước khi chạy: nếu ghi kết quả thứ hai vào file bằng `open("n.json", "w")` (**không** khai báo encoding), chuyện gì xảy ra trên máy của bạn? Chạy thử để kiểm chứng.
   - Trả lời 2 câu: kết quả **nào** an toàn với mọi encoding, và vì sao? Nếu muốn file vừa ngắn vừa đọc được dấu bằng mắt, bạn cần **bộ đôi** tham số nào?

2. **Bốn ô, bốn kiểu.** Cho:
   ```python
   import json

   cau = '{"ten": "Ao", "so": 3, "le": 2.5, "ban": true, "khong": null, "danh_sach": [1, "2"], "long": {"a": [{}]}}'
   du_lieu = json.loads(cau)
   ```
   - Không chạy: viết bảng gồm **tên ô** và **kiểu Python** bạn đoán (dùng tên kiểu: `str`, `int`, `float`, `bool`, `NoneType`, `list`, `dict`).
   - Chạy để kiểm tra bằng cách in `type(du_lieu[...]).__name__` cho từng ô. Chỗ nào bạn đoán sai?
   - Trả lời: `true` trong JSON về Python thành gì, và `null` thành gì? Hai cái đó có phải một không?

3. **CSV không biết cộng.** Tạo file rồi đọc:
   ```python
   import csv

   with open("hang.csv", "w", encoding="utf-8", newline="") as f:
       w = csv.writer(f)
       w.writerow(["ten", "so_luong"])
       w.writerow(["Ao", 3])
       w.writerow(["Quan", 12])
   ```
   - Đọc lại bằng `csv.reader` (bỏ qua dòng tiêu đề), in **từng hàng** kèm kiểu của phần tử thứ hai.
   - Giải thích kết quả của `hang[1] * 2` sau khi chạy — vì sao nó không phải phép nhân?
   - Sửa thành tổng số lượng **đúng** bằng `int()`, và nói rõ: `csv.reader` đã đổi kiểu cho bạn ở bước nào?

4. **Chọn đúng hàm, đúng chỗ.** Điền `json.dump` / `json.dumps` / `json.load` / `json.loads` vào bốn chỗ trống:
   - (a) cần một **chuỗi** để nhét vào một field của form web: `___(du_lieu)`
   - (b) cần ghi dữ liệu ra **file đã mở bằng `with`**: `___(du_lieu, f)`
   - (c) cần đọc một file cấu hình thành dict: `___(f)`
   - (d) cần parse chuỗi nhận được từ người dùng: `___(chuoi)`
   - Sau khi điền, **cố tình** thay (b) bằng `json.dumps(du_lieu, f)` và (d) bằng `json.loads(f)`; chạy và chép lại hai thông báo lỗi. Vì sao hai lỗi đó không hề nói "bạn chọn sai hàm"?

5. **Dòng thiếu ô, dòng thừa ô.** Cho:
   ```python
   du_tho = "ten,so_luong\nAo,3\nChi,5,thua\nBinh\n"
   ```
   - Ghi `du_tho` vào `dn.csv` (đúng bộ đôi `encoding="utf-8"` và `newline=""`), rồi đọc bằng `csv.DictReader` và in nguyên từng dict.
   - Trả lời 3 câu: dòng `Binh` nhận giá trị gì ở cột `so_luong`? Phần `thua` của dòng `Chi` nằm dưới **key** nào? Và dòng đầu tiên của file biến đi đâu?
   - Nếu bạn muốn ô thiếu thành chuỗi rỗng thay vì `None`, hãy tìm tham số nào của `DictReader` làm được (đọc lại mục 1.8) và chạy lại để chứng kiến kết quả đổi.
