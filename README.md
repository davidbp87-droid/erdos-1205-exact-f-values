# Erdős problem #1205 — exact values F(x) for 1 ≤ x ≤ 71

## Claim (finite, exact)
For integer x ≥ 1, F(x) is the maximum, over choices of one residue class
a_n mod n for each 1 ≤ n ≤ x, of the minimum over 1 ≤ m ≤ x of the number of
chosen classes containing m. We compute exactly:

- F(1) = F(2) = 1
- F(x) = 2 for 3 ≤ x ≤ 9
- F(x) = 3 for 10 ≤ x ≤ 26
- F(x) = 4 for 27 ≤ x ≤ 71

Full table with witnesses: `data/table.json`, `data/table.csv`.

## Prior work / honesty
This problem is **not untouched and not open in substance**: F(x) ~ log x is
elementary (pigeonhole upper bound, probabilistic lower bound; see
erdosproblems.com/1205) and a Lean formalisation is recorded
(Erdős Problem a Day problem page, "Solved (Lean)", database updated
2026-11-28). No exact-value table for F(x) was located in searches on
2026-12-26 of OEIS (no sequence found for this quantity), Zenodo/DataCite,
Erdős Problem a Day submissions, or December 2026 claims. That is a search
result, not a priority proof. This package is finite data only; it does not
improve the asymptotic estimate and is not prize-eligible.

## Method and verification
- Lower bounds: explicit residue witnesses from a MILP (SciPy/HiGHS),
  `code/solve.py`; every witness is rechecked exactly by `code/verify.py`
  (stdlib only).
- Upper bounds: LP-dual weighting certificates. Weights w_m ≥ 0 (stored in
  micro-units in `data/table.json`) give, for any choice of residues,
  min coverage ≤ (Σ_n max_r Σ_{m≡r (mod n)} w_m) / (Σ_m w_m), checked in
  exact rational arithmetic by `code/verify.py`. This certifies F(x) ≤ F+1−1
  for every x ≤ 71 **except x = 26**, where the LP value is exactly 4, so no
  weighting can rule out F(26) = 4; there F(26) = 3 rests on the HiGHS MILP
  optimum (solver-trusted, declared). LP values are in `data/table.csv`
  (e.g. LP(9) ≈ 2.958 < 3, LP(71) ≈ 4.994 < 5).
- Negative control: tampering with the x = 71 witness makes the checker
  fail (`logs/negative_control.log`).

## Reproduce
```
nice -n 10 python3 code/solve.py    # regenerates data/table.json (needs scipy)
nice -n 10 python3 code/verify.py   # exact checker, prints PASS
```

## Disclosure
Produced with AI assistance (Muse (Meta) Spark 1.3) under the direction of
David Balsa, who authorised the work and did not personally check the
mathematics. Not peer reviewed.
