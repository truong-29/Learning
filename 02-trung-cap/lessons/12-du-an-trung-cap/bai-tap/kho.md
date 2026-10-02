# Bài 12 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 12
> Độ khó: Khó (Hard)

Ba bài là ba việc thật của người giữ một dự án nhỏ: **mổ một ca lỗi** không có stack trace, **thêm một cửa vào** mới mà không đụng nghiệp vụ, và **nuốt dữ liệu từ nguồn ngoài**. Đề bài chỉ đưa triệu chứng hoặc hợp đồng; nguyên nhân và thiết kế là của bạn. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Ba triệu chứng, một dự án.** Đồng nghiệp dùng một bản `bao_tri` mà "ai đó đã sửa nhanh cho chạy được". Tạo bản sao dự án trong thư mục trống, giữ nguyên `bao_tri/luu.py`, `bao_tri/lenh.py` và `bao_tri/__init__.py` như `2-vi-du-tong-hop.md`, rồi thay hai hàm trong `bao_tri/nhan.py` và nội dung `bao_tri/__main__.py` bằng các đoạn dưới đây:
   ```python
   # bao_tri/nhan.py — thay hàm qua_han; giữ các hàm khác như bản gốc
   def qua_han(danh_sach, hom_nay):
       hom_may = date.today()                     # tham số hom_nay không được dùng
       return [p for p in danh_sach if con_lai(p, hom_may) < 0 and p["trang_thai"] != "xong"]
   ```
   ```python
   # bao_tri/nhan.py — thay phần thân hàm them; mã mới lấy theo số phần tử
   def them(danh_sach, thiet_bi, ky, so_ngay, hom_nay, ghi_chu="", ma_moi=None):
       so = len(danh_sach) + 1
       ...                                        # phần còn lại giống bản gốc
   ```
   ```python
   # bao_tri/__main__.py (bản đang chạy)
   from bao_tri.lenh import thuc_thi


   def main(tu_dai=None):
       try:                                       # "cho khỏi crash"
           ma, van = thuc_thi(tu_dai)
           if van:
               print(van)
           if ma:
               raise SystemExit(ma)
       except BaseException:
           pass


   main()
   ```
   Dùng file `deadline.json` sau cho X1–X2 và chạy các lệnh từ thư mục gốc của bản sao:
   ```json
   [{"ma":"BT-001","thiet_bi":"May han A","ky":"An","han":"2026-10-04","trang_thai":"mo","ghi_chu":""}]
   ```
   Lưu đúng nội dung đó vào `deadline.json`, rồi chạy:
   ```bash
   python -m bao_tri --tap-tin deadline.json --hom-nay 2025-01-01 sap-han
   python -m bao_tri --tap-tin deadline.json --hom-nay 2027-01-01 sap-han
   ```
   Ba triệu chứng dưới đây đã **đo thật** trên bản đó; nhiệm vụ của bạn là tìm dòng chịu trách nhiệm và giải thích cơ chế — không phải chép lại kết quả:
   - **(X1)** Chạy `sap-han` với `--hom-nay 2025-01-01` rồi `--hom-nay 2027-01-01` trên cùng `deadline.json`. Cả hai dòng tổng kết in **cùng một số** phiếu quá hạn, dù dòng chữ trong output ghi hai ngày tham chiếu khác nhau. Con số phụ thuộc ngày trên máy chạy bài; quan sát cần giải thích là hai kết quả không đổi theo `--hom-nay`.
   - **(X2)** Chạy hai lệnh dưới đây: lệnh đầu in `không có phiếu duy nhất nào mang mã 'BT-999'` nhưng **exit code 0**; lệnh thứ hai cũng **exit code 0** (argparse vẫn có thể ghi thông báo lỗi ra stderr).
     ```bash
     python -m bao_tri --tap-tin deadline.json --hom-nay 2026-10-02 lam-xong BT-999
     python -m bao_tri --tap-tin deadline.json --hom-nay 2026-10-02 khong-co-lenh
     ```
   - **(X3)** Tạo `phieu.json` ban đầu là `[]`, rồi chạy các lệnh sau. Sau hai lệnh đầu, xóa bản ghi `BT-001` khỏi `phieu.json` trước khi chạy lệnh thứ ba. Hệ thống báo `Đã thêm BT-002`, và file giờ có **hai phiếu trùng mã** `BT-002`.
     ```bash
     python -m bao_tri --tap-tin phieu.json --hom-nay 2026-10-02 them "May A" --ky An
     python -m bao_tri --tap-tin phieu.json --hom-nay 2026-10-02 them "May B" --ky Binh
     python -m bao_tri --tap-tin phieu.json --hom-nay 2026-10-02 them "May C" --ky Chi
     ```
   - Với mỗi triệu chứng: chỉ ra **một dòng** trong ba đoạn trên là nguyên nhân, nói cơ chế bằng một câu, rồi **dựng lại** bằng đúng lệnh/test bạn dùng (đó là phần được chấm). Với (X1), viết một test so sánh kết quả của cùng một phiếu khi truyền hai ngày `hom_nay` nằm hai phía của hạn; chạy cùng test trên bản gốc và bản đang chạy, sao cho bản gốc phân biệt hai mốc còn bản đang chạy không phân biệt được.
   - Trả lời ba câu: (a) lỗi nào thay đổi **hành vi**, lỗi nào thay đổi **hợp đồng** với người gọi? (b) Ở (X2), `except Exception` (bỏ chữ `Base`) có còn tai họa đó không — chạy thử mà trả lời; (c) Ở (X1), tại sao nhìn output vẫn thấy ngày bạn truyền vào là **bẫy** nguy hiểm hơn là để output in ngày của máy?
   - **Không sửa ba file trên trong bài này.** Bài này chỉ đòi hai thứ: kết luận đúng nguyên nhân, và một test tái hiện nó. Cách sửa từng cái nằm ở Lỗi thường gặp số 4, 5, 6; và Medium 2 cho bạn đất sửa tận nơi chỗ mã trùng.
2. **Cửa vào thứ hai.** Thêm chế độ xuất **dạng máy đọc được**, để `bao_tri` dùng trong script khác:
   ```bash
   python -m bao_tri --tap-tin p.json --hom-nay 2026-10-01 liet-ke --xuat json
   ```
   - `--xuat json` in **một list JSON** ra stdout (không pha lẫn chữ "đã thêm", không in bảng căn cột). `--xuat text` (mặc định) giữ nguyên output cũ, và **12 test cũ phải vẫn xanh**.
   - Thêm chế độ thứ hai: một hàm `chay_vong(bo_lenh)` nhận một **list các dòng lệnh** (mỗi dòng là một list tham số, giống format `thuc_thi` đang dùng) và trả về list kết quả — đây là " REPL có test được". Cấm dùng `input()` trong hàm này; `main()` sẽ là chỗ duy nhất đọc `input()` khi cần tương tác thật.
   - Viết test cho `chay_vong` với ba dòng: `them`, `liet-ke`, `lam-xong` **trên cùng một `tmp_path`**, và chứng minh kết quả của dòng ba phụ thuộc dòng nhất bằng cách đảo thứ tự — hai output phải khác nhau, và đó là lý do bạn assert theo **cặp** `(ma, van_ban)` chứ không assert theo "file phải có đúng một phiếu".
   - Trả lời: (a) những gì `--xuat json` bỏ đi (bảng căn cột, dấu `—`, chữ in hoa cảnh báo) là thứ cho **ai**, và vì sao nó không được nằm trong `nhan.py`? (b) Nếu một ngày `lam-xong` cần thêm trường `thoi_gian`, bạn phải sửa bao nhiêu file — liệt kê, và chỉ ra chỗ nào là **giá thật** của việc chia tầng.
3. **Nuốt dữ liệu từ nguồn ngoài.** Nhận được file `nhap.json` từ một bảng tính khác export ra, với các dòng như:
   ```python
   DONG_NGOAI = [
       {"ma": "BT-001", "thiet_bi": "  Máy hàn A ", "ky": "An", "han": "01/10/2026",
        "ghi_chu": "thay cầu chì", "trang_thai": "Mo"},
       {"ma": "BT-001", "thiet_bi": "Bơm nước B", "ky": "Binh", "han": "2026-10-05",
        "ghi_chu": "đo áp", "trang_thai": "mo"},
       {"thiet_bi": "Quạt trần", "ky": "Chi", "han": "2026-13-05",
        "ghi_chu": "", "trang_thai": "dang lam"},
       {"ma": "BT-004", "thiet_bi": "Máy hàn A", "ky": "An", "han": "2026-10-30",
        "ghi_chu": "kẹt công tắc", "trang_thai": "xong"},
   ]
   ```
   - Viết `chuan_hoa(dong)` trả `(ok, phieu_hoac_ly_do)`. Phải tự tay xử lý **sáu** loại hỏng có trong dữ liệu trên: khoảng trắng thừa, mã trùng, thiếu khóa, ngày sai định dạng, ngày **sai giá trị**, trạng thái sai hoa/sai từ điển (`"Mo"`, `"dang lam"`).
   - Với mỗi loại hỏng, chọn một hành vi: **sửa được thì sửa** (strip, `"Mo" → "mo"`, `"dang lam" → "dang_lam"`), **không sửa được thì từ chối** kèm lý do nói rõ **dòng nào, khóa nào, giá trị gốc là gì**. Ghi bảng quyết định của bạn thành docstring — đó là hợp đồng, không phải chú thích.
   - Viết `nhap(danh_sach_hien_tai, dong_ngoai)` để nhập hàng loạt: trả về `(danh_sach_mới, danh_sach_lich_su_nhap)` và **không** làm hỏng dữ liệu đang có nếu một dòng bị từ chối (người dùng phải chọn: nhập phần tốt rồi báo phần hỏng, hay từ chối cả lô — chọn một và bảo vệ bằng test).
   - `chuan_hoa` phải **idempotent**: `chuan_hoa(chuan_hoa(x))` cho cùng kết quả với `chuan_hoa(x)` với mọi dòng ở trên. Chứng minh bằng một `parametrize` đủ bảy trường hợp (bốn dòng trên, cộng ít nhất ba dòng bạn tự nghĩ ra để làm khó mình).
   - Thêm lệnh CLI `nhap <file>` dùng hai hàm trên, với exit code: `0` khi cả lô vào, `1` khi có dòng bị từ chối (in từng dòng bị từ chối), `2` khi file không tồn tại (thử thật và chép output).
   - Trả lời: vì sao "ngày `2026-13-05`" **qua được** nhiều lớp kiểm tra hình dạng rồi mới chết ở tầng `date` (Bài 09 §1.4, Bài 10 §3-loi 2)? Trong dự án của bạn, ai là nơi **duy nhất** nên biết ngày nào tồn tại?
