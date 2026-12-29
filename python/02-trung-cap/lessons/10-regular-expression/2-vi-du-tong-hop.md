# Bài 10 — Ví dụ minh họa tổng hợp

> Track: Trung cấp (Intermediate) · Bài 10

## 💡 Ví dụ minh họa tổng hợp

Một đoạn text do người dùng dán vào (biên lai copy-paste): các trường cách nhau bằng `|`, nhưng **không** chuẩn hóa — có chỗ thừa khoảng trắng, có dòng sai mã đơn, có số điện thoại viết ba kiểu khác nhau. Việc của chương trình: biến nó thành **danh sách bản ghi** + **danh sách dòng hỏng kèm lý do**, và che số điện thoại trước khi đưa đoạn text cho người khác.

Ba thứ ghép lại ở đây: `re` (bài này) để đọc hình dạng, dict/JSON (Bài 06) để chứa kết quả, và "thu thập lỗi thay vì nổ giữa đường" (Bài 03) để không mất cả file vì một dòng.

Đặt file vào thư mục trống, chạy `python lam_sach_don.py`.

```python
# lam_sach_don.py
"""Đọc một đoạn text đơn hàng lộn xộn -> danh sách bản ghi sạch + danh sách dòng hỏng."""

import json
import re

MA_DON = re.compile(r"DON-(?P<nam>\d{4})-(?P<so>\d{4})")
SDT = re.compile(r"\b0\d{3}[ .-]?\d{3}[ .-]?\d{3}\b")
EMAIL = re.compile(r"(?P<tai>\w+)@(?P<mien>[\w.]+)")

TEXT = """DON-2026-0087 | khach: Nguyen Van An | 0912.345.678 | an@shop.vn | giao sau 17h
DON-2026-0088 | khach: Tran B. C | 0903 111 222 | thanh toán khi nhận
DON2026/0089 | khach: Le D | 0987-654-321 | ghi chú: "no, hat"
khong ro | khach: ? | lien he: 0912345678 | khong co ma don
"""


def lay_ten(truong, ten):
    """Bỏ nhãn 'khach:' trước giá trị, không giả định khoảng trắng đều nhau."""
    dau = ten + ":"
    if truong.startswith(dau):
        return truong[len(dau):].strip()
    return truong


def doc_dong(text):
    """Tách mỗi dòng thành dict; dòng thiếu trường hoặc mã sai thì bị loại kèm lý do."""
    records = []
    loi = []
    for so, dong in enumerate(text.splitlines(), start=1):
        if not dong.strip():
            continue
        truong = [t.strip() for t in dong.split("|")]
        if len(truong) < 3:
            loi.append((so, "thiếu trường", dong))
            continue
        ma = MA_DON.search(truong[0])
        if ma is None:
            loi.append((so, "mã đơn không hợp lệ", truong[0]))
            continue
        so_dtc = SDT.search(dong)
        dt_mail = EMAIL.search(dong)
        records.append({
            "ma": ma.group(),
            "nam": int(ma["nam"]),
            "so": int(ma["so"]),
            "khach": lay_ten(truong[1], "khach"),
            "sdt": so_dtc.group() if so_dtc else None,
            "mien_email": dt_mail["mien"] if dt_mail else None,
            "ghi_chu": truong[-1],
        })
    return records, loi


def che(text):
    """Che số điện thoại trước khi đưa đoạn text cho người khác."""
    return SDT.sub("[SOT]", text)


def chay():
    records, loi = doc_dong(TEXT)
    print(f"Dòng hợp lệ: {len(records)} | dòng hỏng: {len(loi)}")
    for r in records:
        print("  ", r["ma"], "|", r["khach"], "| sdt:", r["sdt"], "| miền email:", r["mien_email"])
    for so, ly_do, guong in loi:
        print(f"  loi dong {so}: {ly_do} -> {guong!r}")
    print("JSON keys:", sorted(records[0]))
    print("Bản ghi đầu ở dạng JSON:", json.dumps(records[0], ensure_ascii=False))
    print("Che SDT:", che(TEXT.splitlines()[0]))
    ma_thu = ["DON-2026-0090", "DON-2026-0090-x", "DON2026-0091"]
    print("fullmatch:", [bool(MA_DON.fullmatch(m)) for m in ma_thu])
    print("search   :", [bool(MA_DON.search(m)) for m in ma_thu])
    print("tim SDT o dong 3:", SDT.search(TEXT.splitlines()[2]).group())


if __name__ == "__main__":
    chay()
```

### Kết quả chạy thật

```text
Dòng hợp lệ: 2 | dòng hỏng: 2
   DON-2026-0087 | Nguyen Van An | sdt: 0912.345.678 | miền email: shop.vn
   DON-2026-0088 | Tran B. C | sdt: 0903 111 222 | miền email: None
  loi dong 3: mã đơn không hợp lệ -> 'DON2026/0089'
  loi dong 4: mã đơn không hợp lệ -> 'khong ro'
JSON keys: ['ghi_chu', 'khach', 'ma', 'mien_email', 'nam', 'sdt', 'so']
Bản ghi đầu ở dạng JSON: {"ma": "DON-2026-0087", "nam": 2026, "so": 87, "khach": "Nguyen Van An", "sdt": "0912.345.678", "mien_email": "shop.vn", "ghi_chu": "giao sau 17h"}
Che SDT: DON-2026-0087 | khach: Nguyen Van An | [SOT] | an@shop.vn | giao sau 17h
fullmatch: [True, False, False]
search   : [True, True, False]
tim SDT o dong 3: 0987-654-321
```

### Đọc lại từng đoạn

**Ba pattern đặt ở đầu file.** Compile ngay khi nạp module (mục 1.10) — cái giá là nếu một mẫu sai cú pháp thì `import` nổ ngay lập tức, và đó chính xác là điều bạn *muốn*: lỗi mẫu hiện ra lúc nạp, không phải lúc khách bấm nút. Tên viết hoa (`MA_DON`, `SDT`) là quy ước "đây là hằng số mẫu", giúp cả file dùng lại được mà không ai viết lại mẫu bằng tay.

**`SDT` chấp ba kiểu ngăn cách.** `\b0\d{3}[ .-]?\d{3}[ .-]?\d{3}\b` khớp được `0912.345.678`, `0903 111 222`, `0987-654-321` và cả `0912345678` (dòng 4) — vì mỗi `[ .-]?` là "**có hoặc không có**". Nếu bỏ dấu `?` (để thành `[ .-]` bắt buộc), dòng 4 sẽ không tìm thấy số nào và bạn sẽ tưởng dữ liệu thiếu. `\b` hai đầu bảo vệ khỏi ăn một phần của số dài hơn (mục 1.7).

**Tách trường bằng `str.split`, không bằng regex.** Dấu `|` là ký tự cố định → `.split("|")` là công cụ đúng (mục 1.1). Regex chỉ cần cho phần *hình dạng*: mã đơn, số điện thoại, email.

**Nhóm có tên biến match object thành bản ghi.** `ma["nam"]`, `ma["so"]` — đọc hơn `ma.group(1)`, `ma.group(2)` nhiều, và không đổi thứ tự nếu bạn thêm nhóm vào mẫu (mục 1.5).

**Hai chỗ dữ liệu bị biến đổi, phải nói ra.** `int(ma["so"])` biến `"0087"` thành `87` — số **mất ký tự đệm**, nên nếu mã đơn cần in đúng 4 chữ số thì đừng đổi kiểu, hoặc đổi lại bằng `f"{r['so']:04d}"`. Và `sdt`/`mien_email` có thể là `None`: Bài 06 đã cảnh báo kiểu "value `None` đi vào JSON rồi ra thành `null"`" — bên nhận phải biết trước.

**`fullmatch` vs `search` ở dòng áp chót.** Cùng một pattern, hai câu trả lời khác nhau trên cùng ba chuỗi thử. `search` trả `True` cho `"DON-2026-0090-x"` vì nó được sinh ra để **tìm trong text**; khi việc của bạn là **kiểm tra một ô**, chỉ `fullmatch` là đúng (mục 1.3).

**Dòng 3 bị loại, dù vẫn có dữ liệu.** Số điện thoại `0987-654-321` của dòng đó vẫn tìm thấy được (dòng in cuối cùng chứng minh), nhưng cả dòng đã bị bỏ vì mã đơn sai. Đây là quyết định thiết kế, không phải kết luận của Python: bạn có thể chọn "giữ bản ghi, để trống `ma`, gắn cờ cần người xử lý". Điều bắt buộc là **phải in ra được danh sách dòng bị loại** — nếu không, người dùng không biết mình mất 1/4 dữ liệu.

### Ba điều ví dụ này vừa chặn bạn mắc

1. **Dùng regex cho việc của `str`** — `.split("|")`, `.startswith("khach:")` vẫn là code tốt; regex chỉ nhận phần hình dạng.
2. **Bắt `match` làm việc của `fullmatch`** — ô nhập "gần đúng" sẽ chui qua.
3. **Im lặng khi một dòng hỏng** — ở đây mỗi dòng hỏng đều có **số dòng + lý do + nguyên văn dữ liệu**, đủ để người khác sửa file gốc: đúng tinh thần Bài 03 §1.6 (lỗi của **bạn** mang tên của **bạn**, và thông báo nêu luôn giá trị phạm luật) và §1.7 (không được nuốt lỗ trong im lặng).

Tự thử thêm (không bắt buộc): thêm vào `TEXT` hai dòng — một dòng `"DON-2027-10000 | khach: Le E | 0900 000 000"` và một dòng có mã đúng chuẩn nhưng **thiếu** dấu `|`. Chạy lại rồi trả lời ba câu: dòng đầu có bị loại không? Giá trị nào được ghi vào `records[...]["ma"]`, và nó có phải nguyên văn người dùng gõ không? Dòng thứ hai rơi vào nhánh nào của `doc_dong`?

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
