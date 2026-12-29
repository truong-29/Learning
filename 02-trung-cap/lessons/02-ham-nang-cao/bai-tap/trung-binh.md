# Bài 02 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 02
> Độ khó: Trung bình (Medium)

Các bài kết hợp hàm nâng cao với dữ liệu thật và kiến thức đã học (dict, chuỗi, comprehension). Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Sắp xếp theo tiêu chí do người gọi chọn.** Cho:
   ```python
   nhan_vien = [
       {"ten": "Ha",     "phong": "ky",    "luong": 21, "tham_nien": 3},
       {"ten": "An",     "phong": "dev",   "luong": 30, "tham_nien": 5},
       {"ten": "Binh",   "phong": "dev",   "luong": 18, "tham_nien": 2},
       {"ten": "Chi",    "phong": "ky",    "luong": 30, "tham_nien": 1},
   ]
   ```
   Viết hàm `sap_xep(danh_sach, khoa, giam_dan=False)` trả về **list mới** đã sắp theo khóa `khoa` (một chuỗi như `"luong"`, `"ten"`, `"tham_nien"`), mặc định tăng dần; nếu `giam_dan=True` thì giảm dần. Không được dùng `if/elif` liệt kê từng khóa.
   - Gọi thử: `sap_xep(nhan_vien, "luong", True)` và `sap_xep(nhan_vien, "ten")`.
   - Ghi chú: vì sao chỉ cần **một** dòng `sorted` bất kể số khóa nhiều hơn nữa?

2. **Một helper, hai cách dùng.** Cho danh sách họ tên chưa sạch:
   ```python
   ho_ten = ["   nguyen  van  A ", "Tran   B", "  LE  ", "pham"]
   ```
   a) Viết hàm `ap_dung(danh_sach, bien_doi)` dùng `map` bên trong và **trả về list** đã áp dụng `bien_doi` cho từng phần tử.
   b) Với `ap_dung`, dùng **hai lambda khác nhau** trên cùng `ho_ten`:
      - lambda thứ nhất: trả về tên đã thu gọn khoảng trắng (nhiều khoảng trắng thành một, không còn khoảng trắng đầu/cuối) và viết hoa chữ cái đầu của mỗi phần tên. Những thứ bạn đã có: `str.split()`, `" ".join(...)`, `str.upper()`, và slicing `chuoi[0]` / `chuoi[1:]`;
      - lambda thứ hai: chỉ trả về **độ dài** của tên sau khi `strip()`.
   c) In hai kết quả. Ghi chú: nếu viết thẳng hai `lambda` dài ngay trong `map` mà không qua `ap_dung`, code của bạn gọn hơn hay rối hơn? Trường hợp nào `ap_dung` vẫn đáng viết?

3. **Sinh thẻ thông tin từ `**kwargs` — kèm lọc dữ liệu thiếu.** Viết hàm `the_thong_tin(**du_lieu)` trả về **list** các chuỗi dạng `"<tên-trường>gia trị</tên-trường>"` cho **mọi** cặp có giá trị **không phải** `None`, và trả về list rỗng nếu không có cặp nào hợp lệ.
   - Gọi với `the_thong_tin(ten="An", tuoi=18, email=None, so_dien_thoai=None)`.
   - Kết quả mong đợi có đúng 2 phần tử, và bạn phải kiểm chứng bằng cách in `len(...)`.
   - Ghi chú trong file code: nếu thay `None` bằng `""` (chuỗi rỗng) thì hành vi "bỏ qua" còn đúng không? Bạn cần sửa gì nếu muốn bỏ qua cả `""`?
