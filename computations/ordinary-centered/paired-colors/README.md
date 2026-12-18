# Finite ordinary Foulkes comparison with two leading rows

Local research drafts prepared with OpenAI Codex, 15 December 2026. The arguments await independent mathematical review. They make no priority or formal verification claim. The full characteristic-zero conjecture remains open in this investigation.

## Start here

[The consolidated argument](Theorem.md) contains the statement, proof and a worked example. It uses [the mixed Cauchy identity](../mixed-center/Mixed.md) and standard character identities. It is independent of the asymptotic estimates elsewhere in this review package.

Take $2\le a<b$ and a partition $\lambda$ of $ab$ of height at most $a$, padded by zeros, with $\lambda_3\ge2$. Write $l$ for the number of zero rows, and set
\[
 \rho=((\lambda_i-1)_+)_{i\ge3},\qquad
 p=|\rho|,\quad w=\rho_1,\quad R=a-p-l,\quad
 L=1+\binom R2+\sum_i\binom{\rho_i}2.
\]
Ignore zeros in $\rho$. For $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$ the proposed finite result is
\[
 \boxed{\quad R\ge\max(w,2w-3),\qquad
                    \lambda_2\le L+a-p-1
      \quad\Longrightarrow\quad
                    S\le T,\quad
                    S=T\ \Longleftrightarrow\ \lambda_2\le L+l .\quad}
\]
The equivalence is under both hypotheses. No gap or number of exceptional rows needs to stay fixed. The [column case](../binary-holes/Edge.md) supplies equality for $\lambda_3\le1$.

At $a=15$, $b=16$, $\lambda=(161,60,7,1^{12})$, the exact multiplicities are $211,539$. The bound gives $T-S\ge107$. The next correction contributes $218$ and the remaining terms contribute $3$. This is at the endpoint $\lambda_2=L+a-p-1$.

## Review priorities

* Check equations (5)–(7) of [Theorem](Theorem.md) including a missing source term and the first unequal degree of the complementary exterior numerators.
* Review the boundary with two marked units. The two contributions cancel only at the degree required. [Pairing](Pairing.md) records the detailed argument including the simpler positive-column case.
* In the full-height calculation the bracket of Section 4 can be negative. [Full](Full.md) records the repair. Check how the distinguished grade-zero pair in the exterior power and the horizontal strip selected by the corner give disjoint positive terms. The last partition insertion uses a degree shift at least as large as the full input degree.
* [The exact leading formula](../finite-edge/Gap.md) and [first correction](../edge-correction/Correction.md) hold on smaller intervals. They need not both give the full gap in the interval of this result.

## Other results in the cumulative archive

* [Repeated even rows](../critical-count/Comparison.md) gives an eventual comparison for fixed gap and all but a bounded number of rows at the same even length $0\le c\le b$. It invokes [Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1) at $c=0$.
* [Odd common rows](../binary-holes/Uniform.md) treats slowly growing gap and changes below the first two rows. [Simultaneous projection](../simultaneous-sites/Injection.md) gives an independent finite criterion near the full rectangle.
* [The degree-cap limit](../logarithmic-traces/Saddle.md) and [the relative estimate](../logarithmic-traces/Relative-window.md) give the limiting multiplicity formulas in their own ranges.

## Reproduction

Keep the extracted sibling directories together. Run in this directory with Python assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first verifies the SHA-256 manifest and replays the local checks. The second repeats the earlier checks including computations requiring NumPy, SciPy and mpmath. The separate archive builder is [package.py](package.py).

* [pairs.py](pairs.py) checks 132,678 bracket coefficients with a missing row, records a negative coefficient in the full-height variant, and compares 97 actual weights including 46 beyond the first correction cutoff. [Record](pairs.txt).
* [full.py](full.py) checks 7,084 instances of the partition insertion, 5,622 strip choices and 16,320 shifted inequalities. It compares 1,106 full-height binary weights, including 586 beyond the earlier cutoff. Of these 586, the higher terms change the answer in 174. [Record](full.txt).

The tests use exact arithmetic. They do not certify the general argument.

