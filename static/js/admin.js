/* ========================================
   ADMIN: ORDER STATUS UPDATE
   ======================================== */
function updateStatus(orderId, status) {
  fetch("/admin/update_order_status", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ order_id: orderId, status }),
  })
    .then((r) => r.json())
    .then((d) => {
      if (d.success) showAdminToast(`Order #${orderId} → ${status}`);
    });
}

function showAdminToast(msg) {
  const t = document.createElement("div");
  t.style.cssText = `
    position:fixed; top:1rem; right:1rem; z-index:9999;
    background:#4caf50; color:white; padding:.75rem 1.5rem;
    border-radius:12px; font-weight:600; font-size:.9rem;
    box-shadow:0 8px 24px rgba(76,175,80,.4);
    animation:alertIn .3s ease;
  `;
  t.textContent = "✓ " + msg;
  document.body.appendChild(t);
  setTimeout(() => t.remove(), 2500);
}

/* ========================================
   ADMIN: DELETE MENU ITEM
   ======================================== */
function deleteItem(id) {
  if (!confirm("Delete this menu item?")) return;
  fetch(`/admin/menu/delete/${id}`, { method: "POST" })
    .then((r) => r.json())
    .then((d) => {
      if (d.success) location.reload();
    });
}

/* ========================================
   ADMIN DASHBOARD: CHART + LIVE POLLING
   Expects window.PAGE_DATA = { categorySales, pendingOrders }
   ======================================== */
document.addEventListener("DOMContentLoaded", () => {
  const data = window.PAGE_DATA;
  if (!data) return;

  // Sales chart
  if (data.categorySales && document.getElementById("salesChart")) {
    const labels = Object.keys(data.categorySales);
    const values = Object.values(data.categorySales);
    const colors = [
      "#c8853a",
      "#4caf50",
      "#2196f3",
      "#ff5722",
      "#9c27b0",
      "#00bcd4",
    ];
    new Chart(document.getElementById("salesChart"), {
      type: "doughnut",
      data: {
        labels,
        datasets: [
          {
            data: values,
            backgroundColor: colors.slice(0, labels.length),
            borderWidth: 2,
            borderColor: "#fff",
          },
        ],
      },
      options: {
        responsive: true,
        plugins: { legend: { position: "bottom" } },
      },
    });
  }

  // Live order polling
  if (typeof data.pendingOrders === "number") {
    let prevCount = data.pendingOrders;
    setInterval(() => {
      fetch("/api/orders/live")
        .then((r) => r.json())
        .then((orders) => {
          if (orders.length > prevCount) {
            const alert = document.getElementById("liveAlert");
            document.getElementById("liveAlertText").textContent =
              `New order #${orders[0].id} from ${orders[0].customer}!`;
            alert.style.display = "block";
            setTimeout(() => (alert.style.display = "none"), 5000);
          }
          prevCount = orders.length;
        });
    }, 10000);
  }
});
