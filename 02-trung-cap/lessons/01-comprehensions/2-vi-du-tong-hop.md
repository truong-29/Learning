# Bài 01 — Ví dụ minh họa tổng hợp

> Track: Trung cấp (Intermediate) · Bài 01

## 💡 Ví dụ minh họa tổng hợp

Chương trình nhỏ quản lý đơn hàng, dùng comprehension cho mọi bước biến đổi dữ liệu:

```python
# Mỗi đơn hàng: khách, số lượng, đơn giá
don_hang = [
    {"khach": "An",   "so_luong": 3,  "don_gia": 15000},
    {"khach": "Binh", "so_luong": 0,  "don_gia": 20000},
    {"khach": "Chi",  "so_luong": 2,  "don_gia": 50000},
    {"khach": "Dong", "so_luong": 5,  "don_gia": 12000},
    {"khach": "An",   "so_luong": 1,  "don_gia": 99000},
]

# 1) Lọc đơn hợp lệ (có số lượng và đơn giá dương) — dùng if lọc
hop_le = [d for d in don_hang if d["so_luong"] > 0 and d["don_gia"] > 0]
print(len(hop_le))   # 4

# 2) Thành tiền từng đơn hợp lệ — biến đổi giá trị
thanh_tien = [d["so_luong"] * d["don_gia"] for d in hop_le]
print(thanh_tien)    # [45000, 100000, 60000, 99000]

# 3) Tổng doanh thu — generator expression, không tạo list trung gian
tong = sum(d["so_luong"] * d["don_gia"] for d in hop_le)
print(tong)          # 304000

# 4) Khách nào chi trên 50.000 một đơn? — dict comprehension + if lọc
khach_lon = {d["khach"]: d["so_luong"] * d["don_gia"] for d in hop_le if d["so_luong"] * d["don_gia"] > 50000}
print(khach_lon)     # {'Chi': 100000, 'Dong': 60000, 'An': 99000}

# 5) Gộp tiền theo khách — comprehension lồng trên tập khách riêng biệt
tat_ca_khach = {d["khach"] for d in hop_le}
tong_theo_khach = {
    ten: sum(d["so_luong"] * d["don_gia"] for d in hop_le if d["khach"] == ten)
    for ten in tat_ca_khach
}
print(tong_theo_khach)   # {'An': 144000, 'Chi': 100000, 'Dong': 60000}

# 6) Nhãn ưu đãi cho từng khách — if ... else chọn giá trị
nhan = ["Ưu đãi" if tong_theo_khach[ten] >= 100000 else "Thường" for ten in tat_ca_khach]
print(nhan)          # ['Ưu đãi', 'Ưu đãi', 'Thường'] (thứ tự thay đổi theo set)
```

Giải thích:

- **Bước 1** dùng `if` **sau** `for` → số phần tử giảm từ 5 xuống 4 (đơn của Binh có `so_luong = 0` bị loại).
- **Bước 2** biến đổi từng phần tử thành một con số mới, vẫn giữ đủ số lượng phần tử.
- **Bước 3** là generator expression: `sum` tự tiêu thụ từng giá trị, Python không phải dựng list 4 phần tử rồi tính tổng. Với danh sách hàng triệu đơn, khác biệt này rõ rệt.
- **Bước 4** kết hợp cả hai: `if` lọc ở cuối, và biểu thức `key: value` ở đầu để dựng dict.
- **Bước 5** là comprehension lồng: duyệt tập khách riêng biệt, rồi với mỗi khách lại quét toàn bộ đơn. Cách này đơn giản nhưng **lặp lại dữ liệu nhiều lần**; đủ dùng với vài trăm đơn, chưa phù hợp với hàng triệu đơn.
- **Bước 6** dùng `if ... else` **trước** `for` nên kết quả luôn có đủ số khách, không ai bị loại.

Hai điểm để ý:

- Thứ tự phần tử của **set** (`tat_ca_khach`) không được đảm bảo cố định giữa các lần chạy. Nếu bạn cần thứ tự ổn định để in ra, hãy lấy từ list gốc thay vì từ set.
- Dict comprehension ở bước 4 **không gộp được hai đơn của cùng một khách**: nếu hai đơn của "An" cùng vượt 50.000, key `'An'` sẽ bị đơn đứng sau **đè** lên đơn đứng trước, chứ không cộng dồn. Đó là lý do bước 5 phải dùng `sum(...)` thay vì viết dict comprehension trực tiếp.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
