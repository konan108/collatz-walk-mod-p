#!/usr/bin/env bash
# CI check: no sorry, admit, native_decide, own axioms, unsafe or opaque declarations in the Lean sources.
set -u
if grep -rnE '\b(sorry|admit|native_decide)\b|^\s*axiom\b|^\s*(unsafe|opaque)\b' --include='*.lean' research/; then
  echo "FAIL: forbidden construct in Lean sources"; exit 1
fi
echo "forbidden-construct check OK"
