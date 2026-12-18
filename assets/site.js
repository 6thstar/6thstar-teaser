/* 6thSTAR site v4.2 (2026-12-08): the spot waits for a click; pictures enlarge. v4.0 (2026-12-07): one page in the Whole Story's order. A fresh script: v3.39's frames, Next links and
   fitting code are gone; kept are the request switch, the films, MARLOW's star, the request form. */

/* ── The one action. A single switch: set LISTING_APPROVED to true and fill LISTING_URL
      once Shopify approves the listing. Until then every "Request more information" button opens /beta/. ── */
const SITE = {
  LISTING_APPROVED: false,
  LISTING_URL: "",              /* the Shopify App Store listing, once approved */
  BETA_URL: "/beta/",
  SUPPORT: "trosen@rosengroup.us",
  BETA_ENDPOINT: "https://sixthstar-app-y2dab.ondigitalocean.app/beta-request",   /* the 6thSTAR app keeps and emails each request */
};
const INSTALL_HREF = (SITE.LISTING_APPROVED && SITE.LISTING_URL) ? SITE.LISTING_URL : SITE.BETA_URL;
document.querySelectorAll("[data-install]").forEach(a => { a.href = INSTALL_HREF; });

const still = matchMedia("(prefers-reduced-motion:reduce)");
const makeVideo = (src, poster, vtt) => {
  const v = document.createElement("video");
  v.src = src; v.controls = true; v.playsInline = true; v.preload = "auto";
  if (poster) v.poster = poster;
  if (vtt) { const t = document.createElement("track"); t.kind = "captions"; t.srclang = "en"; t.label = "English"; t.src = vtt; v.appendChild(t); }
  return v;
};

/* ── Films that play only when clicked (v4.2, Tracy: the spot too): the cover, then the player with its own controls
      (play, pause, sound, full screen show when the pointer is over it); Restart brings the cover back ── */
document.querySelectorAll(".film[data-src]").forEach(box => {
  const start = () => {
    if (box.dataset.started) return;
    box.dataset.started = "1";
    const v = makeVideo(box.dataset.src, box.dataset.poster, box.dataset.vtt);
    const cover = [...box.childNodes];
    const r = document.createElement("button");
    r.type = "button"; r.className = "restart"; r.textContent = "↺ Restart";
    r.addEventListener("click", e => { e.stopPropagation(); v.pause(); v.removeAttribute("src"); v.load(); box.replaceChildren(...cover); delete box.dataset.started; });
    box.replaceChildren(v, r);
    v.play().catch(() => {});
  };
  box.addEventListener("click", start);
  box.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); start(); } });
});

/* ── MARLOW's star: pointing at it (or tapping it) opens the 6thSTAR phrase, as on a store ── */
document.querySelectorAll(".roll").forEach(shot => {
  const hit = shot.querySelector(".star-hit");
  let opened = 0;   /* a tap focuses and clicks at once: the click must not shut what the focus just opened */
  const set = on => { if (on && !shot.classList.contains("open")) opened = Date.now();
    shot.classList.toggle("open", on); hit.setAttribute("aria-expanded", on ? "true" : "false"); fitLines(); };
  hit.addEventListener("mouseenter", () => set(true));
  shot.addEventListener("mouseleave", () => set(false));
  hit.addEventListener("focus", () => set(true));
  hit.addEventListener("blur", () => set(false));
  hit.addEventListener("click", e => { e.preventDefault(); e.stopPropagation(); if (Date.now() - opened < 500) return set(true); set(!shot.classList.contains("open")); });
});
/* ── v4.2 (Tracy: "must be able to enlarge product card"): every picture opens larger on a click, or with its ⤢ button;
      ✕ Close, Esc or a click outside shuts it ── */
const pd = document.querySelector(".picdlg");
if (pd) {
  const big = pd.querySelector("img"), draw = pd.querySelector(".bigdraw");
  const open = img => { draw.replaceChildren(); draw.className = "bigdraw"; draw.hidden = true; big.hidden = false; big.src = img.currentSrc || img.src; big.alt = img.alt; pd.showModal(); };
  /* v4.3 (Tracy: "the diagrams should get big when you click on them like the screen shots") */
  const openDraw = box => { big.hidden = true; big.removeAttribute("src"); draw.className = "bigdraw " + (box.classList.contains("chan-wide") ? "one" : "two");
    draw.replaceChildren(...[...box.querySelectorAll("svg")].map(x => x.cloneNode(true))); draw.hidden = false; pd.showModal(); };
  document.querySelectorAll(".zoomable").forEach(box => {
    const z = document.createElement("button");
    z.type = "button"; z.className = "zoom"; z.textContent = "⤢ Enlarge"; z.setAttribute("aria-label", "Enlarge the diagram"); z.tabIndex = -1;
    box.appendChild(z);
    box.addEventListener("click", () => openDraw(box));
    box.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openDraw(box); } });
  });
  document.querySelectorAll("figure.shot").forEach(fig => {
    const img = fig.querySelector("img");
    const z = document.createElement("button");
    z.type = "button"; z.className = "zoom"; z.textContent = "⤢ Enlarge"; z.setAttribute("aria-label", "Enlarge the picture");
    z.addEventListener("click", e => { e.stopPropagation(); open(img); });
    fig.appendChild(z);
    img.addEventListener("click", () => open(img)); img.style.cursor = "zoom-in";
  });
  const shut = () => { if (pd.open) pd.close(); };
  pd.querySelector(".dlgx").addEventListener("click", shut);
  pd.addEventListener("click", e => { if (e.target === pd || e.target === pd.querySelector(".dlgin") || e.target === draw) shut(); });
}
/* For screenshots: ?open=1 shows MARLOW's phrase already open */
if (new URLSearchParams(location.search).get("open") === "1") document.querySelectorAll(".roll").forEach(s => s.classList.add("open"));

/* ── Words that fly in, one after another, when their section scrolls into view (as in the films) ── */
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in-view"); io.unobserve(e.target); } }), { threshold: .4 });
document.querySelectorAll(".reveal").forEach(el => io.observe(el));

/* ── The phrase over the small MARLOW picture stays on one line, as large as fits (up to 14 px) ── */
const fitOne = (el, room, max) => { let size = max; el.style.fontSize = size + "px";
  while (el.offsetWidth > room && size > 7) { size -= 0.5; el.style.fontSize = size + "px"; } };
const fitLines = () => {
  document.querySelectorAll(".mini .line-pop").forEach(el => { const f = el.parentElement; if (f.offsetWidth) fitOne(el, f.clientWidth * 0.94, 14); });
  /* MARLOW's opened phrase: on one line, inside the page's right column, like the store's own panel */
  if (matchMedia("(min-width:701px)").matches) document.querySelectorAll(".roll .pop").forEach(el => { const f = el.parentElement; if (f.offsetWidth) fitOne(el, f.clientWidth * 0.58, 17); });
  else document.querySelectorAll(".roll .pop").forEach(el => { el.style.fontSize = ""; });
};
addEventListener("load", fitLines); addEventListener("resize", fitLines);

/* ── Request more information: posted to the 6thSTAR app, which keeps it and emails it.
      Plain text JSON, so the browser sends it straight away; no cookie. ── */
const form = document.querySelector("form.beta");
if (form) {
  const errBox = form.querySelector(".formerr"), btn = form.querySelector("button[type=submit]");
  const fail = msg => { errBox.textContent = msg; errBox.hidden = false; btn.disabled = false; btn.textContent = "Send request"; };
  form.addEventListener("submit", async e => {
    e.preventDefault();
    if (!form.reportValidity()) return;
    errBox.hidden = true; btn.disabled = true; btn.textContent = "Sending…";
    const body = JSON.stringify(Object.fromEntries(new FormData(form)));
    try {
      const r = await fetch(SITE.BETA_ENDPOINT, { method: "POST", headers: { "Content-Type": "text/plain" }, body });
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.ok) return fail(j.error || ("We couldn't send your request just now. Please write to " + SITE.SUPPORT + "."));
      form.hidden = true;
      document.querySelector(".thanks").classList.add("show");
    } catch (x) {
      fail("We couldn't send your request just now. Please write to " + SITE.SUPPORT + ".");
    }
  });
}

// v4.35: the film player and the phone menu, on every page
(() => {
  const dlg = document.querySelector(".filmdlg");
  if (dlg) {
    const v = dlg.querySelector("video");
    document.querySelectorAll("[data-film]").forEach(b => b.addEventListener("click", () => {
      v.replaceChildren(); v.src = b.dataset.film;
      const t = document.createElement("track"); t.kind = "captions"; t.srclang = "en"; t.label = "English"; t.src = b.dataset.vtt; v.appendChild(t);
      dlg.showModal(); v.play();
    }));
    const shut = () => { v.pause(); v.removeAttribute("src"); v.load(); dlg.close(); };
    dlg.querySelector(".dlgx").addEventListener("click", shut);
    dlg.addEventListener("click", e => { if (e.target === dlg || e.target === dlg.querySelector(".dlgin")) shut(); });
    dlg.addEventListener("cancel", e => { e.preventDefault(); shut(); });
  }
  const m = document.querySelector(".side .menu");
  if (m) m.addEventListener("click", () => {
    const open = m.getAttribute("aria-expanded") !== "true";
    m.setAttribute("aria-expanded", open); document.querySelector(".side").classList.toggle("open", open);
  });
})();
