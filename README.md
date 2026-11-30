# collatz-walk-mod-p

Mixing time and cutoff of the coupled affine Collatz walk modulo a prime.

The walk on Z/pZ applies x -> x/2 with probability 1-gamma and x -> (3x+1)/2 with probability gamma. It is the
two-branch affine process behind the Böhm–Sontacchi numerators of Collatz cycles. This repository holds the
research brief, the exact census, the finite Lean 4 pieces and the written analysis.

The results do not prove or exclude anything about Collatz cycles. They concern the mixing of the walk on
typical primes and the all-primes upper bound; the divisors 2^L - 3^k that matter for cycles form a thin set
that the "almost all primes" statements do not control.

## Contents

| Path | Content |
|---|---|
| `research/FORSCHUNGSAUFTRAG_WALK_MOD_P.md` | research brief: conjecture, related work, work packages (German) |
| `research/PRUEFAUFTRAG_WALK_V1.md` | review brief for independent verification of the walk paper (German) |
| `research/walk_mod_p/pruef_walk_v1.py` | numerical cross-check of Lemmas 1–3, Proposition 4, inequality (1), fixed-weight bound; output in `verification/walk_pruef_vorabmessung.txt` |
| `research/WALK_MOD_P_ERGEBNIS.md` | results with quantifiers and written proofs (German) |
| `research/walk_mod_p/` | census programs (`census_fast.cpp`, Python checks), exploratory scripts |
| `research/walk_mod_p/lean/` | Lean 4 package `WalkModP`; depends on CollatzLean (rStation 245, commit `e347290`) |
| `verification/` | census of all 78,496 primes 5..10^6, edge profiles, axiom report |
| `papers/README.md` | table of papers and the commit each one cites |
| `scripts/`, `.githooks/` | repository checks used by CI and by the pre-push hook |

## Lean

Lean `leanprover/lean4:v4.37.0-rc1`, Mathlib as pinned by CollatzLean.

```
cd research/walk_mod_p/lean
lake exe cache get
lake build
lake env lean AxiomReport.lean
```

Formalized: the finite lower bound `entropy_lower`, the slice mass and the injectivity of beta on a fixed
weight. Not formalized: the Fourier/large-sieve estimates and the mixing-time bounds; these exist as written
proofs only. CI checks that no `sorry`, `admit`, `native_decide` or own axiom occurs and that the axiom report
lists only `propext`, `Classical.choice`, `Quot.sound`.

## Census

```
g++ -O3 -march=native -fopenmp -std=c++17 research/walk_mod_p/census_fast.cpp -o /tmp/walkcensus
OMP_NUM_THREADS=8 /tmp/walkcensus 1000000 0.6309297535714574 > verification/walk80_census.csv
python3 research/walk_mod_p/check_census.py
```

All numbers are floating-point illustrations; no proof depends on them.

## Working in this repository

After cloning run `bash scripts/install_hooks.sh`. The pre-push hook refuses commits whose author or committer
is not `konan108` with a GitHub noreply address, refuses annotated tags, and refuses commit messages with
private mail addresses. Do not merge through the web interface.

## Licence

Code: MIT (`LICENSE-MIT.txt`). Text and data: CC BY 4.0 (`LICENSE-CC-BY-4.0.txt`).
