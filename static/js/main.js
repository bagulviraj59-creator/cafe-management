// ===== CART SYSTEM =====
function getCart() {
  try { return JSON.parse(localStorage.getItem('cafe_cart') || '[]'); } catch { return []; }
}
function saveCart(cart) {
  localStorage.setItem('cafe_cart', JSON.stringify(cart));
}

function addToCart(id, name, price) {
  let cart = getCart();
  const existing = cart.find(i => i.id === id);
  if (existing) {
    existing.qty++;
  } else {
    cart.push({ id, name, price: parseFloat(price), qty: 1 });
  }
  saveCart(cart);
  updateCartUI();
  showCartToast(name);
}

function showCartToast(name) {
  const existing = document.querySelector('.cart-toast');
  if (existing) existing.remove();
  const toast = document.createElement('div');
  toast.className = 'cart-toast';
  toast.innerHTML = `<span>✓</span> ${name} added to cart!`;
  toast.style.cssText = `
    position:fixed; bottom:5rem; right:2rem; z-index:3000;
    background:#4caf50; color:white; padding:.75rem 1.25rem;
    border-radius:12px; font-weight:600; font-size:.9rem;
    box-shadow:0 8px 24px rgba(76,175,80,.4);
    animation: slideIn .3s ease;
    display:flex; align-items:center; gap:.5rem;
  `;
  document.body.appendChild(toast);
  setTimeout(() => toast.remove(), 2200);
}

function updateCartUI() {
  const cart = getCart();
  const totalQty = cart.reduce((s, i) => s + i.qty, 0);
  const totalPrice = cart.reduce((s, i) => s + i.price * i.qty, 0);

  document.getElementById('cartCount').textContent = totalQty;
  renderCartSidebar(cart, totalPrice);
}

function renderCartSidebar(cart, total) {
  const itemsDiv = document.getElementById('cartItems');
  const footer = document.getElementById('cartFooter');
  if (!itemsDiv) return;

  if (cart.length === 0) {
    itemsDiv.innerHTML = `<div class="cart-empty"><p>☕ Your cart is empty</p><a href="/menu" onclick="toggleCart()">Browse Menu →</a></div>`;
    footer.style.display = 'none';
    return;
  }

  footer.style.display = '';
  let html = '';
  cart.forEach(item => {
    html += `
      <div class="cart-item">
        <div class="cart-item-info">
          <strong>${item.name}</strong>
          <span>₹${item.price} each</span>
        </div>
        <div class="cart-item-qty">
          <button onclick="cartChangeQty(${item.id}, -1)">−</button>
          <span>${item.qty}</span>
          <button onclick="cartChangeQty(${item.id}, 1)">+</button>
        </div>
        <div class="cart-item-total">₹${(item.price * item.qty).toFixed(0)}</div>
        <button class="cart-remove" onclick="cartRemove(${item.id})">×</button>
      </div>`;
  });
  itemsDiv.innerHTML = html;

  document.getElementById('subtotalAmt').textContent = '₹' + total.toFixed(0);
  document.getElementById('totalAmt').textContent = '₹' + total.toFixed(0);
}

function cartChangeQty(id, delta) {
  let cart = getCart();
  cart = cart.map(i => i.id === id ? { ...i, qty: Math.max(1, i.qty + delta) } : i);
  saveCart(cart); updateCartUI();
}
function cartRemove(id) {
  let cart = getCart().filter(i => i.id !== id);
  saveCart(cart); updateCartUI();
}

function toggleCart() {
  document.getElementById('cartSidebar').classList.toggle('open');
  document.getElementById('cartOverlay').classList.toggle('open');
}

function applyCoupon() {
  const code = document.getElementById('couponInput').value;
  const cart = getCart();
  const subtotal = cart.reduce((s, i) => s + i.price * i.qty, 0);
  fetch('/apply_coupon', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ code, total: subtotal })
  }).then(r => r.json()).then(d => {
    if (d.success) {
      const discount = d.discount;
      document.getElementById('discountRow').style.display = '';
      document.getElementById('discountAmt').textContent = '-₹' + discount.toFixed(0);
      document.getElementById('totalAmt').textContent = '₹' + (subtotal - discount).toFixed(0);
      document.getElementById('couponInput').style.borderColor = '#4caf50';
    } else {
      document.getElementById('couponInput').style.borderColor = '#e53935';
    }
  });
}

// ===== CHATBOT =====
function toggleChatbot() {
  document.getElementById('chatbotWindow').classList.toggle('open');
}

function quickChat(msg) {
  document.getElementById('chatInput').value = msg;
  sendChat();
}

function sendChat() {
  const input = document.getElementById('chatInput');
  const msg = input.value.trim();
  if (!msg) return;

  appendMessage(msg, 'user');
  input.value = '';

  appendMessage('...', 'bot', 'typing-msg');

  fetch('/chatbot', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message: msg })
  }).then(r => r.json()).then(d => {
    document.querySelector('.typing-msg')?.remove();
    appendMessage(d.response, 'bot');
  }).catch(() => {
    document.querySelector('.typing-msg')?.remove();
    appendMessage('Sorry, I\'m having trouble connecting. Please try again! ☕', 'bot');
  });
}

function appendMessage(text, type, extraClass = '') {
  const messages = document.getElementById('chatMessages');
  const div = document.createElement('div');
  div.className = `chat-msg ${type === 'user' ? 'user-msg' : 'bot-msg'} ${extraClass}`;
  div.textContent = text;
  messages.appendChild(div);
  messages.scrollTop = messages.scrollHeight;
}

// ===== THEME =====
function toggleTheme() {
  const html = document.documentElement;
  const current = html.getAttribute('data-theme');
  const next = current === 'dark' ? 'light' : 'dark';
  html.setAttribute('data-theme', next);
  localStorage.setItem('cafe_theme', next);
  document.querySelector('.theme-toggle').textContent = next === 'dark' ? '☀️' : '🌙';
}

function loadTheme() {
  const saved = localStorage.getItem('cafe_theme') || 'light';
  document.documentElement.setAttribute('data-theme', saved);
  const btn = document.querySelector('.theme-toggle');
  if (btn) btn.textContent = saved === 'dark' ? '☀️' : '🌙';
}

// ===== NAVBAR SCROLL =====
function handleNavScroll() {
  const nav = document.getElementById('navbar');
  if (!nav) return;
  nav.style.boxShadow = window.scrollY > 50 ? '0 4px 24px rgba(0,0,0,.12)' : 'none';
}

// ===== MOBILE MENU =====
function toggleMenu() {
  document.getElementById('navLinks').classList.toggle('open');
}

// ===== INIT =====
document.addEventListener('DOMContentLoaded', () => {
  loadTheme();
  updateCartUI();
  window.addEventListener('scroll', handleNavScroll);
});
