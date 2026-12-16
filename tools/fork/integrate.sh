#!/usr/bin/env bash
# Merge agent branches into origin/main from the integration worktree, verify, push,
# and upload the ByteMatch report.  Stops on a merge conflict or a red build.
# Usage: tools/fork/integrate.sh [--continue] [branch ...]  (--continue keeps a hand-resolved merge)   default: main wt/a wt/b wt/c
set -euo pipefail
int="$(cd "$(dirname "$0")/../.." && pwd)"
[ "$(basename "$int")" = int ] || int="$(dirname "$int")/ie3ogres-wt/int"
cd "$int"
cont=0; [ "${1:-}" = --continue ] && { cont=1; shift; }
branches=("$@"); [ ${#branches[@]} -gt 0 ] || branches=(main wt/a wt/b wt/c)
git fetch -q origin
[ $cont = 1 ] || git checkout -q -B wt/int origin/main
for b in "${branches[@]}"; do
  if [ -n "$(git log --oneline HEAD.."$b" 2>/dev/null)" ]; then
    echo "merging $b: $(git log --oneline HEAD.."$b" | wc -l | tr -d ' ') commits"
    git merge -q --no-edit -m "integrate $b" "$b" || { echo "CONFLICT merging $b"; git status --short | grep '^UU\|^AA\|^DU\|^UD'; exit 2; }
  fi
done
if [ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" ]; then echo "nothing to integrate"; exit 0; fi
make 2>&1 | grep -E "^(Ok|Fail):" | tee /dev/stderr | grep -q "^Fail: *0" || { echo "BUILD NOT GREEN"; exit 3; }
tools/fork/check_names.sh origin/main || { echo "NAME/COMMENT CHECK FAILED"; exit 4; }
git push -q origin HEAD:main
python3 tools/fork/bytematch_report.py | tail -1
[ -f "$(dirname "$int")/../ie3ogres/.bytematch-token" ] && cp "$(dirname "$int")/../ie3ogres/.bytematch-token" .bytematch-token 2>/dev/null || true
python3 tools/fork/upload_report.py build/report.json | tail -1
