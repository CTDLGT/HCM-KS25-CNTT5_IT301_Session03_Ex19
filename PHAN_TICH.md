# Phân tích và thiết kế: báo cáo chi tiêu theo cây danh mục

Bản tham khảo có hỗ trợ AI. Mã chính và phân tích của bản nộp AI-0 cần do người học tự thực hiện. Nghiên cứu JSON thuộc mức AI-1.

## 1. Input / Output

Danh mục có dạng tuple `(tên, danh_sách)`. Tên là chuỗi. Mỗi phần tử trong danh sách là số nguyên hoặc tuple danh mục con.

| Hàm | Đầu vào bổ sung | Kết quả và trường hợp biên |
|---|---|---|
| `category_total` | Chỉ cần danh mục | Tổng tiền dạng số nguyên. Danh mục rỗng trả 0 và khoản hoàn tiền làm giảm tổng. |
| `report_lines` | Cấp bắt đầu `level`, mặc định 0 | Danh sách dòng theo thứ tự cha trước con. Mỗi cấp thêm hai dấu cách. Danh mục rỗng có dòng tổng 0đ. |
| `find_path` | Chuỗi tên cần tìm | Đường dẫn tới kết quả đầu tiên hoặc `None`. Tên được chuẩn hóa khi so sánh. Nếu khớp ngay gốc, trả tên gốc. |
| `category_report` | Chỉ cần danh mục | Chuỗi các dòng được nối bằng ký tự xuống dòng. Cây một nút có một dòng. |

## 2. Điểm dừng và độ sâu

| Hàm | Điểm dừng | Cách ghép | Cách tiến đến điểm dừng |
|---|---|---|---|
| `category_total` | Danh mục không có con chỉ cộng giao dịch trực tiếp, hoặc trả 0 nếu rỗng. | Cộng các giao dịch và tổng từng con. | Mỗi lần gọi chuyển xuống một danh mục con. |
| `report_lines` | Danh mục không có con trả một dòng. | Thêm các dòng của con sau dòng cha theo thứ tự trong danh sách. | Mỗi lần gọi chuyển xuống một danh mục con và tăng cấp. |
| `find_path` | Tên hiện tại khớp thì trả tên. Hết nhánh để thử thì trả `None`. | Khi con trả đường dẫn, thêm tên cha vào đầu và trả ngay. | Mỗi lần gọi tìm trong một cây con nhỏ hơn. |

Mỗi hàm đệ quy hoạt động trên tối đa 300 tầng danh mục. Khi `report_lines` tại cấp d gọi `category_total`, hai đoạn ngăn xếp đi từ gốc tới cấp d rồi từ cấp d xuống lá. Tổng tối đa D + 1 khung đệ quy danh mục, cộng số khung hằng số bên ngoài. `category_report` dùng `join` vì danh sách dòng đã có sẵn.

## 3. Thứ tự gọi report_lines

```text
1 Tháng 6 (985.000đ)
├─ 2 Ăn uống (250.000đ)
│  └─ 3 Cà phê (45.000đ)
├─ 4 Di chuyển (165.000đ)
│  ├─ 5 Xe ôm (65.000đ)
│  └─ 6 Xăng (100.000đ)
├─ 7 Hóa đơn (570.000đ)
└─ 8 Giải trí (0đ)
```

Mỗi lời gọi tạo dòng của mình trước rồi thêm toàn bộ dòng từ từng cây con. Do đó thứ tự gọi chính là thứ tự dòng.

## 4. Truyền kết quả tìm đường dẫn

Khi tìm `" xe  ÔM "`, nhánh Ăn uống trả `None` để gốc tiếp tục sang Di chuyển. Nút Xe ôm trả tên gốc của chính nó là `Xe ôm`. Di chuyển nhận kết quả, thêm tên mình và trả ngay. Nút Tháng 6 làm tương tự để thu được `Tháng 6 > Di chuyển > Xe ôm`. Nếu hai nhánh có tên trùng, lần trả kết quả đầu tiên kết thúc việc tìm kiếm.

## 5. Độ phức tạp

N tính cả số nút danh mục và số khoản tiền. D là số cấp. L là số ký tự báo cáo trả về. Giả sử độ dài tên và số chữ số của số tiền bị chặn, cấp bắt đầu bằng 0.

| Hàm | Thời gian xấu nhất | Bộ nhớ |
|---|---|---|
| `category_total` | O(N) vì mỗi phần tử được duyệt một lần. | O(D) cho ngăn xếp. |
| `report_lines` | O(ND) do tính lại tổng và đưa dòng của nút con lên các tầng cha. | O(N + D) chỗ cho danh sách, tham chiếu và ngăn xếp, cộng O(L) ký tự kết quả. |
| `find_path` | O(N + D²) vì duyệt tối đa N phần tử và dựng lại chuỗi sau mỗi tầng trên nhánh tìm thấy. | O(D) với tên có độ dài bị chặn, kể cả ngăn xếp và đường dẫn đang dựng. |
| `category_report` | O(ND + L) gồm tạo dòng và nối chuỗi. | O(N + D + L) khi giữ danh sách dòng và kết quả nối. |

Với cây dạng dây D cấp và một khoản tiền mỗi cấp, phép tính tổng phải cộng khoản tiền D + (D−1) + … + 1 = D(D+1)/2 lần. Nếu đếm thêm cả phép cộng tổng của con vào cha trong mỗi lần tính tổng, có D² phép cộng. Có thể giảm phần tính tổng bằng cách tạo cây mới đã kèm tổng, tính từ lá lên gốc một lần rồi duyệt cây từ gốc xuống để in. Phần văn bản vẫn cần thời gian theo độ dài dòng và số dấu cách thụt lề.

## 6. Kết quả chạy

| Lệnh hoặc phép thử | Mong đợi | Thực tế |
|---|---|---|
| `python -B kiem_tra.py` | Đạt 6 mục | Đạt 6/6, gồm cây 300 cấp, tên trùng và tổng âm. |
| `python -B danh_muc.py` | Tổng tháng 6 là 985.000đ, gồm 8 dòng danh mục và 3 kết quả tìm kiếm. | Đúng 8 dòng. Tìm được đường dẫn Xe ôm và Cà phê. Tìm Du lịch trả `None`. |
| Kiểm tra thêm bằng `python -B -` | Giữ dữ liệu gốc nguyên vẹn, thụt đúng khi bắt đầu ở cấp 2, xử lý nhánh rỗng và khoản âm. | Đạt các phép thử. Cấp 2 có 4 dấu cách và tổng cây thử là −500đ. |
| `python -B nghien_cuu.py` | In 5 dòng báo cáo JSON tháng 7, tổng 195.000đ. | In đúng 5 dòng bên dưới. |

## Nghiên cứu mở rộng

JSON biểu diễn danh mục bằng object có hai trường `name` và `items`. Trong mảng `items` có thể chứa số tiền hoặc object danh mục con. JSON không có kiểu tuple. `json.dumps` mã hóa tuple Python thành mảng JSON và `json.loads` đọc mảng thành list, object thành dict. Hàm `json_to_category` đổi các object thành tuple theo từng cấp trước khi gọi `category_report`.

Chuỗi JSON nằm trong biến `JULY_JSON`. Chương trình đã in:

```text
Tháng 7: 195.000đ
  Ăn uống: 125.000đ
    Cà phê: 35.000đ
  Di chuyển: 70.000đ
  Giải trí: 0đ
```

Ví dụ nghiên cứu có hỗ trợ AI theo mức AI-1. [Tài liệu Python 3.12 về module json](https://docs.python.org/3.12/library/json.html)
