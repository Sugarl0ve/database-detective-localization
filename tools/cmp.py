"""cmp.py out.png folder[,folder ...] [width]: original and redrawn web site pictures side by side."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "common"))
from paths import DRAWN, SITE

target, folders = sys.argv[1], tuple(sys.argv[2].split(","))
widest = int(sys.argv[3]) if len(sys.argv) > 3 else 460
WIDTH = 1900
rows = [line.split("\t") for line in (SITE / "index.txt").read_text("utf8").splitlines()]
pairs = sorted((name, texture) for texture, name, _ in rows if name.startswith(folders) and (DRAWN / f"{texture}.png").exists())
sheet = Image.new("RGB", (WIDTH, 9000), (70, 80, 100))
draw = ImageDraw.Draw(sheet)
x = y = tallest = 0
for name, texture in pairs:
    old = Image.open(SITE / f"{texture}.png").convert("RGBA")
    new = Image.open(DRAWN / f"{texture}.png").convert("RGBA").resize(old.size, Image.LANCZOS)
    boxes = [im.getchannel("A").getbbox() for im in (old, new)]
    box = 0, min(b[1] for b in boxes), old.width, max(b[3] for b in boxes)
    scale = min(1, widest / old.width)
    size = max(1, int(old.width * scale)), max(1, int((box[3] - box[1]) * scale))
    old, new = old.crop(box).resize(size), new.crop(box).resize(size)
    w = size[0] * 2 + 16
    if x + w > WIDTH:
        x, y, tallest = 0, y + tallest + 4, 0
    if y + size[1] + 12 > sheet.height:
        sys.exit("too many pictures for one sheet: name fewer folders")
    draw.text((x, y), name[-40:], fill="yellow")
    for im, left, back in ((old, x, (50, 60, 80)), (new, x + size[0] + 6, (40, 70, 60))):
        draw.rectangle((left, y + 11, left + size[0], y + 11 + size[1]), fill=back)
        sheet.paste(im, (left, y + 11), im)
    x, tallest = x + w, max(tallest, size[1] + 12)
sheet.crop((0, 0, WIDTH, y + tallest)).save(target)
print(len(pairs), "pictures")
