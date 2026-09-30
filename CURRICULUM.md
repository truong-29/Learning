# CURRICULUM

> Registry cho curriculum được sinh động. Không ghi điểm chi tiết ở đây.

## Current state

- Current track: `01-co-ban`
- Active segment: theo curriculum Cơ bản hiện có
- Next-generation status: `locked-until-ready`

## Generated segments

Chưa có. Khi `coordinator` kết luận đủ readiness (`TRACK_READY` hoặc `BRIDGE_REQUIRED`), `sinh-lo-trinh-python` sẽ thêm entry mới theo mẫu:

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
