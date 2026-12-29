# Bài 01 — Ví dụ minh họa tổng hợp

> Track: Nâng cao (Advanced) · Bài 01

Ba câu hỏi thật trên một log truy cập — *ai đã vào trang nào*, *mỗi người vào bao nhiêu lần*, *hai người dẫn đầu* — trả lời bằng **hai cách viết cho từng câu**, và một bộ đếm thao tác để so sánh thay vì đo đồng hồ. Chạy trên CPython 3.11.9 (Windows); mọi con số dưới đây là output thật của chính script này.

```python
# bao_cao_truy_cap.py
"""Ba câu hỏi trên cùng một log truy cập, trả lời bằng hai cách, và đếm thao tác.

Chạy:  python bao_cao_truy_cap.py
"""

from collections import Counter

LOG = [
    ("NV0002", "/home"), ("NV0000", "/login"), ("NV0002", "/home"),
    ("NV0001", "/api"), ("NV0002", "/profile"), ("NV0000", "/home"),
]


def tao_log(so_dong, so_nhom):
    """so_nhom < so_dong: vài người dùng quay lại nhiều lần.
    so_nhom == so_dong: mỗi dòng một người mới - kịch bản xấu nhất."""
    return [(f"NV{i % so_nhom:04d}", f"/trang-{i % 7}") for i in range(so_dong)]


def dem_bang_quet(log):
    """Không dùng dict: mỗi dòng lại quét danh sách nhãn đã biết để tìm chỗ cộng."""
    nhan, so_gop, thao_tac = [], [], 0
    for nguoi, _ in log:
        for vi_tri, ten in enumerate(nhan):
            thao_tac += 1
            if ten == nguoi:
                so_gop[vi_tri] += 1
                break
        else:
            thao_tac += 1
            nhan.append(nguoi)
            so_gop.append(1)
    return dict(zip(nhan, so_gop)), thao_tac


def dem_bang_dict(log):
    dem, thao_tac = Counter(), 0
    for nguoi, _ in log:
        thao_tac += 1
        dem[nguoi] += 1
    return dict(dem), thao_tac


def top_hai_sap_ca_danh_sach(dem):
    """Cách 'cho tiện': sắp toàn bộ rồi cắt."""
    return sorted(dem, key=lambda ten: (-dem[ten], ten))[:2]


def top_hai_mot_vong(dem):
    """Cách theo ràng buộc: một vòng, giữ hai cái tốt nhất."""
    best = []
    for ten, so in dem.items():
        best.append((so, ten))
        best.sort(key=lambda cuoc: (-cuoc[0], cuoc[1]))
        best = best[:2]
    return [ten for _, ten in best]


def mot_kich_thuoc(so_dong, so_nhom):
    log = tao_log(so_dong, so_nhom)
    ket_quet, tac_quet = dem_bang_quet(log)
    ket_dict, tac_dict = dem_bang_dict(log)
    print(f"n = {so_dong:>5}  k = {so_nhom:>5}  |  hai cách trùng kết quả: "
          f"{ket_quet == ket_dict}")
    print(f"          thao tác đếm được - quet: {tac_quet:>7}  dict: {tac_dict:>5}"
          f"  (gap {tac_quet / tac_dict:.1f}x)")
    print(f"          bộ nhớ phụ của dict: {len(ket_dict)} khóa  (log có {len(log)} dòng)")


print("=== 1. Kết quả trên log nhỏ (bản cố định) ===")
print("quet :", dem_bang_quet(LOG)[0])
print("dict :", dem_bang_dict(LOG)[0])
print("top 2 (sap):", top_hai_sap_ca_danh_sach(dem_bang_dict(LOG)[0]))
print("top 2 (mot vòng):", top_hai_mot_vong(dem_bang_dict(LOG)[0]))
print()
print("=== 2. Cùng một hàm, ba cỡ dữ liệu ===")
for dong, nhom in ((6, 4), (100, 4), (1000, 4), (100, 100), (1000, 1000)):
    mot_kich_thuoc(dong, nhom)
```

### Chạy thật

```bash
python bao_cao_truy_cap.py
```

```text
=== 1. Kết quả trên log nhỏ (bản cố định) ===
quet : {'NV0002': 3, 'NV0000': 2, 'NV0001': 1}
dict : {'NV0002': 3, 'NV0000': 2, 'NV0001': 1}
top 2 (sap): ['NV0002', 'NV0000']
top 2 (mot vòng): ['NV0002', 'NV0000']

=== 2. Cùng một hàm, ba cỡ dữ liệu ===
n =     6  k =     4  |  hai cách trùng kết quả: True
          thao tác đếm được - quet:      13  dict:     6  (gap 2.2x)
          bộ nhớ phụ của dict: 4 khóa  (log có 6 dòng)
n =   100  k =     4  |  hai cách trùng kết quả: True
          thao tác đếm được - quet:     250  dict:   100  (gap 2.5x)
          bộ nhớ phụ của dict: 4 khóa  (log có 100 dòng)
n =  1000  k =     4  |  hai cách trùng kết quả: True
          thao tác đếm được - quet:    2500  dict:  1000  (gap 2.5x)
          bộ nhớ phụ của dict: 4 khóa  (log có 1000 dòng)
n =   100  k =   100  |  hai cách trùng kết quả: True
          thao tác đếm được - quet:    5050  dict:   100  (gap 50.5x)
          bộ nhớ phụ của dict: 100 khóa  (log có 100 dòng)
n =  1000  k =  1000  |  hai cách trùng kết quả: True
          thao tác đếm được - quet:  500500  dict:  1000  (gap 500.5x)
          bộ nhớ phụ của dict: 1000 khóa  (log có 1000 dòng)
```

### Đọc lại từng đoạn

**`dem_bang_quet` là `O(n · k)`, trong đó `k` là số nhãn đã gặp.** `for-else` ở đây không phải màu mè: `break` nghĩa là "tìm thấy, cộng vào chỗ cũ", `else` nghĩa là "quét hết mà không thấy, thêm nhãn mới". Nhưng cái giá nằm ở chữ *quét*: vòng trong chạy tới `k` lần cho **mỗi** dòng.

**`dem_bang_dict` là `O(n)`:** mỗi dòng đúng một thao tác băm. Với `k` nhỏ và **cố định** (4 người dùng), hai hàm cùng bậc — khoảng cách 2,2x–2,5x là **hằng số**, đúng như mục 1.4 đã cảnh báo đừng bỏ qua hằng số khi `n` còn nhỏ.

**Kịch bản xấu là `k` tăng theo `n`.** Ba dòng cuối của bảng: 2,5x → 50,5x → 500,5x. Tỉ số xấp xỉ `k / 2`, tức `n / 2` — và `1 000` dòng thì khoảng cách đã là nửa triệu phép so với một nghìn. Đây chính là chỗ "cùng `O(n)`" trở thành "một cái `O(n²)`".

**Bộ nhớ phụ đi theo nhãn, không theo dòng.** `len(ket_dict)` là 4 khi `n = 1 000`, nhưng là 1 000 khi mỗi dòng một người. Cùng một hàm, hai kết luận bộ nhớ khác nhau tùy dữ liệu thật — đó là lý do bộ nhớ phải được phân tích cùng trục với thời gian (mục 1.9).

**`top_hai_sap_ca_danh_sach`: `O(k log k)`.** Sắp rồi cắt là phản xạ tự nhiên, và nó trả giá sắp **toàn bộ**.

**`top_hai_mot_vong`: `O(k)` — dù vẫn gọi `sort`.** Điểm cần thấy: `best` không bao giờ dài quá 3, nên mỗi lần `best.sort()` là sắp một list **có chặn trên cố định**, chi phí không đổi theo `k`. "Không sắp toàn bộ" không có nghĩa là "không được sắp"; nghĩa là **vùng phải sắp không được lớn theo dữ liệu**. Hai hàm cho cùng kết quả `['NV0002', 'NV0000']` — cũng vì cả hai đều dùng cùng một quy tắc tie-break `(-số lượt, tên)`, thứ mà bài sẽ dùng đi dùng lại khi cần output deterministic.

### Ba điều ví dụ này vừa chặn bạn mắc

1. **Đừng kết luận bằng mắt.** Không có dòng nào trong ví dụ này "chạy nhanh hơn" — chỉ có số thao tác đếm được và hai biến `n`, `k` được tách riêng.
2. **Cùng một hàm có thể hai bậc trên hai loại dữ liệu.** Quét-nhãn là `O(n)` khi `k` chặn, `O(n²)` khi `k` tăng theo `n`. Nói "hàm này `O(n)`" mà không nói `k` là gì thì chưa phải phân tích.
3. **Sắp toàn bộ để lấy top 2 là trả giá thật**, và cách sửa không phải "viết thuật toán huyền bí" mà là **giữ vùng làm việc bị chặn**.

Tự thử thêm (không bắt buộc): đổi `dem_bang_quet` thành **hai lần quét** cho mỗi dòng — `if nguoi not in nhan:` rồi `nhan.index(nguoi)` — và đếm lại thao tác. Đo sẵn để đối chiếu: ở `n = 100, k = 4` số thao tác đi từ 250 lên 442 (~1,8 lần), nhưng ở `n = 100, k = 100` thì vẫn là 5 050 — **không đổi**. Trả lời hai câu: vì sao hai lần quét chỉ tốn gần gấp đôi ở kịch bản thứ nhất, và bậc của hàm có thay đổi không ở kịch bản nào?

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
