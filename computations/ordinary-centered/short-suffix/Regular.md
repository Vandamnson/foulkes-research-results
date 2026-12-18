# The regular homogeneous estimate and the reduction in scale

Consider sequences as in [Theorem](Theorem.md) with $r=a^{o(1)}$, $0<\delta\le1/10$ fixed. We show that any sequence of failures $S>T$ has
\[
              b=a^{1+o(1)},\quad m=a^{2+o(1)},\quad k=a^{1+o(1)}      \tag{1}
\]
and a retained count saddle approaching the pole at least as fast as some negative power of $a$.

By the [quadratic theorem](https://hexagonmath.org/pdf/2612.00293v2#page=1) and [Strip](Strip.md) we can take $a<b<a^2$ and $m\ge a^{2-o(1)}$. Also $k\ge a^{1-o(1)}$. Otherwise on a subsequence the size below the first two rows would be $o(\min(a,\sqrt m))$ by the tail bound and $r=a^{o(1)}$, contrary to [the binary estimate](../binary-asymptotics/Connected.md).

Put $U=a^{1/2-\delta/2}$. Split $\lambda=(\alpha,\nu)$ at a gap in $[U,2U]$ as in Strip. Then the first three rows are retained. Use indices $0,\ldots,d$ for the retained letters and set $p=|\nu|$, $s=\ell(\nu)$. We have
\[
 d+1=a^{o(1)},\qquad s\le Ua^{-\delta/3},\quad
      p\le Ua^{o(1)},\quad \alpha_{d+1}-\nu_1\ge U a^{-o(1)}.        \tag{2}
\]
We first treat $b=a^{1+o(1)}$. This includes the auxiliary labels used below to reduce larger gaps.

## 1. Regular estimate

Use [Homogeneous](../quadratic-scale/Homogeneous.md) on $X=(X_0,\ldots,X_d)$ only, with
\[
 l_i=\alpha_{i+1}+d-i,\quad C=\tbinom{d+1}2,\quad
 n_*=\sum_i l_i/a=b+(C-p)/a,\quad
       x_0=1,\quad B_0=z h_{a-1}(x).
\]
The real saddle is the minimizer there for these slopes and has the indicated count mean by homogeneity. In this section assume $(1-z)^{-1}=a^{o(1)}$, and let $\tau=\min(1/500,\delta/100)$. With $P_f(Z,X)$ the product over all degree-$f$ sites on the retained letters, we claim
\[
 \begin{aligned}
 T&\ge D_\nu B_0^p z^{-b}x^{-\alpha} P_a(z,x)\exp(-a^{o(1)}),\\
 \frac ST&=(1+O(a^{-\tau/100}))\,
                     z^{b-a}P_b(z,x)/P_a(z,x)
                   &&(0\le b-a\le a^{\tau/8}).                    \tag{3}
 \end{aligned}
\]
Here $x^{-\alpha}=\prod_{i=0}^d x_i^{-\alpha_{i+1}}$. We spell out the changes to [the homogeneous coefficient proof](../quadratic-scale/Coefficient.md).

All the estimates in Homogeneous hold with this $n_*$, since the proofs require positive prescribed slopes, $n_*=a^{1+o(1)}$ and the stated regularity. In particular $M=z h_a(x)=a^{1+o(1)}$, $B_0/M=1+O(d/a)$, and (7) there applies to the sparse letters. Every retained exponent exceeds $a^\tau$, and reducing the chart exponent $\tau$ preserves its derivative bounds.

For $(n,f)=(b,a)$ or, in the indicated small gap range, $(a,b)$, the integral after [Extraction, (8)](Extraction.md) is at powers $Z^n X^l$ with numerator
\[
 \Delta(X) P_f(Z,X)\ \mathcal A_f(Z,X),\qquad
 \mathcal A_f=[s_\nu(Y)]\prod_{i,j}(1-Y_j/X_i)
                                \frac{P_f(Z,X,Y)}{P_f(Z,X)} .
\]
On the complex chart, put $B_f=Z h_{f-1}(X)$. As in (5) of the homogeneous coefficient proof,
\[
           B_f/B_0=1+O(a^{-1/2+\tau/8+o(1)}).
\]
Indeed at real radii consecutive degrees cost a factor $1+O(d/a)$. The first moments of each retained exponent in a degree-$f-1$ monomial are $O(1+y_i)$, and for $i>0$ bounded by $O(y_i)$, by the conditional geometric estimate, also at the tilted moduli. Multiplying by the log displacements gives the stated bound since $y_i/\sigma_i\le1/\sqrt M$. The same first-power estimate bounds $|Z|^j h_{f-k}(|X|^j)$ by $M(C_1 a^{o(1)})^{kj}$ for $k,j\ge1$. In fact extend by the zeroth letter and bound higher powers by the maximum monomial to the extra powers, using $|X_0|^{-1}\le2$ and $\max_i|X_i|^f\le\exp(a^{-1/2+\tau/8+o(1)})$. Thus (5) of Extraction holds, including $p^2/M\le a^{-\delta+o(1)}$.

At $x_i\le M^{-1/2}$ we have $l_i=B_0 x_i(1+O(M^{-1/2}))$. At larger radii $B_0 x_i\gg U$ with a power to spare. This and (2) verify (3) of [Dual](Dual.md) for $c=B_f X$, including on the complex chart. Since the relative change in $B_f$ times $p$ is $O(a^{-\delta/2+\tau/8+o(1)})$, (6) of Extraction gives
\[
        \mathcal A_f=(1+O(a^{-\tau/5}))D_\nu B_0^p r_\nu(B_0 x).    \tag{4}
\]
The product $r_\nu$ is positive with absolute log at most $a^{o(1)}$. The torus bound (7) of Extraction gives $D_\nu B_0^p\exp(a^{o(1)})$ on the entire real torus, absorbing a relative excess of $O((1+b-a)d/a)$ in the linear majorant for the nearby source.

The phase quotient of Section 2 of the homogeneous coefficient proof is exact. Under $(Z,X)\mapsto(Zt^{-f},tX)$ the amplitude acquires $t^{-p}$ by changing the suffix variables. Thus the total degree of the integrand with inverse monomials is $nf+C-p-\sum l_i=0$. The section, volume element and clusters use just the retained letters. The retained Hessian has exactly the homogeneous null direction before restriction. On the section the scaled bounds of that proof therefore apply directly. For the local integral of Section 3 there use $\log P_a(Z,X)$ with no fixed small letters. In the count residual the quantity $q+C/a$ in the upper estimate becomes $q+(C+p)/a$ with $q=b-a$ in the comparison, or $q=0$ for the target alone. The additional error $pR/(a\sqrt M)$, $R=a^{\tau/24}$, is smaller than $a^{-\tau}$. The logarithmic ratio estimate (7) there uses only the retained product. The amplitude (4) is symmetric on all retained letters. Hence the alternating division, Gaussian estimate and common normalization hold with (4). For the complement use the torus bound above and the loss (5) of Homogeneous on the retained product. Its logarithmic saving $R^2 a^{-o(1)}$ exceeds all the costs after dividing out $D_\nu B_0^p$. This proves (3).

## 2. A source bound and regular comparison

The following bound also applies near the pole, provided $B_0=a^{1+o(1)}$. For $0<z_S<1$,
\[
 S\le D_\nu B_0^p z_S^{-a}x^{-\alpha}P_b(z_S,x)
   \exp\{a^{o(1)}+p\log^+(z_S/z)+O(pdq/a)\},\quad q=b-a,           \tag{5}
\]
where $\log^+ t=\max(0,\log t)$. Indeed by branching $S x^\alpha z_S^a$ is at most $[s_\nu(Y)]P_b(z_S,x,Y)$. Apply (7) of Extraction with no cross factors and scale $B_* = \max(B_0,z_S h_{b-1}(x))$. Every higher term has $z_S^l h_{b-k}(x^l)\le B_*$ since $x_0=1$, $x_i\le1$ and $k,l\ge1$. Increasing the scale only improves $p^2/B_*$. The penalty is $(B_*/B_0)^p$, bounded as in (5) by the consecutive degree ratio $1+d/(a-1)$ in (3) of Homogeneous.

If $z\to0$, [Comparison](../quadratic-scale/Comparison.md) applies. For small $q$ use (3) with its level-ratio estimate (2). For larger $q$ take $z_S=z(a/b)^{3(1+u)}$ with $u$ as in that note, so $z_S h_b(x)\le z h_a(x)$ and $P_b(z_S,x)\le P_a(z,x)$. The extra log in (5) is $a^{o(1)}+q a^{-1/2+o(1)}$, which is $o(q)$ here. Thus $S<T$. In particular for $k\ge a^{1+\epsilon}$ with fixed $\epsilon>0$ we have $z\le a^{-\epsilon+o(1)}$ by the two positive indices in the last paragraph of Comparison, and
\[
                   \log T\ge(\epsilon-o(1)) b\log a.                \tag{6}
\]
Here $D_\nu B_0^p\ge1$ eventually since $B_0\gg p$ and $D_\nu\ge1/p!$.

If $z$ is bounded below and regular we therefore need only $m=a^{2+o(1)}, k=a^{1+o(1)}$. In [Interval](../quadratic-scale/Interval.md) use just the retained list and the reduced $\tau$ here. In the case $w\ge c\log a$ use (3) or (5) with $z_S=z$. At $q>a^{\tau/8}$ the log saving $q a^{-o(1)}$ absorbs the extra $q a^{-1/2+o(1)}+a^{o(1)}$. For $w=o(\log a)$ the interval count at $z$ differs from $b/a$ by at most $a^{-1+o(1)}$, since $|n_*-b|\le(C+p)/a=o(1)$. All small-gap errors in Section 3 there persist. For large gaps the source minimizer satisfies $\log^+(z_S/z)\le a^{-1+o(1)}$ by the optimizer inequality and count derivative there. Thus the same extra log bound applies, and (4) of Interval proves the comparison.

## 3. Larger gaps

If $b\ge a^{1+\epsilon}$ on a subsequence with $0<\epsilon<1$, [Peng's marker bound](https://hexagonmath.org/pdf/2612.01518v1#page=3) and $r=a^{o(1)}$ force $k\ge a^{1+\epsilon-o(1)}$. Use [the rectangle reduction](../quadratic-scale/Theorem.md), Section 3, with $h=d+1$ and $K=\lceil(h+\log a)^2\rceil$. Change only gaps with index at most $h$, keeping the suffix intact. The rectangles through height $h$ are available from the earlier proof, which at this step uses only the regular estimate for actual rectangles of subpower height. The retained last row still exceeds $\nu_1$ by at least the gap in (2), since each shortened gap is left at least $2Ka^2$. Some gap changes because
\[
 ab=\sum_{i=1}^h i(\lambda_i-\lambda_{i+1})+h\nu_1+p
\]
and $h\nu_1+p\le U a^{o(1)}$. The new area is $na$ with $2Ka\le n\le 2(K+1)h^2a+(h\nu_1+p)/a$. The second and third rows meet the hypotheses for (6) with $\epsilon/2$ and count $n$. Thus $T\ge\exp((\epsilon/2-o(1))n\log a)$ by multiplication of highest vectors.

For the source use its weight bound in $(\operatorname{Sym}^b V)^{\otimes a}$. The retained coordinates in each factor have at most $(b+1)^h$ possibilities. Distributing each of the $p$ other boxes to one of $a$ factors gives an upper bound $a^p$ for all remaining exponents with the prescribed totals. This gives $S\le (b+1)^{ha}a^p$, a contradiction since $K/h\to\infty$.

These reductions prove (1). If no fixed $\eta>0$ had $1-z\le a^{-\eta}$ eventually, a subsequence would be regular and excluded by Section 2. This proves the claimed restriction on the saddle.

