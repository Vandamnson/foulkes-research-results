# Ordinary Foulkes multiplicities for a Durfee square of power size

[Theorems and reductions](Proof.md) · [Fine margin](Regular.md) · [Large log fugacity](Thermal.md) · [Two leading letters](Boundary.md) · [Internal review](REVIEW.md)

Research drafts of 24 December 2026, developed with OpenAI Codex. Byline left blank for review. These proposed proofs and their earlier project inputs await independent mathematical review. There is no formal verification or claim of priority.

## What the draft proposes

Let $\lambda$ be a partition of $ab$ and work in characteristic zero. A Durfee square is the largest square in the upper left corner of the diagram. Its side is $d_\square=\max\{i:\lambda_i\ge i\}$. For all sufficiently large $a$ and every $b\ge a$, [Theorem 1](Proof.md#1-statement) gives
$$
            \boxed{\qquad d_\square\le a^{1/(10^{14})}
                   \quad\Longrightarrow\quad
                         [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].\qquad}
$$
One may take any first $k=\lfloor a^{1/(10^{14})}\rfloor$ rows and any list of subsequent lengths at most $k$, subject to the partition condition. This includes full height with a last row of length one and $b=a+1$. The exponent is explicit and tiny. Even the cutoff $k=2$ requires $a\ge 2^{10^{14}}$. The proof gives no numerical onset.

The [earlier draft](../variable-prefix/Proof.md#1-the-comparison) allowed $\lfloor(\log a)^{.01}\rfloor$ unrestricted rows, with additional tests at larger ranks. This argument permits the row count and lower width to grow together as a fixed power of $a$, with no tests on the height, second row or sum of squares. In particular it covers every sequence with $d_\square=a^{o(1)}$. [The more general form](Proof.md#1-statement) permits a moving interval and exceptions.

**The unrestricted ordinary conjecture remains open.** In particular the proof does not handle every diagram with a large middle square. Every sufficiently large failure would have to satisfy
$$
      \sum_{i=k+1}^a(\lambda_i-k)_+>a^{9/10},
$$
by taking the zero-based interval of width $k$. The sum counts the boxes both below row $k$ and to the right of column $k$, since a failure has at most $a$ rows.

[Theorem 4](Proof.md#3-a-test-using-every-positive-excess) is a separate test using all positive excesses and negative deviations at an odd width. It needs no restriction on the Durfee square. It applies when the odd width stays below a fixed fraction of $a$, or when the first row has size at least a fixed positive multiple of $a^2$.

## How the two parts fit together

1. [The regular comparison](Regular.md) forces an odd width at which a bound for distinct monomials is nearly attained. Its precision is $a/(\log a)^{60}$. In the [large log fugacity range](Thermal.md), expanding only an initial part of each selected scalar progression leaves enough terms to estimate the integral, while the extracted part has an exact positive pairing formula.
2. [The two-row proof](Boundary.md) charges every positive auxiliary label, keeping only two leading variables. A [count of occupied positions](Boundary.md#31-the-occupancy-bound) uses the first column of a semistandard tableau and the total positive slack. The space for new singletons only has to contain the resulting shapes. [An integer partition estimate](Boundary.md#4-a-partition-estimate-for-the-two-row-coefficient) then bounds the error with room to sum all possible insertions. This argument also proves Theorem 4 without the regular comparison.

## A family separating the hypotheses

Put $\Lambda=\log a$, $b=a+1$, $B=\lfloor a^2/\Lambda^2\rfloor$, $l=\lfloor\sqrt{\log\Lambda}\rfloor$, $M=\lfloor\Lambda^{3/2}\rfloor$, $Q=\lfloor a/(4\Lambda^{3/2})\rfloor$ and $s=2+l+M$. With $k$ as above, take
$$
       \lambda=(A,B,\lfloor a/2\rfloor^l,Q^M,k^k,1^{H-s-k})
$$
with first part $A$ given by total size. Superscripts denote repetitions. Compute the [capacity](Proof.md#2-reduction) $\mathcal C_s$ using the rows through $s$, independently of $H,A$, and take $H=\lfloor\mathcal C_s\rfloor+k(k-1)$.

To see that these labels exist, $\mathcal C_s\ge(1+o(1))a/8$ by the following distinct choices. For each unordered pair of the $M$ axes of size $Q$, use one unit on both and a scalar exponent from zero to $\lfloor Q/(M-1)\rfloor-1$. The scalar budget required is $O(a^2/\Lambda^3)=o(B)$, and each of these $M$ coordinates uses at most $Q$ units. Conversely $\mathcal C_s\le a/4+o(a)$ by setting prices $\Lambda^{3/2}/a$ on axis two, $1/\log\Lambda$ on the next $l$ axes and one on the $M$ other axes. The first $1+l$ linear costs are $o(a)$, and the positive-part sum is at most $(1+a/\Lambda^{3/2})(1+\log\Lambda)^l=o(a)$. Thus $H$ is proportional to $a$ and $A\sim a^2$.

The Durfee side is $k$ and the new test applies. At rank $s$, the previous relative margin is unavailable since $R_{1,s}=\lfloor\mathcal C_s\rfloor$. The previous [long-row cutoff](../long-prefix/Proof.md#1-the-result) leaves all of the $Q$ rows, with total area asymptotic to $a/4$. The zeros through $a$ force a permitted starting width to be zero for an exceptional area of $a^{.9}$. After $\lfloor\Lambda^{.01}\rfloor$ rows, the next length $Q$ exceeds $a/\Lambda^{2.3}$. The previous sum of squares over the remaining $Q$ rows through $s$ is of order $a^2/\Lambda^{3/2}\gg B$, even if truncated after the first $H$ boxes as in [the earlier height test](../variable-prefix/Squares.md#5-a-height-test-and-a-sharper-sum). These are comparisons of sufficient conditions. They do not exclude other proofs for individual labels.

## Reproduction

Use Python 3.10 or later with assertions enabled and the standard library. Keep the sibling routines [exact.py](../ternary-deviations/exact.py), [full.py](../common-roots/full.py), [cluster.py](../common-roots/cluster.py), [characters.py](../ternary-interval/characters.py) and [powers.py](../durfee-interval/powers.py). From this directory run

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in ordinary excess occupied rectangles prefix phases orientation radii scales
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```

See the [review and evidence](REVIEW.md) for the scope of each check.
