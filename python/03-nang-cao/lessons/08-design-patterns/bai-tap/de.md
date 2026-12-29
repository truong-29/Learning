# Bài 08 — Bài tập

> Track: Nâng cao (Advanced) · Bài 08
> Độ khó: Dễ (Easy)

Năm bài chạm đúng một câu hỏi mỗi bài: cái gì là chiến lược, trigger của factory là gì, chỗ nào đang thừa hình thức, refactor nào là hợp lý, và một list callback thật sự làm gì. Không bài nào cần `abc`, `typing` hay `dataclass`. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Trigger của Strategy.** Đọc bốn đoạn và chọn đoạn nào **đã** là Strategy mà không cần thêm class nào:
   ```python
   # (a)
   def phi_van_chuyen(khoi_luong, don_gia):
       return khoi_luong * don_gia


   # (b)
   TIEN_ICH = {"giam": lambda g: g * 0.9, "cong": lambda g: g + 5_000}


   # (c)
   def tinh(phi, tien_ich):
       return tien_ich(phi)


   # (d)
   class TienIch:
       def __init__(self, ty_le):
           self.ty_le = ty_le

       def tinh(self, phi):
           return phi * self.ty_le
   ```
   - Xếp mỗi đoạn vào một bậc trong bảng mục 1.5 (hàm / dict hàm / class) và nói **điều kiện nào** đẩy nó lên bậc đó.
   - Đoạn nào là "nghi thức không người trả tiền"? Trả lời bằng cách chỉ ra state và số phép của nó, không bằng cảm giác.
   - Viết lại (d) sao cho còn đúng một dòng, và nêu **điều gì sẽ buộc bạn phải quay lại class**.

2. **Trigger của Factory.** Cho:
   ```python
   def lam_don(thu, so_luong, don_gia):
       if thu == "giam":
           return so_luong * don_gia * 0.9
       elif thu == "thuong":
           return so_luong * don_gia
       return None
   ```
   - Chỉ ra **hai** triệu chứng trong tám dòng đó mà mục 1.7 đã gọi tên (một ở nhánh, một ở dòng cuối).
   - Viết lại thành registry + `tao(thu, so_luong, don_gia)`, khóa hỏng raise exception có tên nghiệp vụ và giữ nguyên nhân bằng `from`. Chạy ba ca: `"thuong"`, `"giam"`, `"khong_co"` — in `type(e).__name__` và `type(e.__cause__).__name__` của ca thứ ba.
   - Trả lời: nếu thay `raise` bằng `return 0`, lỗi sẽ **nổ ở đâu** — hãy chỉ ra đúng dòng và đúng exception.

3. **Đếm callback, không đoán.** Cho:
   ```python
   lang = []
   log = []
   for i in range(4):
       lang.append(lambda v, i=i: log.append(i))
   ```
   - Không chạy: đoán `len(log)` và nội dung `log` sau khi chạy `for cb in lang: cb("x")`.
   - Chạy để kiểm. Ghi lại kết quả thật.
   - Trả lời: bỏ `i=i` đi thì `log` thành gì, và **vì sao** (đọc lại họ lỗi "capture lúc định nghĩa" của Bài 08 Track 02)? Đây là chỗ duy nhất bài này phải dùng một mảnh của decorator-land.
   - Trả lời: "N callback → N lần gọi" có phải do pattern bảo đảm, hay do chính vòng lặp của bạn? Chỉ ra dòng code chứng minh.

4. **Nhận ra over-engineering.** Bốn thiết kế được đề xuất cho cùng một module nhỏ:
   - (i) một `if/elif` theo chuỗi chọn cách tính phí → đề xuất: dict hàm;
   - (ii) một object cấu hình 4 trường chỉ chứa dữ liệu → đề xuất: Builder;
   - (iii) một hàm tra cứu `{"a": ham_a, "b": ham_b}` → đề xuất: Abstract Factory;
   - (iv) `DATA = []` ở cấp module, một chỗ ghi → đề xuất: Singleton class.
   - Với từng đề xuất: **ĐỒNG Ý** hay **TỪ CHỐI**, và mỗi câu trả lời phải chỉ ra được *vấn đề cụ thể nào biến mất* (hoặc không) — dùng mục 1.9.
   - Đề xuất nào mà **từ chối** nghĩa là "Python đã làm sẵn phần đó"? Nói rõ phần nào đã có sẵn.
   - Câu chốt: nếu bỏ cả bốn đề xuất, module mất gì — và con số nào (số dòng, số class, số chỗ phải sửa khi thêm lựa chọn) chứng minh điều đó?

5. **Read, rồi refactor nhỏ.** Cho:
   ```python
   CHEP = {
       "nhanh": lambda hop: hop * 1.4,
       "roi": lambda hop: hop * 1.1,
   }


   def tinh_phi(loai_van_chuyen, hop):
       return CHEP[loai_van_chuyen](hop)


   CHEP["het_hang"] = lambda hop: hop * 2.0
   print(tinh_phi("nhanh", 100_000), tinh_phi("roi", 100_000), tinh_phi("het_hang", 100_000))
   ```
   - Chạy và ghi lại ba con số. `tinh_phi` đổi gì khi thêm `"het_hang"`? (Đáp án là "không gì cả" — nhưng nói bằng **dòng code**.)
   - Thêm một cách tính dùng **state riêng** (ví dụ ngưỡng khối lượng) và ít nhất **hai phép** trên state đó. Khi nào bản class là đúng? Viết test nào để biết mình đã chọn đúng?
   - Trả lời: `CHEP` ở đây thuộc về ai? Ai được phép `CHEP[...] = ...`? Viết một câu docstring cho `tinh_phi` và một câu cho quyền sửa registry.
