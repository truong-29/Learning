# Bài 04 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 04
> Độ khó: Khó (Hard)

Ba bài khó hơn bằng **quyết định tổ chức class**, không bằng số dòng. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Tái cấu trúc một class "phẳng".** 🔧 Đoạn dưới **chạy đúng** nhưng thiết kế sẽ vỡ khi thêm loại mới:
   ```python
   class MonAn:
       def __init__(self, ten, gia, loai):
           self.ten = ten
           self.gia = gia
           self.loai = loai          # "phuc_vu" | "dong_goi" | "tu_chon"

       def thanh_tien(self):
           if self.loai == "phuc_vu":
               return self.gia * 1.10
           elif self.loai == "dong_goi":
               return self.gia + 5000
           elif self.loai == "tu_chon":
               return self.gia
           return self.gia

       def mo_ta(self):
           if self.loai == "phuc_vu":
               return f"{self.ten}: phục vụ tại bàn"
           elif self.loai == "dong_goi":
               return f"{self.ten}: mang đi, hộp 5000"
           return f"{self.ten}: ăn tại chỗ tự chọn"
   ```
   Yêu cầu:
   - chuyển sang **một class cha + ba class con**, mỗi class con chỉ chứa phần riêng của mình;
   - `thanh_tien()` và `mo_ta()` không còn xuất hiện nhánh `if/elif` nào;
   - thêm loại thứ tư (`GiaiKhat`, phụ thu 3.000) và chứng minh **không** phải sửa class cha lẫn các class con cũ;
   - giữ nguyên được cách dùng kiểu `print(mon.mo_ta())` cho người đọc.
   - Ghi chú 3–5 câu: bản cũ lưu `loai` dưới dạng **chuỗi** rồi rẽ nhánh theo chuỗi — rủi ro cụ thể nào xảy ra khi ai đó gõ `"Phuc Vu"` (hoa) hoặc thêm một giá trị mới mà quên sửa `thanh_tien`? Bản mới còn rủi ro đó không?

2. **Thiết kế cho báo cáo, và một quyết định về thuộc tính class.** Bạn viết module in sao kê cho một kho: mỗi mặt hàng có `ten`, `so_ton`, `don_gia`, và **quy tắc tính tồn kho tối thiểu khác nhau theo nhóm hàng**:
   - `kieu_thiet_bi` (mỏng): `so_ton < 3`;
   - `kieu_tu_chon`: `so_ton < 10`;
   - `kieu_dung_cu`: `so_ton < 2`.
   Yêu cầu:
   - dựng class cha `MatHang` với `@property` cho `so_ton` (không âm) và method `can_nhap()` trả về `True`/`False`;
   - ba class con chỉ khai **ngưỡng** của mình;
   - **ràng buộc thiết kế**: ngưỡng **không** được nằm trong `can_nhap()` của class con — tức `can_nhap()` chỉ có **một** định nghĩa, ở class cha;
   - in danh sách cảnh báo cho một list trộn nhiều loại bằng **một** comprehension;
   - thêm `kieu_thuc_an` ngưỡng 15 và chứng minh `can_nhap()` không đổi.
   - Ghi chú 3–5 câu: bạn giữ ngưỡng bằng **thuộc tính class** (ví dụ `nguong = 3`) hay bằng một method trả về số? Nếu dùng thuộc tính class, điều gì xảy ra khi ai đó viết `MatHang.nguong = 999`, và khi ai đó viết `hang.nguong = 999` trên **một object**? Hai cách viết đó khác nhau ra sao?

3. **Sửa ba lỗi trong một họ class.** 🔧 Đoạn dưới chứa **đúng ba** lỗi về OOP (chạy được tới lúc dựng object, rồi hỏng theo ba kiểu khác nhau). Hãy: liệt kê ba lỗi, mô tả **triệu chứng** từng lỗi khi chạy, rồi viết lại cho đúng.
   ```python
   class DonHang:
       trang_thai = ["cho_xac_nhan", "da_giao"]      # (A)
       lich_su = []                                   # (B)

       def __init__(self, ma, tien):
           self.ma = ma
           self.tien = tien

       def ghi(self, noi_dung):
           self.lich_su.append(noi_dung)

       def __str__(self):
           return f"{self.ma} - {self.tien}"

   class DonHangVIP(DonHang):
       def __init__(self, ma, tien, quan_ly):
           self.quan_ly = quan_ly                     # (C)

   class TaiKhoan:
       def __init__(self, chu, so_du):
           self.chu = chu
           self.so_du = so_du

       @property
       def so_du(self):
           return self.so_du                          # (D)

       @so_du.setter
       def so_du(self, gia_tri):
           if gia_tri < 0:
               raise ValueError(f"so_du khong am, nhan duoc {gia_tri}")
           self.so_du = gia_tri                       # (D)
   ```
   Gợi ý phạm vi: (A) **không** nhất thiết là lỗi — hãy quyết định và bảo vệ lập luận của bạn. Ba mục còn lại, mỗi mục là một lỗi thật, và triệu chứng của chúng rất khác nhau (`AttributeError`, dữ liệu bị chia sẻ, `RecursionError`).
   Kiểm chứng bắt buộc sau khi sửa:
   - tạo hai `DonHang`, ghi lịch sử vào cái thứ nhất, in lịch sử của cái thứ hai → phải **rỗng**;
   - tạo `DonHangVIP` rồi `print(vip)` → phải in đủ theo định dạng của cha;
   - tạo `TaiKhoan("An", 100)` và thử `tk.so_du = -1` → phải nhận `ValueError`, **không phải** `RecursionError`.
