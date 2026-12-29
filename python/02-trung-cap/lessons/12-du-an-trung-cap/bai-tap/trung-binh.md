# Bài 12 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 12
> Độ khó: Trung bình (Medium)

Ba bài dưới đây **mở rộng dự án** của `2-vi-du-tong-hop.md`. Mỗi bài phải giữ suite hiện tại (12 test) xanh ở mọi mốc, và thêm test cho cái bạn vừa làm — nếu suite đỏ mà bạn không biết vì sao, hãy dùng `breakpoint()`/`python -m pytest --pdb` như Bài 11. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Lệnh `dang-lam`.** Cho phép chuyển một phiếu từ `mo` sang `dang_lam`:
   ```bash
   python -m bao_tri --tap-tin p.json --hom-nay 2026-10-01 dang-lam BT-001
   ```
   - Viết hàm nhân `dang_lam(danh_sach, ma, hom_nay)` trả `(đã_đổi, danh_sach_mới)` — cùng khuôn với `lam_xong`.
   - CLI: thêm subparser, in thông báo, và **ba** exit code đúng chỗ: `0` khi đổi, `1` khi mã lạ, `2` khi thiếu đối số (thử `dang-lam` không kèm mã và ghi lại thông báo argparse).
   - Thêm **ba** test: nhân (đổi trạng thái + không sửa list cũ), CLI round-trip (`them` → `dang-lam` → `liet-ke --trang-thai dang_lam`), và mã lạ → `ma == 1`.
   - Trả lời: vì sao không cần sửa `luu.py`? Nếu `thuc_thi` của bạn phải sửa **nhiều** chỗ chỉ để thêm một trạng thái, điều đó nói gì về chỗ bạn đặt danh sách trạng thái hợp lệ (`choices=` của argparse nằm ở đâu, nhân có biết không)?
2. **Xóa có kiểm soát, và sửa bug mã trùng.**
   - Thêm lệnh `xoa <ma>`: phải **từ chối** khi thiếu cờ xác nhận (thí dụ `--xac-nhan`) với thông báo `exit = 1` nói rõ cách làm đúng; phải xóa được khi có cờ; và mã lạ thì báo `exit = 1` kèm mã.
   - Trong lúc làm, sửa `them` để **không bao giờ** sinh trùng mã nữa (xem Lỗi thường gặp số 4 — `len(danh_sach) + 1` hỏng khi có phiếu bị xóa).
   - Thêm test chứng minh đã sửa: `them, them, xoa, them` → không có hai phiếu trùng mã; chạy test đó **trước** khi sửa và chép kết quả fail.
   - Test CLI phải dùng `tmp_path`, không đụng `bao_tri_du_lieu.json` (Lỗi thường gặp số 7).
   - Trả lời: `xoa` có nên xóa luôn lịch sử (`ngay_xong`) hay giữ lại trong một file "thùng rác"? Nêu hai hậu quả, một cho người dùng, một cho test.
3. **Hai định dạng file, một nhân.** Thêm cờ `--dinh-dang json|csv` cho **riêng** lệnh `liet-ke` (các lệnh khác cứ in như cũ), và cho phép đọc file CSV (Bài 06):
   - CSV dùng cùng bộ key làm header: `ma,thiet_bi,ky,han,ghi_chu,trang_thai`. Ghi bằng `csv.DictWriter`, đọc bằng `csv.DictReader`, đúng bộ đôi `encoding="utf-8"` + `newline=""`.
   - Toàn bộ thay đổi nằm ở `luu.py` (thêm `doc_csv`/`ghi_csv`) và `lenh.py` (chọn hàm theo cờ). **Nhân không đổi một dòng** — chứng minh bằng cách chạy suite cũ và chỉ ra `collected` vẫn là bao nhiêu.
   - Có một chỗ buộc bạn phải quyết định: phiếu đã xong có khóa `ngay_xong`, nhưng header CSV cố định không có cột đó. ba lựa chọn (thêm cột, bỏ dữ liệu, hay từ chối ghi CSV) — chọn một, ghi thành docstring, và viết test chốt lựa chọn đó.
   - Trả lời: khi nào thì `luu.doc` nên trả về list **dict đã chuẩn hóa** (mọi phiếu đủ key, key thừa bị bỏ), và việc đó nên đặt ở tầng nào?
