# Bài 03 — Ví dụ minh họa tổng hợp

> Track: Nâng cao (Advanced) · Bài 03

Một **bảng xếp hạng** nhỏ, đi qua đủ bốn việc của bài này: dựng thứ tự có tie-break (và chứng minh tính ổn định làm việc đó hộ ta), tra hạng bằng tìm nhị phân trên **cột đã sắp**, thấy điều gì xảy ra khi cột **chưa** sắp, và lấy top-3 bằng ba cách có cùng kết quả. Chạy trên CPython 3.11.9 (Windows); mọi output dưới đây là thật.

```python
# bang_xep_hang.py
"""Bảng xếp hạng: sắp có tie-break, tìm hạng bằng nhị phân, lấy top-3 bằng ba cách.

Chạy:  python bang_xep_hang.py
"""

import heapq
from bisect import bisect_left

DIEM = [88, 48, 87, 94, 30, 48, 84, 78, 16, 52]
MA = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
HOC_VIEN = list(zip(MA, DIEM))


def bang_giam_dan(hoc_vien):
    """Điểm giảm dần; hòa điểm thì mã tăng dần (A trước B)."""
    return sorted(hoc_vien, key=lambda hv: (-hv[1], hv[0]))


def bang_hai_lan_sap(hoc_vien):
    """Kỹ thuật chỉ dùng tính ổn định: sắp tiêu chí phụ trước, rồi tiêu chí chính."""
    theo_ma = sorted(hoc_vien, key=lambda hv: hv[0])
    return sorted(theo_ma, key=lambda hv: hv[1], reverse=True)


def ti_moi_nhi_phan(cot_khoa, x):
    """Cột khoa PHAI được sắp tăng dần. Trả về chỉ số, hoặc -1."""
    trai, phai = 0, len(cot_khoa)
    while trai < phai:
        giua = (trai + phai) // 2
        if cot_khoa[giua] < x:
            trai = giua + 1
        else:
            phai = giua
    return trai if trai < len(cot_khoa) and cot_khoa[trai] == x else -1


def hang_cua(danh_nghia, ma_can_tim):
    """Hạng của một mã, bằng cách tra từ điển chứ không tìm nhị phân."""
    hang = {ma: vi_tri + 1 for vi_tri, (ma, _) in enumerate(danh_nghia)}
    return hang[ma_can_tim]


def top_ba_sap_ca_bang(diem):
    return sorted(diem, reverse=True)[:3]


def top_ba_giu_vung(diem):
    """Một lượt duyệt, giữ đúng 3 phần tử lớn nhất — bộ nhớ không đổi."""
    top = []
    for x in diem:
        top.append(x)
        top.sort(reverse=True)
        del top[3:]
    return top


print("=== 1. Hai cách dựng bảng, một kết quả ===")
goc = bang_giam_dan(HOC_VIEN)
print("mot key      :", goc)
print("hai lan sap  :", bang_hai_lan_sap(HOC_VIEN))
print("giong nhau   :", goc == bang_hai_lan_sap(HOC_VIEN))
print()
print("=== 2. Tìm hạng trên cột ĐÃ sắp xếp ===")
cot_diem_giam = [d for _, d in goc]
print("cột điểm giảm dần:", cot_diem_giam)
print("tăng dần để tra  :", sorted(cot_diem_giam))
choi = [84, 94, 16, 50]
tang = sorted(cot_diem_giam)
for d in choi:
    print(f"  diem {d:>3}: nhi phan={ti_moi_nhi_phan(tang, d):>3} | bisect_left={bisect_left(tang, d):>3}"
          f" | co trong bang: {d in tang}")
print()
print("=== 3. Cùng dữ liệu nhưng CHƯA sắp xếp ===")
chua_sap = [d for _, d in HOC_VIEN]
print("cột chưa sắp:", chua_sap)
for d in (88, 48, 94):
    print(f"  diem {d:>3}: nhi phan={ti_moi_nhi_phan(chua_sap, d):>3} | bisect_left={bisect_left(chua_sap, d):>3}"
          f" | chi so that={chua_sap.index(d)}")
print()
print("=== 4. Top 3 bằng ba cách ===")
print("sap ca bang   :", top_ba_sap_ca_bang(DIEM))
print("giu vung      :", top_ba_giu_vung(DIEM))
print("nlargest      :", heapq.nlargest(3, DIEM))
print("giong nhau    :", top_ba_sap_ca_bang(DIEM) == heapq.nlargest(3, DIEM) == top_ba_giu_vung(DIEM))
print()
print("=== 5. Hạng của một học viên ===")
print("hạng của 'G':", hang_cua(goc, "G"), "| bang:", goc)
```

### Chạy thật

```bash
python bang_xep_hang.py
```

```text
=== 1. Hai cách dựng bảng, một kết quả ===
mot key      : [('D', 94), ('A', 88), ('C', 87), ('G', 84), ('H', 78), ('J', 52), ('B', 48), ('F', 48), ('E', 30), ('I', 16)]
hai lan sap  : [('D', 94), ('A', 88), ('C', 87), ('G', 84), ('H', 78), ('J', 52), ('B', 48), ('F', 48), ('E', 30), ('I', 16)]
giong nhau   : True

=== 2. Tìm hạng trên cột ĐÃ sắp xếp ===
cột điểm giảm dần: [94, 88, 87, 84, 78, 52, 48, 48, 30, 16]
tăng dần để tra  : [16, 30, 48, 48, 52, 78, 84, 87, 88, 94]
  diem  84: nhi phan=  6 | bisect_left=  6 | co trong bang: True
  diem  94: nhi phan=  9 | bisect_left=  9 | co trong bang: True
  diem  16: nhi phan=  0 | bisect_left=  0 | co trong bang: True
  diem  50: nhi phan= -1 | bisect_left=  4 | co trong bang: False

=== 3. Cùng dữ liệu nhưng CHƯA sắp xếp ===
cột chưa sắp: [88, 48, 87, 94, 30, 48, 84, 78, 16, 52]
  diem  88: nhi phan= -1 | bisect_left= 10 | chi so that=0
  diem  48: nhi phan= -1 | bisect_left=  0 | chi so that=1
  diem  94: nhi phan= -1 | bisect_left= 10 | chi so that=3

=== 4. Top 3 bằng ba cách ===
sap ca bang   : [94, 88, 87]
giu vung      : [94, 88, 87]
nlargest      : [94, 88, 87]
giong nhau    : True

=== 5. Hạng của một học viên ===
hạng của 'G': 4 | bang: [('D', 94), ('A', 88), ('C', 87), ('G', 84), ('H', 78), ('J', 52), ('B', 48), ('F', 48), ('E', 30), ('I', 16)]
```

### Đọc lại từng chỗ thiết kế

**Mục 1 chứng minh tính ổn định bằng code, không bằng lời.** `B` và `F` cùng 48 điểm và giữ nguyên thứ tự `B` trước `F` ở cả hai cách dựng. Cách "hai lần sắp" sắp **tiêu chí phụ trước** rồi đến **tiêu chí chính**: vì lần sắp sau không đổi thứ tự tương đối của những bản ghi bằng key, nên tie-break theo mã còn nguyên. Cách một-lần-dùng-tuple `(-diem, ma)` ngắn hơn và *hiển ngôn* hơn — đó là lựa chọn mà bạn nên giải thích được khi bị hỏi.

**Mục 2: cột tra và cột hiển thị không cùng chiều.** Bảng hiển thị **giảm dần**, nhưng `bisect_left` cần cột **tăng dần**. Nên có `tang = sorted(cot_diem_giam)` riêng. Chỗ này là nguồn của lỗi "kết quả trả về vẫn là số, chỉ sai" — xem Lỗi thường gặp số 8.

**Mục 2 cũng chỉ ra `bisect_left ≠ tìm thấy`.** Với `d = 50` (không có trong bảng), `bisect_left` trả **4** — đó là *vị trí chèn*, một câu trả lời đúng cho một câu hỏi khác. Hàm tự viết của ta trả `-1` vì nó được viết cho câu "có ở đây không".

**Mục 3 là chỗ đáng sợ nhất của bài.** Trên cột chưa sắp, cả `ti_moi_nhi_phan` lẫn `bisect_left` đều trả lời cho ba giá trị **có thật** trong bảng: `-1`, và `10` (tức "chèn vào sau cùng"). Không exception, không warning. Đây là lý do tiền đề "dữ liệu đã sắp" phải được **viết thành docstring và được test**, không được nằm trong đầu người viết.

**Mục 4: ba cách cùng kết quả, ba mô hình chi phí.** `sorted(...)[:3]` là `O(n log n)` và cần `O(n)` bản sao; `nlargest` là `O(n log k)`; `top_ba_giu_vung` gọi `sort()` trên một list **không bao giờ dài quá 4**, nên mỗi dòng tốn một hằng số, tổng là `O(n)` — đó chính là kỹ thuật "vùng làm việc bị chặn" đã dùng ở Bài 01. Với 10 dòng thì cả ba như nhau; khác biệt chỉ xuất hiện khi `n` lớn, và đó là nội dung của mục 1.1 Bài 01.

**Mục 5: đổi tìm kiếm lấy tra cứu.** `hang_cua` dựng một dict `{mã: hạng}` một lần `O(n)`, mỗi câu hỏi sau `O(1)` trung bình. Nếu bạn có sẵn dict đó thì tìm nhị phân theo **mã** là vô nghĩa; ngược lại, nếu câu hỏi là "điểm 84 thì hạng mấy" (theo **giá trị**, có trùng) thì dict không giúp và `bisect` trên cột điểm mới là công cụ.

### Ba điều ví dụ này vừa chặn bạn mắc

1. **Dựng thứ tự bằng hai lần sắp là hợp lệ, nhưng phải gọi tên được lý do**: nó dựa vào tính ổn định, một bảo đảm của ngôn ngữ — không phải trùng hợp may mắn.
2. **Tiền đề của tìm nhị phân phải thành văn bản trong code** (docstring, tên biến `cot_da_sap`, hoặc một phép kiểm `all(a[i] <= a[i+1])` lúc debug).
3. **"Có kết quả" không phải "kết quả đúng"**: mục 3 trả về những con số hoàn toàn hợp lệ cho dữ liệu sai tiền đề.

Tự thử thêm (không bắt buộc): bảng này có **hai** học viên cùng 48 điểm. Hãy trả lời bằng `bisect_left`/`bisect_right` trên cột điểm tăng dần: có bao nhiêu người đạt ≥ 84? Bao nhiêu người đạt đúng 48? Kiểm chứng lại bằng `sum(1 for ...)` rồi giải thích vì sao hai con số đó đến từ **hai phép** `bisect` chứ không phải một phép.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
