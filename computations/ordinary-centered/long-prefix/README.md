# A long prefix in ordinary Foulkes multiplicities

[Comparison](Proof.md) · [Exterior coefficients](Saddle.md) · [Exact finite differences](Finite.md) · [Internal review](REVIEW.md)

Research drafts of 24 December 2026, developed with OpenAI Codex. Byline left blank for review. Independent mathematical review and formal verification are pending, including for the dependencies in the earlier project. No priority claim is intended.

## What changes

For $\lambda\vdash ab$ let $S,T$ be the coefficients of $s_\lambda$ in $h_a[h_b],h_b[h_a]$, respectively, in characteristic zero.

The [previous prefix problem](../durfee-interval/Frontier.md#1-statement) had reduced a possible failure to the first index passing a linear feasibility test. [Corollary 2](Proof.md#1-the-result) gives $S\le T$ at **every** index in that problem, subject to its hypotheses, for all sufficiently large $a$ and all $b\ge a$. In particular, with $0<\gamma<1$ fixed, the labels
$$
                 (A,B,\lfloor\gamma a\rfloor^m,1^{H-2-m})
$$
are covered for all $2\le H\le a$ and $0\le m\le H-2$ whenever they are partitions of $ab$. This includes the adjacent comparison at full height with last part one.

More generally, [Theorem 1](Proof.md#1-the-result) allows unequal long rows. For example take $2\le k\le a-\sqrt a$ and impose
$$
 \lambda_i\ge a/(\log a)^{1/10}\quad(3\le i\le k),\qquad
                   \lambda_{k+1}\le a^{1/(10^{14})}.
$$
The full result allows a moving interval of shorter lengths and some exceptions. The exponent on the short lengths is tiny, and the threshold for $a$ is unknown. The proof uses the earlier [growing-rank comparison](../durfee-interval/Interval.md) to isolate a capacity for distinct monomials. The [coefficient estimate](Saddle.md) near that capacity keeps the error small through ties among the long rows. For [insertion](Proof.md#43-replacing-the-missing-labels) it suffices to reserve powers of a single scalar variable.

The unrestricted conjecture remains open. For instance, at $a$ much larger than any fixed bound, a growing list of long rows followed by a row of length $\lfloor a^{19/20}\rfloor$ and many ones can violate both the lower bound on a long row and the allowed exceptional area. Other project results can still apply to individual such labels.

## A separate finite result

[Theorem 3](Finite.md#1-a-price-criterion) gives an exact nonnegative difference on an interval of second parts, without a large-degree assumption. For example choose $m\ge1$, $a=2m+2$, $b=a+1$ and $1\le E\le m$. At
$$
       B=1+\binom{m+2}2+E,\qquad
       \lambda=(ab-B-3m,B,2^m,1^m)
$$
the [gap](Finite.md#2-a-hook-product-and-an-adjacent-family) counts ordered pairs of partitions of total size $E-1$. For $m=4,E=4$ the two multiplicities are 10 and 20. This finite argument needs no results from the asymptotic comparison.

## Reproduction

Use Python 3.10 or later with assertions enabled. The checks use the standard library. Retain the sibling routines [leading.py](../leading-interval/leading.py), [interval.py](../ternary-interval/interval.py), [columns.py](../ternary-pairs/columns.py), [exact.py](../ternary-deviations/exact.py), [full.py](../common-roots/full.py) and [cluster.py](../common-roots/cluster.py). Run the following from this directory.

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in prices margin paths steps ties difference pairs
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```

| Check | Recorded scope |
| --- | --- |
| [Fractional prices](prices.py) | [1,700 grids with partial ties](prices.txt) and the two discrete price bounds |
| [Margins](margin.py) | [Powers of the logarithm and 11,328 charge checks](margin.txt) |
| [Pieri paths](paths.py) | [4,792 scalar weight transports and 23,701 reverse sums](paths.txt), including diagrams larger than the reserved space |
| [Steps](steps.py) | [251 gain and cap tests plus 344 base-three identities](steps.txt) checked against ordinary cycle traces |
| [Three tied rows](ties.py) | [Exact shell counts and numerical Gaussian diagnostics](ties.txt) at five levels, with two counts at each level |
| [Finite difference](difference.py) | [2,316 legal labels](difference.txt) including 630 strict comparisons, plus a failure of the formula at the excluded endpoint |
| [Adjacent gaps](pairs.py) | [7,380 finite product differences](pairs.txt) through $m=120$, with 28 individual ordinary coefficients also checked by cycle traces |

The numerical diagnostic has large errors at small sizes. The tests do not establish the uniform estimates, the starting value for $a$, or the unrestricted conjecture.
