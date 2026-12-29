# Bài 08 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 08
> Độ khó: Trung bình (Medium)

Ba bài ghép closure với decorator thật sự: đếm, ghi nhớ, thử lại. Không bài nào được dùng biến toàn cục. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Sổ đếm riêng cho từng hàm.** Viết `dem_goi()` trả về một decorator; decorator đó bọc hàm và ghi số lần gọi vào một dict, hàm bọc phải cho người dùng đọc được dict đó qua `ham.thong_ke`.
   - Bọc **hai** hàm khác nhau bằng **hai thể hiện** decorator, gọi lộn xộn, và in `ten_a.thong_ke`, `ten_b.thong_ke`.
   - Kiểm chứng bằng một thí nghiệm: nếu bạn tạo decorator **một lần** (`dung_chung = dem_goi()`) rồi bọc cả hai hàm bằng `dung_chung`, hai dict có phải một không? In `is` để trả lời, và đối chiếu kết quả với [Lỗi thường gặp](../3-loi-thuong-gap.md) số 9.
   - Trả lời 3 câu: state sống ở tầng nào trong ba tầng của `dem_goi`; vì sao `f.__name__` là khóa hợp lý hơn `bx.__name__`; và nếu hai hàm trùng tên trong cùng một sổ thì chuyện gì xảy ra (thử bằng cách tự đặt tên trùng)?

2. **Ghi nhớ kết quả, và cái giá.** Viết `ghi_nho(f)` dùng một dict trong closure, key là **tuple các tham số**.
   - Bọc một hàm "chậm" (thân hàm chạy một vòng `for` dài và in ra khi thật sự tính), gọi trùng tham số ba lần, và **chứng minh bằng dòng in** rằng chỉ một lần tính.
   - Cho hàm nhận một tham số là **list** và gọi thử: chạy hay lỗi? Đọc kỹ tên lỗi và giải thích vì sao nó xảy ra ngay ở chỗ bạn tưởng chỉ là "tra dict".
   - Trả lời 3 câu: vì sao key phải là tuple thay vì list; điều gì xảy ra bộ nhớ khi bạn gọi với 100.000 tham số khác nhau; và cho một tình huống mà **đừng** memo (gợi ý: nghĩ tới hàm đọc file hoặc gọi dịch vụ).

3. **Thử lại, nhưng không được nuốt.** Viết `thu_lai(so_lan, lop_loi)` — decorator có tham số, bọc hàm để thử lại tối đa `so_lan` lần khi gặp `lop_loi`; mọi lần thất bại phải được ghi vào `ham.nhat_ky` (list trong closure), và nếu hết lượt thì **ném lại** lỗi cuối cùng.
   Kiểm chứng bằng hai hàm giả lập (mỗi hàm dùng closure + `nonlocal` để đếm số lần bị gọi):
   - hàm **luôn hỏng**: gọi `thu_lai(3, LoiTamThoi)` → chạy xong phải raise, và `nhat_ky` có 3 mục;
   - hàm **hỏng 2 lần rồi được**: phải trả kết quả ở lần 3, và `nhat_ky` có 2 mục.
   - Trả lời 3 câu: vì sao không được `return None` khi hết lượt; `nhat_ky` của hai hàm cùng bọc bởi **một** thể hiện decorator thì sao (bài 1 đã trả lời câu này); và nếu hàm gốc ném một lỗi **khác** `lop_loi` thì decorator của bạn nên làm gì — hãy chạy thử để biết nó đang làm gì.
