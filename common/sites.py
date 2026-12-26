"""Draws the translated versions of the text pictures of the in-game web sites.

sites.py [folder ...]: all sites, or only the folders that start with these names.
Input: lang/<language>/src/sites/*.txt and bios.py. Lines:
  @folder|font|weight|i          defaults for the lines below (i = italic)
  name[#texture]|flags|text      " / " is a line break, <b>, <i>, <u> work
Flags, comma separated: l r c align, b bold, n normal weight, i italic, up not italic, o black outline,
  x framed button, ~ text on an arc, q never wrap, w always wrap, m centre vertically, B blocks (below),
  fFONT, #COLOR, z<size factor>, h<line height>, w<how much wider it may get>, X<css>
Blocks: "x0,y0,x1,y1,align,size[,1]|text ## ..." places every piece by hand (1 = a single line);
  used where a link button sits in the middle of a sentence.
"""
import collections, re, sys
import cv2, numpy as np
from playwright.sync_api import sync_playwright
import bios
from draw import LIBERATION, fonts_from_repo
from paths import ART, CHROMIUM, DRAWN, FONTS, SITE, SRC

PICTURES = collections.defaultdict(list)  # folder/name -> [(texture, (width, height))]
for line in (SITE / "index.txt").read_text("utf8").splitlines():
    texture, name, size = line.split("\t")
    PICTURES[name].append((texture, tuple(map(int, size.split("x")))))

FAMILIES = {"G": "eb-garamond", "LF": "libre-franklin", "SH": "shantell-sans", "CR": "comic-relief", "UD": "underdog", "OL": "old-standard-tt", "PF": "playfair-display", "MO": "montserrat", "RU": "rubik", "RO": "russo-one",
            "OS": "oswald", "MS": "marck-script"}
faces = "".join(
    f"@font-face{{font-family:{family};font-weight:{weight};font-style:{style};src:url({file});unicode-range:{letters}}}"
    for family, base in FAMILIES.items() for weight in (400, 500, 600, 700, 800, 900) for style in ("normal", "italic")
    for script, letters in (("cyrillic", "U+0400-04FF,U+2116"), ("latin", "U+0000-00FF,U+2000-206F,U+2122"))
    if (FONTS / (file := f"{base}-{script}-{weight}-{style}.woff2")).exists())
css = fonts_from_repo("<style>" + LIBERATION + faces + "*{margin:0;box-sizing:border-box}html,body{background:transparent}u{text-underline-offset:.12em;text-decoration-thickness:.06em}.L{font-family:'Liberation Serif'}h4{font-size:1.18em;font-weight:700}ul{padding-left:1em;list-style:none}li{position:relative}li:before{content:'•';position:absolute;left:-.8em}</style>")
BOLD = "<b style='font-weight:%d'>"
ARROW = ("<svg viewBox='0 0 90 54' style='height:.62em;vertical-align:-.02em'>"
         "<path d='M0 27L40 0V14H90V40H40V54Z' fill='currentColor'/></svg>")
ALIGN = {"l": "left", "r": "right", "c": "center"}
FLEX = {"l": "flex-start", "r": "flex-end", "c": "center"}
SHEET = 2200  # px, the browser page everything is drawn on

# Largest font size (up to cap) at which #t fits w x h; when that is too small, a wider field is tried.
FIT = """(o)=>{const t=document.getElementById('t'),q=t.firstElementChild;
 const fit=(w,h,cap)=>{let lo=3,hi=cap;const ok=s=>{t.style.width=o.wrap?w+'px':'max-content';q.style.fontSize=s+'px';let r=q.getBoundingClientRect();
   let ww=0;const rg=document.createRange();rg.selectNodeContents(q);for(const c of rg.getClientRects())ww=Math.max(ww,c.right-r.left);
   return Math.max(ww,q.scrollWidth*(o.wrap?1:0))<=w+1&&r.height-(o.trim*s)<=h};
   if(ok(hi))return hi;for(let i=0;i<14;i++){const m=(lo+hi)/2;ok(m)?lo=m:hi=m}ok(lo);return lo};
 let s=fit(o.w,o.h,o.cap);if(s<o.cap*.8&&o.w2>o.w){s=fit(o.w2,o.h2,Math.min(o.cap*.88,o.cap))}return s}"""
FIT_ARC = """([fs])=>{const L=pp.getTotalLength();let s=fs;
 for(;s>4;s*=.97){tx.setAttribute('font-size',s);if(tp.getComputedTextLength()<=L)break}return s}"""
FIT_BLOCKS = """()=>{let m=1;for(const b of document.querySelectorAll('.B')){const q=b.firstElementChild,f=+b.dataset.fs;let s=f;
 for(;s>4;s*=.98){q.style.fontSize=s+'px';if(q.scrollWidth<=b.clientWidth+1&&q.getBoundingClientRect().width<=b.clientWidth+1&&q.offsetHeight-s*.25<=b.clientHeight)break}
 m=Math.min(m,s/f)}return m}"""


def load(texture):
    im = cv2.imread(str(SITE / f"{texture}.png"), cv2.IMREAD_UNCHANGED)
    if im.ndim == 2:
        return cv2.cvtColor(im, cv2.COLOR_GRAY2BGRA)
    return cv2.cvtColor(im, cv2.COLOR_BGR2BGRA) if im.shape[2] == 3 else im


def ink_rows(ink):
    """Text lines as [top, bottom]; dots and accents join the line next to them."""
    rows, start = [], None
    for i, filled in enumerate(list(ink.any(1)) + [False]):
        if filled and start is None:
            start = i
        if not filled and start is not None:
            if rows and start - rows[-1][1] < max(1, (rows[-1][1] - rows[-1][0]) * .12):
                rows[-1][1] = i
            else:
                rows.append([start, i])
            start = None
    tallest = max(b - t for t, b in rows)
    return [r for r in rows if r[1] - r[0] > .3 * tallest]


def guess_align(ink, rows, x0, x1, width):
    if len(rows) == 1:
        left, right = x0, width - x1
        if abs(left - right) < .06 * width or min(left, right) > .12 * width:
            return "c"
        return "l" if left < right else "r"
    edges = [np.where(ink[t:b].any(0))[0] for t, b in rows]
    left, right = np.array([e[0] for e in edges]), np.array([e[-1] for e in edges])
    dl, dr, dc = np.ptp(left), np.ptp(right), np.ptp((left + right) / 2)
    if dc < .25 * max(dl, dr) and dl > 6:
        return "c"
    if dl <= .35 * max(dr, 1) or dl < 4:
        return "l"
    return "r" if dr < .35 * dl else "c"


def line_pitch(ink):
    """Distance between text lines, from the autocorrelation of the rows; 0 for a single line."""
    profile = ink.sum(1).astype(float)
    profile -= profile.mean()
    ac = np.correlate(profile, profile, "full")[len(profile) - 1:]
    ac /= max(ac[0], 1e-9)
    span = range(7, int(len(ac) * .75))
    enough = max(.12, .5 * max((ac[i] for i in span if ac[i] >= ac[i - 1] and ac[i] >= ac[i + 1]), default=1))
    for i in span:
        if ac[i] > enough and ac[i] >= ac[i - 1] and ac[i] >= ac[i + 1] and ac[i] >= .97 * ac[max(1, i - 3):i + 4].max():
            return i
    return 0


def main_colors(im, mask):
    px = im[im[:, :, 3] > 230]
    if not len(px):
        px = im[mask]
    shade = px[:, :3] // 24
    values, counts = np.unique(shade, axis=0, return_counts=True)
    return [tuple(int(v) for v in np.median(px[(shade == values[i]).all(1)][:, :3], 0)[::-1])
            for i in np.argsort(-counts)[:4]]


class Original:
    """What the English picture tells about its text: place, lines, alignment, colours."""

    def __init__(self, im):
        self.im, self.mask = im, im[:, :, 3] > 70
        self.height, self.width = im.shape[:2]
        ys, xs = np.where(self.mask.any(1))[0], np.where(self.mask.any(0))[0]
        self.x0, self.x1, self.y0, self.y1 = xs[0], xs[-1] + 1, ys[0], ys[-1] + 1
        rows = ink_rows(self.mask[self.y0:self.y1])
        self.lines = len(rows)
        self.align = guess_align(self.mask[self.y0:self.y1], rows, self.x0, self.x1, self.width)
        ink = self.mask[self.y0:self.y1, self.x0:self.x1]
        filled, w = ink[ink.any(1)], self.x1 - self.x0
        starts_left = (np.array([np.argmax(r) for r in filled]) / w < .05).mean()
        ends_right = (np.array([np.argmax(r[::-1]) for r in filled]) / w < .05).mean()
        self.paragraph_align = "l" if starts_left > .4 else "r" if ends_right > .4 else "c"
        self.pitch = line_pitch(ink)
        self.colors = main_colors(im, self.mask)
        middle = ink[(self.y1 - self.y0) // 2]
        self.frame = int(np.argmin(middle)) if not middle.all() else len(middle)  # frame thickness of a button

    def arc(self):
        """Curve of text set on an arc: its depth, how much its right end is lower, letter height."""
        x0, w = self.x0, self.x1 - self.x0

        def rows(a, b):
            return np.where(self.mask[:, int(x0 + w * a):int(x0 + w * b)].any(1))[0]

        left, middle, right = ((r[0] + r[-1]) / 2 for r in (rows(0, .08), rows(.46, .54), rows(.92, 1)))
        letters = rows(.4, .6)
        return middle - (left + right) / 2, right - left, letters[-1] - letters[0] + 1


def read_jobs():
    """(folder/name, texture, size, defaults, flags, text) for every line of the site files."""
    files = [(f.name, f.read_text("utf8").splitlines()) for f in sorted((SRC / "sites").glob("*.txt"))]
    for file, lines in files + [("bios.py", bios.LINES)]:
        for number, line in enumerate(lines, 1):
            if not line or line[0] == "#":
                continue
            if line[0] == "@":
                folder, font, weight, style = (line[1:].split("|") + ["", ""])[:4]
                defaults = {"font": font, "weight": int(weight or 400), "italic": "i" in style}
                continue
            name, flags, text = line.split("|", 2)
            name, _, only = name.partition("#")
            if f"{folder}/{name}" not in PICTURES:
                sys.exit(f"{file}:{number}: no picture {folder}/{name}")
            for texture, size in PICTURES[f"{folder}/{name}"]:
                if only in ("", texture):
                    yield f"{folder}/{name}", texture, size, defaults, flags, text


def family(font):
    return "'Liberation Serif'" if font == "LS" else font


def screenshot(page, width=SHEET, height=SHEET):
    data = page.screenshot(omit_background=True, clip={"x": 0, "y": 0, "width": width, "height": height})
    return cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_UNCHANGED)


def draw_blocks(page, size, defaults, flags, text):
    """Pieces of text at given places. Returns the picture and how much the text had to shrink."""
    width, height = size
    scale = 2 if width <= 800 else 1.5 if width <= 1100 else 1
    color = "#" + flags.split("#")[1] if "#" in flags else "#fff"
    html = f'<div style="position:relative;width:{width}px;height:{height}px;color:{color}">'
    for block in text.split(" ## "):
        place, content = block.split("|", 1)
        x0, y0, x1, y1, align, font_size, *single = place.split(",")
        x0, y0, x1, y1, font_size = map(float, (x0, y0, x1, y1, font_size))
        content = content.replace(" / ", "<br>")
        html += (f'<div class=B data-fs={font_size} style="position:absolute;left:{x0}px;top:{y0}px;width:{x1-x0}px;height:{y1-y0}px;'
                 f'display:flex;align-items:{"center" if single else "flex-start"};justify-content:{FLEX[align]}">'
                 f'<div style="font:{"italic" if defaults["italic"] else "normal"} {defaults["weight"]} {font_size}px/1.17 {family(defaults["font"])};'
                 f'text-align:{ALIGN[align]};{"white-space:nowrap" if single else "width:100%"}">{content}</div></div>')
    page.evaluate("h=>{document.body.innerHTML=h}", html + "</div>")
    shrunk = page.evaluate(FIT_BLOCKS)
    page.evaluate("s=>{document.body.style.zoom=s}", scale)
    picture = screenshot(page, min(SHEET, round(width * scale)), min(SHEET, round(height * scale)))
    page.evaluate("()=>{document.body.style.zoom=1}")
    picture[picture[:, :, 3] == 0, :3] = 255
    return picture, shrunk


def draw_text(page, original, defaults, flags, text):
    """The translation in the place, size, colour and alignment of the original text. Returns picture and warnings."""
    o, warnings = original, []
    flags = [f for f in flags.split(",") if f]
    value = {f[0]: f[1:] for f in flags if f[0] in "f#zwhX"}
    flags = set(flags)
    framed, arc, outlined = "x" in flags, "~" in flags, "o" in flags
    font = family(value.get("f", defaults["font"]))
    weight = 700 if "b" in flags else 400 if "n" in flags else defaults["weight"]
    style = "italic" if "i" in flags or defaults["italic"] and "up" not in flags else "normal"
    plain = re.sub("<[^>]+>", "", text)
    breaks = text.count(" / ")
    lines = max(o.lines, breaks + 1) if breaks else o.lines
    html = text.replace(" / ", "<br>").replace("{AR}", ARROW).replace("<b>", BOLD % (700 if weight < 700 else 900))

    align = next((a for a in "lrc" if a in flags), None)
    if framed:
        align = "l" if align == "l" else "c"
    elif not align:
        align = o.paragraph_align if len(plain) > 55 else o.align

    ink, stroke = o.colors[0], ""
    if outlined:
        ink = next((c for c in o.colors if sum(c) > 200), (255, 255, 255))
        stroke = "-webkit-text-stroke:.2em #000;paint-order:stroke fill;padding:.1em .12em;"
    color = "#" + value["#"] if "#" in value else "rgb(%d,%d,%d)" % ink

    x0, x1, y0, y1 = o.x0, o.x1, o.y0, o.y1
    if framed:
        pad = max(3, (y1 - y0) * .12)
        x0, x1, y0, y1 = x0 + o.frame + pad, x1 - o.frame - pad, y0 + o.frame + pad * .6, y1 - o.frame - pad * .6
    w, h = x1 - x0, y1 - y0
    zoom = float(value.get("z") or 1)
    if arc:
        depth, tilt, letters = o.arc()
        cap = letters / .8 * zoom
        page.evaluate("h=>{document.body.innerHTML=h}",
                      f'<svg width=2100 height=1500 style="overflow:visible"><path id=pp d="M100,700 Q{100+w/2},{700+2*depth} {100+w},{700+tilt}" fill=none />'
                      f'<text id=tx font-family="{font}" font-weight={weight} font-style={style} fill="{color}" style="{"stroke:#000;stroke-width:.2em;paint-order:stroke" if outlined else ""}">'
                      f'<textPath id=tp href="#pp" startOffset="50%" text-anchor=middle>{html}</textPath></text></svg>')
        size = page.evaluate(FIT_ARC, [cap])
    else:
        wrap = "q" not in flags and ("w" in flags or not breaks) and (lines > 1 or h > 1.6 * w / max(4, len(plain) * .5))
        cap = h / lines if lines > 1 else h / .74
        if wrap and 0 < o.pitch < h * .7:
            cap = min(cap, o.pitch / 1.1)
        cap *= zoom
        line_height = float(value.get("h") or (1.16 if wrap else 1.1))
        center = (x0 + x1) / 2
        room = {"c": 2 * min(center, o.width - center) - 4, "l": o.width - 2 - x0, "r": x1 - 2}[align] if not framed else w
        narrow = min(room, w * 1.06)
        wide = max(narrow, min(room, w * float(value.get("w") or 1.6)))
        page.evaluate("h=>{document.body.innerHTML=h}",
                      f'<div id=t style="width:max-content"><div style="font:{style} {weight} 20px/{line_height} {font};color:{color};text-align:{ALIGN[align]};'
                      f'{"" if wrap else "white-space:nowrap;"}{"text-wrap:balance;" if align == "c" else ""}{stroke}{value.get("X", "")}">{html}</div></div>')
        size = page.evaluate(FIT, dict(w=float(narrow), h=float(h * 1.04), w2=float(wide), cap=float(cap), wrap=bool(wrap),
                                       h2=float(h if framed else min(o.height - 4, h * 1.25)), trim=.3 if outlined else .34))
    if size / cap < .62:
        warnings.append("small %.2f" % (size / cap))

    scale = 2 if o.width <= 640 else 1.5 if o.width <= 1100 else 1
    page.evaluate("s=>{document.body.style.zoom=s;document.body.style.padding='40px'}", scale)
    shot = screenshot(page)
    page.evaluate("()=>{document.body.style.zoom=1;document.body.style.padding='0'}")
    drawn = shot[:, :, 3] > 10
    ys, xs = np.where(drawn.any(1))[0], np.where(drawn.any(0))[0]
    shot = shot[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]
    width, height = round(o.width * scale), round(o.height * scale)
    shrink = min(1, width / shot.shape[1], height / shot.shape[0], h * scale * 1.02 / shot.shape[0] if framed else 1)
    if shrink < .995:
        if shrink < .9 and not framed:
            warnings.append("scaled %.2f" % shrink)
        shot = cv2.resize(shot, None, fx=shrink, fy=shrink, interpolation=cv2.INTER_AREA)

    sh, sw = shot.shape[:2]
    if framed or arc or lines == 1 or "m" in flags and sh < h * scale:
        y = (y0 + y1) / 2 * scale - sh / 2
        if "m" in flags and lines > 1 and not framed and not arc:
            y = y0 * scale - (sh - h * scale) * .3
    elif sh < h * scale and align != "c":
        y = y0 * scale
    else:
        y = y0 * scale + (h * scale - sh) * .3
    x = {"l": x0 * scale, "r": x1 * scale - sw, "c": (x0 + x1) / 2 * scale - sw / 2}["c" if arc else align]
    x, y = int(np.clip(round(x), 0, width - sw)), int(np.clip(round(y), 0, height - sh))
    picture = np.zeros((height, width, 4), np.uint8)
    picture[y:y + sh, x:x + sw] = shot
    if framed:
        line = max(1, round(o.frame * scale))
        cv2.rectangle(picture, (int(o.x0 * scale) + line // 2, int(o.y0 * scale) + line // 2),
                      (int(o.x1 * scale) - (line + 1) // 2, int(o.y1 * scale) - (line + 1) // 2), (*o.colors[0][::-1], 255), line)
    # transparent pixels keep the ink colour, or the game's scaling draws a dark edge
    picture[picture[:, :, 3] == 0, :3] = 0 if outlined else ink[::-1]
    return picture, warnings


def main(folders):
    DRAWN.mkdir(parents=True, exist_ok=True)
    jobs = [j for j in read_jobs() if not folders or j[0].startswith(tuple(folders))]
    with sync_playwright() as p:
        page = p.chromium.launch(**CHROMIUM).new_page(viewport={"width": SHEET, "height": SHEET})
        (ART / "_s.html").write_text("<!doctype html><meta charset=utf8>" + css + "<body></body>", encoding="utf8")
        page.goto((ART / "_s.html").as_uri())
        for name in FAMILIES:
            page.evaluate("f=>Promise.all([400,500,600,700,800,900].flatMap(w=>['','italic '].map(i=>document.fonts.load(i+w+' 20px '+f,'Жa'))))", name)
        for name, texture, size, defaults, flags, text in jobs:
            if flags.startswith("B"):
                picture, shrunk = draw_blocks(page, size, defaults, flags, text)
                warnings = ["blocks shrunk to %.2f" % shrunk] if shrunk < .78 else []
            else:
                picture, warnings = draw_text(page, Original(load(texture)), defaults, flags, text)
            cv2.imwrite(str(DRAWN / f"{texture}.png"), picture)
            for w in warnings:
                print(name, w)
    print(len(jobs), "drawn")


if __name__ == "__main__":
    main(sys.argv[1:])
