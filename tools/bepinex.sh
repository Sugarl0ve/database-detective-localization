#!/bin/bash
# bepinex.sh <folder>: BepInEx 5 for 64-bit Windows games, one pinned version
set -euo pipefail
VERSION=5.4.23.6
SHA256=6c57a714a892efb4e9e1fef63d608a3391f30ec984031c465404e4ee381a0755
[ "$(cat "$1/.version" 2>/dev/null)" = $VERSION ] && exit
rm -rf "$1"; mkdir -p "$1"
curl -fsSL -o "$1/b.zip" "https://github.com/BepInEx/BepInEx/releases/download/v$VERSION/BepInEx_win_x64_$VERSION.zip"
echo "$SHA256  $1/b.zip" | sha256sum -c --quiet
unzip -q "$1/b.zip" -d "$1"; rm "$1/b.zip"
echo $VERSION > "$1/.version"
