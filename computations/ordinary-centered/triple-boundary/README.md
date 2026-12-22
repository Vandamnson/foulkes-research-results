# Three columns below two rows in ordinary Foulkes multiplicities

[17-page paper](output/pdf/Triples.pdf) · [Proof in text](Triples.md) · [Review and limitations](REVIEW.md)

Research draft of 21 December 2026 in characteristic zero. The proposed argument and earlier inputs await independent mathematical review. The unrestricted problem remains open. No formal verification is claimed.

## Comparison

Write $\lambda=(ab-B-p,B,\nu)$, $p=|\nu|$, $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. The [first theorem](Triples.md#1-the-comparison-and-the-two-boundaries) proposes that for all sufficiently large $a$ and every $b\ge a$,
$$
                     \lambda_3\le3\qquad\Longrightarrow\qquad S\le T .
$$
All heights are allowed. There is no numerical onset for this assertion. [Theorem 2](Triples.md#1-the-comparison-and-the-two-boundaries) locates the first strict inequality under the additional sequence hypotheses (2), including $p=2a+o(a)$.

The [previous area bound](../slot-complex/Slots.md#1-main-result) handles $p\le(2-\epsilon)a$ without a width restriction. At width three, every box beyond two per factor on average requires an exterior site, and these have distinct levels. This restricts possible failures to the range in (2) using the earlier estimates. The new argument matches the two characters one site at a time and estimates the signed terms on circles chosen from the positive coefficients. [Section 5](Triples.md#5-three-deficit-letters-in-the-interior) constructs a Schur coefficient large enough for this error estimate, including at equal column heights.

## An explicit finite formula

[Theorem 6](Triples.md#11-a-finite-family-with-more-than-two-boxes-per-factor) uses only the character identity in Section 2. For $t\ge4$, $a\ge3t+6$, $b=a+1$, take $\nu'=(a-2,a-2,t)$. The two multiplicities first become positive at
$$
                      B_T=6+\binom t2,\qquad B_S=3+\binom{t+2}2 .
$$
The formula gives $S,T$ for every legal $B$ through $B_S$. At that last index $S=1$ and $T>1$. For example at $a=30$, $b=31$ and $\lambda=(818,48,3^8,2^{20})$ it gives $S=1$, $T=4792$.

## Reproduction

Run from this directory in the repository with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

This verifies the [manifest](SHA256SUMS) and compares the outputs of four standard-library checks with the records byte for byte.

* [Three deficit letters](characters3.py) compares (18) against ordinary multiset weights with Kostka inversion. See [output](characters3.txt).
* [One positive and two deficit letters](mixed2.py) compares (27)–(28) with direct Laurent expansion. See [output](mixed2.txt).
* [Finite inverses](recurrences.py) checks the conjugated shifts and the first four orders of the residual at test parameters. See [output](recurrences.txt).
* [Thresholds](thresholds.py) tests both boundaries, records small exceptions to extrapolating (4), and checks the finite formula (32). See [output](thresholds.txt).

These checks use the earlier [orbit routines](../sum-bound/characters.py) and [direct expansion](../column-profile/transposed.py). The optional [paper builder](reading_copy.py) uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).
