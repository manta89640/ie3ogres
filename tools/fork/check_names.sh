#!/usr/bin/env bash
# Fail if lines added in src/ or include/ (since REV, default: the fork point) contain
# generic address-based names: FUN_xxx, unk_xxx / unkXX fields, UnkStruct_xxx, vFUN_xx,
# ovNNN_xxxxxxxx labels, init_varN, padXX, or comment blocks over 2 lines. Usage: tools/fork/check_names.sh [REV]
cd "$(dirname "$0")/../.."
rev="${1:-faade08d}"
pat='\b(FUN_[0-9a-zA-Z_]+|unk_?[0-9A-Fa-f]+[A-Za-z0-9_]*|UnkStruct_[A-Za-z0-9_]+|vFUN_[0-9A-Fa-f]+|ov[0-9]+_[0-9A-Fa-f]{8}|init_var[0-9]+|pad[0-9A-Fa-f]+)\b'
hits=$( { git diff "$rev" -U0 -- src include; git diff --cached -U0 -- src include; } | grep -E '^\+[^+]' | grep -E "$pat" | sort -u)
status=0
if [ -n "$hits" ]; then
  echo "address-based names in added lines:"; echo "$hits" | grep -oE "$pat" | sort | uniq -c | sort -rn | head -40
  status=1
else
  echo "names OK"
fi
# Comments: at most 2 lines per comment block in changed src/include files.
files=$(git diff --name-only "$rev" -- src include; git diff --cached --name-only -- src include)
long=$(for f in $(echo "$files" | sort -u); do [ -f "$f" ] && LC_ALL=C awk -v f="$f" '
  /^[ \t]*\/\// { run++; if (run == 3) print f ":" NR; next }
  { run = 0 }
  /\/\*/ && !/\*\// { start = NR; inblk = 1 }
  inblk && /\*\// { if (NR - start + 1 > 2) print f ":" start; inblk = 0 }
' "$f"; done)
if [ -n "$long" ]; then
  echo "comment blocks longer than 2 lines:"; echo "$long" | head -40
  status=1
else
  echo "comments OK"
fi
exit $status
