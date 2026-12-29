# Đáp án — Bài luyện 05: Báo lỗi

> Mở sau khi đã tự viết báo lỗi.

## Báo lỗi mẫu

```
Summary: Phone number field accepts spaces and saves an invalid format

Steps to reproduce:
1. Go to the sign-up page
2. Enter "0912 345 678" in the phone field
3. Click Submit

Expected: the form rejects input containing spaces, or trims them before saving
Actual: the form submits successfully, and the database stores the value with spaces

Impact: all new users who type spaces are affected. Existing records need a data cleanup.
Severity: Medium
```

## Vì sao báo lỗi này tốt

| Phần | Điểm mạnh |
|---|---|
| Summary | Một câu, nêu rõ cả hiện tượng và hậu quả |
| Steps | Đánh số, ai làm theo cũng gặp lỗi |
| Expected/Actual | Tách rõ hai phần, không trộn |
| Impact | Nêu phạm vi ảnh hưởng + việc cần làm sau |

## Lỗi thường gặp

| Lỗi | Sửa |
|---|---|
| "The phone field is broken" | Quá mơ hồ — nêu rõ hiện tượng |
| Trộn expected vào actual | Tách thành hai dòng |
| Thiếu bước | Người khác không tái hiện được |
| Viết cả đoạn văn dài | Báo lỗi cần ngắn, có cấu trúc |

## Điều không tính là lỗi tiếng Anh

- Dùng "Submit" hay "click Submit" đều được
- "Sign-up page" hay "registration page" đều đúng
- Không cần dùng từ chuyên môn sâu — mục tiêu là **người khác hiểu**

## Bài của bạn khác mẫu nhưng vẫn đúng

Nếu báo lỗi của bạn có đủ 4 phần, các bước tái hiện được, và người đọc hiểu → **đạt**, dù câu chữ khác mẫu.
