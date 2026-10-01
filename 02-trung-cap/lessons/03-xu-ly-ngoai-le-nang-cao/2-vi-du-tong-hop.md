# Bài 03 — Ví dụ minh họa tổng hợp

> Track: Trung cấp (Intermediate) · Bài 03

## 💡 Ví dụ minh họa tổng hợp

Chương trình nạp bảng giá từ các dòng văn bản (giống nội dung lấy ra từ file), **validate từng dòng**, và báo cáo lỗi theo **từng loại nguyên nhân** thay vì gộp chung.

```python
class LoiNhap(Exception):
    """Mọi lỗi dữ liệu đầu vào của chương trình bảng giá."""

class LoiDinhDang(LoiNhap):
    """Dòng không tách được thành ten,gia."""

class LoGiaTri(LoiDinhDang):
    """Đúng định dạng nhưng giá trị sai."""


def nap_mot_dong(dong, so_thu_tu):
    try:
        ten, gia = dong.split(",")
    except ValueError as loi_goc:
        # Định dạng sai: dịch sang lỗi nghiệp vụ, GIỮ nguyên nhân bằng `from`
        raise LoiDinhDang(f"dong {so_thu_tu} khong co dau phay: {dong!r}") from loi_goc
    try:
        gia_so = float(gia)
    except ValueError as loi_goc:
        raise LoGiaTri(f"dong {so_thu_tu}: '{gia}' khong phai so") from loi_goc
    if gia_so < 0:
        raise LoGiaTri(f"dong {so_thu_tu}: gia am {gia_so}")
    return ten.strip(), gia_so


def nap_bang_gia(danh_sach_dong):
    gia = {}
    loi = []
    cho_tu_ngu = 0

    for thu_tu, dong in enumerate(danh_sach_dong, start=1):
        try:
            ten, gia_tri = nap_mot_dong(dong, thu_tu)
        except LoGiaTri as e:
            loi.append(("gia tri", str(e)))
            continue
        except LoiDinhDang as e:      # LoGiaTri la con, bat o tren truoc
            loi.append(("dinh dang", str(e)))
            continue
        else:
            gia[ten] = gia_tri
            cho_tu_ngu += 1
        finally:
            if thu_tu % 500 == 0:
                print(f"da xu ly {thu_tu} dong")

    return gia, loi, cho_tu_ngu


dong_dau_vao = [
    "Ao,120000",       # hop le
    "Quan ao 2",      # khong dau phay -> LoiDinhDang
    "Giay,abc",       # gia khong phai so -> LoGiaTri
    "Tat,-500",       # gia am -> LoGiaTri
    "Val  ,  99000",  # hop le (ten co khoang trang)
]

bang_gia, danh_sach_loi, so_dong_hop_le = nap_bang_gia(dong_dau_vao)

print(bang_gia)
# {'Ao': 120000.0, 'Val': 99000.0}
print(so_dong_hop_le)      # 2
print(len(danh_sach_loi))  # 3

for loai, thong_bao in danh_sach_loi:
    print(f"  [{loai}] {thong_bao}")
#   [dinh dang] dong 2 khong co dau phay: 'Quan ao 2'
#   [gia tri] dong 3: 'abc' khong phai so
#   [gia tri] dong 4: gia am -500.0

# Người gọi cấp trên chỉ cần bắt lớp gốc là gom được mọi lỗi nhập liệu
try:
    nap_mot_dong("Bad line", 1)
except LoiNhap as e:
    print(type(e).__name__, "->", e)
    print("nguyên nhân:", type(e.__cause__).__name__)
# LoiDinhDang -> dong 1 khong co dau phay: 'Bad line'
# nguyên nhân: ValueError
```

Giải thích:

- **Ba lớp lỗi xếp thành chuỗi** `LoiNhap → LoiDinhDang → LoGiaTri`. Vì `LoGiaTri` là con của `LoiDinhDang`, nếu viết `except LoiDinhDang:` trước thì nó **nuốt luôn** cả lỗi giá trị. Trong `nap_bang_gia`, nhánh cụ thể hơn (`LoGiaTri`) được đặt **trên** — đó là mục 1.3 áp dụng thật.
- `nap_mot_dong` **không** âm thầm trả về `None` khi dữ liệu sai. Nó ném lỗi có ngữ cảnh (số dòng, nội dung gốc). Người gọi quyết định: bỏ qua, ghi sổ, hay dừng — thay vì bị mất thông tin ngay tại chỗ phát hiện.
- Hai chỗ "dịch" lỗi kỹ thuật sang lỗi nghiệp vụ đều dùng `raise ... from loi_goc`, nên `e.__cause__` **thật sự** còn giữ lỗi `ValueError` gốc (xem đoạn in "nguyên nhân: ValueError" ở cuối). Không có `from` thì vẫn còn `__context__`, nhưng quan hệ nhân quả sẽ không còn tường minh — xem mục 1.5.
- Khối `else` của vòng lặp chạy **chỉ khi không có lỗi**, nên việc gán `gia[ten]` không bị lẫn với việc xử lý lỗi.
- Hai `except` dùng `continue`, vì vậy dòng hỏng **không làm dừng** cả đợt nạp — nhưng vẫn được ghi lại để báo cáo.
- `finally` ở đây chỉ để minh họa tiến trình dài; nó chạy trong **mọi** nhánh, kể cả nhánh có `continue`.
- Người gọi bên ngoài chỉ cần `except LoiNhap` là gom được **mọi** lỗi nhập liệu, mà `type(e).__name__` vẫn cho biết đúng loại cụ thể.

Chỗ để bạn tự khai thác thêm:

- `LoGiaTri` kế thừa `LoiDinhDang` chứ không kế thẳng `LoiNhap`. Nếu bạn muốn "giá trị sai" **không** bị coi là "sai định dạng", hãy đổi lại cây thừa kế — rồi dự đoán khối `except` nào trong `nap_bang_gia` phải đổi thứ tự.
- `enumerate(danh_sach_dong, start=1)` cho số dòng bắt đầu từ 1 như người đọc file vẫn thấy.

---

⬅️ Quay lại [Mục lục bài](README.md) · ➡️ Tiếp theo: [Lỗi thường gặp](3-loi-thuong-gap.md)
