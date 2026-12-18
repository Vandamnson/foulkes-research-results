# Degree caps and the ordinary Foulkes comparison

Byline-free research drafts, 14 December 2026. Developed with OpenAI Codex. These are arguments for independent review. The unrestricted characteristic-zero conjecture remains unresolved here. The calculations have been replayed locally. No formal verification, priority claim or publication is implied.

For $a<b$, let $\lambda\vdash ab$ have at most $a$ parts. Write
\[
    S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]
The ordinary question is whether $T\ge S$. For $a=b$ the two plethysms coincide, and if $\ell(\lambda)>a$ then $S=0$. No injectivity of the canonical Foulkes–Howe map is assumed.

## Main statements

* [Several](Several.md) and [Growing](Growing.md) give sufficient conditions for $T\ge b^{b-a}S$ and $T>0$ after disregarding an initial group of rows. At every fixed depth $t$ a sufficiently large fixed power of $\log b$ in the statistic $w_t$ below suffices. For $t\le\kappa\log\log b$ a uniform sufficient condition is $w_t\ge\exp(\sqrt{\log b})$. A longer range is given with a separation hypothesis. These are asymptotic claims with no explicit onset.
* [Relative-window](Relative-window.md) gives a relative multiplicity estimate when $w_1\ge A\log b$ and $bp=o(\sqrt b/(\log b)^{3/2})$. Here $p$ is the probability that one weight coordinate in the tail representation exceeds $a$. If $D$ is its dimension, the formula is $b!T/D\sim e^{-bp}$. [Logarithmic-window](Logarithmic-window.md) gives an absolute error $o(1)$ for every $p$ under the same width hypothesis.
* [Saddle](Saddle.md) evaluates this probability using a single-coordinate character. At the transition it gives a Gumbel limit and the shape-dependent third-moment correction. [Cubic](Cubic.md) constructs two families with opposite corrections, including one at $b=a+1$. In particular a fixed lower bound on $w_1/(\log b)^3$ does not by itself give the uncorrected limit.

To compute $w_t$, pad $\lambda$ to $b$ parts, remove the first $t$ and call the remaining list $\tau$ of length $r=b-t$. Let $\xi$ be its mean. Put
\[
 x=\frac{\sum_i(\tau_i-\xi)^2+\sum_{i<j}(\tau_i-\tau_j)}{r^2-1},
 \qquad F=\max(1,\max_i|\tau_i-\xi|/r),\qquad w_t=x/F^2.
\]
This statistic measures variation after the large rows have been removed. It is a sufficient test only. For example, on a single row $S=T=1$, so the stronger factor in the first statement cannot hold in general.

## Proof guide

1. [Cap-complex](Cap-complex.md) proves the exact signed formula, all alternating truncations and the interpretation of ordered and invariant multiplicities. [Separated](Separated.md) identifies balanced branching with a survival probability. These two descriptions use different coordinates.
2. [Levels](Levels.md), [Marked](Marked.md) and [Median](Median.md) control the degree of a single coordinate and its behavior under restriction. [Hazard](Hazard.md) studies sequential conditioning. The relative formula also uses the permutation estimate in [Double-log](Double-log.md) and the rank comparison in [Changing-rank](Changing-rank.md). [Transition](Transition.md), [Poisson](Poisson.md) and [Capped-comparison](Capped-comparison.md) record the earlier transition and alternating estimates. [Contour](Contour.md) proves the analytic bounds for Saddle.
3. The base comparison at depth zero is [Comparison](Comparison.md), using [Trace](Trace.md), [Block](Block.md), [Lower](Lower.md), [Upper](Upper.md), [Transfer](Transfer.md), [Pairwise](Pairwise.md), [Even](Even.md) and [Enlargement](Enlargement.md). [Window](Window.md) gives the dimension comparisons. [Repair](Repair.md) and Separated explain how a cap changes a balanced count.
4. For depth one start with [Tail](Tail.md). [Tilt](Tilt.md) supplies the truncated Gaussian potential. [Constant-gap](Constant-gap.md) and [Small-gap](Small-gap.md) control repeated restriction. [Terminal](Terminal.md) treats permutations of small support by splitting the Weyl alternant.
5. For several leading rows read [Minors](Minors.md), [Allocation](Allocation.md), [Allocation-step](Allocation-step.md), [Allocation-path](Allocation-path.md), [Several-traces](Several-traces.md), [Several](Several.md) and [Growing](Growing.md) in that order. Minors is independent of the estimates for the allocation of degrees.
6. The earlier [balanced flags](../balanced-flags/README.md) directory contains the character, concentration and enlargement arguments used here. In particular its [Flow](../balanced-flags/Flow.md) and [Relative](../balanced-flags/Relative.md) use [Meckes, Theorem 5.16](https://case.edu/artsci/math/mwmeckes/elizabeth/Haar_book.pdf#page=158) on the logarithmic Sobolev inequality for unitary groups. Other earlier files are included where cited or imported. [Review](Review.md) identifies the main points requiring scrutiny.

## Running the checks

From the extracted directory containing this file, with assertions enabled, run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command verifies the SHA-256 manifest against paths relative to the parent directory, then runs the exact tests. The second also runs the numerical checks and the earlier balanced-flags suite. Each program's output is compared with the accompanying text record. Tested with Python 3.13.5, NumPy 2.3.1 and SciPy 1.16.0. Numerical tests are diagnostics. Exact tests cover the enumerated grids. Neither establishes a uniform asymptotic inequality.

The files in the review archive are under `ordinary-centered/`. The script [package.py](package.py) rebuilds the archive from these sources and rewrites the manifest. Reproduction requires only [reproduce.py](reproduce.py).

