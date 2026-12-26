# Submission — Erdős problem #1205 (finite exact values)

Claim (partial result, exact finite computation): F(x), the maximal uniform
multiplicity of a choice of one residue class modulo each n ≤ x evaluated on
targets m ≤ x, equals 1 for x = 1, 2; 2 for 3 ≤ x ≤ 9; 3 for 10 ≤ x ≤ 26;
and 4 for 27 ≤ x ≤ 71. Witnesses and exact rational weighting certificates
are in the repository; the single exception is x = 26, where the LP value is
exactly 4 and F(26) = 3 rests on the MILP optimum (declared in the README).
The asymptotic F(x) ~ log x is already known; this is finite data only and
does not improve it.

Novelty checks (2026-12-26): OEIS (no sequence located for F(x)),
Zenodo/DataCite, Erdős Problem a Day submissions, December 2026 claims — no
exact-value table located. Not a priority proof.

Tools: AI assistance by Muse (Meta) Spark 1.3 wrote and ran the code and
checks (SciPy/HiGHS MILP + LP, exact rational checker). I authorised this
work and did not personally check the mathematics. Not peer reviewed.

Publication consent: yes.

Signed: David Balsa <davidbp87@gmail.com>
