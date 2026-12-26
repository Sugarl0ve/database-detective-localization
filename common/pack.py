"""Redrawn web site pictures -> data/images, plus dups.tsv for pictures that share a name and size."""
import collections, shutil, sys
import cv2, numpy as np
from paths import ART, DATA, DRAWN, IMAGES, SITE


def fingerprint(texture):
    """16x8 averages of alpha, then of brightness; RuLoc.Pick computes the same from the game's texture."""
    im = cv2.imread(str(SITE / f"{texture}.png"), cv2.IMREAD_UNCHANGED).astype(float)
    if im.ndim == 2:
        im = np.dstack([im] * 3)
    if im.shape[2] == 3:
        im = np.dstack([im, np.full(im.shape[:2], 255.0)])
    alpha = im[:, :, 3]
    h, w = alpha.shape
    cells = [layer[h * j // 8:h * (j + 1) // 8, w * i // 16:w * (i + 1) // 16].mean()
             for layer in (alpha, im[:, :, :3].mean(2) * alpha / 255) for j in range(8) for i in range(16)]
    return "".join("%02x" % min(255, int(round(v))) for v in cells)


groups = collections.defaultdict(list)
for line in (SITE / "index.txt").read_text("utf8").splitlines():
    texture, path, size = line.split("\t")
    groups[f"{path.rsplit('/', 1)[-1]}@{size}"].append(texture)

taken = set()  # names of evidence, warrant and manual pictures, drawn by book.py and evidence.py
for f in ART.glob("*__*.png"):
    im = cv2.imread(str(f), cv2.IMREAD_UNCHANGED)
    taken.add(f"{f.stem.rsplit('__', 1)[1]}@{im.shape[1]}x{im.shape[0]}".lower())

copied, dups = 0, []
for name, textures in groups.items():
    files = [name] if len(textures) == 1 else [f"{name}~{i}" for i in range(len(textures))]
    translated = []
    for texture, file in zip(textures, files):
        drawn, target = DRAWN / f"{texture}.png", IMAGES / f"{file}.png"
        if drawn.exists():
            shutil.copy(drawn, target)
            copied += 1
        translated.append(target.exists())
    if not any(translated):
        continue
    if name.lower() in taken:
        sys.exit(f"{name} is also an evidence picture: RuLoc cannot tell them apart")
    if len(textures) > 1:
        dups += [f"{name}\t{file if ok else '-'}\t{fingerprint(texture)}"
                 for texture, file, ok in zip(textures, files, translated)]
(DATA / "dups.tsv").write_text("\n".join(dups) + "\n", encoding="utf8", newline="\n")
print(copied, "pictures copied,", len(dups), "rows in dups.tsv")
