# Bài 10 — Ví dụ minh họa tổng hợp

> Track: Nâng cao (Advanced) · Bài 10

Ba dụng cụ trên cùng một workload, theo đúng thứ tự quy trình: `timeit` để biết một mảnh code đáng đo hay chưa, `cProfile` + `pstats` để tìm **tên** chỗ ngốn thời gian và **số lần gọi**, `tracemalloc` để tìm **dòng source** cấp phát — rồi đổi **một** thứ và kiểm hành vi không đổi. Chạy trên CPython 3.11.9 (Windows 10). Transcript dưới đây **giống hệt nhau** qua các lần chạy, vì nó chỉ in boolean, tên hàm và số đếm: **không có giây, không có byte**.

```python
# do_dan.py
"""Do -> tim diem nghet -> gia thiet -> doi MOT thu -> do lai -> van dang.

Chạy:  python do_dan.py
"""

import io
import os
import re
import sys
import tracemalloc
from cProfile import Profile
from pstats import Stats
from timeit import repeat

DONG = [f"kh-{i % 40}" for i in range(4000)]
TRUONG = sorted({f"kh-{i}" for i in range(40)})


def tong_the_cham(dong):
    """Ban goc: tim 'truong thuoc nhom' bang vong lap long + list membership."""
    bang = {}
    for ma in dong:
        dem_truoc = 0
        for t in TRUONG:                      # O(m) moi dong -> O(n*m)
            if t < ma:
                dem_truoc += 1
        bang[ma] = bang.get(ma, 0) + 1
    return bang


def dem_nhay(dong):
    """Ban goc 2: tai vat hoa trung tin va in bang ket qua."""
    ket = {}
    for ma in dong:
        if ma in list(ket):                    # list(ket) moi vong -> allocation + O(k)
            ket[ma] += 1
        else:
            ket[ma] = 1
    return ket


def tong_the_nhanh(dong):
    """Sau: mot dict dem, khong vong lap trong."""
    bang = {}
    for ma in dong:
        bang[ma] = bang.get(ma, 0) + 1
    return bang


def do_bang_timeit():
    print("=== 1. timeit.repeat: bao nhieu lan do, co duong khong ===")
    truoc = repeat("tong_the_cham(DONG)", globals=globals(), number=2, repeat=3)
    sau = repeat("tong_the_nhanh(DONG)", globals=globals(), number=20, repeat=3)
    print(" so lan do moi ben:", len(truoc), len(sau), "| duong all:",
          all(x > 0 for x in truoc + sau))
    print(" ket qua hai ban giong nhau (hanh vi giu nguyen):",
          tong_the_cham(DONG) == tong_the_nhanh(DONG))


def tim_diem_nghet():
    print("\n=== 2. cProfile: ten ham + so lan goi, khong lay giay lam bang chung ===")
    prof = Profile()
    prof.enable()
    ket = dem_nhay(DONG[:600])
    prof.disable()
    ten, sosanh = [], {}
    buf = io.StringIO()
    Stats(prof, stream=buf).strip_dirs().sort_stats("cumulative").print_stats(8)
    for line in buf.getvalue().split("\n"):
        m = re.match(r"^\s*([\d/]+)\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+(\S+)\((\w+)\)", line)
        if m:
            ten.append(m.group(3))
            sosanh[m.group(3)] = m.group(1)
    print(" ham duoc goi trong workload:", [t for t in ("dem_nhay", "list") if t in ten])
    print(" ham dau theo cumulative:", ten[0] if ten else "?")
    print(" ncalls cua dem_nhay:", sosanh.get("dem_nhay"))
    print(" ket qua demo du 600 dong:", len(ket) > 0)


def do_voi_tracemalloc():
    print("\n=== 3. tracemalloc: bang chung phan bo theo dong nguon ===")
    tracemalloc.start()
    snap_truoc = tracemalloc.take_snapshot()
    giu = [list(range(200)) for _ in range(300)]        # DONG_NGUON
    current, peak = tracemalloc.get_traced_memory()
    snap_sau = tracemalloc.take_snapshot()
    so_sanh = snap_sau.compare_to(snap_truoc, "lineno")
    tracemalloc.stop()
    print(" current > 0:", current > 0, "| peak >= current:", peak >= current)
    print(" so nhom thong ke:", len(so_sanh) > 0, "| tong delta duong:",
          sum(s.size_diff for s in so_sanh) > 0)
    ten = re.search(r"([^/\\]+):\d+:", str(so_sanh[0]))
    print(" nhom lon nhat thuoc file dang chay:",
          bool(ten) and ten.group(1) == os.path.basename(__file__))
    print(" getsizeof la nong:", sys.getsizeof(giu) < sum(sys.getsizeof(x) for x in giu))
    del giu


def doi_mot_thu():
    print("\n=== 4. Doi MOT thu, kiem hanh vi giu nguyen ===")
    truc = tong_the_cham(DONG)
    sau_nhanh = tong_the_nhanh(DONG)
    print(" cung so khoa:", len(truc) == len(sau_nhanh), "| cung gia tri:", truc == sau_nhanh)
    print(" tong dem = so dong:", sum(sau_nhanh.values()) == len(DONG))
    print(" (thoi gian tuyet doi cua hai ben la QUAN SAT tren may soan bai, khong in ra day)")


def main():
    do_bang_timeit()
    tim_diem_nghet()
    do_voi_tracemalloc()
    doi_mot_thu()
    print("\nOK do_dan")


main()
```

### Chạy thật

```bash
python do_dan.py
```

```text
=== 1. timeit.repeat: bao nhieu lan do, co duong khong ===
 so lan do moi ben: 3 3 | duong all: True
 ket qua hai ban giong nhau (hanh vi giu nguyen): True

=== 2. cProfile: ten ham + so lan goi, khong lay giay lam bang chung ===
 ham duoc goi trong workload: ['dem_nhay']
 ham dau theo cumulative: dem_nhay
 ncalls cua dem_nhay: 1
 ket qua demo du 600 dong: True

=== 3. tracemalloc: bang chung phan bo theo dong nguon ===
 current > 0: True | peak >= current: True
 so nhom thong ke: True | tong delta duong: True
 nhom lon nhat thuoc file dang chay: True
 getsizeof la nong: True

=== 4. Doi MOT thu, kiem hanh vi giu nguyen ===
 cung so khoa: True | cung gia tri: True
 tong dem = so dong: True
 (thoi gian tuyet doi cua hai ben la QUAN SAT tren may soan bai, khong in ra day)

OK do_dan
```

### Điều program này cố tình **không** in

**Không một con số thời gian nào.** `repeat` ở khối 1 trả về ba giá trị mỗi bên và chương trình chỉ in **`3 3`** (số lần đo) và **`True`** (tất cả dương). Lý do nằm ngay trong mục 1.2: các lần đo khác nhau, và `min()` chỉ là *cận dưới xấp xỉ ít bị nhiễu trên máy này lúc này*. Nếu transcript ghi "0,42 s" thì người học ở máy khác hoặc lúc máy đang tải sẽ thấy "sai", dù code của họ **đúng** — đó là loại gate sai mà bài này cấm. Cái được bảo đảm để so sánh giữa hai bản là dòng `hanh vi giu nguyen: True`.

**Ba thứ profiler để lại, và đều an toàn để đọc:** `dem_nhay` là hàm xuất hiện trong báo cáo, `dem_nhay` cũng là hàm **dầu bảng cumulative** cho workload này, và `ncalls` của nó là **1** — một lần gọi, không phải "rẻ". Chính vì `ncalls` nhỏ mà `cumtime` đầu bảng, nên thủ phạm không phải bản thân `dem_nhay` mà là **việc bên trong nó**: `list(ket)` được dựng ở mỗi vòng. Muốn thấy đúng chỗ đó bằng số, nhìn cột `ncalls` của `list` trong bản in đầy đủ — và đó là lý do mục 1.3 nói `ncalls` là cột nên đọc **trước** cột thời gian: nó máy-mộc-an toàn hơn.

`tracemalloc` ở khối 3 được trình bày bằng **hướng**, không bằng độ lớn: `current > 0`, `peak >= current`, "tổng delta dương", "nhóm lớn nhất thuộc file đang chạy". Bốn boolean đó nói được điều quan trọng nhất — *có một dòng source cụ thể đang cấp phát, và bạn tìm ra nó* — mà không cần một ngưỡng byte nào. (Dòng kiểm tra cố tình so **tên file đang chạy**, không so một cái tên cứng: copy file đi đâu, đổi tên thành gì, kết luận vẫn đúng.) Dòng cuối của khối là lời nhắc Bài 05: `getsizeof` của cái list **nhỏ hơn** tổng `getsizeof` các phần tử nó trỏ tới, vì nó chỉ đếm phần **của chính nó**.

**Khối 4 là điều khiến ba khối trên không vô nghĩa.** Hai hàm trả về cùng một dict (`cung gia tri: True`), cùng 40 khóa, và tổng số lần đếm đúng bằng số dòng vào (`tong dem = so dong: True`). Đó là "verify behaviour unchanged" trong quy trình 1.1: tối ưu mà không có dòng so sánh này thì chỉ là **viết lại chưa được kiểm chứng**.

### Ba câu tự kiểm trước khi rời trang này

1. Bạn vừa đổi **mấy** thứ trong khối 4? Nếu trả lời được "một", nói xem đó là đích nào trong bốn đích của mục 1.5.
2. Vì sao `ncalls = 1` của `dem_nhay` không mâu thuẫn với việc nó đứng đầu `cumulative`?
3. Nếu chạy khối 3 với `tracemalloc` **bật suốt** vòng lặp 4000 lần cấp phát, con số nào trong output có thể đổi, và con số nào không? (Đo nếu chưa chắc — và nhớ rằng `tracemalloc` có overhead: đó là nội dung, không phải điều kiện biên.)

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
