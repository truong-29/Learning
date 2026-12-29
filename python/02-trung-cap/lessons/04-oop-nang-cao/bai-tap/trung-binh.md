# Bài 04 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 04
> Độ khó: Trung bình (Medium)

Các bài kết hợp đa hình, `super()`, `@property` và kiến thức Bài 01–03. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Đa hình cho phí thanh toán.** Ba hình thức thanh toán có cách tính phí **khác nhau nhưng cùng tên một câu hỏi**:
   - `TraTrucTuyen`: phí 2% trên số tiền;
   - `TraKhiNhan`: phí cố định 15.000;
   - `ChuyenKhoan`: phí 0.5% nhưng **tối thiểu** 5.000.
   Yêu cầu:
   - dựng một class cha `HinhThucThanhToan` nhận `so_tien`, và **mỗi** class con chỉ chứa phần khác biệt;
   - class cha **không** được biết tên các class con, và không được dùng `isinstance`;
   - mỗi class con có `phi()` trả về số phí; viết luôn `__str__` theo mẫu `"<tên hình thức>: phí <phi>"`;
   - gọi `in_phi(danh_sach)` với **một danh sách trộn cả ba loại**, trong đó `in_phi` chỉ được chứa **một** vòng lặp hoặc **một** comprehension — không phân nhánh theo loại.
   Kiểm chứng: thêm một class thứ tư (`ViDienThoai`, phí 1%) và xác nhận `in_phi` **không cần sửa một dòng nào**.

2. **Exception có dữ liệu — dùng `super()` để nối với Bài 03.** Ở Bài 03 bạn định nghĩa exception **không** có `__init__` riêng. Bây giờ đã có `super()`, hãy làm phiên bản mang dữ liệu:
   ```python
   class LoiVuongNgam(Exception):
       def __init__(self, ten_truong, gia_tri, toi_thieu, toi_da):
           super().__init__(f"{ten_truong} phai trong {toi_thieu}..{toi_da}, nhan duoc {gia_tri}")
           self.ten_truong = ten_truong
           self.gia_tri = gia_tri
   ```
   a) Vì sao phải có `super().__init__(...)` ở đầu? Nếu bỏ nó thì `str(e)` in ra gì?
   b) Viết `class LoiCot(LoiVuongNgam)` thêm một trường riêng `ten_cot`, với `__init__` nhận **năm** tham số và gọi `super()` để cha dựng thông báo. Kiểm chứng: `str(e)` vẫn **đúng định dạng của cha**, còn `e.ten_cot` thì có dữ liệu mới. Ghi chú: vì sao bạn không phải viết lại câu thông báo ở class con?
   c) Viết `class LoiTron(LoiVuongNgam)` **hoàn toàn rỗng** (không có thân nào ngoài docstring). Nó có nhận đủ bốn tham số và dựng đúng thông báo không? Giải thích bằng một câu, và liên hệ với điều bạn đã làm ở Bài 03.
   d) Dùng `LoiVuongNgam` để bảo vệ `class HopSu`: thuộc tính `so_it_nhat` (property) phải nằm trong 1..50, và khi gán giá trị sai thì ném `LoiVuongNgam` **đúng loại**, kèm dữ liệu. Kiểm chứng bằng cách bắt lỗi và in cả `str(e)` lẫn `e.ten_truong`.

3. **`__eq__` đúng cách cho một bản ghi.** Cho:
   ```python
   class BanGhiBan:
       def __init__(self, ma_hang, so_luong, don_gia):
           self.ma_hang = ma_hang
           self.so_luong = so_luong
           self.don_gia = don_gia
   ```
   a) Theo bạn, hai bản ghi bán được coi là **cùng một giao dịch** khi nào? Hãy nêu tiêu chí bạn chọn và **lý do** (2–3 câu) — `so_luong` có nên nằm trong tiêu chí không?
   b) Cài `__eq__` theo tiêu chí đó, có kiểm tra kiểu và trả `NotImplemented` khi so với thứ không phải `BanGhiBan`.
   c) Kiểm chứng bốn trường hợp: hai object bằng nhau theo dữ liệu; hai object khác nhau ở một trường; so với một `tuple` cùng hình dạng; so với một số. Trường hợp nào **không** gây `AttributeError`? Vì sao?
   d) Viết lại `don_gia` thành `@property` để không nhận số âm, và cho biết giá trị nào của `don_gia` làm `so_luong * don_gia` bằng 0 mà **không** phải lỗi.
