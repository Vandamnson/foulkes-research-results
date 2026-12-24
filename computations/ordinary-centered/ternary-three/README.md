# An even length and its two neighbors

[Draft](Three.md) · [Statement](Three.md#1-statement) · [Exact formula](Three.md#3-exact-extraction-of-two-columns) · [Shared count](Three.md#7-the-shared-count) · [Finite identity](Three.md#10-a-finite-interpretation-of-the-pole) · [Internal review](REVIEW.md)

Research draft of 23 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending. No claim of priority is made.

## Proposed comparison

For $b>a$ and $\lambda=(A,B,q,\ldots)\vdash ab$ with zero padding, fix any positive even $r$. Define
$$
    d_r=\sum_{i=4}^a|\lambda_i-r|,\qquad
    m=\sum_{i=4}^a (|\lambda_i-r|-1)_+,\qquad
    U=\min\{a,\max((Bq)^{1/3},a/(\log a)^{2/3})\}.
$$
For some absolute $\epsilon>0$ and all sufficiently large $a$, the draft gives the ordinary characteristic-zero comparison
$$
     d_r\le\epsilon a,\quad m\le\epsilon U
       \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
Thus a linear number of rows can move one box in either direction. The boxes beyond that first move in each row have a second budget. The first three lengths, $r$ and the gap can grow. The constants are unevaluated and the full conjecture remains open.

The [previous two-length argument](../ternary-pairs/Pairs.md) can allow all rows to move one way. The present result allows a substantial group on **each** side of an even length. Neither statement subsumes the other. The [examples](Three.md#11-examples-and-the-remaining-restriction) use two groups each growing faster than $U$.

The proof removes a column on each side of the base. Sites using both columns have their own multiset and the contraction between the columns contributes a difference. One regime uses two integer counts sharing a Bernoulli sum. The other regime uses a residue with the two unit letters removed. [Proposition 4](Three.md#10-a-finite-interpretation-of-the-pole) identifies the latter expression with an eventual ordinary multiplicity when the number of rows at the middle length increases.

## Reproduction

Use Python 3.10 or later with assertions enabled. The tests use the standard library and sibling files for [single columns](../ternary-pairs/columns.py), [integer roots](../ternary-pairs/sizes.py), [mixed characters](../ternary-deviations/exact.py), [ordinary traces](../common-roots/full.py) and [partitions](../common-roots/cluster.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in double crossings conditioning stable sizegrid
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Test | Recorded scope |
|---|---|
| [Double extraction](double.py) | [2,092 exact matches](double.txt) against ordinary traces, including 622 with both residual alphabets |
| [Crossing residues](crossings.py) | [3,768 partial fraction checks](crossings.txt) for the three leading letters on both sides |
| [Two correlated counts](conditioning.py) | [450 joint probability and second moment calculations](conditioning.txt) in 18 rational models |
| [Stable expression](stable.py) | [71 comparisons at or above the cutoff](stable.txt), with 40 exactly at the cutoff and a separate sample below it |
| [Parameter families](sizegrid.py) | [Two example families](sizegrid.txt), checking degrees, costs and grouping sizes |

The tests have overlapping inputs. They cover finite identities and parameter choices. The asymptotic estimates require proof.
