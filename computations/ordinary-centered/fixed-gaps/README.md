# Fixed gaps and concentrated deviations in the Foulkes comparison

[19-page PDF](output/pdf/Fixed-gaps.pdf) · [Manuscript](Comparison.md) · [Internal review](REVIEW.md)

Byline-free research draft of 20 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. The unrestricted ordinary conjecture remains unresolved in this project.

For $a<b$ and $\lambda\vdash ab$, write $q=b-a$, $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. Assume $\ell(\lambda)\le a$. The paper studies characteristic-zero multiplicities. None of the results relies on injectivity of the canonical Foulkes–Howe map at these parameters.

## The main proposal

[Theorem 1](Comparison.md#1-a-comparison-with-growing-tails) applies at every fixed gap $q\ge1$ and fixed integer $D$, using those $a$ for which $c=a+D$ is positive and even. Pad to $b$ parts. Form the lists of positive deficits below $c$ and excesses above it, both decreasing. Use the first $L\ge q$ deficits and $R\ge1$ excesses as initial segments.

Let $v$ be the sum of **all** excesses and $u$ the sum of the deviations outside the two initial segments. Fix $\delta>0$. If every retained entry is at least $\delta v$, $u\le\varepsilon v$ and $v$ is sufficiently large, the proposed estimate is
$$
       T\ \ge\ \exp\big(\kappa v^{(L+R-1)/(L+R)}\big)S .
$$
Here $\varepsilon,\kappa>0$ and the onset depend on $q,D,L,R,\delta$. The proof gives no numerical onset. The number of smaller rows can grow linearly in $v$. Corollary 2 gives eventual comparison when all but $o(v)$ of the absolute deviations occur in a bounded number of rows.

**Example beyond one missing row.** Fix $q,h\ge1$, take $b$ even and $c=b$, and remove $h$ entire rows from the rectangle $(b^a)$. Remove a further partition $\beta$ of deficits from the bottom of the remaining rows, with $|\beta|\le\omega b$ for a sufficiently small constant $\omega>0$. Put every removed box into the first row. Then $v=hb+|\beta|$. For even parts of $\beta$, [Section 10](Comparison.md#10-positive-sources-and-the-remaining-restriction) gives $S>0$ by moment determinants. The proposed comparison is therefore strict. The choice $\beta=(2^k)$ permits a small positive fraction of $b$ further changed rows. For $h\ge2$ this lies beyond the moved-box range in the [rectangle-window paper](../rectangle-window/Comparison.md).

## Two finite constructions

* [Theorem 10](Comparison.md#11-a-band-with-no-concentration-assumption) treats $|\lambda_i-b|\le2$ for all $a$ rows. For odd $b$ and $a\ge7$ the source vanishes. For even $b$ the source is one exactly for $((b+2)^m,b^{a-2m},(b-2)^m)$ and zero otherwise. The determinant proof gives $S\le T$ for even $b$ if $a$ is even, $a\ge4q$ or $q\ge a+2$. The uniform asymptotic corollary uses the earlier [logarithmic estimate](../logarithmic-bound/Comparison.md).
* [Theorem 12](Comparison.md#14-a-finite-bound-from-the-largest-deviations) gives a linear injection with a rectangular multiplicity factor. For even $b$, center at $b$ on $a$ rows. Let $M$ be the total excess and $H$ the sum of the $q$ largest deficits plus the $q$ largest excesses, padding with zeros. Take $e=1$ at $q=1$ and $e=2\lceil q/2\rceil$ otherwise. For $n=b-eH\ge\max(q,\min(a,M))$ the proposed bound is $T\ge [s_{(n^q)}]h_n[h_q]\,S\ge S$.

The earlier rectangle-window draft already treats the weak comparison asymptotically for the band and for $M\le b$. The finite proofs and the extra multiplicity factor have different uses. For the earlier three-gap estimate with explicit constants and comparisons of increments, see [Commuting raising operators](../commuting-raises/Comparison.md).

## Reproduction

Keep the sibling directories in place. Use Python 3.10 or later with assertions enabled. The six checks require only the standard library. Run from this directory in a shell supporting pipefail.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in coefficients coordinates weights moments band lift
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

The [review](REVIEW.md) explains the numerical tests and which parts of the proofs require separate scrutiny. The PDF can be rebuilt with Python, ReportLab, the sibling [TeX header](../sparse-increments/reading_copy.py) and TeX Live using the following command. Its checksum may differ on other TeX installations.

~~~sh
python3 -B reading_copy.py
~~~
