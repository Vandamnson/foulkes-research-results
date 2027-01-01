# A rank estimate at one and two extra sites

Use the notation of [the occupied calculation](../mean-two/GeneralRow.md) and
[the two moments](../mean-two/EqualMean.md#4-euler-and-free-moments-at-higher-sites).
Fix
$$
 \begin{gathered}
   |\nu|=2m+2,\qquad m=\ell(\nu)\ge24,\quad q=\nu_1\ge5,\qquad
   \rho=\nu-(1^m),\qquad R=|\rho|=m+2,\\
   k=\ell(\rho)\le R/2,\qquad d=1,2,\quad
   r=d+1,\qquad s=m+2+d .
 \end{gathered}
$$
Write $\Delta f(n)=f(n+1)-f(n)$ and $d_\tau(n)=s_\tau(1^n)$,
continued polynomially in $n$. Let $A=H-1$ with $H=\sum_{j\ge0}h_j$,
$C=\sum_{j\ge1}(j-1)h_j$, $B=\sum_{j\ge1}(j-1)^2 h_j$,
$D=\sum_{j\ge1} j p_j$ and $\langle Y\rangle=[s_\nu]H^{-2}Y$.
Subscripts indicate Adams substitution.

**Proposition.** On the genuine free list of
[the line-slice calculation](LineSlice.md),
the three moments $\mathscr R,\mathscr T,\mathscr J$ satisfy
$$
                   12s^2(\mathscr T-2\mathscr R)\ge\mathscr J.              \tag{1}
$$
Thus the free list passes the adjacent scalar test. This proof
does not require finite character tables. Here $N=R-k\ge13$,
so the first paragraph of [the terminal argument](TwoFirst.md#1-the-determinant-and-the-shear-calculation)
excludes every final cut $t<m$ irrespective of the site count or
inner degree. Thus the hypotheses of the line-slice calculation hold.
The implication for the adjacent scalar follows by [the binary rank
estimate](../rank-compensation/Proof.md#4-the-binary-estimate), as in
[the equal-size proof](../mean-two/EqualMean.md).

## 1. A single coordinate

For a random weight with multiplicities in $\mathbf S_\rho\mathbb C^m$
write $Z$ for one coordinate. We first prove
$$
                        \Pr(Z=1)\ \ge\
          \frac{(m-1)R}{(m+R-1)(m+R-2)}>\frac14.                           \tag{2}
$$

By branching and the hook-content formula,
$$
 \Pr(Z=0)=\prod_{i\le k}\frac{m-i}{m-i+\rho_i},\qquad
 \frac{\Pr(Z=1)}{\Pr(Z=0)}
        =R\,\mathbb E\left[\frac1{m-1+\operatorname{ct}(e)}\right].
$$
Here $e$ is the last cell of a uniform standard tableau and
$\operatorname{ct}(i,j)=j-i$. Indeed removing this cell leaves shape
$\eta$ with probability $f^\eta/f^\rho$, where $f$ counts standard
tableaux. Its expected content is $2\kappa/R$, with $\kappa$ the
content sum of $\rho$. To recall why, the sum of all swaps on the
Specht module acts by the content sum, by writing the Casimir on a
tensor power as its diagonal term plus twice the swaps. Branching off
the last tensor position thus gives the last content as the eigenvalue
of the sum of the swaps involving that position. All swaps have equal
trace, proving the expectation.

By convexity the probability in (2) is at least
$$
          \frac{R}{m-1+2\kappa/R}
                 \prod_{i\le k}\frac{m-i}{m-i+\rho_i}.
$$
Moving a box from the bottom row to the first when $k\ge2$ weakly
decreases this lower bound. In fact put $u=m-1+\rho_1$,
$v=m-k+\rho_k$. The product ratio is $uv/((u+1)(v-1))$ and
the content sum increases by $u-v+1$. Thus we need
$2(u+1)(v-1)\ge R(m-1)+2\kappa$.
But $2\kappa\le R(\rho_1-1)-k(k-1)$ by summing the contents within
each row. The difference on the desired side is therefore at least
$$
     (m-2k-2)(m+\rho_1)+2R+k(k-1).
$$
This is clear for $k\le(m-2)/2$. Otherwise $m-2k-2\ge-4$,
$\rho_1\le m+3-k\le(m+7)/2$ and $k\ge(m-1)/2$, giving the
positive lower bound $(m^2-20m-37)/4$. Repeating the move gives
the row, proving (2).

## 2. Two positive differences

Put $L=m+2$, $D_m=d_\nu(m)=d_\rho(m)$ and
$$
        F(n)=d_\nu(n-2)=D_m\binom nL P(n-L),\qquad
        P(t)=\prod_{e\in\rho\setminus\{(1,1),(1,2)\}}(1+t/a_e),
                   \qquad a_e=m+1+\operatorname{ct}(e).
$$
Indeed the first column together with $(1,2),(1,3)$ in $\nu$ gives
the falling factorial by hook-content. With the Euler moments from
[the equal-size calculation (5)](../mean-two/EqualMean.md#4-euler-and-free-moments-at-higher-sites),
$$
    R_*=\langle A^s\rangle=\left.\Delta^s F(n)\right|_{n=0}
        =D_m\binom{s}d\Delta^dP(0)\ \ge\ D_m\binom md.                     \tag{3}
$$
To see the inequality, $P$ has $m$ factors with denominators no larger,
in row reading order, than $m+3,\ldots,2m+2$. Replacing them by these
larger denominators only decreases each forward difference at zero
by positivity on powers. For that list the two differences are
$m/(m+3)$ and $m(m-1)/((m+3)(m+4))$.

We will also need
$$
                      \langle h_2 H A^{s-2}\rangle
                                  \ \ge\ \frac9{49} R_* .                 \tag{4}
$$
Indeed for a horizontal strip $\nu/\tau$ of any size, its contribution
to $\langle h_j H A^{s-2}\rangle$ at $j=|\nu/\tau|$ is
$\left.\Delta^{s-2}d_\tau(n-1)\right|_{n=0}\ge0$. For width at least
two, the first column and $(1,2)$ give a positive multiple of
$n^{\underline{\ell(\tau)+1}}$ and all remaining factors have positive
coefficients after translating by $\ell(\tau)+1$, proving the sign as
in (3). For smaller width the degree is below $s-2$.

Retain the strips giving $\tau=\eta+(1^{m-1})$ with $\eta$ obtained
from $\rho$ by removing any one corner. They remove a last cell in
column one and one cell in a later column. Each contribution is
$$
     d_\eta(m-1)\binom{m+d}d\Delta^d P_\tau(0),\qquad
       P_\tau(t)=\prod_{e\in\eta\setminus\{(1,1)\}}
                        (1+t/(m+\operatorname{ct}(e))).
$$
Relative to $P$, all surviving denominators decrease by one and
the denominator $a$ of the removed corner, at least
$m+2-k\ge(m+2)/2$, is replaced by $m+1$.

Write $P_0(t)=P(t)/(1+t/a)$. We have
$$
 L_d=\frac{d\Delta^{d-1}P_0(1)}{\Delta^dP_0(0)}\le5,\qquad
 \frac{\Delta^dP_\tau(0)}{\Delta^dP(0)}
          \ge\frac{1+L_d/(m+1)}{1+2L_d/(m+2)}
          \ge\frac67 .
$$
For the first bound replacing every denominator by a larger one
increases $L_d$. For $d=1$ this follows from
$L_1=1+1/\Delta P_0(0)$. For $d=2$ use
$L_2=2+2\Delta P_0(0)/\Delta^2P_0(0)$. Vary one factor $1+zt$,
writing $u,v$ for the product of the remaining factors at $1,2$.
The derivative of the latter ratio in $z$ has sign opposite to
$v(u-2)+u\ge0$, since $v\le u^2$ and $u\ge1$.
Thus one can replace by $m+4,\ldots,2m+2$, giving
$L_1=(2m+3)/(m-1)$, $L_2=2(2m+3)/(m-2)$, both at most five.
The second bound follows by taking differences of $tP_0(t)$.

Lastly $\binom{m+d}d/\binom{s}d\ge6/7$ and
$\sum_\eta d_\eta(m-1)/D_m=\Pr(Z=1)>1/4$. Their product with the
difference ratio proves (4).

## 3. Euler moments and the small errors

Write $p=2m+2$. A convenient lower bound for the dimension is
$$
                             D_m\ge(5/2)^m.
$$
Indeed the logarithm of the Weyl dimension is concave on real dominant
weights. Every allowed $\rho$ is a convex combination of rectangles
$((R/j)^j)$ with $1\le j\le R/2$, by taking successive differences of
parts. On that rectangle Jensen applied to
$\log(1+R/(ju))$, convex in $u>0$, gives the lower bound
$j(m-j)\log(1+2R/(jm))$, since the mean of $v-i$ over $i\le j<v\le m$
is $m/2$. This bound is concave in $j$, as $j\log(1+x/j)$ for
$x>0$ is increasing and concave. At $j=1$ the bound exceeds $m-2$,
and at $R/2$ it is at least $m-2$ by $\log(1+x)\ge2x/(2+x)$.
Finally $\log(5/2)<11/12$ by degree six Taylor expansion of the
exponential.

Differentiating by total degree, with $F_0(n)=F(n)/(n-2)$, gives
$$
        C_0:=\langle C A^{s-1}\rangle
                =(p/s-1)R_*+(2p/s)\Delta^s F_0(0)
                \ \le\ (p/(s-2)-1)R_*\le R_* .
$$
Indeed the degree derivative on $H^l$ is $l H^l\sum_{j\ge1}p_j$,
so the pairing with $H^{n-2}\sum_{j\ge1}p_j$ gives $pF_0(n)$,
including $n=2$ by polynomial continuation.
Also $R_*=(s-2)\Delta^s F_0(0)+s\Delta^{s-1}F_0(0)$.
Here $\Delta^{s-1}F_0(0)\ge0$. The evaluations at $n\ge L$ give
$D_m/m$ for $d=1$, and for $d=2$ they give at least
$$
           D_m\left(\frac{2m+3}{m+1}-\frac{m+3}m\right)
$$
by $P(1)\ge(2m+3)/(m+3)$. At earlier indices only $n=2$ can
contribute. The coefficient of the linear term of $s_\nu(1^x)$
at $x=0$ is the character on a $p$-cycle divided by $p$ by
the power-sum formula, so $|F_0(2)|\le1/p$ by the border-strip rule.
The error $\binom{s-1}2/p$ is less than $D_m/m$.

Since $A^2+A_2=H(A(X)+A(-X))$, (4) and the nonnegativity used there
give
$$
   T_*=(s-1)\!\sum_{\substack{j\ge2\\j\ \mathrm{even}}}
                    \langle h_j H A^{s-2}\rangle-C_0,\qquad
                   T_*/R_*\ \ge\ (s-1)\frac9{49}-1 .                      \tag{5}
$$
The last Euler moment is
$$
 J_*=3s((s-1)T_*+\langle B A^{s-1}\rangle
              -(s-1)\langle C_2 A^{s-2}\rangle)
        +4\binom s3(\langle A_3 A^{s-3}\rangle-R_*)
        -6\langle D A^s\rangle .
$$

By [the difference signs and cycle estimates](../rank-compensation/Proof.md#3-bounding-the-second-moment)
we have
$$
 \begin{aligned}
             \langle B A^{s-1}\rangle &\le(q-1)C_0,\\
           -\langle C_2 A^{s-2}\rangle &\le C_0+64(q-1)q(m+1),\\
               \langle A_3 A^{s-3}\rangle &\le R_*+128(q-1)^2q(m+1).
 \end{aligned}                                                            \tag{6}
$$
Here are the details for the possible sign exceptions. At $i$ sites
the remaining difference
$R_{s-i}^\tau=[s_\tau]H^{-2}A^{s-i}$ is nonnegative unless
$\tau$ has width at most two and $s-i<\ell(\tau)+2$.
There is no exception at $i=1$ and each occupied site has degree at most
$q$. For $i=2,3$ the absolute Schur coefficients of the cycle trace
are bounded by those of the full product $CA$ or $A^3$ respectively.
Thus at a negative $R_{s-i}^\tau$ we allow twice the full product
multiplicity. There $|R_{s-i}^\tau|\le2m+2$, since only the evaluations
at $n=0,1$ can be nonzero and
$|d_\tau(-2)|\le m+1$, $|d_\tau(-1)|\le1$ by transposition,
$s-i\le m+1$.
Ignoring the occupancy condition bounds the full multiplicity by
$d_{\nu/\tau}(i)$, with an additional factor $q-1$ for $CA$.
To sum over $\tau$ of width at most two, fill the first two columns
of $\nu/\tau$ by arbitrary subsets of the $i$ letters, costing at most
$4^i$ choices including the lengths. The rest is a fixed straight
shape of width at most $q-2$, with dimension at most $q$ at $i=2$
and $(q-1)^2q/2$ at $i=3$ by the Weyl formula. This proves (6).

Finally
$$
                 -\langle D A^s\rangle
                     \le18R_*+p^2\sum_{n=1}^3\binom sn .                    \tag{7}
$$
Indeed in the finite difference at argument $n$, setting $l=n-2$,
[the same trace formula (5)](../rank-compensation/Proof.md#3-bounding-the-second-moment)
gives
$$
             [s_\nu]D H^l=d_\nu(l)
                 \frac{p l^2+2\kappa_\nu l-p^2}{l(l^2-1)} .
$$
At $l=-1,0,1$ use the power-sum expansion of $D$ directly.
Each $p_j$ against a row, column or empty partition gives absolute
coefficient at most one by the border-strip rule. This allows the
displayed error. Elsewhere the expression vanishes for $n<L$.
At $l\ge m$ the ratio lies in $[0,3]$, by its trace meaning and
$2\kappa_\nu\le(m+3)(m+2)-m(m-1)=3p$ from the most dominant shape
of this length.
Thus only $sF(s-1)$ can cost in this range. Its
ratio to $R_*$ is $1/\Delta P(0)$ or $2P(1)/\Delta^2P(0)$ according
as $d=1$ or $2$, both at most six by the same denominator comparison
as for $L_2$ (use $P(1)=1+\Delta P(0)$).
This proves (7).

Since $q\le s$ and $p\le2s$, the explicit additive errors in (6)
and (7) contribute at most
$$
       \frac{86s^7}{12s^2 R_*}\le
                \frac{8(m+4)^5}{m(5/2)^m}<\frac1{500}
$$
to $J_*/(12s^2R_*)$, by the initial value and decrease.
Combining the estimates gives
$$
 \frac{T_*-2R_*-J_*/(12s^2)}{R_*}
 \ \ge\ \frac34\left((s-1)\frac9{49}-1\right)-\frac52
                  -\frac9{s^2}-\frac1{500}\ >\ \frac3{10}.                 \tag{8}
$$

## 4. Removing the relation terms

Pass from Euler to free moments as in
[the moment correction (6)](../mean-two/EqualMean.md#4-euler-and-free-moments-at-higher-sites)
using $R=m+2$ in place of $m$ in the offset. Thus subtract from
$(R_*,T_*,J_*)$ the triples at $r<M\le R$, $r\le h\le M$,
$$
 \begin{gathered}
      b_h=h(s-M+1)-R-r,\qquad
      c_h=\begin{cases}
           \max(-b_h,0),&h=r,\\
           (-1)^{h-r-1}b_h,&h>r,
      \end{cases}\\
 e_M\binom Mh c_h
     \big(1,h,b_h^2-1+h(M-h)(M+1)+3sh^2\big).
 \end{gathered}
$$
If $M\ge4$, the same sum with coefficients $(-1)^{h-r-1}b_h$
and indices $0\le h\le M$ vanishes by degree at most three.
Subtracting it leaves just $0\le h\le r$, now with
$\max(b_r,0)$ at $r$. For $M=3$ only $r=2$ occurs, and we retain
$h=2,3$ directly.

Every retained term has $0\le h\le3$, $|b_h|\le2m+5<2s$.
Thus the quadratic factor of the last component is bounded absolutely
by $8s^2$ since $27s\le s^2$. After forming
$(\mathscr T-2\mathscr R-\mathscr J/(12s^2))/R_*$, the cost of
these terms is at most
$$
         \frac83\frac{(2m+5)\sum_{h=0}^r\binom Rh}{\binom m{r-1}}
                                     \frac{\sum_{M\le R}e_M}{D_m}.
$$
Here $M=3$ costs only $\binom32+\binom33=4$ in the binomial sum.

Set $w=\lfloor R/2\rfloor$. The nonnegative increments sum to $I_R$,
the centered multiplicity on $R$ sites. In degree $R$ that ring has
the character of the free symmetric algebra on the symmetric powers
of degrees at least two, by counting nonconstant sites and removing
the mean. For each profile with parts at least two, replace symmetric
powers of equal factors by ordered products. Its $\rho$ multiplicity
is bounded by the weight multiplicity in $\mathbf S_\rho\mathbb C^w$
at the sorted profile padded by zeros, by Cauchy. Different profiles
use different weights. Consequently
$$
      \frac{\sum_{M\le R}e_M}{D_m}\le
        \frac{d_\rho(w)}{d_\rho(m)}
            \le\frac{\binom{R+w-1}R}{\binom{R+m-1}R}=:f(m)
$$
by increasing all contents to those in a single row.
For $m=24,25$ and $r=2,3$,
$$
    \frac{(2m+5)\sum_{h=0}^r\binom Rh}{\binom m{r-1}} f(m)
                      <\frac1{25}
$$
by substitution. Under $m\mapsto m+2$ the prefactor increases
by at most $(13/12)(4/3)$ by consecutive ratios, while
$$
             \frac{f(m+2)}{f(m)}
                     =\frac{m(m+1)}{w(R+m+3)}
                          \prod_{i=0}^2\frac{R+w+i}{R+m+i}
                     \le(4/5)^3 .
$$
This proves the bound at every $m\ge24$. The total cost is at most
$8/75$, less than (8), proving (1). $\square$
