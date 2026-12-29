# Bài 06 — Bài tập

> Track: Nâng cao (Advanced) · Bài 06
> Độ khó: Trung bình (Medium)

Ba bài dưới đây làm việc bằng **bằng chứng**: một bất biến, nhiều lần chạy, và một lời giải thích đúng cho mọi lịch trình chứ không cho lịch trình của máy bạn. Không bài nào yêu cầu bạn đoán số lần mất. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Cái đếm biết nói dối.** Viết `dem_an_toan(so_thread, so_vong)` chạy `so_thread` thread, mỗi thread tăng một bộ đếm chia sẻ `so_vong` lần, và **trả về bộ đếm**.
   - Bản 1: không khóa, vòng lặp **trơn** (`dem += 1`). Chạy với `(4, 200_000)` **năm lần**. Máy soạn bài: cả năm lần đều `800000`.
   - Bản 2: không khóa, nhưng mỗi vòng có `time.sleep(0)` **giữa lúc đọc và lúc ghi**. Máy soạn bài, sáu lần chạy: `20 081`, `20 000`, `20 086`, `20 098`, `20 072`, `20 002` — kỳ vọng `80 000`.
   - Bản 3: như bản 2 nhưng có `Lock`. Máy soạn bài, ba lần chạy: `80 000` cả ba lần.
   - Trả lời ba câu: (a) nếu bạn chỉ được trình bày **một** lần chạy cho đồng nghiệp, chọn lần nào và trình bày thế nào để kết luận còn đúng; (b) `time.sleep(0)` có phải là "gây ra bug" không — nó đang làm gì với bộ lập lịch; (c) điều gì trong ba bản là **bằng chứng**, và điều gì chỉ là **minh họa**?
   - Viết lại bài bằng **một bất biến** (một câu, dạng "sau khi mọi thread kết thúc, `dem` = …") rồi viết một test kiểm bất biến đó cho ba cấu hình `(2, 10_000)`, `(8, 10_000)`, `(4, 100_000)`. Test của bạn có kiểm điều gì **không** liên quan tới race không — và nếu không có, nó có còn giá trị không?

2. **Nhà kho và hai người lấy hàng.** Xây một hệ producer/consumer bằng `queue.Queue`:
   - 1 producer phát `n` phiếu việc, rồi phát tín hiệu "hết việc";
   - 2 worker lấy phiếu, "làm" bằng `time.sleep(0.01)`, và đặt kết quả vào **một queue kết quả** (không append vào list chung);
   - main chờ cho đến khi lấy đủ `n` kết quả, có timeout.
   - Máy soạn bài với `n = 3` và **một** sentinel cho **hai** worker: ba kết quả vẫn đủ, nhưng một worker chết bằng `queue.Empty` sau khi chờ tới timeout — và bug này **không** hiện ra ở stdout. Hãy dựng lại đúng tình huống đó, rồi sửa.
   - Trả lời: nếu thay sentinel bằng quy tắc "mỗi worker một sentinel", điều gì phải đúng giữa số phiếu và số sentinel? Viết thành một dòng.
   - Kiểm bằng **tập hợp**, không bằng dãy: vì sao `sorted(ket_qua) == sorted(kỳ_vọng)` là hợp lý ở đây, còn `ket_qua == kỳ_vọng` (không `sorted`) sẽ tạo ra một test đỏ mà code không sai?
   - Đổi dụng cụ: thay `Queue` bằng `deque` và cho hai worker cùng `popleft()`. Tài liệu nói thao tác thêm/bớt ở **hai đầu** của `deque` là thread-safe (mục 1.7), nên câu hỏi không còn là "có bị lấy trộm phiếu không". Trả lời **ba** ý: (a) hai worker có bao giờ nhận cùng một phiếu không, và dựa vào câu nào của tài liệu; (b) khi `deque` rỗng thì worker của bạn làm gì — nó **chờ** hay phải hỏi lại, và cái giá của việc hỏi lại là gì; (c) một đoạn code hai bước kiểu `x = d[0]` rồi `d.popleft()` thì khác gì `d.popleft()` đơn độc, và chỗ nào của bài này đã dạy cách chỉ mặt loại lỗi đó?
   - Câu phản biện: có được kết luận "dùng `deque` với nhiều thread là sai" không? Vì sao không — và giới hạn chính xác của tuyên bố "thread-safe" mà tài liệu đưa ra là gì (gợi ý: nó nói về **từng thao tác ở đầu**, không nói về cả đoạn code của bạn)?

3. **Khám spawn-an-toàn.** Cho module (nhiều lỗi, mô phỏng code có thật):
   ```text
   import multiprocessing as mp


   def tinh_x(i):
       return i * i


   BO = mp.Pool(3)                                    # (1) đối tượng pool ở cấp module
   KET_QUA = BO.map(tinh_x, range(9))                 # (2) chạy ở cấp module
   DINH_DANG = mp.Process(target=lambda: tinh_x(2))   # (3) target là lambda
   DINH_DANG.start()                                  # (4) spawn ở cấp module
   print(KET_QUA)                                     # (5) in ở cấp module
   ```
   *(Đoạn trên là **một khối để đọc, không phải để chạy**: đúng như Bài tập 3 yêu cầu phân tích, nó sẽ tự nhân bản tiến trình trên Windows.)*
   - **Đừng chạy bản gốc.** Hãy trả lời bằng lập luận từ mục 1.8: khi một tiến trình con import lại file này trên Windows, dòng nào trong (1)–(5) sẽ chạy lại, và hệ quả dây chuyền của từng dòng?
   - Viết lại thành module spawn-safe: không có đối tượng pool/process nào ở cấp module, không lambda, mọi việc được gọi từ một `main()` đặt sau `if __name__ == "__main__":`. Chạy và kiểm `exitcode` của process con (máy soạn bài: `0`).
   - Trả lời ba câu: (a) `mp.Pool` ở cấp module khác `mp.Pool` trong `main()` ở chỗ nào **đối với con**? (b) nếu bạn quên guard, vì sao trên Linux có thể bạn vẫn "chạy được" còn trên Windows thì không? (c) kiểm `exitcode` bắt được lớp lỗi nào mà `join()` không bắt được?
   - Mở rộng: đổi `tinh_x` thành một hàm **nằm trong một class** định nghĩa ở cấp module. Nó còn pickle được không — kiểm bằng cách chạy, rồi giải thích bằng một câu về "thuộc về module nào".
