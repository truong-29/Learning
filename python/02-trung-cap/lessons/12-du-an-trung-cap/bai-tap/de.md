# Bài 12 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 12
> Độ khó: Dễ (Easy)

Năm bài dưới đây **không viết tính năng mới** (except bài 5): chúng dựng lại dự án của `2-vi-du-tong-hop.md` và dạy bạn **đọc bằng chứng** — output, file trên đĩa, exit code. Làm xong năm bài này là bạn có nền để làm bài Trung bình/Khó. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Dựng lại, rồi chạy lại.** Tạo cây thư mục như trong `2-vi-du-tong-hop.md` với năm file (kể cả `__init__.py` rỗng). Sau đó:
   - Chạy ba lệnh `them` đầu tiên của transcript và chép output. Mở `phieu.json` **ngay lúc này** và trả lời: phiếu nào có khóa `ngay_xong`, phiếu nào chưa? (Câu hỏi này chỉ có đáp án khi bạn mở file — đừng đoán.)
   - Chạy tiếp lệnh `lam-xong BT-001` trong transcript, rồi mở lại `phieu.json` và so với lần đọc trước: khóa `ngay_xong` bây giờ xuất hiện ở phiếu nào, vì sao **hai phiếu còn lại vẫn không có khóa đó** chứ không phải có mà rỗng? Lệnh `lam-xong BT-999` có làm file đổi không?
   - Chạy `python -m pytest` và chép `collected …` cùng dòng cuối.
   - Trả lời: nếu `python -m bao_tri …` báo `No module named 'bao_tri'`, bạn đã chạy **sai lệnh** hay **sai thư mục**? Kiểm chứng bằng cách in `pwd`/đường dẫn hiện tại và so với vị trí thư mục `bao_tri/`.
2. **Ai gọi ai.** Trong dự án đã dựng:
   - Tìm (bằng mắt hoặc bằng `grep`/`Select-String`) và liệt kê số dòng chứa `print(`, `open(`, `today()` trong **từng** file `nhan.py`, `luu.py`, `lenh.py`. Ghi lại thành bảng ba dòng.
   - Chạy `python -m bao_tri --tap-tin phieu.json --hom-nay 2026-10-01 liet-ke` và trả lời: dữ liệu in ra đi qua những hàm nào, theo thứ tự nào? Viết tên hàm, không viết giải thích dài.
   - Trả lời: `luu.py` có đúng **hai** chỗ dùng `open(` — đó là những chỗ nào, và vì sao không cần chỗ thứ ba? Nếu bạn thêm một dòng `print("đã ghi")` vào `ghi()`, `python -m pytest` có nói gì không? Chạy để trả lời bằng bằng chứng, đừng trả lời bằng lý thuyết.
3. **Ba exit code, hai luồng.** Chạy năm lệnh và với mỗi lệnh chép **mã thoát** và **luồng** (stdout hay stderr) của thông báo:
   ```bash
   python -m bao_tri --tap-tin p.json --hom-nay 2026-10-01 them A --ky An
   python -m bao_tri --tap-tin p.json --hom-nay 2026-10-01 lam-xong BT-999
   python -m bao_tri --tap-tin p.json --hom-nay 01/10/2026 liet-ke
   python -m bao_tri --tap-tin p.json them A
   python -m bao_tri --tap-tin p.json khong-co-lenh-nay
   ```
   - Kiểm chứng luồng bằng một trong hai cách: `… 2>NUL` (Windows) hoặc `… 2>/dev/null`.
   - Trả lời: ai đặt ra mã `2` ở hai lệnh cuối, và ai đặt ra mã `1` ở hai lệnh giữa? Dựa vào đâu bạn biết, không dựa vào đáp án?
4. **`--hom-nay` tồn tại vì lý do gì.** Trên **cùng một** `p.json` (đã có vài phiếu, hạn rải rác trong tháng 10/2026):
   - Chạy `sap-han` với `--hom-nay 2026-10-05`, rồi `2026-10-15`, rồi **bỏ** `--hom-nay`. Chép dòng cuối của ba output.
   - Mở `p.json` và xác nhận: không gì thay đổi giữa ba lần chạy.
   - Trả lời: dòng cuối ở lần ba đến từ đâu (`today()` của ai?), và vì sao test suite **không** dùng lần ba làm kết quả mong đợi?
5. **Một trường mới, ba tầng.** Thêm `--don-vi` cho lệnh `them` (mặc định `"chiec"`), để nó đi tới tận dòng hiển thị của `liet-ke`:
   - Sửa theo đúng thứ tự: nhân → lưu (nếu cần) → lệnh → test. Ghi lại **số dòng bạn sửa ở mỗi file**, và giải thích vì sao `luu.py` có thể **không** phải sửa gì.
   - Thêm một test cho `them` và một test cho CLI, chạy suite, chép `collected`.
   - Trả lời: nếu bạn bỏ mặc định `"chiec"` (không có default), chuyện gì xảy ra với **file dữ liệu đã có từ trước** khi `doc` đọc lại — và test nào của bạn bắt được điều đó?
