# Bài 06 — Ví dụ minh họa tổng hợp

> Track: Trung cấp (Intermediate) · Bài 06

## 💡 Ví dụ minh họa tổng hợp

Một file thô do người bán gửi lên (CSV), trong đó **có dòng hỏng**. Việc của chương trình: đọc từng dòng, giữ lại dòng dùng được, gom doanh thu theo khu vực, ghi ra JSON **đọc được bằng mắt**, và vẫn cho biết dòng nào bị loại vì sao.

Chạy từng bước trong một thư mục trống.

### Bước 1 — CSV → kiểm tra từng dòng → JSON

```python
# doi_du_lieu.py
"""Đọc CSV thô, lọc dòng hỏng, gom theo khu vực, ghi báo cáo JSON."""
import csv
import json

DU_LIEU_THO = """ngay,khu_vuc,mat_hang,so_luong,don_gia
05-10,mien-nam,Ao,12,250000
05-10,mien-bac,Quan,8,320000
06-10,mien-nam,Ao,,250000
06-10,mien-trung,Giay,5,abc
07-10,mien-nam,Non,3,90000
"""


def tao_file_tho(ten="don_hang.csv"):
    """Tạo file thô để có dữ liệu thử (trong dự án thật, người khác gửi nó)."""
    with open(ten, "w", encoding="utf-8", newline="") as f:
        f.write(DU_LIEU_THO)
    return ten


def doc_don(ten_file):
    """Trả về (danh sách đơn hợp lệ, danh sách thông báo lỗi). Không ném lỗi."""
    don, loi = [], []
    with open(ten_file, encoding="utf-8", newline="") as f:
        for so_dong, dong in enumerate(csv.DictReader(f), start=2):
            try:
                so_luong = int(dong["so_luong"])
                don_gia = int(dong["don_gia"])
            except ValueError as e:
                loi.append(f"dong {so_dong}: {e}")
                continue
            don.append({
                "ngay": dong["ngay"],
                "khu_vuc": dong["khu_vuc"],
                "mat_hang": dong["mat_hang"],
                "thanh_tien": so_luong * don_gia,
            })
    return don, loi


def theo_khu_vuc(don):
    ghe = {}
    for d in don:
        ghe[d["khu_vuc"]] = ghe.get(d["khu_vuc"], 0) + d["thanh_tien"]
    return sorted(ghe.items(), key=lambda cap: cap[1], reverse=True)


def ghi_bao_cao(don, loi, ten="bao_cao.json"):
    bao_cao = {
        "don": don,
        "doanh_thu_theo_khu_vuc": dict(theo_khu_vuc(don)),
        "so_don_loai": len(loi),
    }
    with open(ten, "w", encoding="utf-8") as f:
        json.dump(bao_cao, f, ensure_ascii=False, indent=2, sort_keys=True)
    return bao_cao


if __name__ == "__main__":
    du_lieu = tao_file_tho()
    don, loi = doc_don(du_lieu)
    bao_cao = ghi_bao_cao(don, loi)

    print(f"Doc {len(don) + len(loi)} dong: nhan {len(don)}, loai {len(loi)}")
    for thong_bao in loi:
        print("  -", thong_bao)
    print("Doanh thu theo khu vuc:", theo_khu_vuc(don))
    print("Trong file bao_cao.json:", len(bao_cao["don"]), "don")
```

```text
python doi_du_lieu.py
```

```text
Doc 5 dong: nhan 3, loai 2
  - dong 4: invalid literal for int() with base 10: ''
  - dong 5: invalid literal for int() with base 10: 'abc'
Doanh thu theo khu vuc: [('mien-nam', 3270000), ('mien-bac', 2560000)]
Trong file bao_cao.json: 3 don
```

### Bước 2 — Nhìn lại file vừa ghi

`bao_cao.json` (nguyên văn, mở bằng editor):

```json
{
  "doanh_thu_theo_khu_vuc": {
    "mien-bac": 2560000,
    "mien-nam": 3270000
  },
  "don": [
    {
      "khu_vuc": "mien-nam",
      "mat_hang": "Ao",
      "ngay": "05-10",
      "thanh_tien": 3000000
    },
    {
      "khu_vuc": "mien-bac",
      "mat_hang": "Quan",
      "ngay": "05-10",
      "thanh_tien": 2560000
    },
    {
      "khu_vuc": "mien-nam",
      "mat_hang": "Non",
      "ngay": "07-10",
      "thanh_tien": 270000
    }
  ],
  "so_don_loai": 2
}
```

Vì sao nó có hình dạng này:
- `sort_keys=True` sắp key **ở mọi cấp**, kể cả bên trong từng đơn hàng: bạn viết `ngay, khu_vuc, mat_hang, thanh_tien` trong code, nhưng file ra lại là `khu_vuc, mat_hang, ngay, thanh_tien`. Đây là cái giá của `sort_keys` — và cái giá đó mua được thứ đáng hơn: cùng dữ liệu thì **luôn ra cùng một file**, dù dict gốc được dựng theo thứ tự nào.
- `indent=2` làm file đọc được bằng mắt; `ensure_ascii=False` giữ dấu tiếng Việt không bị escape `\uXXXX`. An toàn là nhờ file mở ra với `encoding="utf-8"` — thiếu tham số đó trên máy Windows là nổ (xem mục 1.4).
- Danh sách `don` **giữ nguyên thứ tự**: `sort_keys` chỉ sắp key của dict, không đụng tới thứ tự phần tử của array.

### Bước 3 — Đọc lại và hỏi "ô này kiểu gì?"

```python
# kieu_du_lieu.py
import json

with open("bao_cao.json", encoding="utf-8") as f:
    bao_cao = json.load(f)

don_dau = bao_cao["don"][0]
print("thanh_tien la", type(don_dau["thanh_tien"]).__name__, "=", don_dau["thanh_tien"])
print("khu_vuc la", type(don_dau["khu_vuc"]).__name__, "=", don_dau["khu_vuc"])

nam = {2024: 100}
print("key khong phai chuoi:", json.dumps(nam), "->", json.loads(json.dumps(nam)))
print("bang nhau sau round-trip?", json.loads(json.dumps(nam)) == nam)
```

```text
python kieu_du_lieu.py
```

```text
thanh_tien la int = 3000000
khu_vuc la str = mien-nam
key khong phai chuoi: {"2024": 100} -> {'2024': 100}
bang nhau sau round-trip? False
```

Số vẫn là số, chuỗi vẫn là chuỗi — vì chúng **đi qua JSON đúng kiểu**. Nhưng dict có key là số thì đã hỏng bí mật: `loads(dumps(nam)) != nam`. Nếu sau này bạn tra `bao_cao["..."][2024]`, bạn sẽ nhận `KeyError` dù key "nhìn giống hệt" trong file.

### Bước 4 — Dùng lại dữ liệu đã sạch

```python
# xep_hang.py
import json

with open("bao_cao.json", encoding="utf-8") as f:
    don = json.load(f)["don"]

top_3 = sorted(don, key=lambda d: d["thanh_tien"], reverse=True)[:3]
print(" | ".join(f"{d['mat_hang']}({d['khu_vuc']})" for d in top_3))

khu_vuc_can_ban = sorted({d["khu_vuc"] for d in don if d["thanh_tien"] > 500000})
print("khu vuc co don lon hon 500000:", khu_vuc_can_ban)
```

```text
python xep_hang.py
```

```text
Ao(mien-nam) | Quan(mien-bac) | Non(mien-nam)
khu vuc co don lon hon 500000: ['mien-bac', 'mien-nam']
```

`xep_hang.py` không biết gì về CSV: nó chỉ dùng JSON đã sạch. Tách được như vậy là nhờ bước 1 đã trả hai danh sách **tách rời** (đơn hợp lệ và thông báo lỗi) thay vì một mớ lẫn lộn — chủ ý thiết kế bạn đã tập ở Bài 03.

### Ba điều vừa xảy ra

1. Mỗi dòng CSV đi qua **hai** hàng rào khác nhau: `csv.DictReader` (cấu trúc bảng) rồi `int()` (nội dung ô). Hai hàng rào đó hỏng vì hai lý do khác nhau, nên chúng được ghi vào hai chỗ khác nhau.
2. `newline=""` và `encoding="utf-8"` không phải trang trí: bỏ cái đầu thì file có `\r\r\n` và sinh hàng ma; bỏ cái sau thì tiếng Việt hoặc nổ `UnicodeEncodeError`, hoặc âm thầm thành rác.
3. JSON không "giữ nguyên Python" — nó giữ nguyên **những kiểu mà JSON có**. tuple, set, key không phải chuỗi là ba chỗ nó lặng lẽ (hoặc ồn ào) phản bội bạn.

Muốn đọc file 2 triệu dòng mà không nạp cả file vào RAM? Công cụ thật sự cho việc đó (`yield`) là nội dung Bài 07 — ở đây bạn mới chỉ dừng ở "đọc từng dòng bằng `for`".

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
