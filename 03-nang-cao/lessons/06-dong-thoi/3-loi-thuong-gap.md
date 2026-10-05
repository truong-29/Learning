# Bài 06 — Lỗi thường gặp

> Track: Nâng cao (Advanced) · Bài 06

Chín mục dưới đây đã chạy trên CPython 3.11.9 / Windows 10 / 8 logical CPU, **mọi phép chờ đều có timeout**. Nhóm 1–4 là **thread và race**, 5–8 là **process trên Windows/spawn**, 9 là **chọn mô hình theo chi phí**. Ba mục nguy hiểm nhất (1, 3, 5) không raise gì: chúng chỉ khiến chương trình chờ mãi, hoặc đưa cho bạn một con số "đúng".

---

### 1. `join()` và `get()` không timeout — chương trình "treo" mà không có lỗi nào

```python
import queue
import threading

q = queue.Queue()


def tho():
    q.get()                      # khong timeout -> cho co the vo han


t = threading.Thread(target=tho)
t.start()
t.join(timeout=0.3)
print(t.is_alive())              # True
q.put("mo khoa")
t.join(timeout=2)
print(t.is_alive())              # False
```

**Triệu chứng:** `python ...` không trả về prompt; không có traceback; Ctrl+C là cách duy nhất.

**Vì sao sai:** `join()` *chờ* chứ không *quản lý*: tài liệu nói `join()` block cho tới khi thread terminate "hoặc until the optional timeout occurs", và *"As `join()` always returns `None`, you must call `is_alive()` after `join()` to decide whether a timeout happened"*. Đã đo: sau `join(timeout=0.3)`, `is_alive()` vẫn `True`; chỉ khi có người đặt thứ nó chờ lên queue thì mới `False`.

**Cách nghĩ để tự sửa:** mọi `join`/`get` trong code chạy thật đều có ba thứ: **timeout**, **hành vi khi timeout** (log + hủy đường chờ), và **đường ra cho phía đang chờ** (một tín hiệu kết thúc cho mỗi người nhận, hoặc đóng nguồn việc). Ở cấp bài tập: đừng bao giờ để `q.get()` trần; dùng `q.get(timeout=...)` và bắt `queue.Empty`.

---

### 2. Coi "chạy ra kết quả đúng" là bằng chứng không có race

```python
import threading

dem = 0


def tang():
    global dem
    for _ in range(200_000):
        dem += 1                 # DOC -> CONG -> GHI, khong co gi chen vao tu ben trong


if __name__ == "__main__":
    may_moc = [threading.Thread(target=tang) for _ in range(4)]
    for t in may_moc:
        t.start()
    for t in may_moc:
        t.join(timeout=60)
    print(dem, dem == 4 * 200_000)
```

**Triệu chứng:** `800000 True` — và năm lần chạy liên tiếp đều như vậy trên máy soạn bài. Người viết kết luận: "code này an toàn, thử rồi mà".

**Vì sao sai:** `dem += 1` không phải một thao tác; nó là ba bước, và các bước của thread khác **xen** vào giữa được. Bộ lập lịch của CPython chỉ chuyển thread theo chu kỳ (`sys.getswitchinterval()` mặc định `0.005` s), nên cửa sổ xen kẽ hiếm khi mở đúng chỗ. Đã đo cùng logic nhưng có `time.sleep(0)` giữa ĐỌC và GHI: `20 081 / 20 000 / 20 086 / 20 098 / 20 072 / 20 002` cho kỳ vọng `80 000` — mất gần 60 000 phép tăng.

**Cách nghĩ để tự sửa:** chứng minh bằng **lịch trình** (bảng sáu bước ở mục 1.4) chứ không bằng lần chạy. Tiêu chí đúng: *bất biến "mỗi phép tăng được tính" phải giữ với mọi interleaving có thể*, tức khi có Lock chứ không khi may mắn.

---

### 3. Lock chỉ ở một phía — vẫn mất số như thường

```python
import threading
import time

KHOA = threading.Lock()
so = {"dem": 0}


def ben_co_khoa():
    for _ in range(20_000):
        with KHOA:
            tam = so["dem"]
            time.sleep(0)
            so["dem"] = tam + 1


def ben_khong_khoa():
    for _ in range(20_000):
        tam = so["dem"]
        time.sleep(0)
        so["dem"] = tam + 1


if __name__ == "__main__":
    may_moc = [threading.Thread(target=ben_co_khoa), threading.Thread(target=ben_khong_khoa)]
    for t in may_moc:
        t.start()
    for t in may_moc:
        t.join(timeout=60)
    print(so["dem"], so["dem"] == 40_000)
```

**Triệu chứng:** máy soạn bài chạy 7 lần, được `20070 / 20016 / 20044 / 20004 / 20080 / 20000 / 20016` trên kỳ vọng `40 000`. Không lần nào đúng.

**Vì sao sai:** Lock là **thỏa thuận**, không phải thuộc tính của dữ liệu. Nó chỉ biến các đoạn *cùng lấy một lock* thành tuần tự; một bên không lấy lock thì vẫn ĐỌC–GHI giữa hai dòng của bên kia.

**Cách nghĩ để tự sửa:** thay vì nhớ "chỗ nào cần lock", hãy đổi thiết kế để không phải nhớ: **gom mọi chạm vào dữ liệu chung vào một hàm** (hoặc một class) và đặt lock ngay trong hàm đó. Nếu không có đường vòng nào, không có chỗ nào để quên. Đây chính là câu hỏi của Bài 05: *ai đang sửa object mà không phải chủ của nó?*

---

### 4. `t1.join()` rồi dùng kết quả của `t2`

```python
import threading
import time

kq = []


def lam(n):
    time.sleep(0.05 * n)
    kq.append(n)


if __name__ == "__main__":
    a = threading.Thread(target=lam, args=(1,))
    b = threading.Thread(target=lam, args=(4,))
    a.start()
    b.start()
    a.join(timeout=5)
    print(list(kq), b.is_alive())        # [1] True
    b.join(timeout=5)
    print(list(kq), b.is_alive())        # [1, 4] False
```

**Triệu chứng:** program "đủ kết quả" khi chạy trên máy cá nhân, thiếu một dòng khi chạy trên máy có tải khác — vì `a.join()` **không liên quan gì tới `b`**.

**Vì sao sai:** `join()` là lời gọi của *từng* thread. Đã đo: ngay sau `a.join()`, `b.is_alive()` còn `True` và `kq` mới có `[1]`.

**Cách nghĩ để tự sửa:** giữ **danh sách** thread và lặp qua nó (đúng hình mẫu mục 1.3), hoặc thiết kế để không cần join tuần tự: mỗi task tự ghi kết quả vào `queue.Queue` và người chờ lấy đủ `n` kết quả (có timeout). Và đừng quên bước cuối: `print([t.is_alive() for t in danh_sách])` để biết mình thật sự đã chờ hết.

---

### 5. Quên `if __name__ == "__main__":` trên Windows — module chạy lại trong mỗi con

**Demo này cố ý không chạy đầy đủ**, vì dạng nguy hiểm nhất của nó (đặt lệnh spawn ở cấp module) sinh tiến trình lặp lại và chỉ dừng khi bạn can thiệp — không có lý do gì để đánh đổi một phút lấy một traceback. Phần dưới là hệ quả **đã đo** của cùng cơ chế, trong một ví dụ vô hại: một script có phần in ấn ở cấp module *và* một khối được guard ở cuối, khi tạo process trên Windows đã in lại toàn bộ phần cấp module **bảy lần** (bảy tiến trình con cùng import lại file đó).

**Vì sao sai:** với `spawn` — phương thức **duy nhất** trên Windows, đã đo `get_all_start_methods()` → `['spawn']` — con không phải bản sao memory của cha; nó là một Python mới phải **import lại module của bạn** để tìm hàm target. Tài liệu: *"Functionality within this package requires that the `__main__` module be importable by the children."* Mọi lệnh cấp module (kể cả `print`, đọc file, mở connection, và tệ nhất là `Process(...).start()`) sẽ chạy lại ở con.

**Cách nghĩ để tự sửa:** ba quy tắc machine-checkable, viết được thành test (Bài 11 Track 02): (1) mọi lệnh tạo process/pool nằm trong hàm được gọi từ khối `if __name__ == "__main__":`; (2) module chỉ có `import`, `def`, `class` và hằng số ở cấp trên cùng; (3) hàm `main()` gọi được mà không spawn ai, để import trong con là vô hại.

---

### 6. Target là `lambda` hoặc hàm định nghĩa trong `__main__`

```python
import pickle


def tao_ham_cuc_bo():
    def ham_con():
        return 1
    return ham_con


try:
    pickle.dumps(lambda: 1)                      # lambda o cap module
except Exception as e:
    print(type(e).__name__)                       # PicklingError
try:
    pickle.dumps(tao_ham_cuc_bo())               # ham dinh nghia trong ham khac
except Exception as e:
    print(type(e).__name__)                       # AttributeError
```

**Triệu chứng:** `PicklingError: Can't pickle <function <lambda> at 0x…>: attribute lookup <lambda> on __main__ failed`. Phần `0x…` **đổi mỗi lần chạy** — đừng chép nó vào tài liệu như một transcript.

**Vì sao sai:** để con biết phải chạy gì, cha phải **pickle** đối tượng target, và có ba hình thái thất bại khác nhau (đã đo cả ba):

1. **`lambda`** → không có tên để tra, cha raise `PicklingError` **trước khi** con kịp sinh ra.
2. **Hàm định nghĩa trong một hàm khác** → cha raise `AttributeError: Can't pickle local object 'tao_ham_cuc_bo.<locals>.ham_con'`. Vẫn là lỗi phía cha.
3. **Hàm định nghĩa ngay trong khối `if __name__ == "__main__":`** → độc hại nhất: cha **không** báo gì, vì hàm *có* tên và pickle được; con chết khi unpickle, vì khi import lại file dưới chế độ `__mp_main__` thì khối guard **không chạy lại** nên hàm đó không tồn tại:

```text
AttributeError: Can't get attribute 'ham_cuc_bo' on <module '__mp_main__' from '...'>
```

Cha chỉ thấy `p.exitcode == 1` sau `join()`. Ca 1 và 2 thì ngay lập tức; ca 3 im lặng — và cũng vì thế mà nó sống sót qua code review.

**Cách nghĩ để tự sửa:** target ở **cấp module**, tham số và kết quả phải pickle được. Và luôn đọc `exitcode` — "con không nói gì" có thể nghĩa là "con chết từ lâu".

---

### 7. Đem `Pool.map` về dùng như một cái ống xả kết quả khổng lồ

**Triệu chứng:** `bo.map(f, inputs)` chạy ngon với 1 000 input, chết ở 20 triệu input — mặc dù từng kết quả chỉ được dùng **một lần** để cộng dồn.

**Vì sao sai:** `map` **trả về một list chứa toàn bộ kết quả** trong RAM của cha. Đã đo: một list 200 000 số nguyên báo `1 600 056` byte (shallow) — chưa tính object bên trong. Bài 05 đã dạy bạn nhìn ra ranh giới vật hóa; đây là chính ranh giới đó, chỉ khác nó bị ẩn trong API.

**Cách nghĩ để tự sửa:** nếu phép gộp là kết hợp được (tổng, max, đếm), hãy cho **con gộp cục bộ** rồi trả về một kết quả nhỏ — chia input thành các phần lớn, mỗi phần trả một số. Không cần API mới cho bài này. Nếu bạn *thực sự* cần stream kết quả, cái tên cần tìm là `imap_unordered` — **nằm ngoài phạm vi bài này** (và đừng dùng nó chỉ để "cho nhẹ RAM" khi câu trả lời thật là "hãy gộp ở con").

---

### 8. Không đọc `exitcode`, rồi tin rằng "chạy xong = chạy đúng"

```python
import multiprocessing as mp


def con_loi():
    raise ValueError("loi ben con")


if __name__ == "__main__":
    p = mp.Process(target=con_loi)
    p.start()
    p.join(timeout=20)
    print(p.exitcode)                          # 1
```

**Triệu chứng:** program in "hoàn tất 4/4 việc" trong khi một worker đã chết; traceback của con nằm lẫn trong stderr (xem mục 2 của `2-vi-du-tong-hop.md` để thấy traceback ấy thật).

**Vì sao sai:** tài liệu định nghĩa `exitcode`: `None` khi chưa terminate, `0` khi `run()` về bình thường, `1` khi con có exception không bắt, giá trị âm khi bị tín hiệu. Cha **không** nhận exception của con — hai interpreter khác nhau.

**Cách nghĩ để tự sửa:** sau mỗi `join(timeout=...)`: kiểm `is_alive()` (hết giờ chưa) rồi kiểm `exitcode == 0` (chết thế nào). Hai dòng, nhưng đổi "chạy xong" thành "chạy đúng". Muốn con **trả kết quả** thay vì chết im lặng thì target phải `return` và bạn lấy kết quả qua pool — không phải qua biến chia sẻ.

---

### 9. "Process nhanh hơn thread" hoặc ngược lại, như một định luật

Bốn phép đo trên cùng máy (quan sát, không phải bảng chuẩn):

| Việc | Tuần tự | Thread | `Pool` |
|---|---:|---:|---:|
| 8 blocking I/O, mỗi việc 0,3 s | (không đo) | **0,30 s** | **1,55 s** |
| 8 việc CPU nhỏ (vòng 200 000) | **0,07 s** | (không đo riêng) | **0,87 s** |
| 8 việc CPU lớn (vòng 300 000 có nhân) | **0,16 s** | **0,16 s** | — |
| 16 việc CPU lớn | **0,45 s** | — | **0,35 s** |

**Triệu chứng:** áp `Pool` vào một chương trình I/O-bound và thấy **chậm hơn 5 lần**; hoặc áp thread vào CPU-bound và hỏi "sao không nhanh hơn".

**Vì sao sai:** mỗi mô hình có một loại phí khác nhau. Thread: chờ thì tốt (GIL được nhả trong lúc ngủ/I/O — trên CPython 3.11), tính thì không tăng tốc. Process: tính song song thật, nhưng **phí khởi động interpreter + pickle** trả **một lần mỗi worker**, không phụ thuộc việc to hay nhỏ — nên việc nhỏ bị phí nuốt (hàng `0,87 s` ở trên).

**Cách nghĩ để tự sửa:** đo trước khi đổi, và tách hai con số: **thời gian có ích** và **thời gian dựng rạp** (startup + serialize). Nếu rạp lớn hơn vở diễn, đừng thêm worker: gộp việc lại (batch) hoặc ở lại tuần tự. Không có câu trả lời vĩnh viễn cho "thread hay process" — chỉ có câu trả lời cho *workload này*.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
