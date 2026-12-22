/**
 * Mini TicketDesk — Frontend Interactions (ES6+ DOM, Events & Fetch API)
 * Week 09: Dark/Light Theme Toggle, Mobile Off-canvas Drawer, and Live REST API Fetch.
 */

function initThemeSwitcher() {
  const btn = document.getElementById("theme-toggle");
  const lbl = document.getElementById("theme-label");
  if (!btn || !lbl) return;

  const syncLabel = () => {
    const isLight = document.documentElement.getAttribute("data-theme") === "light";
    lbl.textContent = isLight ? "Dark Mode" : "Light Mode";
  };

  syncLabel();
  btn.addEventListener("click", () => {
    const isLight = document.documentElement.getAttribute("data-theme") === "light";
    if (isLight) {
      document.documentElement.removeAttribute("data-theme");
      localStorage.setItem("td-theme", "dark");
    } else {
      document.documentElement.setAttribute("data-theme", "light");
      localStorage.setItem("td-theme", "light");
    }
    syncLabel();
  });
}

function initMobileDrawer() {
  const sidebar = document.getElementById("app-sidebar");
  const toggleBtn = document.getElementById("sidebar-toggle");
  const closeBtn = document.getElementById("sidebar-close");
  const backdrop = document.getElementById("sidebar-backdrop");
  if (!sidebar || !toggleBtn || !backdrop) return;

  const setOpen = (open) => {
    sidebar.classList.toggle("is-open", open);
    toggleBtn.setAttribute("aria-expanded", String(open));
    backdrop.hidden = !open;
  };

  toggleBtn.addEventListener("click", () => {
    const isOpen = sidebar.classList.contains("is-open");
    setOpen(!isOpen);
  });

  if (closeBtn) {
    closeBtn.addEventListener("click", () => setOpen(false));
  }
  backdrop.addEventListener("click", () => setOpen(false));
  document.addEventListener("keydown", (ev) => {
    if (ev.key === "Escape") setOpen(false);
  });
}

async function loadNewTicketBadge() {
  const badge = document.getElementById("nav-new-ticket-count");
  if (!badge) return;

  try {
    const resp = await fetch("/api/tickets/?status=new", {
      headers: { Accept: "application/json" },
      credentials: "same-origin",
    });
    if (!resp.ok) return;
    const data = await resp.json();
    const count = typeof data.count === "number" ? data.count : 0;
    badge.textContent = String(count);
    badge.hidden = count <= 0;
  } catch {
    // Ignore transient network errors on optional live badge
  }
}

function initDashboardLiveRefresh() {
  const refreshBtn = document.getElementById("btn-refresh-stats");
  if (!refreshBtn) return;

  const apiUrl = refreshBtn.dataset.apiUrl || "/api/dashboard/stats/";
  const updatedEl = document.getElementById("stats-last-updated");

  refreshBtn.addEventListener("click", async () => {
    const originalText = refreshBtn.textContent;
    refreshBtn.disabled = true;
    refreshBtn.textContent = "Đang tải…";

    try {
      const resp = await fetch(apiUrl, {
        headers: { Accept: "application/json" },
        credentials: "same-origin",
      });
      if (!resp.ok) {
        throw new Error(`HTTP ${resp.status}`);
      }
      const data = await resp.json();
      const s = data.summary || {};
      const mappings = {
        "kpi-total": s.total,
        "kpi-new": s.new_count,
        "kpi-unassigned": s.unassigned_count,
        "kpi-in-progress": s.in_progress_count,
        "kpi-resolved": s.resolved_count,
        "kpi-closed": s.closed_count,
        "kpi-overdue": s.overdue_count,
      };

      Object.entries(mappings).forEach(([id, value]) => {
        const el = document.getElementById(id);
        if (el && value !== undefined) {
          el.textContent = String(value);
        }
      });

      if (updatedEl) {
        const nowStr = new Date().toLocaleTimeString("vi-VN");
        updatedEl.textContent = `· Cập nhật lúc ${nowStr}`;
      }
    } catch {
      if (updatedEl) {
        updatedEl.textContent = "· Không thể làm mới dữ liệu lúc này.";
      }
    } finally {
      refreshBtn.disabled = false;
      refreshBtn.textContent = originalText;
    }
  });
}

document.addEventListener("DOMContentLoaded", () => {
  initThemeSwitcher();
  initMobileDrawer();
  loadNewTicketBadge();
  initDashboardLiveRefresh();

  document.body.addEventListener("htmx:afterSettle", () => {
    loadNewTicketBadge();
  });
});
