// Main JavaScript for Digital Store

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Enhanced staggered animations to cards
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.2}s`;
        card.classList.add('zoom-in');
    });

    // Enhanced animations to product cards
    const productCards = document.querySelectorAll('.product-card');
    productCards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.15}s`;
        card.classList.add('flip-in');
        
        // Simplified hover effect without rotation
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-8px) scale(1.02)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0) scale(1)';
        });
    });

    // Enhanced animations to category cards
    const categoryCards = document.querySelectorAll('.category-card');
    categoryCards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.15}s`;
        card.classList.add('slide-up');
        
        // Simplified icon effect without wiggle
        const icon = card.querySelector('i');
        if (icon) {
            icon.addEventListener('mouseenter', function() {
                this.style.transform = 'scale(1.2)';
            });
            icon.addEventListener('mouseleave', function() {
                this.style.transform = 'scale(1)';
            });
        }
    });

    // Intersection Observer for scroll animations
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    // Observe all elements with animation classes
    document.querySelectorAll('.card, .product-card, .category-card').forEach(el => {
        observer.observe(el);
    });

    // Cart quantity controls
    const quantityControls = document.querySelectorAll('.input-group .btn');
    quantityControls.forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const input = this.parentElement.querySelector('input');
            const currentValue = parseInt(input.value);
            
            if (this.textContent === '+') {
                input.value = currentValue + 1;
            } else if (this.textContent === '-' && currentValue > 1) {
                input.value = currentValue - 1;
            }
            
            // Trigger change event
            input.dispatchEvent(new Event('change'));
        });
    });

    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Smooth scrolling for anchor links
    const anchorLinks = document.querySelectorAll('a[href^="#"]');
    anchorLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Form validation enhancement
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const requiredFields = form.querySelectorAll('[required]');
            let isValid = true;
            
            requiredFields.forEach(field => {
                if (!field.value.trim()) {
                    isValid = false;
                    field.classList.add('is-invalid');
                    
                    // Remove invalid class on input
                    field.addEventListener('input', function() {
                        this.classList.remove('is-invalid');
                    });
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                showNotification('Vui lòng điền đầy đủ thông tin bắt buộc!', 'error');
            }
        });
    });

    // Search functionality
    const searchInputs = document.querySelectorAll('input[name="search"]');
    searchInputs.forEach(input => {
        let searchTimeout;
        input.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(() => {
                // Auto-submit search form after 1 second of no typing
                const form = this.closest('form');
                if (form && this.value.length >= 2) {
                    form.submit();
                }
            }, 1000);
        });
    });

    // Image lazy loading
    const images = document.querySelectorAll('img[data-src]');
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.classList.remove('lazy');
                imageObserver.unobserve(img);
            }
        });
    });

    images.forEach(img => imageObserver.observe(img));

    // Add to cart animation with ripple effect
    const addToCartButtons = document.querySelectorAll('a[href*="add_to_cart"]');
    addToCartButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            // Create ripple effect
            const ripple = document.createElement('span');
            const rect = this.getBoundingClientRect();
            const size = Math.max(rect.width, rect.height);
            const x = e.clientX - rect.left - size / 2;
            const y = e.clientY - rect.top - size / 2;
            
            ripple.style.width = ripple.style.height = size + 'px';
            ripple.style.left = x + 'px';
            ripple.style.top = y + 'px';
            ripple.classList.add('ripple');
            
            this.appendChild(ripple);
            
            const originalText = this.innerHTML;
            this.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Đang thêm...';
            this.disabled = true;
            this.classList.add('loading');
            
            // Re-enable after 2 seconds
            setTimeout(() => {
                this.innerHTML = originalText;
                this.disabled = false;
                this.classList.remove('loading');
                ripple.remove();
            }, 2000);
        });
    });

    // Enhanced ripple effect to buttons
    function createRipple(event) {
        const button = event.currentTarget;
        const ripple = document.createElement('span');
        const rect = button.getBoundingClientRect();
        const size = Math.max(rect.width, rect.height) * 2;
        const x = event.clientX - rect.left - size / 2;
        const y = event.clientY - rect.top - size / 2;
        
        ripple.style.width = ripple.style.height = size + 'px';
        ripple.style.left = x + 'px';
        ripple.style.top = y + 'px';
        ripple.classList.add('ripple');
        
        // Add random color to ripple
        const colors = ['rgba(255,255,255,0.5)', 'rgba(99,102,241,0.3)', 'rgba(100,116,139,0.3)', 'rgba(6,182,212,0.3)'];
        ripple.style.background = colors[Math.floor(Math.random() * colors.length)];
        
        button.appendChild(ripple);
        
        setTimeout(() => {
            ripple.remove();
        }, 800);
    }

    // Add enhanced ripple to all buttons
    document.querySelectorAll('.btn').forEach(btn => {
        btn.addEventListener('click', createRipple);
    });

    // Add floating particles effect
    createFloatingParticles();

    // Add typing effect to hero text
    const heroTitle = document.querySelector('.hero-section h1');
    if (heroTitle) {
        const text = heroTitle.textContent;
        heroTitle.textContent = '';
        heroTitle.style.borderRight = '2px solid white';
        
        let i = 0;
        const typeWriter = () => {
            if (i < text.length) {
                heroTitle.textContent += text.charAt(i);
                i++;
                setTimeout(typeWriter, 100);
            } else {
                setTimeout(() => {
                    heroTitle.style.borderRight = 'none';
                }, 1000);
            }
        };
        
        setTimeout(typeWriter, 1000);
    }

    // Simplified parallax effect with throttling
    const throttledParallax = throttle(() => {
        const scrolled = window.pageYOffset;
        const hero = document.querySelector('.hero-section');
        if (hero) {
            hero.style.transform = `translateY(${scrolled * 0.1}px)`;
        }
    }, 16); // 60fps
    
    window.addEventListener('scroll', throttledParallax);

    // Price formatting
    const priceElements = document.querySelectorAll('.price');
    priceElements.forEach(element => {
        const price = parseFloat(element.textContent.replace(/[^\d.-]/g, ''));
        if (!isNaN(price)) {
            element.textContent = formatPrice(price);
        }
    });

    // Category filter animation
    const categoryLinks = document.querySelectorAll('.list-group-item');
    categoryLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            // Add loading state
            const container = document.querySelector('.table-responsive, .row');
            if (container) {
                container.style.opacity = '0.5';
                container.style.pointerEvents = 'none';
                
                setTimeout(() => {
                    container.style.opacity = '1';
                    container.style.pointerEvents = 'auto';
                }, 500);
            }
        });
    });

    // Admin order status update
    window.updateOrderStatus = function(orderId) {
        const modal = new bootstrap.Modal(document.getElementById('orderStatusModal'));
        document.getElementById('orderId').value = orderId;
        modal.show();
    };

    window.submitOrderStatus = function() {
        const form = document.getElementById('orderStatusForm');
        const formData = new FormData(form);
        const submitBtn = document.querySelector('#orderStatusModal .btn-primary');
        const originalText = submitBtn.innerHTML;
        
        submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Đang cập nhật...';
        submitBtn.disabled = true;
        
        fetch(window.location.href, {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                showNotification('Cập nhật trạng thái thành công!', 'success');
                setTimeout(() => location.reload(), 1000);
            } else {
                showNotification('Có lỗi xảy ra khi cập nhật!', 'error');
            }
        })
        .catch(error => {
            showNotification('Có lỗi xảy ra khi cập nhật!', 'error');
        })
        .finally(() => {
            submitBtn.innerHTML = originalText;
            submitBtn.disabled = false;
        });
    };

    // Product management functions
    window.editProduct = function(productId) {
        showNotification('Chức năng chỉnh sửa sẽ được thêm sau!', 'info');
    };

    window.deleteProduct = function(productId) {
        if (confirm('Bạn có chắc chắn muốn xóa sản phẩm này?')) {
            showNotification('Chức năng xóa sẽ được thêm sau!', 'info');
        }
    };

    // View order details
    window.viewOrderDetails = function(orderId) {
        // This function is implemented in the admin orders template
        // It will be overridden by the template-specific implementation
    };
});

// Utility functions
function formatPrice(price) {
    return new Intl.NumberFormat('vi-VN', {
        style: 'currency',
        currency: 'VND'
    }).format(price);
}

function showNotification(message, type = 'info') {
    const alertClass = {
        'success': 'alert-success',
        'error': 'alert-danger',
        'warning': 'alert-warning',
        'info': 'alert-info'
    }[type] || 'alert-info';

    const alertHtml = `
        <div class="alert ${alertClass} alert-dismissible fade show position-fixed" 
             style="top: 20px; right: 20px; z-index: 9999; min-width: 300px;">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;

    document.body.insertAdjacentHTML('beforeend', alertHtml);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        const alert = document.querySelector('.alert.position-fixed');
        if (alert) {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }
    }, 5000);
}

function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

function throttle(func, limit) {
    let inThrottle;
    return function() {
        const args = arguments;
        const context = this;
        if (!inThrottle) {
            func.apply(context, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
}

// Cart functions
function updateCartQuantity(cartId, quantity) {
    if (quantity < 1) return;
    
    fetch(`/cart/update/${cartId}`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ quantity: quantity })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            location.reload();
        } else {
            showNotification('Có lỗi xảy ra khi cập nhật giỏ hàng!', 'error');
        }
    })
    .catch(error => {
        showNotification('Có lỗi xảy ra khi cập nhật giỏ hàng!', 'error');
    });
}

// Search suggestions
function initSearchSuggestions() {
    const searchInput = document.querySelector('input[name="search"]');
    if (!searchInput) return;

    let suggestionsContainer;
    
    searchInput.addEventListener('input', debounce(function() {
        const query = this.value.trim();
        
        if (query.length < 2) {
            hideSuggestions();
            return;
        }
        
        // Create suggestions container if it doesn't exist
        if (!suggestionsContainer) {
            suggestionsContainer = document.createElement('div');
            suggestionsContainer.className = 'search-suggestions position-absolute bg-white border rounded shadow';
            suggestionsContainer.style.top = '100%';
            suggestionsContainer.style.left = '0';
            suggestionsContainer.style.right = '0';
            suggestionsContainer.style.zIndex = '1000';
            suggestionsContainer.style.display = 'none';
            
            this.parentElement.style.position = 'relative';
            this.parentElement.appendChild(suggestionsContainer);
        }
        
        // Fetch suggestions (this would be implemented with actual API)
        fetchSuggestions(query).then(suggestions => {
            showSuggestions(suggestions);
        });
    }, 300));
    
    // Hide suggestions when clicking outside
    document.addEventListener('click', function(e) {
        if (!searchInput.contains(e.target) && !suggestionsContainer?.contains(e.target)) {
            hideSuggestions();
        }
    });
}

function fetchSuggestions(query) {
    // This would be replaced with actual API call
    return Promise.resolve([
        { text: `${query} - Software`, url: `/products?search=${encodeURIComponent(query)}&category=1` },
        { text: `${query} - E-books`, url: `/products?search=${encodeURIComponent(query)}&category=2` },
        { text: `${query} - Music`, url: `/products?search=${encodeURIComponent(query)}&category=3` }
    ]);
}

function showSuggestions(suggestions) {
    const container = document.querySelector('.search-suggestions');
    if (!container) return;
    
    container.innerHTML = suggestions.map(suggestion => 
        `<a href="${suggestion.url}" class="d-block p-2 text-decoration-none text-dark hover-bg-light">${suggestion.text}</a>`
    ).join('');
    
    container.style.display = 'block';
}

function hideSuggestions() {
    const container = document.querySelector('.search-suggestions');
    if (container) {
        container.style.display = 'none';
    }
}

// Initialize search suggestions
initSearchSuggestions();

// Create floating particles
function createFloatingParticles() {
    const particleContainer = document.createElement('div');
    particleContainer.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        z-index: -1;
    `;
    document.body.appendChild(particleContainer);

    // Reduced particles for better performance
    for (let i = 0; i < 8; i++) {
        const particle = document.createElement('div');
        particle.style.cssText = `
            position: absolute;
            width: ${Math.random() * 3 + 2}px;
            height: ${Math.random() * 3 + 2}px;
            background: rgba(99, 102, 241, ${Math.random() * 0.2 + 0.1});
            border-radius: 50%;
            left: ${Math.random() * 100}%;
            top: ${Math.random() * 100}%;
            animation: float ${Math.random() * 15 + 20}s linear infinite;
            box-shadow: 0 0 6px rgba(99, 102, 241, 0.15);
        `;
        particleContainer.appendChild(particle);
    }
}
