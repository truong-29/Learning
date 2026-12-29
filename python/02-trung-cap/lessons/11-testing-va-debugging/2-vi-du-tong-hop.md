# Bài 11 — Ví dụ minh họa tổng hợp

> Track: Trung cấp (Intermediate) · Bài 11

## 💡 Ví dụ minh họa tổng hợp

Một package nhỏ `thuoc/` ghi lại lịch uống thuốc (dữ liệu và hàm lấy đúng chất Bài 09: `datetime` aware, `timedelta`, `re` của Bài 10). Việc của bài này là dựng **suite test** quanh nó: fixture dùng chung qua `conftest.py`, `parametrize` cho định dạng mã, test biên "đúng 12 giờ", và một bug được tìm bằng debugger chứ không bằng `print`.

Cây thư mục (đặt `conftest.py` **ngoài** `tests/`, cạnh nó):

```text
du_an/
├── conftest.py
├── thuoc/
│   ├── __init__.py
│   └── lich.py
└── tests/
    └── test_lich.py
```

### `thuoc/lich.py`

```python
"""Lịch uống thuốc: tính lần kế tiếp, phát hiện quá hạn, kiểm mã thuốc."""

import re
from datetime import datetime, timedelta

MA = re.compile(r"TD-\d{3}[A-Z]?")
NGUONG_QUA_HAN_GIO = 12


def lan_ke_tiep(lan_truoc, tau_uong):
    """lan_truoc là datetime aware; tau_uong là số giờ."""
    return lan_truoc + timedelta(hours=tau_uong)


def qua_han(lan_gan_nhat, hien_tai):
    """True nếu đã hơn NGUONG_QUA_HAN_GIO giờ kể từ lần uống gần nhất."""
    return (hien_tai - lan_gan_nhat) > timedelta(hours=NGUONG_QUA_HAN_GIO)


def ma_hop_le(chuoi):
    return bool(MA.fullmatch(chuoi))


def mo_ta(bo):
    ten = bo["ten"]
    if "so_gio" not in bo:
        return f"{ten}: chưa ghi khoảng cách"
    return f"{ten}: mỗi {bo['so_gio']} giờ"
```

(`datetime` được import nhưng nhân chưa dùng tới — cố ý để bạn gặp ở mục "Tự thử thêm".)

### `conftest.py`

```python
from datetime import datetime, timezone

import pytest


@pytest.fixture
def moc():
    """Một mốc thời gian cố định, dựng lại cho từng test."""
    return datetime(2026, 10, 1, 8, 0, tzinfo=timezone.utc)


@pytest.fixture
def lo():
    return {"ten": "Sáng", "so_gio": 8}
```

### `tests/test_lich.py`

Ba file trên là **một dự án**, không phải ba script. Chạy `python -m pytest` từ `du_an/` sẽ tìm thấy package; với cây này, `pytest` trần cũng chạy được vì `conftest.py` ở gốc đưa thư mục dự án vào đường tìm module. Mục 1.2 đo thêm biến thể không có `conftest.py` gốc.

```python
from datetime import timedelta

import pytest
from thuoc.lich import lan_ke_tiep, ma_hop_le, mo_ta, qua_han


def test_lan_ke_tiep_cong_dung_so_gio(moc):
    assert lan_ke_tiep(moc, 8) == moc + timedelta(hours=8)


def test_qua_han_sat_nguong(moc):
    dung_12_gio = moc + timedelta(hours=12)
    assert qua_han(moc, dung_12_gio) is False          # không phải ">" thì đã quá
    assert qua_han(moc, dung_12_gio + timedelta(minutes=1)) is True


@pytest.mark.parametrize("chuoi, mong_doi", [
    ("TD-123", True),
    ("TD-123A", True),
    ("TD-1234", False),
    ("td-123", False),
])
def test_ma(chuoi, mong_doi):
    assert ma_hop_le(chuoi) is mong_doi


def test_mo_ta_co_khoa(lo):
    assert mo_ta(lo) == "Sáng: mỗi 8 giờ"


def test_mo_ta_thieu_khoa(lo):
    assert mo_ta({"ten": "Tối"}) == "Tối: chưa ghi khoảng cách"


def test_fixture_lo_khong_bi_danh_du(lo):
    lo["so_gio"] = 99
    assert mo_ta(lo).endswith("99 giờ")
```

### Chạy thật

```bash
python -m pytest -v
```

```text
============================= test session starts =============================
platform win32 -- Python 3.11.9, pytest-8.2.2, pluggy-1.6.0
rootdir: C:\...\du_an
collected 9 items

tests/test_lich.py::test_lan_ke_tiep_cong_dung_so_gio PASSED             [ 11%]
tests/test_lich.py::test_qua_han_sat_nguong PASSED                       [ 22%]
tests/test_lich.py::test_ma[TD-123-True] PASSED                          [ 33%]
tests/test_lich.py::test_ma[TD-123A-True] PASSED                         [ 44%]
tests/test_lich.py::test_ma[TD-1234-False] PASSED                        [ 55%]
tests/test_lich.py::test_ma[td-123-False] PASSED                         [ 66%]
tests/test_lich.py::test_mo_ta_co_khoa PASSED                            [ 77%]
tests/test_lich.py::test_mo_ta_thieu_khoa PASSED                         [ 88%]
tests/test_lich.py::test_fixture_lo_khong_bi_danh_du PASSED              [100%]

============================== 9 passed in 0.18s ==============================
```

(Dòng `rootdir`/`platform` sẽ mang máy của bạn; dòng `plugins` đã lược vì nó liệt kê những gói không liên quan cài sẵn. Thời gian ở dòng cuối dao động qua từng lần chạy — con số cần nhìn là `collected 9 items`.)

### Thêm một test cho hành vi chưa viết, rồi để nó hỏng

Viết test cho ý "phiếu không có khóa `so_gio` thì phải báo bằng exception của bạn, không in chữ `None`":

```python
def test_mo_ta_thieu_khoa_khong_duoc_in_none(lo):
    assert mo_ta({"ten": "Tối"}) != "Tối: mỗi None giờ"
    assert mo_ta({"ten": "Tối"}).startswith("Tối: chưa ghi")
```

Test này **pass** — vì nhân đã xử lý thiếu khóa. Bây giờ thử với một yêu cầu mà nhân **không** đáp ứng: in tên thuốc. Thêm file mới `tests/test_nhat_ky.py` (cạnh `test_lich.py`):

```python
from thuoc.lich import mo_ta


def test_mo_ta_in_ten_thuoc():
    bo = {"ten": "Sáng", "so_gio": 8, "thuoc": "Vitamin"}
    assert mo_ta(bo) == "Sáng: mỗi 8 giờ, thuốc Vitamin"
```

```bash
python -m pytest tests/test_nhat_ky.py --tb=short
```

```text
tests\test_nhat_ky.py F                                                  [100%]

================================== FAILURES ===================================
___________________________ test_mo_ta_in_ten_thuoc ___________________________
tests\test_nhat_ky.py:6: in test_mo_ta_in_ten_thuoc
    assert mo_ta(bo) == "Sáng: mỗi 8 giờ, thuốc Vitamin"
E   AssertionError: assert 'Sáng: mỗi 8 giờ' == 'Sáng: mỗi 8 ...thuốc Vitamin'
E
E     - Sáng: mỗi 8 giờ, thuốc Vitamin
E     + Sáng: mỗi 8 giờ
=========================== short test summary info ===========================
FAILED tests/test_nhat_ky.py::test_mo_ta_in_ten_thuoc - AssertionError: asser...
============================== 1 failed in 0.33s ==============================
```

Nhìn ba dòng cuối: vế `+` là thứ bạn **nhận được**, vế `-` là thứ bạn **đòi**. Không cần thêm `print` nào để biết `mo_ta` đang bỏ qua khóa `thuoc` — nhưng pytest không tự nói *vì sao*. Đó là việc của debugger, và ở đây bug nằm giữa hai phép tính thời gian nên đáng dừng lại xem.

### Bug "thiếu một phút", tìm bằng `breakpoint()`

Viết tạm một script gọi nhân với ca 11 giờ 59 phút, đặt `breakpoint()` trước dòng `return`:

```python
# pdb_demo.py
from datetime import datetime, timedelta, timezone

MUI = timezone.utc
NGUONG = timedelta(hours=12)


def qua_han(lan_gan_nhat, hien_tai):
    chenhl = (hien_tai - lan_gan_nhat).total_seconds() / 3600
    breakpoint()
    return chenhl > 12


moc = datetime(2026, 10, 1, 8, 0, tzinfo=MUI)
nghi = moc + timedelta(hours=11, minutes=59)
print("ket qua:", qua_han(moc, nghi))
```

Chạy `python pdb_demo.py`, rồi gõ `p chenhl` · `p hien_tai - lan_gan_nhat` · `p NGUONG` · `n` · `c`. Transcript thật (đường dẫn rút gọn; khi gõ tay thì dòng lệnh hiện ngay sau `(Pdb)`, còn nếu bạn chuyển lệnh qua pipe thì chỉ thấy các dòng kết quả):

```text
> ...\pdb_demo.py(11)qua_han()
-> return chenhl > 12
(Pdb) 11.983333333333333
(Pdb) datetime.timedelta(seconds=43140)
(Pdb) datetime.timedelta(seconds=43200)
(Pdb) --Return--
> ...\pdb_demo.py(11)qua_han()->False
-> return chenhl > 12
(Pdb) ket qua: False
```

`(Pdb)` đầu tiên trả `11.983…`, hai dòng sau trả `43140` và `43200` giây — so ra thì **thiếu một phút**, nên `chenhl > 12` là `False` và hàm nói đúng theo luật đã viết. Người đọc nhầm "thiếu một phút" thành "bằng ngưỡng". Không có dòng `print` nào được thêm vào `lich.py`, và câu trả lời có cả **kiểu dữ liệu** (`timedelta`) chứ không chỉ con số.

### Đọc lại từng đoạn

**`moc` là fixture, không phải hằng module.** Nếu đặt `MOC = datetime(...)` ở đầu file test thì mọi test dùng chung **một** object; ở đây pytest gọi lại `moc()` cho từng test, nên không test nào sửa được dữ liệu của test khác — đó chính là mục đích của fixture, và là lý do `test_fixture_lo_khong_bi_danh_du` tồn tại: nó **sửa** `lo` (`lo["so_gio"] = 99`) mà hai test `mo_ta` bên trên vẫn pass.

**Test biên là test có giá trị nhất.** `dung_12_gio` và `dung_12_gio + timedelta(minutes=1)` chặn đúng loại lỗi "dùng `>=` thay `>`" mà mắt không thấy. Muốn chắc mình thật sự kiểm tra, hãy đổi `lich.py` sang `>=` rồi chạy: test phải fail, và đó là bằng chứng test của bạn có răng.

**`parametrize` cho định dạng.** Bốn bộ dữ liệu, bốn id in ra `-v`; ba cái đầu là *hình dạng đúng*, hai cái sau là *hình dạng sai theo cách khác nhau* (quá dài, sai hoa) — chủ ý: mỗi ca biên một kiểu hỏng, không trùng nhau.

**`mo_ta` nhận dict, và test truyền dict thật.** Không dựng object của một class chỉ để test một hàm — `namedtuple` (Bài 09) hoặc dict là đủ, và test ngắn hơn.

**`is False` thay vì `== False`.** `qua_han` trả `bool`, nên `is False` kiểm đúng giá trị; nếu hàm trả về một object "trông như False" (0, rỗng), `is False` fail và cho bạn thấy vấn đề thiết kế thật (Bài 04 §`__eq__` đã bàn về "so kiểu gì").

### Ba điều ví dụ này vừa chặn bạn mắc

1. **Kết quả phụ thuộc cách gọi pytest, và cách gọi đó phụ thuộc bố cục.** Trên đúng cây này: `python -m pytest` xanh, và `pytest` trần cũng xanh **chỉ vì** `conftest.py` nằm ở gốc — xóa nó đi là hai lệnh rẽ làm hai đường khác nhau, exit 2 và exit 1 (mục 1.2 đã đo từng ô). Suite "xanh" trên máy này chưa chắc xanh khi đổi bố cục.
2. **Test không có biên thì chỉ kiểm tra đường vui.** `12 giờ` và `12 giờ 1 phút` cách nhau một dòng, nhưng đó là nơi bug sống.
3. **Sửa cho test pass không phải sửa lỗi.** Nếu bạn đổi expectation cho khớp output hiện tại, bạn vừa viết lại hợp đồng theo ý implementation — hãy quay lại hỏi "ai đúng".

Tự thử thêm (không bắt buộc): (1) bỏ `import datetime` không dùng tới trong `lich.py`, chạy lại suite và xem còn xanh không — suite của bạn có phát hiện được gì không? (2) viết một fixture `lo_sang` trả về dict **cùng một object mỗi lần** (không create mới) và quan sát test nào hỏng trước, vì sao. (3) đổi `NGUONG_QUA_HAN_GIO` thành `11` và cho pytest in **đúng một** lệnh để chạy mỗi test biên.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
