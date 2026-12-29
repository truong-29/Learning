# Bài luyện 05 — Báo lỗi có cấu trúc

> Dùng ở: Mô-đun 16
> Được dùng công cụ: **không** (bài đo năng lực tự viết)

## Tình huống

Bạn là developer trong một dự án web. Bạn phát hiện một lỗi: khi người dùng nhập số điện thoại có dấu cách, form đăng ký vẫn cho gửi nhưng dữ liệu lưu vào database bị sai.

## Yêu cầu

Viết một báo lỗi bằng tiếng Anh, gửi cho tester trong nhóm. Báo lỗi phải có **bốn phần**:

1. **Summary** — một câu tóm tắt lỗi
2. **Steps to reproduce** — các bước tái hiện (3–5 bước)
3. **Expected vs Actual** — mong đợi gì, thực tế ra sao
4. **Impact** — ảnh hưởng thế nào, mức độ nghiêm trọng

## Mẫu câu gợi ý

**Summary:**
- Phone number field accepts spaces but saves incorrectly
- Invalid phone format is not validated

**Steps to reproduce:**
- Go to the sign-up page
- Enter a phone number with spaces (e.g. "0912 345 678")
- Click Submit

**Expected vs Actual:**
- Expected: the form should reject the input or trim the spaces
- Actual: the form submits, and the database stores the value with spaces

**Impact:**
- Affects all new users who type spaces
- Data needs to be cleaned later

## Tiêu chí nhận xét

| Tiêu chí | Yêu cầu |
|---|---|
| Đủ 4 phần | Có đủ Summary, Steps, Expected/Actual, Impact |
| Steps tái hiện được | Người khác làm theo và gặp đúng lỗi |
| Phân biệt expected/actual | Hai phần rõ ràng, không lẫn |
| Ngữ pháp | Câu ngắn, đúng thì hiện tại đơn |
| Từ vựng IT | Dùng đúng: field, form, submit, validate, database |

## Lỗi thường gặp (không phải lỗi tiếng Anh)

- Viết quá dài, lan man — báo lỗi cần ngắn
- Trộn expected và actual vào một câu
- Không ghi bước tái hiện

## Biến thể kiểm tra chuyển giao

Viết báo lỗi cho một lỗi **khác** — ví dụ: nút "Save" không phản hồi khi mạng chậm.

## Ghi chú

Đây là bài **tự biên soạn** của chương trình, không phải bài tập gốc từ nguồn nào. Đánh giá **ngôn ngữ**, không đánh giá kiến thức lập trình.
