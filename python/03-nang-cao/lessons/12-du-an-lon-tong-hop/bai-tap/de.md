# Bài 12 — Bài tập

> Track: Nâng cao (Advanced) · Bài 12
> Độ khó: Dễ (Easy)

Năm bài này **không dựng lại dự án**: mỗi bài chạm đúng một mảnh của `tim_cuu` — chuẩn hóa, chỉ mục, dispatch, biên lỗi, và điều kiện "hành vi không đổi". Đây là năm mảnh mà một dự án tổng hợp thường bị review trừ điểm đầu tiên. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

---

1. **`thanh_lieu` — hợp đồng chuẩn hóa.** *(mục 1.3)*

   Viết (hoặc hoàn thiện) hàm thuần `thanh_lieu(van_ban)` trả về danh sách token của văn bản, **đúng** hợp đồng đã chốt trong tài liệu dự án.

   - **Input:** một chuỗi (có thể rỗng, có dấu câu, có hoa thường trộn nhau, có tiếng Việt có dấu ở dạng NFC).
   - **Output:** list các token, giữ nguyên thứ tự xuất hiện, **không** loại bỏ trùng lặp.
   - **Hợp đồng normalization, viết lại bằng lời:** chuỗi được đưa về dạng thường **trước**, sau đó tách theo các chuỗi `\w` liên tiếp. Đây là toàn bộ những gì được phép.
   - **Bắt buộc không có:** I/O, `print`, thời gian hệ thống, state toàn cục. Hai lời gọi cùng input phải trả cùng kết quả, và gọi hai lần không được tích lũy gì.
   - **Không được dùng:** `casefold`, `string.punctuation`, một thư viện token-hóa nào.
   - **Ca biên phải chạy đúng:** chuỗi rỗng; chuỗi chỉ có dấu câu; một token; có số; có dấu gạch nối.

   ```text
   thanh_lieu("Kiểm SOÁT")            -> ['kiểm', 'soát']
   thanh_lieu("a; b, c.")             -> ['a', 'b', 'c']
   thanh_lieu("quy-trinh-giao-hang")  -> ['quy', 'trinh', 'giao', 'hang']
   thanh_lieu("Năm 2022, lô 3/4")     -> ['năm', '2022', 'lô', '3', '4']
   thanh_lieu("...")                  -> []
   thanh_lieu("")                     -> []
   ```

   **Câu hỏi bắt buộc trả lời bằng lời** (không phải bằng code): hai dòng đầu của transcript mục 1.3 chứng tỏ hàm **không** đổi chuỗi gốc. Hãy viết test tương ứng, và nói vì sao test đó có giá trị với một hàm thuần.

2. **`them_vao_index` — giữ bất biến chỉ mục.** *(mục 1.4)*

   Cho một chỉ mục đang có, hãy thêm nội dung của **một** tài liệu vào nó mà không phá bất biến nào.

   - **Input:** `chi_muc` — dict `tu -> {ten_tai_lieu -> danh_sach_vi_tri}`; `tai_lieu` — một bản ghi đã qua kiểm hợp đồng.
   - **Output:** chỉ mục mới **hoặc** chỉ mục được cập nhật — bạn chọn, nhưng phải **nói ra** và giữ nhất quán với test của bạn.
   - **Bất biến phải còn đúng sau lời gọi** (viết ra, rồi kiểm bằng code):
     - mỗi cặp `(term, tài liệu)` có danh sách vị trí **không trùng** và **tăng dần**;
     - tổng mọi độ dài danh sách bằng đúng tổng số token đã nạp;
     - term chưa từng xuất hiện thì được tạo mới **một** lần.
   - **Trùng lặp:** một term xuất hiện ba lần trong cùng tài liệu → ba vị trí, một khóa term, một khóa tài liệu.
   - **Không được làm:** sửa dữ liệu của người gọi một cách tình cờ (chẳng hạn đổi luôn danh sách `noi_dung` họ đưa vào), và **không được** xóa rồi dựng lại toàn bộ chỉ mục mỗi lần thêm — đó chính là cái bẫy Bài 05 mục 1.2 đã đo.
   - **Rỗng:** thêm một tài liệu mà `noi_dung` chỉ có dấu câu → chỉ mục không đổi, và đây là kết quả **đúng**.

   Cho trước `chi_muc = {"lap": {"a": [4]}, "lich": {"a": [6]}}` và bản ghi `{"ten": "b", "noi_dung": "lap lich lap"}`, kết quả hợp lệ là:

   ```text
   b: 'lap' -> [0, 2]   'lich' -> [1]
   a: 'lap' -> [4]      'lich' -> [6]
   ```

   Và khi thêm một tài liệu **không** mang term nào mới — trên chỉ mục đã có `lap: {a: [4], b: [0, 2]}` và `lich: {a: [6], b: [1]}`:

   ```text
   them {"ten": "c", "noi_dung": "lap"}
   -> lap:  {a: [4], b: [0, 2], c: [0]}      lich: {a: [6], b: [1]}
      (so term khong doi: 2; so cap (tu, tai lieu) tang 1: 4 -> 5)
   ```

   Câu hỏi phụ: nếu bạn viết hàm bằng `defaultdict`, điều gì xảy ra khi test của bạn "chỉ đọc" `chi_muc["mot_khong_co_ai"]`? Chạy thử, rồi nêu quy tắc của dự án về việc đọc một khóa chưa có.

3. **`--che-do` — một cờ, một chiến lược.** *(mục 1.7)*

   Nối cờ `--che-do` của CLI với registry chiến lược, **không** thêm nhánh phân loại nào ở chỗ gọi.

   - **Input:** `che_do` — một chuỗi mà argparse đã chấp nhận; `chi_muc`; `cac_tu`.
   - **Output:** kết quả của chiến lược tương ứng, cùng **kiểu dữ liệu** với hai chiến lược kia.
   - **Điều kiện tiên quyết:** `argparse` đã chặn giá trị ngoài danh sách bằng `choices=sorted(CHIEN_LUOC)`; `thuc_thi` không được nhân đôi việc kiểm tra đó.
   - **Ba giá trị hợp lệ:** `va`, `hoac`, `chinh_xac`.
   - **Cấm bắt buộc (phải chứng minh bằng chạy):** trong thân hàm dispatch **không** có `isinstance`, không có `if che_do == "..."` ngoài một lần tra dict. Nếu bạn viết `if che_do == "va"` rồi `elif`, bài này tính là sai thiết kế — dù kết quả đúng.
   - **Giá trị không hợp lệ:** không thể đi tới dispatch, vì argparse đã thoát với mã 2. Hãy nêu lại điều đó bằng một dòng test (Bài 12 Track 02 mục 1.8 có đúng hình `pytest.raises(SystemExit)` với `ba.value.code == 2`).

   ```text
   CHIEN_LUOC = {"chinh_xac": ..., "hoac": ..., "va": ...}
   tim(CHIEN_LUOC, cm, ["dieu", "phoi"], "va")   -> chuyen cho ham 'va'
   tim(CHIEN_LUOC, cm, ["dieu", "phoi"], "hoac") -> chuyen cho ham 'hoac'
   ```

   Câu hỏi phụ: registry của bạn là **state có chủ sở hữu** — ai được phép thêm một khóa vào `CHIEN_LUOC`, và thêm lúc nào? Trả lời bằng hai câu, không bằng code (mục 1.7 của Bài 08 đã nêu đúng câu hỏi này).

4. **Không có kết quả không phải dữ liệu hỏng.** *(mục 1.8 và 1.9)*

   Viết các test làm cho **ba** tình huống sau khác nhau rõ ràng, và một bảng tổng kết.

   | Tình huống | Hợp đồng nghiệp vụ |
   |---|---|
   | (A) truy vấn đúng cú pháp, không tài liệu nào khớp | ? |
   | (B) file tồn tại nhưng dữ liệu không dùng được — **hai nhánh cùng một họ**: JSON sai cú pháp, hoặc JSON đúng cú pháp mà bản ghi thiếu `noi_dung` | ? |
   | (C) đường dẫn file không có thật | ? |

   - **Yêu cầu:** điền ba ô bằng `(dạng kết quả, exception hoặc không, mã exit)`; rồi viết test cho từng dòng.
   - (A) và (B) **được phép** chia sẻ một mã exit; (C) **không được** bị biến thành một mã exit nghiệp vụ — hãy nói vì sao.
   - Hai nhánh của (B) phải **cùng một tên lỗi miền** (đã chốt ở mục 1.8), khác nhau ở thông điệp; nhánh JSON sai cú pháp phải còn **nguyên nhân gốc** trong `__cause__`. Nộp một test chứng minh `__cause__` không bị mất.
   - **Bẫy phải tránh:** một `except Exception` đặt ở `main()` nuốt cả ba thứ thành `"khong co"`. Test nào của bạn bắt được lỗi đó, và test nào **không** bắt được?
   - **Chạy và chỉ ra:** kết quả của `thuc_thi(["tim", "--du-lieu", "du_lieu.json", "--tu", "xe lửa", "--che-do", "va"])` và của `thuc_thi(["dap-mo", "--du-lieu", "hong.json"])` trên fixture hỏng.

   Nộp thêm hai dòng: một câu định nghĩa "không có kết quả", một câu định nghĩa "dữ liệu hỏng". Hai câu đó **không được** dùng chung một động từ.

5. **Tối ưu phải giữ nguyên hành vi.** *(mục 1.11, và điều kiện vào cửa của Bài 10)*

   Năm ứng viên dưới đây được đề xuất để "làm `tim_cuu` nhanh hơn hoặc gọn hơn". **Nhiều hơn một** ứng viên trong đó thay đổi hành vi quan sát được: nhiệm vụ của bạn là **phân loại cả năm** thành `giữ hành vi` / `phá hành vi`, và với mỗi câu trả lời đưa ra **một câu về cơ chế**.

   - (a) Dựng chỉ mục một lần khi `dap-mo`, thay vì dựng lại trong mỗi lời gọi `tim`.
   - (b) Đổi `chi_muc[tu].setdefault(ten, []).append(i)` thành dùng `defaultdict` rồi chuyển kết quả về dict thường trước khi trả.
   - (c) Sắp kết quả bằng `sorted(ket.items(), key=lambda x: (-x[1], x[0]))` thay vì `sorted(ket.items())` rồi lọc.
   - (d) Bỏ `sorted()` trong `xep_hang` vì "dict đã có thứ tự rồi, duyệt là đủ".
   - (e) Đổi chỗ chứa các vị trí của một cặp `(term, tài liệu)` từ `list` sang `set`.

   - **Nộp:** một bảng năm dòng — `chữ cái | giữ hay phá | cơ chế một câu`; với mỗi dòng `phá`, thêm **dữ liệu cụ thể** (một truy vấn + một fixture tối thiểu) mà trên đó kết quả **thay đổi**. Không cần chạy để chứng minh, nhưng phải chỉ ra được *hình dạng* của dữ liệu lộ lỗi.
   - Gợi ý về độ khó: có **hai** ứng viên phá hợp đồng ở **hai tầng khác nhau** — một ở thứ tự in ra, một ở ngay trong cấu trúc dữ liệu của chỉ mục. Không cần biết trước con số đó: hãy kiểm từng cái bằng câu hỏi "ai đọc kết quả này?".
   - **Nộp thêm:** một dòng kiểm mà bạn sẽ đặt vào test để mọi lần tối ưu sau đều bị bắt buộc chứng minh "hành vi không đổi", theo đúng cách Bài 10 đã làm (`truoc == sau`, không phải "trông vẫn ổn").
   - Đây là bài **nhận diện và lập luận**, chưa phải vòng đo trọn vẹn — vòng đó ở [Khó 1](kho.md).

---

## Cách tự kiểm

Mỗi bài nộp kèm **ba dòng chạy được**, không kèm cảm giác:

- hai ví dụ trong đề in ra đúng như đã cho;
- một test cho mỗi ca biên mà đề nêu (rỗng / chỉ dấu câu / một token / trùng lặp);
- với bài 2, 3, 5: một dòng assert **bất biến** hoặc **hợp đồng hành vi**, không assert tốc độ.

Không bài nào trong năm bài đòi con số giây hay số byte — dự án này, ở cấp này, kiểm bằng cấu trúc kết quả và bằng loại exception.
