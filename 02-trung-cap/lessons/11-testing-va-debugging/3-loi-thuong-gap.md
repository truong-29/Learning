# Bài 11 — Lỗi thường gặp

> Track: Trung cấp (Intermediate) · Bài 11

## ⚠️ Lỗi thường gặp

Tám mục dưới đây đo trên pytest 8.2.2 + Python 3.11.9 (Windows). Nhóm nguy hiểm nhất là **nhóm thu thập**: code của bạn không chạy thử một dòng nào, và pytest vẫn báo một dòng xanh.

---

### 1. Gọi `pytest` trần trong dự án mà `tests/` import package của dự án

Bố cục tái hiện được (mục 1.2, hàng dưới): `du_an/` có `thuoc/` + `tests/test_lich.py` với `from thuoc.lich import ...`, và **không có** `conftest.py` ở gốc. Chạy từ `du_an/`:

```bash
# layout NÀY (không có conftest.py ở gốc)
pytest
```

**Triệu chứng:**

```text
ImportError while importing test module '...\tests\test_lich.py'
E   ModuleNotFoundError: No module named 'thuoc'
!!!! Interrupted: 1 error during collection !!!!
```

Exit code của lệnh này là **2**, không phải 1. Chạy `python -m pytest` ở cùng layout thì import **thành công** (kết quả lúc này chỉ còn phụ thuộc fixture có tồn tại hay không, exit 1 nếu có test lỗi).

**Vì sao sai:** `pytest` là script do pip cài, chạy bằng Python của nó và **không** đặt thư mục hiện hành lên `sys.path`; `python -m pytest` thì có (Bài 05 §1.9 nói đúng chuyện này cho `python -m cua_hang.chay`). Lưu ý quan trọng để không thành hiểu lầm: thêm `conftest.py` vào gốc `du_an/` thì **cả hai lệnh cùng xanh**, vì pytest nạp conftest đó và đưa thư mục chứa nó vào `sys.path`. Nói cách khác đây không phải "pytest luôn hỏng" — đây là **độ nhạy bố cục**: dự án của bạn đang chạy được nhờ một file tình cờ, và chỉ một trong hai lệnh chạy được ở mọi layout.

**Cách nghĩ để tự sửa:** một thói quen, không cần hiểu sâu: `python -m pytest` từ gốc dự án (và nó còn đảm bảo dùng đúng Python của venv — Bài 05 §1.8). Nếu `ModuleNotFoundError` vẫn còn khi đã dùng `python -m pytest`, nghi `__init__.py` thiếu (Bài 05 §1.6) hoặc bạn đang đứng sai thư mục (mục 1.2 đã chỉ cách kiểm tra bằng cách in `rootdir` trong dòng đầu output).

---

### 2. Tên file/tên hàm không theo quy ước — pytest báo xanh mà không chạy gì

```python
# tests/test_lich.py
def kiem_tra_khong_phai_test():
    assert False


def test_hop_le():
    assert True


def kiem_tra_mot_loi_nua():
    assert False
```

**Triệu chứng:**

```text
collected 1 item

tests\test_lich.py .                                                     [100%]
```

**Vì sao sai:** pytest chỉ thu thập hàm bắt đầu bằng `test_`. Hai hàm `assert False` ở trên **không bao giờ chạy** — bạn có hai test luôn fail mà suite luôn xanh, dấu chấm duy nhất đến từ `test_hop_le`.

**Cách nghĩ để tự sửa:** nhìn `collected N items` mỗi lần chạy, và so với số test bạn vừa viết. Lệch số = vấn đề đặt tên (mục này) hoặc trùng tên (mục 4) hoặc class bị bỏ qua (mục 3). Đừng tin dòng "0 failed" nếu chưa xem `collected`.

---

### 3. Class test có `__init__`

```python
class TestLichUong:
    def __init__(self):
        self.moc = 1

    def test_sat_nguong(self):
        assert self.moc == 1
```

**Triệu chứng:**

```text
collected 0 items
PytestCollectionWarning: cannot collect test class 'TestLichUong' because it has a __init__ constructor
```

Nếu trong file **còn** một hàm `test_*` khác, bạn sẽ thấy `1 passed, 1 warning` (đo được) — và đó là dạng đánh lừa: một test chạy, test trong class thì không.

**Vì sao sai:** pytest tự tạo object của class test theo cách riêng (nó cần dựng fixture trước khi thân test chạy), nên class nào tự giành quyền khởi tạo sẽ bị **bỏ qua nguyên class** — chỉ để lại một warning. `test_sat_nguong` không tồn tại với pytest. Bài 12 (Track 01) đã dạy `__init__` chạy khi tạo object; ở đây bạn không phải người tạo object đó.

**Cách nghĩ để tự sửa:** nếu phải dùng class, bỏ `__init__`, và dùng fixture (hoặc `setup_method` nếu tài liệu pytest báo cho bạn tên đúng). Nhưng với quy mô bài này: **một hàm một test** đơn giản và không có gì để quên.

---

### 4. Hai hàm trùng tên trong cùng file

```python
def test_ma():
    assert ma_hop_le("TD-123") is True


def test_ma():
    assert ma_hop_le("TD-999999") is True
```

**Triệu chứng:** chạy `python -m pytest tests/test_trung.py` (khối dưới giữ nguyên, chỉ bỏ phần header `test session starts` của máy đo):

```bash
python -m pytest tests/test_trung.py
```

```text
collected 1 item

tests\test_trung.py F                                                    [100%]

================================== FAILURES ===================================
___________________________________ test_ma ___________________________________

    def test_ma():
>       assert ma_hop_le("TD-999999") is True
E       AssertionError: assert False is True
E        +  where False = ma_hop_le('TD-999999')

tests\test_trung.py:9: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_trung.py::test_ma - AssertionError: assert False is True
============================== 1 failed in 0.45s ==============================
```

**Đọc cho đúng output:** không có lỗi thu thập, không có warning — pytest báo `collected 1 item`, và test duy nhất đó là **bản thứ hai**. Vì bản thứ hai chính là bản sai, lần chạy này kết thúc bằng `1 failed`. Cái bẫy nằm ở chỗ bạn sẽ ngồi sửa đúng test đang fail, trong khi mất mát thật là test **đã biến mất**: `TD-123` hợp lệ thì không còn ai kiểm nữa. Và nếu bản thứ hai tình cờ **pass**, bạn nhận được một dòng xanh cùng lỗ hổng không dấu vết — đó là lý do triệu chứng không cố định màu.

**Vì sao sai:** file test là module Python bình thường. `def test_ma()` lần hai **gán lại** tên đó trong namespace module, bản thứ nhất biến mất trước khi pytest kịp thu thập. Cùng họ "trùng key thì bản sau đè bản trước" của dict (Bài 08 Track 01), chỉ khác là ở đây nạn nhân là tên hàm. Đây là lý do thật sự khiến bạn đặt tên test theo *hành vi*: `test_ma_qua_dai` vs `test_ma_hop_le`.

**Cách nghĩ để tự sửa:** nếu bạn vừa viết một test mới mà số test trong `collected` không tăng, nghi trùng tên đầu tiên. `parametrize` (mục 1.7) là cách gọn hơn để có nhiều ca kiểm tra mà không cần nghĩ tên mới.

---

### 5. So sánh float bằng `==`

```python
def test_tien():
    assert 0.1 + 0.2 == 0.3
```

**Triệu chứng:**

```text
E       assert (0.1 + 0.2) == 0.3
```

pytest in lại **đúng biểu thức** bạn viết (kèm cặp ngoặc quanh hiệu hai số), không in tổng đã tính. Muốn thấy con số thật, tách vế trái ra biến trung gian rồi assert — lúc đó dòng `E` sẽ hiện `0.30000000000000004`.

**Vì sao sai:** đây là số học float (Bài 02 Track 01 đã gặp `float`), không phải lỗi của hàm bạn. Test fail **đúng** về mặt kết quả nhưng **sai** về mặt ý nghĩa: nó đòi một điều không ai thực hiện được.

**Cách nghĩ để tự sửa:** `pytest.approx(0.3)`. Nhưng trước đó hãy hỏi: phép tính tiền của bạn nên dùng float không, hay dùng **số nguyên đơn vị nhỏ nhất** (xu, giây, cent) — Bài 06 đã gặp kiểu "toàn chuỗi/toàn float" và chỗ nào thì phải đổi kiểu.

---

### 6. `pytest.raises` sai lớp, hoặc thiếu lớp

```python
def test_sai_lop():
    with pytest.raises(ValueError):
        1 / 0


def test_khong_raise():
    with pytest.raises(ValueError):
        x = 1 + 1
```

**Triệu chứng:**

```text
FAILED test_sai_lop - ZeroDivisionError: division by zero
FAILED test_khong_raise - Failed: DID NOT RAISE <class 'ValueError'>
```

**Vì sao sai:** hai hỏng khác nhau. Cái đầu: lỗi **thoát ra ngoài** `pytest.raises` vì lớp không khớp (ValueError không bắt ZeroDivisionError — Bài 03 §1.2), nên pytest báo test fail bằng chính lỗi đó, không phải bằng "sai lớp" — dễ đọc nhầm thành "hàm hỏng". Cái sau: thân `with` không raise gì, và pytest nói rõ `DID NOT RAISE`.

**Cách nghĩ để tự sửa:** đọc tên lớp trong thông báo: nếu thấy `ZeroDivisionError: division by zero` thì câu hỏi là "**code đang raise lớp nào**", không phải "test sai chỗ nào". Dùng `match=` khi cần kiểm cả thông báo, và bắt lớp **cha** khi bạn thật sự chấp nhận mọi lớp con (Bài 03 §1.2–1.3: cây thừa kế và thứ tự `except` áp dụng y hệt ở đây).

---

### 7. Gọi fixture như gọi hàm thường

```python
import pytest


@pytest.fixture
def moc():
    return [1]


def test_dung_truc_tiep():
    assert moc() == [1]
```

**Triệu chứng:**

```text
Failed: Fixture "moc" called directly. Fixtures are not meant to be called directly,
but are created automatically when test functions request them as parameters.
```

**Vì sao sai:** decorator `@pytest.fixture` biến `moc` thành một **đối tượng đăng ký** (Bài 08 §1.6: `@` là phép gán lại), không còn là hàm của bạn nữa. Giá trị thật phải được pytest đổ vào qua **tham số** của hàm test.

**Cách nghĩ để tự sửa:** cần dữ liệu của fixture → khai báo tham số: `def test_x(moc):`. Cần dùng chung cho ba file → đặt fixture trong `conftest.py` (mục 1.8). Cần một helper thuần túy (không phải fixture) → đặt nó trong file `helpers.py` và import bình thường.

---

### 8. Test đọc/ghi một đường dẫn cố định

```python
def test_ghi_file_dinh():
    open("kq.txt", "w", encoding="utf-8").write("mot")


def test_doc_file_dinh():
    assert open("kq.txt", encoding="utf-8").read() == "mot"
```

**Triệu chứng:** chạy cả file thì **pass**; chạy riêng test thứ hai:

```text
    def test_doc_file_dinh():
>       assert open("kq.txt", encoding="utf-8").read() == "mot"
E       FileNotFoundError: [Errno 2] No such file or directory: 'kq.txt'
```

**Vì sao sai:** test thứ hai không tự dựng dữ liệu của mình — nó ăn đồ của test thứ nhất, cộng thêm một file rác trong thư mục dự án. Suite của bạn vì thế chỉ xanh theo **thứ tự** và theo **trạng thái đĩa còn sót từ lần trước** ( Bài 05 §1.2: module chỉ nạp một lần, và ở mức cao hơn, trạng thái file cũng vậy).

**Cách nghĩ để tự sửa:** `tmp_path` cho mỗi test một thư mục riêng (mục 1.8), hoặc fixture trả về **một bản dữ liệu mới** (`return dict(MAU)` chứ không `return MAU`). Thước đo: test của bạn có chạy được một mình bằng `python -m pytest tests/test_x.py::test_y` không?

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
