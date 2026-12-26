#!/bin/bash
# release.sh: the zip players unpack into the game folder, with every language in lang/. Run build.sh for each of them first.
set -euo pipefail
cd "$(dirname "$0")/.."
export DD_WORK=${DD_WORK:-$PWD/work}
root=$DD_WORK/release mod=$DD_WORK/release/BepInEx/patchers/DatabaseDetectiveLoc
rm -rf "$root"; mkdir -p "$mod/licenses"
cp -r "$DD_WORK/bepinex/." "$root/"; rm "$root/.version" "$root/changelog.txt" "$root"/BepInEx/core/*.xml
cp "$DD_WORK/mod/RuLoc.dll" "$DD_WORK/mod/Patcher.dll" "$mod/"
cp -r fonts/game "$mod/fonts"
cp licenses/BepInEx.txt licenses/UnityDoorstop.txt licenses/fonts.txt "$mod/licenses/"
for language in lang/*; do cp -r "$language/data" "$mod/${language#lang/}"; done
for f in release/*; do sed 's/\r$//; s/$/\r/' "$f" > "$root/$(basename "$f")"; done # cmd.exe needs CRLF
# nothing of the game may be inside
for dll in $(cd "$root" && find . -name '*.dll' -printf '%f\n'); do
  case $dll in Mono.Cecil*) ;; *) [ ! -e "$DD_WORK/managed/$dll" ] || { echo "$dll belongs to the game"; exit 1; } ;; esac
done
# Python marks the Russian file names as UTF-8, zip does not
python3 -c 'import shutil, sys; shutil.make_archive(*sys.argv[1:])' "$DD_WORK/Database_Detective_translation" zip "$root"
ls -l "$DD_WORK/Database_Detective_translation.zip"
