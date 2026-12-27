Erdős #86 — explicit C4-free subgraph of Q15 with 152288 edges (finite partial, not a solution, no prize eligibility)

Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
Disclosure: produced with Muse (Meta), model Muse Spark 1.3,
including adversarial self-review. David authorised the work and
publication and did not personally check the mathematics.
Not human peer reviewed.

Claim: ex(Q15,C4) >= 152288, by the explicit odd-square edge list and
spin certificate in the repository
https://github.com/davidbp87-droid/erdos-86-q15-c4free
This exceeds the explicit Q15 certificate located in the
erdosproblems.com forum (148126), the BHN estimate at n=15 (151434.7),
the lift of Kawane's Q14 (148480) and the double lift of our Q13
certificate (150540, the search seed). It does NOT exceed the
existence bound from Wang arXiv:2611.14906 Theorem 1.1, which covers
n=15 and gives a larger odd-square set; no best-known-bound claim is
made. Verification: ./run.sh (square enumeration + common neighbours,
independent second implementation, negative controls, maximality).
