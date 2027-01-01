# High variation or a large gap

This appendix uses [the two binary rows](Binary.md) and
[the one-coordinate estimate](Concentration.md). Suppose
$$
 \begin{gathered}
  b=a+g>a,\quad n=b-2,\quad m_0=a-2,\quad
  \lambda=(A,B,\nu)\vdash ab,\quad B>a,\quad \ell(\nu)\le m_0,
       \quad q=\nu_1\le a,\\
  k=(B-a-1)/a,\quad x=B-a,\quad p=|\nu|,\qquad
  M=\frac1a\min_z\sum_{i=1}^{m_0}|\nu_i-z| .
 \end{gathered}
$$
Pad by zeros. Assume $a\to\infty$, $g=o(a)$, $k=o(a)$,
$k\ge1/2-o(1)$, and, for every fixed $\eta>0$, only $o(a)$
of the first $m_0$ parts of $\nu$ are at most $(1-\eta)a$.
We show that eventually
$$
       \boxed{\quad M+g\ge 10^6\log a\quad\Longrightarrow\quad
                                  S_b\le T_b .\quad}                  \tag{1}
$$
No condition on $A-B$ beyond dominance is required.

## 1. The rank increase

Write $D=a-p/n$, $D_r^*=\dim S_\nu\mathbb C^r$, and
$M_n=a^{-1}\min_z\sum_{i=1}^n|\nu_i-z|$.
The extra $g$ zeros on padding to $n$ give
$M_n\ge M+(1-o(1))g$, since every median through rank $n$
is asymptotic to $a$. In particular $M_n\ge10^5\log a$ in (1).
Also $D\ge aM_n/n$ and $nD=A+B-2a\ge2x$.

The Weyl dimension increase is
$$
     D_n^*/D_{m_0}^*\ge \exp((\log4-o(1))ag).                         \tag{2}
$$
Each of the $g$ successive factors, for $m_0\le r<n$, is
$\prod_{i=1}^r(1+\nu_i/(r+1-i))$.
The logarithm divided by $a$ has uniform lower limit at least
$\int_0^1\log(1+1/s)\,ds=\log4$. Indeed first omit the terms
with $r+1-i<\eta a$ and the $o(a)$ rows shorter than
$(1-\eta)a$, then let $\eta$ tend to zero.

By (3) in Binary, with $H(y)=(1+y)(1+1/y)^y$,
$$
      S_b\le (b+1)^2 D_{m_0}^* H(B/a)^a
             \begin{cases}
                 2/m_0! & g\le10\log a,\\
                 1 & g>10\log a .
             \end{cases}                                            \tag{3}
$$
Indeed the scalar dimension there is
$\binom{m_0+B}{m_0}\le\binom{a+B}a\le H(B/a)^a$
by the binomial formula. When $g\le10\log a$ the hypothesis
of (1) ensures $M\ge1000\log a$, so the permutation trace bound
(4) in Concentration applies at rank $m_0$.

## 2. When $k\to\infty$

In $W=S_\nu U_n$ use the subspace $W^+$ of the concentration
lemma. It is the sum of the raw weight spaces of transverse
degrees $r_i<a-7D/8$ at every site. Under the complementary
identification these have available binary degrees
$a-r_i>7D/8\ge1.7k$ eventually, since $n\sim a$ and $nD\ge 2x$.
Take $m=\lfloor k\rfloor$. By (4) of Binary and (1) of Concentration,
$$
                T_b\ge a^{-O(1)}
                        \frac{D_n^*(m+1)^n}{n!}.                    \tag{4}
$$
In particular
$$
               H(B/a)/(m+1)\le \mathrm e+o(1)
$$
since $B/a=1+k+1/a$. As $n\ge a-1$, a possible missing power of
$m+1$ costs at most a polynomial. For $g\le10\log a$ the ratio
$n!/m_0!$ costs $\exp(O(g\log a))$, absorbed by (2) even after
allowing the base $\mathrm e+o(1)$ and all polynomial losses.
For $g>10\log a$ the entire factorial $n!$ costs at most
$\exp((1+o(1))a\log a)$, again absorbed. This proves the comparison
in this range.

## 3. When $k$ is bounded

Here $A-B=nD-2x\gg b$, with the ratio tending to infinity. Put
$j=b-1$ and $F=\lceil 2x/j\rceil$. Use the centered version
$W=S_\nu V_j$ of the concentration lemma. The subspace $W^+$
has degree at most $a-1-F$ at each site eventually, since $D$
diverges and $F$ stays bounded. In particular
$$
         T_b\ge
         \dim\left(R_x^{\le F}(j)\otimes W^+\right)^{\mathfrak S_j}
         \ge \frac{\dim R_x^{\le F}(j)\cdot D_n^*}{2j!}.              \tag{5}
$$
Here $R_x^{\le F}(j)$ denotes scalar polynomials killed by
simultaneous translation, of total degree $x$ and degree at most
$F$ at each label. The first inequality is the
[marked-site lift](../marked-restriction/Proof.md#1-the-restriction-theorem)
at $b$ sites of degree $a$. The required margin is $b-1$.
The total degree at a remaining site is at most $a-1$, and the
shear degree is at most $q\le a$ by horizontal Pieri. Thus the
boundary test is vacuous. The second inequality uses (1) of
Concentration.

Take the individual caps $c_i$ equal to $\lfloor2x/j\rfloor$
or $F$, summing to $2x$. By [the equal-tensor-product argument](../carrying-exponents/Variation.md#2-a-lower-bound-from-two-equal-tensor-products),
$$
       \dim R_x^{\le F}(j)\ge
                 \frac{\prod_i(c_i+1)}{(F+1)^3(x+1)^3}.
$$
Indeed at most three factors are reserved for an invariant and
the other factors make two identical tensor products. The uniform
cap $F$ permits this lower bound, even though the individual
choices are only used for counting dimensions.

Pass to a subsequence with $k\to k_*\ge1/2$. The $a$-th root of
the product tends to $P(k_*)$, where $\log P(k)$ is linear
between consecutive half-integers and $P(l/2)=l+1$ for integers
$l\ge0$. If $1/2\le k_*\le1$, then $P(k_*)\ge2$ and
$H(1+k_*)\le H(2)=27/4$. If $k_*\ge1$, then
$P(k_*)\ge2k_*$, and $H(1+k)/(2k)$ decreases for $k\ge1$
since $\log(1+1/(k+1))<1/k$. Hence
$$
                         \frac{H(1+k_*)}{P(k_*)}
                            \le\frac{27}{8}<4 .
$$
Now use (2), (3), and (5), with the same factorial estimates as
before. The extra factor $j$ in $j!$ costs only a polynomial.
This proves the comparison in this range as well. Every putative
failure sequence in (1) has a subsequence of one of the two kinds,
proving (1). $\square$
