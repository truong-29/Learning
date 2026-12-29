# Bài 01 — Bài tập

> Track: Nâng cao (Advanced) · Bài 01
> Độ khó: Trung bình (Medium)

Ba bài dưới đây phối chi phí với dữ liệu thật của các bài trước (Bài 06: dòng dữ liệu; Bài 09: `Counter`/dict; Bài 07: một lượt duyệt). Ở cả ba bài, **con số bạn đếm được** mới là phần được chấm — không phải cảm giác "nhanh hơn". Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Chín dòng, ba thiết bị, bốn mươi phép.** Cho:
   ```python
   DONG = [
       {"thiet_bi": "May han", "ky": "An"}, {"thiet_bi": "Bon nuoc", "ky": "Binh"},
       {"thiet_bi": "May han", "ky": "Chi"}, {"thiet_bi": "Noi hoi", "ky": "An"},
       {"thiet_bi": "Bon nuoc", "ky": "An"}, {"thiet_bi": "May han", "ky": "Binh"},
       {"thiet_bi": "Noi hoi", "ky": "Chi"}, {"thiet_bi": "May han", "ky": "An"},
       {"thiet_bi": "Bon nuoc", "ky": "Chi"},
   ]


   def bao_cao(dong):
       """Mỗi thiết bị kèm số lần xuất hiện, theo thứ tự xuất hiện đầu tiên."""
       nhan = []
       for d in dong:
           if d["thiet_bi"] not in nhan:
               nhan.append(d["thiet_bi"])
       ket = []
       for tb in nhan:
           dem = 0
           for d in dong:
               if d["thiet_bi"] == tb:
                   dem += 1
           ket.append((tb, dem))
       return ket
   ```
   - Chạy `bao_cao(DONG)`. Chép kết quả.
   - Viết lại thành **một lượt duyệt** (gợi ý `Counter`/dict của Bài 09), sao cho kết quả **giống hệt từng phần tử và từng thứ tự**. Chạy và so sánh bằng `==`, đừng so bằng mắt.
   - Bọc cả hai bản bằng bộ đếm, chạy trên chính `DONG`. **Đơn vị tính của bài này, viết ra để khỏi tranh cãi: một "phép" = một lần chương trình phải *xem xét một phần tử đang có sẵn* để đi tới quyết định** — tức mỗi lần so sánh `d["thiet_bi"] == t` khi quét `nhan`, và mỗi lần đọc một dòng trong vòng đếm. Một phép tra dict **không** quét nên không tính là xem xét từng phần tử; bản một lượt duyệt chỉ nhìn mỗi dòng đúng một lần. Theo đơn vị đó, máy soạn bài: bản cũ **40** phép (13 cho vòng dựng nhãn + 27 cho vòng đếm), bản mới **9** phép. Nếu bạn muốn thưởng thêm một đơn vị cho mỗi lần "quét hết danh sách mà chưa thấy" (xác nhận nhãn mới), cùng dữ liệu đó thành **43** — không sai, nhưng phải **khai báo quy ước** trước khi so sánh hai con số với nhau.
   - Trả lời ba câu: (a) viết chi phí của mỗi bản theo `n` (số dòng) và `k` (số thiết bị); (b) `bao_cao` cũ có phải `O(n²)` không trong trường hợp `k` bị chặn ở 50 — giải thích bằng định nghĩa ở mục 1.4 chứ không bằng cảm giác; (c) điều gì xảy ra với kết quả nếu bạn bỏ chữ *"theo thứ tự xuất hiện đầu tiên"* và chỉ cần tập hợp các cặp `(thiet_bi, dem)`.

2. **Lọc 12 sự kiện, và bộ nhớ giữ gì.** Cho:
   ```python
   TRUNG = ["X-1", "X-4", "X-9"]
   SU_KIEN = [
       {"ma": "X-1", "g": 1}, {"ma": "X-2", "g": 2}, {"ma": "X-3", "g": 3},
       {"ma": "X-4", "g": 4}, {"ma": "X-9", "g": 9}, {"ma": "X-11", "g": 11},
       {"ma": "X-15", "g": 15}, {"ma": "X-20", "g": 20}, {"ma": "X-21", "g": 21},
       {"ma": "X-30", "g": 30}, {"ma": "X-33", "g": 33}, {"ma": "X-40", "g": 40},
   ]


   def loc(su_kien, trung):
       """Bỏ những mã nằm trong `trung`, giữ nguyên thứ tự."""
       ket = []
       for e in su_kien:
           if e["ma"] not in trung:          # <- `trung` la mot LIST
               ket.append(e)
       return ket
   ```
   - Chạy `loc(SU_KIEN, TRUNG)` và chép danh sách mã còn lại.
   - Thêm bộ đếm phép so sánh vào chính vòng lặp đó. Trên máy soạn bài, phép lọc này cần **33** so sánh cho `n = 12`, `m = 3`. Viết con số đó thành công thức theo `n` và `m`, rồi **kiểm chứng công thức** bằng cách đổi `TRUNG` thành `["X-1"]` (chạy lại, so với dự đoán của bạn).
   - Đổi `trung` sang `set` và làm lại phép đo. Kết quả có đổi không?
   - Trả lời: bài này có hai câu hỏi khác nhau — "thời gian theo `n` và `m`" và "bộ nhớ phụ theo cái gì". Trả lời cả hai cho mỗi bản. Sau đó nêu **một** tình huống thực tế mà đổi sang `set` là *sai* (gợi ý: thứ tự và thông tin trùng lặp, nối Bài 01 về set ở Track 02).

3. **Đoán hình dạng từ tỉ số doubling.** Hai hàm vô danh trả về **số thao tác** khi chạy trên dữ liệu cỡ `n`:
   ```text
   A:  n = 1000 -> 5 000       2000 -> 10 000      4000 -> 20 000      8000 -> 40 000
   B:  n = 1000 -> 499 500     2000 -> 1 999 000   4000 -> 7 998 000   8000 -> 31 996 000
   ```
   - Tính tỉ số `T(2n) / T(n)` cho từng hàm ở cả ba bước nhảy. Viết kết luận của bạn thành **một** câu cho mỗi hàm.
   - Với mỗi hàm, đề xuất **một** công thức `c·f(n)` khớp cả bốn con số (không chỉ khớp tỉ số) và kiểm chứng bằng cách chạy chính công thức đó — đây là phần được chấm.
   - Trả lời: vì sao tỉ số theo **doubling** mạnh hơn nhiều so với việc nhìn con số tuyệt đối ở `n = 1000`? Và vì sao phép kiểm này vẫn **chưa phải** chứng minh Big-O?
   - Mở rộng (không bắt buộc): hàm `C` cho bảng `1000 -> 10 000`, `2000 -> 22 000`, `4000 -> 48 000`, `8000 -> 104 000` (tỉ số 2,2 → 2,18 → 2,17). Bạn nghi ngờ dạng chi phí nào, cần thêm dữ liệu ở cỡ nào để phân biệt với `O(n)` có hằng số lớn — và một hàm `n * (int(log2(n)) + 1)` có phải là nghi phạm tốt không?
