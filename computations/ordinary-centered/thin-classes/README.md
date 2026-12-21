# Equal coordinates and the lower rows in ordinary Foulkes multiplicities

[Paper](output/pdf/Thin.pdf) · [Proof in text](Thin.md) · [Internal review](REVIEW.md)

Research draft on ordinary Foulkes in characteristic zero. Independent review and formal verification are pending. The full conjecture remains open in this work.

## A linear bound under a condition on the second row

Fix $\delta>0$ and take $1\le a<b$, $\lambda\vdash ab$. By [Theorem 1](Thin.md#1-the-comparison), any sufficiently large counterexample with $\lambda_2\ge\delta a^2$ would have

$$
       \sum_{i=3}^b |\lambda_i-c|\le C_\delta a
$$

for some integer $0\le c\le2a$, with zeros appended to length $b$. At $b\ge2a$ take $c=0$. At $b=a+1$ almost all rows can still have length close to $a$.

| Hypothesis on a possible counterexample | Proposed total deviation below the second row |
|---|---|
| None | $O(a^{3/2})$ by the [earlier paper](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) |
| $\lambda_2\ge\delta a^2$ | $O_\delta(a)$ by the present paper |

More generally, fix $r\ge2$, $\eta>0$, $\lambda_r\ge a^{1+\eta}$. Set $P=\min(1,\lambda_2/a^2)\prod_{i=3}^r(\lambda_i/a)$ and let $Z$ be the square root of one plus the lower variance parameter from [Section 1](Thin.md#1-the-comparison). The draft gives $P Z^p=O(1)$ for every fixed $0<p<1$, with convergence to zero when $Z\to\infty$. It does not give the endpoint $p=1$.

## What makes the improvement possible

* [Prescribed contents](Thin.md#3-many-prescribed-contents) bound a joint point probability along ordinary restriction. [Changing the law](Thin.md#4-changing-the-law) retains the estimate for large sets of coordinates by comparing conditional traces on nested sets.
* [The relative formula](Thin.md#5-a-formula-at-smaller-products) uses the fact that only permutations preserving a content contribute to the trace on it. The proof bounds the total contribution from unusually large groups of equal coordinates, even with the degree caps.
* [Increasing the rank](Thin.md#8-a-gain-for-each-additional-coordinate) supplies many images of an old subspace indexed by the new coordinate's content. [Binary rectangles](Thin.md#10-arbitrarily-large-ratios) preserve the multiplicity needed when the second row is much larger than $a^2$.

## Reproduction

Use Python 3.10 or later with assertions enabled and keep the sibling directories. The checks use the standard library, [earlier class sums](../absolute-rows/classes.py), [ordinary multiplicities](../absolute-rows/coefficients.py) and [character routines](../sum-bound/characters.py). The optional PDF build needs pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in branching subsets projection transfers signed binary
do
  python3 -B "$name.py" | diff -u "$name.txt" -
done
python3 -B reading_copy.py
~~~

| Check | Recorded result |
|---|---|
| [Branching](branching.py) | [821 variance identities and 175,728 conditional point tests](branching.txt) |
| [Averaging over subsets](subsets.py) | [789 deletion bounds and 46,233 permutations](subsets.txt) |
| [Nested projections](projection.py) | [2,680 transitions with a noncommuting example](projection.txt) |
| [Transfers](transfers.py) | [38,059 injections in hook representations](transfers.txt) |
| [Signed coefficients](signed.py) | [1,597 full multiplicities including 96 positive upper ties](signed.txt) |
| [Binary rectangles](binary.py) | [40 direct counts, 518 products and a numerical normalization test](binary.txt) |

See the [scope of the checks](REVIEW.md#what-the-checks-establish). No test supplies the implicit thresholds in the theorems.
