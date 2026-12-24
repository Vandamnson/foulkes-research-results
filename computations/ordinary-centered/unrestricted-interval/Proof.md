# Two unrestricted lists of rows in the ordinary Foulkes comparison

Research draft of 24 December 2026. We work in characteristic zero. All arguments here, including the project results on which they depend, await independent review.

## 1. Statement

Pad $\lambda\vdash ab$ with zeros, $b\ge a$, and write
$$
    S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a],\quad
    d_\square=\max\{i:\lambda_i\ge i\},\quad \Lambda=\log a,\quad C=10^{13}.
$$
Here $d_\square$ is the side of the Durfee square.

**Theorem 1.** For all sufficiently large $a$, uniformly in $b\ge a$,
$$
             \boxed{\qquad d_\square\le a^{1/(10^{14})}
                         \quad\Longrightarrow\quad S\le T .\qquad}             \tag{1}
$$
There is no condition on the height or any individual length other than the square bound. Equivalently with $k=\lfloor a^{1/(10^{14})}\rfloor$, the first $k$ rows are arbitrary and every row below them can have any length up to $k$ subject to the partition condition.

More generally put
$$
 D_K(r,d)=\sum_{i=K+1}^a \big((r-\lambda_i)_++(\lambda_i-r-d)_+\big).
$$
For sufficiently large $a$ we have $S\le T$ if $D_K(r,d)\le a^{9/10}$ for nonnegative integers $r,d$ with either
$$
 \begin{array}{ll}
        r=0,&3\le K\le a^{1/(10C)},\quad d\le a^{1/(10C)},\\
        \text{arbitrary }r,&3\le K\le a^{1/(30C^2)},\quad d\le a^{1/(30C^2)} .
 \end{array}                                                                  \tag{2}
$$
Taking $K=d=k$ gives (1). The exponent is very small. The argument supplies no usable onset and leaves the ordinary conjecture open for unrestricted diagrams.

### 1.1. The two changes

The [previous comparison](../variable-prefix/Proof.md) allowed $(\log a)^{.01}$ unrestricted leading lengths. At larger ranks it required further tests. Two changes let us keep the rank in (2) without those tests.

* We extend the [regular comparison](../durfee-interval/Interval.md) to give an absolute error of $a/(\log a)^{60}$ at an odd width on a hypothetical failure. This needs estimates at a larger log fugacity than in that comparison. We retain part of every symmetric scalar progression in the integral. It supplies curvature even if almost all later variables have small radii.
* At such an odd width keep only rows one and two as leading variables. We bound the longest row of an **occupied** singleton shape. Its size can be far smaller than the first row of the auxiliary diagram. An estimate for ordinary integer partitions then pays for all the inserted labels. No estimate for a growing-dimensional alternating integral at the boundary is needed.

## 2. Reduction

Suppose there are failures $S>T$ for $a\to\infty$ in (2). We may take $b>a$, $\ell(\lambda)\le a$ by the diagonal case and Pieri. Write
$$
 B=\lambda_2,\qquad q=\lambda_3,\qquad R=a^2/B,\qquad g=b-a .
$$
Use $\lesssim$ for an upper bound up to a fixed constant and $\gg$ for a ratio tending to infinity. The following size estimates follow by [the growing-rank reduction, Section 1.2](../durfee-interval/Interval.md#12-inputs-and-deductions).
$$
 \begin{gathered}
  g=o(a),\quad \lambda_1\sim a^2,\quad R\to\infty,\quad R\lesssim\Lambda^2,\quad
      a/(1+\log R)\lesssim q\lesssim aR^2,\\
        r\lesssim a^{4/5}\Lambda^5,\qquad gr\lesssim a(1+\Lambda^8).             \tag{3}
 \end{gathered}
$$
We give the dependence on rank. The relative gap, quadratic second-row and full-column bounds used there give $g=o(a)$, $B=o(a^2)$ and $\lambda_a<6g$. Thus $r\le\lambda_a+a^{9/10}=o(a)$. The absolute row bound gives $q=O(a^{3/2})$, so $Kq+a(r+d)+a^{9/10}=o(a^2)$. This bounds the area below row two. Hence $\lambda_1\sim a^2$ and the first-row estimate applies, giving area at most $a^{9/5}\Lambda^5$. Compare with $(a-K)r-a^{9/10}$ to bound $r$. The same redistribution, third-row and rank-two variation estimates as there give the remaining bounds. They have fixed parameters. In particular the rank bound in the earlier regular theorem is unnecessary for these deductions.

For odd $j\ge1$ put
$$
  R_{j,K}=a-\sum_{i=K+1}^a|\lambda_i-j|,\quad
  \mathcal L_K(p)=\sum_{v\in\mathbb Z_{\ge0}^{K-1}}(1-p\cdot v)_+,\qquad
  \mathcal C_K=\min_{p_i>0}\left(\sum_{i=2}^K p_i\lambda_i+\mathcal L_K(p)\right).
$$
Define $E_*=a\Lambda^{-60}$. The two propositions below cover the two sides of this test.

**Proposition 2.** On a sequence of failures as above, for all sufficiently large terms there exists an odd $j\ge1$ such that
$$
                         \mathcal C_K-R_{j,K}\le E_* .                         \tag{4}
$$
See [the regular argument](Regular.md) and its [large-fugacity estimates](Thermal.md).

**Proposition 3.** A sequence satisfying (2), (3) and (4) with $S>T$ cannot exist. See [the two-row argument](Boundary.md). In fact this part only needs (2) to bound $K$ and $j$.

Together the propositions prove Theorem 1 by contradiction. The two proofs may choose different chains of intermediate degrees. Each starts from the same assumed strict failure.

### 2.1. Consequence for fixed intervals of powers

If $\sigma$ is any fixed number in $(0,1/10]$, the proofs below use only $D_K\le a^{1-\sigma}$, with the size bounds in the first line of (2) replaced by $a^{\sigma/C}$ and those in the second by $a^{\sigma/(3C^2)}$. In the reduction above use $a^{1-\sigma}$ for the error. This gives the same conclusion with an onset allowed to depend on $\sigma$.

## 3. A test using every positive excess

The boundary argument also gives a criterion with no interval or Durfee hypothesis. For an integer $j\ge1$ let
$$
   D_j^-=\sum_{i=3}^a(j-\lambda_i)_+,\qquad
   C_j^+=\min_{p_i>0}
       \left(\sum_{i=2}^a p_i(\lambda_i-j)_+
           +\sum_{v\in\mathbb Z_{\ge0}^{a-1}}(1-p\cdot v)_+\right).
$$
Thus one subtracts the width before computing the capacity and includes **all** remaining positive budgets. A zero-budget coordinate can be dropped by pricing it at one.

**Theorem 4.** Fix $0<\delta_1<1$. For sufficiently large $a$, suppose some positive odd $j$ satisfies $j\le(1-\delta_1)a$ or $\lambda_1\ge\delta_1 a^2$. Then
$$
     \boxed{\qquad C_j^++D_j^-\le a+2a/\Lambda^{60}\quad\Longrightarrow\quad S\le T .\qquad}                       \tag{5}
$$
In particular a failure with $\lambda_1\ge\delta_1 a^2$ would have a strictly larger value at **every** odd width. This part is independent of the regular coefficient calculation in this directory.

**Proof.** Suppose there is a sequence of failures under these conditions. First we show $\lambda_1\ge(\delta_1/2)a^2$ eventually. This needs an argument only when $j\le (1-\delta_1)a$. By the quadratic second-row result, $B=o(a^2)$. Set $B'=(B-j)_+$ and $q'=(q-j)_+$. If $B'=0$ every excess below row two is zero. Otherwise $B'\ge1$ and $q'\le B'$. The two-axis integral for $C_j^+$ gives $B'q'\lesssim a^3$, so $q'\lesssim a^{3/2}$. Apply [the geometric product test](../durfee-interval/Interval.md#13-deducing-the-height-bounds) to the excess budgets at mass $3a$. Since $C_j^+<3a$, we have
$$
        \prod_{i=3}^a(1+2(\lambda_i-j)_+/(3a))<9a^2/(2B').
$$
Taking logarithms and using $\log(1+x)\ge x/(1+x)$ shows $\sum_{i=3}^a(\lambda_i-j)_+\lesssim(a+q')\Lambda=o(a^2)$. Hence $\lambda_1\ge ab-B-(a-2)j-o(a^2)\ge(\delta_1/2)a^2$.

The [relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs), [quadratic second-row](../quadratic-second/Second.md#1-result-and-outline) and [first-row](../binary-minors/Minors.md#1-the-first-row) results give $g=o(a)$, $B=o(a^2)$ and $\sum_{i\ge3}\lambda_i\le a^{9/5}\Lambda^5$. Hence $\lambda_1\sim a^2$. The [redistribution bound](../redistribution/Comparison.md#1-the-proposed-bound) gives $B\gtrsim a^2/\Lambda^2$, and [the third-row result](../third-row/Third.md#1-results) gives $q\gtrsim a/(1+\log R)$. At the odd width in (5), $(a-2)j\le D^-_j+\sum_{i\ge3}\lambda_i$ gives $j=O(a^{.81})$. These are all the size estimates needed by [the two-row proof](Boundary.md), which now yields a contradiction.

To deduce Proposition 3 from Theorem 4, $R_{j,K}>0$ in (4) eventually by $\mathcal C_K\gtrsim(Bq)^{1/3}\gtrsim a\Lambda^{-.68}$, using the two-axis positive-part integral. Thus $j\le r+d+(a+a^{.9})/(a-K)=O(a^{.81})$. With the variant of Section 2.1 use $a^{1-\sigma}$ in this bound. Take a minimizing price for $\mathcal C_K$ and extend it by ones. Evaluating the new objective there and dropping subtractions in the first $K$ budgets gives
$$
  C_j^++D_j^-\le \mathcal C_K+\sum_{i>K}^{a}|\lambda_i-j|+Kj
                  \le a+E_*+Kj\le a+2E_* .
$$
Since $j=o(a)$ we may take $\delta_1=1/2$, proving the proposition. $\square$
