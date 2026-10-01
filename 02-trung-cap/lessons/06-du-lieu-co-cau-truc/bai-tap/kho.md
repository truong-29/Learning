# Bài 06 — Bài tập

> Track: Trung cấp (Intermediate) · Bài 06
> Độ khó: Khó (Hard)

Ba bài khó bằng **ràng buộc** (bộ nhớ, round-trip, không được nuốt lỗi), không bằng độ dài code. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md) (không phải lời giải sẵn).

1. **Thống kê một file `.jsonl` mà không nạp cả file.** Tự tạo `su_kien.jsonl` gồm **20 dòng**, mỗi dòng là một object hợp lệ có dạng:
   ```python
   {"ten": "An", "hanh_dong": "tim", "the_loai": ["sach", "triet_hoc"]}
   ```
   Trong 20 dòng đó, cài sẵn: **hai dòng hỏng** (một dòng thiếu dấu `}`, một dòng rỗng), và một vài object có `the_loai` trùng nhau giữa các dòng.
   Viết hàm `thong_ke(ten_file)` trả về **ba** kết quả: số dòng hợp lệ, một dict đếm số lần xuất hiện của từng thể loại, và một **danh sách số dòng** bị hỏng.
   Ràng buộc:
   - không được dựng danh sách chứa toàn bộ bản ghi; bộ nhớ của bạn chỉ được giữ các **Bộ đếm** và danh sách số dòng hỏng;
   - không dùng `collections.Counter` (Bài 09 mới học) — dùng dict và `.get()`;
   - mỗi dòng hỏng phải được phát hiện **tại dòng đó** và không được làm dừng vòng lặp;
   - không dùng `except Exception`.
   - Trả lời 3 câu (phần được chấm):
     - Trong ba kết quả hàm trả về, cái nào vẫn lớn theo số dòng của file? Nói rõ vì sao bạn **không** thể làm nó nhỏ đi, và khi nào chính nó buộc bạn phải đổi cách làm.
     - Dòng rỗng trong file `.jsonl` gây lỗi gì, và bạn phân xử nó ở đâu — trước hay sau `json.loads`?
     - Nếu cần "top 3 thể loại", bạn dùng gì (kiến thức Bài 02) và nó ép bạn phải giữ thêm gì so với lúc chỉ đếm?

2. **Chuyển hai chiều giữa bảng dẹt và cây lồng.** Cho `chi_tieu.csv` do bạn tạo (dùng `csv.writer`, đúng bộ đôi tham số), các cột `nhom`, `ten_khoan`, `muc`, ví dụ:

   ```text
   nhom,ten_khoan,muc
   an,uong,15
   an,ha,20
   di,xe_bus,7
   an,uong,15
   ```
   Chú ý: `nhom` **lặp lại** nhiều lần (bảng dẹt), và có một dòng lặp nguyên vẹn.
   - Viết `doc_csv(ten)` trả về cấu trúc **lồng**: mỗi nhóm một dict, trong đó `ten_khoan` là một list các item — thứ tự nhóm là thứ tự xuất hiện lần đầu trong file.
   - Viết `ghi_csv(danh_sach_long, ten)` trả bảng dẹt về file.
   - Viết một hàm kiểm tra: gọi `doc_csv` → `ghi_csv` → `doc_csv` lại, và **chứng minh** kết quả hai lần đọc bằng nhau. Rồi trả lời: điều kiện nào dưới đây là **giả định** mà round-trip của bạn đang phải dựa vào (tự chọn và bảo vệ): thứ tự dòng, thứ tự cột, kiểu của `muc`, hay việc trùng dòng?
   - Hai câu khó:
     - Nếu một nhóm **không có khoản nào** (nhóm rỗng), bảng dẹt có biểu diễn được không? Round-trip của bạn mất gì, và nên đổi chỗ nào: file CSV, cấu trúc lồng, hay hàm kiểm tra?
     - Nếu hai dòng `an,uong,15` trùng nhau là **cố ý** (hai lần mua như nhau), hàm kiểm tra của bạn có phân biệt được bản gốc và bản đã quay vòng không? Nói rõ bằng chứng bạn sẽ in ra để trả lời.
   - Ghi chú: `json.dumps(..., sort_keys=True)` giúp gì cho việc **so sánh** hai lần ghi, và vì sao nó không giúp được gì cho việc giữ **thứ tự**?

3. **Mổ xẻ một pipeline CSV → JSON.** Cho `tong_hop.py`. Mục tiêu bạn phải đạt: chạy **hai lần liên tiếp** trong cùng một thư mục, mỗi lần in ra đúng ba dòng:
   ```text
   doc duoc 2 dong
   bi loai 1 dong
   doc lai: 2
   ```
   ```python
   # tong_hop.py
   import csv
   import json

   DU_LIEU = [
       {"phong": "ky thuat", "nam": 2023, "so_luong": 4},
       {"phong": "dev", "nam": 2023, "so_luong": 2, "ghi_chu": "cap nhat quyen"},
       {"phong": "bao chi", "nam": 2024},
   ]


   def ghi_csv(ten):
       with open(ten, "w", encoding="utf-8") as f:
           w = csv.DictWriter(f, fieldnames=["phong", "nam", "so_luong"])
           w.writeheader()
           for dong in DU_LIEU:
               w.writerow(dong)


   def doc_csv(ten):
       ket_qua = []
       try:
           with open(ten, encoding="utf-8") as f:
               for dong in csv.DictReader(f):
                   ket_qua.append({"phong": dong["phong"], "tong": int(dong["so_luong"])})
       except Exception:
           pass
       return ket_qua


   def ghi_json(danh_sach, ten):
       with open(ten, "a", encoding="utf-8") as f:
           json.dump(danh_sach, f, indent=2)


   if __name__ == "__main__":
       ghi_csv("danh_sach.csv")
       don = doc_csv("danh_sach.csv")
       print("doc duoc", len(don), "dong")
       ghi_json(don, "tong_hop.json")
       with open("tong_hop.json", encoding="utf-8") as f:
           print("doc lai:", len(json.load(f)))
   ```
   - Chạy, sửa, chạy lại cho tới khi đạt đúng ba dòng ở **cả hai lần chạy**. Ghi lại từng vòng: lỗi/triệu chứng → bạn nghi gì → bạn thử gì → kết quả.
   - Sau khi đạt, trả lời 3 câu:
     - Có bao nhiêu chỗ trong script gốc khiến kết quả sai hoặc mất tin tức? Với mỗi chỗ, nói **triệu chứng** mà bạn đã nhìn thấy (bao gồm cả chỗ không gây lỗi gì cả).
     - Một trong số các chỗ đó liên quan tới **nền tảng đang chạy** (kết quả khác nhau giữa Windows và các hệ dùng `\n` làm xuống dòng). Chỉ mặt nó, và giải thích bằng bytes.
     - Chỗ nào khiến bài này **không phải** lỗi cú pháp mà là lỗi thiết kế theo Bài 03, và nếu để nguyên thì người dùng cuối nhận được thông báo gì?
   - Kiểm chứng thiết kế của bạn bằng một thay đổi dữ liệu: xóa `so_luong` khỏi **tất cả** các dòng trong `DU_LIEU`, chạy lại. Ba dòng in ra còn nói **đúng** sự thật không, và vì sao? Nếu bạn sửa bằng cách "thiếu thì coi là 0", câu trả lời đổi thế nào — và ai bị đánh lừa?
