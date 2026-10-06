# Bài 11 — Bài tập

> Track: Nâng cao (Advanced) · Bài 11
> Độ khó: Dễ (Easy)

Năm bài dưới đây mỗi bài thuộc **một họ** đã dạy ở [lý thuyết](../1-ly-thuyet.md) (P1–P6). Đề nào cũng có hợp đồng input/output viết đầy đủ: bạn không phải đoán phạm vi dữ liệu. Bài 1 và bài 3 yêu cầu **nêu độ phức tạp**; ba bài còn lại không — chúng kiểm đúng một chuyện khác. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

---

1. **Mã đơn xuất hiện một lần.** *(họ P1 — mục 1.2)*

   Một kho quét mã đơn liên tục khi hàng qua cửa. Bạn nhận danh sách mã **theo đúng thứ tự quét**, và phải trả về những mã **chỉ xuất hiện đúng một lần**.

   - **Input:** `ma_don` — list các chuỗi. Có thể rỗng, có thể một phần tử, chắc chắn có thể trùng lặp. Không giả định gì về thứ tự.
   - **Output:** list các mã xuất hiện đúng một lần, **theo thứ tự lần xuất hiện đầu tiên** của chúng.
   - **Rỗng / một phần tử:** `[]` → `[]`; `["a"]` → `["a"]`.
   - **Trùng lặp:** một mã xuất hiện 3 lần **không** được xuất hiện trong kết quả, dù hai lần đầu của nó đứng ở vị trí "duy nhất" nhìn cục bộ.
   - **Đổi chỗ (mutation):** `ma_don` của người gọi phải còn nguyên sau khi hàm chạy — kiểm bằng một dòng so sánh, không bằng cảm giác.
   - **Độ phức tạp:** nêu thời gian và **bộ nhớ phụ**, nói rõ theo những biến nào.
   - **Không được:** duyệt set/dict của bạn để lấy thứ tự.

   Ví dụ 1:

   ```text
   du_nhat(["kd-9", "kd-9", "tp-1", "hn-4", "tp-1", "sg-2"])
   -> ['hn-4', 'sg-2']
   ```

   Ví dụ 2:

   ```text
   du_nhat(["hl-04", "ao-11", "hl-04", "qu-07", "ao-11", "mu-02", "qu-07", "hl-04"])
   -> ['mu-02']
   ```

   Câu hỏi phụ: bản quét lồng (với 8 mã, đếm được 64 phép so sánh) và bản của bạn khác nhau ở **trục nào** — thời gian, bộ nhớ, hay cả hai?

2. **Bảng log đóng mở van.** *(họ P4 — mục 1.5)*

   Phân xưởng ghi lại từng thao tác trên các van: `("mo", "V1")` rồi `("dong", "V1")`. Một log **chuẩn** nếu mỗi lệnh `dong` đóng đúng cái van đang mở **gần nhất**, và tới cuối log không còn van nào mở.

   - **Input:** `log` — list các cặp `(lenh, ten_van)` với `lenh` là `"mo"` hoặc `"dong"`. Có thể rỗng.
   - **Output:** `(True, None)` nếu log chuẩn. Nếu không, `(False, loi)` với `loi` là **sự cố đầu tiên theo thứ tự log**, một trong ba dạng:
     - `("dong-khong-co-mo", ten)` — gặp `dong` khi stack đang rỗng;
     - `("lech", ten_dong, ten_dang_mo_gan_nhat)` — `dong` nhắm vào van không phải cái đang mở gần nhất;
     - `("mo-chua-dong", ten)` — log hết mà vẫn còn van mở; ở đây `ten` là van **mở sớm nhất** còn sót lại.
   - **Ưu tiên khi hai sự cố cùng lúc:** sự cố theo dòng log tới trước thắng; chỉ khi log chạy hết mà vẫn còn van mở thì mới dùng dạng thứ ba.
   - **Rỗng:** `[]` → `(True, None)`.
   - **Trùng tên:** cùng một van có thể mở–đóng nhiều lần trong log; không được "nhớ" nó từ lần trước.
   - **Đổi chỗ:** `log` không bị sửa.
   - **Viết ra bất biến** của cấu trúc bạn dùng, theo mẫu: *"ngăn xếp luôn chứa … , theo thứ tự … "*. Đây là phần bắt buộc của bài.

   Ví dụ 1:

   ```text
   kiem_log([("mo","V1"), ("mo","V2"), ("dong","V2"), ("dong","V1")])
   -> (True, None)
   ```

   Ví dụ 2:

   ```text
   kiem_log([("mo","V1"), ("mo","V2"), ("dong","V2"), ("mo","V3"), ("dong","V1"), ("dong","V3")])
   -> (False, ('lech', 'V1', 'V3'))
   ```

   Câu hỏi phụ: vì sao một `set` các van đang mở — thay vì stack — trả lời `True` cho Ví dụ 2? Chạy thử để chắc chắn bạn không đoán.

3. **Ba ứng viên sáng giá nhất.** *(họ P5 — mục 1.6)*

   Một cuộc thi cần lấy `k` hồ sơ điểm cao nhất từ `n` hồ sơ, với `k` nhỏ hơn `n` rất nhiều, và bộ nhớ chỉ đủ giữ `k`.

   - **Input:** `ho_so` — list các bộ ba `(ma_so, ten, diem)`; `k` — số nguyên `>= 0`. `ma_so` là số nguyên **duy nhất** trong danh sách.
   - **Output:** list `k` bộ ba, **thứ tự chuẩn**: `diem` giảm dần; hòa `diem` thì `ma_so` tăng dần.
   - **Hòa điểm:** bắt buộc có tie-break `ma_so` — không hòa thì không được quyền trả về "một trong các nhóm".
   - **Ràng buộc bộ nhớ:** số lượng hồ sơ bạn giữ trong vùng làm việc **không bao giờ vượt quá `k`**. Đây là điều kiện của đề, không phải gợi ý.
   - **Biên:** `k = 0` → `[]`; `k >= len(ho_so)` → toàn bộ danh sách, đã sắp chuẩn; `ho_so = []` → `[]`.
   - **Đổi chỗ:** `ho_so` không bị sửa.
   - **Độ phức tạp:** nêu thời gian theo `n` và `k`, và nói rõ vì sao nó tốt hơn "sắp cả bảng rồi cắt" — lấy lập luận từ Bài 03 mục 1.10, đừng nói "nhanh hơn".

   Ví dụ 1:

   ```text
   top_k([(5,"ca",40), (2,"co",77), (9,"mu",77), (1,"an",12)], 2)
   -> [(2, 'co', 77), (9, 'mu', 77)]
   ```

   Ví dụ 2:

   ```text
   top_k([(5,"ca",40), (2,"co",77), (9,"mu",77), (1,"an",12)], 5)
   -> [(2, 'co', 77), (9, 'mu', 77), (5, 'ca', 40), (1, 'an', 12)]
   ```

   Câu hỏi phụ: nếu bạn đưa `(diem, ten)` làm khóa heap, Ví dụ 1 trả về gì? Chạy và so với đáp án — rồi giải thích bằng một câu vì sao **hòa điểm ở biên k** là chỗ heap lộ vấn đề.

4. **Cặp ăn khớp trong dãy đã sắp.** *(họ P2 — mục 1.3)*

   - **Input:** `ds` — list số nguyên **đã sắp tăng dần** (đây là điều kiện tiền quyết, giống tiên đề "đã sắp" của Bài 03 mục 1.3); `muc` — số nguyên.
   - **Output:** một cặp `(a, b)` là **hai phần tử ở hai vị trí khác nhau** có `a + b == muc`, hoặc `None` nếu không có.
   - **Kiểu output:** *duyệt được* — mọi cặp đúng đều chấp nhận; không cần cặp "đầu tiên", không cần thứ tự trong cặp.
   - **Số âm / zero:** hợp lệ và phải hoạt động; `muc` cũng có thể âm.
   - **Trùng lặp:** `ds = [2, 2, 2, 2]`, `muc = 4` → nghiệm hợp lệ, vì hai **vị trí** khác nhau.
   - **Không có nghiệm:** `None` (không trả `(0, 0)`, không trả `[]`).
   - **Rỗng / một phần tử:** đều không có nghiệm → `None`.
   - **Đổi chỗ:** `ds` không bị sửa.
   - **Viết ra bất biến** trước khi code, theo mẫu: *"nếu còn cặp nghiệm thì cặp đó nằm trong đoạn `[trái, phải]`"*.

   Ví dụ 1:

   ```text
   cap_an_khop([-8, -3, -3, 0, 1, 2, 5, 5, 7, 11], 4)
   -> mot cap bat ky, vi du: (-3, 7)
   ```

   Ví dụ 2:

   ```text
   cap_an_khop([-8, -3, -3, 0, 1, 2, 5, 5, 7, 11], 0)
   -> None
   ```

   Câu hỏi phụ: với dãy 10 phần tử trên và `muc = 100`, vòng lặp của bạn chạy mấy lần, và vì sao nó **không thể** chạy quá `n - 1` lần?

5. **Mấy bước tới trạm kia.** *(họ P6 — mục 1.7)*

   Mạng trạm đo được cho dưới dạng dict kề vô hướng: `{"A": ["B", "C"], ...}` — cùng một họ dữ liệu Bài 04 mục 1.6 đã dùng.

   - **Input:** `hinh` — dict mà **mỗi đỉnh là một khóa** (giá trị là list hàng xóm, có thể rỗng); `guon`, `den` — hai khóa có thật trong `hinh`.
   - **Output:** số cạnh của đường đi ngắn nhất từ `guon` tới `den`, hoặc `-1` nếu không tới được.
   - **Không có đường:** sentinel `-1`. Một list rỗng **không** phải câu trả lời hợp lệ cho bài này, vì nó dễ nhầm với "độ dài 0".
   - **`guon == den`:** `0` — phải được trả lời trước khi vòng lặp chạy.
   - **Đỉnh cô lập:** `{"A": [], "B": ["A"]}` — tới `A` từ `B` là `1`, từ `A` tới `B` là `-1`.
   - **Không liên thông:** mạng có thể gồm nhiều cụm rời nhau.
   - **Rỗng:** `hinh = {}` không xảy ra vì `guon`, `den` phải là khóa; hãy nói rõ điều đó trong hợp đồng của bạn thay vì viết code phòng thủ cho trường hợp không thể tới.
   - **Đổi chỗ:** `hinh` không bị sửa.

   Ví dụ 1:

   ```text
   so_buoc({"A": ["B","C"], "B": ["A","D"], "C": ["A"], "D": ["B","E"], "E": ["D"],
            "X": ["Y"], "Y": ["X"], "Z": []}, "A", "E")
   -> 3
   ```

   Ví dụ 2:

   ```text
   so_buoc({"A": ["B","C"], "B": ["A","D"], "C": ["A"], "D": ["B","E"], "E": ["D"],
            "X": ["Y"], "Y": ["X"], "Z": []}, "A", "Z")
   -> -1
   ```

   Câu hỏi phụ: điều gì xảy ra nếu bạn bỏ `da_xem` trên một đồ thị **có chu trình**? Bài 04 đã đo cái giá đó bằng một con số và một `RecursionError` — nêu lại con số đó thay vì đoán.

---

## Cách tự kiểm cho cả năm bài

Không dùng dữ liệu của người khác, không cần xử lý chạy thử: với mỗi bài, chạy **ba dòng** của chính bạn —

1. hai ví dụ in ra đúng như đã cho;
2. `ds == ban_sao_cua_ds` sau khi gọi hàm (hợp đồng "không sửa input");
3. nếu bài có bất biến, **in bất biến đó ra** ở mỗi vòng lặp rồi kiểm bằng `all(...)` trên một dữ liệu dài hơn hai ví dụ.

Độ phức tạp chỉ cần nêu ở bài 1 và bài 3; bài 2 và bài 4 chấm **câu bất biến**; bài 5 chấm **sentinel**. Đó là bốn thứ khác nhau, và cả bốn đều là thứ bị trừ điểm trong phỏng vấn thật.
