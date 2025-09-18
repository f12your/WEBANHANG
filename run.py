#!/usr/bin/env python3
"""
Script để chạy Digital Store
"""

import os
import sys
from app import app, db

def init_database():
    """Khởi tạo database và dữ liệu mẫu"""
    with app.app_context():
        db.create_all()
        print("✅ Database đã được khởi tạo!")

def run_app():
    """Chạy ứng dụng"""
    print("🚀 Đang khởi động Digital Store...")
    print("📱 Giao diện người dùng: http://localhost:5000")
    print("⚙️  Giao diện admin: http://localhost:5000/admin")
    print("👤 Admin: admin / admin123")
    print("👤 User: user / user123")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'init':
        init_database()
    else:
        run_app()
