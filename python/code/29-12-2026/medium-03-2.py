import tu_dong_log  # tu dong luu output vao logs/29-12-2026/medium-03-2.log

# Bài 03 — Trung bình câu 2
# Tính chu vi và diện tích hình chữ nhật.
#
# Đề: Nhập vào chiều dài và chiều rộng hình chữ nhật,
#     tính và in ra chu vi và diện tích bằng f-string.
#
# Kiến thức được dùng: input(), float(), toán tử + - *, f-string
#
# Gợi ý:
#   - Chiều dài, chiều rộng có thể là số lẻ (2.5) nên dùng float()
#   - Chu vi hình chữ nhật = (dài + rộng) * 2
#   - Diện tích hình chữ nhật = dài * rộng
#   - In cả hai bằng f-string, nên ghi rõ đơn vị trong câu in
#
# Chạy: bấm Run trong VS Code
# Output tự lưu vào logs/29-12-2026/medium-03-2.log, mỗi lần chạy một khối có thời gian
#
# Thử: dài 5, rộng 3  ->  chu vi 16, diện tích 15
#      dài 2.5, rộng 4 ->  chu vi 13.0, diện tích 10.0

# --- VIẾT CODE CỦA BẠN DƯỚI ĐÂY ---
chieu_dai = float(input("Nhập chiều dài: "))
chieu_rong = float(input("Nhập chiều rộng: "))
chu_vi = (chieu_dai + chieu_rong) * 2
dien_tich = chieu_dai * chieu_rong
print(f"Chu vi của hình chữ nhật là: {chu_vi}")
print(f"Diện tích của hình chữ nhật là: {dien_tich}")