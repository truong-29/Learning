# Bài 08 — Bài tập

> Track: Nâng cao (Advanced) · Bài 08
> Độ khó: Trung bình (Medium)

Ba bài yêu cầu bạn **chọn bậc** cho một hình dạng việc có thật, rồi bảo vệ lựa chọn bằng code chạy được và bằng một bất biến kiểm được — không bằng tên pattern. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Ba bậc của cùng một bài toán.** Cho module tính phí vận chuyển:

   | Nhu cầu | Chi tiết |
   |---|---|
   | N1 | một mức phụ phí cố định theo khu vực: `nội_ô` +8.000, `ngoại_ô` +15.000 |
   | N2 | ba cách tính giảm giá: `thường`, `bac_thang`, `khach_si`, mỗi cách một phép, không state |
   | N3 | `GiamGiaTheoNgach`: giữ `ty_le` + `ngach`, có `gia(goc)` **và** `mo_ta()` |

   - Viết **một hàm** `tinh_phi(chinh_sach, phi_goc)` dùng được cho **cả ba** nhu cầu mà không đổi một dòng nào — tức chọn hợp đồng gọi chung. Ghi hợp đồng đó thành **một dòng docstring**.
   - Với mỗi nhu cầu, chọn bậc (hàm / dict hàm / class) và nói **điều kiện nào** trong mục 1.5 quyết định. N2 và N3 chỉ khác nhau ở một đặc điểm — chỉ ra đúng đặc điểm đó.
   - Thêm N4: "mỗi khách hàng tích lũy điểm, đổi điểm thành phần giảm giá, và cần biết còn bao nhiêu điểm". Bậc nào? Vì sao **không phải** vì "đến lúc cần class rồi"?
   - Kiểm bằng bất biến, không kiểm bằng cảm giác: với mỗi chiến lược, `tinh_phi` phải trả cùng loại kết quả (số, `float` hoặc `int` đều là số — nhưng `None` thì không). Viết một vòng lặp kiểm điều đó trên dict của N2.
   - Câu phản biện: nếu ai đó viết `isinstance(chinh_sach, ...)` trong `tinh_phi`, design đã hỏng ở bước nào và bạn sẽ **sửa bằng cách nào khác** thêm một `elif`?

2. **Factory sạch, từ khóa hỏng đến hành vi có chủ đích.** Cho:
   ```python
   LOAI = {"text": str, "danh_sach": list, "tuple": tuple}


   def tao(loai, gia_tri):
       return LOAI.get(loai, lambda x: None)(gia_tri)
   ```
   - Chạy ba ca `"text"`, `"khong_co"`, `""`. Máy soạn bài: hai ca đầu cho `'x'` và `None`, ca ba cũng `None`. Chỉ ra **điều sai về mặt hợp đồng** mà kết quả chạy không tự báo.
   - Sửa thành: khóa hợp lệ → object dùng được; khóa không hợp lệ → **một exception có tên nghiệp vụ** (`LoaiKhongTonTai`) với `__cause__` còn nguyên `KeyError`, và thông điệp nêu cả khóa bị từ chối. Viết lại `tao` theo hướng đó, rồi in `type(e).__name__`, `str(e)`, `type(e.__cause__).__name__`.
   - Registry giờ là state cấp module. Thiết kế **hai** cách để test chạy độc lập mà không đụng kho chung (gợi ý: một cách đổi *cách truyền*, một cách đổi *phạm vi của kho*) — nói cái giá của từng cách bằng một câu.
   - Thêm một loại mới **bằng registry duy nhất**, không sửa `tao`. Sau đó chứng minh: gọi `tao` với loại mới, và chỉ ra dòng code của `tao` đã không đổi.
   - Câu chốt: khi nào `tao(loai, gia_tri)` **nên** nhận cả registry như tham số, thay vì đọc kho module? Trả lời bằng một tình huống cụ thể, không bằng nguyên tắc chung.

3. **Hợp đồng của một list callback.** Cho:
   ```python
   class LangNghe:
       def __init__(self):
           self.callbacks = []

       def dang_ky(self, cb):
           self.callbacks.append(cb)

       def bao(self, vu_kien):
           for cb in self.callbacks:
               cb(vu_kien)
   ```
   - Viết **bốn** test (code hoặc mô tả kiểm được) cho bốn câu sau: (a) N callback → đúng N lần gọi; (b) mỗi callback nhận đúng tham số; (c) thứ tự gọi = thứ tự đăng ký; (d) một callback raise thì notify raise.
   - Với test (d), máy soạn bài cho thấy callback **sau** callback hỏng **không** chạy. Hãy phát biểu hành vi đó thành **một câu hợp đồng** trong docstring của `bao`, và nêu một tình huống thật mà hợp đồng đó làm bạn mất dữ liệu.
   - Đổi policy thành "mọi callback lành đều phải chạy". Chỉ sửa `bao`, và **không được** để mất dấu subscriber hỏng. Nói rõ bạn đổi gì trong docstring; đó là lúc nào hợp đồng đổi chứ không phải code đổi.
   - Thêm test (e): một callback đăng ký thêm callback khác **trong lúc** `bao` đang chạy. Bạn đã đo ở Lỗi thường gặp số 6 — kết quả thật là gì, và bạn chọn giữ nguyên hợp đồng "cấm" hay đổi sang duyệt bản chụp? Bảo vệ bằng **một bất biến** kiểm được bằng test.
   - Không được dùng: `set` cho tập callback, `weakref`, `logging` — nói vì sao mỗi cái đều là **một quyết định hợp đồng** chứ không phải một cải tiến kỹ thuật.
