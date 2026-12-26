"""Shared drawing code: styles, page parts, background cleaning, rendering through Chromium."""
import glob, os, re
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
from paths import ART, CHROMIUM, FONTS, IMAGES

A = f"{ART}/"
OUT = f"{IMAGES}/"
os.makedirs(OUT, exist_ok=True)

# Windows has no Liberation fonts
LIBERATION = "".join(
    f"@font-face{{font-family:'Liberation {family}';font-weight:{weight};font-style:{style};src:url(Liberation{family}-{file}.ttf)}}"
    for family, weight, style, file in (("Serif", 400, "normal", "Regular"), ("Serif", 400, "italic", "Italic"), ("Serif", 700, "normal", "Bold"),
                                        ("Serif", 700, "italic", "BoldItalic"), ("Mono", 700, "normal", "Bold")))

css="<style>"+LIBERATION+"""
@font-face{font-family:G;src:url(eb-garamond-cyrillic-400-normal.woff2);unicode-range:U+0400-04FF,U+2116}@font-face{font-family:G;src:url(eb-garamond-latin-400-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:G;font-style:italic;src:url(eb-garamond-cyrillic-400-italic.woff2);unicode-range:U+0400-04FF}@font-face{font-family:G;font-style:italic;src:url(eb-garamond-latin-400-italic.woff2);unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:G;font-weight:600;src:url(eb-garamond-cyrillic-600-normal.woff2);unicode-range:U+0400-04FF,U+2116}@font-face{font-family:G;font-weight:600;src:url(eb-garamond-latin-600-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:G;font-weight:600;font-style:italic;src:url(eb-garamond-cyrillic-600-italic.woff2);unicode-range:U+0400-04FF}@font-face{font-family:G;font-weight:600;font-style:italic;src:url(eb-garamond-latin-600-italic.woff2);unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:N;src:url(neucha-cyrillic-400-normal.woff2);unicode-range:U+0400-04FF}@font-face{font-family:N;src:url(neucha-latin-400-normal.woff2);unicode-range:U+0000-00FF}
@font-face{font-family:R;font-weight:500;src:url(roboto-cyrillic-500-normal.woff2);unicode-range:U+0400-04FF}@font-face{font-family:R;font-weight:500;src:url(roboto-latin-500-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:R;font-weight:700;src:url(roboto-cyrillic-700-normal.woff2);unicode-range:U+0400-04FF}@font-face{font-family:R;font-weight:700;src:url(roboto-latin-700-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:W;src:url(W95FA.ttf)}@font-face{font-family:WC;src:url(game/W95FA-Cyrillic.ttf)}
*{margin:0;padding:0;box-sizing:border-box}body{position:relative;overflow:hidden}
.a{position:absolute;white-space:nowrap}
.p{background:#fff;font:27px/31px G;width:1000px;height:1269px;color:#000}
.p .n{position:absolute;left:30px;top:22px;font-size:40px;line-height:44px}.p .t{position:absolute;left:76px;top:42px;font:italic 600 34px/40px G}.p .l{position:absolute;left:74px;top:87px;width:911px;height:8px;background:#808080}
.p .c{position:absolute;left:76px;top:104px;width:900px}
.p p{margin:4px 0 7px 30px}.p h2{font:600 35px/40px G;margin-top:3px}.p h3{font:italic 600 31px/34px G}.p b{font-weight:600;font-style:italic}
.k{color:#cc4fcc;font-weight:600;font-style:italic}h2.kk{color:#cc4fcc}.o,.r{font-family:W;font-size:24px;color:#ff8010}.r{color:#f4594e}
.i{display:flex;margin:0 0 6px -26px;min-height:78px;align-items:flex-start}.i>div:first-child{width:104px;flex:none}.i img,.i i.x{display:block}
.x{background-repeat:no-repeat;display:block;flex:none}
.tip{position:absolute;left:0;bottom:0;width:1000px;height:146px;background:#f7ffb0}
.tip h4{position:absolute;left:48px;top:-46px;font:italic 600 48px/52px G;color:#000080}.tip div.z{position:absolute;left:56px;top:12px;font:26px/32px G}
.big{font-size:29px;line-height:33px}</style>"""


def crop(n,x,y,w,h,st=""):
    return f'<i class=x style="width:{w}px;height:{h}px;background-image:url(book__{n}.png);background-position:-{x}px -{y}px;{st}"></i>'


def page(n,t,c,extra=""):
    return f'<div class="p {"" if n==2 else "big"}"><div class=n style="left:{30 if n<10 else 16}px">{n}</div><div class=t>{t}</div><div class=l></div><div class=c>{c}</div>{extra}</div>'


def it(cr,h,t):
    return f'<div class=i><div>{cr}</div><div><h3>{h}</h3>{t}</div></div>'


K=lambda s:f"<span class=k>{s}</span>"
O=lambda s:f"<span class=o>{s}</span>"
R=lambda s:f"<span class=r>{s}</span>"


def tipbox(h4,t,img=""): return f'<div class=tip><h4>{h4}</h4><div class=z>{t}</div></div>{img}'
def ab(n,x,y,w,h,X=None,Y=None): return f'<div style="position:absolute;left:{x if X is None else X}px;top:{y if Y is None else Y}px">{crop(n,x,y,w,h)}</div>'
def rt(n,x,y,w,h): return f'<div style="float:right;margin:4px 0 4px 14px">{crop(n,x,y,w,h)}</div>'
def lt(n,x,y,w,h): return f'<div style="float:left;margin:2px 14px 4px 0">{crop(n,x,y,w,h)}</div>'
BL=lambda s:f"<span style='font-weight:600;color:#2030ff'>{s}</span>"
GR=lambda s:f"<span style='color:#2cb040'>{s}</span>"
S6=lambda s:f"<span style='font-weight:600'>{s}</span>"
cl="<div style='clear:both'></div>"


def ff(n,f,ws=("400","700"),st="normal"): return "".join(f"@font-face{{font-family:{n};font-weight:{w};font-style:{st};src:url({f}-{s}-{w}-{st}.woff2);unicode-range:{u}}}" for w in ws for s,u in(("cyrillic","U+0400-04FF,U+2116"),("latin","U+0000-00FF,U+2000-206F")))


EVIDENCE_CSS=css+"<style>"+ff("PX","handjet",("500","700"))+ff("PF","playfair-display",("700",))+ff("CV","caveat")+".g{font-family:G}.c{text-align:center}u{text-underline-offset:4px}</style>"


def T(x,y,s,t,col="#000",f="G",rot=0,st="",w=None,al="left",lh=1.15):
    return f'<div class=a style="left:{x}px;top:{y}px;font-family:{f};font-size:{s}px;line-height:{lh};color:{col};{"width:%dpx;"%w if w else ""}text-align:{al};transform:rotate({rot}deg);transform-origin:0 0;{st}">{t}</div>'


def clean(name,out,regs,pred,dil=5,rad=4,fill=None):
    im=cv2.imread(A+name)[:,:,:3]; f=im.astype(int); b,g,r=f[:,:,0],f[:,:,1],f[:,:,2]; m=pred(r,g,b).astype(np.uint8); z=np.zeros_like(m)
    for x0,y0,x1,y1 in regs: z[y0:y1,x0:x1]=1
    m=cv2.dilate(m*z,np.ones((dil,dil),np.uint8))
    if fill is not None: im[m>0]=fill
    else: im=cv2.inpaint(im,m,rad,cv2.INPAINT_TELEA)
    cv2.imwrite(A+out,im)


def bgd(f,w,h,inner): return f'<div style="width:{w}px;height:{h}px;position:relative;overflow:hidden;background:url(\'{f}\')">{inner}</div>'


def fonts_from_repo(html):
    return re.sub(r"url\(([\w/-]+\.(?:woff2|ttf))\)", lambda m: f"url({(FONTS / m[1]).as_uri()})", html)


def render(jobs, css, transparent=()):
    """jobs: (sprite name@WxH, html, page width, page height); the picture is drawn at sprite size."""
    with sync_playwright() as p:
        browser = p.chromium.launch(**CHROMIUM)
        for name, html, w, h in jobs:
            scale = int(name.split("@")[1].split("x")[0]) / w
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
            with open(A + "_.html", "w", encoding="utf8") as f:
                f.write("<!doctype html><meta charset=utf8>" + fonts_from_repo(css) + "<body>" + html)
            page.goto((ART / "_.html").as_uri())
            page.evaluate("document.fonts.ready")
            page.screenshot(path=OUT + name + ".png", omit_background=name in transparent)
            page.close()
            if name not in transparent:
                keep_alpha(name)


def keep_alpha(name):
    """Evidence cut out of its background stays cut out."""
    for original in glob.glob(A + "evidence__*__clues__" + name.split("@")[0] + ".png"):
        old = cv2.imread(original, cv2.IMREAD_UNCHANGED)
        new = cv2.imread(OUT + name + ".png")
        if old.ndim == 3 and old.shape[2] == 4 and old.shape[:2] == new.shape[:2] and old[:, :, 3].min() < 255:
            cv2.imwrite(OUT + name + ".png", np.dstack([new[:, :, :3], old[:, :, 3]]))


def icon(level, drawn, name, box, crop=None, k=3):
    """Puts the drawn evidence into the game's own thumbnail frame, k times larger than the original."""
    frame = Image.open(A + f"evidence__{level}__icons__{name}.png").convert("RGBA")
    w, h = frame.size
    frame = frame.resize((w * k, h * k), Image.LANCZOS)
    x0, y0, x1, y1 = [round(v * k) for v in box]
    picture = Image.open(OUT + drawn + ".png").convert("RGBA")
    if crop:
        picture = picture.crop(crop)
    frame.alpha_composite(picture.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))
    frame.save(OUT + f"{name}@{w}x{h}.png")
