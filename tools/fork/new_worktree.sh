#!/usr/bin/env bash
# Create a parallel decomp worktree on branch wt/<name> from origin/main, sharing the
# gitignored toolchain, SDK headers, venv and baseline with the main checkout.
# Usage: tools/fork/new_worktree.sh <name>   ->  ../ie3ogres-wt/<name>
set -euo pipefail
main="$(cd "$(dirname "$0")/../.." && pwd)"
name="$1"
wt="$(dirname "$main")/ie3ogres-wt/$name"
git -C "$main" fetch -q origin
git -C "$main" worktree add -q -B "wt/$name" "$wt" origin/main
for p in .venv baseline tools/metroskrew subprojects/meson-1.10.0 subprojects/dsprot-1.28 subprojects/nitrorom \
         lib/TwlSDK/include lib/TwlSystem/include lib/TwlWiFi/include lib/TwlDWC_dl/include; do
  [ -e "$main/$p" ] && ln -sfn "$main/$p" "$wt/$p"
done
echo "$wt"
