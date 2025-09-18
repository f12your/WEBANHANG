# Hướng dẫn Hệ thống Giao hàng Số

## Tổng quan

Hệ thống đã được cập nhật để phù hợp với mô hình kinh doanh sản phẩm số thực tế, nơi khách hàng nhận được key/license/link thay vì tải xuống file.

## Thay đổi chính

### 1. Model Product
- **Thay đổi từ:** `file_url` (link tải file)
- **Thay đổi thành:** 
  - `delivery_type`: Loại giao hàng (key, license, link, code)
  - `delivery_content`: Nội dung giao hàng (key/license/link thực tế)

### 2. Các loại giao hàng hỗ trợ

#### Key/License Key
- **Mô tả:** Mã kích hoạt phần mềm, game, ứng dụng
- **Ví dụ:** `ABC123-DEF456-GHI789-JKL012`
- **Sử dụng:** Nhập vào phần mềm để kích hoạt

#### License Code
- **Mô tả:** Mã bản quyền, serial number
- **Ví dụ:** `SN-2024-123456789`
- **Sử dụng:** Đăng ký bản quyền phần mềm

#### Link truy cập
- **Mô tả:** Đường link đến dịch vụ, tài khoản premium
- **Ví dụ:** `https://premium-service.com/access/abc123`
- **Sử dụng:** Truy cập dịch vụ trực tuyến

#### Mã kích hoạt
- **Mô tả:** Code để sử dụng dịch vụ, coupon
- **Ví dụ:** `ACTIVATE2024`, `PROMO50OFF`
- **Sử dụng:** Nhập vào website/dịch vụ

## Quy trình giao hàng mới

### 1. Admin cấu hình sản phẩm
1. Vào **Admin > Sản phẩm > Thêm sản phẩm**
2. Chọn **Loại giao hàng** (Key/License Key, License Code, Link truy cập, Mã kích hoạt)
3. Nhập **Nội dung giao hàng** (key/license/link thực tế)
4. Lưu sản phẩm

### 2. Khách hàng mua hàng
1. Thêm sản phẩm vào giỏ hàng
2. Thanh toán
3. Nhận thông tin sản phẩm số ngay lập tức

### 3. Giao hàng tự động
- Hệ thống tự động gửi thông tin sản phẩm số sau khi thanh toán
- Khách hàng nhận được key/license/link ngay lập tức
- Không cần chờ admin xử lý thủ công

## Tính năng quản lý

### 1. Trang quản lý giao hàng số
- **URL:** `/admin/delivery-manager`
- **Chức năng:**
  - Xem tất cả sản phẩm và nội dung giao hàng
  - Cập nhật nội dung giao hàng
  - Copy nội dung giao hàng
  - Xem chi tiết nội dung

### 2. Trang chi tiết đơn hàng
- **URL:** `/order/<order_id>`
- **Chức năng:**
  - Hiển thị thông tin sản phẩm đã mua
  - Hiển thị key/license/link đã nhận
  - Copy nội dung giao hàng
  - In đơn hàng

## Lợi ích của hệ thống mới

### 1. Tự động hóa hoàn toàn
- Không cần admin xử lý thủ công
- Giao hàng ngay lập tức sau thanh toán
- Giảm thiểu lỗi do con người

### 2. Bảo mật cao
- Key/license được lưu trữ an toàn trong database
- Chỉ khách hàng đã thanh toán mới nhận được
- Không có rủi ro mất file hoặc link hỏng

### 3. Quản lý dễ dàng
- Tập trung tất cả key/license tại một nơi
- Dễ dàng cập nhật và quản lý
- Theo dõi được tình trạng giao hàng

### 4. Trải nghiệm khách hàng tốt
- Nhận sản phẩm ngay lập tức
- Thông tin rõ ràng, dễ hiểu
- Có thể copy và lưu trữ dễ dàng

## Cách sử dụng cho Admin

### Thêm sản phẩm mới
1. Vào **Admin > Sản phẩm > Thêm sản phẩm**
2. Điền thông tin cơ bản (tên, mô tả, giá, hình ảnh)
3. Chọn **Loại giao hàng**
4. Nhập **Nội dung giao hàng** (key/license/link)
5. Lưu sản phẩm

### Quản lý giao hàng
1. Vào **Admin > Giao hàng số**
2. Xem danh sách tất cả sản phẩm
3. Cập nhật nội dung giao hàng nếu cần
4. Copy nội dung để sử dụng

### Theo dõi đơn hàng
1. Vào **Admin > Đơn hàng**
2. Xem danh sách đơn hàng
3. Kiểm tra trạng thái giao hàng
4. Hỗ trợ khách hàng nếu cần

## Cách sử dụng cho Khách hàng

### Mua sản phẩm
1. Duyệt sản phẩm trên website
2. Thêm vào giỏ hàng
3. Thanh toán
4. Nhận thông tin sản phẩm số ngay lập tức

### Xem đơn hàng
1. Vào **Đơn hàng của tôi**
2. Click **Xem chi tiết** trên đơn hàng
3. Xem thông tin sản phẩm số đã nhận
4. Copy key/license/link để sử dụng

## Lưu ý quan trọng

### 1. Bảo mật
- Không chia sẻ key/license với người khác
- Lưu trữ thông tin an toàn
- Kiểm tra kỹ trước khi sử dụng

### 2. Hỗ trợ khách hàng
- Chuẩn bị sẵn key/license dự phòng
- Có quy trình hỗ trợ khi có vấn đề
- Hướng dẫn khách hàng cách sử dụng

### 3. Quản lý inventory
- Theo dõi số lượng key/license còn lại
- Cập nhật khi hết hàng
- Có kế hoạch bổ sung inventory

## Troubleshooting

### Key/License không hoạt động
1. Kiểm tra lại nội dung đã copy
2. Xác nhận với admin về tính hợp lệ
3. Kiểm tra thời hạn sử dụng

### Khách hàng không nhận được thông tin
1. Kiểm tra trạng thái đơn hàng
2. Xem lại trang chi tiết đơn hàng
3. Liên hệ admin để được hỗ trợ

### Lỗi hệ thống
1. Kiểm tra log lỗi
2. Xác nhận database connection
3. Restart ứng dụng nếu cần
