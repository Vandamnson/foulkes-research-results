# The last scalar power and the first step beyond twice the smaller parameter

Work in characteristic zero. For $\lambda=(A,B,\nu)\vdash ab$ let $q=\nu_1$, $l=\ell(\nu)$, with zero for missing parts. Set
$$
           S_b=[s_\lambda]h_a[h_b],\qquad T_b=[s_\lambda]h_b[h_a].
$$

**Theorem.** Let $b\ge a\ge4$. At every height,
$$
             \boxed{\quad B+q\le 2a+1\quad\Longrightarrow\quad S_b\le T_b .\quad}
                                                                    \tag{1}
$$
Moreover, keep $a,B,\nu$ fixed in the first differences and use zero for an illegal label. Suppose $b>a$, $q\ge2$, $l\le a-2$, $x=B-b\ge0$. Then
$$
             \boxed{\quad x+q\le a\quad\Longrightarrow\quad
                      T_b-T_{b-1}\ge S_b-S_{b-1} .\quad}             \tag{2}
$$
If $b\ge a+2$ the right side of (2) is the unrestricted marked dimension $I_{a-1}(x,\nu)$.

This draft extends the [simultaneous power argument](../simultaneous-powers/Proof.md). It includes a finite table of exact comparisons. Independent review is pending. The unrestricted ordinary conjecture remains open here.

## 1. Adjacent comparison

The preceding result gives (1) through $B+q=2a$. At $B+q=2a+1$ first suppose $b=a+1$. We can take $l\le a-2$ since otherwise the source vanishes by Pieri. The case $q\le1$ follows from the [column specialization](../polarized-quotient/Comparison.md#5-endpoints). Write
$$
             B=a+k,\qquad K=k-1,\qquad q=a-K .
$$
We have $k\ge1$ because $B\ge q$. When $k=1$ use the [first-width comparison](../full-first-width/main.tex). When $k=2$ we have $q=a-1$ and use [Theorem 1 of the second-width comparison](../second-width/main.tex).

For $K\ge2$ and $q\ge2$, the [last-power argument](One.md) proves the theorem on this boundary whenever $q\ge K+2$ or $K\ge5$. In that argument one marks a site above the cap directly in the dual. At the last exponent, the transverse tensor no longer has the support estimate used in the preceding draft. Restricting to the hyperplane of a second site detects its remaining part modulo lower supports. This is accounted for by a quotient of the zero-scalar-degree term on the source side. At the two smallest supports, a comparison of the Specht multiplicities for one and two labels together is needed.

We check the remaining $2\le K\le4$, $2\le q\le K+1$ in Section 2. This proves the adjacent comparison.

## 2. Finite endpoints

For $j\ge0$ and a partition $\theta$, write $I_r(j,\theta)$ for the dimension of the site invariants in
$\operatorname{Sym}^j V_r^*\otimes S_\theta V_r^*$, with $V_r$ the sum-zero representation on $r$ sites. For either $(r,c)=(a,b)$ or $(b,a)$ the required coefficient is
$$
         I_r(0,(B,\nu))-\sum_{0\le j<B-c} I_{r-1}(j,\nu).
                                                                    \tag{3}
$$
Indeed the unrestricted centered space is attained at cap $B$. At each cap $d>c$ up to $B$, the [marked-site formula](../marked-restriction/Proof.md#1-the-restriction-theorem) applies. The padded first gap increases by $r$ at each step from a legal partition and $B-d+q<d$ by $B+q\le2c+1$. This gives exactly the losses in (3).

The [finite check](endpoints.py) enumerates all tails of first part $q$ and length at most $a-2$, verifying legality and each individual comparison. It uses [cycle characters](../marked-restriction/boundary.py) for (3). In each permutation class with cycles of lengths $m_i$, take the coefficients of
$$
                      (1-z)\prod_i(1-z^{m_i})^{-1}
$$
for the complete symmetric functions on $V_r$. Jacobi–Trudi gives the Schur value, and averaging the products gives the invariant dimensions. The results are
$$
\begin{array}{rrr|r|r|r|r}
 K&q&a&\text{labels}&\sum S_b&\sum T_b&\min(T_b-S_b)\\ \hline
 2&2&4&3&3&5&0\\
 2&3&5&10&37&82&0\\
 3&2&5&6&27&46&1\\
 3&3&6&20&310&679&0\\
 3&4&7&70&8600&26683&0\\
 4&2&6&10&147&232&0\\
 4&3&7&35&2095&4427&0\\
 4&4&8&126&80556&246876&0\\
 4&5&9&462&4052582&18334078&0
\end{array}
$$
At $a\le7$ the script also compares both values with the [direct Schur recurrence](../linear-output/characters.py).

## 3. Equal first-cohomology corrections at the adjacent step

For (2) it remains to treat $x+q=a$. Use the adjacent parameters
$$
                 b_0=a+1,\qquad B_0=b_0+x,\qquad \mu_0=(B_0,\nu).
$$
Here $B_0+q=2a+1$. Since $|\nu|\le(a-2)(a-x)$ we have
$$
                2B_0+|\nu|\le a^2+2-(a-4)x\le a(a+1).             \tag{4}
$$
Thus the label is legal. The gap between its first two parts can be just $a-2$. In that event lifting a highest class in the quotient by the pure first-letter generator is not automatic.

Write $P_{i,j}$ for the space on $i$ symmetric sites with individual cap $j$, with commuting derivatives given by simultaneous translation in the letters $W=(y,Z)$. Write $K_{i,j}$ for the joint kernel on positive sites, that is, after taking the quotient by adjoining one constant site. These are the spaces of [the positive-site comparison](../site-differentiation/Proof.md#1-positive-sites). At the adjacent pair consider the two exact sequences
$$
 \begin{aligned}
 0&\longrightarrow P_{a,a}\longrightarrow P_{a,a+1}
                     \longrightarrow Q_S\longrightarrow0,\\
 0&\longrightarrow P_{a,a}\longrightarrow P_{a+1,a}
                     \longrightarrow Q_T\longrightarrow0 .
 \end{aligned}
$$
The first inclusion increases the cap, and the second adjoins a constant site. Both maps commute with the simultaneous derivatives. In the homogenized spaces they are multiplication by the respective highest generator of degree one.

Take the simultaneous-derivative cohomology at type $\mu_0$ in $W$. In both sequences the middle term has vanishing first cohomology by (4) and the [first cohomology bound](../polarized-quotient/Comparison.md#3-lifting-the-equations). The common left term need not have this vanishing. Its contribution is identical on the two sides. Subtracting the two long exact sequences in dimensions therefore gives
$$
 \begin{aligned}
  T_{b_0}(B_0,\nu)-S_{b_0}(B_0,\nu)
     &=[H^0(Q_T)]_{\mu_0}-[H^0(Q_S)]_{\mu_0}\\
     &=[K_{b_0,a}]_{\mu_0}-I_{a-1}(x,\nu).                         \tag{5}
 \end{aligned}
$$
Here the argument $(B_0,\nu)$ specifies the fixed tail. The last equality uses [the marked quotient description](../marked-restriction/Proof.md#2-proof-of-the-restriction-theorem) before lifting. On that quotient its three tests characterize the highest classes by the pairwise gluing argument, irrespective of first cohomology. All three tests are automatic since $x+q=a<b_0$. This proves (5) even at the endpoint of (4).

By Sections 1 and 2 the left side of (5) is nonnegative. Multiplication by $b-b_0$ copies of the linear bracket $[y]$ in the positive algebra is injective and preserves the derivative kernel and highest conditions. We obtain
$$
                 [K_{b,a}]_{(B,\nu)}\ \ge\ I_{a-1}(x,\nu).
$$
For $b\ge a+2$, (4) implies $2B+|\nu|\le(b-1)a+1$, since each step increases the left side by two and the bound by $a$. Thus by the positive-site and marked-site formulas the two sides here are exactly $T_b-T_{b-1}$ and $S_b-S_{b-1}$. At $b=b_0$ the comparison of differences follows from the diagonal equality and (5).

This proves (2), using [the preceding first differences](../simultaneous-powers/Proof.md#2-passage-to-arbitrary-gaps) for $x+q\le a-1$. Finally under (1) each step $a<i\le B$ satisfies $B-i+q\le a$. For $i>B$ the source is constant by the single-site bound and the target nondecreasing by multiplication by the pure first-letter generator. The height and column endpoints were dealt with in Section 1. Summing from the diagonal proves (1). $\square$
