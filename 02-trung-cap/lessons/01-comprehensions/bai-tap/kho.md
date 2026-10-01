# Bài 01 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 01
> Độ khó: Khó (Hard)

Ba bài dưới đây khó hơn bằng **cách tổ chức dữ liệu và lập ràng buộc**, không bằng khối lượng gõ code. Chỉ dùng kiến thức đã học ở bài này và Track 01. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Chuyển vị ma trận bằng comprehension lồng.** Cho:
   ```python
   luong = [
       [10, 20, 30],   # tuần 1: ba mặt hàng A, B, C
       [40, 50, 60],   # tuần 2
       [70, 80, 90],   # tuần 3
   ]
   ```
   Viết **đúng một** list comprehension (không dùng `for` rời rạc + `append`) tạo ma trận chuyển vị, tức là `[[10, 40, 70], [20, 50, 80], [30, 60, 90]]` — hàng trở thành cột. Gán vào `theo_mat_hang`.

   Rồi trả lời hai câu bằng vài dòng ghi chú trong file code của bạn:
   - Nếu mỗi hàng chỉ có **2** phần tử mà bạn viết `luong[0][2]`, `luong[1][2]`, `luong[2][2]` để lấy "cột 3" thì điều gì xảy ra?
   - Cách viết chuyển vị bằng comprehension phụ thuộc vào giả định gì về dữ liệu? Hãy nêu một cách kiểm tra giả định đó bằng comprehension/set mà không cần vòng lặp rời rạc.

2. **Gom nhóm học sinh theo lớp.** Cho danh sách cặp (lớp, tên):
   ```python
   phan_lop = [
       ("12A", "An"), ("12B", "Binh"), ("12A", "Chi"),
       ("12C", "Dong"), ("12A", "Ha"), ("12B", "Em"),
   ]
   ```
   Viết **một** dict comprehension sao cho kết quả là `{ten_lop: [danh sách học sinh của lớp đó]}`. Bạn **không** được dùng `for` rời rạc, không được dùng `dict[key] = ...` nhiều lần, và không được dùng `sorted` để sắp xếp tên.

   Sau đó, từ dict vừa có, viết một list comprehension cho ra số học sinh của mỗi lớp theo dạng `[("12A", 3), ...]`. Không yêu cầu thứ tự các phần tử.

3. **Đối chiếu hai nguồn dữ liệu.** Cho:
   ```python
   dan_sach_lop = ["An", "Binh", "Chi", "Dong", "Ha"]
   diem = {"An": 8, "Binh": 5, "Xuan": 7, "Chi": 3, "Ha": 9}
   ```
   Viết **ba** comprehension:
   - `chua_co_diem`: list tên trong `dan_sach_lop` nhưng **không có** trong `diem`.
   - `ngoai_danh_sach`: list tên có trong `diem` nhưng **không có** trong `dan_sach_lop` (dữ liệu rác cần điều tra).
   - `diem_hop_le`: dict `{ten: diem}` chỉ gồm các bạn vừa có trong danh sách lớp vừa có điểm **từ 5 trở lên**.

   Rồi trả lời (ghi chú thích trong file code, 2–4 câu):
   - Nếu `diem` có 200.000 bản ghi và `dan_sach_lop` có 200.000 tên, vì sao việc viết `ten not in dan_sach_lop` **ngay bên trong** comprehension là một ý tồi?
   - Đổi `dan_sach_lop` thành `set` một lần ở đầu chương trình giúp gì, và việc đổi đó làm mất đi tính chất nào của list mà bạn có thể đang vô tình dựa vào?
