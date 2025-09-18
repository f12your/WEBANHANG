from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from datetime import datetime
import os
from PIL import Image
import uuid

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///digital_store.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Upload configuration
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    cart_items = db.relationship('Cart', backref='user', lazy=True)
    orders = db.relationship('Order', backref='user', lazy=True)

class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    products = db.relationship('Product', backref='category', lazy=True)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.String(200))
    # Thay đổi từ file_url sang delivery_type và delivery_content
    delivery_type = db.Column(db.String(20), default='key')  # 'key', 'license', 'link', 'code'
    delivery_content = db.Column(db.Text)  # Nội dung key/license/link
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Cart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)
    quantity = db.Column(db.Integer, default=1)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    product = db.relationship('Product', backref='cart_items', lazy=True)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    total_amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), default='pending')  # pending, paid, delivered
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    order_items = db.relationship('OrderItem', backref='order', lazy=True)

class OrderItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('order.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)
    product = db.relationship('Product', backref='order_items', lazy=True)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Helper functions for file upload
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_image(file, folder):
    if file and allowed_file(file.filename):
        # Generate unique filename
        filename = secure_filename(file.filename)
        name, ext = os.path.splitext(filename)
        unique_filename = f"{uuid.uuid4()}{ext}"
        
        # Create folder if it doesn't exist
        folder_path = os.path.join(app.config['UPLOAD_FOLDER'], folder)
        os.makedirs(folder_path, exist_ok=True)
        
        # Save file
        file_path = os.path.join(folder_path, unique_filename)
        file.save(file_path)
        
        # Resize image if it's too large
        try:
            with Image.open(file_path) as img:
                # Resize to max 800x600 while maintaining aspect ratio
                img.thumbnail((800, 600), Image.Resampling.LANCZOS)
                img.save(file_path, optimize=True, quality=85)
        except Exception as e:
            print(f"Error resizing image: {e}")
        
        return f"uploads/{folder}/{unique_filename}"
    return None

def delete_image(image_path):
    if image_path and image_path.startswith('uploads/'):
        full_path = os.path.join('static', image_path)
        if os.path.exists(full_path):
            try:
                os.remove(full_path)
                return True
            except Exception as e:
                print(f"Error deleting image: {e}")
    return False

# Routes
@app.route('/uploads/<path:filename>')
def uploaded_file(filename):
    return send_from_directory('static/uploads', filename)

@app.route('/admin/upload-image', methods=['POST'])
@login_required
def admin_upload_image():
    if not current_user.is_admin:
        return jsonify({'error': 'Unauthorized'}), 403
    
    if 'image' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    files = request.files.getlist('image')
    folder = request.form.get('folder', 'products')
    
    uploaded_files = []
    for file in files:
        if file.filename:
            image_path = save_image(file, folder)
            if image_path:
                uploaded_files.append(image_path)
    
    if uploaded_files:
        return jsonify({'success': True, 'files': uploaded_files})
    else:
        return jsonify({'error': 'No files were uploaded'}), 400

@app.route('/admin/delete-image', methods=['POST'])
@login_required
def admin_delete_image():
    if not current_user.is_admin:
        return jsonify({'error': 'Unauthorized'}), 403
    
    data = request.get_json()
    image_path = data.get('image_path')
    
    if not image_path:
        return jsonify({'error': 'No image path provided'}), 400
    
    if delete_image(image_path):
        return jsonify({'success': True})
    else:
        return jsonify({'error': 'Failed to delete image'}), 500

@app.route('/admin/get-images')
@login_required
def admin_get_images():
    if not current_user.is_admin:
        return jsonify({'error': 'Unauthorized'}), 403
    
    images = []
    upload_dir = app.config['UPLOAD_FOLDER']
    
    for folder in ['products', 'icons']:
        folder_path = os.path.join(upload_dir, folder)
        if os.path.exists(folder_path):
            for filename in os.listdir(folder_path):
                if allowed_file(filename):
                    images.append(f"{folder}/{filename}")
    
    return jsonify({'images': images})

@app.route('/admin/image-manager')
@login_required
def admin_image_manager():
    if not current_user.is_admin:
        flash('Bạn không có quyền truy cập trang admin!', 'error')
        return redirect(url_for('index'))
    
    return render_template('admin/image_manager.html')

@app.route('/admin/delivery-manager')
@login_required
def admin_delivery_manager():
    if not current_user.is_admin:
        flash('Bạn không có quyền truy cập trang admin!', 'error')
        return redirect(url_for('index'))
    
    products = Product.query.all()
    return render_template('admin/delivery_manager.html', products=products)

@app.route('/admin/update-delivery', methods=['POST'])
@login_required
def admin_update_delivery():
    if not current_user.is_admin:
        return jsonify({'error': 'Unauthorized'}), 403
    
    product_id = request.form.get('product_id')
    delivery_type = request.form.get('delivery_type')
    delivery_content = request.form.get('delivery_content')
    
    if not product_id or not delivery_type or not delivery_content:
        return jsonify({'error': 'Missing required fields'}), 400
    
    product = Product.query.get_or_404(product_id)
    product.delivery_type = delivery_type
    product.delivery_content = delivery_content
    
    db.session.commit()
    
    return jsonify({'success': True})

@app.route('/')
def index():
    categories = Category.query.all()
    products = Product.query.filter_by(is_active=True).limit(8).all()
    return render_template('user/index.html', categories=categories, products=products)

@app.route('/products')
def products():
    category_id = request.args.get('category')
    search = request.args.get('search')
    
    query = Product.query.filter_by(is_active=True)
    
    if category_id:
        query = query.filter_by(category_id=category_id)
    
    if search:
        query = query.filter(Product.name.contains(search))
    
    products = query.all()
    categories = Category.query.all()
    
    return render_template('user/products.html', products=products, categories=categories)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template('user/product_detail.html', product=product)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            next_page = request.args.get('next')
            if user.is_admin:
                return redirect(next_page) if next_page else redirect(url_for('admin_dashboard'))
            else:
                return redirect(next_page) if next_page else redirect(url_for('index'))
        else:
            flash('Tên đăng nhập hoặc mật khẩu không đúng!', 'error')
    
    return render_template('auth/login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        if User.query.filter_by(username=username).first():
            flash('Tên đăng nhập đã tồn tại!', 'error')
            return render_template('auth/register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email đã tồn tại!', 'error')
            return render_template('auth/register.html')
        
        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password)
        )
        
        db.session.add(user)
        db.session.commit()
        
        flash('Đăng ký thành công! Vui lòng đăng nhập.', 'success')
        return redirect(url_for('login'))
    
    return render_template('auth/register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/cart')
@login_required
def cart():
    cart_items = Cart.query.filter_by(user_id=current_user.id).all()
    total = sum(item.product.price * item.quantity for item in cart_items)
    return render_template('user/cart.html', cart_items=cart_items, total=total)

@app.route('/add_to_cart/<int:product_id>')
@login_required
def add_to_cart(product_id):
    product = Product.query.get_or_404(product_id)
    
    cart_item = Cart.query.filter_by(user_id=current_user.id, product_id=product_id).first()
    
    if cart_item:
        cart_item.quantity += 1
    else:
        cart_item = Cart(user_id=current_user.id, product_id=product_id)
        db.session.add(cart_item)
    
    db.session.commit()
    flash('Đã thêm sản phẩm vào giỏ hàng!', 'success')
    return redirect(url_for('product_detail', product_id=product_id))

@app.route('/remove_from_cart/<int:cart_id>')
@login_required
def remove_from_cart(cart_id):
    cart_item = Cart.query.get_or_404(cart_id)
    if cart_item.user_id == current_user.id:
        db.session.delete(cart_item)
        db.session.commit()
        flash('Đã xóa sản phẩm khỏi giỏ hàng!', 'success')
    return redirect(url_for('cart'))

@app.route('/checkout')
@login_required
def checkout():
    cart_items = Cart.query.filter_by(user_id=current_user.id).all()
    
    if not cart_items:
        flash('Giỏ hàng trống!', 'error')
        return redirect(url_for('cart'))
    
    total = sum(item.product.price * item.quantity for item in cart_items)
    
    # Tạo đơn hàng
    order = Order(user_id=current_user.id, total_amount=total, status='completed')
    db.session.add(order)
    db.session.flush()  # Để lấy order.id
    
    # Tạo order items và chuẩn bị thông tin giao hàng
    delivery_info = []
    for cart_item in cart_items:
        order_item = OrderItem(
            order_id=order.id,
            product_id=cart_item.product_id,
            quantity=cart_item.quantity,
            price=cart_item.product.price
        )
        db.session.add(order_item)
        
        # Thu thập thông tin giao hàng
        if cart_item.product.delivery_content:
            delivery_info.append({
                'product_name': cart_item.product.name,
                'delivery_type': cart_item.product.delivery_type,
                'delivery_content': cart_item.product.delivery_content
            })
    
    # Xóa giỏ hàng
    Cart.query.filter_by(user_id=current_user.id).delete()
    
    db.session.commit()
    
    # Tạo thông báo với thông tin giao hàng
    if delivery_info:
        delivery_message = "Đặt hàng thành công! Thông tin sản phẩm số:\n\n"
        for item in delivery_info:
            delivery_message += f"📦 {item['product_name']}:\n"
            delivery_message += f"   Loại: {item['delivery_type']}\n"
            delivery_message += f"   Nội dung: {item['delivery_content']}\n\n"
        delivery_message += "Vui lòng lưu lại thông tin này để sử dụng!"
        flash(delivery_message, 'success')
    else:
        flash('Đặt hàng thành công!', 'success')
    
    return redirect(url_for('orders'))

@app.route('/orders')
@login_required
def orders():
    user_orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).all()
    return render_template('user/orders.html', orders=user_orders)

@app.route('/order/<int:order_id>')
@login_required
def order_detail(order_id):
    order = Order.query.filter_by(id=order_id, user_id=current_user.id).first_or_404()
    return render_template('user/order_detail.html', order=order)

# Admin routes
@app.route('/admin')
@login_required
def admin_dashboard():
    if not current_user.is_admin:
        flash('Bạn không có quyền truy cập trang admin!', 'error')
        return redirect(url_for('index'))
    
    stats = {
        'total_products': Product.query.count(),
        'total_orders': Order.query.count(),
        'total_users': User.query.count(),
        'pending_orders': Order.query.filter_by(status='pending').count()
    }
    
    recent_orders = Order.query.order_by(Order.created_at.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html', stats=stats, recent_orders=recent_orders)

@app.route('/admin/products')
@login_required
def admin_products():
    if not current_user.is_admin:
        flash('Bạn không có quyền truy cập trang admin!', 'error')
        return redirect(url_for('index'))
    
    products = Product.query.all()
    categories = Category.query.all()
    return render_template('admin/products.html', products=products, categories=categories)

@app.route('/admin/products/add', methods=['GET', 'POST'])
@login_required
def admin_add_product():
    if not current_user.is_admin:
        flash('Bạn không có quyền truy cập trang admin!', 'error')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        price = float(request.form['price'])
        category_id = int(request.form['category_id'])
        delivery_type = request.form.get('delivery_type', 'key')
        delivery_content = request.form.get('delivery_content', '')
        
        # Handle image upload
        image_path = None
        if 'image' in request.files:
            file = request.files['image']
            if file.filename:
                image_path = save_image(file, 'products')
        
        # Use uploaded image or fallback to URL
        image_url = image_path or request.form.get('image_url', '')
        
        product = Product(
            name=name,
            description=description,
            price=price,
            image_url=image_url,
            delivery_type=delivery_type,
            delivery_content=delivery_content,
            category_id=category_id
        )
        
        db.session.add(product)
        db.session.commit()
        
        flash('Thêm sản phẩm thành công!', 'success')
        return redirect(url_for('admin_products'))
    
    categories = Category.query.all()
    return render_template('admin/add_product.html', categories=categories)

@app.route('/admin/orders')
@login_required
def admin_orders():
    if not current_user.is_admin:
        flash('Bạn không có quyền truy cập trang admin!', 'error')
        return redirect(url_for('index'))
    
    orders = Order.query.order_by(Order.created_at.desc()).all()
    return render_template('admin/orders.html', orders=orders)

@app.route('/admin/orders/<int:order_id>/update_status', methods=['POST'])
@login_required
def admin_update_order_status(order_id):
    if not current_user.is_admin:
        return jsonify({'error': 'Unauthorized'}), 403
    
    new_status = request.form['status']
    
    order = Order.query.get_or_404(order_id)
    order.status = new_status
    db.session.commit()
    
    return jsonify({'success': True})

@app.route('/admin/products/<int:product_id>/edit', methods=['GET', 'POST'])
@login_required
def admin_edit_product(product_id):
    if not current_user.is_admin:
        flash('Bạn không có quyền truy cập trang admin!', 'error')
        return redirect(url_for('index'))
    
    product = Product.query.get_or_404(product_id)
    
    if request.method == 'POST':
        product.name = request.form['name']
        product.description = request.form['description']
        product.price = float(request.form['price'])
        product.delivery_type = request.form.get('delivery_type', 'key')
        product.delivery_content = request.form.get('delivery_content', '')
        product.category_id = int(request.form['category_id'])
        
        # Handle image upload
        if 'image' in request.files:
            file = request.files['image']
            if file.filename:
                # Delete old image if exists
                if product.image_url:
                    delete_image(product.image_url)
                
                # Save new image
                image_path = save_image(file, 'products')
                if image_path:
                    product.image_url = image_path
        
        # If no new image uploaded but image_url provided, use that
        elif request.form.get('image_url'):
            product.image_url = request.form['image_url']
        
        db.session.commit()
        flash('Cập nhật sản phẩm thành công!', 'success')
        return redirect(url_for('admin_products'))
    
    categories = Category.query.all()
    return render_template('admin/edit_product.html', product=product, categories=categories)

@app.route('/admin/products/<int:product_id>/delete', methods=['POST'])
@login_required
def admin_delete_product(product_id):
    if not current_user.is_admin:
        return jsonify({'error': 'Unauthorized'}), 403
    
    product = Product.query.get_or_404(product_id)
    
    # Delete product image
    if product.image_url:
        delete_image(product.image_url)
    
    # Xóa các cart items liên quan
    Cart.query.filter_by(product_id=product_id).delete()
    
    # Xóa các order items liên quan
    OrderItem.query.filter_by(product_id=product_id).delete()
    
    db.session.delete(product)
    db.session.commit()
    
    return jsonify({'success': True})

@app.route('/admin/categories')
@login_required
def admin_categories():
    if not current_user.is_admin:
        flash('Bạn không có quyền truy cập trang admin!', 'error')
        return redirect(url_for('index'))
    
    categories = Category.query.all()
    return render_template('admin/categories.html', categories=categories)

@app.route('/admin/categories/add', methods=['GET', 'POST'])
@login_required
def admin_add_category():
    if not current_user.is_admin:
        flash('Bạn không có quyền truy cập trang admin!', 'error')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        category = Category(
            name=request.form['name'],
            description=request.form['description']
        )
        
        db.session.add(category)
        db.session.commit()
        
        flash('Thêm danh mục thành công!', 'success')
        return redirect(url_for('admin_categories'))
    
    return render_template('admin/add_category.html')

@app.route('/admin/categories/<int:category_id>/edit', methods=['GET', 'POST'])
@login_required
def admin_edit_category(category_id):
    if not current_user.is_admin:
        flash('Bạn không có quyền truy cập trang admin!', 'error')
        return redirect(url_for('index'))
    
    category = Category.query.get_or_404(category_id)
    
    if request.method == 'POST':
        category.name = request.form['name']
        category.description = request.form['description']
        
        db.session.commit()
        flash('Cập nhật danh mục thành công!', 'success')
        return redirect(url_for('admin_categories'))
    
    return render_template('admin/edit_category.html', category=category)

@app.route('/admin/categories/<int:category_id>/delete', methods=['POST'])
@login_required
def admin_delete_category(category_id):
    if not current_user.is_admin:
        return jsonify({'error': 'Unauthorized'}), 403
    
    category = Category.query.get_or_404(category_id)
    
    # Kiểm tra xem có sản phẩm nào trong danh mục không
    if Product.query.filter_by(category_id=category_id).count() > 0:
        return jsonify({'error': 'Không thể xóa danh mục có sản phẩm!'}), 400
    
    db.session.delete(category)
    db.session.commit()
    
    return jsonify({'success': True})

@app.route('/admin/users')
@login_required
def admin_users():
    if not current_user.is_admin:
        flash('Bạn không có quyền truy cập trang admin!', 'error')
        return redirect(url_for('index'))
    
    users = User.query.all()
    return render_template('admin/users.html', users=users)

@app.route('/admin/users/<int:user_id>/delete', methods=['POST'])
@login_required
def admin_delete_user(user_id):
    if not current_user.is_admin:
        return jsonify({'error': 'Unauthorized'}), 403
    
    if user_id == current_user.id:
        return jsonify({'error': 'Không thể xóa chính mình!'}), 400
    
    user = User.query.get_or_404(user_id)
    
    # Xóa các cart items của user
    Cart.query.filter_by(user_id=user_id).delete()
    
    # Xóa các order items của user
    orders = Order.query.filter_by(user_id=user_id).all()
    for order in orders:
        OrderItem.query.filter_by(order_id=order.id).delete()
    
    # Xóa các orders của user
    Order.query.filter_by(user_id=user_id).delete()
    
    db.session.delete(user)
    db.session.commit()
    
    return jsonify({'success': True})

@app.route('/admin/orders/<int:order_id>/delete', methods=['POST'])
@login_required
def admin_delete_order(order_id):
    if not current_user.is_admin:
        return jsonify({'error': 'Unauthorized'}), 403
    
    order = Order.query.get_or_404(order_id)
    
    # Xóa các order items
    OrderItem.query.filter_by(order_id=order_id).delete()
    
    db.session.delete(order)
    db.session.commit()
    
    return jsonify({'success': True})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        
        # Tạo admin user mặc định
        admin_user = User.query.filter_by(username='admin').first()
        if not admin_user:
            admin = User(
                username='admin',
                email='admin@example.com',
                password_hash=generate_password_hash('admin123'),
                is_admin=True
            )
            db.session.add(admin)
            db.session.commit()
        
        # Tạo categories mặc định
        if Category.query.count() == 0:
            categories = [
                Category(name='Software', description='Phần mềm máy tính'),
                Category(name='E-books', description='Sách điện tử'),
                Category(name='Music', description='Nhạc số'),
                Category(name='Games', description='Trò chơi điện tử'),
                Category(name='Templates', description='Mẫu thiết kế')
            ]
            for category in categories:
                db.session.add(category)
            db.session.commit()
        
        # Tạo sản phẩm mẫu
        if Product.query.count() == 0:
            software_cat = Category.query.filter_by(name='Software').first()
            ebook_cat = Category.query.filter_by(name='E-books').first()
            music_cat = Category.query.filter_by(name='Music').first()
            game_cat = Category.query.filter_by(name='Games').first()
            template_cat = Category.query.filter_by(name='Templates').first()
            
            sample_products = [
                Product(
                    name='Adobe Photoshop 2024',
                    description='Phần mềm chỉnh sửa ảnh chuyên nghiệp với các tính năng AI mới nhất',
                    price=2990000,
                    image_url='https://via.placeholder.com/300x200/007bff/ffffff?text=Photoshop+2024',
                    file_url='https://example.com/download/photoshop2024.zip',
                    category_id=software_cat.id
                ),
                Product(
                    name='Microsoft Office 365',
                    description='Bộ ứng dụng văn phòng đầy đủ với Word, Excel, PowerPoint',
                    price=1990000,
                    image_url='https://via.placeholder.com/300x200/28a745/ffffff?text=Office+365',
                    file_url='https://example.com/download/office365.zip',
                    category_id=software_cat.id
                ),
                Product(
                    name='Lập trình Python từ cơ bản',
                    description='Khóa học lập trình Python toàn diện cho người mới bắt đầu',
                    price=499000,
                    image_url='https://via.placeholder.com/300x200/ffc107/000000?text=Python+Course',
                    file_url='https://example.com/download/python-course.pdf',
                    category_id=ebook_cat.id
                ),
                Product(
                    name='Album nhạc Chill 2024',
                    description='Tuyển tập các bài hát chill hay nhất năm 2024',
                    price=199000,
                    image_url='https://via.placeholder.com/300x200/dc3545/ffffff?text=Chill+Music',
                    file_url='https://example.com/download/chill2024.zip',
                    category_id=music_cat.id
                ),
                Product(
                    name='Cyberpunk 2077',
                    description='Game nhập vai cyberpunk với đồ họa tuyệt đẹp',
                    price=899000,
                    image_url='https://via.placeholder.com/300x200/6f42c1/ffffff?text=Cyberpunk+2077',
                    file_url='https://example.com/download/cyberpunk2077.zip',
                    category_id=game_cat.id
                ),
                Product(
                    name='Template Website Responsive',
                    description='Mẫu website responsive đẹp mắt với HTML, CSS, JavaScript',
                    price=299000,
                    image_url='https://via.placeholder.com/300x200/17a2b8/ffffff?text=Web+Template',
                    file_url='https://example.com/download/web-template.zip',
                    category_id=template_cat.id
                ),
                Product(
                    name='Template PowerPoint Business',
                    description='Mẫu slide PowerPoint chuyên nghiệp cho thuyết trình kinh doanh',
                    price=149000,
                    image_url='https://via.placeholder.com/300x200/20c997/ffffff?text=PPT+Template',
                    file_url='https://example.com/download/business-ppt.zip',
                    category_id=template_cat.id
                ),
                Product(
                    name='Sách điện tử Marketing Digital',
                    description='Hướng dẫn marketing digital từ A-Z cho doanh nghiệp',
                    price=399000,
                    image_url='https://via.placeholder.com/300x200/fd7e14/ffffff?text=Marketing+Book',
                    file_url='https://example.com/download/marketing-digital.pdf',
                    category_id=ebook_cat.id
                )
            ]
            
            for product in sample_products:
                db.session.add(product)
            db.session.commit()
        
        # Tạo user mẫu
        if User.query.filter_by(username='user').first() is None:
            user = User(
                username='user',
                email='user@example.com',
                password_hash=generate_password_hash('user123'),
                is_admin=False
            )
            db.session.add(user)
            db.session.commit()
    
    app.run(debug=True)
