# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Cách xem (`1`/`2`, `str`) | Từng dòng có STT theo thứ tự bảng hoặc theo doanh số giảm dần | Bảng rỗng: `Chưa có nhân viên nào.`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2 (2 thao tác) | Thao tác (`1`/`2`, `str`), mã NV (`str`), và doanh số cộng thêm (`str`) nếu chọn `1` | Cộng: `Đã cập nhật: <mã> \| <tên> \| <ds> triệu`; Xóa: `Đã xóa <mã> - <tên>. Còn <n> nhân viên.` | `Lỗi: Không có nhân viên <MÃ>`, `Lỗi: Doanh số phải là số nguyên dương`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 3 | Không cần nhập thêm (dùng `staff`) | Hai dòng `Cao nhất: ...` và `Thấp nhất: ...` (bằng nhau lấy người đứng trước) | Bảng rỗng: `Chưa có nhân viên nào.` |
| 4 (2 thống kê) | Cách thống kê (`1`/`2`, `str`), ngưỡng KPI (`str`) nếu chọn `1` | KPI: `Đạt KPI <ngưỡng> triệu: <k>/<n> nhân viên.`; TB: `Doanh số trung bình: <x,y> triệu.` | `Lỗi: Ngưỡng KPI phải là số nguyên dương`; TB khi bảng rỗng: `Chưa có nhân viên nào.`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| Menu chính, menu phụ | Lựa chọn phím (`str`) | Chạy chức năng 1-4; chọn `5` in `Đã chốt bảng doanh số. Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; menu phụ sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

- Khởi tạo danh sách `staff = make_staff()`.
- Lặp menu chính `while True`, gọi `show_menu()` và nhận lựa chọn.
- Nếu chọn `1` gọi `view_menu(staff)`; chọn `2` gọi `update_menu(staff)`; chọn `3` kiểm tra bảng rỗng rồi gọi `best_and_worst(staff)`; chọn `4` gọi `stats_menu(staff)`; chọn `5` in thông báo chốt bảng và dừng.
- Mọi lỗi nhập liệu hoặc lựa chọn sai đều được xử lý tại chỗ để chương trình tiếp tục chạy an toàn.

## 3. Xếp hạng: sort() hay sorted()

- `list.sort()` sắp xếp tại chỗ (in-place) nên sẽ làm đổi thứ tự của `staff` ban đầu, ảnh hưởng bảng chấm công.
- `sorted()` trả về một danh sách mới, giữ nguyên thứ tự gốc của `staff` và vẫn giữ thứ tự tương đối khi doanh số bằng nhau.
- Chọn `sorted()` vì yêu cầu bắt buộc không làm thay đổi thứ tự trong bảng gốc; bộ nhớ phụ thêm là $O(n)$ cho danh sách kết quả mới.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | $O(n)$ | $O(1)$ |
| Sắp xếp rồi lấy đầu, cuối | $O(n \log n)$ | $O(n)$ (với `sorted()`) |

