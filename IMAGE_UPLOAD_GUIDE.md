# Hướng dẫn Upload và Quản lý Hình ảnh

## Tính năng mới đã thêm

### 1. Upload hình ảnh cho sản phẩm
- **Thêm sản phẩm**: Có thể upload hình ảnh từ máy tính hoặc sử dụng URL
- **Chỉnh sửa sản phẩm**: Có thể thay đổi hình ảnh bằng cách upload file mới
- **Tự động resize**: Hình ảnh được tự động resize về kích thước tối ưu (800x600px)

### 2. Quản lý hình ảnh tập trung
- **Trang quản lý**: `/admin/image-manager`
- **Upload nhiều file**: Có thể upload nhiều hình ảnh cùng lúc
- **Phân loại thư mục**: Tự động phân loại vào thư mục `products` hoặc `icons`
- **Xóa hình ảnh**: Có thể xóa hình ảnh không cần thiết
- **Copy URL**: Dễ dàng copy URL hình ảnh để sử dụng

### 3. Định dạng hỗ trợ
- **PNG**: Định dạng tốt nhất cho hình ảnh có nền trong suốt
- **JPG/JPEG**: Định dạng phổ biến cho hình ảnh thông thường
- **GIF**: Hỗ trợ hình ảnh động
- **WEBP**: Định dạng hiện đại, kích thước file nhỏ

### 4. Tính năng bảo mật
- **Kiểm tra file type**: Chỉ cho phép upload các định dạng hình ảnh
- **Tên file unique**: Tự động tạo tên file duy nhất để tránh xung đột
- **Giới hạn kích thước**: Tối đa 16MB mỗi file
- **Tự động optimize**: Giảm chất lượng để tối ưu tốc độ tải

## Cách sử dụng

### Upload hình ảnh khi thêm sản phẩm
1. Vào **Admin > Sản phẩm > Thêm sản phẩm**
2. Chọn file hình ảnh từ máy tính
3. Hoặc nhập URL hình ảnh từ internet
4. Lưu sản phẩm

### Upload hình ảnh hàng loạt
1. Vào **Admin > Hình ảnh**
2. Click **Upload hình ảnh**
3. Chọn nhiều file cùng lúc
4. Chọn thư mục (products/icons)
5. Click **Upload**

### Quản lý hình ảnh
1. Vào **Admin > Hình ảnh**
2. Xem tất cả hình ảnh đã upload
3. **Copy URL**: Click icon copy để copy URL
4. **Xóa**: Click icon thùng rác để xóa

## Cấu trúc thư mục

```
static/uploads/
├── products/          # Hình ảnh sản phẩm
│   ├── uuid1.jpg
│   ├── uuid2.png
│   └── ...
└── icons/             # Icon và hình ảnh khác
    ├── uuid3.svg
    ├── uuid4.png
    └── ...
```

## API Endpoints

### Upload hình ảnh
```
POST /admin/upload-image
Content-Type: multipart/form-data
- image: file(s)
- folder: string (products|icons)
```

### Xóa hình ảnh
```
POST /admin/delete-image
Content-Type: application/json
{
  "image_path": "products/uuid.jpg"
}
```

### Lấy danh sách hình ảnh
```
GET /admin/get-images
Response: {
  "images": ["products/uuid1.jpg", "icons/uuid2.png"]
}
```

## Lưu ý quan trọng

1. **Backup**: Luôn backup hình ảnh quan trọng
2. **Tối ưu**: Upload hình ảnh đã được tối ưu để giảm thời gian tải
3. **SEO**: Sử dụng tên file có ý nghĩa cho SEO
4. **CDN**: Có thể tích hợp CDN để tăng tốc độ tải hình ảnh

## Troubleshooting

### Lỗi upload
- Kiểm tra định dạng file (chỉ PNG, JPG, JPEG, GIF, WEBP)
- Kiểm tra kích thước file (tối đa 16MB)
- Kiểm tra quyền ghi thư mục uploads

### Hình ảnh không hiển thị
- Kiểm tra đường dẫn file
- Kiểm tra quyền đọc file
- Kiểm tra cấu hình web server

### Hiệu suất chậm
- Tối ưu hình ảnh trước khi upload
- Sử dụng định dạng WEBP
- Cân nhắc sử dụng CDN
