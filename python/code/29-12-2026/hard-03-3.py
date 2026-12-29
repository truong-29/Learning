import tu_dong_log  # tu dong luu output vao logs/29-12-2026/hard-03-3.log

# Bài 03 — Khó câu 3
# Kiểm tra "giờ hành chính" bằng toán tử logic `and` và `or`.
#
# Đề: Nhập một giờ trong ngày dưới dạng số nguyên 0–23.
#     In ra True nếu giờ đó nằm trong khoảng làm việc
#     (từ 8 đến 11 hoặc từ 13 đến 17), ngược lại False.
#
# Kiến thức được dùng: input(), int(), toán tử so sánh, `and`, `or`, print()
#
# Gợi ý:
#   - "từ 8 đến 11" là một khoảng: giờ phải >= 8 VÀ <= 11 -> ghép hai điều kiện bằng `and`
#   - "từ 13 đến 17" là khoảng thứ hai, cũng ghép bằng `and`
#   - Có hai khoảng, chỉ cần nằm trong MỘT khoảng là đủ -> ghép hai khoảng bằng `or`
#   - Cấu trúc chung: (điều kiện khoảng 1) or (điều kiện khoảng 2)
#   - Mỗi khoảng tự nó là một cụm `and`, nên đặt ngoặc cho từng cụm để dễ đọc
#
# Chạy: bấm Run trong VS Code
# Output tự lưu vào logs/29-12-2026/hard-03-3.log
#
# Thử các giờ:
#   7  -> False   (sớm quá)
#   8  -> True    (bắt đầu làm)
#   11 -> True    (hết buổi sáng)
#   12 -> False   (nghỉ trưa)
#   13 -> True    (bắt đầu buổi chiều)
#   17 -> True    (hết giờ)
#   18 -> False   (về rồi)

# --- VIẾT CODE CỦA BẠN DƯỚI ĐÂY ---
gio = int(input("Nhập giờ: "))
gio_hanh_chinh = (8 <= gio <= 11) or (13 <= gio <= 17)
print(gio_hanh_chinh)