# Bài 05 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 05
> Độ khó: Trung bình (Medium)

Ba bài dưới đây làm việc với **cả cây thư mục**: bạn tạo file, chạy lệnh, và đọc kết quả thật. Chạy lệnh từ thư mục được nêu rõ trong từng bài. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Chia một file thành ba module, output không được đổi.** Cho file `ung_dung.py`:
   ```python
   # ung_dung.py
   SACH = [
       {"ten": "Dế Mèn", "so_trang": 160, "da_doc": True},
       {"ten": "Nhp", "so_trang": 140, "da_doc": False},
       {"ten": "Long Kiem", "so_trang": 220, "da_doc": True},
       {"ten": "Ha Long", "so_trang": 96, "da_doc": False},
   ]


   def tong_trang(danh_sach):
       return sum(s["so_trang"] for s in danh_sach)


   def sach_da_doc(danh_sach):
       return [s["ten"] for s in danh_sach if s["da_doc"]]


   def sach_chua_doc(danh_sach):
       return [s["ten"] for s in danh_sach if not s["da_doc"]]


   def in_bao_cao(danh_sach):
       print("=== Bao cao doc sach ===")
       print("Tong so trang:", tong_trang(danh_sach))
       print("Da doc:", sach_da_doc(danh_sach))
       print("Chua doc:", sach_chua_doc(danh_sach))


   in_bao_cao(SACH)
   ```
   - Chạy `python ung_dung.py` và **chép lại đúng** output làm chuẩn.
   - Tách thành package `thu_vien/` gồm `du_lieu.py` (chỉ chứa `SACH`), `tinh.py` (ba hàm tính, **không** `print`), `hien_thi.py` (chứa `in_bao_cao`), `chay.py` (entry point), và `__init__.py`.
   - Entry point phải giữ được output **giống hệt** bản gốc, chạy bằng `python -m thu_vien.chay` từ thư mục cha của `thu_vien/`.
   - Ghi chú 3–4 câu: hàm nào buộc `hien_thi.py` phải import `tinh.py` (chứ không phải ngược lại)? Nếu ai đó viết `import thu_vien.hien_thi` thì những file nào được chạy, theo thứ tự nào? Vì sao `tinh.py` không được phép `print`?

2. **Mặt tiền của package.** Tiếp tục với `thu_vien/` ở bài trên. Mục tiêu: người dùng bên ngoài chỉ cần viết
   ```python
   from thu_vien import sach_chua_doc, tong_trang
   ```
   mà không phải biết hàm nằm trong file nào.
   - Viết gì vào `thu_vien/__init__.py` để dòng import trên chạy được? Giải thích dòng đó **chạy** khi nào và ai chạy nó.
   - Phép thử về module con: trong một file khác chỉ viết `import thu_vien`, rồi gọi `thu_vien.tinh.tong_trang([{"so_trang": 1}])`. Chạy được không, dù bạn **không** dòng `import thu_vien.tinh` nào? Vì sao?
   - Phép thử thứ hai, tách riêng để so: thay dòng trên bằng `from thu_vien import sach_chua_doc` rồi gọi y như trên. Lần này tên `thu_vien` còn tồn tại trong phạm vi file không? Chạy và đọc kỹ **tên lỗi** để chắc chắn bạn đang trả lời đúng câu hỏi (đừng nhầm hai lỗi khác nhau).
   - Thêm một tình huống gây hại: nếu `tinh.py` viết `from thu_vien import sach_chua_doc`, chuyện gì xảy ra khi ai đó `import thu_vien.tinh` trước tiên? Chạy thử, đọc lỗi, và nêu **một câu** nguyên nhân.
   - Ghi chú: mặt tiền (`__init__.py` gom export) giúp người dùng dễ dàng ở điểm nào, và làm khó ở điểm nào?

3. **Thứ tự nạp module.** Cho package `nhap_kho/` (bạn tạo để chạy, không chỉ đọc):
   ```python
   # nhap_kho/__init__.py
   print("nap goi nhap_kho")
   ```
   ```python
   # nhap_kho/gia.py
   print("nap gia")


   def tinh(thu, don_gia):
       return thu * don_gia
   ```
   ```python
   # nhap_kho/kho.py
   print("nap kho")

   from nhap_kho.gia import tinh


   def nhap(so_luong, don_gia):
       return tinh(so_luong, don_gia)
   ```
   ```python
   # nhap_kho/chay.py
   print("nap chay")

   from nhap_kho.kho import nhap

   if __name__ == "__main__":
       print("thanh tien:", nhap(3, 10000))
   ```
   - Không chạy: viết ra **đúng thứ tự** các dòng `nap ...` khi chạy `python -m nhap_kho.chay` (đứng ở thư mục cha của `nhap_kho/`). Giải thích từng chỗ bạn đoán bằng một dòng.
   - Chạy để kiểm tra. Kết quả có khác dự đoán không — chỗ nào khác thì sửa lại lời giải thích, đừng sửa đáp án.
   - Thêm dòng `import nhap_kho.kho` vào **đầu** `chay.py` (trước `print("nap chay")`), chạy lại và giải thích vì sao thứ tự đổi.
   - Ghi chú: các dòng `print` ở mức ngoài cùng của module này vi phạm nguyên tắc nào của bài, và nên chuyển chúng đi đâu?
