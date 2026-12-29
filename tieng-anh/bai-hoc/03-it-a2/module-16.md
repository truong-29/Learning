# Mô-đun 16 — Mô tả lỗi, kết quả mong đợi và thực tế

> Chặng 3 · Mô-đun 16 · 6 phiên
> Nguồn: S06; **mẫu báo lỗi và đề bài tự soạn** (xem ghi chú nguồn bên dưới)
> Trạng thái soạn: đã soạn đủ 6 phiên · đã review lời giải thích · media **chưa kiểm playback**

## Mục tiêu mô-đun

Sau 6 phiên, bạn có thể:

1. Dùng đúng 12 từ chỉ lỗi: *bug, error, crash, fail, expected, actual*…
2. Mô tả hiện tượng lỗi trong 5 câu rõ ràng
3. Viết 5 cặp câu **mong đợi / thực tế**
4. Viết 4 bước tái hiện lỗi (*steps to reproduce*)
5. Viết một báo lỗi hoàn chỉnh có cấu trúc
6. Viết báo lỗi mới từ một mô tả ngắn cho trước

**Điều kiện qua mô-đun:** viết được báo lỗi hoàn chỉnh từ một mô tả ngắn **chưa luyện**, có đủ 4 phần: hiện tượng, các bước tái hiện, mong đợi, thực tế.

## Kiến thức nền

Mô-đun này dựa trên:

- **Mô-đun 04** — mạo từ *a/an/the* khi nói về một lỗi cụ thể
- **Mô-đun 08** — quá khứ đơn để kể việc đã xảy ra
- **Mô-đun 11** — cấu trúc văn bản ngắn có tiêu đề và các mục
- **Mô-đun 14** — từ vựng *ticket*, *task*, *build*, *test*
- **Mô-đun 15** — hỏi lại khi thông tin chưa đủ

## Ghi chú nguồn — đọc trước

**S06** ([freeCodeCamp — A2 English for Developers](https://www.freecodecamp.org/learn/a2-english-for-developers)) có các hội thoại về báo lỗi và trao đổi kỹ thuật. Đây là nguồn chuyên môn chính cho từ vựng của mô-đun.

**Mẫu báo lỗi trong mô-đun này là bài luyện công việc do chương trình tự soạn**, không phải bài tập lấy từ S06 hay bất kỳ nguồn nào khác. Cấu trúc *steps to reproduce / expected / actual* là quy ước phổ biến trong công việc kiểm thử, được biên soạn lại cho mục đích dạy tiếng Anh. Các tình huống lỗi trong bài đều là **tình huống mô phỏng**, không lấy từ hệ thống thật của ai.

**Không đánh giá kiến thức lập trình.** Mô-đun này chấm **cách viết**, không chấm chẩn đoán kỹ thuật. Nếu người học viết "the button does not work" mà nguyên nhân thật là lỗi API, đó **không** phải lỗi tiếng Anh.

## Cách học mô-đun này

Mỗi phiên 30–40 phút. Làm theo thứ tự. Đừng bỏ phiên 16.5 — đó là phiên ráp toàn bộ.

---

## Phiên 16.1 — Mười hai từ chỉ lỗi

**Thời lượng:** 35 phút

### Bước 1 — Bảng từ (12 phút)

| Từ | Nghĩa | Ví dụ dùng |
|---|---|---|
| bug | lỗi phần mềm | *I found a bug in the login page.* |
| error | lỗi, thông báo lỗi | *The page shows an error.* |
| crash | bị sập | *The app crashes when I upload a file.* |
| fail | thất bại | *The build fails on the test server.* |
| freeze | bị treo, đứng hình | *The screen freezes for ten seconds.* |
| expected | mong đợi | *Expected: the order is saved.* |
| actual | thực tế | *Actual: the page reloads and the order is lost.* |
| reproduce | tái hiện | *I can reproduce it every time.* |
| step | bước | *Step 1: open the settings page.* |
| environment | môi trường | *Environment: Chrome on Windows.* |
| severity | mức độ nghiêm trọng | *Severity: high.* |
| workaround | cách xử lý tạm | *Workaround: use the old form.* |

Chú ý phát âm: *error* /ˈer.ər/ — trọng âm **âm đầu**; *reproduce* /ˌriː.prəˈdjuːs/ (UK) · /ˌriː.prəˈduːs/ (US) — trọng âm **âm cuối**, âm tiết thứ ba.

> Đừng đọc *reproduce* thành "ri-PRO-duce". Dấu ˈ trong IPA đứng ngay trước /djuːs/, tức là âm cuối mới là âm mạnh.

### Bước 2 — Phân biệt cặp dễ lẫn (8 phút)

| Cặp | Khác nhau |
|---|---|
| *bug* / *error* | *bug* là lỗi trong phần mềm; *error* là thông báo hoặc trạng thái lỗi người dùng thấy |
| *crash* / *freeze* | *crash* là tắt hẳn; *freeze* là treo nhưng chưa tắt |
| *fail* / *crash* | *fail* là không hoàn thành; *crash* là dừng đột ngột |

Đọc to 3 cặp. Không cần thuộc định nghĩa — chỉ cần biết chọn từ nào.

### Bước 3 — Điền từ vào 12 câu (15 phút)

Mười hai câu dưới đây, mỗi câu thiếu một từ trong bảng. Viết từ cần điền.

1. I can ___ the problem on my laptop.
2. The app ___ when I open the camera.
3. ___: the total price is 100,000 VND.
4. ___: the total price is 90,000 VND.
5. The build ___ because one test is red.
6. Please write the ___ to reproduce.
7. ___ 2: click the "Save" button.
8. This bug only happens in one ___.
9. I set the ___ to high because users cannot log in.
10. As a ___, you can use the old page.
11. The screen ___ for five seconds, then it works again.
12. The page shows an ___ in red.

Viết vào `bai-lam/16.1/<ngày>-lan1.md`.

### Sản phẩm cần nộp

- 12 câu đã điền từ

### Tiêu chí nhận xét

- Đúng ít nhất 9/12
- Phân biệt được *crash* và *freeze* ở câu 2 và câu 11
- Phân biệt được *expected* và *actual* ở câu 3 và câu 4

### Biến thể kiểm tra chuyển giao

Viết 3 câu **mới** nói về một lỗi bạn từng gặp. Mỗi câu dùng **một** từ trong bảng từ vựng — **được dùng lại** từ đã xuất hiện ở 12 câu trên (bảng chỉ có 12 từ, không đủ để bắt buộc 3 từ mới).

Gợi ý: chọn 3 từ **khác nhau** trong bảng và đặt vào ngữ cảnh **mới** của bạn. Đó mới là bằng chứng dùng được từ, không phải đếm từ chưa xuất hiện.

---

## Phiên 16.2 — Mô tả hiện tượng lỗi

**Thời lượng:** 35 phút

### Bước 1 — Ba phần của một câu mô tả lỗi (10 phút)

Một câu mô tả lỗi tốt thường có ba phần:

```
[khi nào / ở đâu] + [hành động gì] + [kết quả sai là gì]
```

Ví dụ mẫu — không chép:

```
On the checkout page, when I click "Pay" twice, the order is created two times.
```

Ba lỗi hay gặp khi mô tả:

| Lỗi | Ví dụ sai | Vì sao sai |
|---|---|---|
| Quá chung | *The page is broken.* | Người đọc không biết hỏng ở đâu |
| Thiếu điều kiện | *It crashes.* | Không biết khi nào |
| Lẫn nguyên nhân | *The API returns null so the page crashes.* | Báo lỗi không cần chẩn đoán |

### Bước 2 — Viết 5 câu mô tả (20 phút)

Năm tình huống mô phỏng dưới đây. Với mỗi tình huống, viết **một** câu mô tả hiện tượng theo khung ở Bước 1.

1. Nút "Submit" không phản hồi khi bấm trên điện thoại
2. Trang danh sách đơn hàng hiện ô trống thay vì tên khách
3. Ứng dụng tự đăng xuất sau khoảng 5 phút không dùng
4. Tệp tải lên 20 MB báo lỗi, tệp 2 MB thì được
5. Ô tìm kiếm trả về kết quả của hôm qua thay vì hôm nay

Viết vào `bai-lam/16.2/<ngày>-lan1.md`.

### Bước 3 — Tự kiểm (5 phút)

Đọc 5 câu. Với mỗi câu, gạch chân phần điều kiện. Câu nào không có phần điều kiện thì viết lại.

### Sản phẩm cần nộp

- 5 câu mô tả hiện tượng, có gạch chân phần điều kiện

### Tiêu chí nhận xét

- Mỗi câu có đủ ba phần
- Không câu nào quá chung kiểu *it does not work*
- Không đưa nguyên nhân kỹ thuật vào câu mô tả
- Dùng đúng *when*, *after*, *on* + tên trang

### Biến thể kiểm tra chuyển giao

Mô tả một lỗi **bạn từng gặp khi dùng phần mềm** (không phải lỗi trong code của bạn) bằng 1 câu đủ ba phần.

---

## Phiên 16.3 — Mong đợi và thực tế

**Thời lượng:** 35 phút

### Bước 1 — Cặp câu chuẩn (10 phút)

```
Expected: the form shows a success message.
Actual: the form shows the same page again, and the data is lost.
```

Hai điểm cần chú ý:

- **Expected** mô tả điều **đúng ra** phải xảy ra — dùng hiện tại đơn
- **Actual** mô tả điều **quan sát được** — thường dùng hiện tại đơn, **nhưng quá khứ cũng đúng** khi bạn đang kể một lần kiểm thử cụ thể

**Đừng suy tình trạng bug từ thì:**

```
Actual: the app crashes when I click Save.        ← hành vi lặp lại, hiện tại đơn
Actual: the app crashed when I clicked Save at 10:15 today.  ← một lần quan sát, quá khứ đơn
```

Cả hai đều đúng. Câu thứ hai **không** có nghĩa "bug đã được sửa" — nó chỉ nói bạn thấy hiện tượng đó lúc 10:15. Nếu muốn nói bug đã hết, phải nói rõ: *This is fixed in build 42.*

Chọn thì theo **điều bạn muốn nói**: hành vi tái hiện (hiện tại đơn) hay một lần quan sát (quá khứ đơn).

### Bước 2 — Viết 5 cặp câu (20 phút)

Năm tình huống. Với mỗi tình huống, viết một cặp **Expected / Actual**.

1. Đăng nhập bằng mật khẩu sai — đúng ra phải báo "sai mật khẩu", thực tế là trang trắng
2. Lọc đơn hàng theo ngày — đúng ra chỉ hiện đơn trong ngày, thực tế hiện tất cả
3. Xoá một task — đúng ra task biến mất, thực tế task vẫn còn sau khi tải lại
4. Nhập số điện thoại có chữ — đúng ra báo lỗi định dạng, thực tế lưu được
5. In hoá đơn — đúng ra hiện hộp thoại in, thực tế không có gì xảy ra

Viết vào `bai-lam/16.3/<ngày>-lan1.md`, dạng bảng hai cột.

### Bước 3 — Đổi một cặp thành câu văn (5 phút)

Chọn 1 trong 5 cặp, viết lại thành **một đoạn hai câu liền** không dùng nhãn *Expected/Actual*, chỉ dùng *should* và *but*.

### Sản phẩm cần nộp

- 5 cặp Expected / Actual
- 1 đoạn viết lại không dùng nhãn

### Tiêu chí nhận xét

- Đủ 5 cặp, mỗi cặp nói về **cùng một** hành động
- Mỗi vế dùng thì **nhất quán với điều muốn nói**: hành vi tái hiện → hiện tại đơn; một lần quan sát → quá khứ đơn
- Cặp câu phân biệt rõ đúng/sai, không lặp lại cùng một câu
- Đoạn viết lại dùng đúng *should* cho mong đợi

---

## Phiên 16.4 — Bốn bước tái hiện

**Thời lượng:** 40 phút

### Bước 1 — Vì sao cần steps to reproduce (8 phút)

Người sửa lỗi cần làm lại được đúng lỗi đó. Nếu không làm lại được, họ không sửa được.

Bốn bước tốt có đặc điểm:

- bắt đầu từ trạng thái rõ ràng (*logged in as a normal user*)
- mỗi bước **một** hành động
- có dữ liệu cụ thể (*email a@test.com*, không phải *some email*)
- bước cuối là bước **nhìn thấy** lỗi

### Bước 2 — Xem mẫu (7 phút)

Mẫu dưới đây là **mẫu của bài luyện**, viết cho mục đích dạy tiếng Anh:

```
Steps to reproduce:
1. Log in as a normal user.
2. Open the checkout page.
3. Add one item to the cart.
4. Click the "Pay" button twice quickly.
5. Open the order list.
```

Chú ý: mỗi bước bắt đầu bằng **động từ nguyên mẫu** (*log in*, *open*, *add*, *click*). Không dùng *I* hay *you*.

> **Mẫu này đã tách bước 2 thành hai bước.** Bản cũ gộp *"open the checkout page and add one item"* — hai thao tác trong một bước, trái với quy tắc "mỗi bước một hành động". Nếu bạn đã viết bước gộp như vậy, đó vẫn là **góp ý phong cách**, không phải lỗi ngữ pháp: người đọc vẫn làm theo được. Ghi rõ "bước gộp 2 thao tác".

### Bước 3 — Viết 4 bước cho 2 tình huống (25 phút)

Chọn **hai** trong ba tình huống dưới đây. Với mỗi tình huống, viết 4 bước tái hiện.

1. Lỗi: sau khi đổi ảnh đại diện, ảnh cũ vẫn hiện ở trang hồ sơ
2. Lỗi: nút "Xoá" trên một dòng trong bảng xoá **dòng đầu tiên** thay vì dòng được chọn
3. Lỗi: sau khi đổi ngôn ngữ sang tiếng Anh, menu vẫn hiện tiếng Việt cho tới khi tải lại trang

Viết vào `bai-lam/16.4/<ngày>-lan1.md`.

### Sản phẩm cần nộp

- 2 bộ × 4 bước tái hiện

### Tiêu chí nhận xét

- Mỗi bước một hành động
- Bắt đầu bằng động từ nguyên mẫu, không dùng *I/you*
- Có ít nhất một dữ liệu cụ thể trong mỗi bộ
- Bước cuối là bước nhìn thấy lỗi
- Người khác đọc 4 bước và làm lại được

### Biến thể kiểm tra chuyển giao

Viết 4 bước tái hiện cho tình huống **còn lại** trong ba tình huống trên (tình huống bạn chưa chọn).

---

## Phiên 16.5 — Viết báo lỗi hoàn chỉnh

**Thời lượng:** 40 phút

### Bước 1 — Mẫu báo lỗi có cấu trúc (10 phút)

> **Đây là mẫu tự soạn của chương trình** cho mục đích luyện viết, không phải mẫu chính thức của công cụ nào. Bạn có thể đổi thứ tự mục cho khớp công cụ quản lý ticket công ty bạn dùng, miễn giữ đủ thông tin.

```
Title: <short, one line, says what is wrong>

Environment:
- Browser / app version:
- Account type:
- Device:

Steps to reproduce:
1.
2.
3.
4.

Expected:
<what should happen>

Actual:
<what happens now>

Severity: <low / medium / high>
Frequency: <always / sometimes / once>

Extra notes:
<anything else, screenshot name, workaround>
```

**Bảy mục**, không mục nào bỏ trống. Nếu không biết, ghi *unknown* — đừng bỏ trống.

| # | Mục | Ghi chú |
|---:|---|---|
| 1 | Title | |
| 2 | Environment (3 dòng con) | 3 dòng con **không tính** là 3 mục riêng |
| 3 | Steps to reproduce | |
| 4 | Expected | |
| 5 | Actual | |
| 6 | Severity | |
| 7 | Frequency | |
| 8 | Extra notes | **tùy chọn** — có thể để trống |

Vì vậy: **7 mục bắt buộc + 1 mục tùy chọn**. Nếu bạn đếm thành 8 mục bắt buộc thì sẽ chấm oan; nếu đếm thành 6 thì thiếu Frequency.

### Bước 2 — Đọc mẫu đã điền (5 phút)

Mẫu dưới đây **đã điền đủ**, viết cho mục đích dạy tiếng Anh:

```
Title: Pay button creates two orders when clicked twice

Environment:
- Browser / app version: Chrome 120, web app 2.4.1
- Account type: normal user
- Device: Windows laptop

Steps to reproduce:
1. Log in as a normal user.
2. Add one item to the cart.
3. Open the checkout page.
4. Click the "Pay" button twice quickly.
5. Open the order list.

Expected:
One order is created.

Actual:
Two orders are created with the same items.

Severity: high
Frequency: always

Extra notes:
The second click is possible while the loading icon is shown.
```

### Bước 3 — Viết báo lỗi của bạn (25 phút)

Chọn **một** tình huống:

- **(a)** Một lỗi bạn thật sự gặp ở sản phẩm bạn dùng hằng ngày (không phải hệ thống nội bộ của công ty)
- **(b)** Tình huống mô phỏng: *ô tìm kiếm ở trang sản phẩm trả về kết quả của lần tìm trước, khi bạn xoá hết chữ và bấm tìm lại*

Điền đủ 7 mục bắt buộc vào `bai-lam/16.5/<ngày>-lan1.md`.

### Sản phẩm cần nộp

- Một báo lỗi hoàn chỉnh, đủ 7 mục

### Tiêu chí nhận xét

- Đủ **7 mục bắt buộc**, không mục nào trống (*Extra notes* được để trống)
- Title một dòng, nói rõ lỗi là gì
- Steps to reproduce làm lại được
- Expected và Actual nói về **cùng một** hành động
- Severity và Frequency có lý do hợp lý (không cần đúng tuyệt đối)
- Thuật ngữ đúng: *bug*, *reproduce*, *expected*, *actual*, *severity*

### Biến thể kiểm tra chuyển giao

Đưa báo lỗi của bạn cho một người khác (hoặc tự đọc sau 1 giờ) và hỏi: "Bạn làm lại được lỗi này không?" Nếu họ phải hỏi thêm, sửa lại bước còn thiếu và ghi chú vào file.

---

## Phiên 16.6 — Ôn và kiểm tra chuyển giao

**Thời lượng:** 40 phút

### Phần 1 — Ôn nhanh (10 phút)

Không nhìn tài liệu:

1. Kể 6 từ chỉ lỗi
2. Nói cặp *Expected / Actual* cho một lỗi bạn nhớ
3. Nói bốn đặc điểm của một bộ steps to reproduce tốt
4. Kể 7 mục **bắt buộc** của báo lỗi (và nói mục nào tùy chọn)

### Phần 2 — Kiểm tra chuyển giao (25 phút)

**Tình huống mới — chưa luyện ở phiên nào:**

> Trên trang quản lý task, khi một task được gán cho hai người, tên người thứ hai không hiện. Tên chỉ hiện sau khi tải lại trang. Lỗi xảy ra mọi lần. Bạn gặp trên Chrome, tài khoản PM.

Viết một báo lỗi hoàn chỉnh từ mô tả trên, đủ 7 mục. Tự nghĩ các bước tái hiện — mô tả trên **không** cho sẵn các bước.

Viết vào `bai-lam/16.6/<ngày>-lan1.md`.

### Phần 3 — Tự đánh giá (5 phút)

Ghi vào `so-danh-gia/module-16.md`:

| Tiêu chí | Đạt / Chưa đạt | Bằng chứng |
|---|---|---|
| Dùng đúng 12 từ chỉ lỗi | | |
| Mô tả hiện tượng 5 câu | | |
| Viết 5 cặp Expected / Actual | | |
| Viết 4 bước tái hiện | | |
| Viết báo lỗi đủ 7 mục | | |
| Viết báo lỗi mới từ mô tả ngắn | | |

### Sản phẩm cần nộp

- 4 câu trả lời ôn nhanh viết ra giấy
- Báo lỗi hoàn chỉnh đủ 7 mục ở Phần 2
- Bảng tự đánh giá đã điền

### Tiêu chí nhận xét

- Đủ 4 câu ôn nhanh
- Báo lỗi đủ 7 mục, không mục nào trống
- Steps to reproduce tự nghĩ, làm lại được
- Expected và Actual nói về cùng một hành động
- Bảng tự đánh giá có bằng chứng cho từng dòng

### Điều kiện qua mô-đun 16

- Viết được báo lỗi hoàn chỉnh từ một mô tả **chưa luyện**
- Steps to reproduce làm lại được, mỗi bước một hành động
- Expected và Actual không lẫn nhau
- Dùng đúng thuật ngữ *bug*, *reproduce*, *severity*

Không đánh giá chẩn đoán kỹ thuật. Nếu người học ghi sai nguyên nhân, chỉ nhận xét phần ngôn ngữ.

---

## Ghi chú cho mentor

- **Không coi lỗi lập trình là lỗi tiếng Anh.** Đây là quy tắc bắt buộc của mô-đun. Nếu người học viết "the API returns 500" mà thực tế là 404, đó không phải lỗi ngôn ngữ.
- **Mẫu báo lỗi ở 16.5 là bài tự soạn.** Khi báo cáo tiến độ, ghi rõ "mẫu tự soạn", không ghi là lấy từ S06 hay nguồn khác.
- **Lỗi cần sửa trước:**
  - thì **lẫn lộn trong cùng một cặp** (Expected hiện tại đơn, Actual quá khứ mà không nói rõ là một lần quan sát). Bản thân *it crashed* **không** phải lỗi — chỉ sai khi người học muốn mô tả hành vi tái hiện
  - steps to reproduce dùng *I* hoặc *you*
  - nhiều hành động trong một bước
  - Expected và Actual nói về hai việc khác nhau
  - thiếu mạo từ: *I found bug* thay vì *I found a bug*
- **Không sửa:** chọn *high* hay *critical* cho severity; thứ tự các mục; dùng *app* hay *application*.
- Nếu người học viết báo lỗi quá dài: yêu cầu rút mỗi mục còn một câu. Đây là góp ý phong cách.
- Không đưa câu bị động phức tạp hay điều kiện loại 3 vào bài sửa — ngoài phạm vi chặng 3.
- Nếu người học không có lỗi thật để báo: luôn cho dùng tình huống mô phỏng. Không bắt kể lỗi nội bộ công ty.
