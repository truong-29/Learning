import tu_dong_log  # tu dong luu output vao logs/29-12-2026/medium-03-1.log

# Bài 03 — Trung bình câu 1
# Đổi số giây sang dạng giờ / phút / giây.
#
# Đề: Nhập số giây (ví dụ 3661), đổi và in ra dạng giờ phút giây.
#     Kết quả mong đợi cho 3661 là: 1 giờ 1 phút 1 giây
#
# Kiến thức được dùng: input(), int(), //, %, f-string
#
# Các bước:
#   1. Nhập tổng số giây (nhớ ép int vì input() trả về chuỗi).
#   2. Tách số giờ từ tổng số giây.
#   3. Tính phần giây còn lại sau khi đã lấy giờ.
#   4. Từ phần còn lại đó, tách số phút và số giây lẻ.
#   5. In ra bằng f-string đúng dạng: <giờ> giờ <phút> phút <giây> giây
#
# Chạy thử: python code/29-12-2026/medium-03-1.py
# Nhập 3661 -> phải ra đúng: 1 giờ 1 phút 1 giây

# --- VIẾT CODE CỦA BẠN DƯỚI ĐÂY ---
nhap = int(input("Nhập số giây: "))
gio = nhap // 3600
phut = (nhap % 3600) // 60
giay = nhap % 60
print(f"{gio} giờ {phut} phút {giay} giây")