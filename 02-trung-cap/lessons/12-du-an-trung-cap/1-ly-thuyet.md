# Bài 12 — Kiến thức cơ bản

> Track: Trung cấp (Intermediate) · Bài 12

## 📖 1. Kiến thức cơ bản

### 1.1. Đặc tả trước khi code

Dự án của bài này, gọn trong một đoạn (đọc hết rồi mới viết code — đây là bài duy nhất trong giáo trình mà bước đầu tiên là **đọc**):

> Tổ kỹ thuật quản lý **lệnh bảo trì thiết bị**. Mỗi phiếu có: mã, thiết bị, kỹ thuật viên, ngày tới hạn, ghi chú, trạng thái (`mo` / `dang_lam` / `xong`). Người dùng chạy lệnh trong terminal: thêm phiếu, liệt kê, sắp theo hạn (kèm cảnh báo quá hạn), thống kê theo người và theo trạng thái, tìm theo mẫu trong ghi chú, đánh dấu xong. Dữ liệu nằm trong **một file JSON**, giữa các lần chạy.

Sáu lệnh, một file, không mạng, không database. Đủ để chạm mọi thứ khó: đặt tên, tách tầng, lỗi nhập, exit code, test.

### 1.2. Ba tầng, và luật của từng tầng

| Tầng | File ở đây | Được dùng | **Không** được dùng |
|---|---|---|---|
| **Nhân** (nghiệp vụ) | `bao_tri/nhan.py` | tham số, return, `datetime`, dict/list, `re` | `open()`, `print()`, `input()`, `date.today()`, `sys`/`os` |
| **Lưu trữ** | `bao_tri/luu.py` | `open()`, `json`, bắt `FileNotFoundError` | logic nghiệp vụ, in ấn |
| **Lệnh (CLI)** | `bao_tri/lenh.py` | `argparse`, gọi nhân + lưu, dựng chuỗi kết quả | tự tính toán nghiệp vụ riêng |

Vì sao khắc khổ ở tầng nhân? Vì đó là tầng **duy nhất test được miễn phí**: hàm thuần, vào gì ra nấy, không phụ thuộc đĩa hay đồng hồ. Bài 11 đã trả giá cho bài học này (Khó 2: "hàm nhìn đồng hồ"), và ở đây ta dựng ngay từ đầu để không phải trả.

Còn lưu trữ tách khỏi nhân vì một lý do khác: đọc/ghi là thứ hay hỏng nhất (file mất, JSON sai, thiếu quyền), và ta muốn đổi định dạng file mà không đụng nghiệp vụ.

### 1.3. `argparse` và subcommand — mảnh mới duy nhất của bài này

```python
import argparse

truyen = argparse.ArgumentParser(prog="bao_tri", description="Theo dõi lệnh bảo trì")
truyen.add_argument("--tap-tin", default="bao_tri_du_lieu.json")
con = truyen.add_subparsers(dest="lenh", required=True)

them = con.add_parser("them", help="thêm một phiếu")
them.add_argument("thiet_bi")
them.add_argument("--ky", required=True)
them.add_argument("--so-ngay", type=int, default=7)
```

Bốn điều phải nhớ (tất cả đo được bằng `python -m bao_tri …`):

- **Tên dài thành thuộc tính có gạch dưới.** `--so-ngay` → `args.so_ngay`, `--tap-tin` → `args.tap_tin`. Trong `vars(args)` không có key nào chứa `-`.
- **Tùy chọn đứng ở parser nào thì thuộc parser đó.** `--tap-tin` khai báo trên parser **cha** nên phải đứng **trước** tên lệnh:

```bash
python -m bao_tri --tap-tin p.json them A --ky An     # được
python -m bao_tri them A --ky An --tap-tin p.json     # không được
```

```text
bao_tri: error: unrecognized arguments: --tap-tin p.json
```
- **`type=` là chỗ đổi kiểu**, và nó chạy *trước* code của bạn: `--so-ngay abc` bị argparse chặn với `error: argument --so-ngay: invalid int value: 'abc'`.
- **`choices=`** giới hạn giá trị (dùng cho `--trang-thai`), và `required=True` trên subparser cha bắt người dùng phải gõ một lệnh:
  ```text
  bao_tri: error: the following arguments are required: lenh
  ```

`dest="lenh"` cho ta `args.lenh` — chính là tên lệnh để rẻ nhánh. Trong bài này nhân được dispatch bằng chuỗi `if/elif` cho dễ đọc; dự án lớn hơn thường dùng dict `{tên: hàm}` — dispatch bằng dữ liệu, và đó là cách Bài 08 §1.10 nhắc bạn tự hỏi: mối quan tâm này có **lặp lại ở nhiều hàm** không, hay chỉ là một cái `if`?

### 1.4. Exit code là API của CLI

| Mã | Nghĩa trong `bao_tri` | Ai đặt ra |
|---|---|---|
| `0` | lệnh chạy đúng ý, kể cả khi kết quả là "(trống)" | code của bạn |
| `1` | **nghiệp vụ** không cho phép: mã không tồn tại, ngày sai định dạng, mẫu regex sai | code của bạn |
| `2` | **dùng sai lệnh**: thiếu `--ky`, lệnh không có thật, `--so-ngay abc` | argparse tự thoát |

Phân biệt 1 và 2 quan trọng hơn vẻ ngoài: script gọi `bao_tri` có thể im lặng bỏ qua lỗi người-dùng-gõ-sai, nhưng phải ầm ĩ khi dữ liệu bị từ chối. `2` cũng là hiệu "hãy in hướng dẫn sử dụng", còn `1` là "đọc thông báo trên stdout".

Không cần `import sys` để đặt mã thoát — dùng thứ đã học ở Bài 03:

```python
def main(tu_dai=None):
    ma, van_ban = thuc_thi(tu_dai)
    if van_ban:
        print(van_ban)
    if ma:
        raise SystemExit(ma)
```

`SystemExit` là lớp đặc biệt: nó không phải `Exception` mà là con trực tiếp của `BaseException`, nên `except Exception` (Bài 03 §1.7) **không** nuốt nó. Đây chính xác là lý do Python thiết kế như vậy — nếu không, mọi `except Exception:` trong thế giới sẽ chặn chương trình thoát.

### 1.5. `thuc_thi()` — hàm làm cho dự án test được

Điểm thiết kế quan trọng nhất của cả bài: tầng lệnh có **hai** cửa vào.

```python
def thuc_thi(tu_dai):
    """Chạy một lệnh. Trả (exit_code, văn_bản) — không tự in, nên test được."""
    args = tao_truyen_dan().parse_args(tu_dai)
    ...
    return 0, f"Đã thêm {phieu['ma']}, hạn {phieu['han']}"
```

`main()` thì in và thoát; `thuc_thi()` thì **trả về**. Nhờ vậy test gọi `thuc_thi(["--tap-tin", ..., "them", ...])` và assert trên tuple — không cần `subprocess`, không cần mock (mục 1.8). `parse_args(tu_dai)` chấp nhận một **list** chính là mảnh ghép cho việc này: cùng một parser, hai cách gọi.

`--hom-nay` cũng vì lý do đó mà tồn tại. Nếu nhân gọi `date.today()`, ngày hôm nay **trong test** sẽ đổi theo lịch của máy; test hôm nay xanh, tháng sau đỏ, và không ai giải thích được. Truyền ngày xuống biến "hôm nay" thành dữ liệu, và dữ liệu thì assert được.

### 1.6. Lưu trữ: file chưa tồn tại là trường hợp bình thường

```python
import json


def doc(duong_dan):
    try:
        with open(duong_dan, encoding="utf-8") as f:
            du_lieu = json.load(f)
    except FileNotFoundError:
        return []
    if not isinstance(du_lieu, list):
        raise ValueError(f"{duong_dan}: mong list, nhận {type(du_lieu).__name__}")
    return du_lieu
```

Ba quyết định, mỗi cái một lý do:
- **`FileNotFoundError` → `[]`**: lần chạy đầu tiên của mọi CLI đều ở trạng thái này; coi nó là lỗi thì người dùng phải `touch` file trước khi dùng.
- **`json.JSONDecodeError` (con của `ValueError`, Bài 06 §1.5) thì *không* bắt ở đây**: file hỏng là thứ người dùng phải biết, không phải thứ ta giả định "thôi coi như trống" — đó chính là lỗi "trả giá trị an toàn giống hệt dữ liệu hợp lệ" (Bài 06 §3-loi 8 và Bài 03 §1.7).
- **`encoding="utf-8"` khi đọc và khi ghi** (Bài 06 §3-loi 1–2), và ghi `indent=2` cho người dùng `cat`/`git diff` được.

### 1.7. Trình bày: căn cột và tiếng Việt

```python
def in_phieu(p):
    return f"{p['ma']}  {p['thiet_bi']:<12} han {p['han']}  {p['ky']:<8} {p['trang_thai']}"
```

`:<12` nghĩa là "trái, rộng 12" — và **12** đếm theo **ký tự**, không theo bề rộng in ra. Đo trên 3.11.9: `len("Hà Nội")` = 6 (NFC), nên cột căn đúng. Nhưng nếu dữ liệu vào ở dạng NFD thì `"Hà"` là **3** ký tự (Bài 10 §1.11) — cùng một chữ, hai bề rộng, và bảng của bạn lệch mà không lỗi. Bài 12 có lệnh `tim` nhận mẫu regex, nên chuẩn hóa NFC một lần ở cửa đọc là cách rẻ nhất để giữ cả cột lẫn kết quả tìm.

Hai chỗ khác của f-string hay bị nhầm: `{x:>8}` căn phải, `{x:<8}` căn trái, và với số thì `{x:8.2f}` (rộng 8, hai chữ số thập phân) — cùng một cú pháp `:` bạn đã dùng ở Bài 06 để in tiền.

### 1.8. Test hai tầng mà không cần thư viện mới

Hai đoạn dưới đây là **mảnh trích** từ hai file test của dự án — bản **đầy đủ, chạy được** của `tests/test_nhan.py` (bảy test) và `tests/test_lenh.py` (năm test) nằm trong `2-vi-du-tong-hop.md`. Mỗi mảnh ở đây đã cắt bỏ phần `import` đầu file, nên dán riêng lẻ sẽ `NameError` ngay: mảnh một cần `from datetime import date`, mảnh hai cần `import pytest` và `from bao_tri.lenh import thuc_thi`. Chạy suite thì dùng `python -m pytest` từ thư mục cha, không dùng `python tests/…`:

```python
from bao_tri import nhan


def test_them_khong_sua_danh_sach_cu():
    cu = []
    moi, phieu = nhan.them(cu, "Máy hàn A", "An", 5, date(2026, 10, 1), "thay cầu chì")
    assert cu == []
    assert phieu["han"] == "2026-10-06"
```

và

```python
def test_thieu_ky_bi_argparse_chan(tmp_path):
    with pytest.raises(SystemExit) as ba:
        thuc_thi(["--tap-tin", str(tmp_path / "x.json"), "them", "May A"])
    assert ba.value.code == 2
```

Bốn kiểu test phủ được cả dự án:

| Kiểu | Ví dụ |
|---|---|
| Nhân, thuần | `them` không sửa list cũ; `con_lai` âm khi trễ; `sap_xep_theo_han` hòa hạn thì theo mã |
| CLI trả text | `them` → `(0, "Đã thêm BT-001, hạn 2026-10-08")`; `liet-ke` → có `BT-001` |
| CLI exit code | mã lạ → `1`; ngày sai → `1`; thiếu `--ky` → `SystemExit(2)` (bắt bằng `pytest.raises(SystemExit)`, đọc `.value.code`) |
| Đồn xa (round-trip) | thêm rồi liệt-kê trên cùng `tmp_path`; `lam-xong` rồi `liet-ke --trang-thai xong` |

`tmp_path` (Bài 11 §1.8) ở đây không phải tùy chọn: nếu test dùng `bao_tri_du_lieu.json` mặc định, ba test sẽ ghi đè nhau và suite sẽ xanh/red theo thứ tự.

### 1.9. `python -m bao_tri`, và `__main__.py`

Ba cách gọi, ba số phận (Bài 05 §1.9 đã giải thích cơ chế `sys.path`):

```bash
python -m bao_tri --tap-tin p.json liet-ke     # được: package, chạy từ thư mục cha
python bao_tri/__main__.py --tap-tin p.json liet-ke   # hỏng: không tìm thấy package
python -m pytest                               # suite, cũng từ thư mục cha
```

Hai dòng đầu khác nhau ở **`sys.path[0]`**, không phải ở kiểu import: `from bao_tri.lenh import main` là import **tuyệt đối** và viết đúng cách Bài 05 đã dạy. Chạy theo **file**, Python đặt `sys.path[0]` bằng thư mục chứa file — tức `.../bao_tri/` — nên từ trong đó không thể tìm thấy package `bao_tri`. Đo trên chính dự án này:

```text
Traceback (most recent call last):
  File "...\bao_tri\__main__.py", line 1, in <module>
    from bao_tri.lenh import main
ModuleNotFoundError: No module named 'bao_tri'
```

Chạy bằng `-m`, `sys.path[0]` là **thư mục hiện hành** (thư mục cha của `bao_tri/`), nên cùng một dòng import đó tìm thấy package. Đây đúng là chuyện Bài 05 §1.9 và Lỗi thường gặp số 2 của bài đó đã đo với `cua_hang/chay.py`.

Để `python -m bao_tri` chạy, cần đúng một file:

```python
# bao_tri/__main__.py
from bao_tri.lenh import main

main()
```

Còn `if __name__ == "__main__":` bên trong module khác (Bài 05 §1.5) vẫn giữ vai trò cũ: `bao_tri/lenh.py` **không** tự chạy khi được import — đó là lý do test import `thuc_thi` mà không thấy gì in ra màn hình.

### 1.10. Vòng lặp dựng dự án, theo thứ tự đã kiểm chứng

1. **Nhân trước, có test trước.** `them`, `con_lai`, `sap_xep_theo_han`, `lam_xong` — mỗi hàm một vài test, chạy `python -m pytest` xanh đã.
2. **Lưu trữ + một lệnh duy nhất** (`them`) chạy trọn vòng: CLI → file → đọc lại. Test round-trip với `tmp_path`.
3. **Các lệnh đọc** (`liet-ke`, `sap-han`, `thong-ke`) — thêm chủ yếu ở tầng trình bày.
4. **Lệnh hay hỏng** (`tim`, `lam-xong`): ở đây mới cần xử lý đầu vào xấu, và cần exit code.
5. **Refactor**: `thuc_thi` dài ra → tách `in_phieu`, tách hàm dựng parser, đổi `if/elif` thành dispatch. Suite **không đổi kết quả** trong suốt bước này — đó là toàn bộ lợi ích bạn trả công ở bước 1.

Thứ tự này không phải nghi lễ: nó đảm bảo tại mọi thời điểm bạn đều có một chương trình chạy được và một suite xanh. Làm ngược (viết hết CLI rồi mới test) dẫn tới đúng cái bẫy Bài 11 mục 1.11 đã nêu tên: khi code đã tồn tại, bạn dễ quay sang test **dòng code** ("nó có chạy không") thay vì test **hành vi nhìn thấy được** ("nó có phải thế không").

### 1.11. "Xong" nghĩa là gì (danh sách kiểm tra)

- [ ] Chạy `python -m bao_tri --help` và `python -m bao_tri them --help` ra hướng dẫn người khác đọc được.
- [ ] Mỗi lệnh có ít nhất một test; mỗi lệnh lỗi có một test **exit code**.
- [ ] `python -m pytest` xanh; và chạy **từng test một** (`::` đích danh) cũng xanh (không phụ thuộc thứ tự — Bài 11 §1.9).
- [ ] Chạy hai lần lệnh `them` liên tiếp không tạo trùng mã; chạy `lam-xong` trên mã lạ không làm hỏng file.
- [ ] File dữ liệu đọc được bằng mắt (indent, UTF-8), và nếu file bị hỏng thì thông báo chỉ ra **đường dẫn**, không chỉ "lỗi".
- [ ] Nhân không có `print`/`open`/`today()` (kiểm bằng cách grep file nhân).
- [ ] Output dài (bảng, cảnh báo) in đúng khi **redirect ra file** — xem §3-loi 8, đặc biệt trên Windows.

### 1.12. Bài này cố ý không có

Để Track 02 khép lại trong phạm vi đã học:

- **API client thật** (`requests`, HTTP, retry): nằm ở Track 03; lộ trình ghi "CLI **hoặc** API client", và CLI được chọn vì nó tái hiện được trong test mà không cần mạng.
- **Mock/monkeypatch, fixture scope rộng, plugin pytest**: thuộc phần testing nâng cao (Track 03).
- **Đóng gói để `pip install`** (`pyproject.toml`, entry point): thuộc packaging (Track 03).
- **Database, logging, config nhiều môi trường**: cùng thuộc Track 03.
- **`sys`/`os`**: bài này chỉ dùng `raise SystemExit` và `argparse`, nên bạn không cần `sys`. Khi nào thật sự cần (`sys.argv`, `sys.stdout.reconfigure`), hãy học nó một cách có chủ đích, không phải nhân tiện.
