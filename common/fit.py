"""How much each caption must shrink to fit its field: writes fit.tsv (caption, factor, keep on one line)."""
import pickle, re, sys
import UnityPy
from fontTools.ttLib import TTFont
from paths import DATA, DUMP, FONTS, GAME, SRC


def measure(path, units):
    font = TTFont(path)
    cmap, widths = font.getBestCmap(), font["hmtx"].metrics
    return lambda s, size: sum(widths[cmap.get(ord(c), "space")][0] for c in s) / units * size


W95FA = 118  # path id of the game's main font
width_w95 = measure(FONTS / "game/W95FA-Cyrillic.ttf", 1000)
width_other = measure(FONTS / "LiberationSans-Regular.ttf", 2048)  # about as wide as the other fonts
width_old = measure(FONTS / "W95FA.ttf", 1000)
unescape = lambda s: s.replace("\\n", "\n")
ui = {}
for line in (DATA / "ui.tsv").read_text("utf8").splitlines():
    english, translated = line.split("\t")
    ui[unescape(english)] = unescape(translated)
scenes = pickle.load(open(DUMP / "mb.pkl", "rb"))


def lines(text, size, width, room):
    """Word wrap: number of lines, and whether a single word is wider than the field."""
    n, too_wide = 0, False
    for line in re.sub(r"</?[a-z]+(=[^>]*)?>", "", text).split("\n"):
        n += 1
        used = 0
        for word in line.split(" "):
            w = width(word, size)
            if w > room * 1.01:
                too_wide = True
            if used and used + width(" ", size) + w > room:
                n += 1
                used = w
            else:
                used += (width(" ", size) if used else 0) + w
    return n, too_wide


seen = set()  # captions of the game, also as caption@parent object (RuLoc.Caption)
fit = {}  # translated caption -> [factor, one line, where the tightest field is]
for file in ["level0", "level1", "level2", "sharedassets0.assets", "sharedassets1.assets", "resources.assets"]:
    names, rects, rect_of = {}, {}, {}
    for o in UnityPy.load(str(GAME / file)).objects:
        if o.type.name == "GameObject":
            names[o.path_id] = o.read_typetree()["m_Name"]
        elif o.type.name in ("RectTransform", "Transform"):
            t = rects[o.path_id] = o.read_typetree()
            rect_of[t["m_GameObject"]["m_PathID"]] = o.path_id

    def size_of(p):
        t = rects.get(p)
        if not t or "m_SizeDelta" not in t or not t["m_Father"]["m_PathID"]:
            return 1920, 1080
        w, h = size_of(t["m_Father"]["m_PathID"])
        a, b, s = t["m_AnchorMin"], t["m_AnchorMax"], t["m_SizeDelta"]
        return w * (b["x"] - a["x"]) + s["x"], h * (b["y"] - a["y"]) + s["y"]

    def path_of(p):
        chain = []
        while p in rects:
            chain.append(names.get(rects[p]["m_GameObject"]["m_PathID"], "?"))
            p = rects[p]["m_Father"]["m_PathID"]
        return "/".join(reversed(chain[:4]))

    for (where, _), (kind, t) in scenes.items():
        english = t["m_text"].replace("\r", "").strip() if where == file and kind == "TextMeshProUGUI" else None
        if english is not None:
            parent = rects.get(rects[rect_of[t["m_GameObject"]["m_PathID"]]]["m_Father"]["m_PathID"])
            seen |= {english, f"{english}@{names[parent['m_GameObject']['m_PathID']]}" if parent else english}
        if english not in ui:
            continue
        text, size, rect = ui[english], t["m_fontSize"], rect_of[t["m_GameObject"]["m_PathID"]]
        w, h = size_of(rect)
        width_new = width_w95 if t["m_fontAsset"]["m_PathID"] == W95FA else width_other
        w -= t["m_margin"]["x"] + t["m_margin"]["z"]
        if w < 12:
            continue
        factor, one = 1, False
        if not t["m_TextWrappingMode"]:
            factor = min(1, w * .96 / max(width_new(x, size) for x in text.split("\n")))
        else:
            before, _ = lines(english, size, width_old, w)
            one = before == 1 and "\n" not in english and "\n" not in text and h < size * 2.3
            if one:
                factor = min(1, w * .95 / width_new(re.sub(r"</?[a-z]+(=[^>]*)?>", "", text), size))
            else:
                room = max(before, int(h / (size * 1.18)))
                while factor > .6:
                    after, too_wide = lines(text, size * factor, width_new, w)
                    if not too_wide and after * factor <= room + .05:
                        break
                    factor -= .02
        best = fit.setdefault(text, [1, True, ""])
        if factor < best[0]:
            best[0], best[2] = factor, "%s w%d h%d f%g" % (path_of(rect), w, h, size)
        best[1] = best[1] and one

if gone := [key for key in ui if "@" in key[1:] and key not in seen]:
    sys.exit(f"NOT IN THE GAME {gone}")

if (SRC / "fit.txt").exists():  # sizes corrected by eye: English|factor
    for line in (SRC / "fit.txt").read_text("utf8").splitlines():
        english, factor = line.split("|")
        fit[ui[unescape(english)]][0] = float(factor)

with (DATA / "fit.tsv").open("w", encoding="utf8", newline="\n") as f:
    for text, (factor, one, where) in fit.items():
        factor = round(factor - .004, 2) if factor < 1 else 1
        if factor < 1 or one:
            f.write("%s\t%.2f %d\n" % (text.replace("\n", "\\n"), factor, one))
        if factor < .75:
            print("small", factor, repr(text[:45]), where)
