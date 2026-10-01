# Bài 03 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 03
> Độ khó: Khó (Hard)

Ba bài khó hơn bằng **thiết kế xử lý lỗi**, không bằng số dòng. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Thiết kế cây lỗi cho một module nhỏ.** Bạn viết module đọc lệnh từ người dùng, dạng `ten_thanh_phan = gia_tri`. Ba họ sự cố khác nhau về bản chất:
   - dòng **không có dấu `=`** (người dùng gõ sai cú pháp);
   - có `=` nhưng **tên tham số không thuộc** danh sách cho phép `["ngu", "nam", "mu"]`;
   - tên hợp lệ nhưng **giá trị không phải số nguyên**, hoặc là số nguyên nhưng **ngoài khoảng 1..100**.

   Yêu cầu:
   - thiết kế **một lớp gốc** và **các lớp con** sao cho: hàm nào chỉ muốn "bỏ qua mọi lệnh hỏng" thì bắt **một** `except` duy nhất, còn hàm muốn báo đúng cho người dùng thì bắt theo lớp con;
   - viết `xu_ly_lenh(dong, cac_lenh_hop_le)` dùng các lớp đó; thông báo của mỗi lỗi phải chứa **đủ dữ liệu để sửa** (nội dung dòng, tên tham số, giá trị đọc được — tùy loại);
   - viết một đoạn gọi thử với 5 dòng: một dòng đúng, mỗi loại lỗi một dòng, và một dòng đúng khác;
   - **không đổi** đoạn gọi thử, hãy thêm một lớp lỗi mới (ví dụ: dòng rỗng) rồi giải thích bằng 2–3 câu: vì sao caller bắt lớp gốc vẫn nhận luôn lớp mới, và trường hợp nào điều đó lại **không** phải điều bạn muốn.

2. **Ghi log rồi để lỗi đi tiếp.** Viết hàm `doc_bang_gia(ten)`:
   - bên trong có `try/except` để **in ra một dòng log** (có tên và loại lỗi) khi đọc thất bại;
   - nhưng lỗi vẫn phải **đi lên** cho người gọi phía trên, và người gọi phải thấy **đúng traceback gốc** với số dòng nơi lỗi thật sự xảy ra.
   Người gọi (`cong_ty`) bắt lỗi, in "tiep tuc voi gia mac dinh", rồi trả về 0.

   Sau đó, với **cùng một** lỗi xảy ra ở tầng dưới, trình bày ba biến thể trong file của bạn và in traceback của từng biến thể:
   - `raise` đứng một mình trong `except`;
   - `raise e` (với `e` là object lỗi đang bắt);
   - `raise LoiKhac from e`.

   Ghi chú 3–5 câu: ba biến thể giống và khác nhau ở đâu, và **thông tin nào bị mất** ở biến thể thứ nhất khi bạn thêm vào `try/except` ở tầng trên?

3. **Mổ xẻ một đoạn code hỏng.** 🔧 Đoạn dưới đây **chạy được, không báo lỗi cú pháp** — và chứa **bốn** vấn đề về xử lý ngoại lệ. Hãy: (i) liệt kê bốn vấn đề, (ii) với mỗi cái nói rõ *triệu chứng* người dùng sẽ gặp, (iii) viết lại hàm cho đúng.
   ```python
   def nap_du_lieu(danh_sach):
       ket_qua = []
       for dong in danh_sach:
           try:
               phan = dong.split(",")
               ten = phan[0]
               gia = int(phan[1])
               if gia < 0:
                   raise Exception("gia am")
           except:
               ket_qua.append(("???", 0))
           else:
               ket_qua.append((ten, gia))
       return ket_qua
   ```
   Gợi ý để tự soi (không liệt kê đáp án): trong `try` có bao nhiêu **họ lỗi** khác nhau có thể xảy ra? `except:` trần chạm tới cả những thứ không phải "lỗi dữ liệu" — đó là gì? Giá trị `0` trong `("???", 0)` đang phải gánh mấy vai?
   Ràng buộc khi viết lại:
   - vẫn **không được** làm hỏng cả đợt nạp vì một dòng sai;
   - dữ liệu **hợp lệ** và dữ liệu **lỗi** phải phân biệt được ở phía người đọc kết quả;
   - dòng sai phải để lại dấu vết cho biết **dòng nào** sai và **sai vì lý do gì**;
   - không dùng `except:` trần, không `pass` im lặng, không dùng `Exception` trần cho lỗi nghiệp vụ.
