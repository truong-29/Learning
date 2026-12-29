# Bài 02 — Ví dụ minh họa tổng hợp

> Track: Trung cấp (Intermediate) · Bài 02

## 💡 Ví dụ minh họa tổng hợp

Bộ xử lý phiếu yêu cầu hỗ trợ (ticket). Một tập dữ liệu, nhiều cách sắp xếp và lọc khác nhau — mỗi cách do **người gọi** quyết định, không phải do hàm ghi cứng.

```python
# nang: 1 = nghiêm trọng nhất; gio: số giờ đã mở
tickets = [
    {"ma": "T-101", "tieu_de": "Khong dang nhap duoc",  "nang": 1, "nhom": "auth",   "gio": 5},
    {"ma": "T-102", "tieu_de": "Sai dinh lieu bao cao", "nang": 3, "nhom": "report", "gio": 40},
    {"ma": "T-103", "tieu_de": "Tem mail bi loi",       "nang": 2, "nhom": "auth",   "gio": 12},
    {"ma": "T-104", "tieu_de": "Thieu nut luu",         "nang": 3, "nhom": "ui",     "gio": 3},
]

# 1) Hàm key tự viết — tiêu chí kép
def hang_uu_tien(t):
    return (t["nang"], -t["gio"])

theo_uu_tien = sorted(tickets, key=hang_uu_tien)
print([t["ma"] for t in theo_uu_tien])   # ['T-101', 'T-103', 'T-102', 'T-104']

# 2) lambda tại chỗ cho tiêu chí một bước
mo_lau_nhat = max(tickets, key=lambda t: t["gio"])
print(mo_lau_nhat["ma"], mo_lau_nhat["gio"])   # T-102 40

# 3) map để định dạng hàng loạt
nhan = list(map(lambda t: t["ma"] + "/" + t["nhom"], tickets))
print(nhan)   # ['T-101/auth', 'T-102/report', 'T-103/auth', 'T-104/ui']

# 4) filter giữ lại những phiếu cần xử lý gấp
cap_nhat = list(filter(lambda t: t["gio"] > 10 and t["nang"] <= 2, tickets))
print([t["ma"] for t in cap_nhat])   # ['T-103']

# 5) **kwargs — bộ lọc không liệt kê trước, kết hợp comprehension (Bài 01)
def loc(**dieu_kien):
    kq = tickets
    for ten_khoa, gia_tri in dieu_kien.items():
        kq = [t for t in kq if t[ten_khoa] == gia_tri]
    return kq

print([t["ma"] for t in loc(nhom="auth")])             # ['T-101', 'T-103']
print([t["ma"] for t in loc(nhom="report", nang=3)])   # ['T-102']

# 6) *args — nhận số danh sách tùy ý
def bao_cao(*danh_sach):
    for i in range(len(danh_sach)):
        print(f"Nhóm {i + 1}: {len(danh_sach[i])} phiếu")

bao_cao(theo_uu_tien, cap_nhat, loc(nhom="auth"))
# Nhóm 1: 4 phiếu
# Nhóm 2: 1 phiếu
# Nhóm 3: 2 phiếu
```

Giải thích:

- **Bước 1** là điểm quan trọng nhất của bài: `key` nhận một **hàm**, và hàm đó trả về một **tuple** `(nang, -gio)`. Python so sánh tuple từ trái sang phải — giống cách so hai số điện thoại: so chữ số đầu trước, bằng nhau mới sang chữ số kế. Vậy nên nhóm ưu tiên 1 luôn đứng trước nhóm 2; trong cùng nhóm ưu tiên, phiếu mở **lâu hơn** đứng trước (nhờ dấu trừ: `-40 < -3`).
- **Bước 2** dùng `lambda` vì tiêu chí chỉ là "lấy một khóa". `max` cũng hiểu `key` y như `sorted`.
- **Bước 3** dùng `map` vì đã có sẵn một phép biến đổi áp dụng cho mọi phần tử. Ở đây `lambda` hơi dài; viết `[t["ma"] + "/" + t["nhom"] for t in tickets]` cũng tốt — và ngắn hơn.
- **Bước 4** dùng `filter` vì phần biến đổi giữ nguyên phần tử, chỉ có điều kiện giữ/loại.
- **Bước 5** cho thấy giá trị thật của `**kwargs`: thêm bộ lọc mới (`loc(nang=1)`) **không cần sửa** hàm `loc`. Mỗi lần lặp, danh sách thu nhỏ dần nên nhiều điều kiện được áp dụng **nối tiếp**.
- **Bước 6** cho thấy `*args` gom các danh sách vào một tuple: `danh_sach[0]`, `danh_sach[1]`, `danh_sach[2]` theo đúng thứ tự truyền vào.

Hai điểm để ý:

- `hang_uu_tien` đọc dữ liệu nhưng **không đổi** `tickets`. `sorted` luôn trả về **list mới**; muốn thay thế thì phải gán lại.
- `loc(**dieu_kien)` chỉ hỗ trợ so sánh **bằng nhau**. Muốn lọc `gio > 10` phải mở rộng hàm — ví dụ nhận một dict các hàm kiểm tra. Đó là lúc kỹ thuật "truyền hàm vào hàm" ở mục 1.5 phát huy tác dụng.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
