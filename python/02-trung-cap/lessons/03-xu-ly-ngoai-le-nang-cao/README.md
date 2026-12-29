# Bài 03 — Xử lý ngoại lệ nâng cao

> Track: Trung cấp (Intermediate) · Bài 03

## 🎯 Mục tiêu bài học
- Hiểu mọi exception đều là một **class**, và chúng xếp thành **cây thừa kế**.
- Viết `except` theo **thứ tự đúng**: cụ thể trước, khái quát sau.
- Đọc được thông tin trong object lỗi: `type(e).__name__`, `str(e)`, `e.args`.
- Dùng `raise ... from` để **kế nguyên manh mối** khi chuyển lỗi này thành lỗi khác.
- Tự định nghĩa exception của **ứng dụng mình** thay vì dùng toàn `Exception`.
- Biết vì sao `except: pass` và `except Exception:` quá rộng là hai trong những lỗi khó tìm nhất.

## 🧩 Điều kiện cần
| Đã học ở | Dùng để |
|---|---|
| Bài 11 (Track 01) | `try/except/else/finally`, `as e`, `raise ValueError("...")`, các lỗi phổ biến |
| Bài 12 (Track 01) | `class`, `__init__`, `self`, kế thừa (`class Cho(Me)`) |
| Bài 06 (Track 01) | `def`, `return`, gọi hàm |
| Bài 08 (Track 01) | dict, `KeyError`, `.get()` |
| Bài 10 (Track 01) | đọc file, `FileNotFoundError` |
| Bài 01, 02 (Track 02) | comprehension dựng danh sách kiểm tra; hàm nhận lambda làm tham số |

## 📚 Mục lục bài học
1. [Kiến thức cơ bản](1-ly-thuyet.md)
2. [Ví dụ minh họa tổng hợp](2-vi-du-tong-hop.md)
3. [Lỗi thường gặp](3-loi-thuong-gap.md)
4. Bài tập theo cấp độ:
   - [Dễ (Easy)](bai-tap/de.md) — 5 bài
   - [Trung bình (Medium)](bai-tap/trung-binh.md) — 3 bài
   - [Khó (Hard)](bai-tap/kho.md) — 3 bài
5. [Gợi ý hướng dẫn](goi-y/huong-dan.md)

## ✅ Thế nào là hoàn thành
- Giải thích được vì sao `except Exception:` bắt được cả `ValueError` lẫn `KeyError`.
- Viết được một exception riêng của chương trình và ném/bắt nó đúng chỗ.
- Sửa được một đoạn `except: pass` thành xử lý có thông tin, và nói được mình đã mất gì nếu cứ để `pass`.

## 🪄 Vì sao bài này xuất hiện lúc này
Track 01 dạy bạn **chặn** lỗi để chương trình không sập. Từ Bài 05 trở đi bạn làm việc với nhiều file, nhiều module, dữ liệu từ ngoài — lỗi sẽ đến từ những chỗ bạn không viết, và người đọc thông báo lỗi sẽ là **người khác** (hoặc chính bạn sau này). Bài này chuyển kỹ năng từ "đừng sập" sang "lỗi phải **tự giải thích được**".

> 👉 `super()`, magic method và `@property` sẽ tới ở [Bài 04 — OOP nâng cao](../04-oop-nang-cao/README.md). Bài này cố tình **không** dùng tới chúng: exception tự định nghĩa ở đây chỉ kế thừa và dùng thông báo, chưa cần `__init__` riêng.

## ➡️ Bước tiếp theo
- Viết code thực hành trong `code/<ngày>/` (ví dụ `code/01-10-2026/bai03.py`).
- Đánh dấu `[x]` bài này trong `PROGRESS.md` sau khi tự làm bài tập.
- Bài trước: [Bài 02 — Hàm nâng cao](../02-ham-nang-cao/README.md)
- Bài tiếp theo: [Bài 04 — OOP nâng cao](../04-oop-nang-cao/README.md)
- Quay lại lộ trình: [Track 02 — Trung cấp](../../README.md)
