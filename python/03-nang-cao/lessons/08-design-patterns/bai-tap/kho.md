# Bài 08 — Bài tập

> Track: Nâng cao (Advanced) · Bài 08
> Độ khó: Khó (Hard)

Ba bài chấm **lập luận thiết kế có bằng chứng**: bạn phải chỉ ra được dòng code nào không đổi, hợp đồng nào đang dựa vào cái gì, và cái giá cụ thể của mỗi phương án. Hard **không** có nghĩa là viết nhiều class — Hard ở đây nghĩa là bỏ được hình thức mà vẫn giữ được tính mở. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Mở để thêm, đóng để sửa — bằng số dòng.** Cho module tính cước:
   ```python
   def cuoc(the_loai, gio, km):
       if the_loai == "xe_du_lich":
           return 12_000 + gio * 40_000 + km * 15_000
       elif the_loai == "xe_thuong":
           return 10_000 + gio * 30_000 + km * 12_000
       elif the_loai == "giao_hang":
           return 8_000 + km * 10_000
       raise ValueError("loai hong")
   ```
   - Tái cấu trúc để **thêm loại thứ năm** chỉ bằng một entry, không sửa thân `cuoc`. Ghi **hợp đồng gọi** thành một dòng, và chứng minh bằng chạy: in kết quả của bốn loại cũ **trước và sau** refactor, khẳng định giống hệt nhau (đây là bất biến, không phải cảm giác).
   - Giờ thêm một nhu cầu thật: loại `"lien_tinh"` cần **biết** tổng km đã đi trong chuyến để tính bậc thang, và cần một hàm `bao_gia()` cho khách. Bậc nào (mục 1.5)? Vì sao **đổi nhu cầu** chứ không phải "thêm nếu" mới là thứ buộc bạn đổi bậc?
   - Kiểm "không sửa caller" bằng **cơ học**, không bằng lời hứa: liệt kê chính xác những dòng bạn đã đổi ở bản cuối, và đối chiếu với số dòng đổi khi chỉ thêm một loại.
   - Câu bẫy: nếu `cuoc` phải hỗ trợ cả "mỗi loại có bảng giá riêng đọc từ file", refactor nào là **đúng**, và refactor nào chỉ là `isinstance` đội lốt registry? Chỉ ra dấu hiệu nhận dạng trong code của chính bạn.
   - Phần khó nhất: đề xuất này có bị mục 1.9 liệt kê là **over-engineering** không — nếu bạn dựng một class cha trừu tượng + `abstractmethod` cho bốn công thức? Bảo vệ bằng đúng một câu về *state* và *số phép*.

2. **Hai phương án đều đúng, một cái đáng hơn.** Cùng nhu cầu: "bốn chỗ trong app cần biết một đơn hàng vừa đổi trạng thái".
   - **P1**: mỗi chỗ gọi thẳng hàm của chỗ kế tiếp (chain thủ công).
   - **P2**: `LangNghe` với list callback như Bài tập Trung bình 3.
   - Viết **cả hai** ở mức tối giản (mỗi cái ≤ 15 dòng), chạy, và in số lần mỗi nơi nhận được tin. Máy soạn bài: P2 cho N callback → đúng N lần gọi.
   - Lập bảng so sánh theo **bốn** cột: thêm một nơi nhận tin phải sửa mấy dòng; gỡ một nơi nhận tin phải sửa mấy dòng; lỗi ở nơi thứ hai ảnh hưởng nơi thứ ba thế nào; và **ai sở hữu danh sách**. Điền bằng code của bạn, không điền bằng quảng cáo pattern.
   - Chọn một và bảo vệ: nhu cầu nào thì P1 thắng? Trả lời bằng **một** tình huống cụ thể mà P2 trả giá (gợi ý: đếm số bước để đọc hết luồng).
   - Bất biến cho cái bạn chọn, viết thành một câu kiểm được bằng test.
   - Câu chốt: bạn có đang gọi P2 là "Observer pattern" không — và câu trả lời có thay đổi điều gì trong code không?

3. **Từ chối một pattern, có luận cứ.** Một đồng nghiệp đề xuất cho module 200 dòng của bạn:
   > "Ta nên thêm một Service Locator để các module không import nhau trực tiếp, một Singleton `Config` để đọc cấu hình, và một Abstract Factory để sau này đổi database."
   - Với **từng** đề xuất: chỉ ra *vấn đề cụ thể nào trong module 200 dòng đó* mà nó giải quyết. Không chỉ ra được thì từ chối — và nói phần vấn đề còn lại sẽ được xử lý bằng gì (`import` tường minh, một tham số, một dict?).
   - `Config`: chứng minh rằng module-level dict **đã có** đúng hành vi Singleton được hứa, bằng cách in `a is b` và một lần mutate-then-read. Rồi nêu **hai** chi phí mà Singleton không hề thêm (gợi ý: Lỗi thường gặp số 4 và số 8).
   - Abstract Factory: giả sử hôm nay chỉ có một database và không có họ sản phẩm song song. Vẽ (bằng chữ) ba tầng class mà đề xuất đó buộc bạn viết, và đếm số dòng nghi thức so với số dòng nghiệp vụ.
   - Đổi điều kiện: nói rõ **triệu chứng nào trong code** sẽ khiến bạn *chấp nhận* Abstract Factory (gợi ý: đếm số chỗ phải đổi khi đổi cả họ object cùng lúc), và vì sao triệu chứng đó phải **có thật hôm nay** chứ không phải "sau này".
   - Phần khó nhất: viết **một câu** cho mỗi đề xuất, dạng "cái này đắt vì …, và vấn đề của ta nhỏ hơn nó vì …" — ba câu, không quá 40 từ mỗi câu.
