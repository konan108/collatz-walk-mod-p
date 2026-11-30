#!/usr/bin/env bash
# CI check: every line of the axiom report must list only propext, Classical.choice, Quot.sound
# (or no axioms), and the report must contain as many lines as AxiomReport.lean has #print axioms.
set -u
report=$1
expected=$(grep -c '^#print axioms' research/walk_mod_p/lean/AxiomReport.lean)
found=$(grep -c "depends on axioms\|does not depend on any axioms" "$report")
if [ "$expected" -ne "$found" ]; then
  echo "FAIL: expected $expected axiom lines, found $found"; exit 1
fi
bad=$(grep "depends on axioms" "$report" | grep -vE 'depends on axioms: \[(propext|Classical\.choice|Quot\.sound)(, (propext|Classical\.choice|Quot\.sound))*\]$' || true)
if [ -n "$bad" ]; then
  echo "FAIL: non-standard axioms:"; echo "$bad"; exit 1
fi
echo "axiom report OK ($found entries, standard axioms only)"
