# Bài luyện 06 — Đọc hướng dẫn kỹ thuật

> Dùng ở: Mô-đun 17
> Được dùng công cụ: **có** (từ điển)

## Tình huống

Bạn được giao đọc một trang hướng dẫn cài đặt công cụ mới, rồi giải thích lại cho đồng nghiệp.

## Yêu cầu

Đọc đoạn hướng dẫn dưới đây (bài tự soạn, mô phỏng tài liệu thật), rồi:

1. Tóm tắt **4 bước** bằng lời của bạn (tiếng Anh)
2. Nêu **1 điều kiện** cần có trước khi làm
3. Nêu **1 cảnh báo** trong tài liệu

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
Warning: step 3 will fail if the database is not reachable from your machine.
```

## Mẫu câu gợi ý

**Tóm tắt bước:**
- First, you clone the repo.
- Then you install the dependencies.
- After that, you set up the environment file.
- Finally, you start the dev server.

**Điều kiện:**
- You need Node.js 18 or later.

**Cảnh báo:**
- Don't commit the .env file because it has credentials.

## Tiêu chí nhận xét

| Tiêu chí | Yêu cầu |
|---|---|
| Đủ 4 bước | đúng thứ tự |
| Nêu đúng điều kiện | Node.js 18+ |
| Nêu đúng cảnh báo | không commit .env, hoặc database phải truy cập được |
| Dùng lời mình | không chép nguyên văn |
| Từ nối | dùng first/then/after that/finally |

## Ghi chú

Đoạn hướng dẫn trên là **bài mô phỏng tự soạn**, không phải tài liệu thật của dự án nào. Mục tiêu là luyện kỹ năng đọc tài liệu kỹ thuật.
