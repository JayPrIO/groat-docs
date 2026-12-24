#!/bin/bash
# Runs Hugo, the site builder. Fetches the pinned version into .tools/ the first time.   usage: scripts/hugo.sh [hugo arguments]
set -euo pipefail
cd "$(dirname "$0")/.."; v=0.173.0; dir=".tools/hugo-$v"
if [ ! -x "$dir/hugo" ]; then
  case "$(uname -s)" in
    Darwin) file="hugo_${v}_darwin-universal.pkg"; sha=8050f4a6eeb88ce20849ceefcf8888cfc490ea3cbef27531de43aa5d7f054539 ;;
    *) file="hugo_${v}_linux-amd64.tar.gz"; sha=9fbb26f0856f77526827852818a34afd336b7739cbb48a9780177741dd596f22 ;;
  esac
  rm -rf "$dir" .tools/get; mkdir -p "$dir" .tools/get
  curl -fsSL --retry 3 "https://github.com/gohugoio/hugo/releases/download/v$v/$file" -o ".tools/get/$file"
  echo "$sha  .tools/get/$file" | shasum -a 256 -c - > /dev/null
  if [ "${file##*.}" = pkg ]; then pkgutil --expand-full ".tools/get/$file" .tools/get/pkg; else tar -xzf ".tools/get/$file" -C .tools/get; fi
  cp "$(find .tools/get -type f -name hugo | head -1)" "$dir/hugo"; chmod +x "$dir/hugo"; rm -rf .tools/get
fi
exec "$dir/hugo" "$@"
