# Sổ đánh giá

> Điểm và nhận xét. Tách khỏi `PROGRESS.md`.

## Nguyên tắc

1. **Chỉ ghi khi đã đánh giá thật.** Không ghi điểm dự kiến.
2. **Ghi theo lần đánh giá**, không ghi đè lần trước.
3. **Tách 4 kỹ năng.** Không gộp thành một điểm.
4. **Ghi rõ điều kiện đánh giá** — có audio không, có ghi âm không, thời gian làm bài.
5. **Điểm AI là ước lượng**, không phải điểm thi chính thức.

## Cấu trúc thư mục

```
so-danh-gia/
├── README.md              ← file này
├── module-01.md           ← đánh giá cuối mô-đun 01
├── module-02.md           ← ...
└── chang-1.md             ← đánh giá chuyển chặng 1
```

> **Sổ đề** đã gộp về một nơi: `so-on/de-luyen.md`. File `de-giu-lai.md` trong thư mục này chỉ còn là trang trỏ — không ghi đề vào đó.

> **Các file `module-NN.md` và `chang-N.md` chưa tồn tại** — chúng được tạo khi bạn làm phiên tự đánh giá tương ứng. Không cần tạo trước.
>
> Sổ **đề đã luyện** nằm ở `so-on/de-luyen.md`, không nằm trong thư mục này.

## Phân biệt hai sổ đề

| Sổ | Mục đích | Quy tắc |
|---|---|---|
| `so-on/de-luyen.md` | **Sổ đề chung** — mọi trạng thái | Ghi ngay khi mở/làm đề |
| `so-danh-gia/de-giu-lai.md` | Trang trỏ | Không ghi đề vào đây nữa |

**Không** dùng đề đã luyện để chứng minh đạt mức mới.

Cả hai sổ dùng chung bốn trạng thái **một chiều**: `dự trữ/chưa lộ → đã nhìn → đã luyện → đã đánh giá`. Đã lộ thì **không** quay lại "chưa gặp". Trùng được nhận diện theo **bài đọc/bản ghi**, không theo URL hay dạng câu hỏi: hai task khác nhau trên cùng một passage là **một** input. Chỉ `dự trữ` mới dùng cho đánh giá "đề chưa gặp".

## Mẫu ghi đánh giá mô-đun

```markdown
## Mô-đun NN — ngày DD-MM-YYYY

| Kỹ năng | Điểm / nhận xét | Bằng chứng | Điều kiện |
|---|---|---|---|
| Nghe | | audio nào, mấy lần nghe | |
| Nói | | ghi âm nào | |
| Đọc | | bài nào | |
| Viết | | bài nào, đã sửa mấy lần | |

**Chưa đánh giá:** (kỹ năng nào, vì sao)
**Điều kiện qua mô-đun:** đạt / chưa đạt
**Ghi chú:**
```

## Mẫu ghi đánh giá chặng

```markdown
## Chặng N — ngày DD-MM-YYYY

**Nhiệm vụ đánh giá:** (mô tả nhiệm vụ mới, không lặp bài đã làm)

| Kỹ năng | Bằng chứng | Nhận xét |
|---|---|---|

**Kết luận:** đủ điều kiện chuyển chặng / cần ôn thêm phần nào
**Không đánh giá được:** (phần nào, vì sao)
```

## Ghi chú về IELTS

Khi vào chặng 6, mỗi lần mock ghi riêng:

- **Listening / Reading:** số câu đúng **+ mẫu số** + nguồn đề. Không ghi band.
- **Writing / Speaking:** **profile bốn tiêu chí** + bằng chứng trích. Không điền số câu đúng/40.
- Điều kiện làm bài: thời gian thật, có ngắt không, hình thức (giấy/máy)
- Đề nào — ghi/cập nhật trong sổ đề chung: `so-on/de-luyen.md`
- Phần **không đánh giá được** — chỉ ghi khi thật sự có

Không ghi band ước lượng như điểm thật. Không cộng số câu đúng của hai lần khác mẫu số.

**Đường dẫn chính xác:**

| Sổ | Đường dẫn thật |
|---|---|
| Sổ đề chung (mọi trạng thái) | `so-on/de-luyen.md` |
| Trang trỏ (không ghi) | `so-danh-gia/de-giu-lai.md` |
| Danh mục nguồn | `NGUON-TAI-LIEU.md` (ở thư mục môn, không phải trong `so-danh-gia/`) |

Không có file `so-danh-gia/de-luyen.md`, và không có file `NGUYEN-TAI-LIEU.md`.
