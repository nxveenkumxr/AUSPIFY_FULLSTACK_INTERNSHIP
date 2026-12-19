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
