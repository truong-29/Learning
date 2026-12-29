# Bài 06 — Ví dụ minh họa tổng hợp

> Track: Nâng cao (Advanced) · Bài 06

Một chương trình, ba thế giới: **thread** cho việc chờ, **`queue.Queue`** để đưa việc giữa các thread, **`Process`/`Pool.map`** cho việc tính — và một **race** được bày ra đúng chỗ nó ở. Chạy trên CPython 3.11.9 / Windows 10 / 8 logical CPU.

**Đọc transcript trước khi chạy:** chỉ dòng `khong khoa:` đổi theo lần chạy (đã ghi lại ba lần: `20000`, `20362`, `20942`) — vì chính nó là *kết quả của một lịch trình lập lịch*. Mọi dòng còn lại ổn định giữa các lần chạy, vì chúng kiểm **bất biến và tập hợp**, không kiểm thứ tự in.

```python
# dua_dan.py
"""Ba mô hình chạy đồng thời trên cùng một bàn máy: thread, queue, process.

Chạy:  python dua_dan.py
"""

import multiprocessing as mp
import queue
import threading
import time

HO_SO = ["a.pdf", "b.pdf", "c.pdf", "d.pdf"]
SO_VIEC_MOI_NHOM = 20_000
SO_NHOM = 4
TONG_CONG = SO_NHOM * SO_VIEC_MOI_NHOM


def tai_nghien_ly(name):
    """Giả lập blocking I/O (đọc đĩa/mạng) — cố tình chỉ ngủ."""
    time.sleep(0.2)
    return name.upper()


def cong_viec(name, ket_qua, khoa):
    ket = tai_nghien_ly(name)
    with khoa:
        ket_qua.append(ket)


def tang_khong_khoa(so_chung):
    for _ in range(SO_VIEC_MOI_NHOM):
        tam = so_chung["dem"]
        time.sleep(0)          # mở cửa sổ lập lịch: công cụ minh họa, không phải hợp đồng
        so_chung["dem"] = tam + 1


def tang_co_khoa(so_chung, khoa):
    for _ in range(SO_VIEC_MOI_NHOM):
        with khoa:
            tam = so_chung["dem"]
            time.sleep(0)
            so_chung["dem"] = tam + 1


def nha_goi(q, danh_sach, so_tho):
    for x in danh_sach:
        q.put(x)
    for _ in range(so_tho):      # mot "het viec" cho TUNG tho
        q.put(None)


def mo_goi(q, ket_qua):
    while True:
        item = q.get(timeout=20)
        if item is None:
            break
        ket_qua.append(item)


def con_sua_ban_rieng(danh_sach):
    """Con đổi danh sách của riêng nó — không chạm được bản của cha."""
    danh_sach.append("be")


def con_lam_viec(name):
    return tai_nghien_ly(name)


if __name__ == "__main__":
    print("=== 1. Blocking I/O: tuan tu vs nhieu thread ===")
    ket_qua_seq = [tai_nghien_ly(x) for x in HO_SO]

    ket_qua_thread = []
    khoa_lap = threading.Lock()
    may_moc = []
    for name in HO_SO:
        t = threading.Thread(target=cong_viec, args=(name, ket_qua_thread, khoa_lap))
        t.start()
        may_moc.append(t)
    for t in may_moc:
        t.join(timeout=20)
    print("thread con song sau join:", [t.is_alive() for t in may_moc])
    print("so ket qua:", len(ket_qua_thread), "| cung tap hop voi ban tuan tu:",
          sorted(ket_qua_thread) == sorted(ket_qua_seq))

    print("\n=== 2. Race: doc -> (nghi) -> ghi ===")
    so_chung = {"dem": 0}
    may_moc = [threading.Thread(target=tang_khong_khoa, args=(so_chung,)) for _ in range(SO_NHOM)]
    for t in may_moc:
        t.start()
    for t in may_moc:
        t.join(timeout=60)
    print("khong khoa: dem =", so_chung["dem"], "| mong doi =", TONG_CONG,
          "| lech =", TONG_CONG - so_chung["dem"])

    so_khoa = {"dem": 0}
    khoa_dong = threading.Lock()
    may_moc = [threading.Thread(target=tang_co_khoa, args=(so_khoa, khoa_dong)) for _ in range(SO_NHOM)]
    for t in may_moc:
        t.start()
    for t in may_moc:
        t.join(timeout=60)
    print("co Lock   : dem =", so_khoa["dem"], "| bat bien dung:", so_khoa["dem"] == TONG_CONG)

    print("\n=== 3. queue.Queue noi chuyen gia doi ===")
    h_doi = queue.Queue()
    ket_qua = []
    tho_n = 2
    nguon = threading.Thread(target=nha_goi, args=(h_doi, ["hd-1", "hd-2", "hd-3"], tho_n))
    nguon.start()
    tho = [threading.Thread(target=mo_goi, args=(h_doi, ket_qua)) for _ in range(tho_n)]
    for t in tho:
        t.start()
    nguon.join(timeout=20)
    for t in tho:
        t.join(timeout=20)
    print("lay duoc:", sorted(ket_qua), "| so luong:", len(ket_qua))
    try:
        h_doi.get(timeout=0.2)
    except queue.Empty:
        print("queue rong -> queue.Empty")

    print("\n=== 4. Process: moi con mot khong gian rieng ===")
    DANH_SACH_CHA = ["cha"]
    p = mp.Process(target=con_sua_ban_rieng, args=(DANH_SACH_CHA,))
    p.start()
    p.join(timeout=30)
    print("exitcode:", p.exitcode, "| danh sach cua cha:", DANH_SACH_CHA)
    print("start method:", mp.get_start_method(), "| may nay chi co spawn:", mp.get_all_start_methods() == ["spawn"])

    print("\n=== 5. Pool.map: chia du lieu, gi thu tu ket qua ===")
    with mp.Pool(4) as bo:
        kq_pool = bo.map(con_lam_viec, HO_SO)
    print("Pool.map:", kq_pool, "| khop thu tu dau vao:", kq_pool == [x.upper() for x in HO_SO])

    print("\nOK dua_dan")
```

### Chạy thật

```bash
python dua_dan.py
```

```text
=== 1. Blocking I/O: tuan tu vs nhieu thread ===
thread con song sau join: [False, False, False, False]
so ket qua: 4 | cung tap hop voi ban tuan tu: True

=== 2. Race: doc -> (nghi) -> ghi ===
khong khoa: dem = 20000 | mong doi = 80000 | lech = 60000
co Lock   : dem = 80000 | bat bien dung: True

=== 3. queue.Queue noi chuyen gia doi ===
lay duoc: ['hd-1', 'hd-2', 'hd-3'] | so luong: 3
queue rong -> queue.Empty

=== 4. Process: moi con mot khong gian rieng ===
exitcode: 0 | danh sach cua cha: ['cha']
start method: spawn | may nay chi co spawn: True

=== 5. Pool.map: chia du lieu, gi thu tu ket qua ===
Pool.map: ['A.PDF', 'B.PDF', 'C.PDF', 'D.PDF'] | khop thu tu dau vao: True

OK dua_dan
```

### Đọc lại từng chỗ thiết kế

**Mục 1 cố tình không in thời gian.** Câu hỏi "thread có giúp gì không?" ở đây trả lời bằng **hai phép kiểm**: `is_alive()` của cả bốn sau `join(timeout=20)` (tức không thread nào bị bỏ rơi), và `sorted(ket_qua_thread) == sorted(ket_qua_seq)` (tức cùng **tập hợp** kết quả). Nếu thay bằng so sánh list bằng nhau, bài sẽ sai ngay khi có hai thread ghi gần cùng lúc — và bạn sẽ có một test *đỏ mà code không sai*.

**Mục 2 là phần trung thực nhất của ví dụ.** `time.sleep(0)` **không phải** một phần của bài toán: nó ở đó để mở cửa sổ lập lịch cho *cái sai có cơ hội xuất hiện trong một demo ngắn*. Không có dòng đó, 5 lần chạy 800 000 phép đếm trên máy này đều trả lời "đúng" — và người viết code sẽ kết luận sai rằng code của mình an toàn. Con số `20000` của máy soạn bài cũng không phải đáp án cần nhớ: ba lần chạy cho ba số khác nhau, và điều duy nhất đáng nhớ là **bất biến "mỗi phép tăng phải được tính" đã bị phá**.

**Mục 3 đổi hai thứ cùng lúc, và cả hai đều chống treo.** `get(timeout=20)` (thay vì `get()` vô hạn) và **một sentinel cho mỗi worker** (`so_tho = 2`). Bản đầu tiên của ví dụ này gửi **một** sentinel cho **hai** worker: worker lấy sentinel thứ nhất thoát, worker còn lại ngồi chờ tới timeout rồi chết bằng `queue.Empty` trong thread của nó — program vẫn "in ra đủ 3 kết quả" nên bug chỉ lộ trong stderr. Đây là loại bug mà hợp đồng của bạn phải chặn, không phải may mắn: **đếm số lời kết thúc theo số người nhận, không theo số lượng công việc.**

**Mục 4 chứng minh sự cô lập bằng đúng hai giá trị.** `exitcode: 0` (con chạy hết hàm) và `danh sach cua cha: ['cha']` — con đã `append("be")` vào danh sách của nó mà cha không thấy gì. Đây vừa là điểm mạnh (không race, không cần lock) vừa là giới hạn (muốn chia sẻ kết quả thì phải **trả về**, không được sửa hộ). Dòng `may nay chi co spawn: True` là lời nhắc: mọi ví dụ trong bài này đều được viết spawn-safe, vì trên máy khác (Linux) code không guard vẫn chạy được và sẽ làm bạn nghĩ mình đúng.

**Mục 5 chỉ lấy một ý của `Pool`:** *nhiều input, một hàm, giữ thứ tự kết quả*. `con_lam_viec` là hàm cấp module, pickle được, và được gọi trong `with mp.Pool(4)` để pool tự đóng. Kết quả khớp thứ tự input trong khi các việc **hoàn thành** theo thứ tự khác (đã kiểm riêng: cho mỗi việc ngủ ngược chỉ số, `map` vẫn trả `[0, 1, 2, …, 7]`).

### Ba điều ví dụ này vừa chặn bạn mắc

1. **Đừng kiểm chương trình đa luồng bằng thứ tự in**; kiểm bằng tập hợp, số đếm, và bất biến.
2. **Không có race nào "đã được kiểm chứng" bằng một lần chạy đúng** — kể cả khi nó chạy đúng một nghìn lần.
3. **Mọi điểm chờ (`join`, `get`) phải có đường ra**: timeout + `is_alive()`, hoặc tín hiệu kết thúc đủ cho từng người nhận.

Tự thử thêm (không bắt buộc): thêm `if __name__ == "__main__":` vào… đúng nơi bạn đã có, rồi bỏ nó đi và **đọc kỹ** chuyện xảy ra (đừng để chương trình chạy lâu: đây là ví dụ duy nhất trong bài có nguy cơ sinh con lặp lại, hãy chạy trong một terminal bạn kiểm soát được và sẵn sàng dừng nó). Câu hỏi: thông báo lỗi/ứng xử bạn thấy có nói đến `spawn` không, và nó khớp với câu nào trong tài liệu ở mục 1.8?

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
