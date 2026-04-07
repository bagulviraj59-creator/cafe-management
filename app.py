from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from models import db, User, MenuItem, Order, OrderItem, Review, Coupon
from chatbot import get_recommendation
import hashlib, json, os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'cafe_secret_key_2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cafe.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ─────────────────────────────── CUSTOMER ROUTES ───────────────────────────────

@app.route('/')
def home():
    featured = MenuItem.query.filter_by(is_featured=True, is_available=True).limit(6).all()
    reviews = Review.query.order_by(Review.created_at.desc()).limit(4).all()
    return render_template('home.html', featured=featured, reviews=reviews)

@app.route('/menu')
def menu():
    categories = ['Coffee', 'Tea', 'Cold Drinks', 'Snacks', 'Desserts', 'Breakfast']
    items = {}
    for cat in categories:
        items[cat] = MenuItem.query.filter_by(category=cat, is_available=True).all()
    return render_template('menu.html', categories=categories, items=items)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        flash('Thank you for your message! We will get back to you soon.', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html')

@app.route('/cart')
def cart():
    return render_template('cart.html')

# ─────────────────────────────── AUTH ROUTES ───────────────────────────────────

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = hash_password(request.form['password'])
        user = User.query.filter_by(email=email, password=password, is_admin=False).first()
        if user:
            session['user_id'] = user.id
            session['user_name'] = user.name
            flash('Welcome back, ' + user.name + '!', 'success')
            return redirect(url_for('home'))
        flash('Invalid credentials. Please try again.', 'error')
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form.get('phone', '')
        password = hash_password(request.form['password'])
        if User.query.filter_by(email=email).first():
            flash('Email already registered. Please login.', 'error')
            return redirect(url_for('login'))
        user = User(name=name, email=email, phone=phone, password=password)
        db.session.add(user)
        db.session.commit()
        session['user_id'] = user.id
        session['user_name'] = user.name
        flash('Account created successfully! Welcome, ' + name + '!', 'success')
        return redirect(url_for('home'))
    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('home'))

# ─────────────────────────────── ORDER ROUTES ──────────────────────────────────

@app.route('/place_order', methods=['POST'])
def place_order():
    data = request.get_json()
    cart_items = data.get('cart', [])
    coupon_code = data.get('coupon', '')
    customer_name = data.get('name', 'Guest')
    customer_email = data.get('email', '')
    customer_phone = data.get('phone', '')
    order_type = data.get('order_type', 'dine_in')
    
    if not cart_items:
        return jsonify({'success': False, 'message': 'Cart is empty'})
    
    total = sum(item['price'] * item['qty'] for item in cart_items)
    discount = 0
    
    if coupon_code:
        coupon = Coupon.query.filter_by(code=coupon_code.upper(), is_active=True).first()
        if coupon:
            discount = (total * coupon.discount_percent) / 100
    
    final_total = total - discount
    user_id = session.get('user_id')
    
    order = Order(
        user_id=user_id,
        customer_name=customer_name,
        customer_email=customer_email,
        customer_phone=customer_phone,
        order_type=order_type,
        total_amount=final_total,
        discount=discount,
        status='pending'
    )
    db.session.add(order)
    db.session.flush()
    
    for item in cart_items:
        menu_item = MenuItem.query.get(item['id'])
        if menu_item:
            oi = OrderItem(
                order_id=order.id,
                menu_item_id=item['id'],
                item_name=menu_item.name,
                quantity=item['qty'],
                price=menu_item.price
            )
            db.session.add(oi)
    
    db.session.commit()
    return jsonify({'success': True, 'order_id': order.id, 'total': final_total})

@app.route('/order_status/<int:order_id>')
def order_status(order_id):
    order = Order.query.get_or_404(order_id)
    items = OrderItem.query.filter_by(order_id=order_id).all()
    return render_template('order_status.html', order=order, items=items)

@app.route('/apply_coupon', methods=['POST'])
def     apply_coupon():
    data = request.get_json()
    code = data.get('code', '').upper()
    total = data.get('total', 0)
    coupon = Coupon.query.filter_by(code=code, is_active=True).first()
    if coupon:
        discount = (total * coupon.discount_percent) / 100
        return jsonify({'success': True, 'discount': discount, 'percent': coupon.discount_percent})
    return jsonify({'success': False, 'message': 'Invalid or expired coupon'})

@app.route('/submit_review', methods=['POST'])
def submit_review():
    data = request.get_json()
    review = Review(
        customer_name=data.get('name', 'Anonymous'),
        rating=data.get('rating', 5),
        comment=data.get('comment', ''),
        menu_item_id=data.get('item_id')
    )
    db.session.add(review)
    db.session.commit()
    return jsonify({'success': True})

# ─────────────────────────────── CHATBOT ROUTE ─────────────────────────────────

@app.route('/chatbot', methods=['POST'])
def chatbot():
    data = request.get_json()
    message = data.get('message', '')
    menu_items = MenuItem.query.filter_by(is_available=True).all()
    items_data = [{'id': i.id, 'name': i.name, 'category': i.category,
                   'price': i.price, 'tags': i.tags or ''} for i in menu_items]
    response = get_recommendation(message, items_data)
    return jsonify({'response': response})

# ─────────────────────────────── ADMIN ROUTES ──────────────────────────────────

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        email = request.form['email']
        password = hash_password(request.form['password'])
        admin = User.query.filter_by(email=email, password=password, is_admin=True).first()
        if admin:
            session['admin_id'] = admin.id
            session['admin_name'] = admin.name
            return redirect(url_for('admin_dashboard'))
        flash('Invalid admin credentials.', 'error')
    return render_template('admin/login.html')

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_id', None)
    session.pop('admin_name', None)
    return redirect(url_for('admin_login'))

def admin_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'admin_id' not in session:
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated

@app.route('/admin')
@admin_required
def admin_dashboard():
    total_orders = Order.query.count()
    pending_orders = Order.query.filter_by(status='pending').count()
    total_revenue = db.session.query(db.func.sum(Order.total_amount)).scalar() or 0
    total_items = MenuItem.query.count()
    recent_orders = Order.query.order_by(Order.created_at.desc()).limit(10).all()
    
    # Sales by category
    category_sales = {}
    for item in MenuItem.query.all():
        sold = db.session.query(db.func.sum(OrderItem.quantity)).filter_by(menu_item_id=item.id).scalar() or 0
        if item.category not in category_sales:
            category_sales[item.category] = 0
        category_sales[item.category] += sold
    
    return render_template('admin/dashboard.html',
        total_orders=total_orders, pending_orders=pending_orders,
        total_revenue=total_revenue, total_items=total_items,
        recent_orders=recent_orders, category_sales=json.dumps(category_sales))

@app.route('/admin/orders')
@admin_required
def admin_orders():
    status_filter = request.args.get('status', 'all')
    if status_filter == 'all':
        orders = Order.query.order_by(Order.created_at.desc()).all()
    else:
        orders = Order.query.filter_by(status=status_filter).order_by(Order.created_at.desc()).all()
    return render_template('admin/orders.html', orders=orders, status_filter=status_filter)

@app.route('/admin/order/<int:order_id>')
@admin_required
def admin_order_detail(order_id):
    order = Order.query.get_or_404(order_id)
    items = OrderItem.query.filter_by(order_id=order_id).all()
    return render_template('admin/order_detail.html', order=order, items=items)

@app.route('/admin/update_order_status', methods=['POST'])
@admin_required
def update_order_status():
    data = request.get_json()
    order = Order.query.get(data['order_id'])
    if order:
        order.status = data['status']
        db.session.commit()
        return jsonify({'success': True})
    return jsonify({'success': False})

@app.route('/admin/menu')
@admin_required
def admin_menu():
    items = MenuItem.query.order_by(MenuItem.category).all()
    return render_template('admin/menu.html', items=items)

@app.route('/admin/menu/add', methods=['GET', 'POST'])
@admin_required
def admin_add_item():
    if request.method == 'POST':
        item = MenuItem(
            name=request.form['name'],
            category=request.form['category'],
            price=float(request.form['price']),
            description=request.form['description'],
            image_url=request.form.get('image_url', ''),
            tags=request.form.get('tags', ''),
            is_featured=bool(request.form.get('is_featured')),
            is_available=bool(request.form.get('is_available', True)),
            calories=request.form.get('calories', 0)
        )
        db.session.add(item)
        db.session.commit()
        flash('Menu item added successfully!', 'success')
        return redirect(url_for('admin_menu'))
    return render_template('admin/item_form.html', item=None)

@app.route('/admin/menu/edit/<int:item_id>', methods=['GET', 'POST'])
@admin_required
def admin_edit_item(item_id):
    item = MenuItem.query.get_or_404(item_id)
    if request.method == 'POST':
        item.name = request.form['name']
        item.category = request.form['category']
        item.price = float(request.form['price'])
        item.description = request.form['description']
        item.image_url = request.form.get('image_url', '')
        item.tags = request.form.get('tags', '')
        item.is_featured = bool(request.form.get('is_featured'))
        item.is_available = bool(request.form.get('is_available'))
        item.calories = request.form.get('calories', 0)
        db.session.commit()
        flash('Item updated successfully!', 'success')
        return redirect(url_for('admin_menu'))
    return render_template('admin/item_form.html', item=item)

@app.route('/admin/menu/delete/<int:item_id>', methods=['POST'])
@admin_required
def admin_delete_item(item_id):
    item = MenuItem.query.get_or_404(item_id)
    db.session.delete(item)
    db.session.commit()
    return jsonify({'success': True})

@app.route('/admin/customers')
@admin_required
def admin_customers():
    customers = User.query.filter_by(is_admin=False).all()
    return render_template('admin/customers.html', customers=customers)

@app.route('/admin/coupons', methods=['GET', 'POST'])
@admin_required
def admin_coupons():
    if request.method == 'POST':
        coupon = Coupon(
            code=request.form['code'].upper(),
            discount_percent=float(request.form['discount_percent']),
            is_active=True
        )
        db.session.add(coupon)
        db.session.commit()
        flash('Coupon created!', 'success')
    coupons = Coupon.query.all()
    return render_template('admin/coupons.html', coupons=coupons)

@app.route('/api/orders/live')
@admin_required
def live_orders():
    orders = Order.query.filter_by(status='pending').order_by(Order.created_at.desc()).all()
    return jsonify([{
        'id': o.id, 'customer': o.customer_name,
        'total': o.total_amount, 'time': o.created_at.strftime('%H:%M'),
        'type': o.order_type
    } for o in orders])

# ─────────────────────────────── SEED DATA ─────────────────────────────────────

def seed_menu():
    items = [
        # Coffee
        MenuItem(name='Espresso', category='Coffee', price=80, description='Rich, bold shot of pure espresso', image_url='https://images.unsplash.com/photo-1510707577719-ae7c14805e3a?w=400', tags='hot,strong,caffeine', is_featured=True, calories=5),
        MenuItem(name='Cappuccino', category='Coffee', price=120, description='Espresso with steamed milk foam', image_url='https://images.unsplash.com/photo-1572442388796-11668a67e53d?w=400', tags='hot,milk,caffeine,energy', is_featured=True, calories=80),
        MenuItem(name='Cold Coffee', category='Coffee', price=130, description='Chilled blended coffee with ice cream', image_url='https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=400', tags='cold,sweet,caffeine,energy,summer', is_featured=True, calories=220),
        MenuItem(name='Latte', category='Coffee', price=140, description='Espresso with lots of steamed milk', image_url='https://images.unsplash.com/photo-1570968915860-54d5c301fa9f?w=400', tags='hot,milk,smooth,caffeine', calories=150),
        MenuItem(name='Mocha', category='Coffee', price=150, description='Chocolate espresso with whipped cream', image_url='https://images.unsplash.com/photo-1578314675249-a6910f80cc4e?w=400', tags='hot,sweet,chocolate,caffeine', is_featured=True, calories=250),
        # Tea
        MenuItem(name='Masala Chai', category='Tea', price=60, description='Spiced Indian tea with ginger and cardamom', image_url='https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=400', tags='hot,spicy,traditional,stress-relief', is_featured=True, calories=90),
        MenuItem(name='Green Tea', category='Tea', price=70, description='Fresh Japanese green tea, healthy and calming', image_url='https://images.unsplash.com/photo-1627435601361-ec25f5b1d0e5?w=400', tags='hot,healthy,low-calorie,stress-relief,calm', calories=0),
        MenuItem(name='Earl Grey', category='Tea', price=80, description='Classic bergamot-flavored black tea', image_url='https://images.unsplash.com/photo-1564890369478-c89ca6d9cde9?w=400', tags='hot,classic,light', calories=10),
        # Cold Drinks
        MenuItem(name='Mango Smoothie', category='Cold Drinks', price=120, description='Fresh mango blended with yogurt', image_url='https://images.unsplash.com/photo-1623065422902-30a2d299bbe4?w=400', tags='cold,sweet,fruity,summer,happy', is_featured=True, calories=200),
        MenuItem(name='Virgin Mojito', category='Cold Drinks', price=110, description='Fresh mint lemonade with soda', image_url='https://images.unsplash.com/photo-1609345265499-2133bbeb6ce5?w=400', tags='cold,refreshing,mint,summer', calories=80),
        MenuItem(name='Strawberry Milkshake', category='Cold Drinks', price=130, description='Thick strawberry milkshake with ice cream', image_url='https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400', tags='cold,sweet,fruity,happy', calories=350),
        # Snacks
        MenuItem(name='Club Sandwich', category='Snacks', price=150, description='Triple decker sandwich with chicken and veggies', image_url='https://images.unsplash.com/photo-1528735602780-2552fd46c7af?w=400', tags='savory,filling,lunch', is_featured=True, calories=450),
        MenuItem(name='French Fries', category='Snacks', price=80, description='Crispy golden fries with dipping sauce', image_url='https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=400', tags='crispy,salty,snack', calories=300),
        MenuItem(name='Garlic Bread', category='Snacks', price=70, description='Toasted bread with garlic butter and herbs', image_url='https://images.unsplash.com/photo-1619531038896-8d5a0e673b32?w=400', tags='hot,savory,quick', calories=200),
        MenuItem(name='Veg Pizza', category='Snacks', price=180, description='Personal pizza with fresh vegetables', image_url='https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=400', tags='savory,filling,lunch,spicy', calories=500),
        # Desserts
        MenuItem(name='Chocolate Brownie', category='Desserts', price=90, description='Warm fudgy brownie with vanilla ice cream', image_url='https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=400', tags='sweet,chocolate,dessert,happy', is_featured=True, calories=400),
        MenuItem(name='Cheesecake', category='Desserts', price=120, description='Creamy New York style cheesecake', image_url='https://images.unsplash.com/photo-1565958011703-44f9829ba187?w=400', tags='sweet,creamy,dessert', calories=350),
        MenuItem(name='Gulab Jamun', category='Desserts', price=60, description='Soft milk dumplings in rose sugar syrup', image_url='https://images.unsplash.com/photo-1547592180-85f173990554?w=400', tags='sweet,traditional,dessert,happy', calories=280),
        # Breakfast
        MenuItem(name='Pancake Stack', category='Breakfast', price=130, description='Fluffy pancakes with maple syrup and butter', image_url='https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?w=400', tags='sweet,breakfast,filling,happy', calories=450),
        MenuItem(name='Avocado Toast', category='Breakfast', price=140, description='Sourdough toast with avocado and poached egg', image_url='https://images.unsplash.com/photo-1603046891744-1f9e93fde8a4?w=400', tags='healthy,savory,breakfast,low-calorie', calories=280),
    ]
    for item in items:
        db.session.add(item)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Create default admin
        if not User.query.filter_by(is_admin=True).first():
            admin = User(name='Admin', email='admin@cafe.com',
                        password=hash_password('admin123'), is_admin=True)
            db.session.add(admin)
        # Seed sample menu items
        if MenuItem.query.count() == 0:
            seed_menu()
        # Seed sample coupons
        if Coupon.query.count() == 0:
            db.session.add(Coupon(code='WELCOME10', discount_percent=10, is_active=True))
            db.session.add(Coupon(code='SAVE20', discount_percent=20, is_active=True))
        db.session.commit()
        print("✅ Database initialized!")
    app.run(debug=True, port=5000)
