# Bài 12 – Phân tích và thiết kế

## 1. Input/Output

| Hàm | Input | Output |
|---|---|---|
| add_song | code, title, artist: str | str thông báo Đã thêm: ...; chuẩn hóa bằng strip, upper, title; thêm được cả khi rỗng hoặc vừa xóa hết |
| count_by_artist | artist: str | int số bài; tên khác hoa thường được chuẩn hóa; không có hoặc rỗng trả 0 |
| remove_by_artist | artist: str | str Đã bỏ k bài của Tên.; nếu không có hoặc rỗng trả Không có bài nào của Tên. |
| to_lines | Không có tham số ngoài self | list[str] đánh số từ 1 theo thứ tự hiện tại; rỗng trả ['Danh sách phát đang trống.'] |

Năm bẫy: (1) Chuẩn hóa mã và ca sĩ, giữ nguyên chữ hoa thường của tên bài sau strip. (2) Xóa các bài liền nhau ở đầu: head chuyển đến ZM003, số bài giảm 3 khi bỏ Hoàng Lan. (3) Xóa Thu An khỏi danh sách gốc: tail trở về ZM004, thêm ZM007 nối ngay sau ZM004. (4) Xóa hết hai bài Hoàng Lan: head và tail đều None, size = 0, thêm mới vẫn được. (5) Không có Lê Vy: trả thông báo không có bài, giữ nguyên cấu trúc.

## 2. Giải pháp

Giữ previous (node cuối được giữ lại), current (node đang xét) và next_node (node kế tiếp trước khi sửa liên kết). Khi xóa, nối previous.next với next_node; nếu previous là None thì cập nhật head. Không tiến previous khi xóa. current luôn tiến đến next_node để kiểm tra từng node đúng một lần, kể cả các node liên tiếp. Cuối vòng lặp, tail = previous; nếu xóa hết thì previous là None. Mỗi lần xóa giảm size một đơn vị. Node cuối được giữ có next = None do liên kết được cập nhật khi xóa các node phía sau.

## 3. Chạy tay khi bỏ Hoàng Lan

Các mã viết tắt 001–006 tương ứng ZM001–ZM006. Bảng ghi trạng thái sau mỗi bước.

| Node vừa xét | Hành động | previous | current kế tiếp | Danh sách | size |
|---|---|---|---|---|---|
| Chưa xét | Khởi tạo | None | 001 | 001 → 002 → 003 → 004 → 005 → 006 | 6 |
| 001 | Xóa, đổi head | None | 002 | 002 → 003 → 004 → 005 → 006 | 5 |
| 002 | Xóa, đổi head | None | 003 | 003 → 004 → 005 → 006 | 4 |
| 003 | Giữ | 003 | 004 | 003 → 004 → 005 → 006 | 4 |
| 004 | Xóa, nối 003 với 005 | 003 | 005 | 003 → 005 → 006 | 3 |
| 005 | Giữ | 005 | 006 | 003 → 005 → 006 | 3 |
| 006 | Giữ | 006 | None | 003 → 005 → 006 | 3 |

Kết thúc: head = ZM003, tail = ZM006, tail.next = None, size = 3. Trả về `Đã bỏ 3 bài của Hoàng Lan.`

## 4. Mã giả

```text
artist = chuẩn hóa artist
previous = None
current = head
removed = 0
while current != None:
    next_node = current.next
    if ca sĩ của current == artist:
        if previous == None: head = next_node
        else: previous.next = next_node
        current.next = None
        size -= 1
        removed += 1
    else:
        previous = current
    current = next_node
tail = previous
if removed == 0: trả thông báo không có bài
else: trả thông báo đã bỏ removed bài
```

## 5. Chi phí

| Hàm | Thời gian | Bộ nhớ phụ (kể cả kết quả) |
|---|---|---|
| add_song | O(1) | O(1) |
| count_by_artist | O(n) | O(1) |
| remove_by_artist | O(n) | O(1) |
| to_lines | O(n) | O(n) |

Giả sử độ dài chuỗi mỗi bài bị chặn. Thêm cuối dùng tail nên không cần duyệt. Hai hàm đếm và xóa duyệt mỗi node một lần. to_lines tạo list kết quả theo yêu cầu, không dùng list để lưu playlist. Tìm và xóa từng bài nhiều lần có thể tốn O(n²), ví dụ n/2 bài cần xóa nằm sau n/2 bài được giữ, mỗi lần tìm lại từ đầu. Không tạo danh sách liên kết mới.
