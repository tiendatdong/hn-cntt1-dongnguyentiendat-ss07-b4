# PHÂN TÍCH VÀ THIẾT KẾ - AHAMOVE ROUTE CLI

## 1. Input / Output

### Chức năng 1: Xem lộ trình

Input:

- Không có.

Output:

- Danh sách điểm dừng theo thứ tự hiện tại.

Bẫy:

- Lộ trình rỗng: thông báo theo quy định của chương trình.

### Chức năng 2: Chèn điểm dừng

Input:

- Vị trí chèn từ 1 đến n + 1.
- Tên điểm dừng.

Output:

- Chèn thành công và số điểm phải dịch.

Bẫy:

- Vị trí không phải số nguyên.
- Vị trí ngoài khoảng.
- Tên điểm dừng trống.

### Chức năng 3: Xóa điểm dừng

Input:

- Vị trí xóa từ 1 đến n.

Output:

- Tên điểm đã xóa.
- Số điểm phải dịch.

Bẫy:

- Lộ trình rỗng.
- Vị trí không hợp lệ.

### Chức năng 4: Sắp lại lộ trình

Input:

- 1: Đảo ngược lộ trình.
- 2: Nhập vị trí bắt đầu từ điểm thứ k.

Output:

- Lộ trình mới.
- Số lần đổi chỗ.

Bẫy:

- k không phải số nguyên.
- k ngoài khoảng 1 đến n.
- Menu phụ không hợp lệ.

### Chức năng 5: Thoát

Input:

- Lựa chọn 5.

Output:

- Đã đóng chương trình.

---

## 2. Số điểm phải dịch

Với n điểm dừng, vị trí i tính từ 1:

| Vị trí  |      Chèn |   Xóa |
| ------- | --------: | ----: |
| Đầu (1) |         n | n - 1 |
| Giữa    | n - i + 1 | n - i |
| Cuối    |         0 |     0 |

Giải thích:

- Chèn: dịch các phần tử từ cuối về vị trí cần chèn.
- Xóa: dịch các phần tử phía sau lên trước một vị trí.

Độ phức tạp:

- Chèn: O(n).
- Xóa: O(n).
- Xem lộ trình: O(n).

---

## 3. Phân tích rotate_route

Lộ trình ban đầu:

[Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền]

Yêu cầu bắt đầu từ điểm thứ 3.

Bước 1: Đảo đoạn trước k.

[Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền]

Bước 2: Đảo đoạn từ k đến cuối.

[Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà]

Bước 3: Đảo toàn bộ danh sách.

[Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành]

Kết quả đúng vì ba lần đảo đoạn tạo ra thứ tự mong muốn:

- Đưa phần tử thứ k lên đầu.
- Giữ nguyên thứ tự tương đối của các phần tử.
- Đưa các điểm trước k xuống cuối.

Số lần đổi chỗ:

floor((k - 1) / 2)

- floor((n - k + 1) / 2)
- floor(n / 2)

Độ phức tạp:

- Thời gian: O(n).
- Bộ nhớ phụ: O(1).

Ưu điểm:

- Không tạo list mới.
- Không sử dụng cắt lát.
- Thực hiện trực tiếp trên danh sách ban đầu.
