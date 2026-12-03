# Phân tích và thiết kế: báo cáo chi tiêu theo cây danh mục

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `category_total` | | | |
| `report_lines` | | | |
| `find_path` | | | |
| `category_report` | | | |

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

| Hàm | Cơ sở | Phần ghép | Tiến về cơ sở | Độ sâu lớn nhất |
|---|---|---|---|---|
| | | | | |

## 3. Cây danh mục tháng 6 và thứ tự lời gọi report_lines

## 4. Giá trị trả về của find_path được truyền lên thế nào

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ (kể cả call stack) |
|---|---|---|
| | | |

Số lần cộng của report_lines với cây sâu D cấp; cách giảm:

## Nghiên cứu mở rộng

JSON biểu diễn danh mục bằng object có hai trường `name` và `items`. Mỗi phần tử trong mảng `items` là một số tiền hoặc một object danh mục. JSON không có kiểu tuple. `json.dumps` mã hóa tuple Python thành mảng JSON, còn `json.loads` đọc mảng đó thành list Python và đọc object thành dict. Vì thế, hàm `json_to_category` trong `nghien_cuu.py` tạo lại tuple ở từng nút trước khi gọi `category_report`.

Chuỗi JSON nằm trong biến `JULY_JSON`. Kết quả mong đợi khi chạy `python nghien_cuu.py` sau khi hoàn thiện hàm báo cáo:

```text
Tháng 7: 195.000đ
  Ăn uống: 125.000đ
    Cà phê: 35.000đ
  Di chuyển: 70.000đ
  Giải trí: 0đ
```

Ví dụ nghiên cứu có hỗ trợ AI theo mức AI-1. [Tài liệu Python 3.12 về module json](https://docs.python.org/3.12/library/json.html)
