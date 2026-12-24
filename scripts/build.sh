#!/bin/bash
# Builds and checks the site for one host.   usage: scripts/build.sh [github|cloudflare]   (SITE_URL overrides the address)
set -euo pipefail
cd "$(dirname "$0")/.."; host="${1:-github}"
case "$host" in
  github) url="${SITE_URL:-https://groat.docs.jaypr.io/}" ;;
  cloudflare) url="${SITE_URL:-https://groat-docs.pages.dev/}" ;;
  *) echo "usage: scripts/build.sh [github|cloudflare]"; exit 1 ;;
esac
url="${url%/}/"; out="public/$host"; rm -rf "$out"
scripts/hugo.sh --minify --logLevel warn --panicOnWarning --baseURL "$url" --destination "$out"
python3 scripts/check.py "$out" "$url"
