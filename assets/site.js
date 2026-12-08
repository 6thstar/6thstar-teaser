/* 6thSTAR site v4.0 (2026-12-07): one page in the Whole Story's order. A fresh script: v3.39's frames, Next links and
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

/* ── The opening: the spot plays in place with the sound off while it is on screen; "Sound on" turns the sound on.
      Nothing moves for a visitor who asks for less motion: the spot waits for a click. ── */
document.querySelectorAll(".spot").forEach(box => {
  const v = box.querySelector("video"), b = box.querySelector(".sound");
  if (still.matches) { v.controls = true; b.hidden = true; return; }
  v.preload = "auto";
  new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) v.play().catch(() => {}); else v.pause(); }), { threshold: .35 }).observe(v);
  b.addEventListener("click", () => {
    v.muted = !v.muted; b.setAttribute("aria-pressed", v.muted ? "false" : "true"); b.textContent = v.muted ? "Sound on" : "Sound off";
    if (!v.muted) { v.currentTime = 0; v.controls = true; v.play().catch(() => {}); }
  });
});

/* ── Films that play only when clicked (How to install): the cover, then the player; Restart brings the cover back ── */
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

/* ── "Watch the film": the Whole Story, full screen; Close (or Esc) stops it ── */
const dlg = document.querySelector(".filmdlg");
document.querySelectorAll("[data-dialog-film]").forEach(b => b.addEventListener("click", () => {
  if (!dlg) { location.href = b.dataset.src; return; }
  document.querySelectorAll("video").forEach(x => x.pause());
  const box = dlg.querySelector(".dlgin");
  box.querySelectorAll("video").forEach(x => x.remove());
  const v = makeVideo(b.dataset.src, b.dataset.poster, b.dataset.vtt);
  box.appendChild(v);
  dlg.showModal(); v.play().catch(() => {});
}));
if (dlg) {
  const close = () => { dlg.querySelectorAll("video").forEach(x => { x.pause(); x.remove(); }); if (dlg.open) dlg.close(); };
  dlg.querySelector(".dlgx").addEventListener("click", close);
  dlg.addEventListener("close", close);
  dlg.addEventListener("click", e => { if (e.target === dlg) close(); });
}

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
  hit.addEventListener("click", e => { e.preventDefault(); if (Date.now() - opened < 500) return set(true); set(!shot.classList.contains("open")); });
});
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
