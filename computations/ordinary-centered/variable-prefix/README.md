# Unrestricted leading rows in the ordinary Foulkes comparison

[Main proof](Proof.md) · [Capacity margin](Margin.md) · [Stability](Stability.md) · [Second row](Gap.md) · [Squares and height](Squares.md) · [Internal review](REVIEW.md)

Research drafts of 24 December 2026, developed with OpenAI Codex. Byline left blank for review. These arguments and their project dependencies await independent mathematical review. There is no formal verification or claim of priority.

## Scope

Write $\lambda\vdash ab$, $b\ge a$, in characteristic zero, and put
$$
          m_0=\lfloor(\log a)^{1/100}\rfloor,\qquad
          B=\lambda_2,\qquad H=\ell(\lambda).
$$
The proposed [Theorem 1](Proof.md#1-the-comparison) gives, for all sufficiently large $a$,
$$
       \boxed{\qquad \lambda_{m_0+1}\le a^{1/(10^{14})}
             \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].\qquad}
$$
The first $m_0$ rows have no length restrictions. In particular this includes **every** diagram whose Durfee square has side at most $m_0$. The height can be $a$ and the gap can be one. The growth here is very slow. Even $m_0\ge3$ requires $\log a\ge3^{100}$. No numerical onset is known.

For a larger Durfee square, of side at most $a^{1/(4\cdot10^{19})}$, fix $0<\varepsilon<2$. At every height **either** of the following suffices for the same comparison for sufficiently large $a$.
$$
                 B\ge a^2/(\log a)^{.115}
        \qquad\text{or}\qquad
                 H\lambda_{m_0+1}\le (2-\varepsilon)B .
$$
See [Corollary 4](Gap.md#1-a-second-row-criterion) and [Corollary 5](Squares.md#5-a-height-test-and-a-sharper-sum). For the height condition take $K=\max(3,d_\square)$ with $d_\square$ the side of the square, and use Theorem 1 if $K\le m_0$. There is also a test using only the first $H$ boxes of rows $m_0+1,\ldots,K$. Add the full row length for each of those boxes, stopping early if the rows run out. If this sum is at most $(2-\varepsilon)B$, the comparison follows. The drafts give more general statements with an interval of lower row lengths and a permitted area of deviations.

**The unrestricted conjecture remains open.** For example, the criteria above alone do not decide shapes with many more than $m_0$ rows of intermediate length, large height, a smaller second part and a large weighted sum. A growing Durfee square beyond the power bound also needs other arguments.

## Relation to the previous drafts

The [power-width draft](../power-interval/Interval.md#1-result) allowed a fixed number of unrestricted leading rows. The [long-prefix draft](../long-prefix/Proof.md#1-the-result) allowed a growing number, requiring $\lambda_i\ge a/(\log a)^{1/10}$ for retained indices $i\ge3$. The new argument removes this lower bound through $m_0$. Longer lists meeting the old lower bound are still useful. The [growing-rank draft](../durfee-interval/Interval.md#1-height-bounds-and-a-test-at-every-height) gave other tests involving height, the third part and the abundance of long rows.

Here is a family separating the hypotheses. Put $\Lambda=\log a$, $b=a+1$, $B=\lfloor a^2/\Lambda^2\rfloor$ and $l=\lfloor\sqrt{\log\Lambda}\rfloor$. After row two place $l$ copies of $\lfloor a/2\rfloor$, then $m_0-2-l$ copies of $\lfloor a/\Lambda^{.12}\rfloor$, then ones to height $H$. Complete the first row to make the total $ab$. For large $a$ these are legal at every $m_0\le H\le a$. A retained list satisfying the previous lower bound must stop before the intermediate rows. Their lengths exceed both the previous permitted width starting at zero and the $a^{.9}$ exceptional area. A moving interval with that area must start at zero if $H=o(a)$, since the zeros through $a$ alone force this. Every fixed number of leading rows also leaves some of the $l$ large rows untreated. Theorem 1 applies.

The height can even be chosen close to the capacity in [the earlier growing-rank test](../durfee-interval/Interval.md#11-a-test-by-distinct-monomials). Compute $\mathcal C_{m_0}$ on these first $m_0$ rows, independently of $H$ and the first part. Take $H=\lfloor(1-\Lambda^{-2})\mathcal C_{m_0}\rfloor$. For any fixed $\eta>0$ one has
$$
                 a/\Lambda^\eta=o(\mathcal C_{m_0}),\qquad
                         \mathcal C_{m_0}=o(a).
$$
Indeed apply [the geometric product test](../durfee-interval/Interval.md#13-deducing-the-height-bounds) at $a/\Lambda^{\eta/2}$. The $l$ long parts alone give a product larger than any fixed power of $\Lambda$. For the upper bound use prices $\Lambda^{3/2}/a$ on axis two, $1/\log\Lambda$ on those $l$ axes and one on the others. Their linear cost is $o(a)$ and the slack sum is at most $(1+a/\Lambda^{3/2})(1+\log\Lambda)^l=o(a)$. Thus this height exceeds the earlier power-of-log height bounds, and $R_{1,m_0}=H$ is too close to capacity for the earlier relative margin at this rank. These comparisons concern the stated sufficient conditions only. Other arguments could apply to individual labels.

## Method

The [absolute margin](Margin.md) reduces a hypothetical failure to near equality in a bound on distinct monomials. [Balancing two monomials](Proof.md#31-an-elementary-balancing-inequality) controls repeated units and permits a cut in the ordered list of rows. The proof reserves two different spaces for positive and negative single labels. It keeps the prices of the dropped rows until the common exterior letters have been counted. Their distinctness gives the [required bound](Proof.md#51-a-common-weight-still-pays-for-the-dropped-letters).

[Stability](Stability.md) controls the alternating coefficient on the retained rows. [The price cut](Gap.md) gives an alternative when the scalar line is long and few axes have small price. [The square bound](Squares.md) compares the second row lost from a coordinate face with a sum of squares, then uses both ways of cutting to obtain the height test.

## Reproduction

Use Python 3.10 or later with assertions enabled and the standard library. Retain the sibling routines [leading.py](../leading-interval/leading.py), [interval.py](../ternary-interval/interval.py), [columns.py](../ternary-pairs/columns.py), [exact.py](../ternary-deviations/exact.py), [full.py](../common-roots/full.py), [cluster.py](../common-roots/cluster.py), [transport.py](../leading-interval/transport.py), [trace.py](../leading-interval/trace.py) and [characters.py](../ternary-interval/characters.py). From this directory run

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in balance capped faces lines charges colors cuts height powers
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```

The [review](REVIEW.md) records what the tests establish and which analytic inputs they leave unchecked.
