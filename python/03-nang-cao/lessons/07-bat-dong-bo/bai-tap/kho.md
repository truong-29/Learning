# Bài 07 — Bài tập

> Track: Nâng cao (Advanced) · Bài 07
> Độ khó: Khó (Hard)

Ba bài chấm **hợp đồng và vòng đời**, không chấm số dòng code: bạn phải nói được điều gì được bảo đảm, điều gì chỉ là quan sát trên máy soạn bài, và cái gì xảy ra với *những việc còn sống* khi chương trình của bạn kết thúc. Không bài nào bắt đoán thứ tự in; chỗ không xác định thì **đo và ghi lại**. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Bốn ô lỗi.** Lập bảng cho **cùng một tình huống** — hai việc chạy song song, một việc raise `ValueError("loi A")` sau `0.05 s`, việc kia chờ `0.4 s` rồi ghi nhãn vào `log` — dưới bốn cấu hình:

   | Cấu hình | Exception tới tay bạn | `log` ngay sau | `log` sau khi chờ thêm 0,5 s |
   |---|---|---|---|
   | (a) `gather(...)` mặc định | ? | ? | ? |
   | (b) `gather(..., return_exceptions=True)` | ? | ? | ? |
   | (c) `TaskGroup`, một task lỗi | ? | ? | ? |
   | (d) `TaskGroup`, **hai** task lỗi | ? | ? | ? |

   - Viết bảng theo **lập luận** trước, rồi chạy để kiểm. Máy soạn bài: (a) `ValueError: loi A`, `[]`, `['B']` — xem Lỗi thường gặp số 9; (b) không exception nào, list kết quả lẫn lộn lỗi và kết quả, máy soạn bài in `['ValueError', 'ok']`, `['B']` vẫn ghi đủ; (c) `ExceptionGroup`, `[]`, `[]` (B đã bị hủy); (d) `ExceptionGroup` chứa **hai** lỗi.
   - Kiểm ba khẳng định bằng code, không bằng trí nhớ: `len(eg.exceptions)` của (c), `sorted(str(x) for x in eg.exceptions)` của (d), và `isinstance(eg, Exception)`.
   - Câu phân tích: ở (a), vì sao nói "task còn lại **không** bị hủy" là đúng hơn "task còn chạy **nhanh hơn**"? Dựa trên dòng kết quả nào?
   - Câu thiết kế: bạn cần **đồng thời** "kết quả theo thứ tự input" và "không bỏ lại việc nào đang sống khi hàm thoát". Bảng trên có ô nào làm được cả hai không? Nếu không, bạn phải thêm **cái gì** (chưa cần code — bài 3 sẽ bắt bạn code nó)?
   - Code review: một đồng nghiệp viết
     ```text
     ket_qua = await asyncio.gather(*tasks, return_exceptions=True)
     ```
     rồi kết luận "mọi task đã dừng trước khi hàm của tôi return". Chỉ ra **một** mệnh đề trong kết luận đó chưa được dòng code bảo đảm, và đề xuất một câu kiểm (bằng `done()`/đếm, không bằng sleep) chứng minh hoặc bác bỏ nó.

2. **Vòng đời của một lời hủy.** Năm tình huống, mỗi tình huống một task; với mỗi tình huống ghi **ba** số liệu: giá trị `cancel()` trả về, `cancelled()`/`done()` **ngay sau** `cancel()`, và kết cục khi `await` task.
   - (i) task đang `await asyncio.sleep(3)`.
   - (ii) coroutine gọi `time.sleep(0.2)` rồi return `"xong thuan"`; bạn `await asyncio.sleep(0.05)` ở main trước khi cancel.
   - (iii) coroutine có vòng `while` chạy `0.2 s` **không có `await`**; cancel **ngay sau** `create_task`, chưa cho nó nhịp nào.
   - (iv) như (iii) nhưng main `await asyncio.sleep(0.3)` trước khi cancel.
   - (v) coroutine `except asyncio.CancelledError: return "tu choi"` — tức từ chối lời hủy.
   - Máy soạn bài (bốn cột: `cancel()` / `cancelled(),done()` ngay sau / kết cục await):
     (i) `True` / `False False` / `CancelledError`, rồi `True True`;
     (ii) `False` / `done: True` / kết quả `"xong thuan"`, `cancelled: False`;
     (iii) `True` / `done: False` / `CancelledError`, `cancelled: True`;
     (iv) `False` / `done: True` / kết quả `"khong nhuong"`;
     (v) `True` / — / kết quả `"tu choi"`, `cancelled: False`.
   - Trả lời: giá trị boolean của `cancel()` thực sự trả lời câu hỏi nào — "việc đã chết chưa" hay "yêu cầu này còn hiệu lực không"? Chọn một và bảo vệ bằng **hai** tình huống trong bảng.
   - Trả lời: vì sao (ii) và (iv) cho `cancel() == False` mà **không** có nghĩa "hủy thất bại"? Hai tình huống này khác nhau ở điểm nào trong lifecycle?
   - Tình huống (v) là hợp pháp theo tài liệu (coroutine *"can deny the request by suppressing the exception"*). Vậy vì sao tài liệu vẫn nói *"In almost all situations the exception must be re-raised"*? Trả lời bằng một câu về **ai** đang dựa vào `CancelledError` để dọn đường thoát.
   - Viết thêm tình huống (vi): `except asyncio.CancelledError:` append `"bat lai"` rồi `raise`, kèm `finally:` append `"finally"`. Máy soạn bài: `['bat lai', 'finally']` và `cancelled: True`. Bất biến nào về **dọn dẹp** được giữ ở mọi tình huống (i)–(vi)?
   - Mở rộng (chỉ đọc kết quả, không cần giải thích bằng API khác bài này): `t = asyncio.create_task(asyncio.to_thread(ham_dong_bo_0_4s))`, cancel sau `0.05 s`. Máy soạn bài: `cancel()` → `True`, await raise `CancelledError`, `cancelled()` → `True`, **nhưng** lời gọi đồng bộ bên dưới vẫn chạy nốt tới hết. Câu một dòng: hủy cắt được điều gì, và không cắt được điều gì?
   - Câu chốt: điều gì trong bài này khiến bạn **bỏ** được thói quen "gọi `cancel()` rồi in trạng thái ngay"?

3. **Bộ xếp lịch theo lô, giữ thứ tự, không treo.** Viết `chay_lo(danh_sach, so_lo, han_giay)` trả về **list kết quả theo đúng thứ tự input**, với các ràng buộc:
   - mỗi lần nhiều nhất `so_lo` việc đang sống (dùng `TaskGroup` theo lô — bài này **không** học `Semaphore` và bạn không cần nó);
   - toàn bộ chạy trong `async with asyncio.timeout(han_giay)`;
   - không task nào còn sống khi hàm return;
   - hàm **không** bao giờ `await` một danh sách task mà không giữ reference.
   - Cho `VOC = ["a", "b", "c", "d", "e", "f"]` và thời gian chờ riêng `{"a": .05, "b": .01, "c": .03, "d": .02, "e": .06, "f": .015}`. Máy soạn bài: bản **không chia lô** (một `TaskGroup` cho sáu việc) có thứ tự hoàn thành `['b', 'f', 'd', 'c', 'a', 'e']`; bản **lô 2** có thứ tự hoàn thành `['b', 'a', 'd', 'c', 'f', 'e']`; **cả hai** cho kết quả `['A', 'B', 'C', 'D', 'E', 'F']` khi bạn đọc `task.result()` theo chỉ số. Trả lời: vì sao thứ tự hoàn thành **không phải** thứ tự bạn nên kiểm, và `ket[i] = tasks[i].result()` dựa trên bảo đảm nào?
   - Viết **bốn assert** kiểm `chay_lo` mà không đụng thời gian: đủ số phần tử; không phần tử nào `None`; kết quả khớp ánh xạ input; `han_giay` lớn thì không có gì bị nuốt. Chạy với `(VOC, 1)` và `(VOC, 6)` và khẳng định **cùng một list**.
   - Đo và trình bày **một boolean** (không trình bày giây): bản chia lô có chậm hơn bản không chia lô không, và vì sao cái chậm đó là **cái giá có chủ đích**? Liên hệ bài nào trong Track 03 đã bắt bạn trả một cái giá tương tự để đổi lấy một bất biến bộ nhớ — kể tên bài và tên ý tưởng.
   - Chính sách lỗi: thêm `xu_ly` raise `ValueError("loi " + x)` khi `x == "c"`. Chạy `chay_lo(VOC, 2, 5)`. Dựa vào mục 1.8, dự đoán **số phận** của các việc trong cùng lô và của các lô **chưa chạy**. Sau khi đo, sửa hàm để thỏa **một trong hai** hợp đồng (chọn và ghi rõ bạn chọn cái nào): (A) lỗi bay lên người gọi, nhưng không việc nào còn sống; (B) trả về list trong đó phần tử lỗi là một exception, **và** vẫn giữ "không việc nào còn sống".
   - Phần khó nhất: chứng minh (bằng code kiểm, không bằng mô tả) rằng `so_lo = 2` thực sự chặn số việc đang sống — in giá trị **lớn nhất** của số task chưa xong mà bạn từng quan sát được, rồi giải thích bằng bất biến của vòng lặp lô chứ không bằng con số đó.
