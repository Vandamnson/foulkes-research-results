# Ordinary Foulkes comparison and a transition with a linear third row

[Comparison](Proof.md) · [Transition formula](Ratio.md) · [Character estimate](Cycles.md) · [Small area](Small.md) · [Internal review](REVIEW.md)

Research drafts of 24 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending, including for the earlier project results used here. No claim of priority is intended.

## The comparison

Work in characteristic zero. For a partition $\lambda$ of $ab$, write $H$ for its height and
$$
                    S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
For each fixed $\epsilon>0$, [Theorem 1](Proof.md#1-statements) proposes that for all sufficiently large $a$ and every $b\ge a$,
$$
     \boxed{\qquad k=\lfloor(\log\log a)/25\rfloor,\qquad
          \max(H,\lambda_{k+1})\le a^{1-\epsilon}
                               \quad\Longrightarrow\quad S\le T .\qquad}
$$
The first $k$ rows are unrestricted, and the lower area has no further bound. The full version allows $a/(\log a)^{C_k}$ in place of $a^{1-\epsilon}$ with $C_k=10^{24+10(k-3)}$ for $k\ge3$. [Theorem 2](Proof.md#1-statements) gives a different test when there is a gap between row lengths. These are asymptotic results with very large exponents in the logarithmic test. No numerical onset is supplied.

**The unrestricted ordinary conjecture remains open.** This argument still requires a height bound and control on the first length after the selected rows. It makes no claim on the rank of the canonical map.

### What changes

* The [short-side result](../short-sides/Sides.md#1-a-comparison-without-an-area-hypothesis) allows a large lower diagram after **two** unrestricted rows. The [third-row result](../third-row/Third.md#1-results) also allows a small third row at every height. The present result allows many unrestricted leading lengths, including a third row proportional to $a$.
* The [Durfee-square result](../unrestricted-interval/Proof.md#1-statement) has no height condition. It allows a power of $a$ unrestricted rows but imposes a small power bound on the width of the later rows, with some exceptions. The new argument permits a much broader lower diagram at restricted heights.

For example, take $b=a+1$, $\lambda_2=\lfloor a^2/\log a\rfloor$, $\lambda_3=a$ and a square of side $\lfloor\sqrt a\rfloor$ below row three. Fill the first row to reach the total. The new result applies. For the earlier square test, even after removing $a^{1/(10^{14})}$ rows and columns up to rounding, order $a$ boxes remain, above the allowance $a^{9/10}$. A moving interval with sublinear exceptional area must start at zero because of the padded zeros. The [earlier odd-width test](../unrestricted-interval/Proof.md#3-a-test-using-every-positive-excess) does not apply either. At width one its deficit is $a-H$ and the scalar capacity alone is at least $\sqrt{2(\lambda_2-1)}$ by the one-axis integral. At larger odd widths just the deficit exceeds the bound. These comparisons concern the hypotheses of those results.

## The multiplicity ratio

In the size range of [Theorem 3](Ratio.md#1-direct-comparison-and-ratios), including $\lambda_3=O(a)$ for this formula, and fixed $g=b-a\ge1$, the draft gives $0<S<T$ eventually and
$$
             \frac{T}{S}\sim
                \left(\max\left\{1,\frac{\lambda_2}{a^2}
                                 \prod_{i\ge3}(1+\lambda_i/a)\right\}\right)^g .
$$
The strict comparison needs a separate argument when the displayed expression tends to one.

For [a transition example](Ratio.md#4-a-family-at-the-transition), take $\lambda_2=\lfloor a^2/\log a\rfloor$, $\lambda_3=\lfloor c a\rfloor$ with $c>0$, and a nearly square diagram of area $\lfloor a(\log\log a+\tau)\rfloor$ below it. Then the proposed limit is $\max\{1,(1+c)e^\tau\}^g$. Redistributing the third row into the nearly square diagram, keeping the same total area and first two rows, gives $\max\{1,e^{c+\tau}\}^g$ by the earlier short-third-row formula. For $g=c=1$ and $\tau=-0.85$ these values are $1$ and approximately $1.162$.

## How the proof works

In the exact character formula we keep a variable $y$ for the first power sum of the remaining diagram. Longer cycles then have an analytic log estimate on a large domain of coefficients. This uses a normalized character with a prescribed number of fixed points and a one-dimensional integral to cancel falling factorials. The extra $y$ angle in the multiplicity integral is controlled by comparing consecutive counts of marks.

For the sign, pair the new scalar count $r$ with the old count $r-1$. For the ratio, pair it with the same old count $r$. The first pairing isolates an increment that can be very small. The second gives the count radius as the ratio of successive multiplicities.

## Reproduction

Use Python 3.10 or later with assertions enabled and the standard library. Retain [cluster.py](../common-roots/cluster.py), [full.py](../common-roots/full.py) and [recurrence.py](../fixed-sites/recurrence.py) in their sibling directories. From this directory run

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in cycles splice ordinary caps phases scales transition examples families
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```

See the [review record](REVIEW.md) for the scope and limitations of the checks. Some diagnostics use floating-point arithmetic.
