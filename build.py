"""Builds the mod. Works the same on Windows and Linux; needs the packages of requirements.txt and the .NET SDK.

python build.py game                              takes everything needed out of the game; again after every update of the game
python build.py <language> [text|pictures|dll ..] builds one translation; without steps, all of them
python build.py release                           the zip players unpack, with every language in lang/
"""
import hashlib, io, os, shutil, subprocess, sys, urllib.request, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "common"))
from paths import FONTS, GAME, MANAGED, DUMP, WORK

MOD, PATCHED, BEPINEX = WORK / "mod", WORK / "patched", WORK / "bepinex"
CORE = BEPINEX / "BepInEx" / "core"
BEPINEX_VERSION = "5.4.23.6"
BEPINEX_SHA256 = "6c57a714a892efb4e9e1fef63d608a3391f30ec984031c465404e4ee381a0755"
SYSTEM = [MANAGED / f"{name}.dll" for name in ("mscorlib", "netstandard", "System", "System.Core")]
UNITY = [MANAGED / f"{name}.dll" for name in (
    "UnityEngine", "UnityEngine.CoreModule", "UnityEngine.ImageConversionModule", "UnityEngine.TextCoreFontEngineModule", "UnityEngine.TextCoreTextEngineModule",
    "UnityEngine.TextRenderingModule", "UnityEngine.UI", "UnityEngine.UIModule", "Unity.TextMeshPro")]
CECIL = [CORE / "Mono.Cecil.dll", CORE / "Mono.Cecil.Rocks.dll"]


def run(*command, **env):
    print(">", *(Path(c).name for c in command[1:3]), flush=True)
    result = subprocess.run([str(c) for c in command], cwd=ROOT, env={**os.environ, **env})
    if result.returncode:
        sys.exit(f"failed: {Path(command[1]).name}")


def remove(folder):
    """A file that is open in another program stops the build: old results must not stay."""
    if folder.exists():
        shutil.rmtree(folder)


def python(script, language=""):
    run(sys.executable, script, DD_LANG=language, DD_WORK=str(WORK), DD_GAME=str(GAME), PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1",
        PYTHONPATH=os.pathsep.join(str(ROOT / folder) for folder in ("common", f"lang/{language}/src")))


def compile_cs(source, target, references):
    sdk = shutil.which("dotnet") and subprocess.run(["dotnet", "--list-sdks"], capture_output=True, text=True, check=True).stdout.strip().splitlines()
    if not sdk:
        sys.exit("the .NET SDK is not installed")
    version, folder = sdk[-1].split(" ", 1)
    run("dotnet", Path(folder.strip("[]")) / version / "Roslyn/bincore/csc.dll", "-nologo", "-deterministic", "-optimize", "-nostdlib", "-noconfig",
        "-nowarn:CS1701,CS1702,CS0618", "-target:" + ("exe" if target.suffix == ".exe" else "library"), f"-out:{target}",
        *(f"-r:{dll}" for dll in SYSTEM + references), ROOT / source)


def run_exe(exe, *arguments):
    """The programs run on .NET, next to the DLLs they use."""
    for dll in CECIL:
        shutil.copy(dll, MOD)
    config = MOD / "runtimeconfig.json"
    config.write_text('{"runtimeOptions": {"framework": {"name": "Microsoft.NETCore.App", "version": "8.0.0"}, "rollForward": "LatestMajor"}}')
    run("dotnet", "exec", "--runtimeconfig", config, exe, *arguments)


def bepinex():
    """BepInEx 5 for 64-bit Windows games, one pinned version."""
    mark = BEPINEX / ".version"
    if mark.exists() and mark.read_text().strip() == BEPINEX_VERSION:
        return
    remove(BEPINEX)
    data = urllib.request.urlopen(f"https://github.com/BepInEx/BepInEx/releases/download/v{BEPINEX_VERSION}/BepInEx_win_x64_{BEPINEX_VERSION}.zip").read()
    if hashlib.sha256(data).hexdigest() != BEPINEX_SHA256:
        sys.exit("BepInEx: wrong checksum")
    zipfile.ZipFile(io.BytesIO(data)).extractall(BEPINEX)
    mark.write_text(BEPINEX_VERSION)


def game():
    python("tools/extract.py")
    bepinex()
    MOD.mkdir(exist_ok=True)
    compile_cs("tools/strs.cs", MOD / "strs.exe", CECIL)
    run_exe(MOD / "strs.exe", MANAGED / "Scripts.dll", DUMP / "strs.tsv")


# old results go first: a caption or picture that is gone must not stay in the mod
def text(language):
    remove(ROOT / "lang" / language / "data/texts")
    for script in ("conv", "texts", "fit"):
        python(f"common/{script}.py", language)


def pictures(language):
    source = f"lang/{language}/src"
    remove(ROOT / "lang" / language / "data/images")
    remove(WORK / "siteout" / language)
    for script in (f"{source}/book.py", f"{source}/evidence.py", "common/sites.py", f"{source}/docs.py", "common/pack.py"):
        python(script, language)


def dll(language):
    bepinex()
    MOD.mkdir(exist_ok=True)
    PATCHED.mkdir(exist_ok=True)
    compile_cs("common/RuLoc.cs", MOD / "RuLoc.dll", UNITY)
    compile_cs("common/Patch.cs", MOD / "Patcher.dll", CECIL)
    # test: patch the original DLLs; the patch is the same for every language
    compile_cs("tests/PatchTest.cs", MOD / "PatchTest.exe", [CECIL[0], MOD / "Patcher.dll"])
    for folder in (ROOT / "lang").iterdir():
        (MOD / folder.name).mkdir(exist_ok=True)
        shutil.copy(folder / "data/code.tsv", MOD / folder.name)
    run_exe(MOD / "PatchTest.exe", MANAGED, PATCHED)


def release():
    root = WORK / "release"
    mod = root / "BepInEx/patchers/DatabaseDetectiveLoc"
    remove(root)
    shutil.copytree(BEPINEX, root, ignore=shutil.ignore_patterns(".version", "changelog.txt", "*.xml"))
    shutil.copytree(FONTS / "game", mod / "fonts")
    shutil.copytree(ROOT / "licenses", mod / "licenses")
    for name in ("RuLoc.dll", "Patcher.dll"):
        shutil.copy(MOD / name, mod)
    for language in (ROOT / "lang").iterdir():
        shutil.copytree(language / "data", mod / language.name)
    for file in (ROOT / "release").iterdir():
        (root / file.name).write_bytes(file.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))  # cmd.exe needs CRLF
    # nothing of the game may be inside
    for file in root.rglob("*.dll"):
        if (MANAGED / file.name).exists() and not file.name.startswith("Mono.Cecil"):
            sys.exit(f"{file.name} belongs to the game")
    print(shutil.make_archive(str(WORK / "Database_Detective_translation"), "zip", root))


STEPS = {"text": text, "pictures": pictures, "dll": dll}
if len(sys.argv) < 2:
    sys.exit(__doc__)
if os.name == "nt" and not f"{ROOT}{WORK}".isascii():
    sys.exit("OpenCV cannot open files in folders with non-Latin names: move the project and DD_WORK")
target, steps = sys.argv[1], sys.argv[2:] or list(STEPS)
if target in ("game", "release"):
    globals()[target]()
elif (ROOT / "lang" / target / "src").is_dir() and set(steps) <= set(STEPS):
    for step in steps:
        STEPS[step](target)
else:
    sys.exit(__doc__)
