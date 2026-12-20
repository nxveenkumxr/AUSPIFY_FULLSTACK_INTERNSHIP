# QA, Accessibility & Performance Verification Report

---

## 1. Tasks 2–6 — Django + MySQL Verification Summary

| Task | Project | `manage.py check` | `makemigrations --check` | Automated Tests (MySQL 8) | `/favicon.ico` & Logo SVG | Live Routes Smoke Test |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Task 2 | Student Management System | 0 issues | No changes | **7/7 PASS** (`12.32s`) | `200 OK` | 9/9 `200 OK` |
| Task 3 | Expense Tracker | 0 issues | No changes | **5/5 PASS** (`10.61s`) | `200 OK` | 10/10 `200 OK` |
| Task 4 | E-Commerce Website | 0 issues | No changes | **4/4 PASS** (`7.59s`) | `200 OK` | 16/16 `200 OK` |
| Task 5 | Job Portal | 0 issues | No changes | **2/2 PASS** (`6.94s`) | `200 OK` | 18/18 `200 OK` |
| Task 6 | Learning Management System | 0 issues | No changes | **1/1 PASS** (`2.90s`) | `200 OK` | 17/17 `200 OK` |

**Total Django + MySQL Automated Tests Passed:** **19 / 19**

---

## 2. Task 1 — Portfolio End-to-End QA Summary

- **Functionality:** Navbar anchor links (8/8), Light/Dark theme toggle (`localStorage`), all 6 project modals, Resume PDF (`84 KB`, valid `%PDF`, modal lazy `iframe`), and contact form validation (`was-validated` + per-field feedback).
- **Responsive Testing (0px horizontal overflow across all 5):** `375×812`, `390×844`, `768×1024`, `1366×768`, `1920×1080`.
- **Cross-Browser Check:** Chrome (`PASS`), Microsoft Edge (`PASS`). Firefox is installed locally (manual check recommended).
- **Accessibility Fixes Applied:**
  - Restored skip-to-main-content link (`.skip-link` + `<main id="main-content">`).
  - Added explicit `3px` `:focus-visible` keyboard focus outlines.
  - Added per-field `.invalid-feedback` messages and `role="status" aria-live="polite"` on contact status.
  - Added `aria-label` on icon-only buttons and removed empty initial `src=""` on `#modalProjectImg`.
- **External Link Audit Note:**
  - `github.com/nxveenkumxr` and `naveen-attendance-management-system`: **HTTP 200**.
  - `linkedin.com/in/naveen-kumar-s-785nks`: automated bot block (`405`/`999`); valid URL format.
  - `github.com/nxveenkumxr/Government_Grievance` & APK release: returned **HTTP 404** publicly because the repo is currently Private on GitHub (set to **Public** before sharing with recruiters).

---

## 3. Task 1 — Web Performance Optimization (Chrome CDP Cold Load, Mobile `412×915`, `4×` CPU Throttle)

**Key Optimizations:**
1. Converted below-the-fold screenshots from PNG (`873.0 KB`) to responsive `400w`/`800w` WebP (`32.5 KB` on mobile — **`96.3%` smaller**) with explicit `width`/`height` and `loading="lazy" decoding="async"`.
2. Removed `bootstrap-icons.min.css` (`85.9 KB` CSS + `~130 KB` `.woff2` `font-display: block`) and replaced icons with a lightweight inline SVG sprite (`0` extra requests).
3. Removed `bootstrap.bundle.min.js` (`80.7 KB` decoded) and replaced navbar collapse + modals with lean accessible vanilla JS.
4. Fixed the non-composited `.scroll-progress` `width` transition → GPU-composited `transform: scaleX(...)` driven by `passive: true` scroll + `requestAnimationFrame` + debounced `resize`.
5. Preloaded trimmed Google Fonts non-blockingly with `display=optional`, inlined critical hero CSS, and minified `styles.min.css` (`7.2 KB`) & `main.min.js` (`15.0 KB`).

**Measured Cold-Load Mobile Results (Chrome CDP, Cache Disabled):**

| Metric | Before Optimization | After Optimization |
| :--- | :---: | :---: |
| Initial Requests on Paint | `11` | **`4`** |
| Initial Transfer Weight | `~953 KB` | **`47 KB` (`-95.1%`)** |
| Third-Party JS Loaded | `80.7 KB` decoded | **`0 KB`** |
| Icon Font Loaded | `~130 KB` `.woff2` | **`0 KB`** |
| TBT (`4×` CPU Throttle) | Reported `880 ms` | **`10 ms`** |
| Non-Composited `width` Animations | `1` | **`0`** |
| CLS | `0` | **`0`** |
| LCP = FCP (`4×` CPU Throttle) | Reported `3.6 s`–`8.1 s` | **`808 ms`** |
| Console Errors / Failed Requests | — | **`0` / `0`** |

*(Note: Lighthouse CLI / Node `npx` is not installed in this environment, so no fabricated Lighthouse scores are listed. Re-run Chrome DevTools → Lighthouse Mobile in an Incognito window to record the official score.)*
