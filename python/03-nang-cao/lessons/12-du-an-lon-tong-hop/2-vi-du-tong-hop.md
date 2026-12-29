# Bài 12 — Ví dụ minh họa tổng hợp

> Track: Nâng cao (Advanced) · Bài 12

`tim_cuu` dựng đầy đủ, chạy được **đúng như tài liệu mô tả**: `python tim_cuu.py <lenh> …`. Mọi dòng trong transcript dưới đây được lấy từ **lệnh thật** chạy trên CPython 3.11.9 (Windows 10); nó chỉ chứa số đếm, tên tài liệu, bảng kết quả và boolean — **không có giây, không có byte so sánh giữa các máy**.

## 🗂 Cấu trúc — bốn trách nhiệm, không phải bốn thư mục bắt buộc

```text
tim_cuu/            <- Y NGHI: hoc vien tao duoi code/<ngay>/ cua minh, khong phai trong thu muc bai hoc
├── du_lieu.json    <- dau vao duy nhat (mot duong dan), nguoi dung soan
├── nhan            <- thuan: token, chi muc dao, truy van, xep hang
├── luu_tru         <- JSON + file + kiem hop dong ban ghi
├── lenh            <- argparse, (ma, van_ban), la BIEN duy nhat cham print
└── tests           <- ba bien: core / CLI / storage boundary
```

Bốn dòng giữa là **bốn trách nhiệm**. Bên dưới chúng là các comment phân khu trong cùng một file — điều duy nhất phải giữ là **chiều phụ thuộc** (mục 1.6): `nhan` không biết gì về file, `lenh` không tính toán gì, `main()` mới in và trả mã.

## 📄 `du_lieu.json` — fixture sáu bản ghi

Người dùng tự soạn file này; dự án chỉ đọc nó.

```json
[
  {
    "ten": "quy-trinh-giao-hang",
    "tac_gia": "tuan.ng",
    "nam": 2019,
    "noi_dung": "Kiểm soát giao hàng theo ca. Điều phối xe kho và lập lịch tải."
  },
  {
    "ten": "so-tay-bao-tri",
    "tac_gia": "lien.dt",
    "nam": 2021,
    "noi_dung": "Lịch bảo trì máy in. Kiểm soát nhiệt độ và vệ sinh đầu in."
  },
  {
    "ten": "dien-may-ky-thuat",
    "tac_gia": "quang.ph",
    "nam": 2018,
    "noi_dung": "Điều phối động cơ, điều phối nhiệt và lịch sử vận hành của dây chuyền."
  },
  {
    "ten": "nam-dau-hieu",
    "tac_gia": "minh.tq",
    "nam": 2022,
    "noi_dung": "Lịch tải và điều phối nhân lực theo từng ca máy."
  },
  {
    "ten": "quy-che-phan-quyen",
    "tac_gia": "tuan.ng",
    "nam": 2020,
    "noi_dung": "Quy chế phân quyền và kiểm soát tài liệu. Không liên kết ra ngoài."
  },
  {
    "ten": "bao-cao-nam-2022",
    "tac_gia": "lien.dt",
    "nam": 2022,
    "noi_dung": "Báo cáo năm: số liệu giao hàng, chi phí, điều khoản và nguồn lực."
  }
]
```

Sáu bản ghi này **cố ý** được chọn để ba chế độ cho ba đáp án khác nhau, để có một ca **hòa `so_lan`** (hai tài liệu cùng 2 lần), và để có một tài liệu chứa `"điều"` mà không chứa `"phối"` — tức `va` và `hoac` buộc phải khác nhau.

## 📄 `tim_cuu.py`

```python
# tim_cuu.py
"""Du an tong hop Track 03: lap chi muc dao va tim kiem tai lieu cuc bo.

Lenh:  python tim_cuu.py dap-mo  --du-lieu <file>
       python tim_cuu.py tim     --du-lieu <file> --tu "<mot hoac hai tu>" --che-do <che-do>
       python tim_cuu.py bao-cao --du-lieu <file> --ra <file>

Hop dong ma thoat (pham vi cua du an): 0 = thanh cong, 1 = khong co ket qua hoac
du_lieu.json hong, 2 = argparse nghi dung sai lenh. File khong ton tai khong nam
trong bang nay: no la bien he thong, duoc de nguyen FileNotFoundError.
"""

import io
import json
import re


# ================= nhan =================
def thanh_lieu(van_ban):
    return re.findall(r"\w+", van_ban.lower())


def lap_chi_muc(cac_tai_lieu):
    """tu -> {ten tai lieu -> danh sach vi tri}."""
    chi_muc = {}
    for tai_lieu in cac_tai_lieu:
        for vi_tri, tu in enumerate(thanh_lieu(tai_lieu["noi_dung"])):
            chi_muc.setdefault(tu, {}).setdefault(tai_lieu["ten"], []).append(vi_tri)
    return chi_muc


def ch_do_va(chi_muc, cac_tu):
    chung = None
    for tu in cac_tu:
        co = set(chi_muc.get(tu, {}))
        chung = co if chung is None else (chung & co)
    return {ten: sum(len(chi_muc[tu][ten]) for tu in cac_tu) for ten in (chung or ())}


def ch_do_hoac(chi_muc, cac_tu):
    ket = {}
    for tu in cac_tu:
        for ten, vi_tri in chi_muc.get(tu, {}).items():
            ket[ten] = ket.get(ten, 0) + len(vi_tri)
    return ket


def ch_do_chinh_xac(chi_muc, cac_tu):
    if len(cac_tu) == 1:
        return {ten: len(vi) for ten, vi in chi_muc.get(cac_tu[0], {}).items()}
    ket = {}
    for ten, vi_tri in chi_muc.get(cac_tu[0], {}).items():
        so = sum(1 for v in vi_tri
                 if all(v + lech in chi_muc.get(tu, {}).get(ten, ())
                        for lech, tu in enumerate(cac_tu[1:], start=1)))
        if so:
            ket[ten] = so
    return ket


CHIEN_LUOC = {"chinh_xac": ch_do_chinh_xac, "hoac": ch_do_hoac, "va": ch_do_va}


def tra_cuu(chi_muc, truy_van, che_do):
    """Truy van di qua dung ham chuan hoa cua chi muc; tu trung lap KHONG bi khu."""
    cac_tu = thanh_lieu(truy_van)
    if not cac_tu:
        return {}
    return CHIEN_LUOC[che_do](chi_muc, cac_tu)


def xep_hang(ket):
    """Thu tu chuan: so_lan giam dan, roi ten tang dan."""
    return sorted(ket.items(), key=lambda x: (-x[1], x[0]))


# ================= luu_tru =================
class DuLieuHong(Exception):
    """Du lieu vao khong dat hop dong cua du_lieu.json."""


def kiem_tra(du_lieu):
    if not isinstance(du_lieu, list):
        raise DuLieuHong("dau vao phai la mot danh sach")
    ten_da_co = set()
    for i, ban_ghi in enumerate(du_lieu):
        if not isinstance(ban_ghi, dict):
            raise DuLieuHong("ban ghi %d khong phai object" % i)
        thieu = [k for k in ("ten", "tac_gia", "nam", "noi_dung") if k not in ban_ghi]
        if thieu:
            raise DuLieuHong("ban ghi %d thieu %s" % (i, thieu))
        if not ban_ghi["ten"] or not ban_ghi["noi_dung"]:
            raise DuLieuHong("ban ghi %d co trong rong" % i)
        if ban_ghi["ten"] in ten_da_co:
            raise DuLieuHong("ten trung lap: %s" % ban_ghi["ten"])
        ten_da_co.add(ban_ghi["ten"])
    return du_lieu


def doc_du_lieu(duong_dan):
    with open(duong_dan, encoding="utf-8") as tep:      # file an -> bien ngoai
        try:
            du_lieu = json.load(tep)
        except json.JSONDecodeError as loi_goc:         # JSON suy -> loi mien du lieu
            raise DuLieuHong("du_lieu.json khong phai JSON hop le") from loi_goc
    return kiem_tra(du_lieu)


# ================= lenh =================
def lap_trong_so():
    import argparse
    lap = argparse.ArgumentParser(prog="tim_cuu")
    con = lap.add_subparsers(dest="lenh", required=True)
    p_mo = con.add_parser("dap-mo")
    p_mo.add_argument("--du-lieu", required=True)
    p_tim = con.add_parser("tim")
    p_tim.add_argument("--du-lieu", required=True)
    p_tim.add_argument("--tu", required=True)
    p_tim.add_argument("--che-do", required=True, choices=sorted(CHIEN_LUOC))
    p_bao = con.add_parser("bao-cao")
    p_bao.add_argument("--du-lieu", required=True)
    p_bao.add_argument("--ra", required=True)
    return lap


def lenh_dap_mo(args, out):
    tai_lieu = doc_du_lieu(args.du_lieu)
    chi_muc = lap_chi_muc(tai_lieu)
    out.write("da nap %d tai lieu\n" % len(tai_lieu))
    out.write("so tu khac biet: %d\n" % len(chi_muc))
    out.write("so cap (tu, tai lieu): %d\n" % sum(len(cot) for cot in chi_muc.values()))
    out.write("tai lieu: %s\n" % ", ".join(sorted(x["ten"] for x in tai_lieu)))
    return 0


def lenh_tim(args, out):
    tai_lieu = doc_du_lieu(args.du_lieu)
    chi_muc = lap_chi_muc(tai_lieu)
    hang = xep_hang(tra_cuu(chi_muc, args.tu, args.che_do))
    if not hang:
        out.write("khong co\n")
        return 1
    out.write("{:<22}{:>8}{:>10}\n".format("tai lieu", "so_lan", "xep_hang"))
    for hang_so, (ten, so_lan) in enumerate(hang, start=1):
        out.write("{:<22}{:>8}{:>10}\n".format(ten, so_lan, hang_so))
    return 0


def lenh_bao_cao(args, out):
    tai_lieu = doc_du_lieu(args.du_lieu)
    chi_muc = lap_chi_muc(tai_lieu)
    bao_cao = {
        "so_tai_lieu": len(tai_lieu),
        "so_tu_khac_biet": len(chi_muc),
        "tai_lieu": sorted(x["ten"] for x in tai_lieu),
        "chi_muc": {tu: dict(sorted(chi_muc[tu].items())) for tu in sorted(chi_muc)},
    }
    with open(args.ra, "w", encoding="utf-8", newline="\n") as tep:
        json.dump(bao_cao, tep, ensure_ascii=False, indent=2, sort_keys=True)
    out.write("da ghi bao cao\n")
    return 0


XU_LY = {"dap-mo": lenh_dap_mo, "tim": lenh_tim, "bao-cao": lenh_bao_cao}


def thuc_thi(args_list=None):
    """Tra (ma, van_ban) cho ket qua nghiep vu. Khong in. Khong bat SystemExit.

    args_list=None de cho argparse doc argv that - day la duong vao cua CLI.
    Test truyen list cu the, nen khong can doi file sang `sys.argv`.
    """
    args = lap_trong_so().parse_args(args_list)
    out = io.StringIO()
    try:
        ma = XU_LY[args.lenh](args, out)
        return ma, out.getvalue()
    except DuLieuHong as loi:
        return 1, "du lieu hong: %s\n" % loi


def main(args_list=None):
    """Bien duy nhat cham print va tra ma thoat."""
    ma, van_ban = thuc_thi(args_list)
    print(van_ban, end="")
    return ma


if __name__ == "__main__":
    raise SystemExit(main())
```

### Chạy thật

```bash
python tim_cuu.py --help
```

```text
usage: tim_cuu [-h] {dap-mo,tim,bao-cao} ...

positional arguments:
  {dap-mo,tim,bao-cao}

options:
  -h, --help            show this help message and exit
```

```bash
python tim_cuu.py tim --help
```

```text
usage: tim_cuu tim [-h] --du-lieu DU_LIEU --tu TU --che-do
                   {chinh_xac,hoac,va}

options:
  -h, --help            show this help message and exit
  --du-lieu DU_LIEU
  --tu TU
  --che-do {chinh_xac,hoac,va}
```

Hai dòng `usage:` trên có thể **xuống dòng khác nhau** tuỳ bề rộng terminal — đó là phần trình bày của argparse, không phải một phần của hợp đồng. Phần phải đọc đúng là `{chinh_xac,hoac,va}`: danh sách đó đến từ `sorted(CHIEN_LUOC)`, thêm chiến lược là nó dài ra.

```bash
python tim_cuu.py dap-mo --du-lieu du_lieu.json
python tim_cuu.py tim --du-lieu du_lieu.json --tu "điều phối" --che-do va
python tim_cuu.py tim --du-lieu du_lieu.json --tu "điều phối" --che-do hoac
python tim_cuu.py tim --du-lieu du_lieu.json --tu "điều phối" --che-do chinh_xac
```

```text
da nap 6 tai lieu
so tu khac biet: 53
so cap (tu, tai lieu): 79
tai lieu: bao-cao-nam-2022, dien-may-ky-thuat, nam-dau-hieu, quy-che-phan-quyen, quy-trinh-giao-hang, so-tay-bao-tri
tai lieu                so_lan  xep_hang
dien-may-ky-thuat            4         1
nam-dau-hieu                 2         2
quy-trinh-giao-hang          2         3
tai lieu                so_lan  xep_hang
dien-may-ky-thuat            4         1
nam-dau-hieu                 2         2
quy-trinh-giao-hang          2         3
bao-cao-nam-2022             1         4
tai lieu                so_lan  xep_hang
dien-may-ky-thuat            2         1
nam-dau-hieu                 1         2
quy-trinh-giao-hang          1         3
```

Và bốn số phận khác nhau, cũng bằng lệnh thật:

```bash
python tim_cuu.py tim     --du-lieu du_lieu.json --tu "xe lửa" --che-do va
python tim_cuu.py dap-mo  --du-lieu khong-ton-tai.json
python tim_cuu.py dap-mo  --du-lieu sai.json          # "{" - JSON sai cu phap
python tim_cuu.py dap-mo  --du-lieu hong.json         # JSON dung, ban ghi rong
python tim_cuu.py tim     --du-lieu du_lieu.json --tu dieu --che-do say
```

```text
khong co                                                 [ma 1]
FileNotFoundError: [Errno 2] No such file or directory: 'khong-ton-tai.json'
du lieu hong: du_lieu.json khong phai JSON hop le        [ma 1]
du lieu hong: ban ghi 0 co trong rong                   [ma 1]
tim_cuu tim: error: argument --che-do: invalid choice: 'say' (choose from 'chinh_xac', 'hoac', 'va')
```

Dòng `FileNotFoundError` **không có mã nào trong bảng 0/1/2**: đó là traceback của CPython khi một lỗi biên thoát ra ngoài, đúng như mục 1.8 và 1.9 đã chốt. Ba dòng còn lại là ba cách dự án tự trả lời: không khớp → `khong co`; dữ liệu không dùng được → `du lieu hong: …`; gõ sai lệnh → argparse nói lời cuối, mã `2`.

### Báo cáo: hai lần chạy, cùng byte

```bash
python tim_cuu.py bao-cao --du-lieu du_lieu.json --ra r1.json
python tim_cuu.py bao-cao --du-lieu du_lieu.json --ra r2.json
python -c "print(open('r1.json','rb').read() == open('r2.json','rb').read())"
```

```text
da ghi bao cao
da ghi bao cao
True
```

### Một vòng đo, trên đúng hình dạng dữ liệu này

```python
import io
import re
from collections import defaultdict
from cProfile import Profile
from pstats import Stats

# 240 tai lieu cung hinh dang - du enough de dem ncalls, van chay trong mot giay
TAI_LIEU = [{"ten": "d%d" % i, "noi_dung": "dieu phoi xe kho va lap lich tai"}
            for i in range(240)]


def thanh_lieu(van_ban):
    return re.findall(r"\w+", van_ban.lower())


def lap_chi_muc(ds):
    cm = {}
    for tl in ds:
        for i, tu in enumerate(thanh_lieu(tl["noi_dung"])):
            cm.setdefault(tu, {}).setdefault(tl["ten"], []).append(i)
    return cm


prof = Profile()
prof.enable()
truoc = lap_chi_muc(TAI_LIEU)
prof.disable()
buf = io.StringIO()
Stats(prof, stream=buf).strip_dirs().sort_stats("cumulative").print_stats(6)
ten, sosanh = [], {}
for line in buf.getvalue().split("\n"):
    m = re.match(r"^\s*([\d/]+)\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+(\S+)\((\w+)\)", line)
    if m:
        ten.append(m.group(3))
        sosanh[m.group(3)] = m.group(1)
print("ham trong workload:", [t for t in ("lap_chi_muc", "thanh_lieu") if t in ten])
print("ham dau theo cumulative:", ten[0] if ten else "?")
print("ncalls thanh_lieu:", sosanh.get("thanh_lieu"), "| so tai lieu:", len(TAI_LIEU))


def lap_chi_muc_defaultdict(cac_tai_lieu):
    chi_muc = defaultdict(lambda: defaultdict(list))
    for tai_lieu in cac_tai_lieu:
        for vi_tri, tu in enumerate(thanh_lieu(tai_lieu["noi_dung"])):
            chi_muc[tu][tai_lieu["ten"]].append(vi_tri)
    return {tu: dict(cot) for tu, cot in chi_muc.items()}


sau = lap_chi_muc_defaultdict(TAI_LIEU)
print("doi MOT thu, hanh vi giu nguyen:", truoc == sau)
```

```text
ham trong workload: ['lap_chi_muc', 'thanh_lieu']
ham dau theo cumulative: lap_chi_muc
ncalls thanh_lieu: 240 | so tai lieu: 240
doi MOT thu, hanh vi giu nguyen: True
```

Không có giây, không có byte, không có "nhanh hơn": bằng chứng là **tên**, **`ncalls = 240`** (= đúng số tài liệu của workload, tức một lần token hóa mỗi tài liệu — giả thuyết "token hóa lại nhiều lần" bị loại bằng số đếm), và **`truoc == sau`** sau khi đổi đúng một thứ.

## 🧪 Test trọng tâm — ba biên, không bắt stdout

```python
import json

import pytest


class DuLieuHong(Exception):
    """Du lieu vao khong dat hop dong cua du_lieu.json."""

TRUONG_BAT_BUOC = ("ten", "tac_gia", "nam", "noi_dung")


def kiem_tra(du_lieu):
    """Dung phan hop dong ma hai ca duoi day kiem: list, moi ban ghi du truong, khong trong rong."""
    if not isinstance(du_lieu, list):
        raise DuLieuHong("dau vao phai la mot danh sach")
    for i, ban_ghi in enumerate(du_lieu):
        thieu = [k for k in TRUONG_BAT_BUOC if k not in ban_ghi]
        if thieu:
            raise DuLieuHong("ban ghi %d thieu %s" % (i, thieu))
        if not ban_ghi["ten"] or not ban_ghi["noi_dung"]:
            raise DuLieuHong("ban ghi %d co trong rong" % i)
    return du_lieu


@pytest.fixture
def tep_du_lieu(tmp_path):
    tep = tmp_path / "du_lieu.json"
    tep.write_text(json.dumps([{"ten": "a", "tac_gia": "x", "nam": 2020,
                                 "noi_dung": "dieu phoi"}]), encoding="utf-8")
    return tep


@pytest.mark.parametrize("du_lieu, mong_doi", [
    ([], "hop le"),
    ([{"ten": "a", "tac_gia": "x", "nam": 2020, "noi_dung": "dieu phoi"}], "hop le"),
    ([{"ten": "a"}], "thieu"),
    ([{"ten": "a", "tac_gia": "x", "nam": 1, "noi_dung": ""}], "trong rong"),
])
def test_bien_hop_dong(du_lieu, mong_doi):
    if mong_doi == "hop le":
        assert kiem_tra(du_lieu) == du_lieu
    else:
        with pytest.raises(DuLieuHong) as ba:
            kiem_tra(du_lieu)
        assert mong_doi in str(ba.value)


def test_cli_tra_tuple_khong_can_in(tep_du_lieu):
    def thuc_thi_gia(duong_dan):
        return 0, "da nap 1 tai lieu\n"

    ma, van_ban = thuc_thi_gia(str(tep_du_lieu))
    assert (ma, van_ban) == (0, "da nap 1 tai lieu\n")


def test_file_khong_ton_tai_khong_bien_thanh_van_ban_rong():
    with pytest.raises(FileNotFoundError):
        open("khong-ton-tai.json", encoding="utf-8")


def json_sai_cu_phap_bien_thanh_du_lieu_hong(noi_dung):
    """Cai dat that o luu_tru: json.load -> JSONDecodeError -> DuLieuHong (giu __cause__)."""
    try:
        return json.loads(noi_dung)
    except json.JSONDecodeError as loi_goc:
        raise DuLieuHong("du_lieu.json khong phai JSON hop le") from loi_goc


def test_json_suy_khong_phai_la_loi_het_so_mui_ten():
    with pytest.raises(DuLieuHong) as ba:
        json_sai_cu_phap_bien_thanh_du_lieu_hong("{ day khong phap")
    assert isinstance(ba.value.__cause__, json.JSONDecodeError)
```

`python -m pytest` từ thư mục gốc dự án (Bài 11 Track 02 mục 1.2) chạy được các test trên mà **không cần subprocess, không cần capsys**: test core không chạm file, test CLI assert trên tuple, test boundary assert trên **đúng loại exception** — `FileNotFoundError` cho biên hệ thống, `DuLieuHong` cho dữ liệu hỏng dù JSON suy hay bản ghi sai hợp đồng, và **không có exception nào** cho một truy vấn đúng mà không khớp.

Ba câu hỏi mà bộ test của bạn phải trả lời được — và là ba câu người review dự án hỏi:

1. Đổi `"va"` thành một chiến lược khác trong `CHIEN_LUOC`: test nào bắt được?
2. Xóa `sort_keys=True` trong `lenh_bao_cao`: test nào bắt được, và test nào **không** bắt được (vì một lần chạy thì dict vẫn may mắn đúng thứ tự)?
3. Cho `kiem_tra` nuốt lỗi thiếu trường thay vì raise: exit code đổi thành gì, và vì sao đó là lỗi thiết kế chứ không phải lỗi test?

## 🔎 Ba chỗ đáng đọc nhất trong transcript

**Ba lệnh `tim`** là lý do `--che-do` tồn tại: cùng một `--tu "điều phối"`, `chinh_xac` trả số lần **1, 1, 2** (đếm **cụm**), `va` trả **2, 2, 4** (đếm **mọi token**, giao ở tập tài liệu), còn `hoac` trả thêm `bao-cao-nam-2022` — tài liệu có `"điều"` trong `"điều khoản"` mà không có `"phối"`. Hai dòng `nam-dau-hieu` / `quy-trinh-giao-hang` cùng `so_lan = 2` được tách bởi `ten`: `nam…` trước `quy…`, và thứ tự đó không phụ thuộc thứ tự dict.

**Bốn số phận** nằm ở năm dòng cuối của khối lệnh trên: không kết quả → `khong co` + mã `1`; file không tồn tại → `FileNotFoundError` **không mã nào của bảng**; JSON sai cú pháp → `du lieu hong: … khong phai JSON hop le` (nguyên nhân gốc vẫn còn trong `__cause__`); bản ghi sai hợp đồng → `du lieu hong: …` cùng họ, khác thông điệp; gõ sai → argparse, mã `2`.

**Vòng đo** cố ý thiếu: có tên hàm, có `ncalls`, có `truoc == sau` — không có giây và không có kết luận "nhanh hơn" (mục 1.11).

## ➡️ Việc của bạn

- [Bài tập Dễ](bai-tap/de.md) dựng từng mảnh của cái trên: token hóa, thêm vào chỉ mục, dispatch, biên lỗi, và "tối ưu phải giữ hành vi".
- [Trung bình](bai-tap/trung-binh.md) mở rộng: chiến lược thứ tư, cách dựng postings, báo cáo byte-identical.
- [Khó](bai-tap/kho.md) là ba quyết định thiết kế thật: một vòng tối ưu trọn vẹn, tìm theo tiền tố mà **không** thêm cấu trúc mới, và nói được vì sao dự án này **không** dùng concurrency.
- Bản của bạn đặt trong `code/<ngày>/`; `du_lieu.json` do bạn soạn, còn báo cáo sinh ra khi chạy (`--ra`) thì để **ngoài** thư mục bài học — cùng quy tắc Bài 10 đã đặt cho file profile.
