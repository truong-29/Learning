# Bài 03 — Lỗi thường gặp

> Track: Trung cấp (Intermediate) · Bài 03

## ⚠️ Lỗi thường gặp

Đoạn đánh dấu ❌ là đoạn **cố ý sai** để bạn đọc triệu chứng. Đoạn đánh dấu 🔧 là đoạn **đúng cú pháp nhưng sai thiết kế** — chạy được, và đó chính là lý do nó nguy hiểm.

---

### 1. `except Exception:` quá rộng nuốt luôn lỗi lập trình

**Triệu chứng:** chương trình không bao giờ sập, nhưng kết quả sai, và bạn không tìm ra nguồn sai.

```python
# 🔧 Sai thiết kế: hàm này lẽ ra chỉ lo divide-by-zero
def tinh_trung_binh(danh_sach):
    try:
        return sum(danh_sach) / len(danh_sach)
    except Exception:
        return 0

print(tinh_trung_binh([1, 2, 3]))   # 2.0
print(tinh_trung_binh("abc"))       # 0  — đáng lẽ là TypeError chỉ ra bạn đưa sai kiểu
```

**Vì sao sai:** `Exception` là tổ của **mọi** lỗi thường, nên nó ăn cả `TypeError`, `NameError`, `AttributeError` — tức là ăn cả lỗi bạn **gõ sai**. Trả về `0` khiến "dữ liệu thật bằng 0" và "có lỗi xảy ra" trở nên không phân biệt được.

**Cách nghĩ để tự sửa:** liệt kê những lỗi bạn **thực sự thấy** ở khối `try` (chạy thử để lấy `type(e).__name__`), rồi bắt đúng từng lớp đó. Nếu có một nhánh "lỗi bất ngờ", hãy để nó ném tiếp hoặc ít nhất log tên lỗi ra.

---

### 2. Viết `except` cha trước `except` con

**Triệu chứng:** nhánh dưới không bao giờ chạy, dù bạn đã viết rất cẩn thận.

```python
def mo(ten):
    try:
        open(ten)
    except Exception:            # cha — khớp trước
        return "lo khong xac dinh"
    except FileNotFoundError:    # con — vĩnh viễn không tới
        return "khong co file"

print(mo("khong_ton_tai.txt"))   # 'lo khong xac dinh'
```

**Vì sao sai:** Python dừng ở nhánh **đầu tiên khớp**, và `FileNotFoundError` cũng là `Exception`.

**Cách nghĩ để tự sửa:** đọc các nhánh từ trên xuống và tự hỏi "nhánh này có bao gồm nhánh dưới không?" Nếu có, đảo thứ tự: cụ thể lên trước.

---

### 3. `except:` không ghi lớp lỗi

**Triệu chứng:** `Ctrl+C` không dừng được chương trình nữa.

```python
# ❌ Cố ý sai: bắt cả KeyboardInterrupt/SystemExit
# while True:
#     try:
#         lam_viec()
#     except:
#         pass
```

**Vì sao sai:** không có lớp lỗi nghĩa là bắt **mọi thứ**, kể cả `BaseException` — tín hiệu người dùng yêu cầu dừng.

**Cách nghĩ để tự sửa:** không bao giờ viết `except:` trần. Muốn rộng thì `except Exception:` (và vẫn nên log). Muốn hẹp thì nêu rõ lớp.

---

### 4. Log lỗi rồi **quên ném tiếp**

**Triệu chứng:** log có dòng "loi xay ra", nhưng caller phía trên lại chạy nhánh "thành công".

*Mảnh code trích từ ngữ cảnh lớn hơn (`doc_file` là hàm đọc file ở nơi khác định nghĩa) — minh họa hình dạng hàm, **không chạy độc lập**.*

```python
def tai_cau_hinh(ten):
    try:
        return doc_file(ten)
    except FileNotFoundError as e:
        print("loi:", e)      # chỉ ghi, không xử lý được gì
        # ❌ Cố ý sai: thiếu `raise`, hàm rơi xuống và trả về None
```

**Vì sao sai:** sau khối `except`, hàm tiếp tục như thể mọi chuyện ổn và trả về `None`. Caller nhận `None`, rồi crash ở một nơi **khác xa** nguyên nhân.

**Cách nghĩ để tự sửa:** kết thúc mỗi nhánh bắt lỗi bằng một trong ba lựa chọn rõ ràng: **xử lý xong** (trả giá trị có nghĩa), **ném lại** (`raise`), hoặc **dịch sang lỗi khác** (`raise ... from e`). Không có lựa chọn thứ tư là "im lặng rơi xuống".

---

### 5. Mất nguyên nhân khi đổi loại lỗi

**Triệu chứng:** traceback in ra hai khối lỗi nhưng bạn không chắc cái nào gây ra cái nào; khi đọc kỹ thấy dòng `During handling of the above exception, another exception occurred`.

```python
def lay(key, bang):
    try:
        return bang[key]
    except KeyError:
        # ❌ Cố ý sai: thiếu `from` → quan hệ nhân quả chỉ là suy đoán
        raise ValueError(f"Khong tim thay {key}")

# so với bản đúng:
def lay_dung(key, bang):
    try:
        return bang[key]
    except KeyError as e:
        raise ValueError(f"Khong tim thay {key}") from e
```

**Vì sao sai:** Python vẫn *biết* lỗi cũ (nó giữ trong `__context__`), nên traceback in "During handling…" — câu chữ mang nghĩa "hai lỗi tình cờ chồng nhau", không phải "lỗi này **do** lỗi kia". Khi lỗi mới **có chủ đích** thay thế lỗi cũ, phải nói rõ bằng `from`.

**Cách nghĩ để tự sửa:** nếu bạn đang "dịch" lỗi kỹ thuật sang lỗi nghiệp vụ → dùng `from e`. Nếu bạn muốn ẩn chi tiết nội bộ → dùng `from None`. Nếu bạn không chủ động đổi lỗi → đừng viết `raise` mới.

---

### 6. Trả giá trị "an toàn" giống hệt dữ liệu hợp lệ

**Triệu chứng:** báo cáo có những con số 0 khó hiểu, hoặc thiếu bản ghi mà không ai bị cảnh báo.

```python
# 🔧 Sai thiết kế: 0 vừa là "không có đơn" vừa là "lỗi"
du_lieu = {"An": 3, "Binh": 0}

def tong_don_hang(khach):
    try:
        return du_lieu[khach]
    except KeyError:
        return 0

print(tong_don_hang("Binh"), tong_don_hang("Chi"))   # 0 0 — hai ý nghĩa khác nhau, cùng một kết quả
```

**Vì sao sai:** bạn đã nhập hai trạng thái khác nhau vào cùng một giá trị. Người đọc không thể biết `0` là số liệu thật hay là lỗi bị che.

**Cách nghĩ để tự sửa:** chọn một cách biểu thị "không có dữ liệu" **không thể nhầm** với dữ liệu — trả `None` rồi kiểm tra ở nơi dùng, hoặc ném lỗi có tên rõ (`LoiKhachHang(khach)`). Đâu là lựa chọn tốt hơn tùy việc: nếu thiếu dữ liệu là **bình thường** → `None`; nếu thiếu là **bất thường** → lỗi.

---

### 7. Dùng một lớp lỗi chung cho mọi vấn đề

**Triệu chứng:** caller chỉ còn một cách xử lý duy nhất, hoặc phải đoán loại lỗi bằng cách đọc chuỗi thông báo.

```python
# 🔧 Sai thiết kế: mọi sự cố đều là Exception trần
def xu_ly(dong):
    if "," not in dong:
        raise Exception("sai")
    try:
        ten, gia = dong.split(",")
    except Exception:
        raise Exception("sai")
```

**Vì sao sai:** chuỗi `"sai"` không mang thông tin, và `Exception` trần khiến người gọi **không thể** viết `except` khác nhau cho từng tình huống.

**Cách nghĩ để tự sửa:** mỗi họ vấn đề một lớp riêng (`LoiDinhDang`, `LoGiaTri`), thông báo chứa **ngữ cảnh** (số dòng, nội dung gốc, tên trường). Khi đó caller bắt theo lớp, và log tự nó đủ để điều tra.

---

### 8. Đặt code không liên quan vào `try`

**Triệu chứng:** bạn định bắt `KeyError` của việc đọc dữ liệu, nhưng nhánh `except` lại chạy vì **một dòng khác** trong `try` cũng gây `KeyError`.

```python
du_lieu = {"Chanh": "kho A", "Tao": "kho C"}
danh_ba = {"kho A": "ke 1"}

# ❌ Cố ý sai: phần việc "sau khi đọc được" nằm chung trong try
def lay(key):
    try:
        ten_kho = du_lieu[key]        # KeyError ở đây: ĐÚNG là thứ ta muốn bắt
        print(danh_ba[ten_kho])       # KeyError ở đây: chuyện KHÁC, cũng bị bắt nhầm
        return ten_kho
    except KeyError:
        return None

print(lay("Chanh"))   # in 'ke 1', trả về 'kho A' — đúng
print(lay("Tao"))     # trả None — DÙ 'Tao' có tồn tại
print(lay("Oc"))      # trả None — 'Oc' thật sự không có
```

Chú ý dòng `lay("Tao")`: dữ liệu **có tồn tại**, chỉ chỗ chứa nó bị thiếu trong `danh_ba`, nhưng kết quả vẫn là `None` giống hệt trường hợp "không có key". Hai tình huống khác nhau đã bị gộp làm một.

**Vì sao sai:** `except` bắt theo **khối**, không theo **dòng**. Mọi `KeyError` phát sinh bên trong `try` — kể cả từ việc bạn vừa làm sau khi đọc thành công — đều rơi vào cùng một nhánh, nên bạn mất khả năng phân biệt "không có dữ liệu" và "có dữ liệu nhưng xử lý tiếp bị sai".

**Cách nghĩ để tự sửa:** giữ trong `try` **đúng phần có thể lỗi** mà bạn đã lường trước; chuyển phần việc "chỉ làm khi thành công" xuống `else`:

```python
# ✅ Bản sửa: else tách riêng phần xử lý sau khi đọc thành công
du_lieu = {"Chanh": "kho A", "Tao": "kho C"}
danh_ba = {"kho A": "ke 1"}

def lay_dung(key):
    try:
        ten_kho = du_lieu[key]
    except KeyError:
        return None
    else:
        print(danh_ba[ten_kho])
        return ten_kho
```

Bây giờ `KeyError` của `danh_ba` không còn bị che — nó đi lên và chỉ ra đúng dòng hỏng.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Bài tập Dễ](bai-tap/de.md)
