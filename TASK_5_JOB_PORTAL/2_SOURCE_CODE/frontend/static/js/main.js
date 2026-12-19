document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll("form[data-confirm]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      if (!window.confirm(f.getAttribute("data-confirm") || "Are you sure?")) e.preventDefault();
    });
  });
  const roleSelect = document.getElementById("id_role");
  const compWrap = document.getElementById("companyFieldWrap");
  if (roleSelect && compWrap) {
    const toggle = () => compWrap.classList.toggle("d-none", roleSelect.value !== "employer");
    roleSelect.addEventListener("change", toggle);
    toggle();
  }
});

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
