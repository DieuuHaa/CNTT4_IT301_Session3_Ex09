
# Phân tích và thiết kế: tra cứu giao dịch theo mã

## 1. Input / Output

| Hàm                 | Đầu vào (kiểu dữ liệu)                | Trả về khi hợp lệ                      | Trả về trong các bẫy                                                                                   |
| -------------------- | ------------------------------------------- | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------- |
| `find_transaction` | codes: list chuỗi, target: str, index: int | Vị trí đầu tiên tìm thấy, kiểu int | Không tìm thấy hoặc danh sách rỗng: -1; mã trống:-1                                                |
| `count_matches`    | codes: list chuỗi, target: str, index: int | Số giao dịch trùng mã, kiểu int       | Danh sách rỗng hoặc mã trống: 0                                                                       |
| `search_message`   | codes: list chuỗi, target: str             | Thông báo kết quả, kiểu str           | Mã trống: "Mã giao dịch trống vui lòng nhập lại"; không tìm thấy: thông báo không tìm thấy |

Cả ba hàm đều chuẩn hóa mã trước khi so sánh bằng hàm normalize có sẵn. Hàm này loại bỏ khoảng trắng hai đầu và chuyển mã thành chữ in hoa.

## 2. Ba câu hỏi kiểm tra

| Câu hỏi         | find_transaction                                                                                                                              | count_matches                                                                                                                               |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| Cơ sở           | `index >= len(codes)` thì trả về `-1`                                                                                                  | `index >= len(codes)` thì trả về `0`                                                                                                 |
| Phần ghép       | Nếu mã tại vị trí hiện tại trùng mã cần tìm thì trả về `index`; nếu không thì trả về kết quả của lời gọi tiếp theo | Nếu mã tại vị trí hiện tại trùng thì cộng `1` vào kết quả của lời gọi tiếp theo; nếu không thì giữ nguyên kết quả |
| Tiến về cơ sở | Mỗi lần gọi tăng `index` thêm `1`, tiến đến cuối danh sách                                                                      | Mỗi lần gọi tăng `index` thêm `1`, tiến đến cuối danh sách                                                                    |

Hai hàm đều dùng đệ quy theo vị trí, không thay đổi danh sách và không tạo danh sách mới.

## 3. Cắt list và truyền vị trí

| Cách         | Số phần tử bị sao chép với n giao dịch               |
| ------------- | ----------------------------------------------------------- |
| `codes[1:]` | Tổng cộng (n -1) + (n-2) + .. + 1 = n(n-1) / 2phần tử   |
| `index`     | 0phần tử vì chỉ truyền vị trí, không tạo list mới |

Với cách cắt list, mỗi lời gọi tạo một danh sách mới nên tổng số phần tử bị sao chép tăng theo bậc hai, tức O(n²).

Với cách truyền index , không cần sao chép danh sách nên tiết kiệm bộ nhớ và có thời gian xử lý O(n).

## 4. Chạy tay find_transaction(["A", "B", "C"], "C")

Giả sử index = 0 ban đầu.

### Khi gọi đệ quy

| Lời gọi | index | Mã tại vị trí | Kết quả                 |
| --------- | ----- | ----------------- | ------------------------- |
| 1         | 0     | A                 | Gọi tiếp với index = 1 |
| 2         | 1     | B                 | Gọi tiếp với index = 2 |
| 3         | 2     | C                 | Trả về 2                |

### Khi quay lên

- Lời gọi tại index = 2 trả về 2 vì tìm thấy mã C.
- Lời gọi tại index = 1 nhận kết quả 2 và trả về 2.
- Lời gọi tại index = 0 nhận kết quả 2 và trả về 2.

Kết quả cuối cùng là 2, tương ứng dòng thứ 3.

## 5. Call stack khi tìm ở dòng 600; trường hợp 5.000 giao dịch

khi tìm mã ở dòng 600, hàm find_transaction phải gọi đệ quy từ index = 0 đến index = 599

call stack lúc sâu nhất, từ đáy lên đỉnh:

find_transaction(codes, target, index=0)
find_transaction(codes, target, index=1)
find_transaction(codes, target, index=2)
...
find_transaction(codes, target, index=598)
find_transaction(codes, target, index=599)

tại index = 599, hàm tìm thấy mã cần tìm và trả về  599. các lời gọi trước đó lần lượt nhận kết quả và trả về 599

nếu có 5.000 giao dịch, hàm có thể phải gọi đệ quy khoảng 5.000 lần. Python thường giới hạn độ sâu đệ quy khoảng 1.000 lời gọi, vì vậy có thể xảy ra lỗi RecursionError

cách xử lý:

- Với dữ liệu lớn, nên chuyển sang vòng lặp để tránh giới hạn call stack.
- Nếu bắt buộc dùng đệ quy, có thể chia nhỏ dữ liệu hoặc sử dụng cách tìm kiếm khác phù hợp hơn.
- Không nên tùy tiện tăng giới hạn đệ quy vì có thể gây tràn bộ nhớ hoặc lỗi chương trình.

## 6. Độ phức tạp

Gọi n là số giao dịch trong danh sách.

| Hàm                 | Thời gian                          | Bộ nhớ phụ      |
| -------------------- | ----------------------------------- | ------------------ |
| `find_transaction` | O(n) trong trường hợp xấu nhất | O(n) do call stack |
| `count_matches`    | O(n)                                | O(n) do call stack |
| `search_message`   | O(n)                                | O(n) do call stack |

find_transaction có thể dừng sớm khi tìm thấy mã, nhưng trường hợp xấu nhất phải duyệt toàn bộ danh sách.

count_matches luôn duyệt hết phần danh sách từ vị trí index đến cuối để đếm số mã trùng.

search_message gọi find_transaction và  count_matches. Trong trường hợp xấu nhất, mỗi hàm có n + 1 lời gọi đệ quy, bao gồm lời gọi cơ sở.

tổng số lời gọi đệ quy trong trường hợp xấu nhất là:

 (n+1) + (n+1) = 2n + 2

do đó, thời gian của search_message  vẫn là O(n), bộ nhớ phụ là O(n) vì call stack của các hàm đệ quy.
