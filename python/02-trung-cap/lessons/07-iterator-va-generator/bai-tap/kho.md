# Bài 07 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 07
> Độ khó: Khó (Hard)

Cả ba bài đều có cùng một cái thang: bạn phải **chứng minh** tính lười bằng bằng chứng chạy được, không bằng lời giải thích suông. Cấm `itertools` và `collections` (đó là nội dung Bài 09). Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Tự viết `noi` và `chat`.**
   - `noi(*nguồn)` nhận **bất kỳ** số nguồn nào (mỗi nguồn là một iterable) và sinh lần lượt các phần tử của từng nguồn. Nó **không** được dựng danh sách trung gian nào.
   - `chat(chuoi_bam, so_luong)` sinh tối đa `so_luong` phần tử đầu của `chuoi_bam`, và phải **dừng ngay** khi đủ: phần tử kế tiếp của nguồn **không được phép** bị lấy.
   Dùng hai nguồn để thử, mỗi nguồn in ra khi sinh một phần tử:
   ```python
   def nguon(ten, so_luong):
       for i in range(so_luong):
           print(f"  {ten} sinh phan tu {i}")
           yield i


   a = nguon("A", 2)
   b = nguon("B", 3)
   ```
   - Chạy `print(list(chat(noi(a, b), 3)))`. Theo bạn có bao nhiêu dòng `... sinh phan tu ...` được in ra, và của nguồn nào? Chạy để kiểm chứng.
   - Kiểm chứng `chat` ở ba biên: `so_luong` bằng 0; `so_luong` lớn hơn tổng số phần tử; và khi nguồn là một **generator đã cạn**.
   - Trả lời 3 câu:
     - Vì sao `chat` không thể dùng `len(chuoi_bam)` để biết trước sẽ dừng ở đâu?
     - Khi `chat` dừng, điều gì xảy ra với generator nguồn? Nó đang ở trạng thái nào, và nếu bạn `list(...)` nó tiếp thì còn lại bao nhiêu phần tử (dùng `a`, `b` ở trên để thử)?
     - `noi(a, b)` khác gì `list(a) + list(b)` về **thời điểm** dữ liệu được sinh ra? Nêu một tình huống mà khác biệt đó thành lỗi hoặc thành tiết kiệm.

2. **Nén chạy-dài (run-length) trên một stream.** Cho một chuỗi bản ghi đã được sắp theo nhóm (có thể là generator!), ví dụ:
   ```python
   nhiet_do = iter([21, 21, 22, 21, 21, 21, 23, 23])
   ```
   Viết generator `nen(chuoi_bam)` sinh các cặp `(gia_tri, so_lan_lap)` cho **từng dải liên tiếp** — với ví dụ trên là `(21, 2)`, `(22, 1)`, `(21, 3)`, `(23, 2)`.
   Ràng buộc:
   - bộ nhớ chỉ được giữ **tối đa hai** giá trị (một đang đếm, một vừa đọc) — không được dựng list của cả stream;
   - chỉ được **nhìn trước đúng một** phần tử: không được lấy phần tử thứ ba của một dải trước khi nhả dải đó ra;
   - nguồn có thể **rỗng**, và chỉ có **một** phần tử; cả hai trường hợp phải chạy và cho kết quả hợp lý.
   - Kiểm chứng ràng buộc "nhìn trước một" bằng một nguồn có in ấn (như `nguon` ở bài 1): chứng minh rằng `nen` không bao giờ lấy quá phần tử kế tiếp của dải hiện tại.
   - Trả lời 4 câu:
     - Phần tử cuối cùng của stream được nhả ra ở đâu trong code của bạn, và vì sao chỗ đó **dễ bị quên** nhất?
     - Nếu nguồn **không** sắp theo nhóm (ví dụ `[21, 22, 21]`), kết quả của bạn có nghĩa gì? Ai phải đảm bảo tiền đề "đã sắp nhóm" — người gọi, hàm `nen`, hay một hàm kiểm tra riêng?
     - Muốn `nen` cũng chịu trách nhiệm phát hiện "dải bị ngắt bởi một giá trị lạ", bạn đổi gì?
     - Nếu ai đó viết `list(nen(nen(nhiet_do)))`, kết quả là gì và vì sao? (Chạy thử trước khi trả lời.)

3. **Mổ xẻ một pipeline điểm.** Cho `xu_ly_danh_gia.py`. Mục tiêu: chạy file in ra **đúng bốn dòng**:
   ```text
   lay 8.5
   lay 9.0
   danh sach toan: [{'mon': 'toan', 'diem': 8.5}, {'mon': 'toan', 'diem': 9.0}]
   trung binh: 8.75
   ```
   ```python
   # xu_ly_danh_gia.py
   DIEM = [
       {"mon": "toan", "diem": 8.5},
       {"mon": "ly", "diem": 6.0},
       {"mon": "toan", "diem": 9.0},
       {"mon": "hoa", "diem": 4.5},
   ]


   def loc_theo_mon(chuoi_bam, mon):
       for d in chuoi_bam:
           if d["mon"] == mon:
               print("lay", d["diem"])
               return d


   def trung_binh(chuoi_bam):
       tong = 0
       dem = 0
       for d in chuoi_bam:
           tong += d["diem"]
           dem += 1
       return tong / dem


   if __name__ == "__main__":
       toan = loc_theo_mon(iter(DIEM), "toan")
       print("danh sach toan:", list(toan))
       print("trung binh:", trung_binh(toan))
   ```
   - Sửa cho tới khi đạt đúng bốn dòng. Mỗi vòng: chép **nguyên văn** lỗi/triệu chứng, ghi một câu bạn nghi, rồi sửa **một** chỗ.
   - Sau khi đạt, trả lời 4 câu:
     - Ở bản gốc, `list(toan)` trả về cái gì và vì sao nó là một list các **chuỗi** chứ không phải các dict? (Câu này chạm tới một sự thật về `list()` mà Bài 08 Track 01 đã dùng.)
     - `TypeError: string indices must be integers, not 'str'` mà bạn gặp ở vòng đầu tiên đến từ **hai** quyết định sai nào, mỗi quyết định ở một hàm khác nhau?
     - `ZeroDivisionError` xuất hiện sau khi bạn sửa lỗi đầu. Nó là lỗi của `trung_binh`, của `main`, hay của thiết kế? Nêu **hai** chỗ khác nhau mà bạn có thể sửa để môn không có bản ghi nào không còn làm chương trình sập, và chọn một.
     - Thêm một thay đổi vào `DIEM` (không sửa hàm) để bốn dòng mục tiêu đổi, và một thay đổi để **một lỗi mới** xuất hiện. Ghi lại cả hai.
