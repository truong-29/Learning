# Bài 08 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 08
> Độ khó: Khó (Hard)

Ba bài khó bằng **thiết kế và hệ quả**, không bằng số dòng. Mỗi bài đều có một chỗ mà "chạy được" chưa chắc là "đúng ý" — hãy thiết kế cách **chứng minh** điều bạn tin. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Bảng lệnh tự đăng ký (mở rộng mà không sửa cũ).** Yêu cầu:
   - một dict `LENH` rỗng và decorator `@dang_ky` gắn hàm vào `LENH` theo tên hàm; decorator phải **không** làm mất `__name__` và docstring;
   - hàm `thi_hanh(ten, *tham_so)` tra `LENH` rồi gọi; nếu tên không có, ném một lỗi nghiệp vụ **của riêng module** (Bài 03) mà thông báo liệt kê những lệnh đang có;
   - thêm một lệnh mới chỉ bằng cách viết hàm mới + `@dang_ky`, **không sửa** `thi_hanh` hay các hàm cũ;
   - có ít nhất **hai** lệnh: một lệnh nhận tham số, một lệnh không nhận gì.
   - Kiểm chứng: gọi `thi_hanh` với một tên sai và đọc thông báo lỗi; in `sorted(LENH)` sau khi "thêm" hàm thứ ba.
   - Trả lời 4 câu (phần được chấm):
     - Decorator của bạn chạy lúc nào — lúc `import` module hay lúc gọi lệnh? Nếu module này import một module khác chứa hàm có `@dang_ky`, điều gì xảy ra với `LENH`, và đó là tính năng hay tai nạn?
     - Nếu cùng một tên bị định nghĩa **hai lần** trong module, `LENH` giữ cái nào và vì sao? Điều đó có làm bạn yên tâm không?
     - Viết một decorator `kiem_tham_so(thap, cao)` rồi thử **hai** cách đặt nó cạnh `@dang_ky`. Mô tả sự khác biệt bạn **quan sát được** khi gọi qua `thi_hanh` so với gọi trực tiếp. Rút ra quy tắc về thứ tự cho lớp decorator "đăng ký/đo lường".
     - `thi_hanh` nên tin vào điều gì: tên trong `LENH` luôn an toàn, hay phải kiểm lại mỗi lần gọi? Bảo vệ lựa chọn của bạn bằng một tình huống cụ thể.

2. **Giới hạn lượt chạy bằng closure.** Viết `tao_gioi_han(so_lan)` trả về decorator: từ lần gọi thứ `so_lan + 1` trở đi, **không** gọi hàm gốc nữa mà trả về kết quả của lần thứ `so_lan`.
   - Chứng minh bằng một hàm có in ấn: với `so_lan = 2`, gọi 4 lần và cho biết có bao nhiêu dòng in ra, và lần 3–4 trả gì.
   - Kiểm chứng tính **độc lập**: bọc hai hàm bằng **hai** thể hiện `tao_gioi_han(2)` khác nhau; rồi bọc hai hàm bằng **một** thể hiện dùng chung. Với mỗi cách, gọi hàm A ba lần rồi gọi B một lần và mô tả kết quả B.
   - Trả lời 4 câu:
     - State (số lần đã gọi + kết quả cuối) của bạn sống ở tầng nào, và vì sao phải là tầng đó?
     - Hành vi "lặng lẽ trả kết quả cũ" là một quyết định thiết kế. Nó đánh lừa ai trong ba người: người viết hàm, người gọi hàm, người đọc log 6 tháng sau? Nêu một tình huống cụ thể.
     - Nếu thay im lặng bằng một lỗi nghiệp vụ (`LoiVuotGioiHan`), lỗi đó nên là `Exception` trực tiếp hay một lớp con của `ValueError`/`RuntimeError`? Chọn và bảo vệ bằng cách tra cây thừa kế (Bài 03).
     - Trường hợp nào `tao_gioi_han` **không** thể hoạt động đúng, bất kể code? (Gợi ý: nghĩ tới hàm có tác dụng phụ ra file, và tới hàm nhận tham số khác nhau mỗi lần gọi.)

3. **Mổ xẻ một module decorator.** Cho `xu_ly_giam_gia.py`. Mục tiêu: chạy file in ra **đúng hai dòng**:
   ```text
   [90, 80, 70]
   2 | ['tinh_a'] | tinh_a
   ```
   ```python
   # xu_ly_giam_gia.py
   import functools

   GHI = {}


   def ghi_ten(f):
       def bx(*tl):
           ket_qua = f(*tl)
           GHI[f.__name__] = GHI.get(f.__name__, 0) + 1
       return bx


   giam_list = []
   for ty_le in (0.1, 0.2, 0.3):
       def ap(gia):
           return gia * (1 - ty_le)
       giam_list.append(ap)

   print([round(h(100)) for h in giam_list])


   @ghi_ten
   def tinh_a(x):
       """Cong 1."""
       return x + 1


   print(tinh_a(1), "|", list(GHI), "|", tinh_a.__name__)
   ```
   - Sửa cho tới khi đạt đúng hai dòng. Mỗi vòng sửa **một** chỗ, chép lại triệu chứng trước và sau.
   - Sau khi đạt, trả lời 4 câu:
     - Có ít nhất **ba** chỗ hỏng trong file. Liệt kê cho mỗi chỗ: triệu chứng bạn thấy, và nó thuộc nguyên lý nào trong bài (đừng chép nguyên văn lời ở [Lỗi thường gặp](../3-loi-thuong-gap.md) — hãy chỉ ra chỗ nào ở đó **trùng** với lỗi bạn vừa gặp).
     - Dòng `[70, 70, 70]` là lỗi của `for`, của `def`, hay của `print`? Chứng minh bằng cách in `ty_le` ngay trong thân `ap`.
     - `tinh_a(1)` trả `None` nhưng `GHI` **vẫn** tăng. Điều đó nói gì về thứ tự các statement trong wrapper và về khái niệm "hàm có tác dụng phụ mà không trả kết quả"?
     - Nếu bạn chỉ kiểm tra dòng thứ hai của output (bỏ dòng `[90, 80, 70]`), có lỗi nào còn lọt lưới không? Lỗi nào, và vì sao nó lọt?
