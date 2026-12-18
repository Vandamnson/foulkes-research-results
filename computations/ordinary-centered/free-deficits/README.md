# Two cutoffs for a dominant first row

Local research drafts prepared with OpenAI Codex, 15 December 2026. These are partial arguments awaiting independent review. No formal verification or priority claim is made. The unrestricted conjecture remains open in this work.

For fixed $q,r\ge1,l\ge0$, $b=a+q$, consider the ordinary comparison $S=[s_\lambda]h_a[h_b]\le T=[s_\lambda]h_b[h_a]$ for
\[
  \lambda=(c+\alpha_1,\ldots,c+\alpha_r,c^{a-r-l},
                           c-\beta_l,\ldots,c-\beta_1)\vdash ab
\]
with $0\le c=o(a)$, decreasing nonnegative lists in the weak sense, and $\beta_1\le c$ when present. Write $\mu=(\alpha_2,\ldots,\alpha_r)$ and $B=\prod_i(1+\mu_i/a)$.

* [Comparison](Comparison.md) gives an eventual inequality when $B=o(a)$ and $\mu_1=o(a^2/\log^2 a)$. Section 1 has the sharper scale condition. Section 3 removes the logarithmic condition for large deficit rows. For odd $c$ and $B=o(a)$ the source vanishes eventually. The fixed-height $c=0$ case uses [Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1).
* [Slice](Slice.md) gives a finite upper bound by an unrestricted symmetric algebra and a comparison within that algebra by adding rows of even length. It explains why a signed expression for multiplicity still has the required upper bound.
* [Free](Free.md) treats the logarithmic singularity of the product at its empty mode after that mode has been removed. It supplies a relative estimate for adding sublinear deficits. The two finite losses are then bounded by the omitted raw series before alternating extraction.
* For a complementary range see [the small-base ratio](../small-base-rate/Comparison.md). The [finite injection](../simultaneous-sites/Injection.md) and [long constant block](../unequal-rows/README.md) give other partial results.

## Reproduction

With sibling directories in place run here with assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first verifies the manifest and replays the local checks. The second adds earlier records including computations requiring NumPy, SciPy and mpmath. See [the archive builder](package.py).

* [slice.py](slice.py) uses an Euler derivative of the geometric product. The [record](slice.txt) includes 3,519 finite coefficients, 1,189 independent cross-checks by mixed cycle recursion, 1,934 predicted equalities, and 864 comparisons after prefixing even rows. There are actual losses from both bounds.
* [ratios.py](ratios.py) checks 228 finite coefficients and 32 unrestricted coefficients independently. In the [record](ratios.txt) at $m=3a$, $a=1024$, the ratio divided by $3m/\pi^2$ is about $1.01156$. The second group demonstrates the size of the losses at the logarithmic transition.

The tests check the listed examples and do not certify the asymptotics.

