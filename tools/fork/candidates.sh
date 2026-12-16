#!/usr/bin/env bash
# Rank asm TUs still in the build by function count (smallest first).
# Columns: arm_funcs thumb_funcs lines file | sections
cd "$(dirname "$0")/../.."
grep -o "'[^']*\.s'" asm/meson.build | tr -d "'" | while read -r f; do
  n=$(grep -c arm_func_start "asm/$f"); t=$(grep -c thumb_func_start "asm/$f"); l=$(wc -l < "asm/$f")
  secs=$(grep -E "^\s*\.(text|data|rodata|bss|section)" "asm/$f" | sort -u | tr -d '\t' | tr '\n' ' ')
  echo "$n $t $l $f | $secs"
done | sort -n | awk '$1+$2>0' | grep -v "^1 0 .* init/" | head -"${1:-40}"
