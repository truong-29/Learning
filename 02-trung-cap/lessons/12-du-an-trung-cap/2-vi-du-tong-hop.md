# Bài 12 — Ví dụ minh họa tổng hợp

> Track: Trung cấp (Intermediate) · Bài 12

## 💡 Ví dụ minh họa tổng hợp

Dự án `bao_tri`: sáu lệnh CLI trên một file JSON, chia ba tầng, có suite 12 test. Mọi transcript dưới đây chạy trên Python 3.11.9 / pytest 8.2.2 (Windows); ngày tháng được truyền tường minh bằng `--hom-nay` nên bạn sẽ thấy **đúng** output này trên mọi máy.

Cây thư mục, đặt trong một thư mục trống:

```text
du_an/
├── bao_tri/
│   ├── __init__.py
│   ├── __main__.py
│   ├── nhan.py
│   ├── luu.py
│   └── lenh.py
└── tests/
    ├── test_nhan.py
    └── test_lenh.py
```

### `bao_tri/nhan.py` — tầng nhân (không `print`, không `open`, không `today()`)

```python
"""Lớp nhân: logic thuần — không đọc file, không in, không nhìn đồng hồ."""

import re
from datetime import date, timedelta


def them(danh_sach, thiet_bi, ky, so_ngay, hom_nay, ghi_chu="", ma_moi=None):
    """Thêm một phiếu; trả (danh_sach_mới, phiếu_mới). Không sửa danh sách cũ."""
    so = ma_moi if ma_moi is not None else len(danh_sach) + 1
    phieu = {
        "ma": f"BT-{so:03d}",
        "thiet_bi": thiet_bi,
        "ky": ky,
        "han": (hom_nay + timedelta(days=so_ngay)).isoformat(),
        "ghi_chu": ghi_chu,
        "trang_thai": "mo",
    }
    return [*danh_sach, phieu], phieu


def con_lai(phieu, hom_nay):
    """Số ngày còn lại tới hạn; âm nếu đã trễ."""
    return (date.fromisoformat(phieu["han"]) - hom_nay).days


def sap_xep_theo_han(danh_sach):
    """Việc gần hạn nhất lên đầu; hòa hạn thì theo mã (thứ tự ổn định)."""
    return sorted(danh_sach, key=lambda p: (p["han"], p["ma"]))


def qua_han(danh_sach, hom_nay):
    return [p for p in danh_sach if con_lai(p, hom_nay) < 0 and p["trang_thai"] != "xong"]


def dem_theo_key(danh_sach, key):
    dem = {}
    for phieu in danh_sach:
        nhom = phieu[key]
        dem[nhom] = dem.get(nhom, 0) + 1
    return dem


def tim(danh_sach, mau):
    """Lọc theo mẫu regex trên thiết bị + ghi chú. Mẫu sai -> re.error."""
    ky_ty = re.compile(mau, re.IGNORECASE)
    return [p for p in danh_sach
            if ky_ty.search(p["thiet_bi"]) or ky_ty.search(p["ghi_chu"])]


def lam_xong(danh_sach, ma, hom_nay):
    """Đánh dấu xong. Trả (thay_doi_khong, danh_sach_mới); mã không đúng một -> (False, cũ)."""
    khop = [p for p in danh_sach if p["ma"] == ma]
    if len(khop) != 1:
        return False, danh_sach
    moi = []
    for phieu in danh_sach:
        ban = dict(phieu)
        if ban["ma"] == ma:
            ban["trang_thai"] = "xong"
            ban["ngay_xong"] = hom_nay.isoformat()
        moi.append(ban)
    return True, moi
```

### `bao_tri/luu.py` — tầng lưu trữ

```python
"""Lớp lưu trữ: một file JSON, một hàm đọc, một hàm ghi."""

import json


def doc(duong_dan):
    """Đọc danh sách phiếu. File chưa có = chưa có việc (lần chạy đầu tiên).

    Nội dung hỏng (JSON sai) thì để nguyên lỗi trào ra — phân loại ở lớp gọi.
    """
    try:
        with open(duong_dan, encoding="utf-8") as f:
            du_lieu = json.load(f)
    except FileNotFoundError:
        return []
    if not isinstance(du_lieu, list):
        raise ValueError(f"{duong_dan}: mong list, nhận {type(du_lieu).__name__}")
    return du_lieu


def ghi(danh_sach, duong_dan):
    with open(duong_dan, "w", encoding="utf-8") as f:
        json.dump(danh_sach, f, ensure_ascii=False, indent=2)
        f.write("\n")
```

### `bao_tri/lenh.py` — tầng lệnh

```python
"""Lớp lệnh (CLI): đọc tham số, gọi nhân, trình bày kết quả. Không chứa logic nghiệp vụ."""

import argparse
from datetime import date

from bao_tri import luu, nhan


def tao_truyen_dan():
    truyen = argparse.ArgumentParser(
        prog="bao_tri", description="Theo dõi lệnh bảo trì thiết bị")
    truyen.add_argument("--tap-tin", default="bao_tri_du_lieu.json",
                        help="file JSON chứa danh sách phiếu")
    truyen.add_argument("--hom-nay", default=None, dest="hom_nay",
                        help="YYYY-MM-DD; mặc định lấy đồng hồ máy")
    con = truyen.add_subparsers(dest="lenh", required=True)

    them = con.add_parser("them", help="thêm một phiếu")
    them.add_argument("thiet_bi")
    them.add_argument("--ky", required=True, help="kỹ thuật viên phụ trách")
    them.add_argument("--so-ngay", type=int, default=7, help="số ngày tới hạn")
    them.add_argument("--ghi-chu", default="")

    liet_ke = con.add_parser("liet-ke", help="in toàn bộ phiếu")
    liet_ke.add_argument("--trang-thai", choices=["mo", "dang_lam", "xong"])

    con.add_parser("sap-han", help="phiếu gần hạn / quá hạn lên đầu")
    con.add_parser("thong-ke", help="đếm theo kỹ thuật viên và trạng thái")

    tim = con.add_parser("tim", help="lọc theo mẫu regex")
    tim.add_argument("mau")

    xong = con.add_parser("lam-xong", help="đánh dấu một mã là xong")
    xong.add_argument("ma")
    return truyen


def in_phieu(p):
    return f"{p['ma']}  {p['thiet_bi']:<12} han {p['han']}  {p['ky']:<8} {p['trang_thai']}"


def thuc_thi(tu_dai):
    """Chạy một lệnh. Trả (exit_code, văn_bản) — không tự in, nên test được."""
    args = tao_truyen_dan().parse_args(tu_dai)
    duong_dan = args.tap_tin

    if args.hom_nay is None:
        hom = date.today()
    else:
        try:
            hom = date.fromisoformat(args.hom_nay)
        except ValueError as e:
            return 1, f"--hom-nay sai ({e})"

    danh_sach = luu.doc(duong_dan)

    if args.lenh == "them":
        danh_sach, phieu = nhan.them(danh_sach, args.thiet_bi, args.ky,
                                     args.so_ngay, hom, args.ghi_chu)
        luu.ghi(danh_sach, duong_dan)
        return 0, f"Đã thêm {phieu['ma']}, hạn {phieu['han']}"

    if args.lenh == "liet-ke":
        ket_qua = [p for p in danh_sach
                   if args.trang_thai is None or p["trang_thai"] == args.trang_thai]
        return 0, "\n".join(in_phieu(p) for p in ket_qua) if ket_qua else "(trống)"

    if args.lenh == "sap-han":
        thu_tu = nhan.sap_xep_theo_han(danh_sach)
        tre = nhan.qua_han(danh_sach, hom)
        dong = [in_phieu(p) for p in thu_tu]
        dong.append(f"— {len(tre)} phiếu QUÁ HẠN tính đến {hom.isoformat()}")
        return 0, "\n".join(dong)

    if args.lenh == "thong-ke":
        if not danh_sach:
            return 0, "(chưa có phiếu nào)"
        theo_ky = nhan.dem_theo_key(danh_sach, "ky")
        theo_trang_thai = nhan.dem_theo_key(danh_sach, "trang_thai")
        dong = [f"Kỹ thuật viên: {k} {n}" for k, n in sorted(theo_ky.items())]
        dong += [f"Trạng thái: {k} {n}" for k, n in sorted(theo_trang_thai.items())]
        return 0, "\n".join(dong)

    if args.lenh == "tim":
        try:
            ket_qua = nhan.tim(danh_sach, args.mau)
        except Exception as e:
            return 1, f"mẫu sai ({type(e).__name__}): {e}"
        return 0, "\n".join(in_phieu(p) for p in ket_qua) if ket_qua else "(không thấy gì)"

    if args.lenh == "lam-xong":
        doi, danh_sach = nhan.lam_xong(danh_sach, args.ma, hom)
        if not doi:
            return 1, f"không có phiếu duy nhất nào mang mã {args.ma!r}"
        luu.ghi(danh_sach, duong_dan)
        return 0, f"Đã đánh dấu xong {args.ma}"

    return 2, f"chưa xử lý lệnh {args.lenh!r}"


def main(tu_dai=None):
    ma, van_ban = thuc_thi(tu_dai)
    if van_ban:
        print(van_ban)
    if ma:
        raise SystemExit(ma)
```

### `bao_tri/__main__.py`

```python
from bao_tri.lenh import main

main()
```

### Chạy thật (từ thư mục `du_an/`)

```bash
python -m bao_tri --tap-tin phieu.json --hom-nay 2026-10-01 them "Máy hàn A" --ky An --so-ngay 5 --ghi-chu "thay cầu chì"
python -m bao_tri --tap-tin phieu.json --hom-nay 2026-10-01 them "Bơm nước B" --ky Binh --so-ngay 20 --ghi-chu "đo áp"
python -m bao_tri --tap-tin phieu.json --hom-nay 2026-10-01 them "Máy hàn A" --ky Chi --so-ngay 3 --ghi-chu "kẹt công tắc"
```

```text
Đã thêm BT-001, hạn 2026-10-06
Đã thêm BT-002, hạn 2026-10-21
Đã thêm BT-003, hạn 2026-10-04
```

```bash
python -m bao_tri --tap-tin phieu.json --hom-nay 2026-10-01 liet-ke
```

```text
BT-001  Máy hàn A    han 2026-10-06  An       mo
BT-002  Bơm nước B   han 2026-10-21  Binh     mo
BT-003  Máy hàn A    han 2026-10-04  Chi      mo
```

```bash
python -m bao_tri --tap-tin phieu.json --hom-nay 2026-10-10 sap-han
python -m bao_tri --tap-tin phieu.json --hom-nay 2026-10-10 thong-ke
python -m bao_tri --tap-tin phieu.json tim "cầu chì"
```

```text
BT-003  Máy hàn A    han 2026-10-04  Chi      mo
BT-001  Máy hàn A    han 2026-10-06  An       mo
BT-002  Bơm nước B   han 2026-10-21  Binh     mo
— 2 phiếu QUÁ HẠN tính đến 2026-10-10
Kỹ thuật viên: An 1
Kỹ thuật viên: Binh 1
Kỹ thuật viên: Chi 1
Trạng thái: mo 3
BT-001  Máy hàn A    han 2026-10-06  An       mo
```

```bash
python -m bao_tri --tap-tin phieu.json --hom-nay 2026-10-10 lam-xong BT-001
python -m bao_tri --tap-tin phieu.json --hom-nay 2026-10-10 liet-ke --trang-thai xong
```

```text
Đã đánh dấu xong BT-001
BT-001  Máy hàn A    han 2026-10-06  An       xong
```

### Ba loại lỗi, ba chỗ khác nhau

```bash
python -m bao_tri --tap-tin phieu.json --hom-nay 2026-10-10 lam-xong BT-999
```

```text
không có phiếu duy nhất nào mang mã 'BT-999'
exit = 1
```

```bash
python -m bao_tri --tap-tin phieu.json --hom-nay 01/10/2026 liet-ke
python -m bao_tri --tap-tin phieu.json tim "[a-"
```

```text
--hom-nay sai (Invalid isoformat string: '01/10/2026')
mẫu sai (error): unterminated character set at position 0
```

Cả hai đều `exit = 1` và thông báo đi ra **stdout** — đó là lỗi nghiệp vụ, người dùng đọc được và sửa được. Ngược lại:

```bash
python -m bao_tri --tap-tin phieu.json them "Thiếu ky"
```

```text
usage: bao_tri them [-h] --ky KY [--so-ngay SO_NGAY] [--ghi-chu GHI_CHU]
                    thiet_bi
bao_tri them: error: the following arguments are required: --ky
exit = 2
```

Đo ở **độ rộng terminal mặc định**. Dòng `usage:` dài 81 ký tự, nên máy dưới 81 cột sẽ **gãy dòng** như trên và thụt vào 20 khoảng trắng; chạy với `COLUMNS=120` thì `thiet_bi` nhảy lên cùng dòng. Hai bản là một nội dung — phần cần so là `error: the following arguments are required: --ky` và `exit = 2`, không phải chỗ ngắt dòng.

Lệnh sai cú pháp thì argparse in hướng dẫn ra **stderr** và thoát `2` — CLI của bạn không cần viết một dòng nào cho trường hợp đó.

### File dữ liệu sau chuỗi lệnh trên

```json
[
  {
    "ma": "BT-001",
    "thiet_bi": "Máy hàn A",
    "ky": "An",
    "han": "2026-10-06",
    "ghi_chu": "thay cầu chì",
    "trang_thai": "xong",
    "ngay_xong": "2026-10-10"
  },
  {
    "ma": "BT-002",
    "thiet_bi": "Bơm nước B",
    "ky": "Binh",
    "han": "2026-10-21",
    "ghi_chu": "đo áp",
    "trang_thai": "mo"
  },
  {
    "ma": "BT-003",
    "thiet_bi": "Máy hàn A",
    "ky": "Chi",
    "han": "2026-10-04",
    "ghi_chu": "kẹt công tắc",
    "trang_thai": "mo"
  }
]
```

Để ý `ngay_xong` **chỉ xuất hiện ở phiếu đã xong** — schema không đồng nhất giữa các bản ghi. Đó là một lựa chọn (thêm khóa khi cần), và nó buộc mọi chỗ đọc khóa này phải dùng `.get("ngay_xong")` (Bài 08 Track 01) chứ không `["ngay_xong"]`. Đổi sang "luôn có `ngay_xong`, rỗng khi chưa xong" cũng ổn — nhưng phải chọn một, và test phải chốt lựa chọn đó.

### Suite test

`tests/test_nhan.py` (bảy test, kiểm nhân thuần):

```python
from datetime import date

import pytest

from bao_tri import nhan


def test_them_khong_sua_danh_sach_cu():
    cu = []
    moi, phieu = nhan.them(cu, "Máy hàn A", "An", 5, date(2026, 10, 1), "thay cầu chì")
    assert cu == []
    assert len(moi) == 1
    assert phieu["ma"] == "BT-001"
    assert phieu["han"] == "2026-10-06"


def test_con_lai_am_khi_tre():
    phieu = {"han": "2026-10-04"}
    assert nhan.con_lai(phieu, date(2026, 10, 10)) == -6
    assert nhan.con_lai(phieu, date(2026, 10, 4)) == 0


def test_sap_xep_theo_han_hoa_han_theo_ma():
    ds = [{"ma": "BT-002", "han": "2026-10-06"}, {"ma": "BT-001", "han": "2026-10-06"}]
    assert [p["ma"] for p in nhan.sap_xep_theo_han(ds)] == ["BT-001", "BT-002"]


def test_qua_han_bo_phieu_xong():
    ds = [{"ma": "1", "han": "2026-10-01", "trang_thai": "xong"},
          {"ma": "2", "han": "2026-10-01", "trang_thai": "mo"}]
    assert [p["ma"] for p in nhan.qua_han(ds, date(2026, 10, 5))] == ["2"]


def test_dem_theo_key():
    ds = [{"ky": "An"}, {"ky": "An"}, {"ky": "Binh"}]
    assert nhan.dem_theo_key(ds, "ky") == {"An": 2, "Binh": 1}


def test_tim_mau_sai_raise():
    with pytest.raises(Exception):
        nhan.tim([{"thiet_bi": "A", "ghi_chu": ""}], "[a-")


def test_lam_xong_ma_khong_ton_tai_tra_false():
    ds = [{"ma": "BT-001", "trang_thai": "mo"}]
    doi, ket_qua = nhan.lam_xong(ds, "BT-999", date(2026, 10, 5))
    assert doi is False
    assert ket_qua == ds
```

`tests/test_lenh.py` (năm test, kiểm CLI qua `thuc_thi` + `tmp_path`):

```python
import pytest

from bao_tri.lenh import thuc_thi


def lenh(tmp_path, *tu_dai):
    """Chạy một lệnh CLI trên file tạm, trả (exit_code, van_ban)."""
    tap_tin = str(tmp_path / "phieu.json")
    return thuc_thi(["--tap-tin", tap_tin, *tu_dai])


def test_them_roi_liet_ke(tmp_path):
    ma, van = lenh(tmp_path, "--hom-nay", "2026-10-01", "them", "Máy hàn A", "--ky", "An")
    assert (ma, van) == (0, "Đã thêm BT-001, hạn 2026-10-08")
    ma, van = lenh(tmp_path, "--hom-nay", "2026-10-01", "liet-ke")
    assert ma == 0
    assert "BT-001" in van and "An" in van


def test_lam_xong_ma_khong_co(tmp_path):
    lenh(tmp_path, "--hom-nay", "2026-10-01", "them", "A", "--ky", "An")
    ma, van = lenh(tmp_path, "--hom-nay", "2026-10-10", "lam-xong", "BT-999")
    assert ma == 1
    assert "BT-999" in van


def test_hom_nay_sai_format_duoc_bao_hieu_ranh(tmp_path):
    ma, van = lenh(tmp_path, "--hom-nay", "01/10/2026", "liet-ke")
    assert ma == 1
    assert "hom-nay" in van


def test_thieu_ky_bi_argparse_chan(tmp_path):
    with pytest.raises(SystemExit) as ba:
        thuc_thi(["--tap-tin", str(tmp_path / "x.json"), "them", "May A"])
    assert ba.value.code == 2


def test_sap_han_chi_qua_han(tmp_path):
    lenh(tmp_path, "--hom-nay", "2026-10-01", "them", "A", "--ky", "An", "--so-ngay", "3")
    lenh(tmp_path, "--hom-nay", "2026-10-01", "them", "B", "--ky", "Binh", "--so-ngay", "30")
    ma, van = lenh(tmp_path, "--hom-nay", "2026-10-10", "sap-han")
    dong = van.splitlines()
    assert dong[0].startswith("BT-001")
    assert "QUÁ HẠN" in dong[-1] and "1 phiếu" in dong[-1]
```

Chạy:

```bash
python -m pytest
```

```text
collected 12 items

tests\test_lenh.py .....                                                 [ 41%]
tests\test_nhan.py .......                                               [100%]

============================== 12 passed in 0.47s ==============================
```

### Đọc lại từng chỗ thiết kế

**`them` trả list mới (`[*danh_sach, phieu]`), không `append`.** Nhờ vậy `test_them_khong_sua_danh_sach_cu` assert được `cu == []`. Nếu nhân sửa tại chỗ, tầng lệnh sẽ phải tự lo việc "lưu cái gì", và test round-trip không còn cô lập được lỗi.

**`lam_xong` trả `(bool, danh_sach)`.** "Mã không tồn tại" và "trùng hai mã" là cùng một câu trả lời `False` ở tầng nhân, nhưng CLI biến nó thành thông báo `exit = 1` có kèm **mã người dùng vừa gõ** (`{args.ma!r}`) — nghiệp vụ quyết định, trình bày thuộc về CLI.

**`thuc_thi` không in.** Đây là mấu chốt khiến cả năm test CLI chạy được mà không cần `subprocess`: hàm trả `(ma, van_ban)`, test assert trên tuple; `main()` là chỗ duy nhất chạm `print` và `SystemExit`.

**`tmp_path / "phieu.json"` trong helper `lenh()`.** Mỗi test một file; vì thế năm test CLI chạy theo bất kỳ thứ tự nào cũng xanh — điều mà phiên bản dùng `bao_tri_du_lieu.json` mặc định không có (xem Lỗi thường gặp số 7).

**`pytest.raises(SystemExit)` và `.value.code`.** argparse không trả mã exit, nó **thoát** — nên test phải bắt `SystemExit` và đọc `.code`. Không có `sys` nào được import trong suốt bài này.

### Ba điều ví dụ này vừa chặn bạn mắc

1. **Logic nằm trong CLI.** Khi `sap-han` tự tính ngày trong hàm in, bạn mất khả năng test biên "đúng 0 ngày" — và Bài 11 đã chỉ ra cái giá.
2. **Đồng hồ máy tham gia vào test.** `date.today()` trong nhân làm test đổi màu theo lịch; `--hom-nay` biến nó thành dữ liệu.
3. **Một thông báo lỗi cho cả hai loại lỗi.** `exit = 1` (nghiệp vụ) và `exit = 2` (cú pháp lệnh) khác nhau vì người nhận khác nhau: người dùng cuối và script tự động.

Tự thử thêm (không bắt buộc): thêm lệnh `dang-lam <ma>` (chuyển trạng thái `mo → dang_lam`). Liệt kê đúng **ba** file bạn phải sửa, và viết hai test: một cho nhân, một cho CLI kèm exit code. Nếu bạn phải sửa `nhan.py`, giải thích vì sao.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
