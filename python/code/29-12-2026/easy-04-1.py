import tu_dong_log  # tu dong luu output vao logs/29-12-2026/easy-04-1.log

# Bài 04 — Dễ câu 1–5
# Luyện if / elif / else.
#
# Kiến thức được dùng: input(), int(), float(), %, so sánh, if/elif/else, f-string
#
# --- ĐỀ BÀI ---
#
# 1. Nhập một số, in ra "Số dương", "Số âm" hoặc "Số không" tùy giá trị.
# 2. Nhập tuổi, in ra "Đủ tuổi bầu cử" nếu >= 18, ngược lại "Chưa đủ tuổi".
# 3. Nhập một số nguyên, kiểm tra và in ra nó là số chẵn hay số lẻ (gợi ý: dùng % 2).
# 4. Nhập điểm (0-10), in ra "Đậu" nếu >= 5, ngược lại "Rớt".
# 5. Nhập 2 số, in ra số lớn hơn (nếu bằng nhau thì thông báo hai số bằng nhau).
#
# --- GỢI Ý ---
#
# Câu 1: có BA trường hợp, nên cần if / elif / else.
#         Thứ tự xét: số dương (> 0), số âm (< 0), còn lại là số không.
#         Hoặc xét số không trước cũng được, miễn không bỏ sót trường hợp nào.
#
# Câu 2: chỉ HAI trường hợp -> if / else là đủ, không cần elif.
#
# Câu 3: một số chẵn khi chia 2 dư 0. Dùng phép % đã học ở Bài 03.
#         Chú ý: cần ép int vì đề nói "số nguyên".
#
# Câu 4: giống câu 2, hai trường hợp.
#         Đề nói điểm 0-10 nhưng KHÔNG yêu cầu kiểm tra ngoài khoảng, nên đừng tự thêm.
#
# Câu 5: BA trường hợp -> cần if / elif / else.
#         So sánh hai số bằng ==, >, <.
#         Thứ tự xét quan trọng: nếu xét "a > b" trước, rồi "a < b", còn lại là bằng nhau.
#
# --- CÁCH CHẠY ---
#
# Bấm Run trong VS Code.
# Output tự lưu vào logs/29-12-2026/easy-04-1.log, mỗi lần chạy một khối.
#
# --- THỬ ĐỂ TỰ KIỂM ---
#
# Câu 1: nhập 7 -> Số dương | -3 -> Số âm | 0 -> Số không
# Câu 2: 18 -> Đủ tuổi bầu cử | 17 -> Chưa đủ tuổi
# Câu 3: 4 -> chẵn | 7 -> lẻ
# Câu 4: 5 -> Đậu | 4.5 -> Rớt
# Câu 5: 9 và 4 -> 9 lớn hơn | 4 và 9 -> 9 lớn hơn | 5 và 5 -> bằng nhau
#
# Nhớ: dấu hai chấm ":" cuối mỗi dòng if/elif/else, và thụt lề đều 4 dấu cách.

# --- VIẾT CODE CỦA BẠN DƯỚI ĐÂY ---
print("Câu 1")
