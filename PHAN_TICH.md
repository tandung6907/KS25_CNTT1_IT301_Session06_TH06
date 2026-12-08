# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Thêm giá | Chuỗi số nguyên từ 1.000 đến 10.000.000 | Thêm vào cuối danh sách; in `Đã thêm phiên <số phiên>.` | Sai định dạng hoặc ngoài khoảng: `Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000` |
| Xem phiên gần nhất | Số nguyên dương `k` | In các giá gần nhất theo thứ tự cũ đến mới và `Trung bình <số giá lấy được> phiên: <giá>` (làm tròn xuống) | `k` không phải số nguyên dương: `Lỗi: Số phiên phải là số nguyên dương`; nếu `k` lớn hơn số phiên thì lấy tất cả; danh sách rỗng trả `([], None)` |
| Mua bán tốt nhất | Danh sách giá phiên theo thứ tự thời gian | In phiên mua, phiên bán và lãi cao nhất | Rỗng, một phiên hoặc giá chỉ giảm/đi ngang: `Không có cách mua bán nào có lãi.`; khi hòa lãi, chọn phiên bán sớm rồi phiên mua sớm |
| Đo hiệu năng | Cỡ dữ liệu 50.000, 100.000, 200.000 | In thời gian trung bình `best_trade` và `sys.getsizeof` của list | List đo chỉ gồm kích thước list, không gồm các đối tượng số |
| Thoát | Lựa chọn `5` | In lời nhắc học tập và kết thúc | Lựa chọn khác `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

Khởi tạo giá mẫu, in menu và lặp đến khi chọn thoát. Mỗi lựa chọn gọi hàm nghiệp vụ tương ứng; dữ liệu nhập sai được báo lỗi và quay lại menu.

`best_trade`: giữ giá thấp nhất và phiên xuất hiện sớm nhất; với mỗi phiên mới, tính lãi nếu bán ở phiên đó, cập nhật kết quả chỉ khi lãi lớn hơn, rồi cập nhật giá thấp nhất. Vì chỉ xét giá ở các phiên trước nên luôn mua trước bán.

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | `n(n-1)/2` = 124.999.750.000 cặp | Thời gian O(n²), bộ nhớ phụ O(1) | Ngoại suy theo tốc độ duyệt đo được khoảng 4 giờ; quá chậm |
| Một lượt | Tối đa khoảng `4(n-1)` điều kiện so sánh trong vòng lặp | Thời gian O(n), bộ nhớ phụ O(1) | Khoảng 0,06 giây theo phép đo dưới đây |

Chạy tay trên 10 phiên mẫu:

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | 97.500 | 1 (97.500) | Chưa có |
| 2 | 98.200 | 1 (97.500) | 700 (mua 1, bán 2) |
| 3 | 96.800 | 3 (96.800) | 700 (mua 1, bán 2) |
| 4 | 95.400 | 4 (95.400) | 700 (mua 1, bán 2) |
| 5 | 99.100 | 4 (95.400) | 3.700 (mua 4, bán 5) |
| 6 | 101.300 | 4 (95.400) | 5.900 (mua 4, bán 6) |
| 7 | 100.200 | 4 (95.400) | 5.900 (mua 4, bán 6) |
| 8 | 102.800 | 4 (95.400) | 7.400 (mua 4, bán 8) |
| 9 | 101.900 | 4 (95.400) | 7.400 (mua 4, bán 8) |
| 10 | 103.500 | 4 (95.400) | 8.100 (mua 4, bán 10) |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo:

Python 3.14.6, Windows 11. Thời gian là trung bình 5 lần chạy; giá trị thay đổi theo máy và tải hệ thống.

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | 5,99 | 444.376 |
| 100.000 | 11,69 (x1,95) | 800.984 (x1,80) |
| 200.000 | 23,07 (x1,97) | 1.624.056 (x2,03) |

Khi `n` gấp đôi, thời gian gần gấp đôi và bộ nhớ list xấp xỉ gấp đôi. `sys.getsizeof` của list không tính bộ nhớ các số nguyên được list tham chiếu.
