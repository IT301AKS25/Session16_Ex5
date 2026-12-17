
# Phân tích và thiết kế: tài khoản cảnh báo VietinBank

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Kiểm tra giao dịch | Số tài khoản, số tiền | CHẶN hoặc Cho phép chuyển tiền | Sai số tài khoản hoặc số tiền |
| Thêm tài khoản | Số tài khoản | Thêm thành công, tăng số lượng set | Sai định dạng hoặc tài khoản trùng |
| Kiểm tra một lô | Chuỗi tài khoản cách nhau dấu phẩy | Số bị chặn/tổng số và danh sách bị chặn | Có tài khoản sai định dạng hoặc phần tử rỗng |
| Đo tra cứu | n = 10.000, 20.000, 40.000 | Thời gian tra list và set | Không có dữ liệu nhập |
| Thoát | Lựa chọn 5 | Đóng chương trình | Lựa chọn ngoài 1–5 |

### Các bẫy dữ liệu

- Bỏ dấu cách và dấu gạch trước khi kiểm tra tài khoản.
- Tài khoản phải có từ 9 đến 14 chữ số.
- Số tiền phải là số nguyên từ 10.000 trở lên.
- Không cho phép thêm tài khoản đã tồn tại.
- Lô có phần tử rỗng hoặc sai định dạng phải báo lỗi.
- Lựa chọn menu sai không làm chương trình dừng.

## 2. Luồng chương trình

1. Gọi make_blacklist() để lấy danh sách mẫu.
2. Gọi build_index() để chuẩn hóa và chuyển danh sách thành set.
3. Hiển thị menu và nhận lựa chọn.
4. Thực hiện chức năng tương ứng:
   - Chức năng 1: Chuẩn hóa tài khoản, kiểm tra số tiền và tra cứu set.
   - Chức năng 2: Chuẩn hóa, kiểm tra trùng và thêm vào set.
   - Chức năng 3: Tách chuỗi theo dấu phẩy, chuẩn hóa và kiểm tra từng tài khoản.
   - Chức năng 4: Dùng timeit đo thời gian tra cứu list và set.
   - Chức năng 5: Thoát chương trình.
5. Nếu dữ liệu sai, bắt ValueError và in thông báo lỗi.
6. Quay lại menu cho đến khi người dùng chọn 5.

## 3. Số đo trên máy của bạn

| n | list (ms) | set (ms) | Tỉ lệ khi n gấp đôi |
|---|---:|---:|---|
| 10.000 | Điền số đo | Điền số đo | - |
| 20.000 | Điền số đo | Điền số đo | So với 10.000 |
| 40.000 | Điền số đo | Điền số đo | So với 20.000 |

Nhận xét:
- List tăng thời gian đáng kể khi số lượng tài khoản tăng.
- Set có thời gian tra cứu gần như không đổi khi n tăng.
- Cần sử dụng số đo thực tế trên máy để so sánh.

## 4. Big-O của in trên list và set

### List
- Tra cứu: O(n) trong trường hợp xấu nhất.
- Tra q tài khoản: O(q × n).

### Set
- Tra cứu trung bình: O(1).
- Tra q tài khoản: O(q) trung bình.
- Trường hợp xấu nhất: O(q × n) do va chạm băm.

## 5. Kết luận gửi ban quản lý

Nên chuyển danh sách cảnh báo từ list sang set.

List phải duyệt lần lượt các phần tử để tìm tài khoản, khiến thời gian tăng theo số lượng dữ liệu.

Set sử dụng bảng băm, hỗ trợ tra cứu trung bình O(1), phù hợp với hệ thống có hàng trăm nghìn tài khoản và hàng triệu lượt kiểm tra mỗi ngày.

Việc sử dụng set giúp giảm thời gian tra cứu, nâng cao hiệu suất và đáp ứng tốt hơn nhu cầu mở rộng dữ liệu.
