# ☕ Brew & Bliss — Complete Café Management System
## Step-by-Step Beginner Guide

---

## 📁 STEP 1: Project Structure Overview

```
cafe-management/
│
├── app.py              ← Flask backend (all routes/logic)
├── models.py           ← Database tables (SQLAlchemy)
├── chatbot.py          ← AI recommendation chatbot
├── requirements.txt    ← Python packages needed
│
├── templates/          ← HTML pages (Jinja2 templates)
│   ├── base.html       ← Shared navbar + footer
│   ├── home.html       ← Landing page
│   ├── menu.html       ← Full menu with categories
│   ├── cart.html       ← Checkout page
│   ├── about.html      ← About us page
│   ├── contact.html    ← Contact form
│   ├── login.html      ← Customer login
│   ├── signup.html     ← Customer signup
│   ├── order_status.html ← Live order tracking
│   └── admin/
│       ├── base.html       ← Admin layout sidebar
│       ├── login.html      ← Admin login
│       ├── dashboard.html  ← Analytics + stats
│       ├── orders.html     ← All orders table
│       ├── menu.html       ← Menu CRUD
│       ├── item_form.html  ← Add/Edit menu item
│       ├── customers.html  ← Customer list
│       └── coupons.html    ← Discount coupons
│
└── static/
    ├── css/
    │   ├── style.css   ← Main website styles
    │   └── admin.css   ← Admin panel styles
    └── js/
        ├── main.js     ← Cart, chatbot, theme JS
        └── admin.js    ← Admin order updates JS
```

---

## 💻 STEP 2: Installation (One-Time Setup)

### A. Install Python
- Download Python 3.10+ from https://python.org
- During install, ✅ check **"Add Python to PATH"**
- Verify: open terminal → type `python --version`

### B. Create Your Project Folder
```bash
# Create and enter folder
mkdir cafe-management
cd cafe-management
```

### C. Create a Virtual Environment (Best Practice)
```bash
# Create virtual env
python -m venv venv

# Activate it:
# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate

# You should see (venv) in your terminal prompt now ✅
```

### D. Install Required Packages
```bash
pip install -r requirements.txt
```
This installs:
- **Flask** — Python web framework
- **Flask-SQLAlchemy** — Database ORM (Object Relational Mapper)
- **Werkzeug** — Web utilities (comes with Flask)

---

## 🗄️ STEP 3: Understanding the Database (models.py)

The database has 6 tables. Think of each as a spreadsheet:

### Users Table
```
id | name  | email           | phone       | password | is_admin
1  | Admin | admin@cafe.com  | 9876543210  | sha256.. | True
2  | Riya  | riya@gmail.com  | 9123456789  | sha256.. | False
```

### Menu Items Table
```
id | name       | category | price | tags              | is_featured
1  | Cappuccino | Coffee   | 120   | hot,milk,caffeine | True
2  | Brownie    | Desserts | 90    | sweet,chocolate   | True
```

### Orders Table
```
id | customer_name | total_amount | status    | order_type
1  | Riya Shah     | 250          | pending   | dine_in
2  | Arjun Mehta   | 180          | delivered | takeaway
```

### OrderItems Table (links orders to menu items)
```
id | order_id | menu_item_id | item_name  | quantity | price
1  | 1        | 1            | Cappuccino | 2        | 120
2  | 1        | 2            | Brownie    | 1        | 90
```

---

## 🚀 STEP 4: Running the Application

```bash
# Make sure you're in cafe-management/ folder and venv is active
python app.py
```

You'll see:
```
✅ Database initialized!
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

Now open your browser:
- 🌐 **Website**: http://localhost:5000
- 🔐 **Admin Panel**: http://localhost:5000/admin
  - Email: `admin@cafe.com`
  - Password: `admin123`

---

## 🔍 STEP 5: How Each Part Works

### A. Flask Routes (app.py)
A "route" is a URL that does something. Example:

```python
@app.route('/menu')          # When user visits /menu
def menu():
    items = MenuItem.query.all()  # Get all menu items from DB
    return render_template('menu.html', items=items)  # Show them
```

**Customer Routes:**
| URL | What it does |
|-----|-------------|
| `/` | Home page |
| `/menu` | Full menu with categories |
| `/cart` | Checkout page |
| `/about` | About the café |
| `/contact` | Contact form |
| `/login` | Login page |
| `/signup` | Registration |
| `/order_status/<id>` | Track your order |
| `/place_order` | Submit order (API) |
| `/apply_coupon` | Check coupon code (API) |
| `/chatbot` | AI bot response (API) |

**Admin Routes:**
| URL | What it does |
|-----|-------------|
| `/admin` | Dashboard with stats |
| `/admin/orders` | All orders + status update |
| `/admin/menu` | Menu management |
| `/admin/menu/add` | Add new item |
| `/admin/menu/edit/<id>` | Edit item |
| `/admin/customers` | Customer list |
| `/admin/coupons` | Manage discounts |

---

### B. Cart System (main.js)
The cart uses **localStorage** (browser storage — no login needed):

```javascript
// Add item to cart
function addToCart(id, name, price) {
    let cart = JSON.parse(localStorage.getItem('cafe_cart') || '[]');
    // Check if item already in cart
    let existing = cart.find(i => i.id === id);
    if (existing) {
        existing.qty++;      // Increase quantity
    } else {
        cart.push({id, name, price, qty: 1});  // Add new
    }
    localStorage.setItem('cafe_cart', JSON.stringify(cart));
    updateCartUI();  // Refresh the cart display
}
```

**Order Placement Flow:**
1. User adds items → saved in browser localStorage
2. User goes to cart page → fills name/phone
3. Clicks "Place Order" → JavaScript sends data to `/place_order`
4. Flask saves order to database → returns order ID
5. Browser shows success modal → redirects to order tracking

---

### C. AI Chatbot (chatbot.py)
Rule-based chatbot that maps keywords to food tags:

```python
# Mood keywords → food tags to search
MOOD_MAP = {
    'tired':  ['caffeine', 'energy', 'strong'],
    'happy':  ['sweet', 'fruity', 'happy'],
    'stressed': ['stress-relief', 'calm'],
    'cold':   ['hot', 'warm'],
}

# When user says "I feel tired"
# → Find menu items tagged with: caffeine, energy, strong
# → Returns: Espresso, Cappuccino, Cold Coffee
```

**How chatbot flows:**
```
User message → extract keywords → match to tags → 
find menu items with those tags → format response
```

---

### D. Admin Panel
The admin panel is protected by a session check:

```python
def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'admin_id' not in session:
            return redirect(url_for('admin_login'))  # Kick out if not admin
        return f(*args, **kwargs)
    return decorated

@app.route('/admin')
@admin_required  # This decorator protects the route
def admin_dashboard():
    ...
```

---

## 🎨 STEP 6: Customizing the Website

### Change Café Name
In `templates/base.html`, find and change:
```html
☕ Brew <em>&</em> Bliss
```

### Change Colors
In `static/css/style.css`, update these variables at the top:
```css
:root {
  --accent: #c8853a;       /* Main orange/brown color */
  --accent-dark: #a06828;  /* Darker version for hover */
  --accent-light: #f5e6d3; /* Light tint for backgrounds */
}
```

Try:
- Green café: `--accent: #4caf50`
- Red café: `--accent: #e53935`
- Purple café: `--accent: #9c27b0`

### Add Menu Items via Admin Panel
1. Go to http://localhost:5000/admin
2. Login with admin credentials
3. Click **"Menu Items"** → **"+ Add New Item"**
4. Fill: Name, Category, Price, Description, Image URL, Tags
5. For Image URL: use any Unsplash URL like:
   `https://images.unsplash.com/photo-XXXXXX?w=400`

### Add Coupons
1. Admin Panel → **"Coupons"**
2. Enter code (e.g. `DIWALI30`) and discount % (30)
3. Customers enter code at checkout!

---

## 🧠 STEP 7: Understanding Jinja2 Templates

Flask uses Jinja2 to inject Python data into HTML:

```html
<!-- Loop through menu items -->
{% for item in items %}
  <div class="card">
    <h3>{{ item.name }}</h3>       <!-- Python variable -->
    <p>₹{{ item.price }}</p>
    
    <!-- Conditional -->
    {% if item.is_featured %}
      <span>⭐ Popular</span>
    {% endif %}
  </div>
{% endfor %}

<!-- Template inheritance -->
{% extends "base.html" %}          <!-- Use base layout -->
{% block content %}
  <!-- Your page content here -->
{% endblock %}
```

---

## 🔧 STEP 8: Common Customizations

### Add a New Page (e.g., Events Page)
**1. Create template:** `templates/events.html`
```html
{% extends "base.html" %}
{% block title %}Events – Brew & Bliss{% endblock %}
{% block content %}
<h1>Upcoming Events</h1>
<!-- your content -->
{% endblock %}
```

**2. Add route in `app.py`:**
```python
@app.route('/events')
def events():
    return render_template('events.html')
```

**3. Add link in `templates/base.html`:**
```html
<a href="{{ url_for('events') }}" class="nav-link">Events</a>
```

### Add a New Database Column
In `models.py`, add to MenuItem:
```python
class MenuItem(db.Model):
    # existing columns...
    is_vegan = db.Column(db.Boolean, default=False)  # ← New column
    prep_time = db.Column(db.Integer, default=5)     # ← New column
```
Then re-run `python app.py` — SQLAlchemy creates the column automatically.

---

## 🔒 STEP 9: Security Features Already Built In

| Feature | How It Works |
|---------|-------------|
| Password hashing | SHA-256 — never stores plain text |
| Admin protection | Session-based decorator |
| SQL injection | SQLAlchemy ORM prevents it |
| CSRF (basic) | Flask secret key for sessions |

---

## 📧 STEP 10: Optional — Email Notifications

Add to `app.py` to send order confirmation emails:
```python
import smtplib
from email.mime.text import MIMEText

def send_order_email(customer_email, order_id, total):
    msg = MIMEText(f'Your order #{order_id} of ₹{total} has been received!')
    msg['Subject'] = f'Order Confirmation – Brew & Bliss'
    msg['From'] = 'your@gmail.com'
    msg['To'] = customer_email
    
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login('your@gmail.com', 'your-app-password')
        smtp.send_message(msg)
```
> **Note:** Use Gmail App Passwords (not your main password).
> Settings → Security → 2-Step Verification → App Passwords

---

## 🌍 STEP 11: Deploying Online (Make It Live!)

### Option A: Render.com (Free, Easiest)
1. Create account at https://render.com
2. Push code to GitHub
3. New → Web Service → Connect GitHub repo
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`
6. Add `gunicorn` to requirements.txt

### Option B: PythonAnywhere (Free)
1. Create account at https://pythonanywhere.com
2. Upload your files
3. Create a new web app → Flask → Python 3.10
4. Set source code path and WSGI file

---

## 🤖 STEP 12: Upgrading the Chatbot with OpenAI

Replace the `get_recommendation` function in `chatbot.py`:

```python
import openai

openai.api_key = "your-api-key-here"

def get_recommendation(message, items):
    menu_text = "\n".join([f"- {i['name']} ({i['category']}, ₹{i['price']})" 
                           for i in items])
    
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": f"""You are a helpful café assistant for Brew & Bliss.
            Our menu: {menu_text}
            Suggest 2-3 items based on user preference. Be friendly and use emojis!"""},
            {"role": "user", "content": message}
        ],
        max_tokens=200
    )
    return response.choices[0].message.content
```

Get your API key at: https://platform.openai.com

---

## 🐛 STEP 13: Troubleshooting Common Errors

| Error | Solution |
|-------|----------|
| `ModuleNotFoundError: flask` | Run `pip install Flask Flask-SQLAlchemy` |
| `Address already in use` | Port 5000 is busy. Try `python app.py --port 5001` |
| Template not found | Check spelling of .html filename |
| `OperationalError: no such table` | Delete `cafe.db` and restart app.py |
| Cart not working | Open browser console (F12) → check for JS errors |
| Images not loading | Check image URL is accessible in browser |

---

## ✅ Feature Checklist

- [x] Beautiful responsive homepage with hero section
- [x] Full menu with 6 categories (20+ items seeded)
- [x] Add to cart (localStorage-based, no login required)
- [x] Cart sidebar with quantity controls
- [x] Discount coupon system (WELCOME10, SAVE20)
- [x] Checkout with customer details
- [x] Order tracking page with status steps
- [x] User login & signup with password hashing
- [x] Admin login (protected routes)
- [x] Admin dashboard with stats & pie chart
- [x] Live order status updates in admin
- [x] Menu CRUD (Add / Edit / Delete items)
- [x] Customer list view
- [x] Coupon management
- [x] AI chatbot (mood/taste/budget recommendations)
- [x] Dark mode toggle
- [x] Mobile responsive design
- [x] Customer reviews & ratings
- [x] About page with team section
- [x] Contact page with map embed

---

## 🎯 What You've Learned

By building this project, you now understand:
- **Python Flask** — routes, templates, sessions
- **SQLAlchemy ORM** — database models without raw SQL
- **Jinja2** — dynamic HTML templates
- **JavaScript** — DOM manipulation, fetch API, localStorage
- **CSS Variables** — theming and dark mode
- **REST APIs** — JSON endpoints for cart/chatbot
- **Authentication** — session-based login/logout
- **Admin panels** — protected routes & CRUD

**This project demonstrates:** Full-stack web development, database design, user authentication, admin systems, and AI integration — all in one portfolio-worthy project. 🚀
