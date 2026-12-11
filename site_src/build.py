#!/usr/bin/env python3
"""6thSTAR site v4.0 (Tracy 2026-12-07: "all the content that is currently in the website but flow (including a couple of videos) like the whole story"; storyboard v1.2, the films' words in seven places): Home is one page that scrolls in the Whole Story's order.
Before: 6thSTAR site v2.0 (Home: 6thSTAR_Website_Script_v2_0; /setup, /beta, /terms, /privacy as CC_MD_Website_And_Setup_Wizards_v1_2). Writes every page from one header and footer.
Run from the repo root: python3 site_src/build.py"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
CONTACT = "trosen@rosengroup.us"         # Script v2.0: the contact email, for now (everywhere, the setup guides too: Tracy 2026-11-27)
VERSION = "v4.16"   # shown in the footer on every page (Tracy 2026-11-27); bump with every release
# Terms and Privacy (CC_MD_App_Store_Submission_Prep_v1_0 §6; Earl 2026-11-30: "publish the Terms and the Privacy Policy now, as they
# are; counsel finalizes later"). The version whose texts are at site_src/legal/terms_v{LEGAL}.html and privacy_v{LEGAL}.html: /terms
# and /privacy carry them, the footer links them, the sitemap lists them, search may index them. None = placeholders, unlinked.
LEGAL = "1.4"

def head(title, desc):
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
<meta property="og:image:alt" content="Reduce returns and build trust. 6thSTAR, the returns reduction add-on for Shopify stores: the 6thSTAR phrase on a product page">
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
<header class="top"><div class="in">
  <a class="brand" href="/" aria-label="6thSTAR home"><img src="/assets/6thstar-mark.png" alt="6thSTAR™" width="72" height="72"></a>
  <nav>
    <a class="txt" href="/#how">How it works</a>
    <a class="txt" href="/#ai">All channels</a>
    <a class="txt" href="/#story">How to install</a>
    <a class="txt" href="/#questions">Questions / About</a>
  </nav>
</div></header>
<main>
"""

FOOT = f"""</main>
<footer class="foot"><div class="in">
  <img src="/assets/6thstar-mark.png" alt="6thSTAR™" width="72" height="72">
  <nav>{'<a href="/terms/">Terms</a> <a href="/privacy/">Privacy</a> ' if LEGAL else ''}<a href="mailto:{CONTACT}">{CONTACT}</a></nav>
  <span class="copy">&copy; 2026 Rosen Group, LLC</span>
  <span class="ver">Version {VERSION[1:]}</span>
</div></footer>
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

HOME = head("6thSTAR — Reduce returns and build trust. The returns reduction add-on for Shopify stores",
            "6thSTAR adds one true phrase, right under your review stars, so shoppers know what to expect when they buy.") + f"""
<div class="story">

<section class="sec hero" id="top"><div class="in row">
  <div class="txt">
    <h1>Reduce returns and build trust.</h1>
    <p class="for">6thSTAR, the returns reduction add-on for Shopify stores</p>
    <p class="body">Stars tell what buyers said. Returns tell what they kept.</p>
    <p class="body">6thSTAR adds one true phrase, right under your review stars, so shoppers know what to expect when they buy.</p>
    <div class="acts">{install()}</div>
  </div>
  <div class="pic"><div class="film card spot" role="button" tabindex="0" aria-label="Play the 6thSTAR film, 68 seconds"
       data-src="/assets/option-b-v1-3.mp4" data-poster="/assets/option-b-v1-3.jpg" data-vtt="/assets/option-b-v1-3.vtt">
    <img src="/assets/option-b-v1-3.jpg" alt="The 6thSTAR mark" width="1920" height="1080"><span class="play">▶ Play</span></div></div>
</div></section>

<section class="sec" id="why"><div class="in row flip">
  <div class="txt">
    <h2>Returns are expensive.</h2>
    <p class="sub">The margin goes back with the box.</p>
    <h3>Most returns start with an unwelcome surprise.</h3>
    <p class="body">Not because the product is faulty, just not what the shopper expected.</p>
  </div>
  <div class="pic"><div class="card words4 stack reveal"><div class="col4"><p class="lead4">The surprise is usually one of these:</p>{FLY(["Fit", "Feel", "Color", "Quality"], " dot")}</div></div></div>
</div></section>

<section class="sec" id="moment"><div class="in row">
  <div class="txt">
    <h2>What if you could catch it before the sale?</h2>
    <p class="sub">A shopper finds your product online. They look at the photo. The price. The reviews. Then they decide.</p>
    <h3>Shoppers decide in seconds</h3>
    <p class="body">The photo, the price and the reviews form an impression before a word is read.</p>
    <h3>The impression becomes the yardstick</h3>
    <p class="body">Whatever arrives is judged against what the shopper expected.</p>
    <p class="body">There's one moment that matters: just before the shopper decides. After it, the expectation has hardened. Before it, one true thing can still shape it.</p>
  </div>
  <div class="pic"><figure class="card shot"><img src="/assets/marlow-moment-v4-14.jpg" alt="MARLOW SUEDE TRAINER TAN on 6thstar-sample, with the photo, the price and the review stars marked; the 6thSTAR phrase, open under the stars, is ringed with them" width="1600" height="854" loading="lazy"></figure></div>
</div></section>

<section class="sec" id="phrase"><div class="in row flip">
  <div class="txt">
    <h2>6thSTAR adds one true phrase, right under your review stars.</h2>
    <h3>The right expectation, before your customer buys.</h3>
    <p class="body">6thSTAR tells the truth, the way a friend would: "{LINE}"</p>
  </div>
  <div class="pic"><figure class="card shot">   <!-- v4.14 (Mathieu's notes 3 and 5): MARLOW as 6thstar-sample shows it, the phrase open, only the product phrase; no rollover, no Phrase 2 -->
    <img src="/assets/marlow-page-v4-14.jpg" alt="MARLOW SUEDE TRAINER TAN on 6thstar-sample, with the 6thSTAR phrase open under the review stars: Great trainer… runs a little narrow across the foot…" width="1600" height="854" loading="lazy">
  </figure></div>
</div></section>

<section class="sec" id="how"><div class="in row">
  <div class="txt">
    <h2>6thSTAR reads your returns, reviews, product copy and photos <span class="nb">and reveals what shoppers would only learn after delivery.</span></h2>
    <h3>6thSTAR reads your store.</h3>
    <p class="body">Over 100 signals compare everything shoppers are promised before they buy with what buyers experienced after: your product pages and photos, reviews and returns.</p>
    <div class="diagrams zoomable" role="button" tabindex="0" aria-label="Enlarge the diagram">{SOURCES_SVG}{POINT_SVG}</div>
    <h3>6thSTAR finds the one thing shoppers don't expect.</h3>
    <p class="sub">Your product's promise, checked against your returns, reviews and over 100 signals.</p>
  </div>
  <div class="pic"><figure class="card shot"><img src="/assets/connectors-v4.jpg" alt="6thSTAR's Connectors screen: signals coming in, 6thSTAR, one message going out; 48 of 109 signals on; Shopify, Fera and Loop connected" width="1600" height="488" loading="lazy"></figure>
    <figure class="card shot mini shoe"><div class="frame"><img src="/assets/marlow-card-v4-14.jpg" alt="MARLOW SUEDE TRAINER TAN: the shoe, the title, the price and the review stars, with the 6thSTAR phrase open under them" width="1180" height="420" loading="lazy"></div></figure></div>   <!-- v4.14: the picture carries the open phrase itself; the drawn pop-up is out -->
</div></section>

<section class="sec" id="ai"><div class="in row flip">
  <div class="txt">
    <h2>Your 6thSTAR phrase, everywhere it's read.</h2>
    <p class="sub">Every shopper. Every AI shopper.</p>
    <p class="sub">Shared with every channel you choose.</p>
    <p class="body">Shoppers see it on your product page and in your description.</p>
    <p class="body">6thSTAR gives every AI shopper the same 6thSTAR phrase your shoppers see.</p>
    <p class="body">You choose the channels: every AI shopper, product pages, Google &amp; YouTube, Facebook &amp; Instagram Shop, TikTok Shop, Gorgias. Instagram is coming soon.</p>
  </div>
  <div class="pic"><figure class="card shot"><img src="/assets/channels-v4-4.jpg" alt="6thSTAR's Channels screen: the AI shoppers card (Every AI shopper), then Product pages (on), Google &amp; YouTube, Facebook &amp; Instagram Shop, TikTok Shop and Gorgias; Instagram, Zendesk, Re:amaze, Klaviyo and Attentive are coming soon" width="1600" height="740" loading="lazy"></figure>
    <div class="chan-wide zoomable" role="button" tabindex="0" aria-label="Enlarge the diagram">{CHANNELS_SVG}</div>
    <div class="chan-list" aria-hidden="true"><p class="rec">Product record</p><ul>{"".join(f"<li>{c.replace('&', '&amp;')}{' · coming soon' if c in _SOON else ''}</li>" for c in _CH)}</ul></div></div>
</div></section>

<section class="sec" id="get"><div class="in">
  <div class="beats reveal">{FLY(["Fewer surprises.", "Less disappointment.", "Fewer returns.", "More trust."])}</div>
  <h2>Close the gap, and trust follows.</h2>
  <p class="sub">Be right, product after product, and shoppers and the AI shoppers that choose for them learn to rely on you.</p>
  <p class="aim">What 6thSTAR aims for</p>
  <div class="tiles">
    {tile("Fewer boxes coming back.", "Fewer surprises, fewer boxes coming back.")}
    {tile("Shoppers get what they expected.", "What arrives is what they expected.")}
    {tile("AI shoppers read what buyers kept.", "Agents read what buyers kept, not only what they said.")}
  </div>
  <div class="tiles tiles2">
    {tile("Your words, untouched.", "6thSTAR only adds. It never rewrites your copy.")}
    {tile("Your brand's voice.", "Your own praise words lead every 6thSTAR phrase, and you can edit them.")}
    {tile("You see every phrase first.", "You can read every 6thSTAR phrase before you turn it on.")}
  </div>
</div></section>

<!-- v4.16 (Tracy 2026-12-11: "the website was supposed to be the Shopify Admin flow with left column nav"): How to install plays Install Walk v1.3, the real admin walk -->
<section class="sec" id="story"><div class="in row flip">
  <div class="txt">
    <h2>How to install 6thSTAR</h2>
    <p class="sub">Seven steps, right inside your Shopify admin. Each one has a guide.</p>
    <p class="body signup">Sign up for 6thSTAR</p>
    <div class="acts">{install()}</div>
  </div>
  <div class="pic"><div class="film card" role="button" tabindex="0" aria-label="Watch How to install 6thSTAR"
       data-src="/assets/install-walk-v1-3.mp4" data-poster="/assets/install-walk-v1-3.jpg" data-vtt="/assets/install-walk-v1-3.vtt">
    <img src="/assets/install-walk-v1-3.jpg" alt="" width="1920" height="1080" loading="lazy"><span class="play">Watch how to install</span></div></div>
</div></section>

<section class="sec" id="questions"><div class="in qa2">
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

</div>
<dialog class="picdlg" aria-label="The picture, enlarged"><div class="dlgin"><button class="dlgx" type="button" aria-label="Close">✕ Close</button><img alt=""><div class="bigdraw"></div></div></dialog>
""" + FOOT

# ── /beta ──
BETA = head("6thSTAR — Request more information", "Request more information about 6thSTAR for your Shopify store.") + f"""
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
    TERMS = legal_page("6thSTAR terms of service", "The 6thSTAR Terms of Service and Privacy Policy, version " + LEGAL + ".", _legal("terms"))
    PRIVACY = legal_page("6thSTAR privacy policy", "The 6thSTAR Privacy Policy, version " + LEGAL + ".", _legal("privacy"))

def framed(html, active=""):
    """v4.0: the card column is gone with the frames; every other page is the plain page under the header."""
    return html

BETA, TERMS, PRIVACY = framed(BETA), framed(TERMS), framed(PRIVACY)   # Tracy 2026-11-27: setup guides off the site for now ("not needed at this point"); guides.json still built for the app

PAGES = {"index.html": HOME, "beta/index.html": BETA,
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
    f"  <url><loc>{SITE_URL}/{u}</loc><lastmod>{_today}</lastmod></url>\n" for u in ("", "beta/") + (("terms/", "privacy/") if LEGAL else ())) + "</urlset>\n")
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
