# Bài 12 — Bài tập

> Track: Nâng cao (Advanced) · Bài 12
> Độ khó: Trung bình (Medium)

Ba bài dưới đây sửa **vào trong** dự án: thêm một chiến lược, đổi một cách chứa dữ liệu, và siết một hợp đồng output. Cả ba đều có chung một điều kiện: **các lệnh cũ vẫn phải cho kết quả cũ**. Nếu bạn phải sửa `main` để một tính năng mới hoạt động, hãy đọc lại đề bài. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

---

1. **Chiến lược thứ tư, không sửa caller.** *(mục 1.7 + Bài 08)*

   Thêm một chế độ truy vấn mới vào `tim_cuu`, với tên và ngữ nghĩa **do bạn chọn**, miễn là thỏa đủ các điều kiện sau.

   - **Bốn điều kiện hợp lệ cho chế độ mới:**
     - cùng chữ ký `(chi_muc, cac_tu) -> {ten_tai_lieu: so_lan}` với ba chế độ đã có;
     - cùng kiểu kết quả (dict theo tên tài liệu), để `xep_hang` và `lenh_tim` dùng nguyên;
     - có một định nghĩa `so_lan` viết ra được (một câu, không phải "tùy");
     - không đổi hành vi của `va`, `hoac`, `chinh_xac`.
   - **Điều kiện thiết kế — đây là phần được chấm:**
     - `thuc_thi` / `tra_cuu` **không đổi một dòng nào**;
     - không có `if`/`elif` theo tên chế độ, không có `isinstance`;
     - cờ `--che-do` **tự động** nhận giá trị mới mà bạn không viết thêm một dòng kiểm tra nào — hãy nói cơ chế bằng một câu và chứng minh bằng cách chạy `--help`.
   - **Điều kiện test:** thêm một test `parametrize` cho chế độ mới, **và** một test cho một giá trị sai để chốt exit code 2.
   - **Không được làm:** trừu tượng hóa ba hàm thành một class chỉ để "đồng bộ phong cách". Bài 08 mục 1.4 đã nói bao giờ class mới đáng: khi chiến lược có việc thật ngoài một phép tính.

   Nộp **bốn dòng** chứng minh, không nộp kiến trúc:

   ```text
   1) so chien luoc trong registry: 4           (truoc do: 3)
   2) lenh `tim --du-lieu <file> --tu "<hai tu>" --che-do <ten_moi>`: ma 0, co dong ket qua
   3) diff cua `thuc_thi`: 0 dong
   4) `--che-do say`: van SystemExit 2
   ```

   Câu hỏi phụ: nếu đồng nghiệp thứ hai thêm một chế độ **cùng tên** với chế độ đang có, chuyện gì xảy ra? Chạy thử. Nói kết luận của bạn bằng một câu về **ai sở hữu registry**, trích lại phát biểu "registry là state có chủ sở hữu" của Bài 08.

2. **Postings: list hay set.** *(mục 1.4 + Bài 01 mục 1.7 + Bài 05)*

   Chọn **một** thao tác trên postings (danh sách tài liệu của một term) — chẳng hạn phép hợp của `hoac`, phép giao của `va`, hay kiểm tra "tài liệu này có term kia không" — và so sánh hai cách chứa dữ liệu cho đúng thao tác đó.

   - **Phạm vi:** chỉ phần **chứa postings**. Không đổi cấu trúc thư mục, không đổi lớp nào khác, không "redesign" chỉ mục.
   - **Hai ứng viên:** danh sách tên tài liệu, và tập tên tài liệu.
   - **Ba thứ phải báo cáo:**
     - **số thao tác** của mỗi cách trên cùng một dữ liệu — đếm được, không cảm giác (Bài 01 mục 1.2: chọn đơn vị chi phí rồi đếm thật);
     - **kết quả có giống nhau không** về mặt ngữ nghĩa, sau khi đưa về cùng một thứ tự chuẩn;
     - **bộ nhớ phụ** khác nhau ở chỗ nào, nói theo `số term` và `số cặp (term, tài liệu)` (Bài 01 mục 1.9: hai trục riêng).
   - **Ràng buộc output:** dù chọn cách nào, bảng kết quả vẫn phải là thứ tự chuẩn `so_lan` giảm dần rồi `ten` tăng dần. Đổi cấu trúc **không** được phép đổi thứ tự in ra.
   - **Không có ngưỡng:** không giây, không byte làm điều kiện đúng/sai. Một phép đo `timeit` nếu bạn muốn chạy thêm thì phải kèm `number`/`repeat` và bị gọi là **quan sát trên máy soạn bài**, không phải bằng chứng.
   - **Biên phải kiểm:** term xuất hiện một lần; term xuất hiện trong mọi tài liệu; term chưa từng có (`va` với một term lạ phải trả rỗng chứ không `KeyError`).

   Nộp: hai con số thao tác + một câu kết luận dạng *"[cách A] rẻ hơn ở thao tác [X] vì [cơ chế], nhưng đắt hơn ở [Y]"*. Cơ chế phải là **chi phí của cấu trúc dữ liệu** (tra bảng băm vs duyệt tuần tự), không phải "vì set nhanh hơn".

3. **Báo cáo giống nhau từng byte.** *(mục 1.5 + Bài 06 Track 02 mục 1.4)*

   `bao-cao` được hứa là **xác định**: hai lần chạy cùng dữ liệu phải cho ra **cùng từng byte**. Hãy làm cho điều đó thành một tính chất kiểm được, rồi nói cái giá của nó.

   - **Yêu cầu cài đặt:** kết quả của hai lần `bao-cao` với cùng `du_lieu.json` phải bằng nhau khi so ở cấp **binary**; và nội dung báo cáo không được phụ thuộc vào thứ tự mà `json.load` hay một vòng `for dict` tình cờ tạo ra.
   - **Công cụ đã học, dùng đúng chỗ:** `json.dump(..., sort_keys=True, ensure_ascii=False, indent=2)` — Bài 06 Track 02 mục 1.4 đã nói `sort_keys` bật lên để *"hai lần ghi cùng dữ liệu cho ra cùng một chuỗi"*, và mục 2 của bài đó đã đo: `sort_keys` **chỉ sắp key của dict, không đụng tới thứ tự phần tử của array**.
   - **Hai quyết định phải viết ra và bảo vệ:**
     - danh sách tài liệu trong báo cáo: theo thứ tự gốc của file, hay theo `ten` tăng dần? Chọn một, và giải thích bằng **tính chất lặp lại được** chứ không bằng thẩm mỹ;
     - mục nào trong báo cáo là **array** (thứ tự do bạn quyết) và mục nào là **dict** (thứ tự do `sort_keys` quyết) — kẻ bảng hai cột.
   - **Ca adversarial bắt buộc:** dựng hai `du_lieu.json` có **cùng nội dung** nhưng **khác thứ tự mảng**. Báo cáo của hai file này có giống nhau không? Kết luận của bạn phải là một dòng có thể kiểm bằng `==` ở cấp byte, không phải "tùy".
   - **Cái giá:** nói một câu về chi phí của việc chuẩn hóa (thời gian, hoặc việc báo cáo **mất** thông tin về thứ tự nguồn), và vì sao bạn vẫn trả.

   Nộp kèm một test mà bạn sẽ chạy **hai lần trong cùng một tiến trình**: ghi hai file, so `read_bytes()`. Vì sao test đó vẫn có giá trị dù thứ tự duyệt dict của CPython 3.11 đã ổn định theo thứ tự chèn? Đây là câu hỏi về **bằng chứng**, không về code.

---

## Bạn nộp gì cho ba bài này

- **M1:** registry mới + bốn dòng chứng minh ở đề + hai test.
- **M2:** hai con số thao tác, một câu kết luận có cơ chế, và output không đổi thứ tự.
- **M3:** phép so byte, bảng hai cột array/dict, câu trả lời cho ca hai file cùng nội dung khác thứ tự.

Cả ba bài đều chung một tiêu chí: **đổi bên trong mà không đổi hợp đồng bên ngoài**. Đó là kỹ năng duy nhất mà một dự án cuối track có thể dạy mà mười một bài trước không dạy được.
