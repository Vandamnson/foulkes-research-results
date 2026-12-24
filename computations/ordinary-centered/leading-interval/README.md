# Any fixed number of leading rows

[Interval theorem](Interval.md#1-statement) · [Odd widths](Interval.md#5-a-separate-criterion-at-an-odd-width) · [Product test](Interval.md#52-a-product-test-without-optimization) · [Examples](Interval.md#6-examples-and-scope) · [Internal review](REVIEW.md)

Research draft, 23 December 2026, developed with OpenAI Codex. Byline left blank for review. The proofs and their project dependencies await independent mathematical review. There is no formal verification or priority claim.

## Proposed result

Work in characteristic zero. For $\lambda\vdash ab$, $b\ge a$, write
$$
                  S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

Fix $k\ge3$ and $d\ge0$. [Theorem 1](Interval.md#1-statement) proposes $S\le T$ for every sufficiently large $a$, uniformly in $b$, if rows $k+1$ through $a$ have lengths in some interval $[r,r+d]$. Pad with zeros. The first $k$ rows, the starting length $r$ and the frequencies within the interval can all vary. In particular **any fixed bound on $\lambda_{k+1}$ suffices**. The theorem allows further deviations with a total cost of $\epsilon_{k,d}U_k$ boxes at the scale given in the statement.

The [earlier interval result](../ternary-interval/Interval.md) takes $k=3$. The [earlier leading-row result](../arbitrary-leading-rows/Scale.md) has a small area condition after row $k$. Here a long list of short rows can have large total area. One new issue is ties among the leading rows. At the boundary for distinct monomials, [the exterior estimate](Exterior.md) compares coefficients divided by the dimensions of certain general linear group representations. A [partial trace argument](Insertion.md#4-the-trace-calculation) supplies the same dimensions when adding labels.

[Theorem 2](Interval.md#5-a-separate-criterion-at-an-odd-width) gives a second criterion with no fixed interval width. For a positive odd integer $j$, put $R=a-\sum_{i=k+1}^a|\lambda_i-j|$. A simple sufficient condition from [Corollary 4](Interval.md#52-a-product-test-without-optimization) is
$$
          R>0,\qquad \lambda_2\lambda_3\prod_{i=4}^k(\lambda_i+R/2)
                              \le (k!/k^k+\eta_k)R^k .
$$
For three leading rows this drops the extra size restriction on $j$ or the deviation in the [previous product criterion](../ternary-completion/Steps.md#1-results). It uses the same constant $2/9$ with a possibly different positive allowance. The constants and the threshold in $a$ are unevaluated. The unrestricted ordinary conjecture remains open.

## Reproduction

Run from this directory with Python 3.10 or later and assertions enabled. The checks use the standard library, [interval.py](../ternary-interval/interval.py), [characters.py](../ternary-interval/characters.py), [columns.py](../ternary-pairs/columns.py), [exact.py](../ternary-deviations/exact.py), [full.py](../common-roots/full.py), [cluster.py](../common-roots/cluster.py) and [budget.py](../nested-receivers/budget.py). Keep the sibling directories in place.

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in leading reciprocity trace transport capacity width shell saddle
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```

| Check | Scope |
| --- | --- |
| [Leading rows](leading.py) | [1,356 exact evaluations](leading.txt) against ordinary cycle traces at leading ranks four and five. Dropping the roots among rows three and later changed 1,021 values. |
| [Reciprocity](reciprocity.py) | [412 coefficients and increments](reciprocity.txt) at rank four, including 214 ties and 106 with a unit removed. All 109 negative intermediate contributions had unordered or negative residual entries. |
| [Trace](trace.py) | [1,106 reverse path sums and 3,790 partial trace entries](trace.txt), with 28 further checks of overlapping projections. |
| [Transport](transport.py) | [360 integral flow problems](transport.txt) for the mass in the trace argument, including 48 with two colors. |
| [Distinct sites](capacity.py) | [234 price comparisons, 18 product bounds and seven members of the example](capacity.txt) in Section 6.1. |
| [Product and high widths](width.py) | [812 centered cube bounds](width.txt) and 1,176 prefix tests on 588 partitions for the recursive transfer. |
| [Exterior coefficients](shell.py) | [200 exact evaluations](shell.txt) near a minimum, including 108 ties. Direct subset enumeration checks 18 of the evaluations. |
| [Shifted stationary point](saddle.py) | [Eight numerical comparisons](saddle.txt) to the exact exterior coefficients at equal rows. The finite errors are substantial. |

Counts refer to evaluations, with some repeated partitions and overlapping samples. The last check uses floating point arithmetic. The other checks are exact. These computations do not certify the asymptotic estimates.
