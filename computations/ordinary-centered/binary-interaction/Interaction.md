# A nonzero differential between Foulkes corrections

Research draft of 23 December 2026. Characteristic zero. This note uses the complexes in [A repeated binary root](../binary-veronese/Veronese.md), denoted by V, and [Cancellation by standard tableaux](../binary-tableaux/Tableaux.md), denoted by C. Independent review is pending. The obstruction below concerns a possible extension of C. All ordinary differences computed here are nonnegative.

## 1. A failure of addition

Let $L\ge12$, $u\in\{3,4\}$ and $B\in\{5,6\}$. Set
$$
         a=L+u,\qquad b=a+1,\qquad \nu=(5,2^{L-3}),\qquad p=2L-1,
             \qquad \lambda=(ab-B-p,B,\nu).
$$
Write $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. The bound $2B\le L(L-10)$ of C holds. The [list C (3)](../binary-tableaux/Tableaux.md#2-the-precise-test-and-lower-bound) contains three pairs,
$$
           (v,h)=(1,2),(1,3),(1,4),\qquad
           d=h-1,\qquad \rho_h=(4,h,2^{L-3}).
$$
C (4) fails. Its theorem gives no right to add their separate corrections. Let $P_h$ be the number obtained by evaluating the tableau expression on the right of C (6) for that pair alone.

**Proposition 1.** The values are independent of $L$ as follows.

| $u$ | $B$ | $S$ | $T$ | $T-S$ | $(P_2,P_3,P_4)$ | Excess of their sum over $T-S$ |
| ---: | ---: | ---: | ---: | ---: | --- | ---: |
| 3 | 5 | 8 | 9 | 1 | $(2,1,0)$ | 2 |
| 3 | 6 | 48 | 56 | 8 | $(5,2,2)$ | 1 |
| 4 | 5 | 9 | 9 | 0 | $(1,0,0)$ | 1 |
| 4 | 6 | 56 | 58 | 2 | $(3,1,1)$ | 3 |

In particular, even retaining the smallest $h$ alone can give a false lower bound when the other groups are present. The case $u=4,B=5$ will force an actual differential of rank one.

## 2. Computing the stable numbers

Let $E_n$ be the sum-zero representation of $\mathfrak S_n$. For $0\le j\le5$, $n=L+j$ and $\alpha=(\alpha_1,\alpha_2)$ define
$$
 U_j(\alpha)=
    \dim\left(\mathbf S_{(2+\alpha_1,2+\alpha_2,2^{L-3})} E_n\right)^{\mathfrak S_n}.
$$
By first-letter dehomogenization and Pieri as in [C, Lemma 4](../binary-tableaux/Tableaux.md#5-outer-cohomology-of-the-retained-term),
$$
 S=U_u(B-2,3),\quad T=U_{u+1}(B-2,3),\qquad
             I_{L+j}(\rho_h)=U_j(2,h-2).                                     \tag{1}
$$
Indeed both site degrees are at least $B$, so all centered highest polynomials of tail $(B,\nu)$ homogenize. The two orientations differ only in the number of sites.

The dimension of $E_n$ is $L+j-1$. Pad the shape with $j$ zeros and subtract two from every part. This removes a determinant square, trivial on permutations. The remaining rational highest weight is $(\alpha_1,\alpha_2,0^{L-3},(-2)^j)$. By [the rational Cauchy identity](../mixed-center/Mixed.md#1-rational-cauchy-identity), using $E_n\simeq E_n^*$, $U_j(\alpha)$ is the coefficient of $s_\alpha(X)s_{(2^j)}(Y)$ in
$$
        \prod_{x\in X,y\in Y}(1-xy)
                \prod_{\deg M\ge2}(1-M)^{-1}.                                \tag{2}
$$
The second product runs once over monomials $M$ in $X,Y$. To justify stability, the two Cauchy products before removing contractions count symmetric polynomials on $n$ centered points with alphabets $X,Y$. In degrees at most $n$, the ring for uncentered points has the character of a polynomial ring with one generator for every positive-degree monomial. Products of site sums are triangular against orbit sums indexed by multisets of nonconstant monomials. The leading term uses distinct sites and has nonzero coefficient. The multiset has at most $n$ members by the degree bound. Separating off the mean removes the degree-one factors. The total degree needed in (2) is at most $7+2j\le L+j$.

For an explicit small coefficient calculation take $X=(x_1,x_2)$ and transpose the $Y$ alphabet, then use $Y=(y_1,y_2)$. For $D\subseteq\{1,2\}$ put $y_D=\prod_{i\in D}y_i$. The resulting series is
$$
 F=\prod_{i,k=1}^2(1+x_i y_k)^{-1}
      \prod_{\substack{a',b'\ge0,\ D\subseteq\{1,2\}\\ a'+b'+|D|\ge2}}
   \begin{cases}
        (1-x_1^{a'}x_2^{b'}y_D)^{-1}& |D|\text{ even},\\
        1+x_1^{a'}x_2^{b'}y_D& |D|\text{ odd}.
   \end{cases}                                                               \tag{3}
$$
Indeed the involution sends a complete character in $Y$ to an elementary one. On the $k$th power-sum substitution a term of degree $e$ also acquires sign $(-1)^{(k-1)e}$, giving the indicated parity. The mixed factors use the same involution. The Weyl extraction is
$$
 U_j(\alpha)=[x_1^{\alpha_1}x_2^{\alpha_2} y_1^j y_2^j]
                   (1-x_2/x_1)(1-y_2/y_1) F .
$$
Truncate componentwise after degrees $(5,3,6,5)$. Starting with constant one, for each repeated monomial $Z$ add the shifts by $Z^k$ for $k\ge0$ within this box. Use just $k=0,1$ for a single-use monomial and signs $(-1)^k$ for a mixed factor. The [finite calculation](stable.py) gives

| $\alpha$ | $j=0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $(3,3)$ | 0 | 2 | 5 | 8 | 9 | 9 |
| $(4,3)$ | 2 | 14 | 33 | 48 | 56 | 58 |
| $(2,0)$ | 1 | 2 | 3 | 3 | 3 | 3 |
| $(2,1)$ | 0 | 1 | 2 | 2 | 2 | 2 |
| $(2,2)$ | 1 | 3 | 5 | 6 | 6 | 6 |

For an adjacent pair each relevant $m=L+j$ in C (5) has $H=u+1-j$, $W=L+u+1$, $r=2$. Only $0\le j<u$ contribute. By [the hook product in C, Section 3](../binary-tableaux/Tableaux.md#3-corners-in-consecutive-rectangles), through degree five the generating polynomial of the tableaux is congruent to
$$
                \frac{x^{H+1}}{(1-x^H)(1-x)(x)_{H-2}}
                     \pmod{x^6},\qquad (x)_k=\prod_{i=1}^k(1-x^i).
$$
All factors involving $W$ disappear in this truncation because $W-H>5$. Multiply the coefficient at $B-h+1$ by $U_j(2,h-2)-U_{j-1}(2,h-2)$ with $U_{-1}=0$, and sum over $j$. This gives Proposition 1 by (1). $\square$

## 3. A forced rank-one differential

Take $u=4,B=5$. Use the [complexes of C, Section 4](../binary-tableaux/Tableaux.md#4-reducing-the-obstruction-to-one-shear-degree). At each $L\le s\le b$ the quotient of the full shear cochains by the invariant row is denoted by $\mathcal R$. For $s\le a$ this includes the incidence differential of index $i$, $1\le i\le b-s$. Restrict to the binary highest-weight interval $|w-t_0|\le T_i$ there, with $t_0=ab-p-2B$ and $T_i=(a-s+i)(b-s-i)$. For $s=b$ use the single weight $t_0$ without incidence.

The good truncation through shear degree one induces isomorphisms on all strictly negative total cohomology of $\mathcal R$ at these weights. Indeed the only other possible positive shear degrees are at least $L-2$, excluded there by C (12). This uses no separation assumption among the three pairs. The truncated complex is represented by its degree-one shear cohomology row with the induced outer and incidence differentials, including the shift by one. Call this complex $R$. It has a decreasing filtration $F_h$ by second binary parts at least $h-1$ in that row, since the coefficient and site maps can only increase this part. Thus $F_2=R$, $F_5=0$. Put $G_h=F_h/F_{h+1}$ for $2\le h\le4$.

**Proposition 2.** At $s=a$, $i=1$, highest weight $t_0$, the connecting map
$$
                     H^{-1}(G_2)\longrightarrow H^0(F_3)
                              \simeq H^0(G_4)                                 \tag{4}
$$
is an isomorphism of one-dimensional multiplicity spaces. In particular the spectral sequence starting with $E_1$ equal to cohomology of the associated graded has a nonzero $d_2$.

**Proof.** We compute the graded pieces separately. This step uses [C, Lemmas 4–6](../binary-tableaux/Tableaux.md#5-outer-cohomology-of-the-retained-term) on one graded piece at a time. It makes no assertion that cohomology commutes with taking the associated graded. For an increment at $m=L+j$ put $J=s-m$. The cohomological degree in the required interval is $1-J$. For $s\le a$ the weight bound from [C (16)](../binary-tableaux/Tableaux.md#6-the-incidence-and-the-correction) requires
$$
               h-1+\binom{J+1}2+i(a-s+i)+R_0\le B=5,                          \tag{5}
$$
where $R_0\ge0$ counts the ordered pairs of assignments in the divisor filtration. Indeed adding $T_i$ to the top weight of that line bundle gives $ab-p$ minus twice the left side. A negative line contributes nothing in the interval by C, Lemma 6. For $s=b$ omit the last two summands in (5) by C (18).

In particular $J\ge3$ never occurs. This excludes total degrees below $-1$ for every $G_h$ in the interval, hence for $R$ and $\mathcal R$. At $s\le a$, $J=2$ requires $h=2$, $i=1$, $s=a$, $R_0=0$. Consider this $s,i$ henceforth. We have $T_i=0$. The possible degrees $-1,0$ correspond to $J=2,1$ and therefore to $j=2,3$. By the last three rows of the table in Section 2 the increments at these two offsets are respectively
$$
 \begin{array}{c|cc}
       &j=2&j=3\\ \hline
    h=2&1&0\\
    h=3&1&0\\
    h=4&2&1
 \end{array}
$$
At $J=2$ only the first row survives (5), and at $J=1$ only the last has nonzero increment. Both surviving entries force equality in (5) with $R_0=0$. There is exactly one word with this value, assigning the single divisor root first. It has nonnegative first twist and contributes its unique top weight. More explicitly the repeated-root degrees for the two entries are $L^2+5L+5$ and $L^2+6L+7$. Adding $J(a+1-J)$ gives $t_0=L^2+7L+11$ in each case. The absence of higher cohomology at that weight allows summing the Euler characters of the words. Thus we obtain
$$
 \begin{array}{c|cc}
     & H^{-1}&H^0\\ \hline
   G_2&1&0\\
   G_3&0&0\\
   G_4&0&1
 \end{array}                                                                \tag{6}
$$
in binary multiplicity spaces. The first long exact sequence gives $H^{-1}(F_3)=0$ and $H^0(F_3)\simeq H^0(G_4)$.

Finally, for all $s,i$ the invariant complex has no negative cohomology in the required interval since $\mathcal R$ has none below $-1$. This is the shift in C (11). Strictly positive degrees of the invariant complex are excluded by [V, Lemma 3](../binary-veronese/Veronese.md#3-positive-degrees), with no positive terms at $s=b$. Thus every required coefficient of the invariant Euler character is nonnegative. The difference $T-S$ is a nonnegative linear combination of these coefficients by the binary weight rule, and it is zero by Proposition 1. At $s=a,i=1$ the multiplier is the trivial character, so the invariant complex has zero $H^0$ multiplicity at $t_0$. The injection of $H^{-1}(\mathcal R)$ into this space gives $H^{-1}(R)=0$. The long exact sequence for $F_3\subset R$ now forces (4) to be injective, hence bijective by (6).

The intermediate graded piece in (6) has no degree $-1$ or $0$ there. Therefore the surviving degree $-1$ class of $G_2$ has no first differential and must die across two filtration steps. With the stated indexing its differential is $d_2$. $\square$

This calculation specifies a rank without evaluating the chain map on a chosen representative. It does not give a rank rule at other weights. The fact that the separate tableau bounds overcount already in a stable range rules out discarding such maps in general. It leaves open an approach that keeps their ranks or groups the affected terms before taking the bound.
