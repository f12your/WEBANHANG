# Digital Store - Web Bán Hàng Sản Phẩm Số

Một ứng dụng web bán hàng sản phẩm số được xây dựng bằng Flask với giao diện admin và người dùng riêng biệt.

## Tính năng chính

### Giao diện người dùng
- 🏠 Trang chủ với sản phẩm nổi bật
- 🛍️ Danh sách sản phẩm với bộ lọc theo danh mục
- 🔍 Tìm kiếm sản phẩm
- 📱 Chi tiết sản phẩm
- 🛒 Giỏ hàng và thanh toán
- 📋 Quản lý đơn hàng
- 👤 Đăng ký/Đăng nhập

### Giao diện admin
- 📊 Dashboard với thống kê tổng quan
- 📦 Quản lý sản phẩm (thêm, sửa, xóa)
- 📋 Quản lý đơn hàng
- 👥 Quản lý người dùng
- 📈 Thống kê doanh thu

### Sản phẩm số
- 💻 Phần mềm máy tính
- 📚 Sách điện tử (E-books)
- 🎵 Nhạc số
- 🎮 Trò chơi điện tử
- 🎨 Mẫu thiết kế (Templates)

## Cài đặt và chạy

### Yêu cầu hệ thống
- Python 3.7+
- pip

### Cài đặt

1. **Clone repository**
```bash
git clone <repository-url>
cd digital-store
```

2. **Cài đặt dependencies**
```bash
pip install -r requirements.txt
```

3. **Chạy ứng dụng**
```bash
python app.py
```

4. **Truy cập ứng dụng**
- Giao diện người dùng: http://localhost:5000
- Giao diện admin: http://localhost:5000/admin

## Tài khoản mặc định

### Admin
- **Username:** admin
- **Password:** admin123
- **Quyền:** Quản lý toàn bộ hệ thống

### Người dùng
- **Username:** user
- **Password:** user123
- **Quyền:** Mua sắm và quản lý đơn hàng

## Cấu trúc dự án

```
digital-store/
├── app.py                 # File chính của ứng dụng Flask
├── requirements.txt       # Danh sách dependencies
├── README.md             # Hướng dẫn sử dụng
├── templates/            # Templates HTML
│   ├── base.html         # Template cơ sở
│   ├── auth/            # Templates đăng nhập/đăng ký
│   ├── user/            # Templates giao diện người dùng
│   └── admin/            # Templates giao diện admin
├── static/              # File tĩnh
│   ├── css/
│   │   └── style.css    # CSS tùy chỉnh
│   └── js/
│       └── main.js      # JavaScript tùy chỉnh
└── digital_store.db     # Database SQLite (tự động tạo)
```

## Models

### User
- Thông tin người dùng và admin
- Hệ thống phân quyền

### Category
- Danh mục sản phẩm

### Product
- Thông tin sản phẩm số
- Giá, hình ảnh, link tải xuống

### Cart
- Giỏ hàng của người dùng

### Order & OrderItem
- Đơn hàng và chi tiết đơn hàng

## API Endpoints

### Người dùng
- `GET /` - Trang chủ
- `GET /products` - Danh sách sản phẩm
- `GET /product/<id>` - Chi tiết sản phẩm
- `GET /cart` - Giỏ hàng
- `GET /orders` - Đơn hàng của tôi
- `POST /login` - Đăng nhập
- `POST /register` - Đăng ký

### Admin
- `GET /admin` - Dashboard admin
- `GET /admin/products` - Quản lý sản phẩm
- `POST /admin/products/add` - Thêm sản phẩm
- `GET /admin/orders` - Quản lý đơn hàng

## Tính năng nâng cao

### Responsive Design
- Giao diện thân thiện với mobile
- Bootstrap 5 cho UI hiện đại

### Bảo mật
- Mã hóa mật khẩu với Werkzeug
- Session management với Flask-Login
- Phân quyền admin/user

### UX/UI
- Animation và transition mượt mà
- Loading states
- Flash messages
- Search suggestions

## Phát triển

### Thêm sản phẩm mới
1. Đăng nhập với tài khoản admin
2. Vào Admin > Sản phẩm > Thêm sản phẩm
3. Điền thông tin và lưu

### Tùy chỉnh giao diện
- Chỉnh sửa `static/css/style.css` cho styling
- Chỉnh sửa `static/js/main.js` cho JavaScript
- Chỉnh sửa templates trong `templates/`

### Thêm tính năng
- Thêm routes mới trong `app.py`
- Tạo templates tương ứng
- Cập nhật models nếu cần

## Troubleshooting

### Lỗi thường gặp

1. **ModuleNotFoundError**
```bash
pip install -r requirements.txt
```

2. **Database không tạo được**
```bash
# Xóa file digital_store.db nếu có
rm digital_store.db
python app.py
```

3. **Port đã được sử dụng**
```bash
# Thay đổi port trong app.py
app.run(debug=True, port=5001)
```

## Đóng góp

1. Fork repository
2. Tạo feature branch
3. Commit changes
4. Push to branch
5. Tạo Pull Request

## License

MIT License - Xem file LICENSE để biết thêm chi tiết.

## Liên hệ

Nếu có câu hỏi hoặc góp ý, vui lòng tạo issue trên GitHub.

---

**Lưu ý:** Đây là phiên bản demo. Trong môi trường production, cần:
- Cấu hình database production (PostgreSQL, MySQL)
- Thiết lập HTTPS
- Cấu hình email service
- Backup database
- Monitoring và logging
