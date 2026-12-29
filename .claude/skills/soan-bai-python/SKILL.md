---
name: soan-bai-python
description: Soạn hoặc bổ sung một bài học Python cho khóa Learning/ theo đúng cấu trúc bài hiện có, có kiểm chứng ví dụ bằng Python thật. Dùng khi người học yêu cầu soạn bài mới, bổ sung bài còn thiếu, hoặc kiểm chứng ví dụ trong bài đã có. Không ghi đè bài cũ, không tự đánh dấu bài mới đã hoàn thành, không sinh cả track một lúc.
---

# Soạn bài Python

## 0. Đường dẫn gốc

Mọi đường dẫn trong skill này tính từ `python/` ở gốc repo.
`CURRICULUM.md`, `PROGRESS.md`, `so-diem/`, `<track>/lessons/` → đều nằm trong `python/`.

## 1. Khi nào dùng

- "Soạn Bài 13", "bổ sung bài tập cho Bài 07", "kiểm chứng lại ví dụ bài 05".
- Người học xong chặng và cần nội dung tiếp theo.

**Không** dùng khi: đang dạy bài có sẵn → `hoc-python`; đang chấm bài → `cham-bai`.

## 2. Đọc trước khi soạn

Đọc theo thứ tự, **không bỏ qua**:

1. `CURRICULUM.md` — track nào đã có nội dung, segment nào đã sinh, ghi chú "corpus hoàn tất ≠ tiến độ người học".
2. `PROGRESS.md` — người học đang ở bài nào, thực tế đã học gì.
3. `so-diem/` — lỗi lặp lại, phần yếu.
4. Bài học hiện có của track liên quan — cả `README.md` và danh sách thư mục con.
5. `01-co-ban/README.md`, `02-trung-cap/README.md`, `03-nang-cao/README.md` — lộ trình và thứ tự bài.

## 3. Ưu tiên dùng lại, tránh sinh trùng

Trước khi viết bất cứ dòng mới nào, kiểm tra theo thứ tự:

| Kiểm tra | Nếu có | Hành động |
|---|---|---|
| Bài đã tồn tại và đủ nội dung? | Có | **Không soạn lại.** Chỉ bổ sung phần thiếu nếu được yêu cầu |
| Bài tồn tại nhưng thiếu file (ví dụ thiếu `3-loi-thuong-gap.md`)? | Có | Bổ sung đúng file thiếu, giữ nguyên file đã có |
| Khái niệm đã được dạy ở bài khác? | Có | Trỏ tới bài đó thay vì dạy lại; chỉ nhắc lại ngắn |
| Track đã đủ 12 bài? | Có | Bài mới là **mở rộng**, không phải bài thiếu. Xem mục 10 để biết khi nào được phép |

Ghi rõ trong phản hồi: **bài nào đã có sẵn và bạn chỉ bổ sung gì**, để tránh hiểu nhầm là soạn mới.

## 4. Cấu trúc bài — giữ đúng mẫu hiện có

Mỗi bài nằm ở `<track>/lessons/NN-ten-bai/`, gồm:

```text
README.md              ← mục tiêu + mục lục + bước tiếp theo
1-ly-thuyet.md         ← lý thuyết + ví dụ giải thích
2-vi-du-tong-hop.md    ← ví dụ tổng hợp nhiều khái niệm
3-loi-thuong-gap.md    ← lỗi thường gặp
bai-tap/de.md          ← bài Dễ
bai-tap/trung-binh.md  ← bài Trung bình
bai-tap/kho.md         ← bài Khó
goi-y/huong-dan.md     ← gợi ý hướng dẫn, KHÔNG có lời giải đầy đủ
```

Định dạng đầu file, giữ đúng như bài hiện có:

```markdown
# Bài NN — Tên bài

> Track: Cơ bản (Beginner) · Module 1 · Bài NN
```

`README.md` phải có: `## 🎯 Mục tiêu bài học` (2–5 mục), `## 📚 Mục lục bài học`, `## ➡️ Bước tiếp theo`.

## 5. Nội dung từng file

**`1-ly-thuyet.md`**
- Chia mục nhỏ `### N.x`, mỗi mục một khái niệm.
- Mỗi khái niệm: giải thích bằng tiếng Việt + **một** ví dụ code ngắn.
- Ghi kết quả mong đợi bằng comment trong code hoặc ngay dưới.
- Không dùng kiến thức chưa dạy ở bài trước.

**`2-vi-du-tong-hop.md`**
- Một ví dụ dùng 2–3 khái niệm của bài, gần tình huống thật.
- Giải thích từng phần, không chỉ dán code.

**`3-loi-thuong-gap.md`**
- 3–6 lỗi người mới thật sự hay mắc với bài này.
- Mỗi lỗi: hiện tượng → nguyên nhân → cách tránh. Không viết lời giải bài tập.

**`bai-tap/*.md`**
- Dễ: 5 bài, áp dụng trực tiếp một khái niệm.
- Trung bình: 3 bài, kết hợp 2–3 khái niệm.
- Khó: 2–3 bài, mở hoặc cần xử lý biên.
- Mỗi bài ghi rõ yêu cầu và, khi cần, input/output mẫu.

**`goi-y/huong-dan.md`**
- Gợi ý theo từng bài tập, tăng dần: chỉ vùng → gọi tên khái niệm → trình tự bước.
- **Không** có code lời giải hoàn chỉnh.

## 6. Kiểm chứng ví dụ bằng Python thật

Mọi ví dụ code trong `1-ly-thuyet.md` và `2-vi-du-tong-hop.md` phải được chạy thử, trừ khi bất khả thi.

1. Dùng `py` (Python 3.11.9 trên máy này). Lưu ý `python` **không** có trên PATH.
2. Chạy trong thư mục tạm (`C:\Windows\Temp\opencode\...`), **không** chạy trong repo.
3. So sánh output thật với output ghi trong bài.
4. Ghi lại kết quả kiểm chứng.

Phân loại rõ trong phản hồi:

| Trạng thái | Nghĩa |
|---|---|
| **Đã chạy** | Đã chạy bằng Python thật, output khớp |
| **Chưa chạy** | Không chạy được (cần input người dùng, cần file, cần mạng) — ghi rõ lý do |
| **Chạy lệch** | Chạy ra khác bài — đã sửa bài theo output thật |

Không được nói "ví dụ đúng" nếu chưa chạy. Không được bỏ qua bước này rồi ghi chung "đã kiểm tra".

Với ví dụ có `input()`: dùng input giả trong lệnh chạy, hoặc ghi rõ "chưa chạy — cần input tương tác".

### 6b. Encoding đầu ra — phân biệt môi trường, không khẳng định chung

**Không** được viết "mọi terminal Windows mặc định cp1252". Encoding đầu ra phụ thuộc **nơi tiến trình ghi ra**:

| Môi trường | Encoding thường gặp | Ghi chú |
|---|---|---|
| Console Windows (cmd, PowerShell) | `cp1252` / `cp437` | Hay gặp `UnicodeEncodeError` nhất |
| Pipe / redirect ra file | Theo locale tiến trình — **không** theo `chcp` | `chcp 65001` một mình thường không cứu |
| Agent/runner tự động | Tùy runner | Cấu hình UTF-8 ở **runner**, không sửa từng file |

Vì vậy khi soạn bài:

1. **Đo thật** `sys.stdout.encoding` trong môi trường đang chạy; không suy đoán từ tên "Windows".
2. Ưu tiên hướng dẫn **cấu hình runner**: `PYTHONUTF8=1` cho tiến trình, hoặc `py -X utf8 file.py` — làm một lần cho mọi script.
3. Chỉ thêm `sys.stdout.reconfigure(encoding="utf-8")` vào **ví dụ thực sự in chữ có dấu**. Không rải vào mọi ví dụ, không coi nó là chuẩn mực chung.
4. Ghi chú trong bài phải nói rõ "tùy môi trường", không viết như quy luật tuyệt đối.
5. Không được coi "chạy được trên máy soạn bài" là đủ, nếu máy đó đã set `PYTHONUTF8`.

Khi kiểm chứng bài **đã có**, nếu phát hiện ví dụ crash vì encoding: **báo cho người học**, ghi rõ file và dòng, nhưng **không tự sửa** toàn bộ khóa — chỉ sửa khi được yêu cầu.

### 6c. BOM — phân biệt nguồn chạy và cách đọc file

**Python chấp nhận UTF-8 BOM ở đầu file nguồn.** Chạy trực tiếp `py file.py` (file có BOM) vẫn chạy bình thường — Python tự bỏ BOM khi đọc file nguồn.

`SyntaxError: invalid non-printable character U+FEFF` **không** phải lỗi của "file UTF-8 có BOM". Nó xảy ra khi code được **đọc thành chuỗi** rồi `exec`/`compile`, mà chỗ đọc dùng `encoding="utf-8"` thay vì `"utf-8-sig"`:

```python
exec(open("file.py", encoding="utf-8").read())   # BOM còn trong chuỗi -> SyntaxError U+FEFF
exec(open("file.py", encoding="utf-8-sig").read())  # OK
```

Vì vậy khi gặp lỗi này:

1. Xác định **cách đọc/thực thi** đang dùng: chạy file trực tiếp, `py -c`, `exec(open(...).read())`, pipe stdin, hay `compile()` trên chuỗi?
2. Chỉ khi đọc thành chuỗi mới cần `utf-8-sig` (hoặc `lstrip("\ufeff")`).
3. **Không** quy lỗi chung cho "file UTF-8 có BOM", và không khuyên gỡ BOM khỏi mọi file.

Khi ghi file bằng PowerShell 5.1: `Set-Content -Encoding UTF8` thêm BOM, `[IO.File]::WriteAllText($p, $s, [Text.UTF8Encoding]::new($false))` thì không. Cả hai đều hợp lệ với Python — chọn theo công cụ đọc, không theo tin đồn.

### 6d. Kiểm tra lời giải thích và độ nhất quán — không chỉ chạy code

Chạy code khớp output **chưa đủ**. Phải kiểm thêm ba việc:

**1. Tính đúng của từng khẳng định trong lời giải thích**

Mỗi câu trong bài dạng "chỉ X mới có Y", "mọi Z đều…", "A sẽ báo lỗi B", "C không làm được D" là một **khẳng định** — phải kiểm riêng, không suy từ việc ví dụ chạy được.

- Khẳng định phủ định ("chỉ `datetime` mới có `strftime`") → **thử trên các kiểu khác** (`date`, `time`, `str`, `int`).
- Khẳng định về lỗi ("sẽ báo `TypeError`") → chạy thật để lấy đúng tên lỗi và thông điệp.
- Khẳng định về biên ("khởi tạo bằng phần tử đầu tiên là an toàn") → thử với **danh sách rỗng**, chuỗi rỗng, 0 phần tử.
- Khẳng định về môi trường ("mọi terminal Windows…") → **đo** `sys.stdout.encoding` thay vì suy đoán.
- Khẳng định về chuẩn ("kiểu này luôn…") → tra tài liệu chính thức, không dựa vào trí nhớ.

Ghi rõ khẳng định nào đã kiểm bằng cách nào; khẳng định chưa kiểm được thì ghi "chưa xác minh", không viết như sự thật.

**2. Độ nhất quán giữa bốn phần**

Đối chiếu chéo — chỗ lệch thường nằm ở đây chứ không ở output:

| Cặp | Kiểm gì |
|---|---|
| **Đề ↔ Ví dụ** | Ví dụ có dùng đúng kiến thức đề cho phép? Có vô tình dùng thứ chưa học (ví dụ `sum(... for ...)`, `max(key=lambda)` ở Track 01)? |
| **Đề ↔ Gợi ý** | Gợi ý có chỉ đúng hướng giải của đề? Có mâu thuẫn với quy ước biên đề nêu (tiếp giáp, rỗng, thứ tự)? |
| **Gợi ý ↔ Đề** | Công thức gợi ý đúng với **mọi** ca đề nhắc? Thử cả ca tiếp giáp, lồng nhau, tách rời, rỗng. |
| **Ví dụ ↔ Lời giải thích** | Phần giải thích mô tả đúng điều code làm? Có khẳng định nào lời giải thích nói mà code không làm? |
| **Tiêu chí chấm ↔ Mục tiêu** | Mỗi mục tiêu trong README có bài tập/gợi ý tương ứng? Điều kiện đánh `[x]` có đúng `AGENTS.md`? |

**3. Quy tắc khi phát hiện lệch**

- Sửa **cả hai phía** cho khớp (đề và gợi ý), không chỉ sửa một phía.
- Ghi rõ trong báo cáo: lệch ở đâu, sửa gì, kiểm lại bằng ca nào.
- Với gợi ý có công thức (như điều kiện trùng giờ), **viết ca kiểm và chạy thật** — không chỉ nói "đúng rồi".
- Không để lại khẳng định đã biết là sai chỉ vì "code vẫn chạy".

Mẫu ghi vào báo cáo:

| Khẳng định / cặp đối chiếu | Cách kiểm | Kết quả | Đã sửa? |
|---|---|---|---|
| "chỉ `datetime` có `strftime`" | gọi trên `date`, `time` | **sai** — cả ba đều có | sửa §1.6 + ví dụ 2 |
| "`lich_hop[0]` an toàn" | chạy với list rỗng | **IndexError** | sửa giải thích Phần 4 |

## 7. An toàn khi soạn

- Không chạy code có thể xoá file, gọi mạng, hoặc đọc dữ liệu ngoài thư mục tạm.
- Ví dụ về file/API: chỉ minh hoạ cú pháp, hoặc dùng file giả trong thư mục tạm.
- Không đưa API key, token, hay URL thật vào bài.

## 8. Ghi file — không phá bài cũ

- Tạo thư mục bài mới **chỉ khi** bài chưa tồn tại.
- **Không ghi đè** file đã có. Nếu cần sửa, nói rõ sẽ sửa file nào và sửa gì, rồi mới sửa.
- Nếu bài đã tồn tại: chỉ bổ sung file thiếu.
- **Không** sửa `PROGRESS.md` để đánh dấu bài mới. Bài mới luôn ở trạng thái `[ ]`.
- **Không** tạo file trong `so-diem/` cho bài chưa học.
- Cập nhật `CURRICULUM.md` chỉ khi thêm segment/bài mới, và chỉ thêm dòng ghi chú — không viết lại toàn bộ.

## 9. Báo cáo sau khi soạn

Nêu ngắn gọn:

1. Bài nào: đã có sẵn / mới tạo / chỉ bổ sung.
2. File nào đã tạo hoặc sửa (đường dẫn đầy đủ).
3. Ví dụ nào **đã chạy** (kèm output), ví dụ nào **chưa chạy** (kèm lý do).
4. **Khẳng định nào đã kiểm** và **cặp nào đã đối chiếu** theo mục 6d — kèm bảng "Khẳng định | Cách kiểm | Kết quả | Đã sửa?".
5. Xác nhận: không ghi đè bài cũ, không đánh dấu hoàn thành, `PROGRESS.md` không đổi.

## 10. Giới hạn — và khi nào được mở rộng

**Một bài mỗi lần**, trừ khi người học yêu cầu rõ nhiều bài.

Phân biệt hai tình huống:

| Tình huống | Được làm gì |
|---|---|
| Người học nói "soạn bài X" nhưng X **đã có** nội dung | Không soạn lại. Báo đã có, hỏi có muốn bổ sung phần thiếu không |
| Người học nói "soạn bài X" và X **chưa có**, nhưng track đã đủ 12 bài | Được soạn **sau khi xác nhận một lần**: nêu rõ đây là mở rộng ngoài lộ trình 12 bài, và nói bài mới sẽ nằm ở đâu. Không cần hỏi lại lần hai |
| Người học **chưa** nói gì, agent tự thấy "nên có thêm bài" | **Không** tự tạo. Chỉ đề xuất bằng lời |

Ngoài ra:

- Không sinh cả track trong một lượt.
- Không tự mở Track 04 nếu người học chưa yêu cầu.
- Không đổi cấu trúc thư mục bài học hiện có.
- Nếu file chuẩn bị ở mục 2 không tồn tại: ghi rõ thiếu file nào, dùng phần còn lại, không bịa nội dung thay thế.
