# CURRICULUM

> Registry cho curriculum được sinh động. Không ghi điểm chi tiết ở đây.

## Current state

- Current track: `01-co-ban`
- Active segment: theo curriculum Cơ bản hiện có
- Next-generation status: `track-02-segment-1-generated` — nội dung Bài 01–04 đã sinh và đăng ký ở dưới, chưa tới lượt học

## Generated segments

Entry do `sinh-lo-trinh-python` thêm khi `coordinator` kết luận đủ readiness (`TRACK_READY` / `BRIDGE_REQUIRED`), hoặc khi người dùng yêu cầu rõ ràng mở rộng corpus (chế độ sinh hàng loạt). Theo mẫu:

```text
### <track> / <segment>
- Status: planned | active | completed
- Reason generated:
- Readiness evidence:
- Prerequisites:
- Lessons/projects:
- Research sources:
- Notes:
```

### 02-trung-cap / Segment 1
- Status: planned
- Reason generated: Người dùng yêu cầu mở rộng corpus Track 02 (Batch 3 — Segment 1). Thứ tự và title lấy nguyên từ `02-trung-cap/README.md`; không redesign roadmap.
- Readiness evidence: Không dựa trên `TRACK_READY`. Học viên hiện ở Track 01 (`PROGRESS.md`: 2/12 bài), nên đây là **corpus sinh trước**, chưa tới lượt học. `day-bai-python` chưa dùng Segment 1 cho tới khi Track 01 xong.
- Prerequisites: Track 01 Bài 04–12; trọng tâm Bài 06 (hàm), 07 (list/slice/`sum`/`min`/`max`), 08 (dict/set), 09 (chuỗi), 11 (`try`/`except`/`raise`), 12 (class, kế thừa sơ bộ).
- Lessons/projects: `02-trung-cap/lessons/01-comprehensions`, `02-ham-nang-cao`, `03-xu-ly-ngoai-le-nang-cao`, `04-oop-nang-cao` — 4 lesson × 8 file = 32 file; 44 bài tập (20 Dễ / 12 Trung bình / 12 Khó).
- Research sources: Sinh từ kiến thức nội tại của mô hình. Các phát hiện chỉnh sửa sau đó đã được kiểm chứng bằng runtime Python 3.11 (hành vi exception, `**` unpacking, `@property`, output ví dụ); **chưa** đối chiếu tài liệu Python chính thức.
- Notes: Chưa sinh Bài 05–12. Không tạo `challenge/`, `project-task/`, solution file hay answer key. Nội dung đã lưu là source of truth — không regenerate âm thầm.
