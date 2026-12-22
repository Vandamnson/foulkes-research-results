# Long columns in binary extraction

Research note of 21 December 2026. The results below concern a single factor in the ordinary Foulkes calculation. They await independent mathematical review. The sign of the full comparison remains open.

## 1. The scalar factor

For inner degree $f\ge1$ let
$$
 V_f=1+q+\cdots+q^{f-1},\qquad
 Z=zV_f,\qquad C_f(z)=\prod_{i=0}^f(1-zq^i),\qquad
 R_\tau(z)=\frac{s_\tau[Z-1-q^{-1}]}{C_f(z)} .
$$
Brackets denote plethysm, including subtraction of virtual alphabets. In the [binary extraction](../prefix-area/Prefix.md#3-a-formal-truncation-before-differentiation) of $h_n[h_f]$, first fix all factors of transverse degree at least two. Suppose there are $m$ of them and set $A=n-m\ge0$. The scalar on the remaining transverse Schur character $s_\tau(X)$ is $[z^A]R_\tau(z)$. Indeed the pure binary factors give $1/C_f(z)$ and the singletons give the Cauchy kernel on $X$ and $zV_f$. The two cross factors divide by $H(X)H(X/q)$, removing the letters $1,q^{-1}$ in the scalar alphabet. The remaining Weyl factor $1-q$ is separate.

For a nonempty $\tau$ delete its first column to obtain $\sigma$, then delete one more for $\eta$ and another for $\theta$. Deleting from the empty diagram leaves it empty. Let
$$
 l=\ell(\tau),\qquad h=\ell(\sigma),\qquad g=\ell(\eta),\qquad
                       n(\lambda)=\sum_{i\ge1}(i-1)\lambda_i .
$$
The first three column heights are $l,h,g$. For a series in $z$ with Laurent coefficients in $q$, order means the lowest power of $q$ over all $z$ degrees. The leading monomial uses the least $z$ degree among those attaining that order.

## 2. Two approximations with exact errors

**Proposition 1.** Define
$$
 U_\tau(z)=\frac{(-1)^l}{1-q}
 \left(\frac{q^{-l}s_\sigma[Z-1]}{1-z}
             -\frac{q\,s_\sigma[Z-q^{-1}]}{1-zq^f}\right).
$$
For $f\le l+1$, $R_\tau=U_\tau$. Otherwise the leading monomial of $R_\tau-U_\tau$ is
$$
           (-1)^{h+g}z^{l+2+|\theta|}q^{v_1},\qquad
                   v_1=\binom{l+2}2+1-h+n(\theta).                           \tag{1}
$$

**Proposition 2.** Suppose $h>0$ and define
$$
 T_\tau(z)=\frac{(-1)^{l+h}(q^{-l}-q^{1-h})}{1-q}
             \prod_{i=1}^{f-1}(1-zq^i)\,s_\eta[Z].
$$
For $f\le h$, $R_\tau=T_\tau$. Otherwise the leading monomial of $R_\tau-T_\tau$ is
$$
           (-1)^{l+g}z^{h+1+|\theta|}q^{v_2},\qquad
                     v_2=\binom{h+1}2-l+n(\theta).                           \tag{2}
$$
Both errors can therefore be delayed by the part of the diagram beyond the third column. The formulas give the earliest possible error over all unused counts. A particular coefficient of $z$ may have a later error.

## 3. Proof

**Scalar orders.** In $s_\lambda[Z-1-q^{-1}]$ a term uses two vertical strips, one for each subtracted letter, and a remaining ordinary Schur character. Write $\lambda^{(-d)}$ for deletion of the first $d$ columns. The remaining diagram contains $\lambda^{(-2)}$. Its scalar exponent is at least $n(\lambda^{(-2)})$, by strict increase down columns. The $q^{-1}$ strip costs at most $\ell(\lambda)$. Hence
$$
       \operatorname{ord}_q s_\lambda[Z-1-q^{-1}]
                          \ge n(\lambda^{(-2)})-\ell(\lambda).
$$
When $f\ge\ell(\lambda)$ this is attained at the least possible $z$ degree $|\lambda^{(-2)}|$. Indeed at that degree the two-column part in the skew expansion has column lengths $u=\ell(\lambda),v=\ell(\lambda^{(-1)})$. Its scalar is $(-1)^{u+v}s_{(u,v)}[1+q^{-1}]$, with leading coefficient $(-1)^{u+v}$ at $q^{-u}$. The complementary skew shape is the translated straight diagram $\lambda^{(-2)}$. Its least scalar term has coefficient one, by filling row $i$ with the $i$th letter of $Z$.

For a single subtracted letter $1$ the corresponding bound is $n(\lambda^{(-1)})$, with sign $(-1)^{\ell(\lambda)}$ at the least $z$ degree if $f\ge\ell(\lambda)$. For $q^{-1}$ subtract $\ell(\lambda)$ in the bound. In all three bounds replacing $s_\lambda$ by $s_{\lambda/(j)}$ lowers the bound by at most $j\ell(\lambda)$. To see this use the horizontal strip rule. After deleting the fixed first columns, removing $j$ boxes still loses at most $j$ boxes and the height cannot increase.

**The first column.** Dual Jacobi–Trudi expanded along its first row gives, at any alphabet $W$,
$$
     s_\tau[W]=\sum_{j=0}^{\tau_1-1}(-1)^j
                         e_{l+j}[W]s_{\sigma/(j)}[W].
$$
For $W=Z-1-q^{-1}$, the elementary factor at $d=l+j$ is
$$
        e_d[W]=\frac{(-1)^d}{1-q}
             \sum_{i=0}^d(-1)^i e_i[Z](q^{i-d}-q).
$$
Extend the sum over $i$ to all nonnegative integers. The $i=d+1$ term vanishes. Sum the two resulting cofactor series by the horizontal strip rule, adding back $q^{-1}$ and $1$ respectively. The two elementary products are $\prod_{i=1}^f(1-zq^i)$ and $\prod_{i=0}^{f-1}(1-zq^i)$. Division by $C_f$ gives $U_\tau$.

The error is zero for $f\le l+1$. Otherwise the first omitted elementary term, with the sign for original minus extended, is $q e_{d+2}[Z]$. For fixed $j$ the error order is at least
$$
          \binom{l+j+2}2+1+n(\theta)-h-jh .
$$
This is strictly greater than $v_1$ for $j>0$. For $j=0$ the leading term is exactly (1) by the scalar orders for $\sigma$. Dividing by $C_f$ preserves the leading monomial since $1/C_f$ has no negative powers and constant coefficient one in $z$. This proves Proposition 1.

**The second column.** For $u=1,q^{-1}$ repeat the cofactor calculation in $s_\sigma[Z-u]$. Now the elementary factor is $\sum_{i=0}^d(-u)^{d-i}e_i[Z]$ with $d=h+j$. Extending it replaces the Schur function by
$$
                    (-u)^h s_\eta[Z]\prod_{v\in Z}(1-v/u).
$$
In $U_\tau$ the two linear denominators cancel against these products, giving $T_\tau$. The first omitted term with the sign of original minus extended is $u^{-1}e_{h+j+1}[Z]$.

If $f\le h$ both extensions are exact. Otherwise, including the prefactor in $U_\tau$, the $u=1$ error has order at least
$$
                       \binom{h+j+1}2-l+n(\theta)-jg .
$$
Only $j=0$ can attain $v_2$. Its leading coefficient and degree are as in (2), by the one-letter calculation for $\eta$. The $u=q^{-1}$ error has order at least $\binom{h+j+1}2+2+n(\theta)-g-jg$, strictly higher. The first-column error has $v_1>v_2$ whenever present. This proves Proposition 2.

## 4. Which counts can survive

Use $v_i=+\infty$ when the corresponding error vanishes. First suppose $A\ge|\sigma|$ and
$$
                    B<\min\{v_1,\ 1+f(A-|\sigma|)-h\}.
$$
Then through $q^B$ we have
$$
      [z^A]R_\tau(z)
          =\frac{(-1)^l q^{-l}}{1-q}s_\sigma[V_f-1]
          =\frac{s_\tau[V_f-1-q^{-1}]}{\prod_{i=1}^f(1-q^i)} .
$$
The first term of $U_\tau$ gives the full evaluation at $z=1$ of its numerator. The second starts at least at $1+f(A-|\sigma|)-h$. For the last equality multiply by $1-z$ and set $z=1$. In the determinant proof the error after multiplication has a denominator regular at $z=1$, with constant coefficient one in $q$. Thus this specialization preserves the error bound. In particular the answer through that grade is independent of $A$.

For example, let $p$ be the total size below the binary rows and $a=\min(n,f)$. If $p\le a$ and $B<\binom{l+1}2$ this conclusion always applies. Indeed $2m+|\tau|\le p$ gives $A-|\sigma|\ge l$, and $f\ge a\ge l$. Thus $1+f(A-|\sigma|)-h\ge1+l^2-l\ge\binom{l+1}2$ and (1) gives the other bound.

Suppose now $h>0$ and $B<v_2$. Put $r=A-|\eta|$. Through $q^B$ the coefficient is zero unless $0\le r\le f-1$ and $g\le f$. In that interval it is
$$
    [z^A]R_\tau(z)=
         \frac{(-1)^{l+h+r}(q^{-l}-q^{1-h})}{1-q}
              q^{\binom{r+1}2}\binom{f-1}{r}_q\,s_\eta[V_f]                   \tag{3}
$$
through the requested grade. The Gaussian polynomial comes from choosing $r$ distinct integers between one and $f-1$. The first exponent on the right is $\binom{r+1}2+n(\eta)-l$, with leading coefficient $(-1)^{l+h+r}$.

**Consequence for a fixed tail.** Keep the notation $p,a$ from the example and allow arbitrary $p$. Each of the $m$ fixed factors has transverse degree at least two. Thus $2m+|\tau|\le p$ and $n\ge a$. If a contribution through $q^B$ survives under the hypotheses of (3), then
$$
 \begin{aligned}
         r&\le\sqrt{2(B+l)},\\
         |\eta|&\ge2a-p+l+h-2\sqrt{2(B+l)},\\
         l+h&\le p-a+\sqrt{2(B+l)} .
 \end{aligned}                                                                \tag{4}
$$
Indeed $r=n-m-|\eta|\ge a-p/2+(l+h-|\eta|)/2$, and $|\eta|+l+h\le p$. All other scalar powers of the fixed factors are nonnegative. In particular for $p\le a$ and $\binom{h+1}2>B+l$ there is no contribution through $q^B$. In that case $l+h\ge2h\ge\sqrt{h(h+1)}>\sqrt{2(B+l)}$, contradicting (4).

These restrictions concern the singleton shape $\tau$ after incorporating both exterior factors. Multiplication by the remaining nonlinear characters can produce a different tail $\nu$. The signs in (3) vary, so these results alone give no comparison of the full multiplicities.
