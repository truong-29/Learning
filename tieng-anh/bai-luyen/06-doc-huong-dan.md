# Bài luyện 06 — Đọc hướng dẫn kỹ thuật

> Dùng ở: Mô-đun 17
>
> **Hai điều kiện cần có trước khi bắt đầu** (cả hai đều tính): (1) **Node.js** đã cài, (2) **quyền truy cập registry nội bộ** đã được cấp. Thiếu điều kiện nào cũng chặn cùng một bước.
>
> **Về chẩn đoán lỗi:** lỗi *"database connection failed"* có thể do **file `.env`** sai, **hoặc** do bước **kết nối DB** chưa chạy, **hoặc** do thiếu quyền. Đừng gán một nguyên nhân duy nhất.
> Được dùng công cụ: **có** (từ điển)

## Tình huống

Bạn được giao đọc một trang hướng dẫn cài đặt công cụ mới, rồi giải thích lại cho đồng nghiệp.

## Yêu cầu

Đọc đoạn hướng dẫn dưới đây (bài tự soạn, mô phỏng tài liệu thật), rồi:

1. Tóm tắt **4 bước** bằng lời của bạn (tiếng Anh)
2. Nêu **cả hai điều kiện** cần có trước khi làm (Node.js 18+ **và** quyền truy cập registry nội bộ)
3. Nêu **1 cảnh báo** trong tài liệu, và nói **cảnh báo đó áp cho bước nào**

## Đoạn hướng dẫn

```
Prerequisites
- Node.js 18 or later
- Access to the internal npm registry

Installation
1. Clone the repository: git clone <repo-url>
2. Install dependencies: npm install
3. Copy .env.example to .env and fill in the database URL
4. Start the dev server: npm run dev

Note: do not commit your .env file. It contains credentials.
Warning: step 3 (filling in the database URL) does not test the connection.
         The dev server will fail to start in step 4 if the database is not
         reachable from your machine.
```

## Mẫu câu gợi ý

**Tóm tắt bước:**
- First, you clone the repo.
- Then you install the dependencies.
- After that, you set up the environment file.
- Finally, you start the dev server.

**Điều kiện:**
- You need Node.js 18 or later, and access to the internal npm registry.

**Cảnh báo:**
- Don't commit the .env file because it has credentials.

## Tiêu chí nhận xét

| Tiêu chí | Yêu cầu |
|---|---|
| Đủ 4 bước | đúng thứ tự |
| Nêu đúng điều kiện | **cả hai**: Node.js 18+ **và** quyền truy cập registry nội bộ |
| Nêu đúng cảnh báo | không commit .env, **hoặc** lỗi kết nối DB xuất hiện ở **bước 4 (chạy dev server)**, không phải bước 3 |
| Dùng lời mình | không chép nguyên văn |
| Từ nối | dùng first/then/after that/finally |

## Ghi chú

Đoạn hướng dẫn trên là **bài mô phỏng tự soạn**, không phải tài liệu thật của dự án nào. Mục tiêu là luyện kỹ năng đọc tài liệu kỹ thuật.
