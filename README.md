# Erdős Problem #86 — explicit C4-free subgraph of Q15 with 152288 edges

**Result (finite partial result, not a solution of #86, no prize eligibility).**
An explicit odd-square (hence C4-free) subgraph of the 15-cube with
**152288 edges**, so `ex(Q15, C4) >= 152288`. Certificate:
`certificates/q15_152288.edges` (edge list) and
`certificates/q15_152288.spin` (spin configuration, one +/-1 per vertex
in binary order).

## Problem
Erdős #86 (open, $100 prize listed) asks whether every subgraph of Q_n
with at least (1/2+o(1)) n 2^(n-1) edges contains a C4. This asymptotic
question is not resolved here; a finite lower bound does not qualify
for the prize.

## Context and novelty (checked 27 December 2026, before computing and
before publishing; negative searches are not a priority proof)
- Prior explicit Q15 certificate located: 148126 edges
  (erdosproblems.com forum thread 86, rafalwronapl, Q9-Q15 certificates).
  This certificate exceeds it by 4162 edges.
- Brass-Harborth-Nienborg general estimate at n=15:
  0.5*(15+0.9*sqrt(15))*2^14 = 151434.7; exceeded by 853.
- Simple lift of Kawane's explicit Q14 = 72192 (EPAD, reviewed
  7-8 Dec 2026): 2*72192+4096 = 148480; exceeded.
- Lift of our own Q13 = 33539 certificate (EPAD 66bnsp, VERIFIED
  24 Dec 2026) twice: 150540 (`certificates/lift_q15_150540.spin`,
  the search seed); exceeded by 1748.
- **Stronger existence is already known and is not claimed as new:**
  Wang, arXiv:2611.14906, Theorem 1.1 (n = r^2+1+pr/2, r=4) covers
  n=11,13,15 and gives larger odd-square sets by existence
  (7296 at Q11, 33792 at Q13; the same formula at n=15 gives a set
  larger than 152288). Kawane's even-dimensional constructions and
  Zhou et al. arXiv:2611.27284 (ex(Q7)=304, ex(Q8)=682, density
  <0.59088405) are also prior. The claim here is only the explicit
  Q15 edge-list/spin certificate above, improving the explicit
  certificates and simple bounds located above.
- Novelty searches 27 Dec 2026: EPAD #86 submissions, erdosproblems
  forum 86, Zenodo/DataCite/airr flag-algebra records, teorth issues
  (web search), OEIS (no sequence for ex(Qn,C4) located; declared).
  No explicit Q15 certificate >= 152288 was located.

## Construction
Odd-square: J(x,x+e_d)=(-1)^(sum_{mu<d} x_mu); satisfied edges of a
spin s (s(u)s(v)=J(u,v)) meet every square face in 1 or 3 edges, hence
are C4-free. Search: parallel tempering (`code/pt.c`, own code from
our Q11/Q13 package) seeded by the double lift of our Q13 spin,
nice -n 10: seed42 120s -> 152170; seeds43/44 240s -> 152278/152207;
seeds45/46 240s -> 152278 (no improvement, stop condition) / 152288.
Controls: same code reached known optima Q8=682, Q9=1532 earlier
(Q11/Q13 package); lift seed score 150540 recomputed independently.

## Verification (adversarial, second implementation, controls)
```
./run.sh
```
- `verify.py`: square-face enumeration (860160 squares) + common-
  neighbour count, from edge list and from spin.
- `verify2.py`: independent bitset/shared-neighbour implementation,
  spin score from definition, negative controls (duplicate edge,
  non-cube edge, planted C4 all rejected/detected).
- `code/augment.py`: greedy maximality check; adding any missing
  edge closes a square (added=0 expected). An early augment version
  with a wrong common-neighbour criterion was caught (it added all
  edges) and replaced by the square-closing criterion; the shipped
  version is the corrected one.
SHA-256 hashes in `SHA256SUMS`. Clean-copy test recorded in
`CLEAN_COPY.log`.

## Authorship and AI disclosure
Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
Produced with Muse (Meta), model Muse Spark 1.3, including
adversarial self-review. David authorised the work and publication;
he has not personally checked the mathematics. Not human peer reviewed.
