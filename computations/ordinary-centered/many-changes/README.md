# A growing gap and growing changes below the large rows

Local research drafts prepared with OpenAI Codex, 15 December 2026. Independent review is pending. No claim of priority or formal verification. The unrestricted ordinary Foulkes conjecture remains open in this investigation.

## Two results in this archive

**Fixed gap.** The [combined proof in the preceding directory](../reverse-growth/Theorem.md) gives the ordinary comparison for $b=a+q$ at fixed $q\ge1$ and all sufficiently large $a$ if all but a bounded number of the $a$ padded rows have one common length. The common length is unrestricted. See its [review guide](../reverse-growth/README.md) for dependencies and finite checks. At common length zero that argument uses [Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1).

**Growing gap.** The [new calculation](Theorem.md) fixes the number $d\ge2$ of large secondary differences. Let $q=b-a\ge1$, pad $\lambda\vdash ab$ to $a$ parts and choose a nonnegative common length $c$. Write
\[
 \mu_i=\lambda_{i+1}-c\ (1\le i\le d),\quad
 P=\prod_i\max(1,\mu_i/a),\quad m=q(c+1)+\sum_{i=d+2}^a|\lambda_i-c|.
\]
Suppose $\liminf\mu_d/a>0$ and $\mu_1=o(a^2)$. Then the new argument gives the eventual comparison in each of these cases.

* For odd $c$, it suffices that $m=o(a^{1/(2d+2)})$.
* At $P/a\to\infty$ and either parity, it suffices that $m=o(\sqrt a)$. In this case the source divided by the target tends to zero, with the target eventually positive.

The second result allows an unbounded number of exceptional rows but restricts their total size below the main group. Both proofs are asymptotic with no numerical onset. The earlier [limiting multiplicity formula](../logarithmic-traces/Saddle.md), [relative estimate](../logarithmic-traces/Relative-window.md) and [filled simplex ratio](../exterior-boundary/Simplex.md) are included in the archive.

## Reading guide for this step

1. [Theorem](Theorem.md) distinguishes the two cases of the main estimate. At a product of order $a$ and odd common length, the [finite obstruction](../odd-cap/Cap.md) supplies the price gap unless the comparison is already proved.
2. [Integral](Integral.md) integrates in a fixed number of coordinates even when the smaller changes are numerous. It uses the [earlier tilted integral](../exterior-boundary/Phases.md) at product comparable to $a$, and a dilute occupation estimate at larger product. Inspect the factor $\exp(o(q))$ for the cap change. It need not be $1+o(1)$ for growing gaps.
3. [Marks](Marks.md) groups all assignments using a nonsingleton or a prefactor by a loss index. The Schur label can be arbitrarily long. The path sum in Section 3 is needed before bounding the error relative to the leading coefficient. The actual truncated one-site values are retained when raised to growing powers.

## Replay

Keep sibling directories together after extraction and run from this directory with assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first verifies hashes and repeats the two new standard-library checks. The second also repeats earlier checks, some using NumPy, SciPy and mpmath. [Archive builder](package.py).

* [paths.py](paths.py) checks 6,357 sums over paths through smaller partitions, 776 singleton estimates via integer Schur determinants, and the number of degree assignments through loss 100. [Record](paths.txt).
* [split.py](split.py) compares the coefficient expansion to the original mixed computation before specializing the leading coordinate. The [record](split.txt) covers 31 ordinary pairs with exterior sign and 40 with symmetric sign, including 36 ties and 47 positive sources. In each case the leading term is checked separately by Jacobi–Trudi.

These finite checks do not establish a uniform asymptotic result.
