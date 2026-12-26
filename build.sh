#!/bin/bash
# build.sh <language> [text|pictures|dll ...]: builds one translation; without steps, all of them.
# Needs DD_WORK (see README): the files taken from the game. DD_GAME is only needed for "text".
set -euo pipefail
cd "$(dirname "$0")"
export DD_LANG=${1:?language, for example ru}; shift
export DD_WORK=${DD_WORK:-$PWD/work}
S=lang/$DD_LANG/src
export PYTHONPATH=common:$S PYTHONDONTWRITEBYTECODE=1

# old results go first: a caption or picture that is gone must not stay in the mod
text() { rm -rf "lang/$DD_LANG/data/texts"; python3 common/conv.py; python3 common/texts.py; python3 common/fit.py; }
pictures() { rm -rf "lang/$DD_LANG/data/images" "$DD_WORK/siteout/$DD_LANG"; python3 "$S/book.py"; python3 "$S/evidence.py"; python3 common/sites.py; python3 "$S/docs.py"; python3 common/pack.py; }
dll() {
  local mod=$DD_WORK/mod game=$DD_WORK/managed core=$DD_WORK/bepinex/BepInEx/core refs=() base=()
  mkdir -p "$mod" "$DD_WORK/patched"
  tools/bepinex.sh "$DD_WORK/bepinex"
  for f in mscorlib netstandard System System.Core; do base+=("-r:$game/$f.dll"); done
  for f in UnityEngine UnityEngine.CoreModule UnityEngine.ImageConversionModule UnityEngine.TextCoreFontEngineModule UnityEngine.TextCoreTextEngineModule \
           UnityEngine.TextRenderingModule UnityEngine.UI UnityEngine.UIModule Unity.TextMeshPro; do refs+=("-r:$game/$f.dll"); done
  local options=(-nostdlib -noconfig -nowarn:CS1701,CS1702,CS0618)
  tools/csc.sh -target:library "${options[@]}" -out:"$mod/RuLoc.dll" "${base[@]}" "${refs[@]}" common/RuLoc.cs
  tools/csc.sh -target:library "${options[@]}" -out:"$mod/Patcher.dll" "${base[@]}" -r:"$core/Mono.Cecil.dll" -r:"$core/Mono.Cecil.Rocks.dll" common/Patch.cs
  # test: patch the original DLLs with this language
  tools/csc.sh "${options[@]}" -out:"$mod/PatchTest.exe" "${base[@]}" -r:"$core/Mono.Cecil.dll" -r:"$mod/Patcher.dll" tests/PatchTest.cs
  rm -rf "${mod:?}/$DD_LANG"; mkdir "$mod/$DD_LANG"; cp "lang/$DD_LANG/data/code.tsv" "$mod/$DD_LANG/"; echo "$DD_LANG" > "$mod/language.txt"
  MONO_PATH=$core mono "$mod/PatchTest.exe" "$game" "$DD_WORK/patched"
}
[ $# -gt 0 ] || set -- text pictures dll
for step; do $step; done
