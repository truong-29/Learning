# Bài 09 — Ví dụ minh họa tổng hợp

> Track: Trung cấp (Intermediate) · Bài 09

## 💡 Ví dụ minh họa tổng hợp

Một tổ kỹ thuật ghi lại **ca trực** của từng người. Việc cần làm: tính giờ công cho mỗi người, xem mỗi ngày có ai trực, tìm khoảng nghỉ dài nhất giữa hai ca liên tiếp, và giữ "3 ca gần nhất" để in ra màn hình. Không có gì ngoài `datetime` + `collections` + `itertools` — và **không có vòng lặp nào cộng dồn bằng tay kiểu Bài 02**.

Đặt file vào một thư mục trống rồi chạy `python lich_truc.py`.

```python
# lich_truc.py
"""Thống kê ca trực của tổ kỹ thuật: giờ công, coverage trong tuần, khoảng nghỉ giữa hai ca."""

from collections import Counter, defaultdict, deque, namedtuple
from datetime import datetime, timedelta, timezone
from itertools import groupby, pairwise

MUI_GIO = timezone(timedelta(hours=7))          # UTC+7: tự khai báo, không cần tzdata

Ca = namedtuple("Ca", ["nhan_vien", "bat_dau", "ket_thuc"])

DONG_THO = [
    ("An",   "2026-09-28T20:00", "2026-09-29T06:00"),
    ("Binh", "2026-09-29T06:00", "2026-09-29T14:00"),
    ("An",   "2026-09-29T14:00", "2026-09-29T20:00"),
    ("Chi",  "2026-09-30T08:00", "2026-09-30T16:00"),
    ("Binh", "2026-10-01T00:00", "2026-10-01T08:00"),
    ("An",   "2026-10-01T08:00", "2026-10-01T12:00"),
]

THU = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]   # weekday(): Thứ Hai = 0


def doc(dong_tho):
    """Đóng dấu múi giờ lên giờ địa phương vừa đọc (chưa quy đổi sang múi khác)."""
    ket_qua = []
    for nhan_vien, bat_dau, ket_thuc in dong_tho:
        ket_qua.append(Ca(
            nhan_vien,
            datetime.fromisoformat(bat_dau).replace(tzinfo=MUI_GIO),
            datetime.fromisoformat(ket_thuc).replace(tzinfo=MUI_GIO),
        ))
    return ket_qua


def gio_cong_theo_nguoi(danh_sach_ca):
    so_gio = Counter()
    for c in danh_sach_ca:
        so_gio[c.nhan_vien] += (c.ket_thuc - c.bat_dau).total_seconds() / 3600
    return so_gio


def bao_cao_theo_ngay(danh_sach_ca):
    da_sap = sorted(danh_sach_ca, key=lambda c: c.bat_dau)
    for ngay, nhom in groupby(da_sap, key=lambda c: c.bat_dau.date()):
        ten = [c.nhan_vien for c in nhom]
        print(f"  {ngay.isoformat()} ({THU[ngay.weekday()]}): {len(ten)} ca -> {', '.join(ten)}")


def khoang_nghi_nhieu_nhat(danh_sach_ca):
    """Số phút nghỉ dài nhất giữa hai ca liên tiếp của từng người."""
    theo_nguoi = defaultdict(list)
    for c in danh_sach_ca:
        theo_nguoi[c.nhan_vien].append(c)
    ket_qua = {}
    for nhan_vien, ca in theo_nguoi.items():
        da_sap = sorted(ca, key=lambda c: c.bat_dau)
        phut = [(sau.bat_dau - truoc.ket_thuc).total_seconds() / 60
                for truoc, sau in pairwise(da_sap)]
        ket_qua[nhan_vien] = max(phut) if phut else 0.0
    return ket_qua


def gan_nhat(danh_sach_ca, so_luong=3):
    von = deque(maxlen=so_luong)
    for c in sorted(danh_sach_ca, key=lambda c: c.bat_dau):
        von.append(c)
    return list(von)


def chay(dong_tho=DONG_THO):
    cac_ca = doc(dong_tho)
    print(f"Đọc {len(cac_ca)} ca, từ {cac_ca[0].bat_dau:%d/%m/%Y %H:%M} "
          f"đến {cac_ca[-1].ket_thuc:%d/%m/%Y %H:%M}")
    print("Giờ công (nhiều nhất trước):")
    for nhan_vien, so_gio in gio_cong_theo_nguoi(cac_ca).most_common():
        print(f"  {nhan_vien}: {so_gio:.1f} giờ")
    print("Theo ngày:")
    bao_cao_theo_ngay(cac_ca)
    theo_thu = Counter(c.bat_dau.weekday() for c in cac_ca)
    print("Số ca theo thứ:", ", ".join(f"{THU[th]} {theo_thu[th]}" for th in sorted(theo_thu)))
    print("Khoảng nghỉ dài nhất:",
          ", ".join(f"{nv} {int(phut)} phút" for nv, phut in sorted(khoang_nghi_nhieu_nhat(cac_ca).items())))
    print("Ba ca cuối:", ", ".join(c.nhan_vien for c in gan_nhat(cac_ca)))
    utc = cac_ca[0].bat_dau.astimezone(timezone.utc)
    print(f"Ca đầu quy đổi ra UTC: {utc:%Y-%m-%dT%H:%M} (múi gốc {cac_ca[0].bat_dau.utcoffset()})")


if __name__ == "__main__":
    chay()
```

### Kết quả chạy thật

```text
Đọc 6 ca, từ 28/09/2026 20:00 đến 01/10/2026 12:00
Giờ công (nhiều nhất trước):
  An: 20.0 giờ
  Binh: 16.0 giờ
  Chi: 8.0 giờ
Theo ngày:
  2026-09-28 (T2): 1 ca -> An
  2026-09-29 (T3): 2 ca -> Binh, An
  2026-09-30 (T4): 1 ca -> Chi
  2026-10-01 (T5): 2 ca -> Binh, An
Số ca theo thứ: T2 1, T3 2, T4 1, T5 2
Khoảng nghỉ dài nhất: An 2160 phút, Binh 2040 phút, Chi 0 phút
Ba ca cuối: Chi, Binh, An
Ca đầu quy đổi ra UTC: 2026-09-28T13:00 (múi gốc 7:00:00)
```

### Đọc lại từng đoạn

**Cửa đọc (`doc`).** `fromisoformat` đủ dùng vì dữ liệu đã theo ISO (mục 1.3). Ngay sau đó là `.replace(tzinfo=MUI_GIO)` — mục 1.6 gọi đúng là **đóng dấu**: "giờ 20:00 trong file là giờ UTC+7". Đây là chỗ `replace` là lựa chọn **đúng**; nó chỉ thành bug khi bạn dùng nó để *quy đổi*.

Cái giá thật của việc đổi `replace` thành `astimezone` ở cửa đọc thì phải nói cho đúng. Đã chạy **toàn bộ chương trình** với cả hai bản trên máy này: output giống nhau **từng ký tự**, giờ công vẫn là `20.0 / 16.0 / 8.0`. Lý do: `astimezone` gặp object naive thì giả định naive đó đang ở múi **của máy**, mà máy đo bài đúng là UTC+7 (`SE Asia Standard Time`), nên hai cách chạm vào cùng một khoảnh khắc. Vậy **đừng** coi "giờ công sẽ lệch" là dấu hiệu nhận dạng của lỗi này: hiệu giữa hai mốc không đổi khi cả hai mốc cùng chịu một phép quy đổi. Thứ đổi là **chữ hiển thị, nhãn ngày và kết quả gom nhóm theo ngày** — và nó chỉ lộ trên máy có múi khác UTC+7. Đo trực tiếp, không phụ thuộc múi máy:

```python
from datetime import datetime, timedelta, timezone

MUI_GIO = timezone(timedelta(hours=7))
ca_utc = datetime(2026, 9, 28, 20, 0, tzinfo=timezone.utc)   # mốc đã chắc chắn ở UTC
print(ca_utc.replace(tzinfo=MUI_GIO))      # 2026-09-28 20:00:00+07:00  — đổi nhãn, giữ nguyên chữ số
print(ca_utc.astimezone(MUI_GIO))          # 2026-09-29 03:00:00+07:00  — quy đổi, đổi chữ số
print(ca_utc.replace(tzinfo=MUI_GIO) == ca_utc.astimezone(MUI_GIO))   # False
print(ca_utc.replace(tzinfo=MUI_GIO).date(), ca_utc.astimezone(MUI_GIO).date())   # 2026-09-28 2026-09-29
dau, cuoi = ca_utc, ca_utc + timedelta(hours=10)
print((cuoi - dau).total_seconds() / 3600)   # 10.0
d7, c7 = dau.astimezone(MUI_GIO), cuoi.astimezone(MUI_GIO)
print((c7 - d7).total_seconds() / 3600, "|", dau.date(), "->", d7.date())   # 10.0 | 2026-09-28 -> 2026-09-29
```

Ba dòng giữa là chỗ hỏng thật: cùng một khoảnh khắc, hai cách diễn đạt **lệch nhau một ngày lịch**. Hai dòng cuối là chỗ phải nhớ: độ dài thì **bất biến** dưới một phép quy đổi đều (`10.0` cả hai lần), nhưng `bao_cao_theo_ngay` ở trên gom nhóm bằng `bat_dau.date()` — ca 20:00 UTC sau khi quy đổi rơi vào ngày **29/09**, tức cùng dữ liệu mà ra hai bảng phân bổ khác nhau. Dùng sai `replace`/`astimezone` vì thế phá **số liệu ngày và nhãn in ra** kể cả khi mọi hiệu số vẫn đúng.

**Giờ công (`gio_cong_theo_nguoi`).** Hiệu hai `datetime` aware cho một `timedelta`; `total_seconds()/3600` cho số giờ thật, kể cả khi ca vắt qua nửa đêm. `Counter` tự cho `0` với người chưa có ca nào (mục 1.7), nên hàm này không cần dòng `if nhan_vien not in so_gio` nào cả.

**Báo cáo theo ngày (`bao_cao_theo_ngay`).** Sắp `key=lambda c: c.bat_dau` rồi `groupby` **cùng** `key` đó, nhưng key của `groupby` là `c.bat_dau.date()` — hợp lệ vì hai key này tạo ra cùng một trật tự nhóm (sắp theo mốc đầy đủ thì các ngày tự liền kề). Đây là kiểu "sắp đúng" mà mục 1.11 luật 1 đòi.

**Hai quyết định nghiệp vụ lộ ra ở dòng kết quả.** Ca `28/09 20:00 → 29/09 06:00` được tính cho ngày **28/09** (ngày bắt đầu). Đổi quy tắc thành "ngày kết thúc" thì con số `T2 1, T3 2…` đổi ngay. Module chuẩn không quyết giúp bạn (mục 1.1) — nhưng code phải nói ra, và ở đây nó nói bằng `key=lambda c: c.bat_dau.date()`.

**Khoảng nghỉ (`khoang_nghi_nhieu_nhat`).** Gom theo người bằng `defaultdict(list)` (mục 1.8 — ở đây "đọc là tạo" là **điều ta muốn**), sắp từng người, rồi `pairwise` đưa ra các cặp ca liên tiếp: `2160 phút` của An là 36 giờ (20:00 ngày 29/09 → 08:00 ngày 01/10), `2040 phút` của Binh là 34 giờ. Chi có **một** ca nên không có cặp nào — nhánh `if phut else 0.0` sinh ra dòng `Chi 0 phút`. Không có `IndexError`, không có `range(1, len(ds))`.

**Ba ca cuối (`gan_nhat`).** `deque(maxlen=3)` nhận cả sáu ca và tự rơi ba ca đầu (mục 1.10) — độ dài bộ nhớ bị chặn ngay cả khi file có mười triệu ca.

**Dòng UTC cuối.** `astimezone(timezone.utc)` quy đổi thật: 20:00 UTC+7 = 13:00 UTC. Trong f-string, `{utc:%Y-%m-%dT%H:%M}` đi qua `strftime` (mục 1.3); phần `{...utcoffset()}` in ra `7:00:00` vì đó là một `timedelta`.

### Ba điều ví dụ này vừa chặn bạn mắc

1. **Không tự viết vòng cộng dồn** `if key in d: ... else: ...` — `Counter`/`defaultdict` đã làm, với điều kiện bạn hiểu tác dụng phụ của `defaultdict` (mục 1.8).
2. **Không tính giờ bằng chuỗi** — mọi so sánh ở đây chạy trên `datetime` aware, nên `sorted` và hiệu số đều có nghĩa (mục 1.5).
3. **Không giữ "N gần nhất" bằng list rồi cắt** — `deque(maxlen=N)` chặn bộ nhớ trước khi bạn kịp đo (mục 1.10, nối Bài 07 §1.7).

Tự thử thêm (không bắt buộc): thêm vào `DONG_THO` một ca của người tên **"Chi"** trùng key với ca cũ, và một ca có `bat_dau` viết kiểu `01/10/2026 08:00`. Chạy lại và giải thích vì sao một cái **không** làm sai số liệu, còn cái kia **dừng chương trình bằng `ValueError`**.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
