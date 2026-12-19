document.addEventListener("DOMContentLoaded", function () {
  // Sidebar toggle
  const toggleBtn = document.getElementById("sidebarToggle");
  const sidebar = document.getElementById("appSidebar");
  const backdrop = document.getElementById("sidebarBackdrop");
  if (toggleBtn && sidebar && backdrop) {
    toggleBtn.addEventListener("click", function () {
      sidebar.classList.toggle("show");
      backdrop.classList.toggle("show");
    });
    backdrop.addEventListener("click", function () {
      sidebar.classList.remove("show");
      backdrop.classList.remove("show");
    });
  }

  // Delete confirmations
  document.querySelectorAll("form[data-confirm]").forEach(function (form) {
    form.addEventListener("submit", function (event) {
      if (!window.confirm(form.getAttribute("data-confirm") || "Are you sure?")) {
        event.preventDefault();
      }
    });
  });

  // Auto-dismiss alerts
  setTimeout(function () {
    document.querySelectorAll(".alert.auto-dismiss").forEach(function (el) {
      bootstrap.Alert.getOrCreateInstance(el).close();
    });
  }, 5000);

  // Filter category dropdown by selected transaction type on transaction form
  const typeSelect = document.getElementById("id_transaction_type");
  const catSelect = document.getElementById("id_category");
  const catDataEl = document.getElementById("categoriesJsonData");
  if (typeSelect && catSelect && catDataEl) {
    const allCategories = JSON.parse(catDataEl.textContent || "[]");
    function refreshCategories() {
      const selectedType = typeSelect.value;
      const currentVal = catSelect.value;
      catSelect.innerHTML = "";
      const placeholder = document.createElement("option");
      placeholder.value = "";
      placeholder.textContent = "---------";
      catSelect.appendChild(placeholder);
      allCategories
        .filter((c) => !selectedType || c.category_type === selectedType)
        .forEach((c) => {
          const opt = document.createElement("option");
          opt.value = c.id;
          opt.textContent = c.name;
          if (String(c.id) === String(currentVal)) opt.selected = true;
          catSelect.appendChild(opt);
        });
    }
    typeSelect.addEventListener("change", refreshCategories);
  }
});

// Pure JavaScript Canvas Chart Helpers (no external framework needed)
function drawTrendBarChart(canvasId, data) {
  const canvas = document.getElementById(canvasId);
  if (!canvas || !data || !data.labels) return;
  const ctx = canvas.getContext("2d");
  const dpr = window.devicePixelRatio || 1;
  const rect = canvas.parentElement.getBoundingClientRect();
  const width = Math.max(rect.width, 280);
  const height = 240;
  canvas.width = width * dpr;
  canvas.height = height * dpr;
  canvas.style.width = width + "px";
  canvas.style.height = height + "px";
  ctx.scale(dpr, dpr);

  const pad = { top: 20, right: 16, bottom: 34, left: 52 };
  const plotW = width - pad.left - pad.right;
  const plotH = height - pad.top - pad.bottom;

  const maxVal = Math.max(100, ...data.income, ...data.expense) * 1.15;

  // Grid lines
  ctx.strokeStyle = "#e2e8e5";
  ctx.lineWidth = 1;
  ctx.fillStyle = "#64748b";
  ctx.font = "11px system-ui, sans-serif";
  ctx.textAlign = "right";
  const steps = 4;
  for (let i = 0; i <= steps; i++) {
    const val = (maxVal / steps) * i;
    const y = pad.top + plotH - (val / maxVal) * plotH;
    ctx.beginPath();
    ctx.moveTo(pad.left, y);
    ctx.lineTo(width - pad.right, y);
    ctx.stroke();
    const label = val >= 1000 ? "₹" + (val / 1000).toFixed(0) + "k" : "₹" + Math.round(val);
    ctx.fillText(label, pad.left - 8, y + 4);
  }

  const groupW = plotW / data.labels.length;
  const barW = Math.min(24, groupW * 0.3);

  ctx.textAlign = "center";
  data.labels.forEach((label, idx) => {
    const center = pad.left + groupW * idx + groupW / 2;
    const incH = (data.income[idx] / maxVal) * plotH;
    const expH = (data.expense[idx] / maxVal) * plotH;

    // Income bar
    ctx.fillStyle = "#10b981";
    ctx.beginPath();
    ctx.roundRect(center - barW - 2, pad.top + plotH - incH, barW, incH, [4, 4, 0, 0]);
    ctx.fill();

    // Expense bar
    ctx.fillStyle = "#ef4444";
    ctx.beginPath();
    ctx.roundRect(center + 2, pad.top + plotH - expH, barW, expH, [4, 4, 0, 0]);
    ctx.fill();

    ctx.fillStyle = "#475569";
    ctx.font = "11px system-ui, sans-serif";
    ctx.fillText(label, center, height - 12);
  });
}

function drawDonutChart(canvasId, items) {
  const canvas = document.getElementById(canvasId);
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  const dpr = window.devicePixelRatio || 1;
  const size = 210;
  canvas.width = size * dpr;
  canvas.height = size * dpr;
  canvas.style.width = size + "px";
  canvas.style.height = size + "px";
  ctx.scale(dpr, dpr);

  const cx = size / 2;
  const cy = size / 2;
  const radius = 82;
  const thickness = 26;

  const total = (items || []).reduce((acc, item) => acc + Number(item.total || 0), 0);
  if (total <= 0) {
    ctx.strokeStyle = "#e2e8e5";
    ctx.lineWidth = thickness;
    ctx.beginPath();
    ctx.arc(cx, cy, radius - thickness / 2, 0, Math.PI * 2);
    ctx.stroke();
    ctx.fillStyle = "#64748b";
    ctx.font = "13px system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("No expenses", cx, cy + 5);
    return;
  }

  let startAngle = -Math.PI / 2;
  items.forEach((item) => {
    const slice = (Number(item.total) / total) * Math.PI * 2;
    ctx.strokeStyle = item.color || "#059669";
    ctx.lineWidth = thickness;
    ctx.beginPath();
    ctx.arc(cx, cy, radius - thickness / 2, startAngle, startAngle + slice);
    ctx.stroke();
    startAngle += slice;
  });

  ctx.fillStyle = "#0f172a";
  ctx.font = "bold 14px system-ui, sans-serif";
  ctx.textAlign = "center";
  ctx.fillText("₹" + Math.round(total).toLocaleString("en-IN"), cx, cy + 2);
  ctx.fillStyle = "#64748b";
  ctx.font = "11px system-ui, sans-serif";
  ctx.fillText("Total Spent", cx, cy + 18);
}

// Light / Dark Theme Toggle
(function () {
  function syncIcon(theme) {
    const icon = document.getElementById("themeIcon");
    if (icon) icon.className = theme === "dark" ? "bi bi-sun-fill text-warning" : "bi bi-moon-stars-fill";
  }
  document.addEventListener("DOMContentLoaded", function () {
    syncIcon(document.documentElement.getAttribute("data-bs-theme") || "light");
    const btn = document.getElementById("themeToggle");
    if (btn) {
      btn.addEventListener("click", function () {
        const cur = document.documentElement.getAttribute("data-bs-theme") === "dark" ? "dark" : "light";
        const next = cur === "dark" ? "light" : "dark";
        document.documentElement.setAttribute("data-bs-theme", next);
        localStorage.setItem("auspify_theme", next);
        syncIcon(next);
      });
    }
  });
})();
