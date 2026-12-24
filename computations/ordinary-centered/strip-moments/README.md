# Counting distinct lengths in the ordinary Foulkes comparison

[Main argument](Proof.md) · [Strips](Strips.md) · [Coefficient estimates](Coefficients.md) · [Angular estimates](Angles.md) · [Sign](Sign.md) · [Internal review](REVIEW.md)

Research draft of 24 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending, including for prior results used here. No claim of priority is made.

## Statement

For a partition $\lambda$ of $ab$ write $p(\lambda)$ for the number of distinct positive lengths. Pad the rows by zeros. Fix $0<\epsilon<1$. For all sufficiently large $a$ and all $b\ge a$, [Theorem 1](Proof.md#1-statements) proposes
$$
 \boxed{\quad
   p(\lambda)\le a^{1/10^{30}}
     \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
 \quad}
$$
under **at least one** of the following hypotheses.

* The gap satisfies $b-a\ge a^\epsilon$.
* At least $a^\epsilon$ rows among the first $a$ have length at most $(1-\epsilon)a$.
* The first row has length at least $\epsilon a^2$.

There is no numerical onset. The exponent is extremely small. The [earlier distinct-parts test](../middle-columns/Proof.md#12-a-consequence-for-the-number-of-distinct-parts) had $\lfloor(\log\log a)/120\rfloor$ under the same alternatives. The [previous power bound](../cycle-roots/Proof.md#1-statement) counted long parts with repetitions. Here even a single long length can occur many times. See [an example](Proof.md#5-an-example-with-repeated-lengths) with a large square and repeated lengths at many scales.

[Theorem 2](Proof.md#1-statements) permits arbitrarily many distinct lengths outside a specified range of row lengths, column heights and column deficits, provided the first row carries positive area share. The unrestricted ordinary conjecture remains open. In particular the three alternatives in Theorem 1 can all fail for diagrams close to a square with very small gap.

## How the proof handles many copies

[The strip estimate](Strips.md#1-a-dimension-ratio) bounds the ratio of two tableau dimensions after a sequence of horizontal and vertical strip removals, allowing the whole diagram to disappear. [The angular estimate](Angles.md#22-nonpositive-maximum) uses a product of characteristic functions so its cost depends on a sum of weights even for a large number of coordinates. To preserve symmetries needed for the final sign, the [column groups](Angles.md#4-ordering-grouping-and-the-original-angles) are fixed at the corrected stationary point.

## Reproduction

Use Python 3.10 or newer with assertions enabled in this directory. The standard library and the sibling [partition generator](../common-roots/cluster.py) suffice. The [check record](REVIEW.md#finite-checks) describes the computations and their limits.

```sh
set -eo pipefail
for name in cover hooks moments angles orbits families scales
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```
