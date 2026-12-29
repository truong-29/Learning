# Bài 04 — Ví dụ minh họa tổng hợp

> Track: Nâng cao (Advanced) · Bài 04

Một **kho tài liệu** nhỏ đi qua đủ năm việc của bài này: một dict lồng được dựng thành **cây** và duyệt bằng hai chiến lược khác nhau, một **stack** làm chức năng hoàn tác, một **queue** giữ thứ tự in, một **chỉ mục đảo ngược** dùng đúng cơ chế của bảng băm, và một **đồ thị** liên kết chéo mà BFS trả lời "mất mấy bước để tới". Chạy trên CPython 3.11.9 (Windows); mọi output dưới đây là thật.

```python
# khom_tep.py
"""Không đụng file thật: cây thư mục + stack hoàn tác + hàng đợi in
+ chỉ mục đảo ngược + đồ thị liên kết chéo, tất cả trong bộ nhớ.

Chạy:  python khom_tep.py
"""

from collections import deque

BAO_CAO = {
    "thue_2026.csv": {"the": ["thue", "2026"]},
    "hop_dong.pdf": {"the": ["hop_dong", "2026"]},
    "anh": {
        "hoa.png": {"the": ["anh"]},
        "bia.jpg": {"the": ["anh", "hop_dong"]},
    },
}

THE = {
    "thue_2026.csv": ["thue", "2026"],
    "hop_dong.pdf": ["hop_dong", "2026"],
    "anh/hoa.png": ["anh"],
    "anh/bia.jpg": ["anh", "hop_dong"],
}


class Node:
    def __init__(self, ten, la=False):
        self.ten = ten
        self.la = la
        self.con = []


def dung(noi_dung, ten="goc"):
    """Dict lồng -> cây. Mục có key 'the' là lá; dict khác là thư mục."""
    goc = Node(ten)
    for ten_con, gia_tri in noi_dung.items():
        if isinstance(gia_tri, dict) and not gia_tri.get("the"):
            goc.con.append(dung(gia_tri, ten_con))
        else:
            goc.con.append(Node(ten_con, la=True))
    return goc


def do_sau(root):
    if not root.con:
        return 1
    return 1 + max(do_sau(con) for con in root.con)


def dem_la(root):
    if root.la:
        return 1
    return sum(dem_la(con) for con in root.con)


def duyet_DFS(root, ghe=0):
    ket = ["  " * ghe + root.ten]
    for con in root.con:
        ket += duyet_DFS(con, ghe + 1)
    return ket


def duyet_BFS(root):
    hang, ket = deque([root]), []
    while hang:
        hien = hang.popleft()
        ket.append(hien.ten)
        hang.extend(hien.con)
    return ket


goc = dung(BAO_CAO)

print("=== 1. Hai kieu duyet cung mot cay ===")
print("\n".join(duyet_DFS(goc)))
print("theo tung lop:", duyet_BFS(goc))
print("do sau:", do_sau(goc), "| so la:", dem_la(goc))

print()
print("=== 2. Stack hoan tac ===")


class LichSu:
    def __init__(self, ban_dau):
        self.trang_thai = list(ban_dau)
        self.ngan = []

    def them(self, ten):
        self.trang_thai.append(ten)
        self.ngan.append(("xoa", ten))

    def xoa(self, ten):
        self.trang_thai.remove(ten)
        self.ngan.append(("them", ten))

    def hoan_tac(self):
        if not self.ngan:
            return "khong con gi de hoan tac"
        lenh, ten = self.ngan.pop()
        if lenh == "xoa":
            self.trang_thai.remove(ten)
        else:
            self.trang_thai.append(ten)
        return f"da hoan tac: {lenh} {ten}"


ls = LichSu([t for t in duyet_BFS(goc) if "." in t])
print("ban dau       :", ls.trang_thai)
ls.them("di_chot.txt")
ls.xoa("hoa.png")
print("sau 2 thao tac:", ls.trang_thai, "| ngan lenh:", ls.ngan)
for _ in range(3):
    print(ls.hoan_tac(), "->", ls.trang_thai)

print()
print("=== 3. Hang doi in ===")
in_an = deque(["thue_2026.csv", "hop_dong.pdf", "bia.jpg"])
in_an.append("hoa.png")
print("thu tu in ra  :", [in_an.popleft() for _ in range(len(in_an))])
try:
    in_an.popleft()
except IndexError as e:
    print("lay khi het   :", type(e).__name__ + ":", e)

print()
print("=== 4. Chi muc dao nguoc (bang tam trong chinh Python) ===")


def chi_muc(root):
    ket = {}
    hang = deque([(con, "") for con in root.con])
    while hang:
        hien, duong = hang.popleft()
        duong_full = f"{duong}/{hien.ten}" if duong else hien.ten
        for the in THE.get(duong_full, []):
            ket.setdefault(the, set()).add(duong_full)
        for con in hien.con:
            hang.append((con, duong_full))
    return ket


index = chi_muc(goc)
print({k: sorted(v) for k, v in index.items()})
print("ca 'anh' lan 'hop_dong':", sorted(index["anh"] & index["hop_dong"]))
print("'2026' in index:", "2026" in index, "| 'khong co' in index:", "khong co" in index)
print("duyet theo thu tu chen:", list(index))
index.setdefault("2026", set()).add("thue_2026.csv")
print("ghi de / them trung khong lam tang so khoa:", len(index))

print()
print("=== 5. Do thi lien ket cheo ===")
LIEN_KET = {
    "thue_2026.csv": ["hop_dong.pdf"],
    "hop_dong.pdf": ["thue_2026.csv", "bia.jpg"],
    "bia.jpg": ["hop_dong.pdf", "hoa.png"],
    "hoa.png": ["bia.jpg"],
    "di_chot.txt": [],
}


def toi_duoc(hinh, bat):
    hang, da = deque([bat]), {bat}
    while hang:
        hien = hang.popleft()
        for ke in hinh[hien]:
            if ke not in da:
                da.add(ke)
                hang.append(ke)
    return da


def duong_ngan_nhat(hinh, bat, den):
    if bat == den:
        return [bat]
    hang = deque([(bat, [bat])])
    da = {bat}
    while hang:
        hien, duong = hang.popleft()
        for ke in hinh[hien]:
            if ke in da:
                continue
            if ke == den:
                return duong + [ke]
            da.add(ke)
            hang.append((ke, duong + [ke]))
    return None


print("csv -> hoa.png :", duong_ngan_nhat(LIEN_KET, "thue_2026.csv", "hoa.png"))
print("csv -> di_chot :", duong_ngan_nhat(LIEN_KET, "thue_2026.csv", "di_chot.txt"))
print("toi duoc tu csv:", sorted(toi_duoc(LIEN_KET, "thue_2026.csv")))
duyet, thanh_phan = set(), 0
for dinh in LIEN_KET:
    if dinh not in duyet:
        thanh_phan += 1
        duyet.update(toi_duoc(LIEN_KET, dinh))
print("so thanh phan lien thong:", thanh_phan)
```

### Chạy thật

```bash
python khom_tep.py
```

```text
=== 1. Hai kieu duyet cung mot cay ===
goc
  thue_2026.csv
  hop_dong.pdf
  anh
    hoa.png
    bia.jpg
theo tung lop: ['goc', 'thue_2026.csv', 'hop_dong.pdf', 'anh', 'hoa.png', 'bia.jpg']
do sau: 3 | so la: 4

=== 2. Stack hoan tac ===
ban dau       : ['thue_2026.csv', 'hop_dong.pdf', 'hoa.png', 'bia.jpg']
sau 2 thao tac: ['thue_2026.csv', 'hop_dong.pdf', 'bia.jpg', 'di_chot.txt'] | ngan lenh: [('xoa', 'di_chot.txt'), ('them', 'hoa.png')]
da hoan tac: them hoa.png -> ['thue_2026.csv', 'hop_dong.pdf', 'bia.jpg', 'di_chot.txt', 'hoa.png']
da hoan tac: xoa di_chot.txt -> ['thue_2026.csv', 'hop_dong.pdf', 'bia.jpg', 'hoa.png']
khong con gi de hoan tac -> ['thue_2026.csv', 'hop_dong.pdf', 'bia.jpg', 'hoa.png']

=== 3. Hang doi in ===
thu tu in ra  : ['thue_2026.csv', 'hop_dong.pdf', 'bia.jpg', 'hoa.png']
lay khi het   : IndexError: pop from an empty deque

=== 4. Chi muc dao nguoc (bang tam trong chinh Python) ===
{'thue': ['thue_2026.csv'], '2026': ['hop_dong.pdf', 'thue_2026.csv'], 'hop_dong': ['anh/bia.jpg', 'hop_dong.pdf'], 'anh': ['anh/bia.jpg', 'anh/hoa.png']}
ca 'anh' lan 'hop_dong': ['anh/bia.jpg']
'2026' in index: True | 'khong co' in index: False
duyet theo thu tu chen: ['thue', '2026', 'hop_dong', 'anh']
ghi de / them trung khong lam tang so khoa: 4

=== 5. Do thi lien ket cheo ===
csv -> hoa.png : ['thue_2026.csv', 'hop_dong.pdf', 'bia.jpg', 'hoa.png']
csv -> di_chot : None
toi duoc tu csv: ['bia.jpg', 'hoa.png', 'hop_dong.pdf', 'thue_2026.csv']
so thanh phan lien thong: 2
```

### Đọc lại từng chỗ thiết kế

**Mục 1: cùng một cây, hai bộ nhớ khác nhau.** `duyet_DFS` trả lời bằng đệ quy, nên "chi phí phụ" là **stack lời gọi**, sâu bằng chiều cao cây (ở đây là 3). `duyet_BFS` trả lời bằng `deque`, nên chi phí phụ là **số node đang chờ**, lớn nhất bằng bề rộng của một lớp. Đổi dữ liệu: nếu thư mục phình thành một chuỗi 500 tầng lồng nhau thì DFS chạm `RecursionError` (đã đo ở mục 1.5 lý thuyết, với giới hạn đang đặt là 300) còn `duyet_BFS` đi qua đủ 500 node mà không có lời gọi nào. Không có lựa chọn "đúng" — có lựa chọn **phù hợp với hình dạng dữ liệu**, đúng như Bài 01 dạy.

**Mục 2 là nơi stack chứng minh giá trị của nó.** Mỗi thao tác tự ghi **lệnh ngược** vào ngăn: `them` ghi `xoa`, `xoa` ghi `them`. Hai chi tiết đắt:
- Thứ tự hoàn tác **ngược** với thứ tự đã làm (`hoa.png` được khôi phục trước, `di_chot.txt` bị gỡ sau) — đó là LIFO, không phải trùng hợp.
- Kết quả cuối **không** bằng danh sách ban đầu: `hoa.png` quay về nhưng nằm ở **cuối**, còn ban đầu nó ở giữa. Stack hoàn tác giữ được *nội dung*, không tự động giữ được *trạng thái thứ tự*. Đây là loại bug mà test kiểu `sorted(a) == sorted(b)` cho qua, còn `a == b` thì không. Bất biến bạn phải chọn ngay từ đầu.

**Mục 3 rẻ đến mức đáng nghi.** Hàng đợi in chỉ là `append` + `popleft` trên `deque`: bốn phần tử ra đúng thứ tự vào. Phép thử thật sự nằm ở dòng `except IndexError`: `pop from an empty deque` — hàng đợi hết thì nói rõ, không trả `None` âm thầm. Cùng dữ liệu đó trên `list` với `pop(0)` sẽ phải dời 49 995 000 ô cho 10 000 lượt lấy (con số đo được ở mục 1.3).

**Mục 4 là bảng băm, chỉ khác ở chỗ khóa là thẻ và giá trị là tập path.** `setdefault(the, set()).add(path)` cộng dồn path vào bucket của thẻ; tra một thẻ là một phép băm. Hai điều kiểm được từ output:
- Phép **giao** hai tập (`index["anh"] & index["hop_dong"]`) trả lời câu "file nào mang cả hai thẻ" mà không cần quét lại cây: chỉ `anh/bia.jpg`.
- `index.setdefault("2026", set()).add("thue_2026.csv")` thêm một phần tử **đã có** vào tập **đã tồn tại**, nên `len(index)` vẫn là **4** — ghi đè/thêm trùng không làm phình bảng. Đó là tính chất của tập hợp (Bài 08 Track 01) đứng sau lưng bảng băm.
- `list(index)` cho `['thue', '2026', 'hop_dong', 'anh']`: thứ tự **chèn**, không phải thứ tự bảng chữ cái, và không phải thứ tự hash. Muốn output ổn định thì phải `sorted(...)` — đúng bài học của Bài 03 về tính deterministic.

**Mục 4 cũng có một chỗ nên để ý khi bạn sửa bài:** path được ghép bằng BFS từ **con của gốc**, nên khóa là `"anh/hoa.png"` chứ không phải `"goc/anh/hoa.png"`. Bản đầu tiên của máy soạn bài dùng gốc làm điểm xuất phát và cho ra `{}` — không lỗi, không cảnh báo, chỉ là chỉ mục rỗng. Tiền đề "khớp khóa" im lặng y như tiền đề "cột đã sắp" của Bài 03.

**Mục 5: đồ thị chỉ là dict, nhưng thuật toán thì có quy tắc.** `LIEN_KET` có một đỉnh cô lập (`di_chot.txt`) nên hai lần trả lời khác nhau: `csv → hoa.png` đi qua 3 cạnh, `csv → di_chot` là `None` (hàng đợi cạn mà không chạm đích). `toi_duoc` đếm được **2** thành phần liên thông. Để ý `duong_ngan_nhat` mang theo **cả đường đi** trong hàng đợi (`(dinh, duong_di)`): đó là lý do nó trả về một chuỗi đỉnh chứ không chỉ một khoảng cách, và cũng là lý do BFS mới cho kết quả **ngắn nhất theo số cạnh** — mỗi node được thăm đúng một lần, lần đầu tiên đó là lần gần nhất.

### Ba điều ví dụ này vừa chặn bạn mắc

1. **"Chạy được" không có nghĩa là "đúng cấu trúc"**: mục 4 từng trả về chỉ mục rỗng mà không báo lỗi gì.
2. **Hoàn tác là bài toán bất biến, không phải bài toán `pop()`**: mục 2 khôi phục đủ tên file nhưng đổi thứ tự.
3. **Cây và đồ thị không cần class cầu kỳ**: một `Node` có `con` và một `dict` adjacency là đủ cả năm bài toán — thứ cần cẩn thận là `visited`, base case và chiều sâu, không phải syntax.

Tự thử thêm (không bắt buộc): thêm một thư mục lồng `anh` vào trong `anh` (tự tham chiếu thì **đừng** — bạn đã thấy chuyện đó xảy ra ở Bài 02 mục Khó 1), rồi chạy cả `duyet_DFS` và `duyet_BFS`. Sau đó đổi `di_chot.txt` thành có một cạnh trỏ về `hop_dong.pdf`: `so thanh phan lien thong` đổi thành gì, và `csv → di_chot` trả về gì?

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
