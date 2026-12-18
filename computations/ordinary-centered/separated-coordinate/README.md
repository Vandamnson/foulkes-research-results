# Ordinary Foulkes multiplicities with several rows above the degree cap

[Read the 19-page paper](output/pdf/Separated-coordinate.pdf) · [Editable proof](Projection.md) · [Review notes](REVIEW.md)

Research draft of 18 December 2026, prepared with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending. No priority claim is made.

## What the draft would establish

Fix $K\ge1$. Suppose $a\to\infty$, $b\ge a$, $\lambda\vdash ab$ and
\[
 \liminf \ell(\lambda)/a>0,\qquad \lambda_2=O(a),\qquad
                  \lambda_{K+2}=o(a).
\]
Then the proposed result gives the ordinary characteristic-zero comparison
\[
               [s_\lambda]\,h_a[h_b]\le [s_\lambda]\,h_b[h_a]
\]
eventually. The rows between the second and the $(K+2)$nd have no individual restrictions beyond the partition order. The number of boxes below those rows may grow faster than linearly.

For a quantitative version let $B,k$ be integers with $4096\le B\le a^{1/2000}$ and $1\le k\le B$. The conditions are
\[
 \ell(\lambda)\ge a/B^6,\qquad
 \lambda_2\le aB,\qquad \lambda_{k+1}\ge a/B,\qquad
 \lambda_{k+2}\le a/B^{110}.
\]
At $b=a+1$ the strict examples of Section 9.2 have a positive source even at height $a$. Both $k$ and $\lambda_2/a$ can grow. The onset in this statement is at least $2^{24000}$, so small numerical examples check ingredients of the proof. The unrestricted ordinary conjecture is open in this work. We assert no rank result for the canonical Foulkes–Howe map.

Appendix A also gives a finite positivity criterion. Suppose $a\ge3$, $b\ge2$, $\ell(\lambda)\le a$, $\lambda_2\ge2$ and every part starting with $\lambda_3$ is even. If $\lambda_2\le b$ or $\lambda_1-\lambda_2\ge4a$, the source is positive except when $(\lambda_2,\ldots,\lambda_a)=(v+1,v^{a-2})$ for an even $v\ge2$. In that exceptional family the source vanishes. This criterion concerns the source alone.

## Where the proof differs from the preceding paper

The [earlier argument](../scalar-channel/Scalar.md) covers all heights in its range, with the second row close to the smaller degree. The present argument keeps the cap-loss shapes interlacing the original tail. At least one scalar coordinate can then accept extra degree. An isometry uses disjoint powers of that coordinate to record changes in the other exponents. The difference of two Casimir operators controls the effect on earlier rows. In the one-letter case a count of degree assignments with bounded overlap replaces this construction. The paper includes both arguments.

## Reproduce the computations

Extract the whole archive and run the following from the directory containing this file with Python 3.10 or newer. Keep assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

The script checks a SHA-256 manifest, replays eight programs and one companion test, and compares their output byte for byte. It uses the standard library. The option --quick skips the direct multiset calculation. The companion directory contains the previous reading copy, its code and a copy of the character calculation imported by the finite tests.

| Record | What is tested |
|---|---|
| [Recovery](recovery.txt) | Direct construction of 58 centered polynomials at ranks one to three. Full evaluation ranks, highest vector tests, deletion and leading coefficients modulo 1,000,003. |
| [Scalar powers](channel.txt) | 2,676 inputs, 26,030 outputs and 1,014,437 generator moves. Rational calculations include block boundaries and samples at the proposed scales. |
| [Mixed transfers](casimir.txt) | 79,408 interlacing pairs and 708 trace moments across 108 blocks of tensor words through degree six. |
| [Horizontal strips](strips.txt) | 205,689 nested types, 155,187 small strip constructions and 8,400 larger simulations through rank 51. |
| [One letter](one_letter.txt) | 31,548 assignments grouped into 8,000 outputs. In 113 groups distinct input lists coincide. The inverse finds all of them. |
| [Inequalities](bounds.txt) | 120 integer samples including the smallest scale, one letter, maximal ranks and larger onsets. |
| [Positivity](positivity.txt) | 55 nonzero witnesses through $a=12$ and 405 direct source calculations. The degree construction covers 339 positive cases. All 14 exceptional cases vanish. |
| [Ordinary multiplicities](finite.txt) | Eleven partitions at $(5,6),(6,7),(7,8)$. Both orientations are computed separately from the centered characters. |
| [Companion skew and permutation checks](../scalar-channel/sorting.txt) | The skew fillings, centered minors and permutation separation used in the recovery argument. |

To rebuild the optional PDF run `python3 -B reading_copy.py` with ReportLab and TeX Live including the newpx fonts. After intentional changes, `python3 -B package.py` updates the manifest and creates the review archive in the parent directory.
