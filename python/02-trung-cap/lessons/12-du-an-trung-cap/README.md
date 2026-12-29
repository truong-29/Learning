# Bài 12 — Dự án Trung cấp

> Track: Trung cấp (Intermediate) · Bài 12

## 🎯 Mục tiêu bài học
- Dựng một CLI hoàn chỉnh `bao_tri` (theo dõi lệnh bảo trì thiết bị): nhiều file, nhiều lệnh con, dữ liệu ghi ra JSON, và có test chạy xanh.
- Tách được **ba tầng** — nhân (logic thuần) / lưu trữ (đọc ghi file) / lệnh (CLI) — và nói được vì sao nhân không được `print`, không đọc file, không nhìn đồng hồ.
- Dùng `argparse` subcommand: `--tap-tin`/`--hom-nay` đặt ở đâu, tên dài (`--so-ngay`) thành thuộc tính nào, và khi nào argparse tự thoát với mã 2.
- Định nghĩa **exit code** cho chương trình của mình: 0 = xong, 1 = nghiệp vụ không cho phép, 2 = dùng sai lệnh.
- Test cả hai tầng mà không cần `subprocess`: test nhân trực tiếp, test CLI qua hàm `thuc_thi(danh_sach_tham_so)` trả `(ma, van_ban)`.
- Kết thúc bằng một danh sách "thế nào là xong" và tự kiểm tra dự án của mình theo danh sách đó.

## 🧩 Điều kiện cần
| Đã học ở | Dùng để |
|---|---|
| Bài 05 (Track 02) | package, `__init__.py`, `python -m`, `if __name__ == "__main__":` |
| Bài 06 (Track 02) | `json` + `encoding="utf-8"` cho file dữ liệu |
| Bài 09 (Track 02) | `date`/`timedelta`, `Counter`/`defaultdict`, `groupby`/`pairwise` |
| Bài 10 (Track 02) | `re` cho lệnh tìm kiếm, và `re.escape`/`re.error` khi mẫu đến từ người dùng |
| Bài 11 (Track 02) | pytest: fixture, `tmp_path`, `parametrize`, `breakpoint()`/`--pdb`, đọc exit code — `pytest.raises(SystemExit)` thì **bài này** dạy ở mục 1.8 |
| Bài 03 (Track 02) | tách "thiếu file" khỏi "nội dung hỏng"; `raise ... from`; lớp lỗi của riêng bạn |
| Bài 01–02 (Track 02) | comprehension và hàm bậc cao để viết nhân gọn |
| Bài 04 (Track 02) | `__eq__`/`is` khi so bản ghi; vì sao ở đây ta vẫn dùng dict thường |

## 📚 Mục lục bài học
1. [Kiến thức cơ bản](1-ly-thuyet.md)
2. [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md)
3. [Lỗi thường gặp](3-loi-thuong-gap.md)
4. Bài tập theo cấp độ:
   - [Dễ (Easy)](bai-tap/de.md) — 5 bài
   - [Trung bình (Medium)](bai-tap/trung-binh.md) — 3 bài
   - [Khó (Hard)](bai-tap/kho.md) — 3 bài
5. [Gợi ý hướng dẫn](goi-y/huong-dan.md)

## ✅ Thế nào là hoàn thành
- Chạy được toàn bộ transcript trong `2-vi-du-tong-hop.md` trên máy của bạn, và giải thích được **một** chỗ output khác đi (thời gian, đường dẫn, hay encoding) bằng bằng chứng chứ không bằng đoán.
- Chạy `python -m pytest` trên suite của dự án: tất cả xanh, và bạn chỉ ra được test nào kiểm **nhân**, test nào kiểm **CLI**.
- Thêm được một lệnh mới (`dang-lam`) mà **không** sửa hàm nào trong `nhan.py`, và có test cho lệnh đó.
- Trả lời được: nếu bỏ `--hom-nay`, dự án vẫn chạy — vậy tại sao nó tồn tại?

## 🪄 Vì sao bài này xuất hiện lúc này
Đây là bài cuối của Track 02, và là bài đầu tiên mà **không có khái niệm mới để học** — chỉ có thứ để **dựng**. Mười một bài trước cho bạn từng mảnh riêng lẻ: dữ liệu có cấu trúc (06), dòng lười (07), hàm sinh hàm (08), công cụ chuẩn (09), mẫu chuỗi (10), test và debugger (11). Người dùng không trả tiền cho từng mảnh; họ trả tiền cho một chương trình chạy được, có test, và không hỏng vì một dòng dữ liệu xấu. Bài này mô phỏng đúng việc đó: một đặc tả nhỏ, ba tầng code, sáu lệnh, và một suite xanh.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/05-10-2026/bai12/`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` sau khi tự làm bài tập. **Track 02 chỉ kết thúc khi bạn làm xong bài này**, không phải khi file đã có.
- Bài trước: [Bài 11 — Testing & Debugging](../11-testing-va-debugging/README.md)
- Tiếp theo (lộ trình): [Track 03 — Nâng cao](../../../03-nang-cao/README.md) — *(chỉ khi coordinator xác nhận đã xong Track 02)*
- Quay lại lộ trình: [Track 02 — Trung cấp](../../README.md)
