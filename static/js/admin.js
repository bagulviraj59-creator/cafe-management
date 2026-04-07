// Admin Panel JS

function updateStatus(orderId, status) {
  fetch('/admin/update_order_status', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ order_id: orderId, status })
  }).then(r => r.json()).then(d => {
    if (d.success) {
      // Flash a quick success note
      showAdminToast(`Order #${orderId} → ${status}`);
    }
  });
}

function showAdminToast(msg) {
  const t = document.createElement('div');
  t.style.cssText = `
    position:fixed; top:1rem; right:1rem; z-index:9999;
    background:#4caf50; color:white; padding:.75rem 1.5rem;
    border-radius:12px; font-weight:600; font-size:.9rem;
    box-shadow:0 8px 24px rgba(76,175,80,.4);
    animation:alertIn .3s ease;
  `;
  t.textContent = '✓ ' + msg;
  document.body.appendChild(t);
  setTimeout(() => t.remove(), 2500);
}
