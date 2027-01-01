#!/usr/bin/env python3
"""6thSTAR site v4.0 (Tracy 2026-12-07: "all the content that is currently in the website but flow (including a couple of videos) like the whole story"; storyboard v1.2, the films' words in seven places): Home is one page that scrolls in the Whole Story's order.
Before: 6thSTAR site v2.0 (Home: 6thSTAR_Website_Script_v2_0; /setup, /beta, /terms, /privacy as CC_MD_Website_And_Setup_Wizards_v1_2). Writes every page from one header and footer.
Run from the repo root: python3 site_src/build.py"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
CONTACT = "trosen@rosengroup.us"         # Script v2.0: the contact email, for now (everywhere, the setup guides too: Tracy 2026-11-27)
VERSION = "v4.39"   # shown in the footer on every page (Tracy 2026-11-27); bump with every release
# Terms and Privacy (CC_MD_App_Store_Submission_Prep_v1_0 §6; Earl 2026-11-30: "publish the Terms and the Privacy Policy now, as they
# are; counsel finalizes later"). The version whose texts are at site_src/legal/terms_v{LEGAL}.html and privacy_v{LEGAL}.html: /terms
# and /privacy carry them, the footer links them, the sitemap lists them, search may index them. None = placeholders, unlinked.
LEGAL = "1.8"

# ── v4.35 (Tracy 2026-12-18): "the website needs to be discrete pages. use frames with each of the pages in a vertical left nav
#    column and the full right side of the screen for the page/card. similar to a shopify layout but in our style"
NAV = [("", "Home", ""),
       ("problem/", "The problem", "The story"), ("moment/", "The moment", ""), ("what-it-does/", "What 6thSTAR does", ""),
       ("live-products/", "Live products", "Inside the app"), ("live-connectors/", "Live connectors", ""), ("live-channels/", "Live channels", ""),
       ("install/", "Install", ""), ("settings/", "Settings", ""), ("live-results/", "Live results", ""),
       ("price/", "Price", "More"), ("questions/", "Questions / About", "")]

def side(active):
    items = []
    for href, label, group in NAV:
        if group:
            items.append(f'<p class="grp">{group}</p>')
        cur = ' aria-current="page"' if href == active else ""
        items.append(f'<a href="/{href}"{cur}>{label}</a>')
    return (f'<div class="frame"><aside class="side"><div class="sidein">'
            f'<a class="brand" href="/" aria-label="6thSTAR home"><img src="/assets/6thstar-mark.png" alt="6thSTAR™" width="64" height="64"></a>'
            f'<button class="menu" type="button" aria-expanded="false" aria-controls="sidenav">☰ Menu</button>'
            f'<nav id="sidenav">{"".join(items)}<a class="btn side-cta" href="/beta/"{" aria-current=page" if active == "beta/" else ""}>Request more information</a></nav>'
            f'</div></aside>')

DIALOGS = """<dialog class="filmdlg" aria-label="Film"><div class="dlgin"><button class="dlgx" type="button" aria-label="Close">✕ Close</button><video controls playsinline preload="none"></video></div></dialog>
<dialog class="picdlg" aria-label="Picture"><div class="dlgin"><button class="dlgx" type="button" aria-label="Close">✕ Close</button><img alt=""><div class="bigdraw" hidden></div></div></dialog>"""

def head(title, desc, active=""):
    SIDE = side(active)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="6thSTAR">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://6thstar.us/assets/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Reduce returns, protect margins and build trust. 6thSTAR, the returns reduction add-on for Shopify stores: the 6thSTAR phrase on a product page">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://6thstar.us/assets/og-image.jpg">
<link rel="icon" href="/assets/6thstar-mark-96.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/roboto-300-500.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={VERSION[1:]}">
<meta name="google-site-verification" content="D9GquQ11rFGQktpg3dtqlGPHX8FBlA_T-DEaAJaiIs8">
</head>
<body>
{SIDE}
<main class="pane">
"""

FOOT = f"""<footer class="foot"><div class="in">
  <img src="/assets/6thstar-mark.png" alt="6thSTAR™" width="72" height="72">
  <nav>{'<a href="/terms/">Terms</a> <a href="/privacy/">Privacy</a> ' if LEGAL else ''}<a href="mailto:{CONTACT}">{CONTACT}</a></nav>
  <span class="copy">&copy; 2026 Rosen Group, LLC</span>
  <span class="ver">Version {VERSION[1:]}</span>
</div></footer>
</main></div>
{DIALOGS}
<script src="/assets/site.js?v={VERSION[1:]}"></script>
</body>
</html>
"""

def install(cls="btn lg"):
    return f'<a class="{cls}" data-install href="/beta/">Request more information</a>'

LINE = "Great trainer… runs a little narrow across the foot…"

# ── Home v4.0: the Whole Story's order. Words as on v3.39, except the seven places where storyboard v1.2 takes the films' words. ──
SOURCES_SVG = """<svg class="draw" viewBox="0 0 320 200" width="320" height="200" role="img" aria-label="Four sources, your product page, product photos, reviews and returns, feeding one point">
  <g font-family="Roboto, sans-serif" font-size="15" fill="#333">
    <rect x="8" y="6" width="118" height="38" rx="10" fill="#fff" stroke="#cfcfcf"/><text x="67" y="30" text-anchor="middle">Product page</text>
    <rect x="8" y="56" width="118" height="38" rx="10" fill="#fff" stroke="#cfcfcf"/><text x="67" y="80" text-anchor="middle">Product photos</text>
    <rect x="8" y="106" width="118" height="38" rx="10" fill="#fff" stroke="#cfcfcf"/><text x="67" y="130" text-anchor="middle">Reviews</text>
    <rect x="8" y="156" width="118" height="38" rx="10" fill="#fff" stroke="#cfcfcf"/><text x="67" y="180" text-anchor="middle">Returns</text>
  </g>
  <g fill="none" stroke="#bdbdbd" stroke-width="1.5">
    <path d="M126 25 C 200 25, 210 100, 262 100"/><path d="M126 75 C 190 75, 215 100, 262 100"/><path d="M126 125 C 190 125, 215 100, 262 100"/><path d="M126 175 C 200 175, 210 100, 262 100"/>
  </g>
  <circle cx="274" cy="100" r="13" fill="#ff9900"/>
</svg>"""

POINT_SVG = """<svg class="draw" viewBox="0 0 320 200" width="320" height="200" role="img" aria-label="The one point: runs a little narrow across the foot">
  <circle cx="40" cy="100" r="13" fill="#ff9900"/>
  <path d="M53 100 L 70 100" stroke="#bdbdbd" stroke-width="1.5"/>
  <rect x="70" y="80" width="244" height="40" rx="12" fill="#fff8ec" stroke="#d9c39b"/>
  <g font-family="Roboto, sans-serif" fill="#111"><text x="82" y="105" font-size="12.5">Runs a little narrow across the foot</text></g>
</svg>"""

# v4.0: the channels as the Channels screen lists them (storyboard v1.2, item 4): no ChatGPT, Copilot or open web
_CH = ["Product page", "Description", "Every AI shopper", "Google & YouTube", "Facebook & Instagram Shop", "TikTok Shop", "Instagram", "Gorgias"]
_SOON = {"Instagram"}   # v4.1: waits on Meta's approval of the app (mvp/channels.py _ig_state → coming_soon)
def _channels_svg():
    rows = [34, 112, 190, 268]
    lines, boxes = [], []
    for i, name in enumerate(_CH):
        left = i % 2 == 0; y = rows[i // 2]
        x = 8 if left else 452; w = 200
        lines.append(f'<path d="M{240 if left else 400} 168 L {x + w if left else x} {y + 22}"/>')
        soon = name in _SOON   # v4.1 (CC_MD_Website_Corrections_v4_1 item 2): not switchable today → dashed, grey, "coming soon"
        label = (name + " · coming soon") if soon else name
        dash = ' stroke-dasharray="4 4"' if soon else ""
        grey = ' fill="#8a8a8a" font-size="13.5"' if soon else ""
        boxes.append(f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="22" fill="#fff" stroke="#cfcfcf"{dash}/><text x="{x + w / 2}" y="{y + 28}"{grey}>{label.replace("&", "&amp;")}</text>')
    return f"""<svg class="draw channels" viewBox="0 20 660 300" width="660" height="300" role="img" aria-label="The product record in the centre, with lines out to {', '.join(c + (' (coming soon)' if c in _SOON else '') for c in _CH).replace('&', 'and')}">
  <g stroke="#bdbdbd" stroke-width="1.5" fill="none">{''.join(lines)}</g>
  <g font-family="Roboto, sans-serif" font-size="15" fill="#333" text-anchor="middle">{''.join(boxes)}
    <rect x="240" y="126" width="180" height="84" rx="14" fill="#fff8ec" stroke="#d9c39b"/>
    <text x="330" y="163" font-size="18" font-weight="500" fill="#111">Product record</text><text x="330" y="188" font-size="14" fill="#222">with the 6thSTAR phrase</text>
  </g>
</svg>"""
CHANNELS_SVG = _channels_svg()

def tile(b, line):
    return f'<div class="tile"><h3>{b}</h3><p>{line}</p></div>'

def qa(q, a):
    return f'<details><summary>{q}</summary><p>{a}</p></details>'

QS = [
    qa("What appears on my page?", "A small 6thSTAR, right under your review stars. A shopper points at it (or taps it on a phone) and the 6thSTAR phrase opens. Nothing else on your page changes."),
    qa("Which themes work?", 'Themes with app blocks, such as Shopify\'s own Horizon: you place the 6thSTAR phrase under your review stars in the theme editor, and 6thSTAR\'s setup guide shows each click. On a theme without app blocks there\'s nothing to place; your star still shows.'),
    qa("What data does it read?", 'Your products, photos and descriptions; your orders and returns, with return reasons and the notes buyers write; your return policy; your reviews; and your public website, to write your brief. It doesn\'t ask Shopify for a buyer\'s name, email, phone number or address.'),
    qa("How long until my 6thSTAR phrases are ready?", "Writing your 6thSTAR phrases depends on how many products you have. You can read every 6thSTAR phrase before you turn 6thSTAR on."),   # v4.1: CC_MD_Website_Corrections_v4_1 item 1 (after Turn on, phrases update by themselves)   # v4.0: "Installing takes about 20 minutes" out (never measured; storyboard v1.2 item 7)
    qa("Will it cost me sales?", "You stay in control. You can read every 6thSTAR phrase before you turn it on. Each phrase first confirms the shopper's choice, then adds the one thing worth knowing."),
    qa("What happens if I uninstall?", "Uninstall from 6thSTAR's Settings and it clears everything it added: the 6thSTAR phrase, the description sentences, the AI shoppers field and its records. If you uninstall from Shopify's own screen instead, the description sentences stay until you remove them."),
    qa("Who do I contact?", f'<a href="mailto:{CONTACT}">{CONTACT}</a>'),
]

FLY = lambda words, cls="": "".join(f'<span class="fly{cls}" style="--i:{i}">{w}</span>' for i, w in enumerate(words))

# ── home: v4.33 (Tracy 2026-12-18: "combine the elements of the short video and the actual shopify app/install to tell the 6thstar story
#    to someone who has no idea what 6thstar is"; storyboard CLAUDE_Site_v4_33_Storyboard_v1_0 approved: "Yes, build it").
#    One scrolling page in the 53 s film's order; each idea shown on the real 6thSTAR screen in the Shopify admin (walk-40, release 40.28).
FILM = lambda src, label, secs: (f'<button class="btn ghost" type="button" data-film="/assets/{src}.mp4" data-vtt="/assets/{src}.vtt" '
                                 f'aria-label="Play {label}">▶ {label} <span class="secs">{secs}</span></button>')
WATCH = FILM("whole-story-v4-18", "Watch the 6thSTAR film", "53 s")
HOWTO = FILM("app-store-film-v3-4", "How it works in a Shopify store", "3:02")   # v4.36: the film Shopify has (submitted 2026-12-29); Judge.me Pending

def shot(src, alt, w=1456, h=829):
    return f'<figure class="shot card"><img src="/assets/{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy"></figure>'

P = lambda t: f'<p class="sub">{t}</p>'
pg = lambda path, kicker, h, body, pic, acts="": (path, kicker, h, body, pic, acts)

STORY = [  # (path, kicker, h, body, pic, acts)
    pg("problem/", "The problem", "Most returns start with a surprise.",
        P("The shoe runs narrow. The fabric feels thinner. The color isn't what the photo showed. The shopper only finds out after delivery, and sends it back."),
        f'<div class="words4 reveal" aria-label="Fit. Feel. Color. Quality.">{FLY(["Fit.", "Feel.", "Color.", "Quality."])}</div>'),
    pg("moment/", "The moment", "Every shopper decides in seconds.",
        P("The photo. The stars. The price. One moment shapes what they expect, and nothing on the page says what past buyers found out."),
        shot("story-moment-v4-33.jpg", "A product page: the photo, the review stars and the price")),
    pg("what-it-does/", "What 6thSTAR does", "6thSTAR sets the right expectation before your customer buys.",
        P("The 6thSTAR sits beside your review stars. Point at it and its phrase opens: “Lovely boot… the footbed is a little firm underfoot…”. Move away and it closes.")
        + P("One true phrase: it confirms the shopper's choice, then adds the one thing worth knowing."),
        shot("admin-product-page-v4-32.jpg", "A product page with the 6thSTAR beside the review stars and its phrase open")),
    pg("live-products/", "How it knows · Live products", "It reveals what shoppers would only learn after delivery.",
        P("6thSTAR reads your returns, reviews, product copy and photos. For this boot, five returns named the footbed as firm underfoot, so that is what its phrase says.")
        + P("You read every 6thSTAR phrase before you turn 6thSTAR on."),
        shot("admin-products-v4-32.jpg", "6thSTAR Live products in the Shopify admin: what 6thSTAR found for the boot, and its phrase")),
    pg("live-connectors/", "What it reads · Live connectors", "Checked against your returns, reviews and over 100 signals.",
        P("Shopify brings in your products, orders and returns. Your review app adds what buyers said, where 6thSTAR can read it. 6thSTAR only reads them. It never writes to them."),
        shot("admin-connectors-v4-36.jpg", "6thSTAR Live connectors: Shopify connected, review apps pending")),
    pg("live-channels/", "Where it goes · Live channels", "Shared with every channel you choose.",
        P("Your product pages first. Then AI shoppers, Google &amp; YouTube, Facebook &amp; Instagram Shop, TikTok Shop and more, each only when you say so. You preview first."),
        shot("admin-channels-v4-32.jpg", "6thSTAR Live channels: product pages on, and the other channels you can activate")),
    pg("install/", "Setup · Install", "Five steps, inside your Shopify admin.",
        P("Confirm your creative brief and preview 3 free 6thSTAR phrases. Approve the plan on Shopify's own screen. Choose your channels, read your phrases, then turn on the 6thSTAR."),
        shot("admin-install-v4-32.jpg", "6thSTAR Install in the Shopify admin: five of five steps, all live"), acts=HOWTO),
    pg("settings/", "You stay in control · Settings", "Your store, your rules.",
        P("Choose when 6thSTAR speaks, whether new phrases go out by themselves, and which products carry 6thSTAR. Hide 6thSTAR on any product, at any time."),
        shot("admin-settings-v4-32.jpg", "6thSTAR Settings: when 6thSTAR speaks, automate push and which products carry 6thSTAR")),
    pg("live-results/", "The result · Live results", "Fewer surprises. Less disappointment. Fewer returns. More trust.",
        P("Live results compares your return rate since 6thSTAR went live with the same dates last year, for the same products. Look at the whole store, a product type, or one product.")
        + '<p class="body note">Example figures, on the real Live results card.</p>',   # v4.34: Tracy 2026-12-18 "show simulated results with multiple gauges"
        shot("results-example-v4-34.jpg", "6thSTAR Live results, example figures: return rate now against the same dates last year for boots, shoes, denim and one boot", 1612, 1176)),
]


LABEL = {href: label for href, label, g in NAV}
ORDER = [href for href, label, g in NAV]

def pn(path):
    """Back and Next at the foot of each page, in the nav's order (Next filled: Tracy)."""
    i = ORDER.index(path)
    back = f'<a class="btn ghost" href="/{ORDER[i-1]}">← {LABEL[ORDER[i-1]]}</a>' if i > 0 else "<span></span>"
    nxt = (f'<a class="btn" href="/{ORDER[i+1]}">Next: {LABEL[ORDER[i+1]]} →</a>' if i + 1 < len(ORDER)
           else '<a class="btn" href="/beta/">Request more information →</a>')
    return f'<nav class="pn" aria-label="Pages">{back}{nxt}</nav>'

def story_page(path, kicker, h, body, pic, acts):
    return head(f"6thSTAR — {LABEL[path]}", _re0.sub(r"<[^>]+>", "", h), path) + f"""
<section class="card page"><div class="pgrow">
  <div class="txt"><p class="kick">{kicker}</p><h1>{h}</h1>{body}{f'<div class="acts">{acts}</div>' if acts else ""}</div>
  <div class="pic">{pic}</div>
</div>{pn(path)}</section>
""" + FOOT

import re as _re0
STORY_PAGES = {path + "index.html": story_page(*spec) for spec in STORY for path in [spec[0]]}

HOME = head("6thSTAR — Reduce returns, protect margins and build trust. The returns reduction add-on for Shopify stores",
            "6thSTAR adds one true phrase beside your review stars, so shoppers know what to expect when they buy.", "") + f"""
<section class="card page hero"><div class="herobody">
  <img class="heromark" src="/assets/6thstar-mark.png" alt="6thSTAR™" width="220" height="220">
  <h1>Reduce returns, protect margins and build trust.</h1>
  <p class="for">6thSTAR, the returns reduction add-on for Shopify stores</p>
  <div class="acts">{WATCH}{install()}</div>
</div>{pn("")}</section>
<script>
(() => {{   // v4.35: the one-page addresses go to their own pages
  const go = {{"#surprise":"/problem/","#moment":"/moment/","#shoppers":"/what-it-does/","#products":"/live-products/","#connectors":"/live-connectors/",
    "#channels":"/live-channels/","#install":"/install/","#settings":"/settings/","#results":"/live-results/","#price":"/price/","#questions":"/questions/","#about":"/questions/"}}[location.hash];
  if (go) location.replace(go);
}})();
</script>
""" + FOOT

PRICE = head("6thSTAR — Price", "30¢ per live product a month. $45 minimum. No contract.", "price/") + f"""
<section class="card page hero"><div class="herobody">
  <img class="heromark sm" src="/assets/6thstar-mark.png" alt="6thSTAR™" width="120" height="120">
  <p class="kick">Price</p>
  <h1>30¢ per live product a month. $45 minimum.</h1>
  <p class="for">Preview 3 free 6thSTAR phrases before you pay. Then you approve the plan on Shopify's own screen. No contract: cancel anytime.</p>
  <div class="acts">{install()}{WATCH}</div>
</div>{pn("price/")}</section>
""" + FOOT

# ── /questions (v4.18, Tracy 2026-12-12: "its own page accessible via persistent top nav") ──
QUESTIONS = head("6thSTAR — Questions and About", "Short answers to what Shopify retailers ask first about 6thSTAR, and why it was built.", "questions/") + f"""
<section class="sec qpage" id="questions"><div class="in qa2">
  <div class="faq2">
    <h2>Questions</h2>
    <p class="sub">Short answers to what retailers ask first.</p>
    {"".join(QS)}
  </div>
  <div class="about" id="about">
    <h2>About 6thSTAR</h2>
    <p class="about-text">I've spent nearly fifty years in retail, and the costliest returns I've seen weren't defects. They were surprises. Every shopper buys an expectation first, formed in seconds from a photo, the stars and a price. Then the product arrives, and that expectation meets lived reality. When the two match, the shopper keeps it and trusts the store. When they don't, the box comes back, even when nothing is wrong. I built 6thSTAR to close that gap before the sale. I'm confident it will work because disappointment is always measured against expectation. Get the expectation right, and trust follows.</p>
    <p class="about-sig">Tracy Rosen, founder</p>
    <p class="about-date">November, 2026</p>
  </div>
</div></section>
""" + FOOT

# ── /beta ──
BETA = head("6thSTAR — Request more information", "Request more information about 6thSTAR for your Shopify store.", "beta/") + f"""
<div class="page">
  <h1>Request more information.</h1>
  <p class="lead">6thSTAR is in beta. Tell us about your store, and we'll write to you.</p>
  <form class="beta" novalidate>
    <label>Name<input name="name" autocomplete="name" required></label>
    <label>Email<input name="email" type="email" autocomplete="email" required></label>
    <label>Store URL<input name="store" type="text" inputmode="url" placeholder="yourstore.com or yourstore.myshopify.com" required></label>
    <label>Roughly how many orders a month?
      <select name="orders" required>
        <option value="">Choose one</option>
        <option>Under 100</option><option>100 to 500</option><option>500 to 2,000</option>
        <option>2,000 to 10,000</option><option>Over 10,000</option>
      </select></label>
    <label>How long has the store been selling?
      <select name="selling" required>
        <option value="">Choose one</option>
        <option>Under a year</option><option>1 to 3 years</option><option>Over 3 years</option>
      </select></label>
    <label class="trap" aria-hidden="true">Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label>
    <div><button class="btn lg" type="submit">Send request</button></div>
    <p class="formerr" role="alert" hidden></p>
  </form>
  <div class="thanks" role="status">
    <h2 style="font-size:32px">Thank you. We'll write to you within two business days.</h2>
    <p class="lead">Questions in the meantime: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
  </div>
</div>
""" + FOOT

# ── /setup: the two wizards (words as written, MD v1.2 Part 1); screenshots to come ──
def wizard(id_, title, steps, help_):
    """Tracy 2026-11-27: all tiles on one page, in order; pointing at a tile (tapping, on a phone) shows its detail, only while there."""
    tiles, n = [], 0
    for (say, img, alt, ph, label) in steps:
        if not label:
            n += 1
        num = escape(label) if label else str(n)
        tiles.append(f"""    <li class="tile-step" tabindex="0" aria-label="{escape(label) if label else f'Step {n}'}">
      <span class="tnum">{num}</span>
      <img src="{img}" alt="{escape(alt)}" loading="lazy">
      <div class="tsay" hidden>{say}</div>
    </li>""")
    h = "\n".join(f"    <p>{p}</p>" for p in help_)
    return f"""
  <section class="gtiles" id="{id_}">
    <h2>{title}</h2>
    <ol class="tgrid">
{chr(10).join(tiles)}
    </ol>
    <div class="wiz-help">
{h}
    </div>
  </section>"""

G = "/assets/guides/"
W1 = [
    ("In Shopify, click <b>Online Store</b>.", G + "line-1.png", "Shopify admin, left panel, Online Store outlined", "", ""),
    ("On your live theme, click <b>Edit theme</b>.", G + "line-2.png", "The live theme card, Edit theme outlined", "", ""),
    ("At the top, open the page menu and choose <b>Products › Default product</b>.", G + "line-3.png", "The theme editor's page menu, Products, Default product outlined", "", ""),
    ("In the left panel, find <b>Review stars</b>.", G + "line-4.png", "The theme editor's left panel, Review stars outlined", "", ""),
    ("Point just below <b>Review stars</b>. Click the <b>+</b> that appears.", G + "line-5.png", "The + just below Review stars, outlined", "", ""),
    ("Click <b>Apps</b>, then <b>6thSTAR line</b>.", G + "line-6.png", "The add-block panel, the Apps tab and 6thSTAR line outlined", "", ""),
    ("Check that the 6thSTAR line sits right under your stars. Click <b>Save</b>.", G + "line-7.png", "The preview with the 6thSTAR line under the stars, and Save, outlined", "", ""),
    ("Done. Back in 6thSTAR, this step shows ✓ and <b>Turn on</b> is ready.", G + "line-8.png", "The 6thSTAR Install step, Place the 6thSTAR line under your review stars, showing Done", "", ""),
]
W1_HELP = [
    f'Don\'t see Review stars? Your reviews app may need to add them first. Write to <a href="mailto:{CONTACT}">{CONTACT}</a>.',
    "Theme without app blocks? There's nothing to do. Your star still shows.",
    "Moved it later? 6thSTAR will tell you, and this guide will open again.",
]
W2 = [
    ("Before you start: your store must be open to shoppers (no password) and qualify for Shopify Catalog. "
     '<a href="https://help.shopify.com/en/manual/online-sales-channels/shopify-catalog" target="_blank" rel="noopener">Check in Shopify</a>',
     G + "ai-0.png", "Shopify Catalog's status in Shopify, here Ineligible, outlined", "", "Before you start"),
    ("In Shopify, click <b>Agentic</b>. Under Sources, click Shopify Catalog's status.", G + "ai-1.png", "Shopify admin, Agentic and Shopify Catalog's status outlined", "", ""),
    ("Click <b>Review your product data</b>. This opens Channel mapping.", G + "ai-2.png", "Shopify Catalog's status panel, Review your product data outlined", "", ""),
    ("Click into <b>Product description</b>, then <b>⊕</b>, to see its sources. <b>6thSTAR agent description</b> is under Product metafields.", G + "ai-3.png", "The Product description source list, 6thSTAR agent description outlined", "", ""),
    ("Take out <b>Product description</b> first, then add <b>6thSTAR agent description</b>. Click <b>Save</b>.", G + "ai-4.png", "Channel mapping with only 6thSTAR agent description left, and Save, outlined", "", ""),
    ("Done. Back in 6thSTAR, the AI shoppers card shows a green dot beside <b>Through Shopify</b>.", G + "ai-5.png", "The 6thSTAR AI shoppers card, Through Shopify with a green dot, outlined", "", ""),
]
W2_HELP = [
    "Shopify sends this to AI shoppers such as ChatGPT and Copilot. When each one reads it is up to them.",
    "To undo it, set Product description back to your own description.",
]
SETUP = head("6thSTAR setup guides", "Step-by-step guides: place the 6thSTAR line, and share with AI shoppers.") + f"""
<div class="page wide">
  <h1>Setup guides</h1>
  <p class="lead">Each step in order. <span class="hov">Point at a step to see it large.</span><span class="tap">Tap a step to see it large.</span></p>
{wizard("line", "Place the 6thSTAR line under your review stars", W1, W1_HELP)}
{wizard("ai", "Share with All Shoppers", W2, W2_HELP)}
  <div class="tzoom" aria-hidden="true"><figure><img alt=""><figcaption></figcaption></figure></div>
  <div class="cta" style="margin-top:64px">{install()}</div>
</div>
""" + FOOT

def placeholder(title, desc, h1, body):
    return head(title, desc) + f"""
<div class="page">
  <h1>{h1}</h1>
  {body}
  <div class="cta">{install()}</div>
</div>
""" + FOOT

TERMS = placeholder("6thSTAR terms", "The 6thSTAR terms of service.", "Terms",
    f'<p class="lead">The 6thSTAR terms are being finalised. They will be published here, with their version and date, before 6thSTAR is listed.</p>'
    f'<p class="lead">Questions: <a href="mailto:{CONTACT}">{CONTACT}</a></p>')
PRIVACY = placeholder("6thSTAR privacy", "The 6thSTAR privacy policy.", "Privacy",
    f'<p class="lead">The 6thSTAR privacy policy is being finalised. It will be published here, with its version and date, before 6thSTAR is listed.</p>'
    f'<p class="lead">This website sets no cookies and uses no analytics or tracking.</p>'
    f'<p class="lead">Questions: <a href="mailto:{CONTACT}">{CONTACT}</a></p>')
def _legal(kind):
    """The published text, checked: never a draft, never an open [bracket] or a highlighted gap, always the support address."""
    t = (Path(__file__).parent / "legal" / f"{kind}_v{LEGAL}.html").read_text()
    for bad in ("DRAFT", "Draft", "<mark", "[", "6thstarsupport", "support@6thstar.us"):
        if bad in t:
            raise SystemExit(f"legal/{kind}_v{LEGAL}.html still has {bad!r}: not publishable")
    if CONTACT not in t:
        raise SystemExit(f"legal/{kind}_v{LEGAL}.html does not name {CONTACT}")
    return t

def legal_page(title, desc, body):
    return head(title, desc) + f"""
<div class="page legal">
{body}
</div>
""" + FOOT

if LEGAL:
    # RULING 431 (Earl 2026-12-15): the way out, on the terms page. In the app it opens Settings → Apps in the store's own admin;
    # from this public page the same place is admin.shopify.com, which asks which store if the reader has more than one.
    DISAGREE = ('<p class="lead">Don\'t agree? You can remove 6thSTAR in Shopify: '
                '<a href="https://admin.shopify.com/settings/apps">Settings → Apps</a>.</p>')
    TERMS = legal_page("6thSTAR terms of service", "The 6thSTAR Terms of Service and Privacy Policy, version " + LEGAL + ".", _legal("terms") + DISAGREE)
    PRIVACY = legal_page("6thSTAR privacy policy", "The 6thSTAR Privacy Policy, version " + LEGAL + ".", _legal("privacy"))

def framed(html, active=""):
    """v4.0: the card column is gone with the frames; every other page is the plain page under the header."""
    return html

BETA, TERMS, PRIVACY = framed(BETA), framed(TERMS), framed(PRIVACY)   # Tracy 2026-11-27: setup guides off the site for now ("not needed at this point"); guides.json still built for the app

PAGES = {"index.html": HOME, **STORY_PAGES, "price/index.html": PRICE, "questions/index.html": QUESTIONS, "beta/index.html": BETA,
         "terms/index.html": TERMS, "privacy/index.html": PRIVACY}

SITE_URL = "https://6thstar.us"
import re as _re
def tm(html):
    """Tracy 2026-11-27: "add a ™ to the name 6thSTAR everywhere" (the pages only; guides.json stays byte-identical to the app's)."""
    return _re.sub(r"6thSTAR(?!™)", "6thSTAR™", html)
for path, html in PAGES.items():
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    url = SITE_URL + "/" + path.replace("index.html", "")
    # one address per page for search engines and link previews (www and http show the same page)
    html = tm(html)
    html = html.replace("</head>", f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">\n</head>', 1)
    p.write_text(html)
    print("wrote", path, len(html))

import datetime
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
_today = datetime.date.today().isoformat()
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{SITE_URL}/{u}</loc><lastmod>{_today}</lastmod></url>\n" for u in tuple(h for h, l, g in NAV) + ("beta/",) + (("terms/", "privacy/") if LEGAL else ())) + "</urlset>\n")
print("wrote robots.txt, sitemap.xml")

# 404 page for the static site
(ROOT / "404.html").write_text(framed(placeholder("6thSTAR", "Page not found.", "Page not found",
    '<p class="lead">That page isn\'t here. <a href="/">Go to the home page</a>.</p>')))

# the not-found page is never listed by search engines
# Terms and Privacy are placeholders until their final text (before submission): held back from search and, for now, not linked anywhere (Tracy 2026-11-27: "remove terms and privacy for now")
for _p in (() if LEGAL else ("terms/index.html", "privacy/index.html")):
    _f = ROOT / _p
    _f.write_text(_f.read_text().replace("</head>", '<meta name="robots" content="noindex">\n</head>', 1))
_nf = ROOT / "404.html"
_nf.write_text(tm(_nf.read_text()).replace("</head>", '<meta name="robots" content="noindex">\n</head>', 1))

# The same guides, for the 6thSTAR app (CC_MD v1.2: "Build them once, with the same screens and words in both places").
# The app copies assets/guides/guides.json and the shots into shopify_poc/mvp/guides/.
import json
def _g(steps, help_):
    return {"steps": [{"say": say, "img": img.rsplit("/", 1)[-1], "alt": alt, "label": label} for (say, img, alt, ph, label) in steps], "help": help_}
(ROOT / "assets" / "guides" / "guides.json").write_text(json.dumps({
    "version": "guides-v1-1",
    "line": dict(title="Place the 6thSTAR line under your review stars", **_g(W1, W1_HELP)),
    "ai": dict(title="Share with AI shoppers", **_g(W2, W2_HELP)),
}, ensure_ascii=False, indent=1))
print("wrote assets/guides/guides.json")
