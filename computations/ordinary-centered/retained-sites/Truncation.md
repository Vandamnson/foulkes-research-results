# A bound on large losses

Work under [the theorem hypotheses](Theorem.md) with $J/D^2\to\infty$. In particular $D\to\infty$, $D=o(a)$ and $a\le D^2$. Use [the Fourier notation](../growing-odd/Fourier.md), where $w=s+it$ and $z=e^{w/2}$. Set
\[
       Z_a(s)=\frac{\sinh(as/2)}{\sinh(s/2)},\qquad
       X_\tau(m;s)=\mathbf S_\tau U_{m-1}(e^{s/2}).
\]
Write $L_*(s)$ for the leading character at this specialization. Let $(\log L_T)'(s)=K$, $L=a/(1+as)$ and $H=\sqrt D\,L$. The mean argument of [Large index](../growing-odd/LargeIndex.md) applies because $s\le D/J$, so $D/L\to0$. We will prove that losses
\[
                              v\ge J/(100a)                        \tag{1}
\]
on either side have total absolute contribution to the multiplicity at most
\[
                       e^{-sK} L_T(s)\exp(-c_0 D)                  \tag{2}
\]
for some absolute $c_0>0$ eventually. The proof works even when $J/a$ stays bounded.

## 1. Keeping the factorial for each site type

All real bounds below are at $s$, and absolute values discard the signs of the three prefactors. Write $E_{*,v}$ for the sum of these real values at loss $v$. For a type $(i,j)$ of size at least two used $b=b_{ij}$ times, let $W=\operatorname{Sym}^i P\otimes\operatorname{Sym}^jY$ and $m=f-i+j+1=a+O(D)$. Exterior Cauchy gives
\[
          \sum_{\kappa\vdash b} X_\kappa(m;s)\,\mathbf S_{\kappa'}W .
\]
By (6) and (3) of [Fourier](../growing-odd/Fourier.md), $X_\kappa(m;s)\le (C Z_a(s))^b f^\kappa/b!$. Schur–Weyl decomposition gives $\sum_\kappa f^\kappa\mathbf S_{\kappa'}W=W^{\otimes b}$. Thus the whole type is bounded in the two small alphabets, coefficientwise in the Schur basis, by
\[
             \frac{(C Z_a(s))^b}{b!}\, P^{\otimes ib}\otimes Y^{\otimes jb}.
\]
The factorial here is important for a growing number of sites. The prefactor degrees cost at most $C^v$ besides their individual small letters, by tensor inclusion and $s=o(1)$.

Using (2) of [Theorem](Theorem.md), the remaining holes and two singleton groups have lost $v,x,y$ boxes respectively. By the corner bound (5) of [Large index](../growing-odd/LargeIndex.md) their combined ratio to $L_*$ is at most
\[
       \frac{f^\delta}{f^\rho}\frac{f^\epsilon}{f^\eta}
                   D^{v+x+y}\left(\frac{C}{Z_a(s)}\right)^{v+x+y},
\]
where $\delta,\epsilon$ are the singleton labels before transposition. The hypotheses for the corner bound are just $D/L=o(1)$, $m=a+O(D)$ and label sizes at most $D$. When taking the two Schur coefficients, sum the tableau ratios against $f^{\rho/\delta}f^{\eta/\epsilon}$ from the tensor bounds. The result is one by cutting a standard tableau at each prescribed size. Hence at fixed counts the upper bound relative to $L_*$ is
\[
                \left(\frac{C D^2}{Z_a(s)^2}\right)^v
                           \frac{D^B}{\prod b_{ij}!}              \tag{3}
\]
by $v+x+y=2v+B$.

There are at most $C^v$ choices of counts **including** their ordering multiplier $B!/\prod b_{ij}!$. To see this, list the prefactor units and then the $B$ sites in order. Their positive costs sum to $v$ and there are at most $C^r$ types at cost $r$. Sum over compositions. Since $B\le v\le D$, $D^B/B!\le D^v/v!$. For $v\ge1$ this proves
\[
               E_{*,v}\le L_*(s)
                        \left(\frac{C D^3}{v Z_a(s)^2}\right)^v.   \tag{4}
\]

## 2. The tilt at the top of the character

Set $A=Da/J$. Then $A\ge1$ eventually since $J\le M_T/2=(Da+O(D^2))/2$. We have $as\ge c A-C$ with absolute constants. In fact if $as$ stays bounded then each term in the gap between the maximum half-weight and the tilted mean is of order $a$. More explicitly these terms are
\[
               \frac{h}{e^{sh}-1}-\frac{m}{e^{sm}-1},
                        \qquad h\le D,\quad m=a+O(D).
\]
At $as\to v<\infty$ the ratio to $a$ tends uniformly to $1/v-1/(e^v-1)>0$ with value $1/2$ at zero. For $as\to\infty$ the terms are uniformly asymptotic to $1/s$ since $sD\to0$. The same bounds follow with absolute constants by separating $as\le10$ and $as>10$. Consequently
\[
                       Z_a(s)\ge c a\exp(c' A)
\]
for absolute positive constants, by the geometric progression estimate of Fourier.

For (1), $D/v\le100 A$. Hence the ratio inside parentheses in (4) is bounded by
\[
                  C(D/a)^2 A e^{-2c'A}\le e^{-c'A}
\]
eventually, uniformly since $D/a\to0$. Thus each loss in (1) costs $\exp(-c'D/100)$ relative to the leading term. On the source $L_S(s)=O(L_T(s))$ by (4) or (6) of [Large index](../growing-odd/LargeIndex.md), both requiring only $D/L\to0$. There are at most $D$ losses. A weight coefficient at half-weight $K$ or $K+1$ costs at most $e^{-sK}$ times the real character, so the two Weyl terms together give (2).

## 3. Why the reference scale is sufficient

The comparison of the two **leading** multiplicities alone in (2) of [Large index](../growing-odd/LargeIndex.md) holds with no use of $D^{3/2}=o(a)$. In that proof keep just the leading terms in (9). The hypotheses used are $D/L\to0$, the product quotient for $c=1$, and the $d$-box estimate for $c\ge3$. Equivalently use the unmarked comparison of [Groups](Groups.md) at $v_0=0$.

In particular the leading gap is at least $D^{-C}e^{-sK}L_T(s)$ eventually for some absolute $C$. To check this by sequences, for $sH\to\infty$ use $1-e^{-s}\gg1/H$, $\Delta\gg1/D$ and $H\le a\sqrt D\le D^{5/2}$. For bounded $sH$ use $K=O(a\sqrt D)$ and $L_T(0)\ge e^{-sK}L_T(s)$ by convexity. The center estimate is then bounded below by a positive constant on this subsequence times $D^{-1}(a\sqrt D)^{-3}e^{-sK}L_T(s)$. One can take, for example, $C=12$ after increasing the onset. Thus (2) is negligible compared with that gap.
