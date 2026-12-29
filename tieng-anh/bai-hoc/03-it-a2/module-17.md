# Mô-đun 17 — Đọc hướng dẫn và tài liệu kỹ thuật ngắn

> Chặng 3 · Mô-đun 17 · 6 phiên
> Nguồn: S06; **tài liệu mẫu tự soạn** (xem ghi chú nguồn bên dưới)
> Trạng thái soạn: đã soạn đủ 6 phiên · đã review lời giải thích · media **chưa kiểm playback**

## Mục tiêu mô-đun

Sau 6 phiên, bạn có thể:

1. Nhận ra ba phần của một tài liệu hướng dẫn: *prerequisites*, *steps*, *warnings*
2. Đọc một hướng dẫn 5 bước và tóm tắt lại đúng thứ tự
3. Hiểu và dùng được câu điều kiện với *if*, *unless*, *provided*
4. Phân biệt *note*, *warning*, *caution* và mức độ quan trọng
5. Giải thích lại một đoạn tài liệu bằng lời mình, 5 câu
6. Đọc một tài liệu **mới** và giải thích 4 bước cho người khác

**Điều kiện qua mô-đun:** đọc một tài liệu kỹ thuật ngắn **chưa luyện** và giải thích lại 4 bước bằng lời mình, không chép nguyên văn.

## Kiến thức nền

Mô-đun này dựa trên:

- **Mô-đun 06** — giới từ nơi chốn, *there is / there are* (dùng khi đọc mô tả giao diện)
- **Mô-đun 09** — thời gian, thứ tự việc
- **Mô-đun 15** — hỏi lại khi tài liệu chưa rõ
- **Mô-đun 16** — từ vựng *environment*, *step*, *expected*

## Ghi chú nguồn — đọc trước

**S06** ([freeCodeCamp — A2 English for Developers](https://www.freecodecamp.org/learn/a2-english-for-developers)) có các hội thoại về đọc tài liệu, hướng dẫn cài đặt và trao đổi kỹ thuật. Dùng để luyện nghe và từ vựng.

**Các tài liệu mẫu trong mô-đun này là bài tự soạn của chương trình**, viết ngắn và đơn giản cho mục đích dạy đọc hiểu. Không phải trích từ tài liệu chính thức của sản phẩm nào, không phải hướng dẫn dùng thật. Không dùng chúng để cấu hình hệ thống thật.

**Vì sao phải tự soạn:** tài liệu kỹ thuật thật thường dài và nhiều thuật ngữ vượt mức A2. Bài tự soạn giữ được **cấu trúc thật** của tài liệu (prerequisites, steps, warnings) trong khi **ngôn ngữ** vẫn ở mức đo được. Đây là cách đơn giản hóa tình huống mà lộ trình yêu cầu.

**Không đánh giá kiến thức lập trình.** Đọc hiểu ở đây là hiểu **câu tiếng Anh**, không phải hiểu cơ chế hệ thống.

## Cách học mô-đun này

Mỗi phiên 30–40 phút. Làm theo thứ tự.

**Chuẩn bị:** mỗi phiên cần giấy và bút. Không tra từ điển trong lúc đọc lần đầu — đoán nghĩa từ ngữ cảnh trước, tra sau.

---

## Phiên 17.1 — Ba phần của một tài liệu hướng dẫn

**Thời lượng:** 35 phút

### Bước 1 — Ba phần (10 phút)

Hầu hết tài liệu hướng dẫn đều có ba phần, dù viết bằng ngôn ngữ nào:

| Phần | Tên tiếng Anh | Trả lời câu hỏi |
|---|---|---|
| Chuẩn bị | Prerequisites / Before you start | Cần có gì trước khi làm? |
| Các bước | Steps / Instructions | Làm gì, theo thứ tự nào? |
| Cảnh báo | Notes / Warnings | Cần tránh gì? |

Ba từ tín hiệu để nhận ra từng phần:

- *Before you start*, *You need*, *Make sure you have* → prerequisites
- *Step 1*, *First*, *Then*, *Next*, *Finally* → steps
- *Note:*, *Warning:*, *Caution:*, *Do not* → warnings

### Bước 2 — Đọc tài liệu mẫu (15 phút)

Tài liệu dưới đây là **bài tự soạn** cho mục đích học:

```
Before you start
You need a test account and the latest version of the app.
Make sure you have permission to change settings.

Steps
1. Open the settings page.
2. Click "Notifications".
3. Turn off "Email alerts".
4. Click "Save".
5. Check that the switch stays off after you reload the page.

Notes
Note: the change applies only to your own account.
Warning: do not turn off "Security alerts". You will not receive login warnings.
```

Đọc hai lần. Lần đầu đọc nhanh để biết cấu trúc. Lần hai đọc chậm.

### Bước 3 — Phân loại (10 phút)

Chép lại tài liệu trên thành ba cột trong `bai-lam/17.1/<ngày>-lan1.md`:

| Prerequisites | Steps | Warnings |
|---|---|---|
| | | |

Điền nội dung vào đúng cột. Sau đó trả lời 2 câu, mỗi câu một dòng:

1. Bạn cần gì trước khi bắt đầu?
2. Điều gì xảy ra nếu bạn tắt "Security alerts"?

### Sản phẩm cần nộp

- Bảng ba cột đã điền
- 2 câu trả lời

### Tiêu chí nhận xét

- Phân đúng ba phần, không lẫn
- Nhận ra *Note* và *Warning* khác mức độ
- Câu trả lời 2 nêu đúng hậu quả
- Không cần dịch toàn bộ — chỉ cần hiểu đúng

**Cách kiểm (đáp án nằm ngay trong bài đọc — đây là bài nhận diện, không phải bài kiểm độc lập):**

| Cột | Phải có |
|---|---|
| Prerequisites | 2 dòng: *a test account and the latest version of the app* · *permission to change settings* |
| Steps | 5 dòng, đúng thứ tự 1→5 |
| Warnings | 2 dòng: *Note: the change applies only to your own account* · *Warning: do not turn off Security alerts* |

Vì đáp án nằm trong bài, **đừng coi bài này là bằng chứng đọc hiểu độc lập**. Nó là bài **nhận diện cấu trúc**. Bằng chứng đọc hiểu thật nằm ở 17.2 (làm theo hướng dẫn) và 17.5 (giải thích lại).

---

## Phiên 17.2 — Đọc và làm theo hướng dẫn 5 bước

**Thời lượng:** 40 phút

### Bước 1 — Đọc hướng dẫn (15 phút)

Tài liệu dưới đây là **bài tự soạn** cho mục đích học:

```
How to create a test user

Before you start
You need an admin account.

Steps
1. Log in with your admin account.
2. Open the "Users" page.
3. Click "Add user" and fill in the email address.
4. Choose the role "Tester" from the list.
5. Click "Create" and check that the new user appears in the table.

Notes
Note: the new user receives an email with a temporary password.
Warning: if you choose the role "Admin" by mistake, the new user can change all settings.
```

Đọc một lần, không tra từ. Ghi ra giấy 3 từ bạn chưa chắc nghĩa.

### Bước 2 — Tóm tắt 5 bước bằng lời mình (20 phút)

Viết lại **5 bước** bằng tiếng Anh, **không chép nguyên văn**. Mỗi bước một câu ngắn, bắt đầu bằng động từ.

> **Được gộp bước.** Bước 3 trong tài liệu gốc (*click "Add user" and fill in the email*) và bước 4 (*choose the role*) có thể gộp thành một bước nếu bạn viết *Add a user with the Tester role and an email address* — miễn **đủ 5 thao tác**: mở trang Users · bấm Add user · nhập email · chọn role · bấm Create. Ghi rõ nếu bạn gộp.

Sau đó tra 3 từ đã ghi ở Bước 1 và ghi nghĩa vào cạnh.

Viết vào `bai-lam/17.2/<ngày>-lan1.md`.

### Bước 3 — Kiểm lại (5 phút)

So bản tóm tắt với tài liệu gốc. Đánh dấu bước nào bạn làm sai thứ tự.

### Sản phẩm cần nộp

- 5 bước tóm tắt bằng lời mình
- 3 từ mới + nghĩa

### Tiêu chí nhận xét

- Đủ 5 bước, đúng thứ tự
- Không chép nguyên câu trong tài liệu
- Mỗi bước bắt đầu bằng động từ
- Hiểu đúng bước 4 (chọn role) — đây là bước dễ đọc sai nhất
- 3 từ mới có nghĩa đúng theo ngữ cảnh

### Biến thể kiểm tra chuyển giao

Viết lại 5 bước đó cho **một người không biết tiếng Anh**, dùng tiếng Việt, và ghi chú bước nào khó dịch nhất.

---

## Phiên 17.3 — Câu điều kiện với *if*, *unless*, *provided*

**Thời lượng:** 40 phút

### Bước 1 — Ba từ, ba nghĩa (12 phút)

| Từ | Nghĩa | Ví dụ |
|---|---|---|
| if | nếu | *If the build fails, check the logs.* |
| unless | trừ khi, nếu không | *The app will not start unless you run the setup first.* |
| provided (that) | với điều kiện là | *You can deploy today, provided that the tests pass.* |

**Cấu trúc cần dùng ở chặng này:**

```
If/Unless/Provided + hiện tại đơn , (will / can / must + V)  hoặc  (mệnh lệnh)  hoặc  (hiện tại đơn)
```

Ví dụ: *If the test fails, you **must** tell the team.* · *If the test fails, **tell** the team.*

Không dùng *would* hay *had* trong câu điều kiện ở mô-đun này.

### Bước 2 — *Unless* mang nghĩa "trừ khi" (8 phút)

*Unless* = "trừ khi / nếu không". **Mệnh đề sau *unless* đã mang nghĩa phủ định**, nên **thường** không cần *not*:

| Câu | Nghĩa | Ghi chú |
|---|---|---|
| *Unless you save the file, the change is lost.* | Nếu bạn **không** lưu, thay đổi mất | Dạng chuẩn, hay gặp nhất |
| *You cannot log in unless you confirm your email.* | Bạn không đăng nhập được **trừ khi** xác nhận email | Dạng chuẩn |

**Nhưng `unless + not` không bị cấm tuyệt đối.** Có câu cần phủ định để đúng nghĩa:

```
Keep the current setup unless it doesn't meet the new requirement.
```

Nghĩa: giữ nguyên **trừ khi** nó **không** đáp ứng yêu cầu mới. Bỏ *not* sẽ thành "trừ khi nó đáp ứng" — **đảo nghĩa**. Vì vậy đừng xóa *not* một cách máy móc; hãy đọc **nghĩa của cả hai mệnh đề**.

Lỗi thật cần sửa là **phủ định thừa làm đảo nghĩa**, ví dụ *Unless you don't save the file…* khi ý muốn nói "nếu bạn không lưu".

**Mệnh đề chính không chỉ có *will/can/must*.** Ba dạng đều đúng và bài này dùng cả ba:

| Dạng mệnh đề chính | Ví dụ |
|---|---|
| *will / can / must* + V | *If the build fails, you **must** check the logs.* |
| **Mệnh lệnh** (V nguyên mẫu) | *If the build fails, **check** the logs.* |
| **Hiện tại đơn** (sự thật chung) | *If the tests pass, the build **goes** to staging.* |

### Bước 3 — Viết 8 câu (20 phút)

Viết 8 câu điều kiện về công việc IT. Yêu cầu:

- 4 câu dùng *if*
- 2 câu dùng *unless*
- 2 câu dùng *provided that*

Mỗi câu nêu một điều kiện và một việc cần làm. Viết vào `bai-lam/17.3/<ngày>-lan1.md`.

**Đa dạng mệnh đề chính:** dùng ít nhất **hai** trong ba dạng ở bảng trên (will/can/must · mệnh lệnh · hiện tại đơn).

### Sản phẩm cần nộp

- 8 câu điều kiện

### Tiêu chí nhận xét

- Đủ 8 câu, đúng tỉ lệ 4/2/2
- Mệnh đề *if/unless/provided* dùng hiện tại đơn
- Mệnh đề chính thuộc một trong ba dạng đã học
- **Nghĩa hai mệnh đề khớp nhau** — đây là tiêu chí chính, quan trọng hơn việc có hay không có *not* sau *unless*
- Không dùng *would* hay *had* + V3 (ngoài phạm vi mô-đun này)

### Biến thể kiểm tra chuyển giao

Viết lại 2 câu dùng *if* thành câu dùng *unless* mà **nghĩa không đổi**.

Ví dụ: *If you don't confirm your email, you cannot log in.* → *You cannot log in unless you confirm your email.*

---

## Phiên 17.4 — Từ cảnh báo: *note*, *warning*, *caution*

**Thời lượng:** 35 phút

### Bước 1 — Ba mức độ (10 phút)

| Từ | Mức độ | Nghĩa | Dấu hiệu |
|---|---|---|---|
| Note | thấp | thông tin thêm, không bắt buộc | Không làm theo vẫn chạy được |
| Caution | trung bình | có thể gây lỗi hoặc mất dữ liệu nhỏ | Làm sai thì phải sửa lại |
| Warning | cao | có thể mất dữ liệu, mất quyền, hoặc hỏng hệ thống | Làm sai thì hậu quả khó lấy lại |

Ba từ này **không** thay thế nhau trong tài liệu đang luyện. Nhưng **thứ tự Note < Caution < Warning là quy ước của bài này**, không phải chuẩn chung cho mọi công ty.

Thực tế: nhiều tài liệu dùng *Note* cho mọi ghi chú, *Warning* cho mọi cảnh báo, và **không dùng** *Caution*; một số lại đặt *Caution* nặng hơn *Warning*. Khi đọc tài liệu thật, **đọc định nghĩa của chính tài liệu đó** thay vì áp bảng này.

Bài luyện dùng thứ tự trên để bạn có một hệ quy chiếu nhất quán — ghi rõ điều đó khi báo cáo kết quả.

### Bước 2 — Đọc 6 cảnh báo và xếp mức (15 phút)

Sáu câu dưới đây. Với mỗi câu, ghi mức (Note / Caution / Warning) và lý do một dòng.

> **Lưu ý về bài này:** mỗi câu **đã có sẵn nhãn** ở đầu (*Note:*, *Warning:*, *Caution:*). Vì vậy đây là bài **nhận diện nhãn**, không phải bài phân loại độc lập. Đừng coi kết quả 6/6 là bằng chứng bạn tự phân loại được. Bước 3 (tự viết 2 cảnh báo) mới là phần đo kỹ năng đó.

1. *Note: this setting is saved for your account only.*
2. *Warning: this action deletes all test data permanently.*
3. *Caution: the page may reload and you will lose your changes.*
4. *Note: the report is also available in CSV format.*
5. *Warning: do not share this token with anyone.*
6. *Caution: the import may take several minutes.*

Viết vào `bai-lam/17.4/<ngày>-lan1.md`.

### Bước 3 — Viết 2 cảnh báo của bạn (10 phút)

Viết 2 cảnh báo tiếng Anh cho một việc bạn biết rõ trong công việc:

- một **Note** (thông tin thêm)
- một **Warning** (hậu quả nặng)

Mỗi cảnh báo một câu, mở đầu đúng từ.

### Sản phẩm cần nộp

- 6 câu đã xếp mức + lý do
- 2 cảnh báo tự viết

### Tiêu chí nhận xét

- Xếp đúng mức ít nhất 5/6 **theo quy ước của bài này** — bài này nhãn có sẵn nên đây là kiểm nhận diện, không phải kiểm phân loại độc lập
- Lý do dựa vào **hậu quả**, không dựa vào độ dài câu
- Cảnh báo tự viết dùng đúng từ mở đầu
- Không dùng *Warning* cho việc nhỏ
- Nếu bạn xếp khác vì tài liệu công ty bạn quy ước khác: **vẫn tính đúng** nếu bạn nêu được quy ước đó

---

## Phiên 17.5 — Giải thích lại bằng lời mình

**Thời lượng:** 40 phút

> **Cần audio:** phiên này có phần ghi âm để nhận xét nói.

### Bước 1 — Chọn tài liệu (5 phút)

Chọn **một** trong hai:

- **(a)** Tài liệu mẫu ở phiên 17.2 (tạo test user)
- **(b)** Một đoạn hướng dẫn ngắn **bằng tiếng Anh** trong công việc thật của bạn — chỉ 5–8 bước, không có thông tin nội bộ nhạy cảm

### Bước 2 — Viết 5 câu giải thích (20 phút)

Viết 5 câu giải thích tài liệu đó cho một đồng nghiệp mới, **không chép nguyên văn**. Năm câu cần có:

1. Tài liệu này dùng để làm gì
2. Cần chuẩn bị gì trước
3. Bước đầu tiên là gì
4. Một điều cần chú ý (dùng *if* hoặc *unless*)
5. Cảnh báo quan trọng nhất

Viết vào `bai-lam/17.5/<ngày>-lan1.md`.

### Bước 3 — Nói và ghi âm (15 phút)

Nói 5 câu đó **không nhìn giấy**. Ghi âm.

Nghe lại. Ghi ra giấy: chỗ nào bạn phải dừng vì quên từ.

### Sản phẩm cần nộp

- 5 câu viết
- Bản ghi âm nói không nhìn giấy

### Tiêu chí nhận xét

- Đủ 5 ý, đúng thứ tự
- Không chép nguyên câu trong tài liệu gốc
- Có ít nhất một câu điều kiện dùng đúng cấu trúc
- Nói liên tục, không đọc nguyên văn bản viết
- Không cần phát âm hoàn hảo; chỉ ghi lỗi phát âm khi có audio

### Biến thể kiểm tra chuyển giao

Giải thích lại **cùng tài liệu** cho một người **không làm IT** — dùng từ đơn giản hơn, tránh thuật ngữ. 5 câu.

---

## Phiên 17.6 — Ôn và kiểm tra chuyển giao

**Thời lượng:** 40 phút

### Phần 1 — Ôn nhanh (10 phút)

Không nhìn tài liệu:

1. Kể ba phần của một tài liệu hướng dẫn
2. Nói *unless* khác *if* thế nào
3. Xếp ba từ *note / caution / warning* theo mức độ
4. Nói cấu trúc câu điều kiện đã học ở chặng này

### Phần 2 — Kiểm tra chuyển giao (25 phút)

**Tài liệu mới — chưa luyện ở phiên nào.** Đây là **bài tự soạn**:

```
How to reset a test database

Before you start
You need access to the test server.
Make sure no one else is testing at the same time.

Steps
1. Open the admin panel on the test server.
2. Click "Database" and choose "Reset".
3. Type the word RESET to confirm.
4. Wait until the status shows "Ready".
5. Run the sample data script.

Notes
Note: the reset takes about two minutes.
Caution: any test data you created today will be deleted.
Warning: never run this on the production server.
```

Đọc tài liệu trên. Sau đó viết **5 câu** giải thích lại **5 thao tác** cho đồng nghiệp, bằng lời mình, không chép nguyên văn.

**Được gộp hai thao tác vào một câu** nếu chúng liền nhau và cùng một việc (ví dụ *"open the admin panel and click Database"*) — miễn **đủ 5 thao tác**: mở admin panel · chọn Database → Reset · gõ RESET · chờ "Ready" · chạy script dữ liệu mẫu. Ghi rõ nếu bạn gộp.

Viết vào `bai-lam/17.6/<ngày>-lan1.md`.

### Phần 3 — Tự đánh giá (5 phút)

Ghi vào `so-danh-gia/module-17.md`:

| Tiêu chí | Đạt / Chưa đạt | Bằng chứng |
|---|---|---|
| Nhận ra 3 phần tài liệu | | |
| Tóm tắt 5 bước đúng thứ tự | | |
| Viết 8 câu điều kiện | | |
| Phân biệt note/caution/warning | | |
| Giải thích lại 5 câu, có ghi âm | | (ghi "chưa đánh giá" nếu không có ghi âm) |
| Giải thích đủ 5 thao tác từ tài liệu mới | | |

### Sản phẩm cần nộp

- 4 câu trả lời ôn nhanh viết ra giấy
- 5 câu giải thích lại **5 thao tác** từ tài liệu mới (được gộp, miễn đủ 5 thao tác)
- Bảng tự đánh giá đã điền

### Tiêu chí nhận xét

- Đủ 4 câu ôn nhanh
- Giải thích đúng thứ tự, **đủ 5 thao tác** (kể cả khi gộp hai thao tác vào một câu)
- Không chép nguyên văn tài liệu
- Bảng tự đánh giá có bằng chứng cho từng dòng

### Điều kiện qua mô-đun 17

- Đọc tài liệu **chưa luyện** và giải thích lại đúng **5 thao tác**
- Không chép nguyên văn
- Dùng đúng cấu trúc điều kiện đã học
- Phân biệt được mức độ ba từ cảnh báo

Nếu không có audio, ghi rõ phần nói **chưa đánh giá** — không đánh dấu hoàn thành phần đó.

---

## Ghi chú cho mentor

- **Không đánh giá kiến thức lập trình.** Người học không cần biết "reset database" hoạt động thế nào. Chỉ cần hiểu câu tiếng Anh và diễn đạt lại được.
- **Tài liệu mẫu là bài tự soạn.** Khi báo cáo, ghi rõ "tài liệu mẫu tự soạn", không ghi là lấy từ nguồn chính thức nào.
- **Lỗi cần sửa trước:**
  - *unless* + *not*
  - dùng *would* hoặc *had* + V3 trong câu điều kiện (ngoài phạm vi chặng này)
  - chép nguyên văn thay vì diễn đạt lại
  - nhầm *note* với *warning* khi hậu quả nặng
- **Không sửa:** chọn *provided* hay *provided that*; đổi thứ tự 5 bước nếu logic vẫn đúng; dùng *click* hay *press*.
- Nếu người học chép nguyên văn ở 17.5 hoặc 17.6: yêu cầu làm lại, nhắc rằng mục tiêu là **nói được bằng lời mình**, không phải dịch.
- Nếu người học đọc chậm: cho thêm thời gian, không tính vào điểm. Đọc chậm không phải lỗi ngôn ngữ.
- Không đưa câu điều kiện loại 2, loại 3 hay đảo ngữ vào bài sửa — ngoài phạm vi chặng 3.
- Không yêu cầu người học cấu hình hay chạy thử hệ thống thật theo tài liệu mẫu.
