# Bài 09 — Gợi ý hướng dẫn

> Track: Nâng cao (Advanced) · Bài 09

Trang này **không đưa đáp án**: không gợi ý nào viết sẵn `__get__`/`__set__` của bạn, không gợi ý nào nói thứ tự MRO của bài Khó 3, và không gợi ý nào chọn hộ bạn class hook nào. Mỗi gợi ý chỉ trả lại một câu hỏi và một số mục để đọc lại.

## Dễ

**Bài 1 — `len` nhìn vào đâu.**
- Tách đôi hai câu hỏi: "ai gọi" (cú pháp/builtin, hay chính bạn viết `d.__len__()`?) và "nó tra ở đâu".
- Ca đổi `type(d).__len__` thay đổi ba dòng vì một lý do duy nhất — tìm lý do đó rồi viết lại thành một câu, và nói luôn vì sao nó là kỹ thuật nguy hiểm.

**Bài 2 — Descriptor tối thiểu.**
- `__get__` của bạn hiện tại có phân biệt `obj` với `None` không? Trả lời bằng cách nhìn **thân hàm**, không bằng cách đoán ý người viết.
- Ghi một instance rồi đọc lại: lần đọc đó đi qua `__get__` hay qua instance dict? Đây chính là thang ưu tiên mục 1.4 — dùng nó chứ đừng nhớ nó.
- Muốn descriptor "thắng", thêm đúng một method của protocol. Đừng thêm cả bốn.

**Bài 3 — `__set_name__` chạy lúc nào.**
- Đếm số dòng in và đếm số **lần ghi** — hai số đó bằng nhau vì lý do gì?
- Câu hỏi thật của bài: nếu descriptor biết tên nó, thì class dùng nó cần lặp lại tên đó ở đâu nữa không?
- `sorted(p.__dict__)` cho bạn biết nơi dữ liệu **thực sự** nằm. So sánh với cái tên bạn gõ trong source — khác nhau bao nhiêu tiền tố?

**Bài 4 — `__getattr__` hay tra bình thường.**
- `hasattr` và `getattr(..., default)` chỉ tin vào **một** tín hiệu exception. Tín hiệu đó là gì, và `__getattr__` của bạn có phát ra nó không?
- Để chứng minh `__getattr__` không chạy cho `g.ten`: thêm một dòng in vào thân nó, rồi đọc `g.ten` và `g.khong_ai_biet`.
- Bảng hai cột: lập trước khi chạy, sửa sau khi chạy — phần bạn phải sửa chính là phần bài này dạy.

**Bài 5 — Bind hay không bind.**
- `type(...).__name__` là hai câu trả lời khác nhau cho hai biểu thức trông gần giống. Viết cả hai, đừng viết một.
- `__self__`/`__func__` tồn tại ở object nào? Trả lời rồi thì câu "self đến từ đâu" tự ngắn lại.
- Hai case gán (method / property) khác nhau vì property là data descriptor. Dùng đúng hai tầng của thang 1.4 để giải thích, không cần thêm chi tiết nào khác.

## Trung bình

**Bài 1 — `property`, dict của instance, và kẻ thắng.**
- Dự đoán bằng một câu: "tên này có descriptor với `__set__` không?" Nếu không chắc, đo `hasattr(type(h).r, "__set__")` — một dòng, và nó là bằng chứng chứ không phải cảm giác.
- Bảng bốn cột của bạn phải cho thấy **hai kết luận ngược nhau** giữa data và non-data. Nếu hai dòng giống nhau, bạn chưa ghi đúng cột "có `__set__` không".
- Câu "property tự bảo vệ" là cách nói sai ở đâu? Tìm method của protocol chịu trách nhiệm từ chối phép ghi.
- `repr` kiểm được gì và **không** kiểm được gì so với `hasattr(..., "__set__")`? Đây là chỗ bài này nối lại Bài 05 (đo shallow) bằng một nguyên tắc chung.

**Bài 2 — Method bị che, và bind đến từ đâu.**
- Hai dòng chứng minh (instance thay đổi / class nguyên vẹn) phải là hai **đọc** khác nhau, không phải hai lần đọc cùng một thứ.
- Sau khi gán lambda, còn `__self__` không? Đo. Rồi trả lời "ai là descriptor ở đây" bằng một câu chỉ mặt object.
- Property: cùng một hành động, số phận khác nhau. Viết câu trả lời mà **không** dùng từ "khác nhau về bản chất" — phải chỉ ra tầng nào thắng tầng nào.
- Test stub của bạn có đứng vững khi method thành `classmethod` không? Kiểm bằng chạy, không bằng lập luận — và nếu nó đổ, nói nó đổ vì điều gì.

**Bài 3 — MRO, `super()`, và kẻ bị nhảy qua.**
- Viết MRO **trước** khi chạy. Nếu chuỗi in ra khác thứ tự MRO, một trong hai cái bạn đã đoán sai — chỉ ra cái nào và vì sao.
- Ca "gọi tường minh": đếm số dòng in. Con số đó là bằng chứng duy nhất bạn cần cho câu "class nào bị bỏ".
- Hai chuyện phải tách: MRO (danh sách, không đổi) và hành vi khởi tạo (chuỗi gọi, đổi). Một câu cho mỗi chuyện.
- Bốn mixin: bạn cần hai điều kiện cho **mỗi** `__init__`. Viết chúng thành hai mệnh đề ngắn, rồi để code tự trả lời bằng cách đếm.

## Khó

**Bài 1 — Descriptor có chủ đích.**
- Năm ca đo: hãy ghi **một cột kỳ vọng** và **một cột thực đo**. Cột nào bạn phải sửa chính là chỗ mô hình của bạn chưa đủ.
- Ca "ghi thẳng vào `__dict__`": nói rõ cái gì **không** bị chặn, và vì sao việc đó vẫn khiến dữ liệu của bạn vô hình với người đọc. Đừng kết luận "descriptor vô dụng" hay "an toàn tuyệt đối" — cả hai đều quá xa số liệu.
- `__set_name__`: nếu đổi tên thuộc tính mà phải sửa thêm một chỗ nữa, thiết kế của bạn còn hardcode ở đâu?
- Câu `del`: bạn không định nghĩa `__delete__` thì chuyện gì xảy ra — đo, đừng đoán. Rồi so với `__slots__`: cùng một tình huống, số phận có giống không?

**Bài 2 — `__getattribute__`: ba phiên bản, số phận khác nhau.**
- V1/V2/V3 khác nhau ở **một** quyết định: ai thực hiện lần tra cứu tiếp theo. Chỉ ra dòng đó ở mỗi bản.
- RecursionError không phải "bug nhỏ": nó là bằng chứng cho thấy bạn đã đứng **trước** mọi thứ. Giải thích bằng một câu về tính vô điều kiện của hook này.
- Bảng kết luận: một cột "còn machinery descriptor", một cột "còn `__getattr__` fallback". Bản nào thắng cả hai cột, và vì sao?
- Phép đếm của bạn có tính cả `self.x` trong method không? Đo bằng một con số. Con số đó nói gì về chi phí của "log mọi truy cập"?
- Câu cuối: nếu `__getattr__` đã giải quyết được "tên chưa tồn tại", thì `__getattribute__` còn lại để làm gì — và khi nào nó là **quyết định sai**?

**Bài 3 — Chọn đúng trong ba class hook.**
- Mỗi nhu cầu có một câu hỏi phân loại: "ai cần biết"? (cả họ / một class / quy trình tạo class). Trả lời câu đó trước khi mở tài liệu metaclass.
- Hai phép đo bắt buộc: thứ tự in (chứng minh *lúc chạy*), và một class vi phạm chứng minh *ai bị bắt buộc*.
- Câu phản-biện N3: `__init_subclass__` không thấy những gì? Liệt kê đúng những cái nó không nhận, đừng kể chung chung.
- Xung đột metaclass: sau khi đo `TypeError`, trả lời "ai phải đổi" bằng một câu — và nói khi nào quyết định đó nên được đưa ra.
- Phần khó nhất: bản `__init_subclass__` cho N1 phải **ngắn hơn** và **cùng hành vi lỗi**. Đo bằng một class vi phạm chạy trên cả hai bản.
