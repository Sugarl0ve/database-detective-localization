"""Translated text files of the game, stored under the hash of their English original (RuLoc.Asset)."""
import re
import msgs, names
from paths import DATA, DUMP

OUT = DATA / "texts"
OUT.mkdir(parents=True, exist_ok=True)


def fnv(s):
    """Must match RuLoc.Hash: FNV-1a over UTF-16 code units."""
    h = 14695981039346656037
    b = s.replace("\r", "").strip().encode("utf-16-le")
    for i in range(0, len(b), 2):
        h = ((h ^ (b[i] | b[i + 1] << 8)) * 1099511628211) & (2**64 - 1)
    return "%016x" % h


assert fnv(" Aж\r\n") == fnv("Aж") == "090c9007b5a8046e"  # value computed by RuLoc.Hash


def original(name):
    return (DUMP / "ta" / f"{name}.txt").open(encoding="utf8", newline="").read()


def put(name, translated):
    (OUT / f"{fnv(original(name))}.txt").write_text(translated, encoding="utf8", newline="\n")


def rows(name, translations):
    """The lines of an original table next to their translations."""
    lines = original(name).replace("\r", "").split("\n")
    assert len(lines) == len(translations), (name, len(lines), len(translations))
    assert not any(";" in t for t in translations), name
    return zip(lines, translations)


def same_marks(a, b):
    if any(a.count(mark) != b.count(mark) for mark in ("\\n", "<i>")):
        print("CHECK line breaks or italics:", a[:70])


def hints(name, first, rest):
    """A hint line is case;step;number;text."""
    known = dict(first)
    for line in rest.strip().split("\n"):
        key, text = line.split("|", 1)
        known[key] = text
    lines = original(name).split("\n")
    for i, line in enumerate(lines):
        if not line.strip():
            continue
        key = ";".join(line.split(";")[:3])
        assert key in known, (name, "not translated", key)
        assert ";" not in known[key], (name, key)
        lines[i] = f"{key};{known.pop(key)}"
        same_marks(line, lines[i])
    assert not known, (name, "no such hint", list(known))
    put(name, "\n".join(lines))


for key, text in msgs.M.items():
    put("text__messages__" + key, text)
put("text__transcripts__4__testimony", msgs.TESTIMONY)
hints("text__names__hints", msgs.HINTS_1_2, msgs.HINTS)
hints("text__names__query-hints", msgs.QUERY_HINTS_1_2, msgs.QUERY_HINTS)

out = []
for line, text in rows("text__names__profiles", names.PROFILES):
    c = line.split(";")
    assert len(c) == 6, c
    first, last = text.split("|")
    out.append(";".join([c[0], first, *c[2:-1], last]))
put("text__names__profiles", "\n".join(out))

out = []
for line, text in rows("text__names__broker-traders", names.TRADERS):
    out.append(line if text == "*" else ";".join(line.split(";")[:2] + [text]))
put("text__names__broker-traders", "\n".join(out))

out = []
for line, text in rows("text__names__player_descriptions", names.PLAYERS):
    assert "'" not in text, text
    same_marks(line, text)
    out.append(line.split(";")[0] + ";" + text)
put("text__names__player_descriptions", "\n".join(out))

parts = re.split(r"\r?\n\r?\n", original("text__names__subtitle").strip())
assert len(parts) == len(msgs.SUBTITLES)
put("text__names__subtitle", "\n\n".join(
    "\n".join(part.replace("\r", "").split("\n")[:2] + [text]) for part, text in zip(parts, msgs.SUBTITLES)) + "\n")
print(len(list(OUT.iterdir())), "texts")
