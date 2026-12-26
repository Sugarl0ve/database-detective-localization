"""W95FA.ttf, the game's font, plus the letters drawn in W95FA-Cyrillic.txt -> fonts/game/W95FA-Cyrillic.ttf."""
import sys
from pathlib import Path

import pathops
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

FONTS = Path(__file__).resolve().parent.parent / "fonts"
PIXEL, SIDE = 80, 50  # W95FA is drawn on this grid
SAME = dict(zip("АВЕЁКМНОРСТХІЇаеёорсухіїʼ", "ABEËKMHOPCTXIÏaeëopcyxiï’"))

old = TTFont(FONTS / "W95FA.ttf")
shapes, cmap = old.getGlyphSet(), dict(old.getBestCmap())
glyphs, widths = {}, {}


def add(name, path, width):
    path.simplify(fix_winding=True, clockwise=True)
    pen = TTGlyphPen(None)
    path.draw(Cu2QuPen(pen, 1))
    glyphs[name], widths[name] = pen.glyph(), width


for name in old.getGlyphOrder():
    path = pathops.Path()
    shapes[name].draw(path.getPen(glyphSet=shapes))
    add(name, path, shapes[name].width)
for letter, latin in SAME.items():
    cmap[ord(letter)] = cmap[ord(latin)]
for block in (FONTS / "W95FA-Cyrillic.txt").read_text("utf8").strip().split("\n\n")[1:]:
    head, *rows = block.split("\n")
    letter, top = head.split()
    path = pathops.Path()
    pen = path.getPen()
    for r, row in enumerate(rows):
        for c, pixel in enumerate(row):
            if pixel == "#":
                x, y = SIDE + c * PIXEL, (int(top) - r) * PIXEL
                pen.moveTo((x, y)), pen.lineTo((x + PIXEL, y)), pen.lineTo((x + PIXEL, y - PIXEL)), pen.lineTo((x, y - PIXEL)), pen.closePath()
    name = f"uni{ord(letter):04X}"
    add(name, path, len(rows[0]) * PIXEL + 2 * SIDE)
    cmap[ord(letter)] = name

font = FontBuilder(old["head"].unitsPerEm, isTTF=True)
font.setupGlyphOrder(list(glyphs))
font.setupCharacterMap(cmap)
font.setupGlyf(glyphs)
font.setupHorizontalMetrics({n: (w, glyphs[n].xMin if glyphs[n].numberOfContours else 0) for n, w in widths.items()})
font.setupHorizontalHeader(ascent=old["hhea"].ascent, descent=old["hhea"].descent, lineGap=old["hhea"].lineGap)
font.setupNameTable({
    "familyName": "W95FA Cyrillic", "styleName": "Regular", "uniqueFontIdentifier": "W95FA Cyrillic 1.0", "fullName": "W95FA Cyrillic", "psName": "W95FACyrillic-Regular",
    "version": "Version 1.0", "designer": "Alina Sava (W95FA); Cyrillic: Database Detective localization",
    "licenseDescription": "SIL Open Font License 1.1", "licenseInfoURL": "https://openfontlicense.org"})
font.setupOS2(sTypoAscender=old["OS/2"].sTypoAscender, sTypoDescender=old["OS/2"].sTypoDescender, usWinAscent=old["OS/2"].usWinAscent,
              usWinDescent=old["OS/2"].usWinDescent, sCapHeight=720, sxHeight=480, fsType=0, fsSelection=64)
font.setupPost()
font.font["head"].created = font.font["head"].modified = old["head"].modified  # the same file on every run
font.font.recalcTimestamp = False
font.save(sys.argv[1] if len(sys.argv) > 1 else FONTS / "game/W95FA-Cyrillic.ttf")
