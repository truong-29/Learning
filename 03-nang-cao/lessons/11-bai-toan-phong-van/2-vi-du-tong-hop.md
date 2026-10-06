# Bài 11 — Ví dụ minh họa tổng hợp

> Track: Nâng cao (Advanced) · Bài 11

Một đề bài duy nhất, đi từ đầu tới cuối qua **mười bước** của mục 1.1 — và mỗi bước để lại một dòng in ra kiểm được. Transcript **giống hệt nhau** qua mọi lần chạy trên CPython 3.11.9 (Windows 10): nó chỉ có số đếm, danh sách số nguyên và boolean; **không có giây**.

## 🧭 Đề bài (tự soạn cho bài này)

Một dây chuyền in ca làm việc ghi lại **chỉ số tiêu hao** theo từng giờ. Với một danh sách chỉ số (có thể âm sau khi trừ ngưỡng ca trực), một **ca đạt chuẩn** là `k` giờ liên tiếp có tổng chỉ số **lớn hơn hoặc bằng** `nguong`.

**Input:** `dong` — danh sách số nguyên; `k` — số nguyên, điều kiện tiên quyết `k >= 1`; `nguong` — số nguyên.
**Output:** số cửa sổ `k` phần tử liên tiếp có tổng `>= nguong`. Một con số — không có chuyện "một trong các đáp án".
**Ngoài hợp đồng:** `k < 1` không phải dữ liệu hợp lệ; `k > len(dong)` thì hợp lệ và đáp án là `0`.

## 📄 `giai_de.py`

```python
# giai_de.py
"""Doc de -> hop dong -> brute force -> phan thua -> invariant -> cau truc -> do phuc tap -> bien.

Chay:  python giai_de.py
"""

DONG = [4, -1, 3, 3, -2, 5, 1, 0, 2, 6]
K = 3
NGUONG = 5


def dem_vet_can(dong, k, nguong):
    """Ban dau tien, va la chuan doi chieu. Tra (so_cua_so_dat, so_phep_cong)."""
    so, cong = 0, 0
    for i in range(len(dong) - k + 1):
        tong = 0
        for j in range(k):
            cong += 1
            tong += dong[i + j]
        if tong >= nguong:
            so += 1
    return so, cong


def dem_cua_so(dong, k, nguong):
    """Ban sau khi tim ra phan thua: mot phan tu vao, mot phan tu ra."""
    if k > len(dong):
        return 0, 0, []
    tong = sum(dong[:k])
    cong = k - 1
    so = 1 if tong >= nguong else 0
    cho_dau = [0] if tong >= nguong else []
    for i in range(k, len(dong)):
        cong += 2
        tong += dong[i] - dong[i - k]
        if tong >= nguong:
            so += 1
            cho_dau.append(i - k + 1)
    return so, cong, cho_dau


def kiem_bat_bien(dong, k):
    """Sau moi buoc dich: 'tong' bang dung tong k phan tu cuoi."""
    if k > len(dong):
        return True
    tong = sum(dong[:k])
    dung = True
    for i in range(k, len(dong)):
        tong += dong[i] - dong[i - k]
        dung = dung and (tong == sum(dong[i - k + 1:i + 1]))
    return dung


so_vet, cong_vet = dem_vet_can(DONG, K, NGUONG)
so_cua, cong_cua, vi_tri = dem_cua_so(DONG, K, NGUONG)

print("=== 1-2. de va hop dong ===")
print(" dau vao:", "danh sach so nguyen, k >= 1, nguong la so nguyen")
print(" dau ra:", "so cua so k dai lien ke co tong >= nguong (mot con so)")
print(" kieu output:", "don nhat - chi mot con so, khong co thu tu can chuan hoa")

print("=== 3-4. brute force va phan thua ===")
print(" brute:", so_vet, "| so phep cong:", cong_vet)
print(" phan thua: tong cua cua so sau tinh lai", K - 1, "phan tu da tinh o cua so truoc")

print("=== 5-7. invariant va ban sau ===")
print(" cua so:", so_cua, "| phep cong+tru:", cong_cua, "| vi tri dat:", vi_tri)
print(" bat bien 'tong = k phan tu cuoi' dung moi buoc:", kiem_bat_bien(DONG, K))
print(" hai ban cung ket qua:", so_vet == so_cua)

print("=== 8. do phuc tap theo so phep, khong theo giay ===")
n, k = 1000, 50
print(" hinh thuc brute:", "(n - k + 1) * k")
print(" hinh thuc cua so:", "(k - 1) + 2 * (n - k)")
print(" n=1000, k=50 -> brute:", (n - k + 1) * k, "| cua so:", (k - 1) + 2 * (n - k))
print(" brute nhieu phep hon:", (n - k + 1) * k > (k - 1) + 2 * (n - k))
large = [(i % 9) - 4 for i in range(n)]
a = dem_vet_can(large, k, 3)[0]
b = dem_cua_so(large, k, 3)[0]
print(" workload n=1000: hai ban cung so cua so:", a == b, a)

print("=== 9-10. bien, chay that chu khong nghi ra ===")
cases = [
    ([], 3, 5),
    ([7], 1, 7),
    ([7], 1, 8),
    ([4, -1, 3, 3, -2, 5, 1, 0, 2, 6], 10, 5),
    ([4, -1, 3, 3, -2, 5, 1, 0, 2, 6], 11, 5),
    ([-5, -2, -9, -1], 2, -6),
    ([0, 0, 0], 2, 0),
    ([1, 1, 1], 1, 0),
]
for dong, kk, ng in cases:
    v = dem_vet_can(dong, kk, ng)[0]
    c = dem_cua_so(dong, kk, ng)[0]
    print(" n=%d k=%d nguong=%d -> %d | hai ban khop: %s" % (len(dong), kk, ng, v, v == c))

print("=== ket luan cua vong 10 buoc ===")
print(" brute O(n*k) -> cua so O(n): do mot vong lap trong bi loai, khong do cache")
print(" bo nho phu cua viec GIU TONG: O(1) o ca hai ban")
print(" (ban nay giu them danh sach vi tri de in ra kiem chung - do la output, khong phai bo nho phu)")
print(" dieu kien tien quyet: k >= 1; k > n la hop le va tra 0")
```

### Chạy thật

```bash
python giai_de.py
```

```text
=== 1-2. de va hop dong ===
 dau vao: danh sach so nguyen, k >= 1, nguong la so nguyen
 dau ra: so cua so k dai lien ke co tong >= nguong (mot con so)
 kieu output: don nhat - chi mot con so, khong co thu tu can chuan hoa
=== 3-4. brute force va phan thua ===
 brute: 5 | so phep cong: 24
 phan thua: tong cua cua so sau tinh lai 2 phan tu da tinh o cua so truoc
=== 5-7. invariant va ban sau ===
 cua so: 5 | phep cong+tru: 16 | vi tri dat: [0, 1, 3, 5, 7]
 bat bien 'tong = k phan tu cuoi' dung moi buoc: True
 hai ban cung ket qua: True
=== 8. do phuc tap theo so phep, khong theo giay ===
 hinh thuc brute: (n - k + 1) * k
 hinh thuc cua so: (k - 1) + 2 * (n - k)
 n=1000, k=50 -> brute: 47550 | cua so: 1949
 brute nhieu phep hon: True
 workload n=1000: hai ban cung so cua so: True 318
=== 9-10. bien, chay that chu khong nghi ra ===
 n=0 k=3 nguong=5 -> 0 | hai ban khop: True
 n=1 k=1 nguong=7 -> 1 | hai ban khop: True
 n=1 k=1 nguong=8 -> 0 | hai ban khop: True
 n=10 k=10 nguong=5 -> 1 | hai ban khop: True
 n=10 k=11 nguong=5 -> 0 | hai ban khop: True
 n=4 k=2 nguong=-6 -> 0 | hai ban khop: True
 n=3 k=2 nguong=0 -> 2 | hai ban khop: True
 n=3 k=1 nguong=0 -> 3 | hai ban khop: True
=== ket luan cua vong 10 buoc ===
 brute O(n*k) -> cua so O(n): do mot vong lap trong bi loai, khong do cache
 bo nho phu cua viec GIU TONG: O(1) o ca hai ban
 (ban nay giu them danh sach vi tri de in ra kiem chung - do la output, khong phai bo nho phu)
 dieu kien tien quyet: k >= 1; k > n la hop le va tra 0
```

## 🔍 Đọc transcript theo từng bước

**Bước 1–2 — hợp đồng trước, code sau.** Ba dòng đầu không chứa kết quả nào; chúng chứa **phạm vi dữ liệu** và **kiểu output**. Viết được ba dòng đó là trả lời xong câu "bài này yêu cầu gì", và nó chặn sẵn hai lỗi về sau: quên rằng chỉ số có thể âm, và để kết quả phụ thuộc thứ tự duyệt.

**Bước 3 — brute force không phải phần xấu.** `dem_vet_can` cho `5`, và nó là **chuẩn đối chiếu**. Trong phỏng vấn, nói ra bản chậm trước có hai tác dụng: cho thấy bạn có một điểm xuất phát đúng, và tạo ra thứ để so khi bản nhanh xong. `24` là cái giá thật của nó, đếm được từng phép cộng.

**Bước 5 — chỉ một câu hỏi.** *"Cái gì được tính lại?"* Cửa sổ sau tính lại `k - 1` phần tử mà cửa sổ trước đã cộng. Đó là toàn bộ cơ sở của bản thứ hai — không phải "dùng `deque` cho xịn", mà là bỏ đúng phần trùng.

**Bước 6 — bất biến, viết ra được thành một dòng kiểm.** `kiem_bat_bien` không kiểm tra kết quả cuối; nó kiểm **tuyên bố giữa đường**: sau mỗi lần dịch, `tong` bằng đúng tổng `k` phần tử kết thúc tại vị trí hiện tại. Đây là chỗ khác nhau giữa "code chạy ra đáp án" và "code chạy ra đáp án vì một lý do".

**Bước 8 — độ phức tạp bằng số phép, không bằng giây.** `47550` và `1949` là hai **công thức** (Bài 01 mục 1.6: lồng nhau thì nhân) áp vào `n = 1000, k = 50`, không phải hai phép đo. Dòng `workload n=1000: ... True 318` có vai trò khác: nó chứng minh hai công thức mô tả **cùng một hàm đang chạy**, trên dữ liệu 1000 phần tử — không phải chỉ trên ví dụ bé.

**Bước 10 — biên là tám dòng, không phải một câu "đã kiểm edge case".** Chín dòng `n=... k=...` chạy trên dữ liệu thật, bao gồm: rỗng, một phần tử, `k = n`, `k > n`, toàn số âm, và `nguong` thấp hơn mọi tổng. `n=1 k=1 nguong=7 -> 1` là ca duy nhất vừa khít ngưỡng; `n=4 k=2 nguong=-6 -> 0` là chỗ "khởi tạo `tot = 0`" sẽ trả lời sai nếu bạn đổi bài toán thành tìm tổng **lớn nhất**.

## 🗣️ Ba câu người phỏng vấn hỏi, và câu trả lời nằm ở dòng nào

| Câu hỏi | Trả lời bằng |
|---|---|
| "Ý tưởng chính là gì?" | dòng `phan thua: ... tinh lai 2 phan tu` — bỏ vòng lặp trong |
| "Vì sao bản mới đúng?" | dòng `bat bien ... True` và `hai ban cung ket qua: True` |
| "Đánh đổi gì?" | dòng kết luận: `O(n*k) -> O(n)` về số phép, `O(1)` bộ nhớ phụ **cả hai bản** — ở bài này không đánh đổi bộ nhớ lấy thời gian |

Và một câu không nên trả lời: *"bản nhanh chạy bao lâu?"* — bài này không có con số đó, và không cần nó (Bài 10 mục 1.2: `min()` chỉ là cận dưới xấp xỉ ít bị nhiễu trên một máy, còn ở đây thì chương trình thậm chí chưa tồn tại để đo).

## ➡️ Bài tập

- [Dễ](bai-tap/de.md) — năm đề, mỗi đề thuộc một họ đã học ở mục 1.2–1.7.
- [Trung bình](bai-tap/trung-binh.md) — ba đề phải **tự viết bất biến** và **tự nêu độ phức tạp**.
- [Khó](bai-tap/kho.md) — ba đề phải **chọn** giữa các cách và bảo vệ lựa chọn bằng số phép.
- Bí? [Gợi ý hướng dẫn](goi-y/huong-dan.md) — câu hỏi và mục cần đọc lại, không có lời giải.
