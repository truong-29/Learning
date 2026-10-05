# Bài 05 — Bài tập

> Track: Nâng cao (Advanced) · Bài 05
> Độ khó: Dễ (Easy)

Mỗi bài chạm **một** ý: chỗ vật hóa, `__dict__` có hay không, tên nào được phép gán, độ nông của một phép đo, và hàm nào đang sửa thứ không thuộc về nó. **Đoán trước, chạy sau**; không bài nào yêu cầu bạn nhớ một số byte. Nếu bí, xem [gợi ý hướng dẫn](../goi-y/huong-dan.md).

1. **Đứng ở đâu thì vỡ.** Cho đoạn code:
   ```python
   SO_DONG = 200_000


   def dong_nguyen_thuy():
       for i in range(SO_DONG):
           yield f"pm-{i % 5}", i % 97, "khanh"


   def dem(dong):
       return sum(1 for ma, _, _ in dong if ma.startswith("pm-1"))


   print(dem(list(dong_nguyen_thuy())))
   print(dem(dong_nguyen_thuy()))
   ```
   - Hai dòng in ra có **giá trị** khác nhau không? Chạy để kiểm (máy soạn bài: cả hai đều `40000`).
   - Vậy khác nhau ở đâu: kể **một** đại lượng mà bản có `list(...)` phải trả mà bản kia không trả.
   - Trả lời: nếu `SO_DONG` thành 20 000 000, điều gì xảy ra với mỗi bản — và bạn biết bằng lập luận nào chứ không bằng cách chờ nó sập?
   - Xóa `list(...)` trong dòng cuối của ví dụ tổng hợp (mục 4 và 6 của `2-vi-du-tong-hop.md`) rồi chỉ ra: dòng nào trong ví dụ đó **đáng lẽ** phải vật hóa, và vì sao đó là lựa chọn đúng?

2. **Bốn class, một câu hỏi.** Không chạy, điền bảng `class → co __dict__ hay khong`:
   ```python
   from collections import namedtuple


   class A:
       def __init__(self, x):
           self.x = x


   class B:
       __slots__ = ("x",)

       def __init__(self, x):
           self.x = x


   class C(B):
       pass


   class D(B):
       __slots__ = ("y",)


   E = namedtuple("E", "x")
   ```
   - Chạy `[hasattr(o, "__dict__") for o in (A(1), B(1), C(1), D(1), E(1))]`. Máy soạn bài: `[True, False, True, False, False]`.
   - Trả lời bằng **một quy tắc** (không phải một danh sách): `__slots__` có tự lan xuống con không, và vì sao `C` lại khác `D`?
   - Câu mở rộng: nếu một thư viện bên ngoài subclass `B` mà bạn không kiểm soát, điều gì thay đổi trong bảng chi phí bộ nhớ của bạn — và làm sao phát hiện mà không cần đo byte?

3. **Tên nào được gán.** Dùng `B` và `D` ở bài 2.
   - Không chạy, đoán kết quả của 6 phép: `B(1).x = 2`, `B(1).y = 2`, `D(1).y = 2`, `D(1).z = 2`, `C(1).z = 2`, `E(1).x = 2`.
   - Chạy. Bốn phép đầu tiên cho kết quả gì, và `E(1).x = 2` khác `B(1).x = 2` ở đâu (đọc lại Lỗi thường gặp số 1)?
   - Chép nguyên văn thông báo `AttributeError` của hai phép thất bại. Nó nói về **tên** hay về **giá trị**?
   - Trả lời: phát biểu nào sau đây đúng, và vì sao: (a) "`__slots__` làm object bất biến"; (b) "`__slots__` chốt tập tên thuộc tính"; (c) "`namedtuple` và `__slots__` là hai cách của cùng một việc".

4. **Phép đo nông.** Cho:
   ```python
   import sys

   thu_nhat = {"a": list(range(30_000))}
   thu_hai = {"a": list(range(3))}
   print(sys.getsizeof(thu_nhat), sys.getsizeof(thu_hai))
   ```
   - Đoán hai con số, rồi chạy. Máy soạn bài: hai số **bằng nhau** (184 và 184 với cấu trúc hai khóa như trong ví dụ tổng hợp; với một khóa, số cũng bằng nhau giữa hai dict).
   - Trả lời: phép đo này **có** tính gì, và **không** tính gì? Trích một câu từ tài liệu `sys` mà bạn đã đọc ở mục 1.5.
   - Muốn biết `thu_nhat` thật tốn bao nhiêu, bạn cần làm gì (kể hai hướng), và vì sao hướng nào cũng không nên xuất hiện dưới dạng `assert == một con số`?
   - Câu chốt: `sys.getsizeof` phù hợp để trả lời câu hỏi loại nào — "hai cách biểu diễn cái nào nhẹ hơn nhau" hay "chương trình này chiếm bao nhiêu RAM"?

5. **Bốn hàm, một câu phân loại.** Không chạy, đọc từng hàm và trả lời: hàm nào **chỉ dựng kết quả**, hàm nào **sửa thứ nằm ngoài tham số của nó**?
   ```python
   CACHE = {}


   def tinh_A(ds):
       return sorted(ds)


   def tinh_B(ds, them):
       ds.append(them)
       return ds


   def tinh_C(ma):
       CACHE[ma] = CACHE.get(ma, 0) + 1
       return len(CACHE)


   def tinh_D(dem_so, ma):
       ban_moi = dict(dem_so)
       ban_moi[ma] = ban_moi.get(ma, 0) + 1
       return ban_moi
   ```
   - Với mỗi hàm: gọi **hai lần với cùng input** rồi so output. Máy soạn bài: `tinh_A` và `tinh_D` luôn cho kết quả bằng nhau cho mỗi cặp input; `tinh_B` gọi hai lần trên **cùng một list** trả về list đã dài thêm. Còn `tinh_C("x")` hai lần thì **hai kết quả giống nhau** (máy soạn bài: `1`, `1`).
   - Trả lời: vì sao phép thử "hai lần cùng input" **không** bắt được `tinh_C`, và cần phép thử nào để bắt nó? (Gợi ý: nhìn vào thứ mà hàm trả về, và vào thứ nó không trả về.)
   - Trả lời: `tinh_B` có phải "hàm có side effect" không — side effect đó nằm ở đâu (tham số, hay thứ ngoài tham số)?
   - Viết một dòng docstring hợp đồng cho `tinh_B` mà nếu thiếu nó, người gọi sẽ bị bất ngờ.
   - Câu khó nhất: hàm nào trong bốn hàm khiến một test kiểu "hai test độc lập chạy liên tiếp" dễ **đỗ khi chạy riêng, trượt khi chạy cùng suite**? Vì sao?
