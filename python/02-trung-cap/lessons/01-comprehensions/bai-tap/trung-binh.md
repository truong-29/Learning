# Bài 01 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 01
> Độ khó: Trung bình (Medium)

Các bài này **kết hợp** comprehension với kiến thức đã học (hàm, chuỗi, dict). Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Bảng xếp loại.** Viết hàm `xep_loai(diem)` trả về `"Giỏi"` nếu `diem >= 8`, `"Khá"` nếu `diem >= 6.5`, `"Trung binh"` nếu `diem >= 5`, ngược lại `"Yeu"` (dùng `if/elif/else` và `return` như Bài 06 Track 01). Cho:
   ```python
   diem = {"An": 8.5, "Binh": 6.0, "Chi": 9.0, "Dong": 4.5, "Ha": 7.2}
   ```
   Viết **một** dict comprehension tạo dict `{ten: xep_loai(diem_cua_ten)}` gán vào `xep_loai_theo_ten`. Sau đó viết thêm một list comprehension lấy ra tên các bạn đạt `"Giỏi"`.

2. **Đếm chữ cái.** Cho đoạn văn:
   ```python
   van_ban = "Lap trinh la nghe thuat goi ra su don gian."
   ```
   Viết dict comprehension `{chữ_cái_thường: số_lần_xuất_hiện}` chỉ tính các **chữ cái**, không tính dấu cách hay dấu câu, gán vào `tan_suat`. Gợi ý tài nguyên bạn đã có: `set(...)`, `.lower()`, `.count()`, `.isalpha()`. Kiểm tra kết quả: tổng các giá trị trong `tan_suat` phải bằng số chữ cái của đoạn văn (tính bằng một comprehension khác, không đếm tay).

3. **Tách tên file và phần mở rộng.** Cho:
   ```python
   duong_dan = ["du_an/main.py", "du_an/README.md", "du_an/so lieu.md", "tai lieu.csv", "anh.png", "khong_phai_file"]
   ```
   a) Viết list comprehension lấy **tên file** (phần sau dấu `/` cuối cùng) của mỗi đường dẫn, gán vào `ten_file`. Gợi ý: `ten.split("/")` trả về list, và `[-1]` là phần tử cuối.
   b) Viết list comprehension chỉ giữ các tên file **có chứa dấu `.`**, gán vào `ten_file_co_duoi`.
   c) Viết dict comprehension `{ten_file: duoi}` với `duoi` là đoạn sau dấu `.` cuối cùng (không có dấu `.` thì để `""`), gán vào `duoi_cua_file`. File nào không có phần mở rộng thì vẫn phải xuất hiện trong dict với giá trị `""`.
