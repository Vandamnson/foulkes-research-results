# Three blocks for the ordinary Foulkes comparison

Research drafts of 22 December 2026. Independent mathematical review is pending. This directory concerns the ordinary characteristic-zero conjecture.

For $b=a+k$ and $\lambda\vdash ab$ write $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$.

* [Comparison](Comparison.md) proposes $S\le T$ for **$\lambda_a\ge6k-5$ at every $k\ge4$**. More precisely let $M+1$ be the first prime greater than $k$. For $b\ge6k-5$ the smaller last part $3M+1$ already suffices. The theorem gives more conditions in terms of the distribution of rows about $b$. In particular at $k=4$, $b\ge19$ the last part need only be 13.
* [Descent](Descent.md) compares $T-S$ with the difference for a smaller pair. It preserves $k$ and the diagrams of the excesses and deficits. Its hypotheses include even $b$ and enough rows equal to $b$. The first proposition about the kernel of a coefficient extraction also works without a bound in terms of $M$.
* [Review](REVIEW.md) explains the proof dependencies, what changed from the earlier drafts, and the remaining limitations.

The [December 14 argument](../disjoint-transfer/README.md) gave the sufficient condition $13k$ and a sharper bound with a height hypothesis. The present method first measures rank by extracting one coefficient. The extra target vectors needed near even rectangles are all killed by this same extraction, so the two dimension estimates add. For the earlier small gaps see [two columns](../../ordinary-1015/bottom-comparison.txt), [four columns](../distinct-omissions/Omissions.md) and [eight columns](../three-receivers/Three.md).

## Reproduction

Run the following in this directory in the repository. The scripts use the Python standard library and the neighboring file [alternants.py](../three-receivers/alternants.py). They use assertions, so keep optimization off.

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in rectangles weights schedule selector pairs pure descent
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
```

The proof uses the seven exact rectangle coefficients computed in [rectangles](rectangles.txt) and checked again in [weights](weights.txt). The finite prime list through 25 can be checked by trial division. The remaining files are diagnostics.

| Check | Purpose |
| --- | --- |
| [Schedule](schedule.txt) | Verify the donor inequalities, spare labels, margins and degree totals for gaps 4 through 300. |
| [Selector](selector.txt) | Expand the fourth power of the four by four determinant and test every squarefree Taylor support permitted by the column degrees of each block at gap four. |
| [Disjoint roots](pairs.txt) | Test ranks in the scalar model at the boundary $N=3j$ for $1\le j\le5$. |
| [Vanishing factor](pure.txt) | Exhibit an explicit nonzero element of the auxiliary kernel at gap four. |
| [Descent examples](descent.txt) | Compare actual multiplicities at two pairs of degrees with the same two diagrams. |

None of these finite checks by itself verifies the all-degree arguments. The unrestricted conjecture remains open in this work.
