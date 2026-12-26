# The penultimate row at consecutive powers

Research draft of 26 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending, including for the earlier project inputs. Work in characteristic zero.

## 1. An effective bound

Let $b=a+1$ and $\lambda\vdash ab$. Write
$$
                S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Pad by zeros through row $a$ and set
$$
         t=\#\{i<a:\lambda_i=a\},\qquad \delta=\lambda_a .
$$

**Theorem.** Suppose $\lambda_{a-1}\ge a$. Then $S\le T$ whenever
$$
     \boxed{\quad b\ge1318\text{ even}\quad\text{or}\quad b\text{ odd}.\quad}    \tag{1}
$$
There is no upper condition on the individual rows. At odd $b$ there is no lower cutoff beyond $a\ge2$. The even cutoff is sufficient. The proof proceeds through a more local statement.

**Four-row criterion.** For $a\ge24$, both parities, the same comparison holds if $\lambda_{a-1}\ge a$ and $t\ge4$.

For $a\ge24$, within this penultimate-row range any failure must therefore have $1\le t\le3$, $\delta\le1$ and $b<1318$ even. This does not bound $a$ for unrestricted shapes. The ordinary conjecture remains open here.

The [earlier constant bound](../bounded-exceptions/Proof.md) used 191 exact rows. Its projection argument needed a supply of positions for a pair of neighboring binary orders. Here we show that **three groups** suffice. The leftover counts are small enough to apply the earlier project estimates on boxes moved from the rectangle with explicit cutoffs.

## 2. A projection in dimension five and higher

Take $a\ge24$ and $5\le N<a/2$. Let $U=\mathbb C^N$. For general elements $\ell_1,\ldots,\ell_a$ let $D=\prod_i\ell_i$. Write $L_{D,m}$ for projection of $D\otimes f$, $f\in\operatorname{Sym}^m U$, to the Pieri summand of type $(a,m)$, $0\le m\le a$.

**Lemma.** The kernel for $m<a$ is zero. At $m=a$ a basis consists of $\ell_i^a$ for $1\le i\le a$ and, when $a$ is odd, $D$ itself.

We use the [three-group argument](Three.md) for the coalesced product $x_1^{d_1}\cdots x_N^{d_N}$, with its prescribed list of first exponents, maximum $M$ and $4M\le a$. In particular, its entire kernel at $m=a$ consists of the span of
$$
            x_j^{a-u}x^v,\qquad v_j=0,\quad |v|=u,\quad 0\le u<d_j
$$
and the product itself for odd $a$. These are distinct weights. To see that the [single-coordinate first variation](../bounded-exceptions/Proof.md#3-moving-the-repeated-factors) works at this smaller dimension, fix a cyclic successor $i=i(j)$ for every $j$. Deform to the product of $x_j^{d_j}+\tau x_i^{d_j}$ over $j$, still split over $\mathbb C$. The nullity for general products is bounded by the dimension in the original kernel whose first variation lands in the original image, by [block elimination](../split-quadratic/Projection.md#1-a-coalesced-product).

For $0<u<d_j$, read weight $a-u$ at $j$. Only the variation of the factor centered at $j$ acting on a kernel monomial centered there can contribute. Every other center gives entry at most $3M<a-u$, as does the product itself. Varying a different factor on the given monomial would leave entry above $a$. Write $c$ for the outside first list $(d_p)_{p\ne j}$. At outside weight $c+v+d_j\varepsilon_i$ there are precisely the following candidates before projection.
$$
 \begin{array}{c|cc}
       &\text{first factor}&\text{second factor}\\ \hline
   \text{old} &x_j^{d_j} x^c & x_j^{a-u-d_j}x^{v+d_j\varepsilon_i}\\
   \text{variation} &x^{c+d_j\varepsilon_i}& x_j^{a-u}x^v
 \end{array}
$$

All outside first entries are at least $M-2$, and $M\ge3$. Split the outside positions into two groups of at least two each. For the variation, the first sum in each is at least $2(M-2)\ge M-1\ge u$. Contracting the groups to order $u$ uses every outside second letter, with exactly one nonzero term. The pure result pairs with the $j$th column, proving nonvanishing.

If $v_i<u$, choose $h\ne i,j$ with $v_h>0$. Among the other positions, excluding $i,j,h$, there are at least two. Divide these into two nonempty groups. Their inputs agree on the two lines of the table. Each first sum is at least $M-2\ge u-1$, so using all $s=u-v_i-v_h\le u-1$ second letters in an order-$s$ contraction works. This leaves pure first degree at least $2(M-2)-s\ge u-s$. Contract against position $i$ to order $u-s$. This kills the variation since $v_i<u-s$ and is nonzero on the old input since $v_i+d_j\ge u$. On the old input multiply all remaining outside columns. Their exponents $a-d_j-u,d_j$ are complementary to those at $j$. Full contraction finishes. By [the weight interpretation](../bounded-exceptions/Monomials.md#1-columns-and-projections), this separates the two projections.

Thus at most one direction remains per $j,u$, including $u=0$. The upper bound on nullity is $a$ plus one for odd $a$. The matching formula and [the independence and lower-degree arguments](../split-quadratic/Projection.md#4-lower-degrees) apply since $N\ge5$, proving the lemma. $\square$

## 3. Recovering the kernel character

For the four-row criterion use Pieri if $\ell(\lambda)>a$. By [four slots](../four-slot-transfer/Four.md#1-statements) take $\delta\le1$. Now
$$
           r=\#\{i<a:\lambda_i>a\},\qquad N=a-r=t+1\ge5.
$$
The case $N\ge a/2$ follows from the [previous consecutive comparison](../distinguished-site/Proof.md). In the remaining range use the projection lemma with this $N$ on the general fibers in the [width-$a$ quotient](../split-quadratic/Proof.md#2-using-width-a). The restricted first map is the stated projection at $m=a-\delta$. The calculation of its kernel uses polynomial extension at codimension $N-2\ge2$. We specify all changes needed at dimension five.

* For even $a$, the [distinguished-site argument](../distinguished-site/Proof.md#3-the-symmetric-source-and-the-first-image) works verbatim with this kernel. The second image at $\delta=0$ requires only $a\ge6$.
* For odd $a$, [the alternating first map](../split-quadratic/Proof.md#3-restricting-the-first-map) gives only the exterior power of quadratics as a possible loss at $\delta=0$. Its [splitting proof](../split-quadratic/Split.md#4-two-disjoint-groups) assumed $r\le a-6$. The same proof applies at $r=a-5$ here. Indeed let $h_1>\cdots>h_s>0$ be the strict parts of sum $a$ with $h_1\le r$. Then $\sum_{i\ge2}h_i\ge5$. For $s\ge4$ the two triples of edges still work. For $s=3$ we have $h_2\ge3$, sufficient for the second group $\{33,13,23,14,24\}$ alongside $\{11,12,22\}$. For $s=2$ we have $h_2\ge5$, so the same six edges from $\{1,2\}$ to $\{3,4,5\}$ are present. Both sets fit in $(a-1)/2$ slots since $a\ge25$. This is the only place where the stronger bound on $r$ was needed.

In either case a complement to the restricted kernel maps injectively even on restriction. The extra image vanishes on restriction and supplies the lost character. Taking the positive excess label above $a$ proves the four-row criterion. $\square$

## 4. The remaining at most three unit deficits

Again take $\ell(\lambda)\le a$, $\delta\le1$. With $t=0$ use [one deficit](../one-deficit/Comparison.md#1-moving-boxes-out-of-the-last-row). Assume $1\le t\le3$. At width $b$ the deficit list is $(b-\delta,1^t)$, so the number of boxes moved is
$$
                   J=b+t-\delta=b+K,\qquad K=t-\delta\ge0 .
$$

**Odd $b$.** Use [the alternating deficit-row bound](../binary-rows/Comparison.md#1-the-ordinary-comparison), Corollary 2. It requires $b\ge8K+10$ when $\delta=0$ and $b\ge8K+18$ when $\delta=1$. Both right sides equal $8t+10\le34$. To include **all** odd $b$, the [odd endpoint argument](Odd.md) below uses an independent reduction by monotonicity. It includes a finite character calculation and checks the smaller sizes also for $t\ge4$.

**Even $b$.** For transparency, direct substitution in [the repeated-parts theorem](../repeated-parts/Window.md#1-a-linear-increment-at-fixed-gap) already gives $b\ge749+264\cdot3=1541$. We can use the actual profile bounds in that proof. Its notation in formulas (3)–(4) specializes to
$$
    q=1,\quad m=r_{\rm block}=2,\quad
    u=t,\quad l=1+t,\quad p=2+t,\quad
    L=2+2t+K+3(2+t)+4=12+6t-\delta .
$$
Here the letter $M$ in that argument is $J$, not the maximum in Section 2 above. The even proof uses $J\ge44L$ and $b\ge43L$ in (4). The intermediate estimate $J\ge b-1$ there was used to reach $44L$ with a bound uniform in the unknown last row. Directly,
$$
              J-44L=b-528-263t+43\delta\ge b-1317.
$$
Also $43L\le1290$, $p\le5$, $12\le L\le30$, $J\le2(b-p)$ and $J/2\le a$. These inequalities suffice throughout Sections 3–7 of that proof. In particular the pivot restriction has $B=J-b+2p-2$, $p+B<L$ and $2B+u+2(p-2)\le 2L$. It forces a profile in any relation to have largest degree at least $(J-2L)/2\ge21L$. The same bound $J\ge44L$ supplies the initial and ordinary blocks in the marked construction. The repeated splittings and reverse count only use the retained-profile thresholds $L,21L$ and $L\ge12$. Thus the repeated-parts comparison applies for even $b\ge1318$.

The even estimate, the four-row criterion and the [odd endpoint proof](Odd.md) give (1). $\square$

## 5. The thresholds in perspective

Within $\lambda_{a-1}\ge a$ the theorem leaves only finitely many labels to decide. Their number can still be very large. The odd endpoint argument uses 375 positive limiting source labels and checks the target at just one width for each. The finite reduction and the character witnesses are given in [Odd.md](Odd.md). There is no assertion here about the rank of the canonical Foulkes–Howe map.
