"""Every path the scripts use. DD_LANG picks the language, DD_WORK holds the files taken from the game."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANG = os.environ.get("DD_LANG", "uk")
WORK = Path(os.environ.get("DD_WORK", ROOT / "work")).resolve()
GAME = Path(os.environ.get("DD_GAME", WORK / "copOS_Data")).resolve()  # the game's data folder

CHROMIUM = {"args": ["--disable-lcd-text"]}  # Windows would give letters coloured edges

SRC = ROOT / "lang" / LANG / "src"
DATA = ROOT / "lang" / LANG / "data"
IMAGES = DATA / "images"
FONTS = ROOT / "fonts"

MANAGED = WORK / "managed"  # original DLLs
DUMP = WORK / "out"  # texts and scene data (tools/extract.py)
ART = WORK / "art"  # original book, evidence and warrant pictures
SITE = WORK / "site"  # original web site pictures and index.txt
DRAWN = WORK / "siteout" / LANG  # redrawn web site pictures, before pack.py
