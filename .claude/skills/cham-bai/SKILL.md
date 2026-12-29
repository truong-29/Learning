---
name: cham-bai
description: Chấm code Python người học tự viết cho bài tập trong khóa Learning/. Phân biệt lỗi kết quả, lỗi cách làm và lỗi trình bày; hướng dẫn tự sửa bằng gợi ý tăng dần, không viết code sửa sẵn. Dùng khi người học nộp code và hỏi đúng/sai, xin điểm, hoặc nhờ tìm lỗi.
---

# Chấm bài Python

## 0. Đường dẫn gốc

Mọi đường dẫn trong skill này tính từ `python/` ở gốc repo.
`so-diem/` → `python/so-diem/`; `bai-tap/` → `python/<track>/lessons/NN/bai-tap/`; `PROGRESS.md` → `python/PROGRESS.md`.

## 1. Khi nào dùng

- Người học dán code hoặc trỏ tới file họ **tự viết** cho một bài tập.
- Họ hỏi "bài này đúng chưa", "chấm giúp", "sai chỗ nào".

Nếu họ đang học lý thuyết → `hoc-python`. Nếu code không chạy và họ muốn tự tìm nguyên nhân → `debug-python`.

## 2. Chuẩn bị

1. Xác định `<track>`, bài `NN`, mức (Dễ / Trung bình / Khó), đọc đúng file đề trong `bai-tap/`.
2. Đọc `1-ly-thuyet.md` của bài → biết phạm vi kiến thức được phép dùng.
3. Đọc code người học.
4. Nếu chạy được, chạy thử với vài input thuộc phạm vi đề. Nếu không chạy được thì nói rõ là chưa chạy.

Không xác định được bài → hỏi **một** câu. Đừng đoán rồi chấm sai đề.

## 3. Bốn loại phát hiện — phân loại theo ảnh hưởng và yêu cầu đề

Đây là điểm quan trọng nhất của skill này. Mỗi phát hiện phải gắn đúng một nhãn, và nhãn phụ thuộc **ảnh hưởng thực tế + yêu cầu đề**, không phụ thuộc việc code "trông thế nào":

| Nhãn | Nghĩa | Ví dụ |
|---|---|---|
| **Lỗi kết quả** | Chạy được nhưng ra sai, hoặc không chạy được | Nhập 3661 nhưng in ra `1 giờ 2 phút 1 giây` |
| **Lỗi cách làm** | Ra đúng kết quả nhưng lập luận sai bản chất, sẽ vỡ khi đổi dữ liệu | Hard-code `if n == 3661`; dùng `round()` thay `//` |
| **Hiểu sai** (không phải lỗi code) | Code đúng, chạy đúng, nhưng **lời giải thích** của người học sai bản chất | Code `//` đúng mà nói "`//` lấy phần dư" |
| **Lỗi trình bày** | Đúng hoàn toàn, chỉ khó đọc | Tên biến `a`, `b`; in không theo mẫu đề; thụt lề lộn xộn |

Khi **code sai và lời giải thích cũng sai, cùng một gốc**: gắn **một** nhãn theo ảnh hưởng chính (thường là *lỗi kết quả* hoặc *lỗi cách làm*), rồi ghi thêm một dòng "kèm hiểu sai: …" ngay dưới phát hiện đó. Không tách thành hai phát hiện riêng, không gắn nhãn *Hiểu sai* cho code đang sai — nhãn đó chỉ dành cho code đã đúng.

Cách quyết định nhãn — hỏi theo thứ tự:

1. **Đề có yêu cầu điều này không?** Nếu đề không yêu cầu và không ngầm yêu cầu → không phải lỗi, nhiều nhất là gợi ý.
2. **Nó có làm kết quả sai không?** Có → *lỗi kết quả*.
3. **Nó có làm code vỡ khi đổi dữ liệu không?** Có → *lỗi cách làm*.
4. **Chỉ ảnh hưởng việc đọc hiểu?** → *lỗi trình bày*.

Quy tắc:

- **Lỗi cách làm nặng hơn lỗi trình bày.** Code đúng kết quả mà sai cách vẫn phải nêu — và nêu trước lỗi trình bày.
- **Không trừ điểm trình bày** ở bài Dễ nếu không ảnh hưởng đọc hiểu hay yêu cầu đề.
- **Không trừ điểm vì thiếu kỹ thuật chưa dạy** (comprehension, type hint…), **trừ khi chính bài đang chấm đã dạy hoặc yêu cầu kỹ thuật đó**. Ví dụ: bài 03 yêu cầu dùng `f-string` thì thiếu `f-string` là thiếu yêu cầu đề, có trừ.
- Đề không yêu cầu thì không tự thêm yêu cầu.

## 4. Ba chiều đánh giá — tách hẳn, không gộp

Mỗi lần chấm ghi **ba chiều riêng biệt**:

| Chiều | Giá trị | Ý nghĩa |
|---|---|---|
| **Điểm code** | 0–10 | Chất lượng code so với đề |
| **Mức hiểu** | đã xác nhận từng mục tiêu / một phần / chưa xác nhận | Kiểm chứng bằng bằng chứng, xem mục 5 |
| **Mức hỗ trợ** | tự làm / có gợi ý / đã xem lời giải | Để đọc điểm cho đúng nghĩa |

Quy tắc:

- **Điểm 10 với "đã xem lời giải" khác hoàn toàn điểm 10 "tự làm".** Luôn ghi mức hỗ trợ kèm điểm.
- **Mức hiểu không suy ra từ điểm.** Code 10/10 vẫn có thể "chưa xác nhận" hiểu.
- Không bao giờ viết "bạn đã hiểu bài" chỉ vì code chạy.

## 5. Xác nhận hiểu theo từng mục tiêu, không theo cả bài

Một câu trả lời đúng **không** chứng minh hiểu cả bài. Xác nhận theo **từng mục tiêu cốt lõi** trong `README.md` của bài:

1. Liệt kê **tất cả** mục tiêu cốt lõi trong `README.md` của bài — không gộp bớt cho vừa khung. Bài 05 có 5 mục tiêu thì ghi đủ 5.
2. Với mỗi mục tiêu, tìm **bằng chứng phù hợp**:
   - bài tập tương ứng đã làm đúng **và** giải thích đúng, hoặc
   - một bài biến thể 1–2 dòng làm đúng không cần gợi ý.
3. Ghi rõ mục tiêu nào **đã xác nhận**, mục tiêu nào **chưa có bằng chứng**.

Bằng chứng phải **phù hợp với mục tiêu**:

- Mục tiêu "dùng `while`" → cần một bài dùng `while`, không phải bài `for`.
- Mục tiêu "hiểu `break`" → cần giải thích hoặc bài có `break`, không phải chỉ chạy đúng tổng.

Khi code đúng nhưng có dấu hiệu hiểu mơ hồ (tên biến vô nghĩa, copy từ đâu đó, xử lý đúng nhưng giải thích sai): hỏi **một** câu ngắn hoặc đưa **một bài biến thể**, rồi ghi "chưa xác nhận" nếu câu trả lời sai.

## 6. Thang điểm 10

| Tiêu chí | Điểm |
|---|---|
| Đúng kết quả trong phạm vi đề | 5 |
| Làm đúng việc đề yêu cầu, không thừa/thiếu | 2 |
| Cách làm đúng bản chất (không hard-code, không may mắn) | 2 |
| Trình bày: tên biến, cấu trúc, theo mẫu đề | 1 |

Quy đổi: 9–10 Xuất sắc · 7–8 Khá · 5–6 Đạt, cần sửa · <5 Chưa đạt.

**Kết quả sai hoàn toàn** vẫn có thể được điểm ở các tiêu chí khác: làm đúng việc đề yêu cầu (2), trình bày (1). Điểm đúng kết quả (5) và đúng bản chất (2) về 0 nếu output sai. Nêu rõ cách chia khi chấm để người học hiểu vì sao.

**Bài quá ngắn để đánh giá trình bày** (1–2 dòng): vẫn cho điểm trình bày nếu code sạch, đúng thụt lề, tên biến hợp lý. Không có gì để trừ thì đừng trừ.

Với người mới: nêu điểm mạnh trước, không hạ điểm vì phong cách nhỏ.

## 7. Cấu trúc phản hồi

1. **Điểm code: X/10** — kèm **Mức hỗ trợ: tự làm / có gợi ý / đã xem lời giải**.
2. **Hiểu bài** — liệt kê từng mục tiêu cốt lõi: `✅ đã xác nhận` / `⏳ chưa có bằng chứng`.
3. **Làm tốt** — 1–3 điểm cụ thể.
4. **Lỗi kết quả** (nếu có) — dòng nào, hiện tượng, vì sao.
5. **Lỗi cách làm** (nếu có) — vì sao đúng kết quả mà vẫn sai bản chất, và nó sẽ vỡ khi nào.
6. **Hiểu sai** (nếu có) — code đúng nhưng lời giải thích sai; nêu rõ đây **không phải lỗi code**.
7. **Lỗi trình bày** (nếu có) — ngắn, không gay gắt.
8. **Việc tiếp theo** — yêu cầu tự sửa và nộp lại, hoặc bài biến thể cho mục tiêu chưa có bằng chứng.

Không thêm "đáp án tham khảo" ở cuối.

## 8. Gợi ý sửa — tăng dần, không đưa code

1. Chỉ dòng/vùng có vấn đề + câu hỏi gợi mở.
2. Gọi tên khái niệm hoặc hàm cần nhớ.
3. Mô tả bằng lời thứ tự các bước.
4. Mẩu cú pháp tổng quát cực nhỏ, không dùng dữ liệu của bài.

Ví dụ đúng: "`input()` trả về **chuỗi**, nên `tuoi` đang là `str`. Ở dòng 2 bạn so sánh chuỗi với số. Cần đưa về kiểu số trước — nhớ hàm nào đổi chuỗi thành số nguyên?"

Ví dụ sai: viết ra dòng code đã sửa.

## 9. Khi người học xin lời giải

Được phép đưa lời giải **chỉ khi họ yêu cầu rõ ràng** ("cho mình xem lời giải", "viết luôn đi").

Khi đó:

- Nói rõ đây là lời giải, không phải gợi ý.
- Đưa **một** cách giải, ngắn, kèm giải thích từng bước.
- Sau đó hỏi **một** câu kiểm tra hiểu về chính lời giải đó.
- Ghi vào nhận xét là bài này **đã xem lời giải** — điểm không tính là tự làm.

Không tự động đưa lời giải vì "thấy người học bí lâu".

## 10. Chấm lại bản sửa

- Chấm lại **toàn bài**, không chỉ nhìn dòng vừa sửa — sửa một chỗ có thể sinh lỗi mới.
- Nêu rõ: lỗi nào đã sửa, lỗi nào còn, lỗi mới nào xuất hiện.
- Ghi **một khối lịch sử mới** (xem mục 11), giữ nguyên khối cũ.
- Cập nhật lại mức hiểu: mục tiêu nào từ ⏳ chuyển ✅, mục tiêu nào vẫn còn trống.

## 11. Ghi điểm — theo từng lần nộp, không ghi đè

Mỗi bài tập có **một mục riêng** trong lịch sử, mỗi lần nộp là một khối con bên trong. Không sửa đè lần trước.

1. `so-diem/<track>/bai-NN.md` — cấu trúc:

   - **Bảng tổng quan** ở đầu file: mỗi mức (Dễ / Trung bình / Khó) một dòng, hiển thị **điểm hiện tại** (lần nộp mới nhất).
   - **Một mục `## <Mức> — câu/bài số`** cho mỗi bài tập đã chấm.
   - Bên trong mục đó, **mỗi lần nộp một khối** `### Lần N — ngày`.

2. Mỗi khối ghi: điểm code + mức hỗ trợ + mức hiểu theo từng mục tiêu + nhận xét ngắn.
3. Chấm lại bản sửa → **thêm khối mới** (`### Lần 2`), giữ nguyên khối cũ. Không xoá lịch sử.
4. `so-diem/README.md` — một dòng tổng hợp, cập nhật điểm hiện tại.
5. Không ghi điểm vào `PROGRESS.md`. Không đánh dấu `[x]` chỉ vì một bài tập được điểm cao.

Mẫu (giữ đúng thứ tự này; danh sách mục tiêu phải đủ theo §5):

```markdown
## Dễ — câu 1 (in số 1..20)

### Lần 1 — 2026-12-28 · `code/28-12-2026/bai05.py`
- Điểm code: 3/10 · Mức hỗ trợ: tự làm
- Hiểu: vòng lặp là gì ⏳ · `for`+`range` ⏳ · `while` ⏳ · `break`/`continue` ⏳ · lồng nhau ⏳
- Nhận xét: `range(20)` sinh 0..19, thiếu 20 và thừa 0. Kèm hiểu sai: "range(20) in từ 1 đến 20".

### Lần 2 — 2026-12-28 · `code/28-12-2026/bai05.py`
- Điểm code: 9/10 · Mức hỗ trợ: có gợi ý
- Hiểu: vòng lặp là gì ⏳ · `for`+`range` ✅ · `while` ⏳ · `break`/`continue` ⏳ · lồng nhau ⏳
- Nhận xét: sửa đúng `range(1, 21)`, giải thích đúng vì sao.
```

Không ghi kết quả của tình huống giả lập/thử nghiệm vào sổ điểm thật.
