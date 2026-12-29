# Bài 09 — Bài tập

> Track: Nâng cao (Advanced) · Bài 09
> Độ khó: Khó (Hard)

Ba bài yêu cầu bạn **xây dựng có kiểm soát**: một descriptor mà hành vi của nó bạn giải thích được từng tầng, một `__getattribute__` không tự giết mình, và một quyết định chọn đúng trong ba class hook. Không bài nào là đố "đoán output để in ra"; mọi kết luận phải kèm phép đo. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Descriptor có chủ đích.** Viết một descriptor data (có `__set__`) tên `QuyTac`, với **ba** hợp đồng cùng lúc:
   - từ chối giá trị không phải `str` (kèm `TypeError` nêu tên thuộc tính);
   - lưu bản đã `strip()`;
   - cho phép đọc **qua class** mà không raise (trả về một mô tả, không raise).
   - Dùng nó trên hai thuộc tính của cùng một class. Đo và ghi lại **năm** ca: đọc qua instance, đọc qua class, ghi hợp lệ, ghi sai kiểu, và ghi thẳng vào `__dict__` của instance bằng tên thuộc tính.
   - Câu then chốt: ca thứ năm cho kết quả gì và **nó nói gì về tính không-thể-vòng-qua** của descriptor của bạn? Viết một câu trả lời mà người đọc không cần chạy code vẫn hiểu được điều gì đang bị chặn và điều gì **không** bị chặn.
   - Thêm `__set_name__` để descriptor tự sinh khóa lưu (không hardcode tên). Sau đó: vì sao **đổi tên thuộc tính trong source** không cần sửa thêm chỗ nào? Chứng minh bằng một lần chạy.
   - Phần khó nhất: descriptor của bạn có thể bị qua mặt bởi `del obj.<tên>` không? Đo. Nếu không định nghĩa `__delete__`, chuyện gì xảy ra — và `__slots__` (Bài 05, và mục 1.5 bài này) có cùng điểm mù đó không?

2. **`__getattribute__`: ba phiên bản, số phận khác nhau.** Cho nhu cầu: "mọi lần đọc thuộc tính của object đều được đếm, và đọc tên chưa tồn tại trả `None` thay vì raise".
   - Viết **ba** phiên bản của cùng một class: (V1) `__getattr__` fallback; (V2) `__getattribute__` gọi `object.__getattribute__(self, name)` rồi mới xử lý; (V3) `__getattribute__` đọc `self.__dict__.get(name)` (kèm `try/except AttributeError` quanh `self.__dict__` nếu bạn nghĩ nó cần).
   - Với mỗi phiên bản, chạy **bốn** phép đo: đọc thuộc tính có thật; đọc tên không có; gán rồi đọc lại; và đọc một thuộc tính là **property**. Máy soạn bài: V3 raise `RecursionError` ngay ở phép đầu tiên nếu thân nó chạm vào `self.__dict__` (đọc `self.` cũng là một lần tra cứu) — kiểm định điều đó bằng chạy thật chứ không bằng đọc lại mục 1.7.
   - Lập bảng so sánh **hai** cột kết luận: phiên bản nào giữ được machinery descriptor/property, phiên bản nào không, và vì sao. Chỉ ra **dòng code cụ thể** tạo ra khác biệt.
   - Phiên bản thắng: chứng minh "đếm" hoạt động đúng bằng hai con số đo được (không phải bằng cách nhìn code). Nói rõ phép đếm của bạn có đếm cả những truy cập **nội bộ** (self.x trong method) không, và điều đó có nghĩa gì về chi phí.
   - Câu thiết kế: sau ba phiên bản trên, bạn còn lý do gì để viết `__getattribute__`? Nêu một lý do **chính đáng** và một kiểu dùng mà bài này khuyên bỏ (mục 1.7 đã nêu vì sao "chặn mọi thứ" thường hỏng một cách im lặng).

3. **Chọn đúng trong ba class hook.** Ba nhu cầu, cùng một họ class:
   - **N1**: mọi plugin kế thừa `Plugin` phải khai báo `ten_plugin`, và vi phạm phải nổ ngay lúc định nghĩa class.
   - **N2**: đúng **một** class cụ thể cần thêm thuộc tính `so_dong` (đếm số dòng source của chính nó — chỉ cần một con số giả định để test).
   - **N3**: mọi class trong họ phải đi qua **cùng một pipeline** khi được tạo: inject `ten_inh`, validate rằng class có docstring, và đăng ký vào `DANH_BA` — và bạn cần đọc `namespace` lúc tạo để quyết định.
   - Gán cho mỗi nhu cầu một trong ba công cụ (`__init_subclass__`, class decorator, metaclass), rồi **bảo vệ bằng hai phép đo**: (i) nó chạy lúc nào (chứng minh bằng thứ tự in), (ii) nó buộc ai phải biết gì (chứng minh bằng một class vi phạm và exception nó nhận).
   - Phản-biện chính bạn: với N3, nếu bỏ metaclass mà chỉ dùng `__init_subclass__` + decorator, bạn **mất** đúng bao nhiêu bước? Liệt kê các bước mà `__init_subclass__` không thấy (gợi ý: nó chỉ chạy khi có subclass, và không nhận namespace).
   - Kiểm tra xung đột: tạo hai họ class dùng hai metaclass khác nhau rồi kế thừa chéo. Máy soạn bài: `TypeError: metaclass conflict`. Viết một câu nói **ai** phải đổi để sửa, và vì sao quyết định đó nên được đưa ra trước khi viết metaclass đầu tiên.
   - Phần khó nhất (chấm cao nhất): bạn vừa dạy một học viên dùng metaclass cho N1. Hãy viết **đoạn code `__init_subclass__`** tương đương cho N1, kèm một câu so sánh số dòng và số nơi phải biết-cơ-chế giữa hai bản.
