import tu_dong_log  # tu dong luu output vao logs/29-12-2026/medium-03-3.log

# Bài 03 — Trung bình câu 3
# Kiểm tra điều kiện lái xe bằng toán tử logic `and`.
#
# Đề: Nhập tuổi và trả lời True/False cho câu hỏi:
#     người này có đủ điều kiện lái xe không
#     (đủ 18 tuổi VÀ dưới 65 tuổi)? Dùng toán tử logic `and`.
#
# Kiến thức được dùng: input(), int(), toán tử so sánh, `and`, print()
#
# Gợi ý:
#   - "đủ 18 tuổi" nghĩa là 18 tuổi trở lên -> dùng >= 18
#   - "dưới 65 tuổi" nghĩa là chưa tới 65 -> dùng < 65
#   - Hai điều kiện phải cùng đúng thì mới được lái -> ghép bằng `and`
#   - Kết quả của cả biểu thức đã là True/False, in thẳng ra được
#
# Chạy: bấm Run trong VS Code, hoặc `py code\29-12-2026\medium-03-3.py`
# Output tự lưu vào logs/29-12-2026/medium-03-3.log
#
# Thử các tuổi: 17 (False), 18 (True), 30 (True), 64 (True), 65 (False)

# --- VIẾT CODE CỦA BẠN DƯỚI ĐÂY ---
nhap_tuoi = int(input("Nhập tuổi: "))
dieu_kien_lai_xe = (nhap_tuoi >= 18) and (nhap_tuoi <65)
print(dieu_kien_lai_xe)