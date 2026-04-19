# ☕ Brew & Bliss — Café Management System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-black?style=for-the-badge&logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-Database-green?style=for-the-badge&logo=sqlite)
![HTML CSS JS](https://img.shields.io/badge/HTML_CSS_JS-Frontend-orange?style=for-the-badge&logo=javascript)

**A full-featured café website and management system built with Python Flask.**  
Includes customer ordering, admin dashboard, AI chatbot, and email notifications.

</div>

---

## 📋 Table of Contents

- [Features](#-features)
- [Project Structure](#-project-structure)
- [Tech Stack](#-tech-stack)
- [Installation](#-installation)
- [Running the App](#-running-the-app)
- [Admin Panel](#-admin-panel)
- [Email Setup](#-email-setup)
- [AI Chatbot](#-ai-chatbot)
- [Database Tables](#-database-tables)
- [All Routes](#-all-routes)
- [Coupon Codes](#-coupon-codes)
- [Screenshots](#-screenshots)
- [Common Errors](#-common-errors)
- [Future Improvements](#-future-improvements)
- [Author](#-author)

---

## ✨ Features

### 🌐 Customer Side
- **Home Page** — Hero section, featured menu items, customer reviews
- **Menu Page** — 6 categories (Coffee, Tea, Cold Drinks, Snacks, Desserts, Breakfast)
- **Cart System** — Add to cart, change quantity, remove items (stored in browser)
- **Checkout** — Customer details, order type (Dine In / Takeaway)
- **Coupon Codes** — Apply discount coupons at checkout
- **Order Tracking** — Real-time order status page (Pending → Preparing → Ready → Delivered)
- **Login & Signup** — Secure authentication with password hashing
- **About Page** — Café story, team, values
- **Contact Page** — Location map, contact form
- **Dark Mode** — Toggle between light and dark themes
- **Mobile Responsive** — Works on all screen sizes

### 👨‍💼 Admin Panel
- **Dashboard** — Total orders, revenue, pending orders, sales pie chart
- **Orders Management** — View all orders, filter by status, update order status live
- **Menu Management** — Add, edit, delete menu items with image support
- **Customer List** — View all registered customers
- **Coupon Management** — Create and manage discount coupon codes
- **Live Order Alerts** — Auto-notifies admin of new pending orders

### 🤖 AI Chatbot
- Understands **mood** (tired, happy, stressed, sad)
- Understands **taste** (sweet, spicy, cold, hot, healthy)
- Understands **budget** (e.g. "under ₹100")
- Quick suggestion buttons for fast interaction

### 📧 Email Notifications
- **Welcome email** sent to user on signup (with coupon code gift)
- **Login alert** sent to user on every login (security notification)
- **Admin notification** sent when a new user registers
- Emails sent in background threads (non-blocking)

---

## 📁 Project Structure

```
cafe-management/
│
├── app.py                  ← Main Flask app (all routes + email logic)
├── models.py               ← Database models (SQLAlchemy)
├── chatbot.py              ← AI recommendation chatbot logic
├── requirements.txt        ← Python dependencies
├── cafe.db                 ← SQLite database (auto-created on first run)
│
├── templates/              ← HTML pages (Jinja2 templates)
│   ├── base.html           ← Shared layout (navbar, footer, cart, chatbot)
│   ├── home.html           ← Landing page with hero section
│   ├── menu.html           ← Full menu with category filter
│   ├── cart.html           ← Checkout page
│   ├── about.html          ← About the café
│   ├── contact.html        ← Contact form and map
│   ├── login.html          ← Customer login
│   ├── signup.html         ← Customer registration
│   ├── order_status.html   ← Live order tracking
│   └── admin/
│       ├── base.html       ← Admin layout with sidebar
│       ├── login.html      ← Admin login page
│       ├── dashboard.html  ← Stats and charts
│       ├── orders.html     ← Orders table with filters
│       ├── order_detail.html ← Single order view
│       ├── menu.html       ← Menu items table
│       ├── item_form.html  ← Add / Edit menu item form
│       ├── customers.html  ← Customer list
│       └── coupons.html    ← Coupon management
│
└── static/
    ├── css/
    │   ├── style.css       ← Main website styles (dark mode, responsive)
    │   └── admin.css       ← Admin panel styles
    └── js/
        ├── main.js         ← Cart, chatbot, theme toggle logic
        └── admin.js        ← Admin order status updates
```

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python 3.10+, Flask 3.0 |
| **Database** | SQLite with Flask-SQLAlchemy |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **Templating** | Jinja2 |
| **Fonts** | Google Fonts (Playfair Display + DM Sans) |
| **Charts** | Chart.js (admin dashboard) |
| **Email** | Python smtplib + Gmail SMTP |
| **AI Chatbot** | Custom rule-based recommendation engine |
| **Auth** | Session-based with SHA-256 password hashing |

---

## ⚙️ Installation

### Prerequisites
- Python 3.10 or higher — [Download here](https://python.org)
- pip (comes with Python)
- A Gmail account (only needed for email feature)

### Step 1 — Download & Extract
Download the project ZIP and extract it. You should have a `cafe-management/` folder.

### Step 2 — Open Terminal in the Project Folder
```bash
cd path/to/cafe-management
```

For example on Windows:
```bash
cd C:\Users\YourName\Downloads\cafe-management
```

### Step 3 — Create a Virtual Environment (Recommended)
```bash
# Create
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on Mac/Linux
source venv/bin/activate
```
You will see `(venv)` appear in your terminal — that means it's active.

### Step 4 — Install Dependencies
```bash
pip install -r requirements.txt
```

This installs:
- `Flask` — web framework
- `Flask-SQLAlchemy` — database ORM
- `Werkzeug` — WSGI utilities (bundled with Flask)

---

## 🚀 Running the App

```bash
python app.py
```

On first run, you will see:
```
✅ Admin account created  ->  admin@cafe.com / admin123
✅ Menu items seeded (20 items)
✅ Default coupons added  ->  WELCOME10 (10%)  |  SAVE20 (20%)
--------------------------------------------------
Server starting at  http://localhost:5000
Admin panel at      http://localhost:5000/admin
--------------------------------------------------
```

Now open your browser:

| Page | URL |
|------|-----|
| 🌐 Website | http://localhost:5000 |
| 🔐 Admin Panel | http://localhost:5000/admin |

To stop the server press `Ctrl + C` in the terminal.

---

## 🔐 Admin Panel

### Login Credentials
| Field | Value |
|-------|-------|
| **URL** | http://localhost:5000/admin |
| **Email** | `admin@cafe.com` |
| **Password** | `admin123` |

### Admin Panel Pages

| Page | URL | What you can do |
|------|-----|-----------------|
| Dashboard | `/admin` | View stats, revenue, order chart |
| Orders | `/admin/orders` | View & update all orders |
| Menu Items | `/admin/menu` | Add / Edit / Delete items |
| Add Item | `/admin/menu/add` | Add a new menu item |
| Customers | `/admin/customers` | View all registered users |
| Coupons | `/admin/coupons` | Create discount codes |

### Updating Order Status
On the Orders page, use the dropdown next to each order to change status:
- ⏳ **Pending** — order just placed
- 👨‍🍳 **Preparing** — kitchen is working on it
- ✅ **Ready** — ready for pickup/serving
- 🎉 **Delivered** — completed

---

## 📧 Email Setup

By default, emails are **disabled** (they just print to terminal).  
To enable real emails, follow these steps:

### Step 1 — Get a Gmail App Password
1. Go to [myaccount.google.com](https://myaccount.google.com)
2. Click **Security** → **2-Step Verification** (enable if not already)
3. Scroll down → **App Passwords**
4. Select app: **Mail** | Device: **Other** → type `Cafe App`
5. Click **Generate** → copy the 16-character password

### Step 2 — Update app.py
Open `app.py` and find these 3 lines near the top:

```python
MAIL_SENDER   = 'your_email@gmail.com'    # ← Replace with your Gmail
MAIL_PASSWORD = 'xxxx xxxx xxxx xxxx'     # ← Replace with App Password
MAIL_ENABLED  = False                      # ← Change to True
```

### Emails That Are Sent

| Trigger | Recipient | Email Content |
|---------|-----------|---------------|
| New signup | New user | Welcome + 10% off coupon |
| Login | User | Security alert with login time |
| New signup | Admin | Notification with user details |

> **Note:** Never use your real Gmail password. Always use an App Password.

---

## 🤖 AI Chatbot

The chatbot is accessible via the floating 🤖 button on every page.

### How It Works
The chatbot matches keywords in your message to food tags in the database.

### Example Conversations

| You say | Bot suggests |
|---------|-------------|
| `I feel tired` | Espresso, Cappuccino, Cold Coffee |
| `Something sweet` | Chocolate Brownie, Cheesecake, Mango Smoothie |
| `Cold drink under ₹100` | Virgin Mojito |
| `I'm stressed` | Green Tea, Masala Chai |
| `Something healthy` | Green Tea, Avocado Toast |
| `I'm hungry` | Club Sandwich, Veg Pizza, Pancake Stack |
| `Something spicy` | Masala Chai, Veg Pizza |

### Quick Buttons
The chatbot has 4 quick suggestion buttons:
- 😴 Tired
- 🍰 Sweet
- 🥤 Cold
- 🥗 Healthy

### Upgrading to OpenAI (Optional)
Replace the `get_recommendation` function in `chatbot.py`:
```python
import openai
openai.api_key = "your-api-key"

def get_recommendation(message, items):
    menu_text = "\n".join([f"- {i['name']} (₹{i['price']})" for i in items])
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": f"You are a café assistant. Menu:\n{menu_text}"},
            {"role": "user",   "content": message}
        ]
    )
    return response.choices[0].message.content
```

---

## 🗄️ Database Tables

The app uses **SQLite** and auto-creates `cafe.db` on first run.

### users
| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| name | String | Full name |
| email | String | Email (unique) |
| phone | String | Phone number |
| password | String | SHA-256 hashed password |
| is_admin | Boolean | True = admin account |
| created_at | DateTime | Registration date |

### menu_items
| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| name | String | Item name |
| category | String | Coffee / Tea / Snacks etc. |
| price | Float | Price in ₹ |
| description | Text | Item description |
| image_url | String | Image URL |
| tags | String | Comma-separated tags for chatbot |
| is_featured | Boolean | Show on home page |
| is_available | Boolean | Show on menu |
| calories | Integer | Calorie count |

### orders
| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| user_id | Integer | FK to users (nullable for guests) |
| customer_name | String | Customer name |
| customer_email | String | Customer email |
| customer_phone | String | Customer phone |
| order_type | String | dine_in / takeaway |
| total_amount | Float | Final amount after discount |
| discount | Float | Discount applied |
| status | String | pending / preparing / ready / delivered |
| created_at | DateTime | Order timestamp |

### order_items
| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| order_id | Integer | FK to orders |
| menu_item_id | Integer | FK to menu_items |
| item_name | String | Snapshot of item name |
| quantity | Integer | Quantity ordered |
| price | Float | Price at time of order |

### reviews
| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| customer_name | String | Reviewer name |
| rating | Integer | 1–5 star rating |
| comment | Text | Review text |
| menu_item_id | Integer | FK to menu_items (optional) |
| created_at | DateTime | Review date |

### coupons
| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| code | String | Coupon code (e.g. SAVE20) |
| discount_percent | Float | Discount percentage |
| is_active | Boolean | Whether coupon is usable |

---

## 🌐 All Routes

### Customer Routes
| Method | URL | Description |
|--------|-----|-------------|
| GET | `/` | Home page |
| GET | `/menu` | Menu page with all categories |
| GET | `/about` | About page |
| GET/POST | `/contact` | Contact page |
| GET | `/cart` | Checkout page |
| GET/POST | `/login` | Customer login |
| GET/POST | `/signup` | Customer signup |
| GET | `/logout` | Logout |
| GET | `/order_status/<id>` | Order tracking page |

### API Routes
| Method | URL | Description |
|--------|-----|-------------|
| POST | `/place_order` | Submit cart as an order |
| POST | `/apply_coupon` | Validate and apply coupon |
| POST | `/submit_review` | Submit a customer review |
| POST | `/chatbot` | Get AI chatbot response |

### Admin Routes
| Method | URL | Description |
|--------|-----|-------------|
| GET/POST | `/admin/login` | Admin login |
| GET | `/admin/logout` | Admin logout |
| GET | `/admin` | Dashboard |
| GET | `/admin/orders` | All orders (filterable) |
| GET | `/admin/order/<id>` | Order detail |
| POST | `/admin/update_order_status` | Change order status |
| GET | `/admin/menu` | Menu items list |
| GET/POST | `/admin/menu/add` | Add new item |
| GET/POST | `/admin/menu/edit/<id>` | Edit item |
| POST | `/admin/menu/delete/<id>` | Delete item |
| GET | `/admin/customers` | Customer list |
| GET/POST | `/admin/coupons` | Coupon management |
| GET | `/api/orders/live` | Live pending orders (JSON) |

---

## 🎟️ Coupon Codes

Two default coupons are created on first run:

| Code | Discount | How to Use |
|------|----------|------------|
| `WELCOME10` | 10% off | Enter at checkout |
| `SAVE20` | 20% off | Enter at checkout |

Create new coupons anytime from the Admin Panel → Coupons.

---

## 🐛 Common Errors & Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| `No such file or directory: app.py` | Terminal is in wrong folder | Run `cd cafe-management` first |
| `ModuleNotFoundError: flask` | Packages not installed | Run `pip install -r requirements.txt` |
| `Invalid admin credentials` | DB not seeded yet | Delete `cafe.db` and restart `python app.py` |
| `Address already in use` | Port 5000 is busy | Close other apps using port 5000, or add `port=5001` in `app.run()` |
| `OperationalError: no such table` | DB schema changed | Delete `cafe.db` and restart |
| Email not sending | Wrong credentials or not enabled | Check `MAIL_SENDER`, `MAIL_PASSWORD`, and set `MAIL_ENABLED = True` |
| `SMTP Authentication Error` | Using Gmail password instead of App Password | Generate an App Password at myaccount.google.com |

---

## 🚀 Future Improvements

- [ ] Payment gateway integration (Razorpay / Stripe)
- [ ] Order confirmation email after checkout
- [ ] SMS notifications via Twilio
- [ ] Table reservation system
- [ ] Loyalty points / rewards program
- [ ] Export orders to Excel / PDF
- [ ] Deploy to cloud (Render / Railway / AWS)
- [ ] OpenAI-powered chatbot upgrade
- [ ] Push notifications for order status
- [ ] Multi-language support (Hindi, Gujarati)

---

## 📦 requirements.txt

```
Flask==3.0.0
Flask-SQLAlchemy==3.1.1
Werkzeug==3.0.1
```

Install with:
```bash
pip install -r requirements.txt
```

---

## 👨‍💻 Authors

**Viraj**  
CS Student | Full Stack Developer

**Frank Patel**  
CS Student | Full Stack Developer

> This project was built as a portfolio project demonstrating:
> Python Flask · SQLAlchemy · REST APIs · Frontend Design · Admin Panels · AI Integration · Email Automation

---

## 📄 License

This project is for educational and portfolio purposes.  
Feel free to use, modify, and build upon it.

---

<div align="center">

Made with ❤️ and ☕ by Viraj and Frank

**Star ⭐ this project if you found it helpful!**

</div>
