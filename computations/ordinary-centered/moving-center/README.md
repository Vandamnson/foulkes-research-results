# A short third row in ordinary Foulkes multiplicities

[Paper](output/pdf/Center.pdf) · [Proof in text](Center.md) · [Internal review](REVIEW.md)

The draft proposes the ordinary characteristic-zero comparison for **all heights and all gaps** in the following range. For every fixed $\delta>0$, there are $\epsilon>0$ and $a_0$ such that for $b>a\ge a_0$ and $\lambda\vdash ab$,
$$
      \lambda_2\ge\delta a^2,\quad \lambda_3\le\epsilon a
        \quad\Longrightarrow\quad
            [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
There is no restriction on the sum below the first two rows. Both constants depend on $\delta$. The draft gives no numerical onset. The proof and its inputs are awaiting independent mathematical review. There is no formal verification, and the unrestricted conjecture remains open here.

## What this adds

The [column height calculation](../column-profile/Profile.md#1-statements) uses a fixed linear area bound below the first two rows. [Linear deviation](../thin-classes/Thin.md#1-the-comparison) supplies a linear bound on the changes from some common width, which itself can tend to infinity. The new argument works with the two partitions of changes from a frequently occurring width. Their symmetric groups are kept separate even for terms involving both of them.

In the interior the target adds a rectangle to the transposed deficit partition. The [dimension ratio](Center.md#2-a-choice-of-center) pays for the remaining errors. At the boundary the [highest-weight shift](Center.md#7-the-boundary-with-increasing-width) grows proportionally to the common width times the gap times $a$.

For instance take $a=m^2$, $b=a+1$, $h=\lfloor a/4\rfloor$ and put $h$ lower rows of length $m+1$, $a-2-2h$ of length $m$ and $h$ of length $m-1$ below the leading two. At $\lambda_2=\lfloor a^2/4\rfloor$ or at the largest legal second row, [Section 8](Center.md#8-a-growth-rate-in-the-interior) predicts $\log(T/S)=m\log m+O(m)$. Here $S$ and $T$ are the left and right multiplicities above. The [finite table](hook.txt) includes the square cases $m=3,4,5$ and four other tests.

## Reproduction

Use Python 3.10 or later with assertions enabled in this directory. Keep the sibling [character](../absolute-rows/classes.py), [weight](../sum-bound/characters.py) and [finite transposition](../column-profile/transposed.py) routines. The optional PDF build uses pdfLaTeX and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in pair moments width hook
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
python3 -B reading_copy.py
~~~

[Pair](pair.py) checks the joint permutation recurrence. [Moments](moments.py) compares the inverse moments with direct multiplicities. [Width](width.py) checks the dimension products, crossed pole coefficients and exterior orders. [Hook](hook.py) computes finite mixed examples. All character coefficients are calculated over the integers or rationals. The final log column in the hook table is rounded.
