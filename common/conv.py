"""Translator files (English|Translation) -> the .tsv tables RuLoc reads."""
import json, re, sys
from paths import DATA, DUMP, SRC

TABLES = {
    "code": ["code.txt", "code2.txt"],  # strings inside the game's code
    "ui": ["ui.txt", "web1.txt", "web2.txt", "web3.txt"],  # captions stored in scenes and prefabs
    "names": ["names.txt"],  # evidence file names, put together by the game at run time
}
ORIGINALS = {
    "code": {line.rstrip("\n").split("\t", 2)[2] for line in (DUMP / "strs.tsv").open(encoding="utf8")},
    "ui": {s.replace("\r", "").strip().replace("\n", "\\n") for s in json.loads((DUMP / "ui.json").read_text("utf8"))}
    | {"good", "bad", "Strong", "Medium", "None", "Log Off"},  # drop-down options
}


def tags(s):
    return sorted(re.findall(r"</?[a-z]+>", s))


problems = 0
for table, files in TABLES.items():
    out = []
    for name in files:
        for line in (SRC / name).read_text("utf8").splitlines():
            if not line:
                continue
            english, translated = line.split("|", 1)
            if table in ORIGINALS and english not in ORIGINALS[table] and english.split("@")[0] not in ORIGINALS[table]:  # caption@parent object, see RuLoc.Caption
                print("NOT IN THE GAME", name, repr(english))
                problems += 1
            if tags(english) != tags(translated):
                print("TAGS DIFFER", name, english[:60])
                problems += 1
            out.append(f"{english}\t{translated}")
    (DATA / f"{table}.tsv").write_text("\n".join(out) + "\n", encoding="utf8", newline="\n")
    print(table, len(out))
sys.exit(problems > 0)
