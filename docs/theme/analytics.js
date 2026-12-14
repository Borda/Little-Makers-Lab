(() => {
  const panel = document.querySelector("[data-analytics]");
  const { analytics: id, goatcounter, root } = panel.dataset;
  // Consent applies only to the destinations shown when the adult accepted.
  const destinations = [id, goatcounter].filter(Boolean).join("|");
  // A downloaded Pages artifact can also be opened locally.
  if (!location.href.startsWith(root)) return;
  const accept = panel.querySelector("[data-accept]");
  const reject = panel.querySelector("[data-reject]");
  const key = "little-makers-lab-analytics";
  const cookiePath = new URL(root).pathname;
  let active = false;

  const settings = document.querySelector("[data-privacy]");
  let timer;

  function choice() {
    try {
      const saved = JSON.parse(localStorage.getItem(key));
      if (saved?.destinations === destinations && typeof saved.allowed === "boolean" &&
          Number.isFinite(saved.expires) && saved.expires > Date.now()) return saved;
    } catch {
      // Blocked or corrupt storage never grants consent.
    }
    return null;
  }

  function showPanel(open) {
    panel.hidden = !open;
    settings.setAttribute("aria-expanded", String(open));
  }

  function sync() {
    const saved = choice();
    showPanel(!saved);
    accept.setAttribute("aria-pressed", String(saved?.allowed === true));
    reject.setAttribute("aria-pressed", String(saved?.allowed === false));
    clearTimeout(timer);
    // Browser timers cannot span a year. Recheck without extending the original deadline.
    if (saved) timer = setTimeout(sync, Math.min(2147483647, saved.expires - Date.now()));
    if (!saved?.allowed) return disable();
    if (active) return;
    active = true;

    const page = new URL(location.href);
    if (id) loadGoogle(page);
    if (goatcounter) {
      count(page.pathname, document.title);
      for (const link of document.querySelectorAll("[data-goatcounter-click]")) {
        const { goatcounterClick, goatcounterTitle } = link.dataset;
        link.addEventListener("click", () => count(goatcounterClick, goatcounterTitle || link.textContent.trim(), true));
      }
    }
  }

  function count(path, title, event = false) {
    if (!active || !choice()?.allowed) return;
    // The standard script also sends location.search. Use the documented pixel
    // endpoint with explicit fields so filters and search terms stay local.
    const url = new URL(goatcounter);
    url.searchParams.set("p", path);
    url.searchParams.set("t", title);
    if (event) url.searchParams.set("e", "1");
    fetch(url, {
      mode: "no-cors",
      credentials: "omit",
      referrerPolicy: "no-referrer",
      cache: "no-store",
      keepalive: true,
    }).catch(() => {
      // Offline readers and content blockers must not interfere with a download.
    });
  }

  function loadGoogle(page) {
    window.dataLayer = window.dataLayer || [];
    function gtag() {
      window.dataLayer.push(arguments);
    }
    gtag("consent", "default", {
      analytics_storage: "denied",
      ad_storage: "denied",
      ad_user_data: "denied",
      ad_personalization: "denied",
    });
    gtag("consent", "update", { analytics_storage: "granted" });
    gtag("set", {
      allow_google_signals: false,
      allow_ad_personalization_signals: false,
      cookie_domain: "none",
      cookie_path: cookiePath,
      cookie_prefix: "lml",
      cookie_expires: 0,
      page_location: page.origin + page.pathname,
      page_referrer: "",
    });
    gtag("js", new Date());
    const tag = document.createElement("script");
    tag.async = true;
    tag.referrerPolicy = "no-referrer";
    tag.src = "https://www.googletagmanager.com/gtm.js?id=" + id;
    document.head.append(tag);
  }

  function disable() {
    if (!active) return;
    active = false;
    if (!id) {
      location.reload();
      return;
    }
    window["ga-disable-" + id] = true;
    // Remove only this project's cookies. Reload to discard the tag's event listeners.
    try {
      for (const cookie of document.cookie.split(";")) {
        const name = cookie.trim().split("=")[0];
        if (name.startsWith("lml_")) document.cookie = name + "=; Max-Age=0; Path=" + cookiePath;
      }
    } finally {
      location.reload();
    }
  }

  function remember(allowed) {
    const date = new Date();
    const expires = date.setUTCFullYear(date.getUTCFullYear() + 1);
    try {
      localStorage.setItem(key, JSON.stringify({ destinations, allowed, expires }));
    } catch {
      // A full store may still allow us to remove a previous grant.
      if (!allowed) {
        try {
          localStorage.removeItem(key);
        } catch {
          // Storage is unavailable. Stop this page even if the decision cannot persist.
        }
      }
      showPanel(false);
      disable();
      return;
    }
    sync();
  }

  accept.onclick = () => remember(true);
  reject.onclick = () => remember(false);
  panel.querySelector("[data-dismiss]").onclick = () => showPanel(false);
  settings.hidden = false;
  settings.onclick = () => {
    showPanel(panel.hidden);
    if (!panel.hidden) panel.focus();
  };
  window.addEventListener("storage", event => {
    if (event.key === key || event.key === null) sync();
  });
  window.addEventListener("pageshow", event => {
    if (event.persisted) sync();
  });
  sync();
})();
