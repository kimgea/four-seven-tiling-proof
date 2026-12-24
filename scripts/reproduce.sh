#!/usr/bin/env bash
# Offline checks. The larger discovery search is opt-in.
set -euo pipefail
cd "$(dirname "$0")/.."
ulimit -t 90
ulimit -v 1048576
export PYTHONDONTWRITEBYTECODE=1
python3 scripts/verify.py
python3 scripts/audit.py
python3 scripts/read_note.py | cmp - docs/pairs.txt
python3 scripts/construction.py | cmp - docs/pairs.txt
python3 scripts/audit.py --weights | cmp - docs/weights.txt
python3 scripts/figure.py < docs/pairs.txt | cmp - docs/plate.svg
python3 scripts/mosaic.py < docs/pairs.txt | cmp - docs/mosaic.svg
python3 scripts/test_certificate.py
if [[ ${1-} == --search ]]; then
    tmp=$(mktemp -d)
    trap 'rm -rf -- "$tmp"' EXIT
    gcc -Wall -Wextra -O3 scripts/open.c -o "$tmp/open"
    timeout 90 "$tmp/open" +47 =150 | python3 scripts/pair.py | cmp - docs/pairs.txt
fi
echo "All requested certificate checks passed."
