# Phân tích và thiết kế: lịch sử xem Galaxy Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ                                   | Thông báo trong các bẫy                   |
| ----------- | ----------------------- | -------------------------------------------------------------- | --------------------------------------------- |
| 1           | int                     | In ra danh sách                                               | Lịch sử xem hiện đang trống              |
| 2           | str                     | Đã ghi phim vào lịch sử                                   | Vui lòng nhập tên đúng với định dạng |
| 3           |                         | Xóa node cuối bằng remove_last, tức phim mới nhất        | Lịch sử xem đang trống                    |
| 4           | str                     | Thêm phim vào đầu bằng add_first, tức vị trí cũ nhất | Tên trống hoặc dài hơn 40 ký tự        |
| 5           |                         | In ra thông báo thoát chương trình                       |                                               |

## 2. Luồng chương trình

Bước 1: Khởi tạo

Tạo lịch sử bằng make_history()

Khởi tạo head, tail và size

Giới hạn tối đa là 6 mục

Bước 2: Hiển thị menu chính

Nhập lựa chọn từ 1 đến 5

Nếu nhập 1: chuyển sang menu phụ xem lịch sử

Nếu nhập 2: yêu cầu nhập tên phim và kiểm tra dữ liệu

Nếu nhập 3: xóa phim mới nhất bằng remove_last

Nếu nhập 4: kiểm tra giới hạn và thêm phim cũ bằng add_first

Nếu nhập 5: kết thúc chương trình

Nếu nhập sai: thông báo lỗi và hiển thị lại menu

Bước 3: Xem lịch sử

Nếu size == 0: thông báo lịch sử đang trống

Nếu chọn 1: duyệt từ tail qua prev để in mới nhất trước

Nếu chọn 2: duyệt từ head qua next để in cũ nhất trước

In số lượng mục hiện có

Bước 4: Xem một phim

Nhập tên phim

Xóa khoảng trắng thừa ở hai đầu bằng strip()

Kiểm tra tên không được rỗng

Kiểm tra tên không dài hơn 40 ký tự

Nếu hợp lệ, gọi add_last

Nếu size > 6, gọi remove_first để bỏ phim cũ nhất

Bước 5: Xóa mục vừa xem

Nếu danh sách rỗng: báo lỗi

Nếu có dữ liệu: gọi remove_last

Nếu chỉ có một node, đặt cả head và tail về None

Giảm size đi 1

Bước 6: Nhập mục cũ từ thiết bị khác

Nhập tên phim

Kiểm tra tên không rỗng và không dài hơn 40 ký tự

Nếu size == 6: từ chối nhập thêm

Nếu còn chỗ: gọi add_first

Tăng size lên 1

## 3. Sơ đồ prev, next

3.1. Ban đầu có 3 node

head                                        tail
 |                                                 |
 v                                                v
NULL <- [A] <-> [B] <-> [C] -> NULL

A.prev = None

A.next = B

B.prev = A

B.next = C

C.prev = B

C.next = None

3.2. Sau remove_first() khi có 3 node

Xóa node A, cập nhật head sang B.

             head              tail
              |                  |
              v                  v
       NULL <- [B] <-> [C] -> NULL

Các bước:

head = head.next

head.prev = None

size -= 1

Node A được tách khỏi danh sách.

3.3. Sau remove_last() khi có 3 node

Xóa node C, cập nhật tail sang B.

       head              tail
        |                  |
        v                  v
NULL <- [A] <-> [B] -> NULL

Các bước:

tail = tail.prev

tail.next = None

size -= 1

Node C được tách khỏi danh sách.

3.4. remove_first() khi chỉ có 1 node

Trước khi xóa:

head, tail
    |
    v
NULL <- [A] -> NULL

Sau khi xóa:

head = None
tail = None
size = 0

Danh sách trở thành rỗng.

3.5. remove_last() khi chỉ có 1 node

Trước khi xóa:

head, tail
    |
    v
NULL <- [A] -> NULL

Sau khi xóa:

head = None
tail = None
size = 0

## 4. Danh sách đơn và danh sách đôi

| Thao tác             | Danh sách đơn (Big-O)                                     | Danh sách đôi (Big-O) | Ghi chú                                                                                                         |
| --------------------- | ------------------------------------------------------------ | ------------------------ | ---------------------------------------------------------------------------------------------------------------- |
| Thêm đầu           | O(1)                                                         | O(1)                     | Cập nhật head                                                                                                  |
| Thêm cuối           | O(n)                                                         | O(1)                     | Danh sách đơn phải duyệt đến cuối nếu không có tail; danh sách đôi có tail nên thêm trực tiếp |
| Xóa đầu            | O(1)                                                         | O(1)                     | Cập nhật head sang node tiếp theo.                                                                            |
| Xóa cuối            | O(n)                                                         | O(1)                     | Danh sách đơn phải tìm node đứng trước tail; danh sách đôi dùng`tail.prev`                        |
| In mới nhất trước | O(n) nếu phải đảo danh sách hoặc dùng cấu trúc phụ | O(n)                     | Danh sách đôi duyệt trực tiếp từ tail qua prev, không cần đảo danh sách                              |

Bộ nhớ thêm mỗi node:

Danh sách liên kết đơn: Mỗi node lưu dữ liệu và một con trỏ next

Danh sách liên kết đôi: Mỗi node lưu dữ liệu và hai con trỏ prev, next
