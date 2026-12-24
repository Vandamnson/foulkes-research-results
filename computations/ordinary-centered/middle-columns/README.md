# Long rows and columns in ordinary Foulkes multiplicities

[Main proof](Proof.md) · [Real estimates](Radii.md) · [Characters](Characters.md) · [Auxiliary factors](Marks.md) · [Sign](Sign.md) · [Multiplicity ratios](Ratio.md) · [Internal review](REVIEW.md)

Research draft of 24 December 2026, developed with OpenAI Codex. The byline is blank for review. This is a proposed argument, including its reliance on earlier project drafts. Independent mathematical review and formal verification are pending. There is no claim of priority.

## What the comparison says

For a partition $\lambda$ of $ab$ with transpose $\lambda'$, write
$$
                   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
We work in characteristic zero. For each fixed $\epsilon>0$, [Theorem 1](Proof.md#1-the-assertion) proposes that for all sufficiently large $a$ and all $b\ge a$,
$$
    \boxed{\qquad k=\lfloor(\log\log a)/240\rfloor,\qquad
       \max(\lambda_{k+1},\lambda'_{k+1})\le a^{1-\epsilon}
                                \quad\Longrightarrow\quad S\le T .\qquad}
$$
The leading $k$ rows and $k$ columns are simultaneously unrestricted. The diagram that remains can have any area consistent with the side bounds. [Theorem 2](Proof.md#1-the-assertion) also allows an initial rectangle of width $r\le(1-\epsilon)a$ with deficits on at most $a^{1-\epsilon}$ rows. In that case the unrestricted columns begin at $r+1$ and the next row is bounded by $r+a^{1-\epsilon}$.

[Theorem 3](Proof.md#11-a-criterion-using-only-the-sizes-present) uses two gaps among the row lengths and the smaller counts of present and missing boxes in each column. One gap can be lost when we change the outer degree. This criterion has an application to diagrams with many copies of the same parts.

**[Corollary 4](Proof.md#12-a-consequence-for-the-number-of-distinct-parts).** Fix $0<\epsilon<1$. For sufficiently large $a$, if there are at most $\lfloor(\log\log a)/120\rfloor$ distinct positive parts, the proposed comparison holds under any one of the following conditions.

* $b-a\ge a^\epsilon$.
* At least $\lceil a^\epsilon\rceil$ of the first $a$ rows have length at most $(1-\epsilon)a$, counting absent rows as zero.
* $\lambda_1\ge\epsilon a^2$.

Thus for any fixed bound on the number of distinct parts, a sequence of failures could only occur with $b-a=a^{o(1)}$, $\lambda_1=o(a^2)$ and at most $a^{o(1)}$ rows outside $[(1-\delta)a,(1+\delta)a]$ for every fixed $\delta>0$.

**The unrestricted conjecture remains open here.** None of these results gives an effective onset. The growth in the displayed counts is extremely slow. Even $k=3$ requires $\log\log a\ge720$. The result concerns ordinary multiplicities and makes no assertion about the rank of the canonical map.

## Two examples and the earlier hypotheses

Set $g=\lfloor\sqrt a\rfloor$, $b=a+g$, $B=\lfloor a^2/\log a\rfloor$ and $M=\lfloor\sqrt{a\log\log a}\rfloor$. Take $(r,s)=(1,0)$ or $(g,g)$ and form
$$
            \lambda=\big(A,B,a,(r+M)^M,r^{a-3-M-s},1^s\big),
$$
where powers denote repetitions and $A$ fills the total. Both shapes have exactly $a$ rows. The first satisfies Theorem 1 with $\epsilon=1/4$. The second has many tall columns and satisfies Theorem 2 with the displayed $r$ and $\epsilon=1/4$. Through row $b$ the positive deviation below row three from width $r$ has area $M^2$, and the deficit has area $(r-1)s+gr$, asymptotic to $2a$ in the second example.

* The [previous result with a large area](../middle-area/Proof.md#1-statements) required a height bound. That result allows more leading rows at short height.
* The [earlier interval test](../unrestricted-interval/Proof.md#1-statement) allows a much larger number of leading rows in a different range. Here its interval width and leading count are $o(M)$. If the interval contains $r$, the block of $M$ rows contributes $(1-o(1))M^2$ excess boxes. If it misses $r$, the rows of length $r$ alone cost order $a$. Both exceed the $a^{9/10}$ allowance.
* For [the odd-width criterion](../unrestricted-interval/Proof.md#3-a-test-using-every-positive-excess), at $j\le r$ take the $M^2$ distinct monomials $x_i x_2^l$ with $4\le i\le M+3$ and $0\le l<M$. They fit the positive budgets, using $M$ per later axis and $M^2(M-1)/2=o(B)$ on axis two. At any nonnegative prices the resulting mass is a lower bound on $C_j^+$ by summing the prices and positive parts. It exceeds $a+2a/(\log a)^{60}$. At odd $j>r$ the deficit alone is at least $(2-o(1))a$ in either family, using the bottom short rows as well when $r$ is even.

These examples distinguish the displayed hypotheses only. See [the compressed size checks](families.txt). Those checks do not compute the large multiplicities or demonstrate a numerical onset.

## A limit depending on tall columns

[Theorem 5](Ratio.md#1-setup-and-limit-laws) treats fixed $t\ge3$ leading rows and fixed $m\ge1$ columns of limiting heights $\chi_j a$ below them, with $0<\chi_j<1$. Write $B=\lambda_2$, $R=a^2/B\to\infty$, $R=O((\log a)^2)$ and $\lambda_i/a\to c_i>0$ for $3\le i\le t$. Let the remaining diagram have both sides at most $a^{1-\epsilon}$ and area $D$ with $D/a-\log R\to\tau$. For fixed $g=b-a\ge1$ put $\pi_I=\prod_{j\in I}\chi_j\prod_{j\notin I}(1-\chi_j)$. The proposed limit is
$$
      \lim T/S=\left(
        \frac{\max\{\max_{|I|\ {\rm even}}\pi_I,\ e^\tau\prod_{i=3}^t(1+c_i)\}}
                     {\pi_\varnothing}\right)^g.
$$
For example at $g=1$, $t=3$, $c_3=1$, $\tau=-3$, two columns with equal limiting height fraction $2/5$ give a limit of one. At $3/5$ the pair of columns gives a larger even weight and the limit is $9/4$.

The [earlier transition](../middle-area/Ratio.md) treats short total height. The [column profile](../column-profile/Profile.md) uses a different regime with quadratic second row and a short third row. Here $B=o(a^2)$ and the third row is proportional to $a$. The new draft also considers all positive limits of $D/(a\log R)$ and gaps $g=o(a)$. For three columns, a boundary case gives $\log(T/S)\sim2\log\log R$ at gap one, as explained in [the examples](Ratio.md#5-examples).

## Outline

Use a pair of leading scalar letters, all sufficiently long remaining rows and all columns sufficiently far from both zero and full height. For each of the two residual diagrams large enough in area, keep its first power sum as a numerical variable in the integral. The other cycles have a controlled joint logarithm after cancelling falling factorials by two independent gamma integrals. The mixed contraction between diagrams is essential. In the step where a column base is used, changing the outer degree removes a full row of missing boxes at the old endpoint. The hook formula pays for its change in dimension. For the zero base a separate pairing of counts gives the sign even when the increment is small.

## Reproduction

Use Python 3.10 or later with assertions enabled and the standard library. Retain the sibling files [cluster](../common-roots/cluster.py), [full](../common-roots/full.py), [cycles](../middle-area/cycles.py), [recurrence](../fixed-sites/recurrence.py), [leading](../leading-interval/leading.py), [interval](../ternary-interval/interval.py), [columns](../ternary-pairs/columns.py) and [exact](../ternary-deviations/exact.py). From this directory run

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in cut bands moments splice ordinary hooks levels phases scales radii families vertices transition examples
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```

See [the review record](REVIEW.md) for the limitations of these checks. The radii and example parameters use floating-point arithmetic.
