# Bài 12 — Lỗi thường gặp

> Track: Trung cấp (Intermediate) · Bài 12

## ⚠️ Lỗi thường gặp

Tám mục dưới đây đo trên dự án `bao_tri` ở `2-vi-du-tong-hop.md` (Python 3.11.9, pytest 8.2.2, Windows). **Quy ước đọc:** các đoạn đánh dấu `# ❌ Cố ý sai` là **mảnh trích** từ file trong dự án (chạy được khi đứng cạnh package `bao_tri`), không phải script độc lập; mỗi khối `text` là output **đo thật**, kèm theo lệnh tạo ra nó. Năm mục đầu là lỗi **thiết kế tầng** — chúng không phá output hôm nay, chúng phá khả năng sửa dự án ngày mai.

---

### 1. Đặt tùy chọn của parser cha **sau** tên lệnh

```bash
# đúng:  python -m bao_tri --tap-tin p.json them "May A" --ky An
# sai:
python -m bao_tri them "May A" --ky An --tap-tin p.json
```

**Triệu chứng:**

```text
bao_tri: error: unrecognized arguments: --tap-tin p.json
```

Exit code **2**.

**Vì sao sai:** `--tap-tin` được khai báo trên parser **cha**, nên nó chỉ hợp lệ **trước** subcommand. Subparser `them` không biết gì về tùy chọn của cha. Đây là hành vi thiết kế của `argparse`, không phải lỗi đánh máy của bạn — nhưng nó sẽ thành lỗi mỗi khi bạn hoặc người dùng quen đặt tham số ở cuối.

**Cách nghĩ để tự sửa:** muốn tùy chọn dùng được **sau** lệnh thì khai báo nó trên **từng subparser** (hoặc tạo một parser "cha" rồi cho mỗi subparser `parents=[parser_chung]`). Muốn giữ một nơi khai báo duy nhất thì chấp nhận luật "tùy chọn chung đứng trước" và viết rõ trong `--help` + README.

---

### 2. Hàm thống kê **in** thay vì **trả về**

```python
# ❌ Cố ý sai: tiện in ngay trong hàm nhân
def thong_ke_in(danh_sach):
    dem = {}
    for p in danh_sach:
        dem[p["ky"]] = dem.get(p["ky"], 0) + 1
    print(dem)


kq = thong_ke_in([{"ky": "An"}])
print("giá trị trả về:", repr(kq))
```

**Triệu chứng:**

```text
{'An': 1}
giá trị trả về: None
```

Và test viết theo thói quen tốt sẽ fail kiểu:

```text
E   AssertionError: assert None == {'An': 1}
E    +  where None = <function thong_ke_in at 0x…>([{'ky': 'An'}])
```

**Vì sao sai:** hàm vừa in vừa không trả gì, nên caller không còn gì để kiểm tra. Tệ hơn: khi CLI cần gửi kết quả vào file/log/mail, bạn phải sửa **cả nhân lẫn test** — vì nhân đã tự quyết định "sản phẩm là chữ trên màn hình".

**Cách nghĩ để tự sửa:** nhân `return`, CLI `print`. Một hàm chỉ làm một trong hai việc. Nếu hiện tại hàm vừa tính vừa in, tách phần in thành hàm trình bày (`in_phieu`) và để nhân trả dữ liệu thô; sau đó thêm test — test này phải fail trước khi tách, và pass sau khi tách.

---

### 3. Quên `luu.ghi()` — lệnh báo thành công rồi mất tích

```python
# ❌ Cố ý sai: thêm vào danh sách trong bộ nhớ, quên ghi file
def them_trong_lenh(args, danh_sach, hom, nhan):
    if args.lenh == "them":
        danh_sach, phieu = nhan.them(danh_sach, args.thiet_bi, args.ky, args.so_ngay, hom, args.ghi_chu)
        return 0, f"Đã thêm {phieu['ma']}, hạn {phieu['han']}"   # <- thiếu luu.ghi(...)
```

**Triệu chứng:**

```bash
python -m bao_tri --tap-tin p.json --hom-nay 2026-10-01 them "May A" --ky An
python -m bao_tri --tap-tin p.json --hom-nay 2026-10-01 liet-ke
```

```text
Đã thêm BT-001, hạn 2026-10-08
(trống)
```

**Vì sao sai:** `luu.doc()` đọc từ đĩa mỗi lần chạy — mỗi lệnh là một **quá trình mới**, không có bộ nhớ chung. Lời "Đã thêm" chỉ đúng trong ram của quá trình vừa thoát. Không có bài nào ở Track 02 dạy chỗ này trước đó — nó là tính chất của **tiến trình**, không phải của một kiểu dữ liệu nào: list nào cũng chết cùng chương trình đã tạo ra nó. Ở CLI ranh giới còn rõ hơn hẳn, vì giữa hai lệnh là hai lần khởi động Python.

**Cách nghĩ để tự sửa:** mỗi nhánh **làm thay đổi** dữ liệu phải kết thúc bằng một lần ghi, và mỗi nhánh như vậy phải có một test round-trip (`them` rồi `liet-ke` trên cùng `tmp_path`) — test đó fail ngay nếu bạn quên `ghi`.

---

### 4. Sinh mã bằng `len(danh_sach) + 1`

```python
# ❌ Cố ý sai: mã mới = số phần tử + 1
from datetime import date
from bao_tri import nhan

ds = []
ds, a = nhan.them(ds, "A", "An", 1, date(2026, 10, 1))
ds, b = nhan.them(ds, "B", "Binh", 1, date(2026, 10, 1))
sau_khi_xoa_mot_phieu = ds[1:]
ds2, c = nhan.them(sau_khi_xoa_mot_phieu, "C", "Chi", 1, date(2026, 10, 1))
print([x["ma"] for x in ds2])
```

**Triệu chứng:** danh sách mã in ra là `['BT-002', 'BT-002']` — hai phiếu khác thiết bị, cùng một mã.

**Vì sao sai:** độ dài list **không** phải số định danh đã cấp. Xóa một phiếu (hoặc lọc, hoặc hợp nhất hai file — Bài 06 đã gặp chuyện "hai nguồn, cùng key") là mã mới nhảy lùi về trùng một phiếu còn sống. Trùng mã thì `lam_xong` trả `False, ...` cho mọi phiếu có mã đó: lệnh "đánh dấu xong" im lặng không làm gì cả.

**Cách nghĩ để tự sửa:** sinh mã từ **max đã cấp**, không từ số lượng: `ma_moi = max(int(p['ma'][3:]) for p in ds) + 1` (kèm nhánh cho list rỗng), hoặc lưu bộ đếm trong file. Và thêm một test: "thêm – xóa – thêm" không được tạo trùng mã; test đó là thứ giữ lỗi này không quay lại.

---

### 5. `date.today()` nằm trong nhân

Mảnh dưới đây **giữ đúng chữ ký** mà `lenh.py` gọi — `nhan.qua_han(danh_sach, hom)` — nhưng bỏ rơi tham số:

```python
# ❌ Cố ý sai: nhân tự nhìn đồng hồ (đây là toàn bộ nội dung hàm trong nhan.py)
def qua_han(danh_sach, hom_nay):
    hom_may = date.today()                     # hom_nay được truyền vào rồi quên luôn
    return [p for p in danh_sach if con_lai(p, hom_may) < 0 and p["trang_thai"] != "xong"]
```

Dựng một file dữ liệu riêng cho phép thử (ba phiếu, hai hạn nằm **trong tương lai** so với đồng hồ máy bạn):

```json
[
  {"ma": "BT-001", "thiet_bi": "Máy hàn", "ky": "An", "han": "2029-06-01", "ghi_chu": "đo áp", "trang_thai": "mo"},
  {"ma": "BT-002", "thiet_bi": "Bơm nước", "ky": "Binh", "han": "2030-01-01", "ghi_chu": "", "trang_thai": "mo"},
  {"ma": "BT-003", "thiet_bi": "Nồi hơi", "ky": "Chi", "han": "2030-03-01", "ghi_chu": "", "trang_thai": "xong"}
]
```

**Triệu chứng:** cùng **một file dữ liệu**, chạy `sap-han` với hai mốc mà câu trả lời *lẽ ra* phải khác nhau:

```bash
python -m bao_tri --tap-tin treo.json --hom-nay 2029-01-01 sap-han
python -m bao_tri --tap-tin treo.json --hom-nay 2030-06-01 sap-han
```

```text
BT-001  Máy hàn      han 2029-06-01  An       mo
BT-002  Bơm nước     han 2030-01-01  Binh     mo
BT-003  Nồi hơi      han 2030-03-01  Chi      xong
— 0 phiếu QUÁ HẠN tính đến 2029-01-01
BT-001  Máy hàn      han 2029-06-01  An       mo
BT-002  Bơm nước     han 2030-01-01  Binh     mo
BT-003  Nồi hơi      han 2030-03-01  Chi      xong
— 0 phiếu QUÁ HẠN tính đến 2030-06-01
```

Bảng phiếu giống hệt nhau, và dòng cuối **vẫn 0** dù đã đổi mốc — đây chính là hình dạng của lỗi. Chữ ngày in ra *có* đổi, vì nó lấy từ `hom`, tức từ tham số; chỉ **phân loại** là không đổi, vì nó lấy từ `today()`. Chạy cùng hai lệnh trên với bản nhân trong `2-vi-du-tong-hop.md` thì số liệu thật nhảy ngay: `— 0 phiếu QUÁ HẠN tính đến 2029-01-01` rồi `— 2 phiếu QUÁ HẠN tính đến 2030-06-01` (BT-003 không được đếm vì `trang_thai` đã `xong`).

**Vì sao sai:** nếu `today()` nằm trong nhân, test của bạn kiểm luôn cả lịch của máy. Test viết hôm nay xanh, sang năm sau đỏ — không ai sửa gì. Tệ hơn, bạn **không thể** test biên "đúng ngày hạn", vì không gọi được hàm vào đúng khoảnh khắc đó; và như transcript trên, triệu chứng không phải một exception mà là **một con số miễn nhiễm với tham số**.

**Cách nghĩ để tự sửa:** đồng hồ là **tham số**, không phải sự thật mặc định (`--hom-nay` ở tầng lệnh, `hom_nay` ở tầng nhân). Bài 11 §Khó 2 đã để bạn tự chạm chuyện này; ở đây nó thành luật kiến trúc: nhân không được đọc thứ gì nằm ngoài tham số. Việc của bạn khi đối chiếu không phải là in thêm gì đó, mà là trả lời được: cho **một** dữ liệu, đổi `--hom-nay` thì đầu ra **buộc** phải đổi ở dòng nào? Nếu không dòng nào đổi, ai đó đang đọc đồng hồ trong nhân.

---

### 6. `except BaseException:` (hoặc `except:`) nuốt mất exit code

```python
# ❌ Cố ý sai: bọc main cho "an toàn"
try:
    main(["--tap-tin", "kc.json", "lam-xong", "BT-999"])
except BaseException:
    pass
print("SAU_TRU")
```

**Triệu chứng:** lệnh in thông báo lỗi nghiệp vụ, rồi `SAU_TRU`, và exit code là **0**.

```text
exit = 0   |  không có phiếu duy nhất nào mang mã 'BT-999' / SAU_TRU
```

Trong khi chạy đúng (`python -m bao_tri …`) thì exit code **1**.

**Vì sao sai:** `main` báo lỗi bằng `raise SystemExit(ma)`, và `SystemExit` **không** phải `Exception` — cây của nó là `SystemExit → BaseException` (đo được). Nên `except Exception` vô hại với nó (vẫn exit 1), còn `except BaseException`/`except:` thì bắt và xóa mất mã thoát. Script gọi `bao_tri` vì thế "thành công" dù dữ liệu bị từ chối — chính là lỗi "log rồi quên ném tiếp" của Bài 03, nhưng ở tầng exit code.

**Cách nghĩ để tự sửa:** ở cửa CLI, bắt **từng lớp cụ thể** (`except ValueError`, `except re.error`…) và để `SystemExit` đi thẳng. Nếu cần một chỗ duy nhất để dọn dẹp, dùng `finally`, đừng dùng `except BaseException`.

---

### 7. Test dùng file dữ liệu mặc định của dự án

```python
# ❌ Cố ý sai: tests/test_xau.py
def _them(ten, ky):
    return thuc_thi(["--hom-nay", "2026-10-01", "them", ten, "--ky", ky])   # --tap-tin mặc định!


def test_them_mot():
    ma, van = _them("May A", "An")
    assert ma == 0 and van.startswith("Đã thêm BT-001")


def test_them_hai():
    ma, van = _them("May B", "Binh")
    assert ma == 0 and van.startswith("Đã thêm BT-002")
```

**Triệu chứng:**

```bash
python -m pytest tests/test_xau.py -q                 # hai test cùng chạy
python -m pytest "tests/test_xau.py::test_them_hai" -q  # chỉ test thứ hai
```

```text
..                                                                       [100%]
2 passed in 0.18s

FAILED tests/test_xau.py::test_them_hai - AssertionError: assert (0 == 0 and ...)
1 failed in 0.44s
```

**Vì sao sai:** hai test chia nhau `bao_tri_du_lieu.json` thật trong thư mục dự án, nên test thứ hai chỉ đúng **sau khi** test thứ nhất chạy — nó kiểm tra trạng thái đĩa, không kiểm tra hành vi. Kèm hai hệ quả nữa: suite để lại file rác trong repo, và chạy song song là hỏng chắc.

**Cách nghĩ để tự sửa:** mỗi test một `tmp_path` (Bài 11 §1.8), hoặc `--tap-tin` trỏ vào thư mục tạm. Thước đo: chạy **từng** test một bằng cú pháp `::` — cả suite xanh mà một test chạy lẻ đỏ thì test đó chưa độc lập.

---

### 8. Output tiếng Việt hỏng khi bị redirect (Windows)

```bash
# trên Windows, môi trường chưa bật UTF-8:
python -m bao_tri --tap-tin phieu.json --hom-nay 2026-10-10 sap-han > bao_cao.txt
```

**Triệu chứng:** trên màn hình console thì bình thường, nhưng **redirect/pipe** thì:

```text
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "...\bao_tri\__main__.py", line 3, in <module>
    main()
  File "...\bao_tri\lenh.py", line 104, in main
    print(van_ban)
  File "C:\...\Python311\Lib\encodings\cp1252.py", line 19, in encode
UnicodeEncodeError: 'charmap' codec can't encode character '\u01a1' in position 111: character maps to <undefined>
exit = 1
```

(Đường dẫn đã rút gọn và dòng `return codecs.charmap_encode(...)` bên trong `encodings\cp1252.py` đã lược; dòng lỗi cuối và `exit = 1` là nguyên văn.)

Ba chi tiết cần đọc cho đúng, và cả ba đều đo thật:

- `\u01a1` là **`ơ`** — `LATIN SMALL LETTER O WITH HORN` — chữ cái đầu tiên mà cp1252 không mã hóa được, nằm trong `Bơm nước B` ở dòng phiếu thứ ba. Nó **không** phải `Ạ` và không nằm trong chữ `QUÁ HẠN`: `Q`, `U`, `Á` đều thuộc Latin-1 nên cp1252 chịu được.
- Con số `position 111` là vị trí **trong mảng đệm đang được mã hóa**, không phải chỉ số trong toàn bộ output. Cả chuỗi `sap-han` dài 186 ký tự và `ơ` đầu tiên nằm ở chỉ số **109**; hai con số lệch nhau là chuyện bình thường, đừng dùng nó để đếm thủ công.
- `bao_cao.txt` sau lệnh đó **0 byte**: `print` mã hóa cả khối rồi mới ghi, nên một ký tự hỏng là **mất cả báo cáo**, không phải mất một dòng.

(`thong-ke` và `tim` còn hỏng sớm hơn: chúng hỏng vì **chữ mà chính lệnh đó in ra** — `ỹ` trong "Kỹ thuật viên" ở chỉ số 1, `ấ` trong "(không thấy gì)" ở chỉ số 9 — nên thay dữ liệu thành ASCII thuần vẫn hỏng. Ngược lại `liet-ke` với dữ liệu ASCII thuần thì qua được: nó chỉ hỏng khi **dữ liệu** có dấu. Nói cách khác, hỏng hay không phụ thuộc vào chữ mà lệnh in ra, không phụ thuộc tên lệnh.)

**Vì sao sai:** khi stdout là console, Windows dùng API riêng nên tiếng Việt hiện đúng; khi stdout là **file/pipe**, Python 3.11 mã hóa theo encoding mặc định của locale — trên máy đo được là `cp1252`, không có dấu tiếng Việt. Bài 06 (§3-loi 1–2) và Bài 09 (mục 1.4: chiều in của `strftime` đi qua C library và locale của máy) đã hai lần gặp cùng một họ: **mặc định của nền tảng không phải UTF-8**.

**Cách nghĩ để tự sửa:** đo được ba cách, đều cho exit 0:
- khai báo ngay trong CLI: `sys.stdout.reconfigure(encoding="utf-8")` (cần `import sys` — đây là chỗ duy nhất bài này cho phép `sys`, và nó có lý do rõ);
- hoặc chạy với `PYTHONIOENCODING=utf-8`;
- hoặc `PYTHONUTF8=1` (chế độ UTF-8 của Python).

Lựa chọn bền nhất cho **công cụ giao cho người khác chạy** là cách 1, vì nó không đòi người dùng biết biến môi trường. Kiểm chứng bằng cách redirect thật ra file rồi mở file — đừng chỉ nhìn console.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
