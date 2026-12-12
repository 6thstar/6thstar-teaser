# v4.22 (Earl 2026-12-12, CC_MD_Site_v4_21_Review_v1_0): the headline is "Reduce returns, protect margins and build trust."
# v4.15 (CC_MD_Tagline_Returns_v1_0): the tagline is "the returns reduction add-on".
# v4.14 (Tracy 2026-12-10, Mathieu's note 4): the link preview leads with returns, as the site's headline; the tagline under it.
"""v4.0 (2026-12-07): the link-preview image with the films' tagline (was "Reduce Returns and Build Trust"), drawn as before:
white, Roboto Light, MARLOW's phrase on the 6thSTAR panel color, 6thstar.us in gold. Run from the repo root."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONT = "/Users/tracyrosen/Library/Fonts/Roboto[wdth,wght].ttf"
def f(size, w=300):
    x = ImageFont.truetype(FONT, size); x.set_variation_by_axes([w, 100]); return x
W, H = 1200, 630
im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
def c(text, y, font, fill):
    d.text(((W - d.textlength(text, font=font)) / 2, y), text, font=font, fill=fill)
c("Reduce returns, protect margins", 44, f(58), (0, 0, 0))          # two lines: one runs to both edges at this size
c("and build trust.", 116, f(58), (0, 0, 0))
c("6thSTAR™, the returns reduction add-on for Shopify stores", 204, f(34), (51, 51, 51))
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((104, 300, 1096, 404), 18, fill=60)
im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v // 4))
d.rounded_rectangle((100, 290, 1100, 398), 18, fill=(255, 248, 236))
c("Great trainer… runs a little narrow across the foot…", 318, f(40, 400), (17, 17, 17))
c("One short, true phrase under your review stars.", 446, f(30), (34, 34, 34))
c("6thstar.us", 568, f(26, 400), (168, 98, 0))
im.save("assets/og-image.jpg", quality=90)
print("wrote assets/og-image.jpg")
