/* ========================================
   CART STORAGE
   ======================================== */
function getCart() {
  try {
    return JSON.parse(localStorage.getItem("cafe_cart") || "[]");
  } catch {
    return [];
  }
}
function saveCart(cart) {
  localStorage.setItem("cafe_cart", JSON.stringify(cart));
}
function getSubtotal() {
  return getCart().reduce((s, i) => s + i.price * i.qty, 0);
}

/* ========================================
   SHARED: TOAST NOTIFICATION
   ======================================== */
function showToast(msg, opts = {}) {
  const { position = "bottom", bg = "#4caf50", duration = 2200 } = opts;
  const existing = document.querySelector(".toast-msg");
  if (existing) existing.remove();
  const toast = document.createElement("div");
  toast.className = "toast-msg";
  toast.innerHTML = `<span>✓</span> ${msg}`;
  toast.style.cssText = `
    position:fixed; ${position === "top" ? "top:1rem" : "bottom:5rem"}; right:2rem; z-index:3000;
    background:${bg}; color:white; padding:.75rem 1.25rem;
    border-radius:12px; font-weight:600; font-size:.9rem;
    box-shadow:0 8px 24px rgba(0,0,0,.3);
    animation: slideIn .3s ease;
    display:flex; align-items:center; gap:.5rem;
  `;
  document.body.appendChild(toast);
  setTimeout(() => toast.remove(), duration);
}

/* ========================================
   SHARED: TOGGLE HELPER
   ======================================== */
function _toggle(...ids) {
  ids.forEach((id) => document.getElementById(id)?.classList.toggle("open"));
}

/* ========================================
   CART: ADD / CHANGE / REMOVE
   ======================================== */
function addToCart(id, name, price) {
  let cart = getCart();
  const existing = cart.find((i) => i.id === id);
  if (existing) {
    existing.qty++;
  } else {
    cart.push({ id, name, price: parseFloat(price), qty: 1 });
  }
  saveCart(cart);
  updateCartUI();
  showToast(name + " added to cart!");
}

function cartChangeQty(id, delta) {
  let cart = getCart();
  cart = cart.map((i) =>
    i.id === id ? { ...i, qty: Math.max(1, i.qty + delta) } : i,
  );
  saveCart(cart);
  updateCartUI();
}
function cartRemove(id) {
  saveCart(getCart().filter((i) => i.id !== id));
  updateCartUI();
}

/* ========================================
   CART: UI UPDATE
   ======================================== */
function updateCartUI() {
  const cart = getCart();
  const totalQty = cart.reduce((s, i) => s + i.qty, 0);
  const totalPrice = cart.reduce((s, i) => s + i.price * i.qty, 0);
  document.getElementById("cartCount").textContent = totalQty;
  renderCartSidebar(cart, totalPrice);
}

function renderCartSidebar(cart, total) {
  const itemsDiv = document.getElementById("cartItems");
  const footer = document.getElementById("cartFooter");
  if (!itemsDiv) return;

  if (cart.length === 0) {
    itemsDiv.innerHTML =
      '<div class="cart-empty"><p>☕ Your cart is empty</p><a href="/menu" onclick="toggleCart()">Browse Menu →</a></div>';
    footer.style.display = "none";
    return;
  }

  footer.style.display = "";
  let html = "";
  cart.forEach((item) => {
    html += `
      <div class="cart-item">
        <div class="cart-item-info"><strong>${item.name}</strong><span>₹${item.price} each</span></div>
        <div class="cart-item-qty">
          <button class="qty-btn" onclick="cartChangeQty(${item.id}, -1)">−</button>
          <span>${item.qty}</span>
          <button class="qty-btn" onclick="cartChangeQty(${item.id}, 1)">+</button>
        </div>
        <div class="cart-item-total">₹${(item.price * item.qty).toFixed(0)}</div>
        <button class="cart-remove" onclick="cartRemove(${item.id})">×</button>
      </div>`;
  });
  itemsDiv.innerHTML = html;
  document.getElementById("subtotalAmt").textContent = "₹" + total.toFixed(0);
  document.getElementById("totalAmt").textContent = "₹" + total.toFixed(0);
}

/* ========================================
   CART SIDEBAR & CHATBOT TOGGLE
   ======================================== */
function toggleCart() {
  _toggle("cartSidebar", "cartOverlay");
}
function toggleChatbot() {
  _toggle("chatbotWindow");
}
function toggleMenu() {
  _toggle("navLinks");
}

/* ========================================
   COUPON (sidebar)
   ======================================== */
function applyCoupon() {
  const code = document.getElementById("couponInput").value;
  const subtotal = getSubtotal();
  fetch("/apply_coupon", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ code, total: subtotal }),
  })
    .then((r) => r.json())
    .then((d) => {
      if (d.success) {
        document.getElementById("discountRow").style.display = "";
        document.getElementById("discountAmt").textContent =
          "-₹" + d.discount.toFixed(0);
        document.getElementById("totalAmt").textContent =
          "₹" + (subtotal - d.discount).toFixed(0);
        document.getElementById("couponInput").style.borderColor = "#4caf50";
      } else {
        document.getElementById("couponInput").style.borderColor = "#e53935";
      }
    });
}

/* ========================================
   CHATBOT
   ======================================== */
function quickChat(msg) {
  document.getElementById("chatInput").value = msg;
  sendChat();
}

function sendChat() {
  const input = document.getElementById("chatInput");
  const msg = input.value.trim();
  if (!msg) return;
  appendMessage(msg, "user");
  input.value = "";
  appendMessage("...", "bot", "typing-msg");
  fetch("/chatbot", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: msg }),
  })
    .then((r) => r.json())
    .then((d) => {
      document.querySelector(".typing-msg")?.remove();
      appendMessage(d.response, "bot");
    })
    .catch(() => {
      document.querySelector(".typing-msg")?.remove();
      appendMessage(
        "Sorry, I'm having trouble connecting. Please try again! ☕",
        "bot",
      );
    });
}

function appendMessage(text, type, extraClass = "") {
  const messages = document.getElementById("chatMessages");
  const div = document.createElement("div");
  div.className = `chat-msg ${type === "user" ? "user-msg" : "bot-msg"} ${extraClass}`;
  div.textContent = text;
  messages.appendChild(div);
  messages.scrollTop = messages.scrollHeight;
}

/* ========================================
   THEME
   ======================================== */
function toggleTheme() {
  const html = document.documentElement;
  const next = html.getAttribute("data-theme") === "dark" ? "light" : "dark";
  html.setAttribute("data-theme", next);
  localStorage.setItem("cafe_theme", next);
  document.querySelector(".theme-toggle").textContent =
    next === "dark" ? "☀️" : "🌙";
}

function loadTheme() {
  const saved = localStorage.getItem("cafe_theme") || "light";
  document.documentElement.setAttribute("data-theme", saved);
  const btn = document.querySelector(".theme-toggle");
  if (btn) btn.textContent = saved === "dark" ? "☀️" : "🌙";
}

/* ========================================
   NAV SCROLL SHADOW
   ======================================== */
function handleNavScroll() {
  const nav = document.getElementById("navbar");
  if (nav)
    nav.style.boxShadow =
      window.scrollY > 50 ? "0 4px 24px rgba(0,0,0,.12)" : "none";
}

/* ========================================
   MENU PAGE: category filter + qty + add
   ======================================== */
function filterCategory(cat) {
  document
    .querySelectorAll(".tab-btn")
    .forEach((b) => b.classList.remove("active"));
  event.target.classList.add("active");
  if (cat === "all") {
    document
      .querySelectorAll(".menu-section")
      .forEach((s) => (s.style.display = ""));
  } else {
    document.querySelectorAll(".menu-section").forEach((s) => {
      s.style.display = s.id === "cat-" + cat ? "" : "none";
    });
  }
}

function changeQty(btn, delta) {
  const qtySpan = btn.parentElement.querySelector(".qty-val");
  let qty = parseInt(qtySpan.textContent) + delta;
  qtySpan.textContent = Math.max(1, Math.min(10, qty));
}

function addToCartFromMenu(btn, id, name, price) {
  const qty = parseInt(btn.parentElement.querySelector(".qty-val").textContent);
  for (let i = 0; i < qty; i++) addToCart(id, name, price);
  btn.textContent = "✓ Added!";
  btn.style.background = "var(--green)";
  setTimeout(() => {
    btn.textContent = "Add to Cart";
    btn.style.background = "";
  }, 1500);
}

/* ========================================
   HOME PAGE: review modal
   ======================================== */
let selectedRating = 5;
function setRating(val) {
  selectedRating = val;
  const stars = document.querySelectorAll("#starPicker span");
  stars.forEach((s, i) => (s.textContent = i < val ? "⭐" : "☆"));
}

function submitReview() {
  const name = document.getElementById("reviewName")?.value;
  const comment = document.getElementById("reviewComment")?.value;
  if (!name || !comment) {
    alert("Please fill in all fields.");
    return;
  }
  fetch("/submit_review", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name, rating: selectedRating, comment }),
  })
    .then((r) => r.json())
    .then((d) => {
      if (d.success) {
        document.getElementById("reviewModal").classList.remove("open");
        alert("Thank you for your review! ⭐");
      }
    });
}

/* ========================================
   CHECKOUT PAGE
   ======================================== */
let appliedDiscount = 0;

function renderCheckout() {
  const cart = getCart();
  const itemsDiv = document.getElementById("checkoutItems");
  const summaryDiv = document.getElementById("summaryItems");
  const form = document.getElementById("customerForm");
  const payOpts = document.getElementById("paymentOptions");
  const placeBtn = document.getElementById("placeOrderBtn");
  if (!itemsDiv) return; // not on checkout page

  if (cart.length === 0) {
    itemsDiv.innerHTML =
      '<div class="cart-empty-msg"><p>Your cart is empty!</p><a href="/menu" class="btn btn-primary">Browse Menu</a></div>';
    if (summaryDiv) summaryDiv.innerHTML = "";
    if (form) form.style.display = "none";
    if (payOpts) payOpts.style.display = "none";
    if (placeBtn) placeBtn.style.display = "none";
    return;
  }

  if (form) form.style.display = "";
  if (payOpts) payOpts.style.display = "";
  if (placeBtn) placeBtn.style.display = "";

  let subtotal = 0,
    itemsHtml = "",
    summaryHtml = "";
  cart.forEach((item) => {
    subtotal += item.price * item.qty;
    itemsHtml += `
      <div class="checkout-item">
        <div class="checkout-item-info"><strong>${item.name}</strong><span>₹${item.price} each</span></div>
        <div class="checkout-item-qty">
          <button class="qty-btn" onclick="updateCartQty(${item.id}, -1)">−</button>
          <span>${item.qty}</span>
          <button class="qty-btn" onclick="updateCartQty(${item.id}, 1)">+</button>
        </div>
        <div class="checkout-item-total">₹${(item.price * item.qty).toFixed(0)}</div>
        <button onclick="removeFromCart(${item.id})" class="remove-btn">🗑️</button>
      </div>`;
    summaryHtml += `<div class="summary-row"><span>${item.name} x${item.qty}</span><span>₹${(item.price * item.qty).toFixed(0)}</span></div>`;
  });

  itemsDiv.innerHTML = itemsHtml;
  if (summaryDiv) summaryDiv.innerHTML = summaryHtml;

  const tax = subtotal * 0.05;
  const total = subtotal - appliedDiscount + tax;
  const el = (id) => document.getElementById(id);
  el("sumSubtotal").textContent = "₹" + subtotal.toFixed(0);
  el("sumTax").textContent = "₹" + tax.toFixed(0);
  el("sumTotal").textContent = "₹" + total.toFixed(0);
  if (appliedDiscount > 0) {
    el("sumDiscRow").style.display = "";
    el("sumDiscount").textContent = "-₹" + appliedDiscount.toFixed(0);
  }
}

function updateCartQty(id, delta) {
  let cart = getCart();
  cart = cart.map((i) =>
    i.id === id ? { ...i, qty: Math.max(1, i.qty + delta) } : i,
  );
  saveCart(cart);
  updateCartUI();
  renderCheckout();
}

function removeFromCart(id) {
  saveCart(getCart().filter((i) => i.id !== id));
  updateCartUI();
  renderCheckout();
}

function applyCheckoutCoupon() {
  const code = document.getElementById("checkoutCoupon").value;
  const subtotal = getSubtotal();
  fetch("/apply_coupon", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ code, total: subtotal }),
  })
    .then((r) => r.json())
    .then((d) => {
      const msg = document.getElementById("couponMsg");
      if (d.success) {
        appliedDiscount = d.discount;
        msg.textContent = `✅ ${d.percent}% discount applied!`;
        msg.className = "coupon-msg success";
      } else {
        appliedDiscount = 0;
        msg.textContent = "❌ " + d.message;
        msg.className = "coupon-msg error";
      }
      renderCheckout();
    });
}

function placeOrder() {
  const name = document.getElementById("custName").value;
  const phone = document.getElementById("custPhone").value;
  if (!name || !phone) {
    alert("Please enter your name and phone number.");
    return;
  }

  const cart = getCart();
  const btn = document.getElementById("placeOrderBtn");
  btn.textContent = "Placing Order...";
  btn.disabled = true;

  fetch("/place_order", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      cart,
      name,
      email: document.getElementById("custEmail").value,
      phone,
      order_type: document.getElementById("orderType").value,
      coupon: document.getElementById("checkoutCoupon").value,
    }),
  })
    .then((r) => r.json())
    .then((d) => {
      if (d.success) {
        document.getElementById("orderIdDisplay").textContent =
          "#" + d.order_id;
        document.getElementById("trackOrderLink").href =
          "/order_status/" + d.order_id;
        document.getElementById("successModal").classList.add("open");
        saveCart([]);
        updateCartUI();
      } else {
        alert("Failed to place order. Please try again.");
        btn.textContent = "🍽️ Place Order";
        btn.disabled = false;
      }
    });
}

/* ========================================
   INIT
   ======================================== */
document.addEventListener("DOMContentLoaded", () => {
  loadTheme();
  updateCartUI();
  renderCheckout();
  window.addEventListener("scroll", handleNavScroll);
});
