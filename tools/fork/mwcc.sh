#!/usr/bin/env bash
# Compile a scratch C++ file with the exact project flags.
# Usage: tools/fork/mwcc.sh <input.cpp> <output.o> [extra mwcc flags...]
set -euo pipefail
root="$(cd "$(dirname "$0")/../.." && pwd)"
in="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
out="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"
shift 2
cmd=$(python3 - "$root" <<'PY'
import json, sys, shlex
root = sys.argv[1]
for e in json.load(open(f"{root}/build/compile_commands.json")):
    if e["file"].endswith("src/CScreenManager.cpp"):
        a = shlex.split(e["command"])
        i = a.index("-o"); del a[i:i+2]
        a = [x for x in a if x not in ("-c", "-gccdep", "-MD") and not x.endswith("CScreenManager.cpp")]
        print(shlex.join(a))
PY
)
cd "$root/build"
eval "$cmd" "$@" -o "$out" -c "$in" 2>&1 | grep -v -E "^\s*(vendorID|deviceID|pipelineCacheUUID|GPU|Metal|supports|Read-Write|VK_|\[mvk-info\])" || true
test -f "$out"
