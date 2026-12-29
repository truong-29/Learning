# Bài 07 — Ví dụ minh họa tổng hợp

> Track: Trung cấp (Intermediate) · Bài 07

## 💡 Ví dụ minh họa tổng hợp

Đọc một file log **từng dòng một**, biến mỗi dòng thành bản ghi, lọc theo mức, và đếm xem mỗi mức xuất hiện bao nhiêu lần — mà không bao giờ dựng cả file thành một list trong bộ nhớ.

Mỗi tầng là một generator. Chạy file trong một thư mục trống.

```python
# xu_ly_log.py
"""Pipeline xử lý log: doc -> dich -> loc -> dem, all lazy."""

LOG = """08:10|info|dong may
08:11|warn|pin yeu
08:12|error|khong ket noi duoc
08:13|info|gui lai
08:14
08:20|error|hong file cau hinh
08:21|info|xong
"""


def tao_file_log(ten="may_chu.log"):
    with open(ten, "w", encoding="utf-8") as f:
        f.write(LOG)
    return ten


def dong_cua(ten):
    """(số dòng, chuỗi thô) — đây là tầng 'đọc'."""
    with open(ten, encoding="utf-8") as f:
        for so_dong, dong in enumerate(f, start=1):
            yield so_dong, dong.rstrip("\n")


def dich_bao(bam_dong):
    """Tầng 'dịch': mỗi dòng thô thành ('ok', dict) hoặc ('loi', thông báo)."""
    for so_dong, dong in bam_dong:
        try:
            thoi_gian, muc, noi_dung = dong.split("|")
        except ValueError:
            yield "loi", f"dong {so_dong}: khong du 3 thanh phan ({dong!r})"
            continue
        yield "ok", {"thoi_gian": thoi_gian, "muc": muc, "noi_dung": noi_dung}


def loc_muc(bam_bao_cao, muc_muon_lay):
    """Tầng 'lọc': bỏ qua thông báo lỗi, giữ bản ghi đúng mức."""
    for loai, gia_tri in bam_bao_cao:
        if loai == "ok" and gia_tri["muc"] == muc_muon_lay:
            yield gia_tri


def dem_theo_muc(bam_dong):
    """Tiêu thụ pipeline và gom số đếm. Bộ nhớ chỉ chứa các số đếm."""
    dem = {}
    loi = []
    for loai, gia_tri in dich_bao(bam_dong):
        if loai == "loi":
            loi.append(gia_tri)
            continue
        muc = gia_tri["muc"]
        dem[muc] = dem.get(muc, 0) + 1
    return dem, loi


if __name__ == "__main__":
    ten = tao_file_log()

    print("--- 1. chua ai lay gi ---")
    bam = dong_cua(ten)
    print("  da tao generator:", type(bam).__name__)

    print("--- 2. mot pipeline, tieu thu mot lan ---")
    pipeline = loc_muc(dich_bao(dong_cua(ten)), "error")
    print("  lay tung phan tu:", next(pipeline))
    print("  con lai:", list(pipeline))
    print("  lay lan nua:", list(pipeline))

    print("--- 3. dung pipeline moi de dem ---")
    so_dem, cac_loi = dem_theo_muc(dong_cua(ten))
    print("  theo muc:", so_dem)
    print("  loi:", cac_loi)

    print("--- 4. top 2 muc phat sinh nhieu nhat ---")
    top_2 = sorted(so_dem.items(), key=lambda cap: cap[1], reverse=True)[:2]
    print("  top 2:", top_2)
```

### Kết quả chạy thật

```text
python xu_ly_log.py
```

```text
--- 1. chua ai lay gi ---
  da tao generator: generator
--- 2. mot pipeline, tieu thu mot lan ---
  lay tung phan tu: {'thoi_gian': '08:12', 'muc': 'error', 'noi_dung': 'khong ket noi duoc'}
  con lai: [{'thoi_gian': '08:20', 'muc': 'error', 'noi_dung': 'hong file cau hinh'}]
  lay lan nua: []
--- 3. dung pipeline moi de dem ---
  theo muc: {'info': 3, 'warn': 1, 'error': 2}
  loi: ["dong 5: khong du 3 thanh phan ('08:14')"]
--- 4. top 2 muc phat sinh nhieu nhat ---
  top 2: [('info', 3), ('error', 2)]
```

### Đọc lại từng đoạn

**Mục 1 — chưa ai lấy thì chưa có gì chạy.** `dong_cua(ten)` trả về một generator; thân hàm (kể cả `open`) **chưa** chạy. Đây là khác biệt lớn nhất so với một hàm trả về list: hàm trả list thì file đã được đọc xong, bộ nhớ đã chứa hết; còn đây mới chỉ là "hứa sẽ đọc".

**Mục 2 — pipeline có đúng một lượt.** `loc_muc(dich_bao(dong_cua(ten)), "error")` là ba generator lồng nhau; một lời gọi `next(pipeline)` kéo cả ba tầng cùng nhích. Sau khi `list(pipeline)` lấy nốt, generator đã cạn — lượt thứ hai trả `[]` đúng như luật "hết là hết" ở mục 1.2. Muốn đọc lại: **dựng pipeline mới** (gọi lại `dong_cua`), không phải cố dùng lại object cũ.

**Mục 3 — đếm mà không gom.** `dem_theo_muc` duyệt một lượt và chỉ giữ lại các **số đếm** cùng danh sách thông báo lỗi. Nếu file có 2 triệu dòng, bộ nhớ vẫn chỉ cỡ số mức (ở đây là 3) — trừ khi dòng hỏng quá nhiều, vì `loi` lớn theo số dòng hỏng. Đó là đánh đổi thật, và nó là nội dung bài Khó số 1.

**Mục 4 — bài toán "top N" bắt bạn gom lại.** `sorted(...)` phải thấy **toàn bộ** các mục để sắp, nên nó dựng một list. List đó ở đây rất nhỏ (số mức), và đó chính xác là kiểu trường hợp nên sắp xếp: dữ liệu đã được co lại trước khi tới tay `sorted`.

### Ba lỗi mà ví dụ này vừa chặn bạn mắc

1. Nếu `dich_bao` **return** một list thay vì `yield` từng cái, tầng lọc sẽ phải đi qua list đó — mất tính lười.
2. Nếu `dem_theo_muc` dùng `list(dich_bao(...))` rồi mới duyệt, bạn đã nạp cả file vào bộ nhớ mà không cần.
3. Nếu dòng 5 (`08:14`) được xử lý bằng `dong.split("|")` rồi truy cập `phan[2]` thay vì unpack, bạn sẽ nhận `IndexError` — và nó sẽ nằm lẫn với lỗi "dòng thiếu cấu trúc". Bài 03 đã bàn chuyện này: thiếu cấu trúc và sai giá trị là hai họ khác nhau.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
