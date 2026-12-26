"""Takes everything the scripts need out of the game: DD_GAME (copOS_Data) -> DD_WORK. Run it again after a game update.

Needs UnityPy, TypeTreeGeneratorAPI and Pillow. strs.tsv (strings in the code) comes from tools/strs.cs.
"""
import json, pickle, shutil, sys
from pathlib import Path
import UnityPy
from UnityPy.helpers.TypeTreeGenerator import TypeTreeGenerator

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "common"))
from paths import ART, DUMP, GAME, MANAGED, SITE

for folder in (ART, DUMP / "ta", MANAGED, SITE):
    folder.mkdir(parents=True, exist_ok=True)


def original_dlls():
    """Patched DLLs mention RuLoc: taking them for originals would patch them twice."""
    for dll in (GAME / "Managed").glob("*.dll"):
        if dll.name == "RuLoc.dll":
            continue
        if b"RuLoc" in dll.read_bytes():
            sys.exit(f"{dll.name} is patched: switch the translation off first")
        shutil.copy(dll, MANAGED)


def scene_data():
    generator = TypeTreeGenerator("6000.5.5f1")
    generator.load_local_dll_folder(str(MANAGED))
    data = {}
    for file in ["level0", "level1", "level2", "sharedassets0.assets", "sharedassets1.assets", "sharedassets2.assets", "resources.assets"]:
        env = UnityPy.load(str(GAME / "globalgamemanagers.assets"), str(GAME / file))
        env.typetree_generator = generator
        for o in env.objects:
            if o.assets_file.name != file or o.type.name != "MonoBehaviour":
                continue
            try:
                kind = o.parse_monobehaviour_head().m_Script.read().m_ClassName
                data[file, o.path_id] = kind, o.read_typetree()
            except Exception as e:
                print("skipped", file, o.path_id, repr(e)[:80])
    with open(DUMP / "mb.pkl", "wb") as f:
        pickle.dump(data, f)
    captions = {t.get("m_text", t.get("m_Text")): 0 for kind, t in data.values() if kind in ("TextMeshProUGUI", "TextMeshPro", "Text")}
    (DUMP / "ui.json").write_text(json.dumps(list(captions), ensure_ascii=False, indent=0), encoding="utf8")
    print(len(data), "components,", len(captions), "captions")


def resources():
    """Text files and pictures. Picture names: art/evidence__1__clues__victim.png, site/<path id>.png + index.txt."""
    env = UnityPy.load(str(GAME / "globalgamemanagers"), str(GAME / "resources.assets"))
    paths = {}
    for o in env.objects:
        if o.type.name == "ResourceManager":
            for path, target in o.read_typetree()["m_Container"]:
                paths[target["m_PathID"]] = path
    index = []
    for o in env.objects:
        path = paths.get(o.path_id, "")
        if o.assets_file.name != "resources.assets":
            continue
        if o.type.name == "TextAsset" and path:
            with open(DUMP / "ta" / f"{path.replace('/', '__')}.txt", "w", encoding="utf8", errors="surrogateescape") as f:
                f.write(o.read().m_Script)
        elif o.type.name == "Texture2D" and path.startswith(("images/book/", "images/evidence/", "images/arrest warrants/")):
            o.read().image.save(ART / f"{path[len('images/'):].replace('/', '__')}.png")
        elif o.type.name == "Texture2D" and path.startswith("images/website ui/"):
            picture = o.read()
            picture.image.save(SITE / f"{o.path_id}.png")
            index.append(f"{o.path_id}\t{path[len('images/website ui/'):]}\t{picture.m_Width}x{picture.m_Height}")
    (SITE / "index.txt").write_text("\n".join(index) + "\n", encoding="utf8")
    print(len(index), "web site pictures")


original_dlls()
scene_data()
resources()
