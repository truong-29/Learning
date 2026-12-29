# Bài 12 — Kiến thức cơ bản

> Track: Nâng cao (Advanced) · Bài 12
> Dự án trong bài này tên là `tim_cuu`: **lập chỉ mục và tìm kiếm tài liệu trên máy cục bộ**. Mọi lệnh in ra chạy trên CPython 3.11.9 (Windows 10) và giống hệt nhau qua các lần chạy.

## 📖 1. Kiến thức cơ bản

### 1.1. Dự án này là gì, và không là gì

`tim_cuu` đọc **một file JSON** chứa vài tài liệu, dựng **chỉ mục đảo** (term → tài liệu), trả lời truy vấn theo ba chế độ, và ghi được một **báo cáo byte-identical**. Hết. Đó là toàn bộ sản phẩm.

Bốn thứ mà một "dự án tổng hợp" rất dễ tự thêm vào, và cả bốn đều bị bỏ ở đây có lý do:

| Ý hay gặp | Ở đây |
|---|---|
| tìm kiếm nhanh hơn bằng một tiến trình nền chạy cache | **không**: không có tiến trình nào |
| ghi chỉ mục ra SQLite để "chuyên nghiệp" | **không**: một file JSON là hợp đồng input duy nhất |
| `logging` thay cho `print`, config file, plugin registry | **không**: CLI trả về `(ma, van_ban)`, đủ để test |
| tách năm tầng + interface cho ba chế độ | **không**: ba chế độ là ba hàm trong một dict |

Bài 08 đã đặt câu hỏi "thêm một lớp phải trả giá gì"; ở dự án cuối track, câu hỏi đó có giá trị nhất chính lúc code đã chạy đúng.

### 1.2. Hợp đồng input: một file, sáu bản ghi, ba bất biến

`du_lieu.json` — một mảng các object, mỗi object có **đúng** bốn trường `ten`, `tac_gia`, `nam`, `noi_dung`.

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

Ba bất biến của dữ liệu, và ai kiểm chúng:

- **`ten` là duy nhất** — đây là khóa, không phải nhãn để hiển thị. Nó cũng là **định danh không dấu**, nên thứ tự từ điển của nó xác định được.
- **`noi_dung` khác rỗng** — tài liệu không nội dung không có gì để chỉ mục hóa.
- **Thứ tự mảng là thứ tự gốc của nguồn** — dự án không được phép giả định nó đã sắp.

Lưu ý kiểu dữ liệu sau khi `json.load` đã xảy ra trước khi bạn nhìn thấy dữ liệu: tuple hóa thành list, khóa int hóa thành string (Bài 06 Track 02 mục 1.2). Vì `nam` chỉ để hiển thị và không tham gia bất kỳ logic nào, dự án này không đụng hai cái bẫy đó — một ví dụ tốt về "hợp đồng nhỏ thì ít lỗi hơn".

Một tài liệu rỗng mảng **không** phải dữ liệu hỏng: `[]` là "chưa có tài liệu nào", hợp lệ, và `dap-mo` phải in `da nap 0 tai lieu`.

### 1.3. Chuẩn hóa và token: hai hàm đã học, không thêm hàm mới

Toàn bộ "xử lý ngôn ngữ" của dự án là:

```python
import re

def thanh_lieu(van_ban):
    return re.findall(r"\w+", van_ban.lower())

print(thanh_lieu("Kiểm SOÁT"))
print(thanh_lieu("a; b, c."))
print(thanh_lieu("quy-trinh-giao-hang"))
print(thanh_lieu("Năm 2022, lô 3/4"))
print(thanh_lieu(""))
print(thanh_lieu("..."))
```

```text
['kiểm', 'soát']
['a', 'b', 'c']
['quy', 'trinh', 'giao', 'hang']
['năm', '2022', 'lô', '3', '4']
[]
[]
```

Không có gì mới ở hai dòng code đó: `.lower()` **trả chuỗi mới, không đổi bản gốc** (Bài 09 Track 01 mục 1.4), và `re.findall(r"\w+", ...)` đã được dạy ở Bài 10 Track 02 — mục 1.6 cho hình dạng kết quả của `findall`, mục 1.7 cho bộ ký tự `\w` (cột "`\d \w \s`" trong bảng mảnh lõi).

Hai hệ quả phải được viết thành hợp đồng, vì chúng **không phải lỗi**:

- **Dấu cách và dấu gạch nối là ranh giới token.** `"quy-trinh-giao-hang"` thành bốn token. Nên tìm `"quy trinh"` theo `chinh_xac` không khớp với tên file, mà khớp với **nội dung**.
- **Thanh lọc tiếng Việt hoạt động nhờ `\w` bao gồm chữ có dấu** — nhưng Bài 10 Track 02 mục 1.11 đã đo: nếu chuỗi ở dạng **NFD** (dấu tách thành ký tự riêng) thì dấu thanh **không** phải `\w` và sẽ bị tách rời. Hợp đồng của `tim_cuu`: **dữ liệu vào là NFC** (một file do người soạn), nên dự án **không** gọi chuẩn hóa Unicode. Đó là một quyết định thu nhỏ phạm vi, không phải một thiếu sót — thêm `unicodedata` vào đây là thêm một khái niệm để test mà không thêm giá trị nào cho bài học.

Và một câu hỏi mà dự án này **chủ ý không trả lời**: `"áo"` và `"Ao"` có nên là một token không? `.lower()` giải quyết hoa/thường; chính tả dấu thì không. `str.casefold()` mạnh hơn `.lower()` ở một số ngôn ngữ — nhưng nó không thuộc phạm vi bài, và dữ liệu tiếng Việt của dự án không cần tới nó.

### 1.4. Chỉ mục đảo: bất biến và chi phí

```python
import re

def thanh_lieu(van_ban):
    return re.findall(r"\w+", van_ban.lower())

def lap_chi_muc(cac_tai_lieu):
    chi_muc = {}
    for tai_lieu in cac_tai_lieu:
        for vi_tri, tu in enumerate(thanh_lieu(tai_lieu["noi_dung"])):
            chi_muc.setdefault(tu, {}).setdefault(tai_lieu["ten"], []).append(vi_tri)
    return chi_muc

DU_LIEU = [
    {"ten": "a", "noi_dung": "dieu phoi xe kho va lap lich tai"},
    {"ten": "b", "noi_dung": "dieu phoi dong co, dieu phoi nhiet va lich su"},
]
cm = lap_chi_muc(DU_LIEU)
print("vi tri cua 'dieu' trong b:", cm["dieu"]["b"])
print("vi tri cua 'phoi' trong a:", cm["phoi"]["a"])
print("vi tri tang dan va khong trung:",
      all(v == sorted(set(v)) for d in cm.values() for v in d.values()))
print("tong so lan = tong so token:",
      sum(len(v) for d in cm.values() for v in d.values())
      == sum(len(thanh_lieu(x["noi_dung"])) for x in DU_LIEU))
print("so tu:", len(cm), "| so cap (tu, tai lieu):", sum(len(d) for d in cm.values()))
```

```text
vi tri cua 'dieu' trong b: [0, 4]
vi tri cua 'phoi' trong a: [1]
vi tri tang dan va khong trung: True
tong so lan = tong so token: True
so tu: 12 | so cap (tu, tai lieu): 16
```

Cấu trúc là `term → {tên tài liệu → [các vị trí]}`. Ba lý do cho ba tầng đó:

- **vị trí**, vì `chinh_xac` cần biết hai token có **liền kề** không — số lần xuất hiện một mình không trả lời được;
- **dict theo tên tài liệu**, vì phép hợp/giao theo tập tài liệu là phép trên **khóa**, và nó rẻ (`O(1)` trung bình — Bài 01 mục 1.7);
- **list vị trí tăng dần**, vì `enumerate` đi theo thứ tự, và thứ tự đó biến việc kiểm tra lân cận thành `in` trên một list nhỏ.

Bất biến để kiểm bằng test: *"với mỗi cặp (term, tài liệu), danh sách vị trí là **không trùng** và **tăng dần**, và tổng mọi độ dài bằng đúng số token của toàn bộ dữ liệu"*. Dòng 3 và 4 của transcript chính là bất biến đó.

`setdefault(...)` ở đây là `dict.setdefault`, **không phải** `defaultdict` — hai thứ khác nhau và Bài 09 Track 02 mục 1.8 đã cảnh báo tác dụng phụ của `defaultdict[key]` khi "thử" một khóa. Đây là một chỗ bạn **được phép** chọn `defaultdict` (Bài tập Trung bình 1 dùng nó), miễn là kết quả cuối vẫn là dict thường khi mang đi so sánh.

### 1.5. Truy vấn và xếp hạng: thứ tự chuẩn phải viết ra được

Ba truy vấn trên cùng một dữ liệu, ba đáp án khác nhau — đó là lý do `--che-do` tồn tại:

```text
query qua --tu: "dieu phoi"   |   chi_muc: a(2 tai lieu chua 'dieu'), b(...)

va          -> tai lieu chua MOI tu            (giao)
hoac        -> tai lieu chua IT NHAT MOT tu     (hop)
chinh_xac   -> hai tu LIEN KE theo dung thu tu  (cụm)
```

**Từ trùng trong truy vấn là hành vi có định nghĩa, không là vùng tối.** `--tu` đi qua `thanh_lieu` nên `"điều điều"` cho `[điều, điều]` — hai token, **không khử trùng lặp**:

- với `va` và `hoac`, mỗi token đóng góp riêng vào `so_lan`, nên một term viết hai lần làm điểm **nhân đôi**: trên fixture sáu bản ghi, `--tu "điều"` cho `dien-may-ky-thuat: 2`, còn `--tu "điều điều"` cho `dien-may-ky-thuat: 4` (tập tài liệu vẫn là bốn, chỉ số khác đi);
- với `chinh_xac`, lặp lại **là một phần của cụm**: `"điều điều"` đòi hai token `điều` đứng kề nhau, và fixture không có chỗ nào như vậy → `khong co`, mã exit `1`.

Định nghĩa này phải được viết ra ở README của dự án; nếu không, người đọc sẽ đoán "chắc dedupe" và đó là loại hợp đồng mơ hồ mà Bài 11 mục 1.9 đã liệt kê là lỗi.

Kết quả là các dòng `ten`, `so_lan`, `xep_hang`, theo **thứ tự chuẩn**:

```python
def xep_hang(ket):
    """ket: {ten_tai_lieu: so_lan}."""
    return sorted(ket.items(), key=lambda x: (-x[1], x[0]))

mot = {"quy-trinh-giao-hang": 2, "nam-dau-hieu": 2, "dien-may-ky-thuat": 4}
hai = {"nam-dau-hieu": 2, "dien-may-ky-thuat": 4, "quy-trinh-giao-hang": 2}
print("hoa so_lan -> ten tang dan:", xep_hang(mot))
print("dict khac thu tu chen, cung output:", xep_hang(mot) == xep_hang(hai))
hang = xep_hang(mot)
print("hang du danh so tu 1:",
      [(ten, so_lan, i) for i, (ten, so_lan) in enumerate(hang, start=1)])
```

```text
hoa so_lan -> ten tang dan: [('dien-may-ky-thuat', 4), ('nam-dau-hieu', 2), ('quy-trinh-giao-hang', 2)]
dict khac thu tu chen, cung output: True
hang du danh so tu 1: [('dien-may-ky-thuat', 4, 1), ('nam-dau-hieu', 2, 2), ('quy-trinh-giao-hang', 2, 3)]
```

Điểm mấu chốt của Bài 11 ở đây thành một quy tắc thiết kế: **output chỉ xác định nếu key là một thứ tự toàn phần**. `ten` duy nhất (bất biến ở mục 1.2), nên `(-so_lan, ten)` không còn chỗ nào cho "tùy may". Đây chính là bài học `(-diem, ma)` của Bài 03 mục 1.7, giờ được dùng để **thiết kế hợp đồng** chứ không phải để sửa một test hay fail.

Vì `so_lan` phụ thuộc chế độ, dự án nói rõ: `va`/`hoac` đếm **tổng số lần các từ khóa xuất hiện** trong tài liệu; `chinh_xac` đếm **số lần cụm xuất hiện**. Hai định nghĩa này khác nhau trên chính dữ liệu của mục 1.4 (`dieu phoi` một lần ở `a`, `dieu` hai lần ở `b`).

### 1.6. Bốn thành phần, và chiều phụ duy nhất

```text
        +---------------------------+
  (1)   |  nhan   (thuan, khong I/O) |  chi_muc, ket qua truy van, thu tu chuan
        +---------------------------+
             ^                ^
             |                |
   (2)  +----+-----+    +-----+----+
        | luu_tru  |    |   lenh   |
        | JSON+file|    | argparse |
        +----------+    +----------+
             ^                ^
             |                |
        +----+----------------+---+
        | tests (core / CLI / bien)|
        +--------------------------+
```

Bốn ô trên là **bốn trách nhiệm**, không phải bốn thư mục bắt buộc phải tạo. Chiều phụ thuộc là điều duy nhất phải giữ:

- **`nhan`** thuần: nhận dữ liệu trong bộ nhớ, trả dữ liệu trong bộ nhớ. Không `print`, không `open`, không đọc giờ hệ thống. Nhờ vậy test của nó là `assert tra_cuu(cm, "điều phối", "va") == {...}` — không cần file, không cần bắt output.
- **`luu_tru`** owns `open()` và `json`: đọc, kiểm hợp đồng, ghi. Nó **không in** và **không quyết định exit code**.
- **`lenh`** owns `argparse`: đổi argv → lời gọi `nhan`, đổi kết quả → chữ và mã. Nó là **biên duy nhất** chạm `print` và `raise SystemExit`.
- **`tests`** kiểm ba biên đó bằng ba loại test khác nhau (mục 1.10).

Cái được của hình này không phải "kiến trúc đẹp", mà là một dòng: **toàn bộ logic nghiệm thu được bằng test thuần dữ liệu**, tức nhanh và tái lập. Bài 12 Track 02 đã dựng đúng ba tầng `nhan`/`luu`/`lenh` cho dự án trung cấp; dự án cuối track giữ nguyên hình đó và thêm một tầng nữa cho **kết quả có thứ tự chuẩn**.

### 1.7. `--che-do` là Strategy, và không cần nghi thức

Ba chế độ là ba chiến lược, và Bài 08 đã dạy đủ hình dạng cho nó: hàm (bậc nhất), dict hàm (bậc hai), class (bậc ba — chỉ khi có việc thật). Ở đây **dict hàm là đủ**, vì mỗi chế độ chỉ là một phép trên tập khóa:

```python
def va(chi_muc, cac_tu):
    chung = None
    for tu in cac_tu:
        co = set(chi_muc.get(tu, {}))
        chung = co if chung is None else (chung & co)
    return chung or set()


def hoac(chi_muc, cac_tu):
    return {ten for tu in cac_tu for ten in chi_muc.get(tu, {})}


CHIEN_LUOC = {"va": va, "hoac": hoac}


def tim(CHIEN_LUOC, chi_muc, cac_tu, che_do):
    return CHIEN_LUOC[che_do](chi_muc, cac_tu)


cm = {"a": {"x", "y"}, "b": {"y"}, "c": {"x"}}
print("va   :", sorted(tim(CHIEN_LUOC, cm, ["a", "c"], "va")))
print("hoac :", sorted(tim(CHIEN_LUOC, cm, ["a", "c"], "hoac")))
CHIEN_LUOC["chinh_xac"] = lambda chi_muc, cac_tu: {
    ten for tu in cac_tu for ten in chi_muc.get(tu, {})}
print("them mot khoa, tim khong doi mot dong nao:", sorted(CHIEN_LUOC))
```

```text
va   : ['x']
hoac : ['x', 'y']
them mot khoa, tim khong doi mot dong nao: ['chinh_xac', 'hoac', 'va']
```

Ba điều phải giữ, cả ba đều lấy nguyên văn từ Bài 08:

1. **Caller không phân nhánh theo kiểu.** Nếu `tim` phải viết `if isinstance(chien_luoc, ...)` thì chiến lược chưa bị tách rời (mục 1.6 của Bài 08 đã gọi đó là "dấu hiệu thiết kế đã hỏng").
2. **Registry có chủ sở hữu.** `CHIEN_LUOC` ai được thêm khóa, thêm lúc nào — mục 1.7 của Bài 08 đã nói "mutation phải là một hợp đồng có chủ đích", không phải tác dụng phụ của import.
3. **`choices` của argparse lấy từ chính registry** (`choices=sorted(CHIEN_LUOC)`), nên thêm một chiến lược là cờ mới nhận giá trị mới **và** `--che-do` sai vẫn ra exit 2 — một nguồn sự thật, hai chỗ dùng.

Không có `abstract base class`, không có `Protocol`, không có DI container. Ba cái đó chính là những gì Bài 08 mục 1.9 đã từ chối có lý do (kèm Singleton, Service Locator, Abstract Factory, Builder, Template Method, Adapter, context manager, `dataclass`, Command); ở dự án cuối track, lý do đó càng mạnh: **ba chế độ không đủ để trả giá cho một interface**. **Repository pattern** thì bài này loại theo **phạm vi của dự án đã duyệt** — một lớp trừu tượng hóa kho dữ liệu chỉ có một file JSON là tự bịa vấn đề, chứ không phải điều Bài 08 đã từng nói.

### 1.8. Ranh giới lỗi: ba lớp, không gộp làm một

```python
import json


class DuLieuHong(Exception):
    """Du lieu vao khong dat hop dong cua du_lieu.json."""


def kiem_tra(du_lieu):
    if not isinstance(du_lieu, list):
        raise DuLieuHong("dau vao phai la mot danh sach")
    da_co = set()
    for i, ban_ghi in enumerate(du_lieu):
        if not isinstance(ban_ghi, dict):
            raise DuLieuHong("ban ghi %d khong phai object" % i)
        thieu = [k for k in ("ten", "tac_gia", "nam", "noi_dung") if k not in ban_ghi]
        if thieu:
            raise DuLieuHong("ban ghi %d thieu %s" % (i, thieu))
        if not ban_ghi["ten"] or not ban_ghi["noi_dung"]:
            raise DuLieuHong("ban ghi %d co trong rong" % i)
        if ban_ghi["ten"] in da_co:
            raise DuLieuHong("ten trung lap: %s" % ban_ghi["ten"])
        da_co.add(ban_ghi["ten"])
    return du_lieu


cases = [
    (json.dumps([]), "mang rong"),
    (json.dumps([{"ten": "a", "tac_gia": "b", "nam": 1, "noi_dung": ""}]), "trong rong"),
    (json.dumps([{"ten": "a", "tac_gia": "b", "nam": 1, "noi_dung": "x"}] * 2), "ten trung"),
    (json.dumps({"khong": "phai list"}), "khong phai list"),
    (json.dumps([{"ten": "a", "nam": 1, "noi_dung": "x"}]), "thieu truong"),
]
for nh, mo in cases:
    try:
        kiem_tra(json.loads(nh))
        print(mo, "-> hop le")
    except DuLieuHong as e:
        print(mo, "-> DuLieuHong:", e)


def doc_du_lieu(duong_dan):
    with open(duong_dan, encoding="utf-8") as tep:      # file an -> bien ngoai
        try:
            du_lieu = json.load(tep)
        except json.JSONDecodeError as loi_goc:         # JSON suy -> loi mien du lieu
            raise DuLieuHong("du_lieu.json khong phai JSON hop le") from loi_goc
    return kiem_tra(du_lieu)


with open("sai.json", "w", encoding="utf-8", newline="\n") as tep:
    tep.write("{ day khong phap")
try:
    doc_du_lieu("sai.json")
except DuLieuHong as e:
    print("JSON sai cu phap -> DuLieuHong:", e, "| __cause__:", type(e.__cause__).__name__)
try:
    doc_du_lieu("khong-ton-tai.json")
except FileNotFoundError:
    print("file mat -> FileNotFoundError (khong bi bien thanh DuLieuHong)")
```

```text
mang rong -> hop le
trong rong -> DuLieuHong: ban ghi 0 co trong rong
ten trung -> DuLieuHong: ten trung lap: a
khong phai list -> DuLieuHong: dau vao phai la mot danh sach
thieu truong -> DuLieuHong: ban ghi 0 thieu ['tac_gia']
JSON sai cu phap -> DuLieuHong: du_lieu.json khong phai JSON hop le | __cause__: JSONDecodeError
file mat -> FileNotFoundError (khong bi bien thanh DuLieuHong)
```

Bảng dưới đây là toàn bộ chính sách lỗi:

| Loại | Ai raise | Kết luận nghiệp vụ |
|---|---|---|
| File không tồn tại / không mở được | `open` — **biên ngoài** | `FileNotFoundError` **nổi lên ngoài**, không bị nuốt và không bị đổi tên thành lỗi dữ liệu |
| File có thật nhưng JSON sai cú pháp | `json.load` raise `json.JSONDecodeError`, rồi `doc_du_lieu` **bọc lại** → `DuLieuHong` (`from loi_goc`) | mã exit `1` + thông điệp; `__cause__` còn nguyên để debug |
| JSON đúng cú pháp nhưng sai hợp đồng bản ghi | `kiem_tra` → `DuLieuHong` | mã exit `1` + thông điệp |
| Truy vấn đúng, không có tài liệu nào khớp | không có exception | mã exit `1` + `"khong co"` |

Hai hàng giữa **cùng một lớp** — dữ liệu không đạt hợp đồng — và dùng chung một tên `DuLieuHong`, khác nhau ở **thông điệp** và ở chỗ hàng trên còn mang `__cause__` là lỗi parse gốc. Gộp chúng vào một tên là có chủ đích: người gọi `lenh` chỉ cần biết "đầu vào không dùng được". Điều không được phép là gộp lớp ấy với **biên hệ thống** (hàng một) hoặc với **nghiệp vụ trống rỗng** (hàng bốn).

Điểm phân biệt mà Bài tập Dễ 4 kiểm: **"không có kết quả" và "dữ liệu hỏng" chia sẻ một mã exit nhưng không chia sẻ một nguyên nhân** — và cả hai đều khác "gõ sai lệnh" (mã 2). Về tên: `DuLieuHong` là **lỗi miền của riêng dự án này**, do nó tự đặt; bài trước đó trong track đã dạy một quy ước khác — tên **bắt đầu bằng** `Loi...` như `LoiDuLieu`, `LoiTruongThieu`, `LoiGiaTri` (Bài 03 Track 02 mục 1.6). Hai quy ước không mâu thuẫn, nhưng chúng **không phải một**: ở đây chọn `DuLieuHong` vì thông điệp của nó luôn đi kèm một điều kiện hợp đồng cụ thể, và điều quan trọng hơn tên là điều Bài 03 mục 1.6 đã dạy — kế thừa `Exception`, đặt tên phân biệt được với class dữ liệu thường, và `raise ... from` khi muốn giữ lỗi gốc (Bài 08 mục 1.7 đã làm việc đó với `LoaiKhongTonTai` + `__cause__: KeyError`), đúng cái `doc_du_lieu` làm ở hàng hai của bảng.

### 1.9. Hợp đồng CLI: `(ma, van_ban)`, và ba mã exit

Cú pháp gốc của dự án, đúng như phải hiện ra trong `--help`:

```text
tim_cuu dap-mo  --du-lieu <file>
tim_cuu tim     --du-lieu <file> --tu "<mot hoac hai tu>" --che-do {chinh_xac|hoac|va}
tim_cuu bao-cao --du-lieu <file> --ra <file>
```

`--tu` mang **một chuỗi** chứa một hoặc hai từ; dự án tự tách nó bằng **chính** `thanh_lieu` mà chỉ mục dùng. Không có tham số vị trí cho truy vấn, và không `nargs`: một chuỗi duy nhất đã đủ cho "một hoặc hai từ", và nó buộc truy vấn đi qua cùng một đường chuẩn hóa như dữ liệu.

```python
import argparse
import io


def lap_trong_so(chien_luoc):
    lap = argparse.ArgumentParser(prog="tim_cuu")
    con = lap.add_subparsers(dest="lenh", required=True)
    p = con.add_parser("tim")
    p.add_argument("--du-lieu", required=True)
    p.add_argument("--tu", required=True)
    p.add_argument("--che-do", required=True, choices=sorted(chien_luoc))
    return lap


def thuc_thi(lap, argv):
    out = io.StringIO()
    args = lap.parse_args(argv)
    out.write("ok: %s / %s\n" % (args.tu, args.che_do))
    return 0, out.getvalue()


lap = lap_trong_so({"chinh_xac": 1, "hoac": 2, "va": 3})
print(thuc_thi(lap, ["tim", "--du-lieu", "d.json", "--tu", "điều phối", "--che-do", "va"]))
print(thuc_thi(lap, ["tim", "--du-lieu", "d.json", "--tu", "lịch", "--che-do", "hoac"]))
cases = [("che-do la", ["tim", "--du-lieu", "d.json", "--tu", "điều", "--che-do", "say"]),
         ("thieu --tu", ["tim", "--du-lieu", "d.json", "--che-do", "va"]),
         ("thieu --du-lieu", ["dap-mo"]),
         ("lenh la", ["khong-phai-lenh"])]
for nhan, argv in cases:
    try:
        lap.parse_args(argv)
        print(nhan, "-> khong thoat")
    except SystemExit as gai:
        print(nhan, "-> SystemExit", gai.code)
```

```text
(0, 'ok: điều phối / va\n')
(0, 'ok: lịch / hoac\n')
che-do la -> SystemExit 2
thieu --tu -> SystemExit 2
thieu --du-lieu -> SystemExit 2
lenh la -> SystemExit 2
```

Ba mã, đúng một nghĩa mỗi mã — và đây là thứ phải viết ra trong README của dự án:

```text
0  lenh hop le, co ket qua (kể cả "dap-mo" tren tap rong)
1  lenh hop le nhung ket qua nghiep vu da duoc xu ly: khong co tai lieu nao, hoac du_lieu.json hong (sai cu phap HOAC sai hop dong ban ghi)
2  dung sai LENH: argparse tu thoat, du an khong viết một dòng nào cho trường hợp này
```

Bảng đó chỉ phủ **ba kết quả mà `thuc_thi`/`main` tự xử lý**. Còn một loại nằm ngoài nó, và nói quá phạm vi của bảng là một lỗi hợp đồng: lỗi môi trường như file không tồn tại **được để nổi lên ngoài** — `python tim_cuu.py dap-mo --du-lieu khong-ton-tai.json` sẽ kết thúc bằng traceback `FileNotFoundError`, tức một mã thoát **của CPython** chứ không phải mã `1` của bảng trên. Dự án cố ý không dịch nó thành mã nào cả (mục 1.8): `1` dành cho "dữ liệu này không dùng được", còn "không có file nào để mà đọc" là chuyện khác và người vận hành phải nhìn thấy đúng tên lỗi.

Ba chi tiết đã được dạy, dùng lại nguyên xi: **subcommand + `dest="lenh"`, `required=True`** (Bài 12 Track 02 mục 1.3), **`choices=`** (mục 1.3 cùng bài), và **`thuc_thi` trả `(ma, van_ban)` chứ không tự in** — `main()` mới là chỗ duy nhất `print` và `raise SystemExit(ma)` (mục 1.5 và 1.11 của bài đó). Dự án này không có `sys.exit`: corpus đã chọn `raise SystemExit(ma)` vì nó test được và không cần `import sys`.

### 1.10. Test: ba biên, ba loại assert

```python
import pytest

DU_LIEU_MAU = [
    {"ten": "a", "tac_gia": "x", "nam": 2020, "noi_dung": "dieu phoi xe"},
    {"ten": "b", "tac_gia": "y", "nam": 2021, "noi_dung": "dieu phoi dong co, dieu phoi nhiet"},
]


def thanh_lieu(van_ban):
    import re
    return re.findall(r"\w+", van_ban.lower())


def lap_chi_muc(ds):
    cm = {}
    for tl in ds:
        for i, tu in enumerate(thanh_lieu(tl["noi_dung"])):
            cm.setdefault(tu, {}).setdefault(tl["ten"], []).append(i)
    return cm


def tra_cuu(cm, truy_van):
    return sorted({ten for tu in thanh_lieu(truy_van) for ten in cm.get(tu, {})})


@pytest.fixture
def chi_muc():
    return lap_chi_muc(DU_LIEU_MAU)


@pytest.mark.parametrize("truy_van, mong_doi", [
    ("dieu", ["a", "b"]),
    ("xe", ["a"]),
    ("dieu dieu", ["a", "b"]),
    ("khong ai nhac den", []),
])
def test_tra_cuu_thuan(chi_muc, truy_van, mong_doi):
    assert tra_cuu(chi_muc, truy_van) == mong_doi


def test_truy_van_trung_tu_khong_khu_trung_lap(chi_muc):
    """`tra_cuu` tra tap tai lieu; khuc so_lan thi nhan doi (hop dong `va`/`hoac`)."""
    def dem(chi_muc, truy_van):
        return {ten: sum(len(chi_muc[tu][ten]) for tu in thanh_lieu(truy_van)
                         if tu in chi_muc and ten in chi_muc[tu])
                for ten in {t for tu in thanh_lieu(truy_van) for t in chi_muc[tu]}}
    assert dem(chi_muc, "dieu") == {"a": 1, "b": 2}
    assert dem(chi_muc, "dieu dieu") == {"a": 2, "b": 4}


def test_chi_muc_khong_sua_du_lieu(chi_muc):
    truoc = {tu: dict(cot) for tu, cot in chi_muc.items()}
    tra_cuu(chi_muc, "dieu")
    assert chi_muc == truoc


def test_bo_file_thi_khong_the_nap(tmp_path):
    with pytest.raises(FileNotFoundError):
        open(str(tmp_path / "khong-ton-tai.json"), encoding="utf-8")
```

Bốn hình dạng test trên đều đã có chỗ dạy: **fixture** và **"nối bằng tên, không bằng vị trí"** (Bài 11 Track 02 mục 1.8), **`parametrize`** để từng trường hợp được báo cáo riêng (mục 1.7), **`tmp_path`** cho file tạm của test storage (mục 1.8), **`pytest.raises(SystemExit)`** với `ba.value.code` để kiểm mã 2 (Bài 12 Track 02 mục 1.8 — mục "Test hai tầng mà không cần thư viện mới").

Phân loại cần thấy bằng mắt:

| Loại test | Chạm file? | Chạm `print`? | Assert trên |
|---|---|---|---|
| **core** (`nhan`) | không | không | giá trị trả về |
| **CLI** (`lenh`) | có (qua tham số), hoặc không | không | tuple `(ma, van_ban)` |
| **storage boundary** | có (`tmp_path`) | không | exception nào được raise |

Dự án **không** dùng `capsys`: vì `thuc_thi` trả về văn bản, không in ra, nên test CLI assert trên tuple — không cần bắt stdout. Đây là chính cái hợp đồng Bài 12 Track 02 đã chọn (`main()` là biên duy nhất chạm `print`), và nó cho phép chạy test bằng `python -m pytest` từ thư mục gốc dự án (Bài 11 Track 02 mục 1.2) mà không cần subprocess.

### 1.11. Một vòng đo, và chỉ một

Bài 10 để lại đúng một nghĩa vụ cho dự án này: **trước khi tối ưu, đo**. Vòng đó ở đây có hình:

```python
import io
import re
from cProfile import Profile
from pstats import Stats

TAI_LIEU = [{"ten": "d%d" % i, "noi_dung": "dieu phoi xe kho va lap lich tai"}
            for i in range(240)]


def thanh_lieu(van_ban):
    return re.findall(r"\w+", van_ban.lower())


def lap_chi_muc(ds):
    cm = {}
    for tl in ds:
        for vi_tri, tu in enumerate(thanh_lieu(tl["noi_dung"])):
            cm.setdefault(tu, {}).setdefault(tl["ten"], []).append(vi_tri)
    return cm


prof = Profile()
prof.enable()
ket_qua_truoc = lap_chi_muc(TAI_LIEU)
prof.disable()
buf = io.StringIO()
Stats(prof, stream=buf).strip_dirs().sort_stats("cumulative").print_stats(5)
ten, sosanh = [], {}
for line in buf.getvalue().split("\n"):
    m = re.match(r"^\s*([\d/]+)\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+(\S+)\((\w+)\)", line)
    if m:
        ten.append(m.group(3))
        sosanh[m.group(3)] = m.group(1)
print("ham trong workload:", [t for t in ("lap_chi_muc", "thanh_lieu") if t in ten])
print("ham dau theo cumulative:", ten[0] if ten else "?")
print("ncalls thanh_lieu:", sosanh.get("thanh_lieu"), "| so tai lieu:", len(TAI_LIEU))
print("so tu khac biet:", len(ket_qua_truoc))
```

```text
ham trong workload: ['lap_chi_muc', 'thanh_lieu']
ham dau theo cumulative: lap_chi_muc
ncalls thanh_lieu: 240 | so tai lieu: 240
so tu khac biet: 8
```

Bốn dòng đó là **toàn bộ** loại bằng chứng bài này cho phép:

- **tên hàm** và **số lần gọi** — `240` bằng đúng số tài liệu, tức một lần token hóa mỗi tài liệu: giả thuyết "tính lại nhiều lần" bị loại ngay bằng số đếm, không cần cảm giác;
- **hàm đầu bảng theo `cumtime`** — chỗ cần đọc vào trong, không phải "hàm đắt nhất";
- **một con số của nghiệp vụ** (`so tu khac biet`) — dùng lại sau khi đổi, để chứng minh hành vi không đổi.

Cấm ở dự án này, lấy nguyên tắc từ Bài 10: không giây làm điều kiện đúng/ sai; không byte làm ngưỡng; `min()` của `timeit.repeat` (nếu bạn có dùng) chỉ là **cận dưới xấp xỉ ít bị nhiễu trên máy của bạn lúc đó**; `tracemalloc` cho biết **dòng nào cấp phát**, không cho biết RAM tiến trình; và profiler **không phải benchmark**. Kết luận đạt được là dạng `truoc == sau` và `len(truoc) == len(sau)`, không phải "nhanh gấp".

### 1.12. Cái dự án này cố ý không có

| Không có | Vì sao |
|---|---|
| `threading` / `multiprocessing` / `asyncio` | nút cổ chai ở đây là CPU-thuần trên cấu trúc dữ liệu; Bài 06 mục 1.5 và Bài 07 mục 1.11 đã đo để loại cả hai hướng đó. Nội dung chỉ có ở bài Khó 3, dưới dạng **lập luận** |
| Directory scanning / glob / `os.walk` / `nargs` | hợp đồng input là **một** đường dẫn file; nhiều nguồn dữ liệu là một bài toán khác |
| SQLite, Redis, "cache ngoài" | chưa bài nào dạy; và một file JSON là vừa đủ để học về **hợp đồng dữ liệu** |
| `logging`, `configparser`, DI container, plugin framework | DI container: Bài 08 mục 1.9 đã từ chối có lý do. Ba cái còn lại **không** được bài đó bàn tới — chúng bị loại theo **phạm vi đã duyệt của dự án này**: một file JSON do một người soạn, ba lệnh, không có môi trường cấu hình nào để chuyển; ở quy mô này chúng là nghi thức, không phải cấu trúc |
| Metaclass, descriptor tự viết, `__init_subclass__`, class decorator | Bài 09 mục 1.9 dạy **ba cửa ngõ tạo class** và cái giá của chúng; dùng cái nào ở đây cũng là over-engineering |
| Observer | `tim_cuu` không có ai đăng ký nghe; cố thêm là bịa vấn đề (Bài 08 mục 1.9 về Adapter: "tự viết cả hai bên rồi thích nghi là bịa vấn đề") |
| `unicodedata.normalize`, `casefold`, `string.punctuation` | phạm vi tokenizer đã chốt ở mục 1.3; mở ra là thêm khái niệm phải test mà không thêm gì cho bài học |
| Trie / cấu trúc tiền tố | bài Khó 2 chứng minh **không cần**: sorted + `bisect_left` của Bài 03 mục 1.4 là đủ |
| Recursion / DP ở lõi | Bài 02 là công cụ để **phân tích** một số bài toán, không phải mặc định cho mọi vòng lặp |

Cột cuối đáng chú ý: dự án **dùng lại** `property`, `__len__`, `__iter__`, `__repr__`, `__slots__` **nếu** chúng tự nhiên xuất hiện — quy tắc lookup trên type ở Bài 09 mục 1.2, `__slots__` ở Bài 05 mục 1.6 và Bài 09 mục 1.5; riêng `__contains__` nằm ở **Bài 04 mục 1.9** (bài đó chỉ rõ `in` thử `__contains__` trước, rồi fallback sang `__iter__`), không phải Bài 09. Một lớp `ChiMuc` có `__len__` và `__contains__` là hợp lý. Nhưng chúng là **tùy chọn có điều kiện**, không phải danh sách cần tick. Một dự án cuối track mà đi tìm chỗ để nhét metaclass thì đã hỏng từ trước khi chạy.
