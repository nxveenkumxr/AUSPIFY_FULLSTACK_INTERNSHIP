/* Portfolio Interactions — Naveen Kumar S (Zero third-party JS dependencies) */
const PROJECT_DETAILS = {
  civicconnect: {
    code: "FEATURED INDEPENDENT PROJECT",
    title: "CivicConnect — Government Grievance Management System",
    subtitle: "Web Portal + Native Kotlin Android Application (v2.0.0 APK Release)",
    description:
      "A full-stack public grievance redressal platform enabling citizens to submit and track complaints while empowering administrators, department heads, and field officers to manage resolution workflows across a shared Django + MySQL backend.",
    features: [
      "Citizen registration, authentication, and role-based access control (Citizen, Officer, Department Head, Admin).",
      "Multi-category complaint intake with location tagging and photographic evidence upload.",
      "Unique standardized grievance tracking IDs (GRV-YYYY-XXXX) with visual status timeline.",
      "Department routing, officer assignment, investigation notes, and resolution photo uploads.",
      "Priority management, immutable audit history log, in-app notifications, and feedback ratings.",
      "PDF dossier generation (ReportLab) and structured CSV export endpoints.",
      "Native Kotlin Android app (Material Design 3) with Retrofit/JWT auth, Room offline drafts, and WebSocket updates via Django Channels."
    ],
    stack: [
      "HTML5", "CSS3", "JavaScript", "Bootstrap 5", "Python", "Django",
      "Django REST Framework", "Django Channels", "MySQL", "Kotlin (Android)", "Material 3", "Retrofit", "Room"
    ],
    architecture:
      "Shared Django backend + REST API v1 + Daphne ASGI WebSockets connected to MySQL, serving both the responsive Bootstrap 5 web portal and the native Kotlin Android app (JWT authentication). Note: Distributed as a downloadable v2.0.0 debug APK release on GitHub — not a Play Store listing and no public live web host is claimed.",
    image: "assets/screenshots/civicconnect_logo.webp",
    isLogo: true,
    github: "https://github.com/nxveenkumxr/Government_Grievance",
    apk: "https://github.com/nxveenkumxr/Government_Grievance/releases/download/v2.0.0/CivicConnect-app-debug.apk"
  },
  task2: {
    code: "AUSPIFY INTERNSHIP · TASK 2 (COMPLETED)",
    title: "Student Management System (EduTrack SMS)",
    subtitle: "Django + MySQL Admin Portal",
    description:
      "A full-stack student record management portal with administrator authentication, department & year analytics, profile photo uploads, attendance tracking, and academic marks management.",
    features: [
      "Admin login/logout with Django authentication and password hashing.",
      "Dashboard displaying total students, departments, attendance logs, academic records, department-wise & year-wise counts, and recent registrations.",
      "Complete student CRUD (add, view, edit, delete with confirmation page) and profile photo upload with live preview.",
      "Search by ID, name, email, or phone; filter by department and year of study with pagination.",
      "Normalized Department model with protected delete to prevent removing departments with students.",
      "Student profile page with attendance logs (unique per day) and academic marks with auto-calculated grades."
    ],
    stack: ["HTML5", "CSS3", "JavaScript", "Bootstrap 5", "Python", "Django", "MySQL", "Pillow"],
    image: "assets/screenshots/task2_sms_dashboard.webp",
    github: null
  },
  task3: {
    code: "AUSPIFY INTERNSHIP · TASK 3 (COMPLETED)",
    title: "Expense Tracker Web Application (FinTrack)",
    subtitle: "Personal Finance Tracker with User Isolation",
    description:
      "A multi-user personal finance management app where every registered user tracks only their own income, expenses, custom categories, and monthly reports with pure JavaScript HTML5 Canvas charts.",
    features: [
      "User registration (auto-seeds default Income/Expense categories), login, and logout.",
      "Strict per-user data isolation on all transaction and category queries.",
      "Dashboard with current balance, total income/expenses, monthly summary, 6-month grouped bar chart, and category expense donut chart.",
      "Add income, add expense, edit, and delete transactions with payment methods (Cash, Card, UPI, Bank Transfer, Other).",
      "Search, type filter, category filter, and date-range filtering with filtered totals.",
      "Printable monthly financial report with savings rate and category-wise expense breakdown."
    ],
    stack: ["HTML5", "CSS3", "JavaScript (Canvas Charts)", "Bootstrap 5", "Python", "Django", "MySQL"],
    image: "assets/screenshots/task3_expense_dashboard.webp",
    github: null
  },
  task4: {
    code: "AUSPIFY INTERNSHIP · TASK 4 (COMPLETED)",
    title: "E-Commerce Website (ShopNest)",
    subtitle: "Online Storefront + Admin Panel (Cash on Delivery)",
    description:
      "A complete online shopping application featuring customer product browsing, persistent MySQL shopping cart, atomic Cash on Delivery checkout, order history, and an admin panel for inventory and orders.",
    features: [
      "Customer registration, login, logout, profile management, and order history.",
      "Home storefront, product catalog, search, category filtering, price sorting, and product detail pages.",
      "Persistent MySQL shopping cart: add, update quantity with stock check, and remove items.",
      "Cash on Delivery (COD) checkout executed inside transaction.atomic() with automatic stock decrement.",
      "Store Admin panel with revenue/low-stock KPIs, product & category CRUD, customer list, and order status updates."
    ],
    stack: ["HTML5", "CSS3", "JavaScript", "Bootstrap 5", "Python", "Django", "MySQL", "Pillow"],
    image: "assets/screenshots/task4_ecommerce_home.webp",
    github: null
  },
  task5: {
    code: "AUSPIFY INTERNSHIP · TASK 5 (COMPLETED)",
    title: "Job Portal Application (CareerHub)",
    subtitle: "Role-Based Portal for Seekers, Employers & Admins",
    description:
      "A role-based recruitment platform connecting Job Seekers, Employers, and Administrators with job approval workflows, PDF/DOC/DOCX resume uploads, authorized downloads, and application tracking.",
    features: [
      "Three distinct roles with strict RBAC: Job Seeker, Employer, and Administrator.",
      "Job Seeker: profile, resume upload, search & filter jobs (location, job type, minimum salary), apply, and track status.",
      "Employer: company profile, post/edit/delete jobs, view applicants, securely download applicant resumes, and update application status.",
      "Administrator: dashboard stats, approve/reject job postings, and view users, employers, and all applications.",
      "Authorized resume download endpoint restricting access to the applicant, owning employer, or admin."
    ],
    stack: ["HTML5", "CSS3", "JavaScript", "Bootstrap 5", "Python", "Django", "MySQL"],
    image: "assets/screenshots/task5_job_portal_home.webp",
    github: null
  },
  attendance: {
    code: "VDART ACADEMY INTERNSHIP PROJECT",
    title: "Attendance Management System",
    subtitle: "Employee, Manager & Admin Dashboards",
    description:
      "Developed during my Full Stack Development Internship at VDart Academy (July 2025 – August 2025), covering attendance tracking, leave requests, approvals, and MySQL CRUD operations.",
    features: [
      "Employee check-in, check-out, and monthly attendance dashboard.",
      "Leave request submission workflow for employees.",
      "Manager approval and rejection interface for leave requests.",
      "Admin interface for managing employees and managers.",
      "Django templates, backend integration, and MySQL CRUD operations."
    ],
    stack: ["HTML5", "CSS3", "JavaScript", "Python", "Django", "MySQL"],
    image: null,
    github: "https://github.com/nxveenkumxr/naveen-attendance-management-system"
  }
};

function iconSvg(id, cls) {
  return `<svg class="ic ${cls || ""}" aria-hidden="true"><use href="#${id}"/></svg>`;
}

document.addEventListener("DOMContentLoaded", function () {
  const docEl = document.documentElement;
  const body = document.body;

  // Footer year
  const yr = document.getElementById("currentYear");
  if (yr) yr.textContent = new Date().getFullYear();

  // Light / Dark Theme Toggle
  const themeBtn = document.getElementById("themeToggle");
  const themeIconUse = document.getElementById("themeIconUse");
  function syncThemeIcon(t) {
    if (themeIconUse) themeIconUse.setAttribute("href", t === "dark" ? "#ic-sun" : "#ic-moon");
  }
  syncThemeIcon(docEl.getAttribute("data-bs-theme") || "light");
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      const next = docEl.getAttribute("data-bs-theme") === "dark" ? "light" : "dark";
      docEl.setAttribute("data-bs-theme", next);
      localStorage.setItem("nk_portfolio_theme", next);
      syncThemeIcon(next);
    });
  }

  // Vanilla Navbar Collapse (replaces Bootstrap JS Collapse)
  const navToggle = document.getElementById("navToggle");
  const navMenu = document.getElementById("primaryNav");
  function closeNav() {
    if (navMenu && navMenu.classList.contains("show")) {
      navMenu.classList.remove("show");
      if (navToggle) navToggle.setAttribute("aria-expanded", "false");
    }
  }
  if (navToggle && navMenu) {
    navToggle.addEventListener("click", function () {
      const open = navMenu.classList.toggle("show");
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    navMenu.addEventListener("click", function (e) {
      if (e.target.closest("a.nav-link")) closeNav();
    });
  }

  // Scroll progress (GPU-only scaleX + rAF + cached maxScroll -> zero forced reflow)
  const progressBar = document.getElementById("scrollProgress");
  const backTop = document.getElementById("backToTopBtn");
  let maxScroll = Math.max(1, docEl.scrollHeight - window.innerHeight);
  let ticking = false;
  let resizeTimer = null;

  function updateScrollUI() {
    const y = window.scrollY || docEl.scrollTop || 0;
    if (progressBar) {
      const ratio = Math.min(1, Math.max(0, y / maxScroll));
      progressBar.style.transform = `scaleX(${ratio.toFixed(4)})`;
    }
    if (backTop) backTop.classList.toggle("show", y > 380);
    ticking = false;
  }

  window.addEventListener("scroll", function () {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(updateScrollUI);
    }
  }, { passive: true });

  window.addEventListener("resize", function () {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(function () {
      maxScroll = Math.max(1, docEl.scrollHeight - window.innerHeight);
      updateScrollUI();
    }, 150);
  }, { passive: true });

  if (backTop) {
    backTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));
  }

  // Reveal animation
  const reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver(
      (entries, obs) => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            entry.target.classList.add("visible");
            obs.unobserve(entry.target);
          }
        }
      },
      { threshold: 0.08 }
    );
    reveals.forEach((el) => observer.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("visible"));
  }

  // Lightweight accessible Modal manager (replaces Bootstrap Modal + Popper)
  let activeModal = null;
  let lastTrigger = null;

  function openModal(el, trigger) {
    if (!el) return;
    lastTrigger = trigger || document.activeElement;
    activeModal = el;
    el.classList.add("show", "nk-open");
    el.setAttribute("aria-hidden", "false");
    body.classList.add("nk-modal-open");
    const closeBtn = el.querySelector("[data-modal-close]");
    if (closeBtn) closeBtn.focus();
  }

  function closeModal(el) {
    if (!el) return;
    el.classList.remove("show", "nk-open");
    el.setAttribute("aria-hidden", "true");
    body.classList.remove("nk-modal-open");
    activeModal = null;
    if (lastTrigger && typeof lastTrigger.focus === "function") lastTrigger.focus();
  }

  // Cached Project Modal nodes
  const projectModal = document.getElementById("projectModal");
  const resumeModal = document.getElementById("resumePreviewModal");
  const resumeFrame = document.getElementById("resumePreviewFrame");
  const mCode = document.getElementById("modalProjectCode");
  const mTitle = document.getElementById("projectModalLabel");
  const mSub = document.getElementById("modalProjectSubtitle");
  const mDesc = document.getElementById("modalProjectDesc");
  const mArchWrap = document.getElementById("modalProjectArchWrap");
  const mArch = document.getElementById("modalProjectArch");
  const mImgWrap = document.getElementById("modalProjectImgWrap");
  const mImg = document.getElementById("modalProjectImg");
  const mFeat = document.getElementById("modalProjectFeatures");
  const mStack = document.getElementById("modalProjectStack");
  const mLinks = document.getElementById("modalProjectLinks");

  // Single delegated click listener for modals & close actions
  document.addEventListener("click", function (e) {
    const closeBtn = e.target.closest("[data-modal-close]");
    if (closeBtn && activeModal) {
      closeModal(activeModal);
      return;
    }
    if (activeModal && e.target === activeModal) {
      closeModal(activeModal);
      return;
    }
    const resumeBtn = e.target.closest("[data-open-resume]");
    if (resumeBtn && resumeModal) {
      if (resumeFrame && !resumeFrame.getAttribute("src")) {
        resumeFrame.setAttribute("src", resumeFrame.getAttribute("data-src"));
      }
      openModal(resumeModal, resumeBtn);
      return;
    }
    const projBtn = e.target.closest("[data-project]");
    if (projBtn && projectModal) {
      const data = PROJECT_DETAILS[projBtn.getAttribute("data-project")];
      if (!data) return;

      mCode.textContent = data.code;
      mTitle.textContent = data.title;
      mSub.textContent = data.subtitle;
      mDesc.textContent = data.description;

      if (data.architecture) {
        mArchWrap.classList.remove("d-none");
        mArch.textContent = data.architecture;
      } else {
        mArchWrap.classList.add("d-none");
      }

      if (data.image) {
        mImgWrap.classList.remove("d-none");
        mImg.src = data.image;
        mImg.alt = data.title;
        mImg.className = data.isLogo
          ? "img-fluid mx-auto d-block p-3 bg-white rounded-3 border"
          : "img-fluid w-100 rounded-3 border";
        mImg.style.maxHeight = data.isLogo ? "130px" : "340px";
        mImg.style.objectFit = data.isLogo ? "contain" : "cover";
      } else {
        mImgWrap.classList.add("d-none");
      }

      mFeat.innerHTML = data.features.map((f) => `<li class="mb-1">${f}</li>`).join("");
      mStack.innerHTML = data.stack.map((s) => `<span class="tech-pill">${s}</span>`).join("");

      let linksHtml = "";
      if (data.github) {
        linksHtml += `<a href="${data.github}" target="_blank" rel="noopener noreferrer" class="btn btn-dark btn-sm">${iconSvg("ic-github", "me-1")}View Source Code</a>`;
      } else {
        linksHtml += `<span class="status-unavailable">${iconSvg("ic-lock")}GitHub link not yet published</span>`;
      }
      if (data.apk) {
        linksHtml += ` <a href="${data.apk}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">${iconSvg("ic-android", "me-1")}Download Android APK (v2.0.0)</a>`;
      }
      mLinks.innerHTML = linksHtml;

      openModal(projectModal, projBtn);
    }
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      if (activeModal) closeModal(activeModal);
      else closeNav();
    }
  });

  // Copy email button
  const copyBtn = document.getElementById("copyEmailBtn");
  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      navigator.clipboard.writeText("naveenkumarsri785@gmail.com").then(() => {
        const prev = copyBtn.innerHTML;
        copyBtn.innerHTML = iconSvg("ic-check", "text-success");
        setTimeout(() => (copyBtn.innerHTML = prev), 2000);
      });
    });
  }

  // Contact form -> validated mailto compose
  const form = document.getElementById("contactForm");
  const statusEl = document.getElementById("contactStatus");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.checkValidity()) {
        form.classList.add("was-validated");
        if (statusEl) {
          statusEl.className = "small text-danger";
          statusEl.textContent = "Please complete all required fields.";
        }
        return;
      }
      const name = document.getElementById("contactName").value.trim();
      const email = document.getElementById("contactEmail").value.trim();
      const subject = document.getElementById("contactSubject").value.trim();
      const msg = document.getElementById("contactMessage").value.trim();
      const bodyText = `Name: ${name}\nEmail: ${email}\n\n${msg}`;
      window.location.href = `mailto:naveenkumarsri785@gmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(bodyText)}`;
      if (statusEl) {
        statusEl.className = "small text-success fw-medium";
        statusEl.textContent = "Opening your email client...";
      }
    });
  }
});
