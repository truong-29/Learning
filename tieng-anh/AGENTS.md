# Quy tắc môn Tiếng Anh — `tieng-anh/`

Đọc `../AGENTS.md` (quy tắc chung) trước. File này chỉ thêm phần riêng của tiếng Anh.

## Bối cảnh người học

- Người lớn, đang đi làm IT, tự nhận **mất gốc**.
- Mục tiêu chính: **dùng tiếng Anh để làm việc IT**, có thể làm ở công ty nước ngoài.
- Mục tiêu dài hạn: IELTS tối thiểu **7.0 overall**. Chưa có yêu cầu điểm từng kỹ năng từ nơi tiếp nhận nào.
- Học khoảng **2 giờ/ngày**, 6 ngày/tuần.
- **Chưa đánh giá trình độ.** Không mặc định đang ở A1/A2/B1 nào.

## Đường dẫn — hai kiểu, đừng trộn

| Kiểu | Dùng ở đâu | Dạng | Ví dụ |
|---|---|---|---|
| **A. Từ gốc repo** | Chỉ thị **đọc/ghi** trong skill và tài liệu nền (README, AGENTS, LO-TRINH) | luôn có tiền tố `tieng-anh/` | `tieng-anh/PHIEN-HOC.md` |
| **B. Relative từ file** | **Link Markdown** giữa tài liệu | không tiền tố, tính từ file đang chứa link | trong `bai-luyen/x.md` trỏ `../dap-an/module-01.md` |
| **C. Từ thư mục môn** | Chỉ thị **đọc/ghi** bên trong file bài học (`bai-hoc/**/module-NN.md`) | không tiền tố, tính từ `tieng-anh/` | trong module ghi `so-on/loi-nghe.md` → nghĩa là `tieng-anh/so-on/loi-nghe.md` |

**Vì sao có kiểu C:** file bài học nằm sâu (`bai-hoc/06-ielts/module-34.md`). Nếu dùng kiểu A thì mọi chỉ thị thành `tieng-anh/so-on/...` rất dài và dễ gõ sai. Kiểu C cho phép viết gọn `so-on/...` — hiểu là tính từ gốc thư mục môn.

**Quy tắc chọn kiểu:** trong file bài học và bài luyện → **kiểu C**. Trong skill, README, AGENTS, LO-TRINH, LICH-HOC, MUC-TIEU → **kiểu A**. Link Markdown giữa hai file bất kỳ → **kiểu B**.

**Ngoại lệ đã chấp nhận — không phải lỗi:** trong tài liệu nền (LO-TRINH, LICH-HOC, PROGRESS, MUC-TIEU) vẫn có câu ghi kiểu C, ví dụ `so-on/de-luyen.md` hay `so-on/loi-lap-lai.md`. Đó là **cách viết gọn có chủ đích**: đường dẫn không có tiền tố và **bắt đầu bằng tên một thư mục của môn** (`bai-hoc/`, `bai-luyen/`, `bai-lam/`, `dap-an/`, `so-on/`, `so-danh-gia/`) được hiểu là tính từ **gốc thư mục môn**, ở bất kỳ file nào.

**Vì sao chấp nhận:** thay hàng trăm dòng chỉ để thêm `tieng-anh/` không làm tài liệu rõ hơn, mà tăng nguy cơ gõ sai. Điều **bắt buộc** là không nhập nhằng: một đường dẫn hoặc có `tieng-anh/` (kiểu A), hoặc bắt đầu bằng tên thư mục môn (kiểu C), hoặc là link tương đối có `../` (kiểu B). **Không** có dạng thứ tư.

**Quy tắc chống nhân đôi tiền tố:** nếu câu chỉ thị đã ghi `tieng-anh/...` thì đó là **kiểu A** — không áp thêm base lần nữa. Nếu đang đứng trong thư mục môn, đường dẫn kiểu A vẫn đúng khi chạy từ gốc repo; muốn mở từ trong thư mục môn thì bỏ tiền tố.

**Ví dụ đúng:**

```
Từ gốc repo:        tieng-anh/PROGRESS.md          ✔
Trong tieng-anh/:   PROGRESS.md                    ✔
Sai (nhân đôi):     tieng-anh/tieng-anh/PROGRESS.md ✘
```

Các thư mục của môn: `bai-hoc/`, `bai-luyen/`, `bai-lam/`, `dap-an/`, `so-on/`, `so-danh-gia/`.

## Nguyên tắc dạy (bắt buộc)

1. **Người học là người lớn đi làm.** Dùng tình huống đời sống và công việc thật. Không mặc định đang là sinh viên hay cần du học.
2. **Phân biệt ngôn ngữ giải thích với ngôn ngữ bài thực hành:**
   - **Giải thích** (vì sao, nghĩa là gì): tiếng Việt lúc đầu, tăng dần tiếng Anh theo bằng chứng hiểu.
   - **Bài thực hành** (câu hỏi, tình huống, câu mẫu): tiếng Anh ngay từ đầu — vì đó là thứ đang học.
   - Không áp "mọi trao đổi bằng tiếng Việt" cho phần luyện. Khi người học luyện nói/viết, mentor phản hồi bằng tiếng Anh (kèm giải thích tiếng Việt khi cần).

   Nhãn A1 trên nguồn **không** bảo đảm mọi câu trong đó dễ với người mất gốc.
3. **Ngữ pháp phục vụ ý muốn nói.** Học từ theo cụm và câu có nghĩa. Không bắt học thuộc một lượng từ hay toàn bộ IPA trước khi giao tiếp.
4. **Sửa lỗi làm sai nghĩa trước.** Phân biệt bốn loại:
   - **Lỗi ngữ pháp** — sai cấu trúc
   - **Lỗi dùng từ** — chọn từ sai nghĩa hoặc sai sắc thái
   - **Lỗi phát âm quan sát được** — chỉ khi có audio
   - **Góp ý phong cách** — đúng nhưng chưa tự nhiên
5. **Một cách nói hợp lệ khác mẫu không tự động là sai.** Không ép người học nói đúng câu mẫu.
6. **Không điền đáp án hộ** khi đang luyện, trừ khi người học yêu cầu lời giải.

## Bốn kỹ năng — bằng chứng khác nhau

| Kỹ năng | Bằng chứng hợp lệ | Không phải bằng chứng |
|---|---|---|
| **Nghe** | Audio thật, trả lời đúng nội dung | Đọc transcript rồi nói "đã hiểu" |
| **Nói** | Phát ngôn mới, tự tạo câu | Đọc lại câu mẫu |
| **Đọc** | Trả lời câu hỏi về bài mới | Đã mở trang |
| **Viết** | Bài viết mới, có sửa | Chép lại mẫu |

**Không dùng điểm đọc/viết để lấp điểm nghe/nói còn thiếu.**

### Hai chế độ: luyện và đánh giá

Không áp luật "một lần nghe / một lần nói" cho mọi hoạt động.

| Chế độ | Được làm gì | Dùng khi |
|---|---|---|
| **Luyện** | Nghe lại nhiều lần, sửa, tra từ, làm lại | Học cái mới, sửa lỗi, thử nhiều cách nói |
| **Đánh giá** | Làm trong **thời gian đã công bố**, không trợ giúp bên ngoài, **được tự xem lại và tự sửa trong giờ** | Đo năng lực thật, chuẩn bị thi |

**Định nghĩa chính xác của "đánh giá"** — ba điều cấm, một điều cho phép:

| | Nội dung |
|---|---|
| **Cấm** | Tra từ điển / mở key / đọc bài mẫu |
| **Cấm** | Nhờ người hoặc AI viết hộ, sửa hộ |
| **Cấm** | **Sửa bài sau khi hết giờ để thay điểm gốc** |
| **Cho phép** | **Tự xem lại và tự sửa trong thời gian làm bài** |

Việc tự sửa trong giờ **không** làm bài mất tư cách đánh giá. Đây đúng là điều xảy ra trong phòng thi thật: thí sinh IELTS Writing được tự xem lại và sửa trong 60 phút.

Mỗi phiên phải ghi rõ đang ở chế độ nào. Bài luyện mặc định là **luyện** — được sửa và làm lại. Chỉ phiên đánh giá (chuyển giao, chuyển chặng, mock) mới áp luật trên.

**Ghi bằng chứng:** đánh giá dùng **bản lượt đầu** (trong giờ). Bản đã chữa sau đó vẫn lưu làm bằng chứng học, nhưng không dùng thay điểm. Nếu phát hiện chấm nhầm, ghi đính chính có lý do — không âm thầm sửa lịch sử.

### Giới hạn của AI — mục tham chiếu duy nhất

Phần này ghi **một lần** ở đây. Trong phiên học, chỉ nhắc lại ngắn khi thực sự cần — không bắt người học viết lại đoạn cảnh báo mỗi phiên.

| Việc | AI làm được | AI KHÔNG làm được |
|---|---|---|
| Nghe | Nhận xét nội dung transcript | Chấm âm, trọng âm, ngữ điệu, độ trôi chảy từ văn bản |
| Nói | Nhận xét nội dung nếu có ghi âm | Chấm chính xác như giám khảo IELTS |
| Đọc | Chấm đúng/sai, giải thích | — |
| Viết | Chấm theo tiêu chí, gợi ý sửa | Cho band điểm chính thức |

**Quy tắc ghi kết quả:**

- Không có audio/ghi âm → ghi `chưa đánh giá` cho kỹ năng đó. Không lấp bằng điểm kỹ năng khác.
- Điểm AI là **ước lượng**, kèm bằng chứng và phần không đánh giá được.
- Không hứa band. Không nói "bài này đạt 7.0".

**Không cần** lặp lại bảng này trong từng phiên. Chỉ nhắc khi: người học hỏi điểm, hoặc sắp ghi kết quả đánh giá.

## Khi không có audio

Nếu agent không xử lý được audio, hoặc người học không phát được media:

- Ghi rõ phần nghe/nói **chưa đánh giá**
- Cung cấp cách tự ghi âm để người học tự nghe lại
- Bố trí một bước đánh giá có audio sau
- **Không** tự điền điểm cho phần chưa kiểm

Nếu chỉ có transcript từ STT: có thể nhận xét nội dung/ngữ pháp của bản chép với mức tin cậy phù hợp, nhưng **không** chấm chi tiết âm, trọng âm hay độ trôi chảy từ văn bản đó.

## Nơi lưu bài — ba loại tách riêng

| Thư mục | Là gì | Ai ghi |
|---|---|---|
| `bai-luyen/` | **Đề phát hành** — bài luyện tự biên soạn, đọc và làm theo | Chương trình soạn; người học **không ghi vào** |
| `bai-lam/` | **Bài người học tạo** — câu trả lời, đoạn viết, bản ghi âm | Người học / mentor ghi thay |
| `dap-an/` | Đáp án và gợi ý | Chương trình soạn |

**Quy ước tên file trong `bai-lam/`:**

```
bai-lam/<mã phiên>/<ngày>-lan1.md
bai-lam/<mã phiên>/<ngày>-lan2.md      ← làm lại lần 2, KHÔNG ghi đè lần 1
```

Ví dụ: `bai-lam/01.3/2026-12-30-lan1.md`.

**Vì sao tách:** làm cùng một bài hai lần phải giữ được cả hai bản. Nếu ghi vào file đề trong `bai-luyen/`, lần 2 sẽ ghi đè lần 1 và mất bằng chứng tiến bộ.

Sổ đánh giá (`so-danh-gia/`) bổ sung lịch sử; `PHIEN-HOC.md` chỉ giữ trạng thái ngắn.

## Khóa chọn đáp án không thay thế thực hành

freeCodeCamp và các khóa tương tự phải đi kèm:

- nói (phát ngôn mới)
- viết mở (không chép mẫu)
- nhiệm vụ mới (không lặp bài đã làm)

## Dùng công cụ dịch/AI

Dạy dùng công cụ dịch/AI **có kiểm tra ý nghĩa**. Đồng thời có nhiệm vụ **không trợ giúp** để đo năng lực tự dùng. Ghi rõ điều kiện từng bài.

## Thứ tự ưu tiên khi quy tắc xung đột

Nếu một bài chuyên môn nói khác file này, áp theo thứ tự:

1. **File này (`tieng-anh/AGENTS.md`)** — quy tắc chung của môn
2. **Ghi chú mentor trong module** — chỉ được **thêm** chi tiết, không được **cấm** điều file này cho phép
3. **Câu chữ trong bài học**

Ví dụ: file này nói "không bắt buộc phải có lỗi"; một module ghi "phải nêu 3 điểm yếu" thì **áp file này** — đọc 3 như **tối đa**, không phải tối thiểu.

## Khi người học bí

Người học bí **hai lần** liên tiếp → đổi cách, không lặp câu hỏi:

1. Ví dụ khác, cụ thể hơn
2. Tình huống khác, gần việc thật của họ hơn
3. **Làm mẫu một câu tương tự** (không phải câu đang hỏi)
4. Chia nhỏ yêu cầu thành hai bước

**Khi người học xin mẫu đầy đủ hoặc lời giải:** đưa theo yêu cầu, ghi rõ **mức hỗ trợ đã dùng**, rồi giao một **biến thể mới** để kiểm lại. Bài có trợ giúp **không** dùng làm bằng chứng tự làm. Không hỏi vòng nhiều lần khi họ đã xin rõ.

**Ngoài chặng:** nếu người học chủ động hỏi nội dung chặng sau, trả lời ngắn và ghi rõ "ngoài chặng hiện tại" — không từ chối.

## Sửa phát âm — cấm đoán, không cấm giải thích

- **Cấm:** đoán lỗi phát âm từ văn bản/transcript. Không có audio thì không kết luận về âm.
- **Được:** dùng **chữ, IPA, mô tả khẩu hình** để giải thích một lỗi **đã thực sự nghe** trong bản ghi âm.

Không có ghi âm **không** có nghĩa người học phải dừng học. Vẫn học phần viết/đọc/nghe; chỉ đánh dấu phần nói **chưa đánh giá**.

## Khi không có gì để sửa

Một câu trả lời đúng **không bắt buộc** phải kèm một lỗi hay một phần "chưa đánh giá được" mới được chấp nhận.

Được phép ghi:

- "Không phát hiện lỗi trong phạm vi đã kiểm"
- "Phần này đúng, không cần sửa"
- "Chưa thấy vấn đề — nếu có sẽ ghi sau"

Không bịa lỗi để có nội dung nhận xét.

## Ghi tiến độ

Theo cơ chế chung ở `../AGENTS.md`, với ba nơi riêng của môn này:

- `tieng-anh/PHIEN-HOC.md` — trạng thái buổi đang làm
- `tieng-anh/PROGRESS.md` — tiến độ theo **mục tiêu và kỹ năng**, không chỉ theo bài
- `tieng-anh/so-danh-gia/` — điểm và nhận xét

**Trạng thái ban đầu: chưa đánh giá.** Không ghi bất kỳ mức CEFR nào cho tới khi có bằng chứng qua nhiều nhiệm vụ.

## Không tự cấp trình độ

Nhãn A1/A2/B1/B2 trong `LO-TRINH.md` mô tả **hướng phát triển**, không phải chứng nhận. Điều kiện chuyển chặng là **bằng chứng qua nhiều nhiệm vụ mới**, không phải số bài đã làm.

## Không tự đăng ký, không mua

Không tự tạo tài khoản, đăng ký khóa, mua sách hay cài ứng dụng thay người học. Nếu nguồn cần tài khoản, ghi rõ yêu cầu đó.

## Nguồn — ghi đúng trạng thái

Mỗi hoạt động nguồn ghi: mã ID, tiêu đề, URL thật, ngày kiểm tra, trình độ **do nguồn công bố** (không phải mentor tự đoán), vị trí dùng, điều kiện tài khoản/trả phí, trạng thái media.

Phân biệt rõ: đã soạn / đã review / đã kiểm đáp án / đã mở link / đã phát media / chưa kiểm.

Kiểm một bài mẫu **không** cho phép đánh dấu cả khóa đã kiểm chứng.
