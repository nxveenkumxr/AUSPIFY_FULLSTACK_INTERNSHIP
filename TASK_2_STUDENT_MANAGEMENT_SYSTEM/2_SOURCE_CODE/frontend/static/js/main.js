document.addEventListener("DOMContentLoaded", function () {
  // Mobile sidebar toggle
  const toggleBtn = document.getElementById("sidebarToggle");
  const sidebar = document.getElementById("appSidebar");
  const backdrop = document.getElementById("sidebarBackdrop");

  function closeSidebar() {
    if (sidebar) sidebar.classList.remove("show");
    if (backdrop) backdrop.classList.remove("show");
  }

  if (toggleBtn && sidebar && backdrop) {
    toggleBtn.addEventListener("click", function () {
      sidebar.classList.toggle("show");
      backdrop.classList.toggle("show");
    });
    backdrop.addEventListener("click", closeSidebar);
  }

  // Live preview for student profile image upload
  const fileInput = document.getElementById("id_profile_image");
  const previewImg = document.getElementById("profilePreviewImg");
  const previewPlaceholder = document.getElementById("profilePreviewPlaceholder");

  if (fileInput && previewImg) {
    fileInput.addEventListener("change", function (event) {
      const file = event.target.files && event.target.files[0];
      if (!file || !file.type.startsWith("image/")) return;
      const reader = new FileReader();
      reader.onload = function (e) {
        previewImg.src = e.target.result;
        previewImg.classList.remove("d-none");
        if (previewPlaceholder) previewPlaceholder.classList.add("d-none");
      };
      reader.readAsDataURL(file);
    });
  }

  // Generic confirmation for inline delete forms
  document.querySelectorAll("form[data-confirm]").forEach(function (form) {
    form.addEventListener("submit", function (event) {
      const msg = form.getAttribute("data-confirm") || "Are you sure you want to delete this record?";
      if (!window.confirm(msg)) {
        event.preventDefault();
      }
    });
  });

  // Auto-dismiss success/info alerts after 5 seconds
  setTimeout(function () {
    document.querySelectorAll(".alert.auto-dismiss").forEach(function (el) {
      const instance = bootstrap.Alert.getOrCreateInstance(el);
      instance.close();
    });
  }, 5000);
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
