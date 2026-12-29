# Bài 11 — Kiến thức cơ bản

> Track: Trung cấp (Intermediate) · Bài 11

## 📖 1. Kiến thức cơ bản

### 1.1. "Chạy thử bằng mắt" dừng ở đâu

Ở mười bài trước, cách kiểm tra là: chạy file, nhìn output, thấy hợp lý thì thôi. Cách đó có ba lỗ hổng mà dự án thật trả giá:

- **không lặp lại được**: lần sau sửa xong phải nhìn lại từ đầu;
- **không phủ được biên**: bạn nhìn thấy ca xuyên nửa đêm, nhưng không ai nhìn thấy `danh_sach_rong`;
- **không chỉ ra chỗ hỏng**: output sai, nhưng sai từ hàm nào trong bốn hàm?

Test là đoạn code **nói bằng công thức** "với đầu vào này, tôi đòi đầu ra kia", và pytest là cái máy chạy những tuyên bố đó mỗi lần bạn gõ một lệnh. Còn debugger (`breakpoint()`) là công cụ cho lúc **không biết mình đang tìm gì**: nó cho bạn hỏi chương trình đang chạy, ngay tại dòng đó, "biến này bây giờ là gì?".

Trước khi làm bài: **pytest là gói ngoài, phải cài** — xem mục "🧰 Cài đặt công cụ" trong [README](README.md). Mọi output trong bài đo trên pytest 8.2.2.

### 1.2. Cấu trúc dự án, và `python -m pytest` khác `pytest` ở đâu

Cấu trúc nhỏ nhất đủ dùng — dùng lại đúng thứ đã học ở Bài 05:

```text
du_an/
├── conftest.py                 # fixture dùng chung (mục 1.8)
├── thuoc/
│   ├── __init__.py
│   └── lich.py
└── tests/
    └── test_lich.py            # from thuoc.lich import ...
```

Chạy **từ `du_an/`**:

```bash
python -m pytest
```

Vì sao không phải `pytest` cho ngắn? Hai lệnh **không cùng cách tìm module**, và khác biệt đó phụ thuộc **bố cục thư mục**. Ma trận đã đo thật bằng suite 9 test của [2-vi-du-tong-hop.md](2-vi-du-tong-hop.md), trên hai biến thể chỉ khác việc có `conftest.py` ở gốc hay không (pytest 8.2.2, Windows):

| Bố cục gốc `du_an/` | `pytest` | `python -m pytest` |
|---|---|---|
| **có** `conftest.py` ở gốc | `collected 9 items` → `9 passed` (exit 0) | `collected 9 items` → `9 passed` (exit 0) |
| **không có** `conftest.py` ở gốc | `E   ModuleNotFoundError: No module named 'thuoc'`, exit **2** | import được; `4 passed, 5 errors` kèm `E   fixture 'moc' not found`, exit **1** |

Cơ chế: `python -m <module>` đặt **thư mục hiện hành lên đầu `sys.path`** (Bài 05 §1.9 nói đúng chuyện này cho `python -m cua_hang.chay`), nên `import thuoc.lich` bao giờ cũng tìm thấy. Lệnh `pytest` trần thì không làm thế — nhưng khi có `conftest.py` nằm ở gốc, pytest đưa chính thư mục đó vào `sys.path` trong lúc nạp conftest, nên hai lệnh **tình cờ cho kết quả giống nhau**. Bỏ `conftest.py` đi là khác biệt lộ ra ngay.

Hai hệ quả thực dụng:

1. Quy tắc làm việc: **`python -m pytest` từ thư mục gốc dự án**. Ngoài chuyện `sys.path`, nó còn đảm bảo chạy bằng đúng Python đang kích hoạt trong venv (Bài 05 §1.8) — lệnh `pytest` trần có thể trỏ sang một Python khác, ở ngoài venv.
2. Đừng dùng "hai lệnh cho kết quả khác nhau" như một sự thật phổ quát. Nó là tính chất của **bố cục**: layout có `conftest.py` ở gốc thì cả hai cùng xanh; layout chỉ có package + `tests/` thì chỉ một trong hai chạy được.

### 1.3. Đặt tên sao cho pytest **tìm thấy**

pytest không chạy hàm của bạn nếu nó không biết đó là test. Ba quy ước (đo trên pytest 8.2.2):

| Thứ | Được thu thập khi |
|---|---|
| file | tên bắt đầu bằng `test_` **hoặc** kết thúc bằng `_test.py` |
| hàm | tên bắt đầu bằng `test_` |
| class | tên bắt đầu bằng `Test`, và **không** có `__init__` |

Cái cuối có răng: đặt `def __init__` trong class test thì pytest bỏ qua **cả class**, chỉ để lại một warning:

```text
PytestCollectionWarning: cannot collect test class 'TestCoKhatTao' because it has a __init__ constructor
```

Bạn vẫn thấy `1 passed` — vì test kia trong class đó **không tồn tại đối với pytest**. Bài 12 (Track 01) dạy `__init__` chạy khi tạo object; pytest lại **tự tạo** object của class test theo cách của nó, nên nó từ chối clase nào tự giành quyền khởi tạo. Với bài này: một hàm `test_*` trong một file `test_*.py` là đủ, chưa cần class.

### 1.4. `assert` trần, và lý do pytest đáng dùng hơn `assert` của Python

Test chỉ là hàm có `assert`:

```python
def test_trung_binh():
    assert sum([1, 2, 4]) / 3 == 2.33
```

Chạy bằng Python thường, thất bại chỉ nói "AssertionError". Chạy bằng pytest (lệnh: `python -m pytest tests/test_thatbai.py`), cùng dòng đó nói nhiều hơn — pytest **viết lại** (rewrite) assert để in ra giá trị thật của từng vế:

```text
    def test_trung_binh_co_so_le():
>       assert trung_binh([1, 2, 4]) == 2.33
E       assert 2.3333333333333335 == 2.33
E        +  where 2.3333333333333335 = trung_binh([1, 2, 4])
```

Ba thông tin bạn không phải đi tìm: **kết quả thật là bao nhiêu**, **nó đến từ lời gọi nào** (`+ where ...`), và **dòng nào** (`tests\test_thatbai.py:5`). Với chuỗi, pytest còn in diff hai bên:

```text
E       AssertionError: assert 'abc' == 'abd'
E
E         - abd
E         + abc
```

Đọc chiều diff: ở assert `A == B`, dòng `+` là vế **trái** (thực nhận) và dòng `-` là vế **phải** (mong đợi) — đo bằng cách đảo hai vế thì hai dòng đổi chỗ cho nhau. Đừng nhầm với convention của git diff.

Một test nên kiểm **một** điều. `assert x == 1 and len(y) == 3` gộp hai tuyên bố vào một chỗ hỏng, và khi nó fail bạn không biết phần nào (pytest in được cả hai vế nhưng bạn vẫn phải đoán).

### 1.5. Đọc một lần chạy

```text
collected 9 items

tests\test_lich.py .........                                          [100%]

9 passed in 0.18s
```

- mỗi `.` là một test **pass**, `F` fail, `E` lỗi khi dựng (error, thường ở fixture/import), `s` skipped;
- `collected N items` là bằng chứng pytest **đã thấy** test của bạn — con số này nhỏ hơn số test bạn viết là dấu hiệu của mục 1.3;
- dòng cuối kèm thời gian; thời gian không phải thứ để tin, `collected` mới là thứ để kiểm.

Exit code rất quan trọng khi bạn đưa test vào script (Bài 12 dùng nó). Bảng dưới là **sáu mã pytest định nghĩa** (tài liệu pytest 8.2, mục exit codes); cột phải ghi rõ mã nào tôi đo được trong bài này, mã nào không:

```text
0  tất cả test được thu thập và pass          -> đo: dự án sạch
1  có test thu thập được nhưng fail            -> đo: một test fail
2  phiên chạy bị người dùng ngắt               -> đo: lỗi import lúc thu thập ở mục 1.2
3  lỗi nội bộ của pytest                       -> KHÔNG đo được trong bài này
4  dùng sai câu lệnh (tên test không tồn tại,
   tham số lạ)                                 -> đo: một node id sai
5  không thu thập được test nào                -> đo: -k không khớp gì; thư mục test rỗng
```

Phân biệt lỗi ở các giai đoạn:

- **`E` trong output không phải một mã thoát.** Một test dựng dữ liệu thất bại (fixture raise) là *error* trong báo cáo, nhưng pytest vẫn chạy hết phiên và trả **1**. Tài liệu pytest mô tả mã **2** là phiên chạy bị người dùng ngắt; trong layout không có `conftest.py` gốc ở mục 1.2, lỗi import lúc thu thập cũng làm phiên bị dừng và runtime trả **2**.
- Mã **3** là lỗi nội bộ pytest, không phải lỗi thu thập/import.
- **Exit code 5 trông giống thành công** nếu script của bạn chỉ kiểm tra "lệnh có chạy không": không có test nào cũng là "không có test fail". Vì vậy script tự động nên kiểm `== 0` **và** đọc `collected N items`.

### 1.6. Test **hành vi lỗi** và test số thực

Bài 03 dạy bạn chọn lớp lỗi; pytest cho cách **đòi** lớp lỗi đó:

```python
import pytest


def trung_binh(danh_sach):
    return sum(danh_sach) / len(danh_sach)


def test_danh_sach_trong():
    with pytest.raises(ZeroDivisionError):
        trung_binh([])
```

`pytest.raises` là context manager (cấu trúc `with` đã học ở Bài 10 Track 01): thân `with` **phải** raise đúng lớp đó thì test pass. Không raise thì:

```text
E   Failed: DID NOT RAISE <class 'ValueError'>
```

Còn đây là chỗ float (Bài 02 Track 01 đã gặp `float`) phá test:

```python
print(0.1 + 0.2 == 0.3)   # False
print(repr(0.1 + 0.2))    # 0.30000000000000004
```

Đừng bao giờ viết `assert tinh_tien() == 0.3`. Dùng xấp xỉ:

```python
def test_tien():
    assert 0.1 + 0.2 == pytest.approx(0.3)     # pass
```

`pytest.approx` so với một dung sai tương đối mặc định — nghĩa là nó chấp `0.30000000000000004` và các lỗi làm tròn thông thường, nhưng **không** chấp `0.31`. Đây là công cụ đúng khi bạn tin phép tính nhưng không tin biểu diễn nhị phân; nó **không** phải chỗ để "nới cho test pass" khi kết quả sai hẳn.

### 1.7. `parametrize`: một logic, nhiều bộ dữ liệu

Bốn test gần giống nhau:

```python
def test_ma_12():
    assert ma_hop_le("SP-12") is True


def test_ma_qua_dai():
    assert ma_hop_le("SP-12345") is False
```

nén thành một:

```python
import pytest


@pytest.mark.parametrize("chuoi, mong_doi", [
    ("TD-123", True),
    ("TD-123A", True),
    ("TD-1234", False),
    ("td-123", False),
])
def test_ma(chuoi, mong_doi):
    assert ma_hop_le(chuoi) is mong_doi
```

Chạy với `-v`, mỗi bộ dữ liệu là **một test riêng** với id của nó (bốn dòng giữa, trích từ dự án ở `2-vi-du-tong-hop.md`):

```text
tests/test_lich.py::test_ma[TD-123-True] PASSED                          [ 33%]
tests/test_lich.py::test_ma[TD-123A-True] PASSED                         [ 44%]
tests/test_lich.py::test_ma[TD-1234-False] PASSED                        [ 55%]
tests/test_lich.py::test_ma[td-123-False] PASSED                         [ 66%]
```

Điểm mấu chốt so với một vòng `for` bên trong test: vòng `for` **dừng ở trường hợp sai đầu tiên** và bạn mất luôn thông tin về các trường hợp còn lại; `parametrize` báo cáo từng cái. Decorator này cũng không phải phép màu — Bài 08 §1.6 đã dạy `@` chỉ là phép gán lại, và ở đây pytest dùng nó để **đính dữ liệu vào hàm** cho lần thu thập.

### 1.8. Fixture: pytest dựng giúp bạn dữ liệu sạch

```python
import pytest


@pytest.fixture
def moc():
    return datetime(2026, 10, 1, 8, 0, tzinfo=timezone.utc)


def test_qua_han(moc):                      # tham số tên `moc` -> pytest đổ fixture vào
    assert qua_han(moc, moc + timedelta(hours=13)) is True
```

Ba điều cơ chế:

1. **Nối bằng tên**, không bằng vị trí: hàm test khai báo tham số `moc`, pytest tìm fixture cùng tên rồi gọi nó.
2. **Mặc định: một bản mới cho mỗi test.** Bằng chứng đo được — fixture trả một list rỗng, test thứ nhất `append` một phần tử, test thứ hai vẫn thấy rỗng; và teardown in ra hai dòng khác nhau:
   ```text
   [setup]
   [teardown] da dung 1 lan
   [setup]
   [teardown] da dung 0 lan
   ```
3. **`yield` tách setup và teardown**: phần trước `yield` chạy trước test, giá trị yield được đưa cho test, phần sau `yield` chạy **sau** test kể cả khi test fail — cùng tính "tạm dừng/trả về" của generator ở Bài 07 §1.6.

Fixture định nghĩa trong `conftest.py` (đặt cạnh thư mục `tests/`) thì **mọi** file test trong thư mục đó dùng được mà không import gì. Đây là cách chuẩn để chia sẻ dữ liệu, không phải `import fixture` từ file test khác.

Và có một fixture dựng sẵn cho việc test file: `tmp_path` — pytest tạo một thư mục tạm **riêng cho từng test** và dọn sau đó. Nó là object `pathlib.Path`, ba thao tác đủ dùng:

```python
def test_ghi_doc(tmp_path):
    tep = tmp_path / "hang.csv"          # nối đường dẫn bằng /
    tep.write_text("ma,sl\nSP-12,3\n", encoding="utf-8")
    assert "SP-12" in tep.read_text(encoding="utf-8")
```

`/` ở đây không phải phép chia: `Path` định nghĩa `__truediv__` (Bài 04 §1.7 — magic method). Đo trên Windows, đường dẫn pytest đưa ra trông như `C:\Users\<ban>\AppData\Local\Temp\pytest-of-<ban>\pytest-<số>\test_ghi_doc0\hang.csv` — mỗi test một thư mục, nên hai test cùng ghi `hang.csv` **không** đè nhau.

### 1.9. Test phải độc lập — ba kiểu phụ thuộc phổ biến

| Kiểu phụ thuộc | Hệ quả | Cách tránh |
|---|---|---|
| Test B đọc dữ liệu test A để lại | chạy lẻ thì pass, chạy cả suite thì fail (hoặc ngược lại) | fixture dựng lại dữ liệu mỗi test; đừng dùng biến module để "truyền" |
| Ghi vào một đường dẫn cố định (`"kq.csv"`) | hai test, hai máy, hai lần chạy → đè nhau; file cũ làm kết quả sai | `tmp_path` |
| Sửa object chia sẻ (dict/list module-level) | số liệu thay đổi theo thứ tự | cho fixture trả bản mới (`return dict(MAU)`) — Bài 01 đã dạy tạo bản sao |

Trong một file, pytest giữ **thứ tự khai báo** (đo được: hai test khai báo trước/sau chạy đúng thứ tự đó). Nhưng đó là hành vi của bộ thu thập, không phải hợp đồng của pytest, và giữa các file thì thứ tự phụ thuộc cách nó đi tìm thư mục. Kết luận thực dụng: đừng bao giờ viết test mà chạy sai khi đổi thứ tự — chạy `python -m pytest tests/test_b.py tests/test_a.py` và `python -m pytest` để tự kiểm suite của bạn có ổn định không.

### 1.10. Debugger: `breakpoint()` và các lệnh pdb

`breakpoint()` là hàm dựng (Python 3.7+): gặp nó, chương trình dừng và đưa bạn vào pdb với đầy đủ ngữ cảnh **tại** dòng đó — không cần đoán tên biến để viết `print`, không cần thêm/xóa sáu dòng print.

```python
def qua_han(lan_gan_nhat, hien_tai):
    chenhl = (hien_tai - lan_gan_nhat).total_seconds() / 3600
    breakpoint()
    return chenhl > 12
```

Chạy `python pdb_demo.py`, rồi gõ `p chenhl` · `p hien_tai - lan_gan_nhat` · `p NGUONG` · `n` · `c`. Transcript thật, đường dẫn rút gọn (khi gõ tay, chính quyền lệnh cũng hiện sau `(Pdb)`; khi input được chuyển qua pipe thì chỉ còn các dòng kết quả như dưới):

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

`p chenhl` cho `11.983…`, `p hien_tai - lan_gan_nhat` cho `timedelta(seconds=43140)`; đối chiếu với `NGUONG = 43200` giây thì chương trình trả lời đúng: **thiếu một phút**, chưa quá hạn. Không một dòng `print` nào được thêm vào file, và bạn có cả **kiểu dữ liệu** chứ không chỉ con số.

Lệnh cần biết (tài liệu `pdb` liệt kê đầy đủ, đây là sáu cái đủ dùng hằng ngày):

| Lệnh | Làm gì |
|---|---|
| `p <bieu_thuc>` | in giá trị của **biểu thức** (không chỉ biến) |
| `n` | chạy tới dòng **kế tiếp** trong cùng hàm (next) |
| `s` | **bước vào** trong hàm được gọi (step) |
| `c` | chạy tiếp tới breakpoint/điểm dừng kế tiếp (continue) |
| `ll` | in code quanh dòng hiện tại |
| `w` | in **stack**: mình đang ở trong những lời gọi nào |
| `q` | thoát debugger (dừng chương trình) |

Kết hợp với test: `python -m pytest --pdb` — khi có test fail, pytest đưa thẳng bạn vào pdb **tại dòng assert**, nơi bạn gõ `p` để hỏi hai vế. Muốn bỏ qua breakpoint() khi chạy tự động (ví dụ trong CI), đặt biến môi trường `PYTHONBREAKPOINT=0`: khi đó `breakpoint()` thành no-op (tài liệu: hook đọc biến này lúc gọi).

### 1.11. Chọn gì để test, và năm lá bài đọc output

Không test "dòng code", test **hành vi nhìn thấy được**:

| Đáng test | Ví dụ với `lich.py` |
|---|---|
| Hành vi chính | uống lúc 8:00 + 8 giờ → 16:00 |
| Biên | đúng 12 giờ: chưa quá hạn; 12 giờ 1 phút: quá hạn |
| Lỗi nghiệp vụ | mã sai định dạng, dict thiếu khóa |
| Cái đã từng hỏng | mỗi bug được sửa → thêm một test giữ nó |
| Công thức/dữ liệu thật | số giây trong `timedelta`, không phải chuỗi in ra |

Không đáng test: thư viện chuẩn (`timedelta` cộng đúng chưa?), hàm chỉ `print`, mọi con đường trong module. Quy ước thực dụng: test **cái bạn đoán sai**.

Năm cờ đọc output (đo trên 8.2.2):

```bash
python -m pytest -v             # mỗi test một dòng + id của parametrize
python -m pytest -q             # gọn: chỉ dấu chấm/F và summary
python -m pytest -k "ma"        # chỉ test có tên chứa `ma`
python -m pytest -x             # dừng ngay ở test đầu tiên fail
python -m pytest --tb=short     # traceback rút gọn, vẫn đủ chỗ hỏng
python -m pytest tests/test_lich.py::test_qua_han_sat_nguong   # gọi đích danh một test
```

`--tb=long/short/line/native`: `short` bỏ phần thân hàm, giữ dòng hỏng + hai vế; `line` chỉ một dòng; `native` in traceback như Python thường (mất assert rewriting — đừng dùng khi debug test).

### 1.12. Bảng quyết định

| Việc | Dùng |
|---|---|
| Viết test cho một dự án nhỏ | `test_*.py` + `def test_*` + `assert` trần |
| Nhiều bộ dữ liệu cho cùng một logic | `@pytest.mark.parametrize` |
| Đòi một lỗi phải xảy ra | `with pytest.raises(Lop):` |
| So số thực | `pytest.approx` |
| Dựng dữ liệu lặp lại | `@pytest.fixture` (đặt `conftest.py` nếu dùng chung) |
| Test đọc/ghi file | fixture `tmp_path` |
| Không biết vì sao sai | `breakpoint()` + `p`, `n`, `s`, `w` |
| Test fail mà không hiểu | `python -m pytest --pdb` |
| Chạy test trong script/CI | `python -m pytest -q`, kiểm exit code **và** `collected N` |

pytest không thay thế được: profiler (nhanh/chậm là chuyện khác), và thứ **không tái hiện được** (network, thời gian máy). Gặp loại sau, kỹ năng cần dùng là **tách** phần cần đồng hồ ra thành tham số (mục 1.8 và Bài tập Khó 2) chứ không phải tìm cờ.
