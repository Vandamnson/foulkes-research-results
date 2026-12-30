# Internal review

The [main draft](Proof.md) and [endpoint argument](Endpoint.md) were checked in two separate Codex reviews. Both reviewers also contributed to the construction. No unresolved gap was reported in the assembled argument. Independent mathematical review and formal verification are pending.

## Main points reviewed

* The target lifts require $e>N$. In the source, the endpoint projects all low positions at once before retaining any one marker count. The proof corrects an element in the kernel of that projection in decreasing order of the number of large sites and then of the low degree.
* The all-large target uses the threshold $s+1$, with the original $H$ letters still used in the omission counts. Three-letter tests replace pairs in the independent-set argument.
* A preliminary interval was too short for large $m$. With $n=4(B+m+2)$ the prescribed residue class now has at least $3n/2\ge2(2m+1)$ consecutive entries, enough for a complete block. Only the matched family, profile and new size are determined at this stage. Multiple marker counts can remain.
* Lifting only the top marker degrees in the middle range could have changed the old profile. Section 5 keeps the full marker differential. The rank test is simultaneous over all tag sets and allowed output degrees after fixing spectator data. In the smaller layers the middle test reads all copies of the last letter above $s+1$, which excludes every endpoint term.
* The transposed site signs, factorials from the unshuffle, and subtraction using the two pure positions were checked explicitly. The endpoint uses the original exterior coproduct with one donor. The two choices of donor have the same sign also at $k=2$.

## Checks

Both reviews checked the tighter parameters $J=32D$ and $q\ge10D^*$. The [reproduction guide](README.md) links to the finite tests, including direct small exterior maps. The tests do not establish the general cohomology or multiplicity claims.

## Rank check correction, 30 December 2026

The modular elimination in [endpoint.py](endpoint.py) now uses a fixed total order on coordinates. Taking the first entry of a changing dictionary could select a new pivot while an earlier pivot still occurred in the vector. The original implementation did not guarantee a valid rank calculation. Rerunning with ordered pivots reproduced the saved output exactly. This correction affects the finite check only.
