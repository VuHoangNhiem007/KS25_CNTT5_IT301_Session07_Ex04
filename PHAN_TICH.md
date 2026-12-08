
# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lộ trình | Danh sách route | Hiển thị các điểm theo thứ tự, cách nhau bằng -> | Lộ trình rỗng: Lộ trình trống. |
| Chèn điểm dừng | Vị trí (int), tên điểm (str) | Đã chèn vào vị trí <i> (dịch <k> điểm). | Vị trí phải là số nguyên; Vị trí phải từ 1 đến n+1; Tên điểm dừng phải có từ 1 đến 40 ký tự |
| Xóa điểm dừng | Vị trí (int) | Đã xóa <tên> (dịch <k> điểm). | Vị trí phải là số nguyên; Vị trí phải từ 1 đến n; lộ trình rỗng: Vị trí phải từ 1 đến 0 |
| Đảo ngược | Không cần nhập thêm | Đã đảo ngược (<k> lần đổi chỗ). | Lộ trình rỗng hoặc một điểm vẫn xử lý được. |
| Xoay lộ trình | Vị trí k (int) | Đã xoay (<k> lần đổi chỗ). | Vị trí phải là số nguyên; Vị trí phải từ 1 đến n |
| Thoát | Lựa chọn 5 | Chúc tài xế giao hàng thuận lợi! | Lựa chọn không hợp lệ. |

## 2. Luồng chương trình

Bước 1: Tạo lộ trình ban đầu bằng make_route().

Bước 2: Hiển thị menu chính gồm 5 chức năng.

Bước 3: Nhận lựa chọn của người dùng.

- Chọn 1: Hiển thị các điểm dừng theo thứ tự.
- Chọn 2: Nhập vị trí và tên điểm, gọi insert_stop() để chèn.
- Chọn 3: Nhập vị trí, gọi remove_stop() để xóa.
- Chọn 4: Hiển thị menu phụ:
  + Chọn 1: Gọi reverse_route() để đảo ngược.
  + Chọn 2: Nhập vị trí k, gọi rotate_route() để xoay lộ trình.
- Chọn 5: Thoát chương trình.

Bước 4: Nếu nhập sai dữ liệu thì bắt ValueError và in thông báo lỗi.

Bước 5: Nếu chưa chọn thoát thì quay lại menu chính.

## 3. Số điểm phải dịch

Gọi n là số điểm dừng ban đầu.

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | n điểm | n - pos + 1 điểm | 0 điểm | O(n) |
| Xóa | n - 1 điểm | n - pos điểm | 0 điểm | O(n) |

Giải thích:

- Chèn ở đầu: phải dịch toàn bộ n điểm sang phải.
- Chèn ở giữa: chỉ dịch các điểm từ vị trí chèn đến cuối.
- Chèn ở cuối: không phải dịch điểm nào.
- Xóa ở đầu: tất cả n - 1 điểm phía sau phải dịch sang trái.
- Xóa ở giữa: chỉ dịch các điểm phía sau vị trí xóa.
- Xóa ở cuối: không phải dịch điểm nào.

Cả hai thao tác có độ phức tạp xấu nhất O(n).

## 4. Xoay bằng ba lần đảo

Lộ trình ban đầu:

Kho Quận 1 -> Chợ Bến Thành -> Nhà thờ Đức Bà -> Landmark 81 -> Thảo Điền

Bắt đầu từ điểm thứ k = 3.

Thực hiện ba lần đảo:

| Bước | Lộ trình sau bước |
|---|---|
| Ban đầu | Kho Quận 1 -> Chợ Bến Thành -> Nhà thờ Đức Bà -> Landmark 81 -> Thảo Điền |
| Đảo đoạn đầu | Chợ Bến Thành -> Kho Quận 1 -> Nhà thờ Đức Bà -> Landmark 81 -> Thảo Điền |
| Đảo đoạn sau | Chợ Bến Thành -> Kho Quận 1 -> Thảo Điền -> Landmark 81 -> Nhà thờ Đức Bà |
| Đảo cả list | Nhà thờ Đức Bà -> Landmark 81 -> Thảo Điền -> Kho Quận 1 -> Chợ Bến Thành |

Giải thích:

Lần 1: Đảo đoạn trước điểm bắt đầu k.

Lần 2: Đảo đoạn từ điểm k đến cuối danh sách.

Lần 3: Đảo toàn bộ danh sách.

Sau ba lần đảo, các điểm trước vị trí k được chuyển xuống cuối, các điểm từ vị trí k trở đi được đưa lên đầu và thứ tự ban đầu của từng nhóm được giữ nguyên.

Số lần đổi chỗ:

- Đảo đoạn đầu: floor((k - 1) / 2).
- Đảo đoạn sau: floor((n - k + 1) / 2).
- Đảo cả list: floor(n / 2).

Tổng số lần đổi chỗ có độ phức tạp O(n).

Bộ nhớ phụ:

Cách dùng ba lần đảo chỉ sử dụng hai chỉ số và một biến đếm, không tạo danh sách mới nên bộ nhớ phụ O(1).

Nếu dùng cắt lát để xoay thì phải tạo danh sách mới, tốn thêm O(n) bộ nhớ.

Vì vậy ba lần đảo phù hợp với lộ trình có hàng trăm nghìn điểm dừng.
