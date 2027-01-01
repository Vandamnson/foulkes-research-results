# Two-row shifts from binary transvectants

This is a research draft over a field of characteristic zero. We can extend scalars to the complex numbers.

## 1. Statement

Write $p_{n,c}(\lambda)=[s_\lambda]h_n[h_c]$. Let $\lambda=(A,B,\nu)$ be a partition of $nc$, let $m=A-B$, and take $c\ge0$. Pad by zeros as needed.

**Two-box shift.** For $n\ge5$ and $m\ge2$,
$$
 p_{n,c}(\lambda)\ \le\
 p_{n,c+1}(A+n-2,B+2,\nu).
 \tag{1}
$$
The injection on highest vectors works before taking site invariants. In particular one can replace the outer $h_n$ on both sides by the same Schur function of degree $n$. Iterating $t\ge0$ times adds $t(n-2,2)$ and raises $c$ by $t$. The starting gap suffices since the gap increases by $n-4$ at each step.

**One-box shift.** For $n\ge2$, the corresponding operator to $(A+n-1,B+1,\nu)$ has nullity zero if $n\nmid m$. If $m=nq$, its nullity on the symmetric highest space is exactly $p_{n,c-q}(B,B,\nu)$. This includes $m=0$ upon defining the operator as zero there. Consequently
$$
 p_{n,c}(\lambda)\ \le\ p_{n,c+1}(A+n-1,B+1,\nu)
       +{\bf 1}_{n\mid m}\,p_{n,c-m/n}(B,B,\nu),
 \tag{2}
$$
with the last term omitted when $n\nmid m$. Here $q\le c$ whenever it is used.

These assertions move the shape as the inner degree changes. For ordinary Foulkes, set $n=a,\ c=b$ on the source. The shifts also act on the target $h_b[h_a]$ when $b$ increases, as explained in §6. A comparison between the complementary spaces is still needed.

## 2. The operators

Use polynomials in the coordinates at $n$ sites, homogeneous of degree $c$ at each. Denote the first two rows of variables by $x_i,y_i$ and leave all further rows implicit. Use the raising convention
$$
 E=\sum_i x_i\partial_{y_i},\qquad
 D=\sum_i y_i\partial_{x_i},\qquad Q=\prod_i x_i.
$$
For a highest vector $F$ of weight $\lambda$, the binary form
$$
 P(X,Y)=X^{-B}F(Xx+Yy,y,\ldots)
       =\sum_{j=0}^m X^{m-j}Y^j D^j F/j!
$$
is polynomial because $D^{m+1}F=0$ by the first simple $\mathfrak{sl}_2$. Put $H(X,Y)=\prod_i(Xx_i+Yy_i)$. For $1\le k\le\min(m,n)$ use the classical transvectant in the convention
$$
 (P,H)_k=\sum_{j=0}^k(-1)^j\binom{k}{j}
 (\partial_X^{k-j}\partial_Y^j P)(\partial_X^j\partial_Y^{k-j} H).
$$
Set $L_kF=(P,H)_k(1,0)$. With $v^{\underline i}=v(v-1)\cdots(v-i+1)$,
$$
 L_k F=\sum_{j=0}^k(-1)^j\binom{k}{j}
 (m-j)^{\underline{k-j}}(n-k+j)^{\underline j}
 (D^j F)(D^{k-j} Q).
 \tag{3}
$$
It has site degrees $c+1$ and weight $(A+n-k,B+k,\nu)$. Applying $E$ gives zero by cancellation of consecutive summands using $ED^j F=j(m-j+1)D^{j-1}F$ and the analogous identity for $Q$. All later simple raisings commute with $D$ and kill $F,Q$. The formula commutes with site permutations because $Q$ is symmetric.

If $L_kF=0$, replace $x$ by $x+t y$ in that polynomial identity. The forms then have $Y$ replaced by $Y+tX$. The alternating differential contraction commutes with this simultaneous determinant-one substitution, so $(P,H)_k(1,t)=0$ identically. By homogeneity the whole transvectant vanishes. The converse follows by evaluation.

For $k=1$ and $m>0$, the vanishing for nonzero $P$ means that $P^n/H^m$ is constant in the binary variable, by differentiating in the chart $X=1$ and using Euler's identity. Work over the fraction field of all site variables. A nonzero $P$ requires $m=nq$ since $H$ has $n$ distinct roots. Then $P=G H^q$ with $G$ in that field. Its denominator in lowest terms divides both $Q^q$ and $(\prod_i y_i)^q$, so $G$ is polynomial. From $F=GQ^q$ we see that $G$ is highest of type $(B,B,\nu)$, of site degrees $c-q$. Conversely any such $G$ satisfies $DG=0$ and gives a kernel vector. Multiplication by $Q^q$ preserves permutation symmetry. This proves (2).

For (1) it remains to show that the map $P\mapsto(P,H)_2$ on degree $m$ has full column rank for a generic binary form of degree $n$. The product expression for $H$ is sufficient since every binary form splits over the complex numbers. A nonzero maximal minor therefore stays nonzero in the fraction field of the site variables, where $P$ can depend on those same variables.

## 3. A rank calculation

**Binary lemma.** If $m\ge2,\ n\ge5$, then $P\mapsto(P,H)_2$ is injective on binary forms of degree $m$ for generic $H$ of degree $n$.

Put $s=\lfloor n/2\rfloor$, and specialize
$$
 H=X^n+Y^n+zX^{n-s}Y^s.
$$
Write the resulting map as $M_0+zM_1$. Index columns by $j$, the input exponent of $Y$, and rows by $u$, the output exponent of $Y$ plus two. Thus $0\le j\le m,\ 2\le u\le m+n-2$. Up to the common factor $n(n-1)$, column $j$ of $M_0$ has entries
$$
 j(j-1)\ \text{at }u=j,\qquad
 (m-j)(m-j-1)\ \text{at }u=j+n.
$$
Zeros outside the row interval can be dropped. In each class modulo $n$, consecutive columns have one shared row, with both entries nonzero. The two outer rows force the kernel to be zero unless both outer coefficients vanish. Thus a basis of $\ker M_0$ has one vector for each expression
$$
 m=nN+r+\epsilon,\qquad N\ge0,\quad r,\epsilon\in\{0,1\}.
$$
Its support is $j_\ell=r+n\ell,\ 0\le\ell\le N$, and its coefficients $p_\ell$ satisfy
$$
 p_0=1,\qquad
 \frac{p_{\ell+1}}{p_\ell}=-\frac{(m-j_\ell)(m-j_\ell-1)}{(j_\ell+n)(j_\ell+n-1)}.
$$

The image under $M_1$ lies in the class $u_\ell=j_\ell+s$, $0\le\ell\le N$. These are all the rows of that class, whereas the columns of $M_0$ there have indices $u_0,\ldots,u_{N-1}$. Indeed $2\le r+s<n$ and $2\le n+\epsilon-s<n$. A left nullvector on these rows is given by
$$
 C_0=1,\qquad
 \frac{C_{\ell+1}}{C_\ell}
 =-\frac{u_\ell(u_\ell-1)}{(m-u_\ell)(m-u_\ell-1)}.
$$
The single entry of $M_1$ in column $j$ is in row $j+s$. Expanding it gives
$$
 c(j)=n(n-1)j(j-1)-2(n-1)(m-1)sj+m(m-1)s(s-1).
$$
Consequently the pairing with the left nullvector is
$$
 \sum_{\ell=0}^N A_\ell c(j_\ell),\qquad
 A_0=1,\qquad
 \frac{A_{\ell+1}}{A_\ell}=
 \frac{(m-j_\ell)(m-j_\ell-1)(j_\ell+s)(j_\ell+s-1)}
 {(j_\ell+n)(j_\ell+n-1)(m-j_\ell-s)(m-j_\ell-s-1)}.
 \tag{4}
$$
Here $A_\ell=p_\ell C_\ell>0$. Distinct kernel vectors have different classes $r+s$. If (4) is nonzero in each class, the induced map $\ker M_0\to\operatorname{coker}M_0$ is injective. In a basis consisting of a complement followed by the kernel vectors, factor $z$ out of the last columns of $M_0+zM_1$. At $z=0$ the resulting columns are independent, proving full column rank for generic $z$.

When $N=0$, necessarily $r=\epsilon=1,\ m=2$, and (4) is $-2s(n-s)$. For $N\ge1$ we prove strict positivity.

## 4. Positive pairings

The ratios in (4) are increasing in $\ell$. Each factor of the form $(j_\ell+s-i)/(j_\ell+n-i)$ or $(m-j_\ell-i)/(m-j_\ell-s-i)$, $i=0,1$, increases. In particular $\log A_\ell$ is convex.

We first handle $n=5,\ N=1,2$ by direct substitution. For $(r,\epsilon)=(0,0),(0,1),(1,0),(1,1)$ in that order, (4) gives
$$
 \begin{array}{c|rrrr}
 N=1&80&75&100&42\\
 N=2&585/2&9625/36&375&704/3
 \end{array}
$$

**Reduction to geometric weights.** In every other case with $N\ge1$, we will show
$$
 G(t)=\sum_{\ell=0}^N c(r+n\ell)t^\ell>0\qquad(t>0).
 \tag{5}
$$
This implies the desired strict inequality. Indeed the negative coefficients, if any, form an interval of indices since $c$ is an upward quadratic. Draw the chord of $\log A$ between the first and last such indices and extend it as a line, or use a supporting line at a single negative index. Its exponential $C t^\ell$ lies above or on $A_\ell$ in the interval and below or on it outside. Hence (4) is at least $C G(t)$. When there are no negative coefficients, use (5) at $t=1$ to see that some coefficient is positive.

Since reversing $\ell$ interchanges $r,\epsilon$ and replaces $s$ by $n-s$, it suffices to treat $0<t\le1$ for both roundings of $n/2$. Put $t=(1+v)^{-1}$. The coefficient of $v^i$ in $(1+v)^N G(t)$ is
$$
 \sum_{\ell=0}^N \binom{N-\ell}{i} c(r+n\ell).
$$
Under the weights $\binom{N-\ell}{i}$, normalized by $\binom{N+1}{i+1}$, the means of $\ell$ and $\ell(\ell-1)$ are $M/(i+2)$ and $2M(M-1)/((i+2)(i+3))$ with $M=N-i$. This follows by summing $\binom{\ell}{d}\binom{N-\ell}{i}$ for $d=0,1,2$. The normalized coefficient times $(i+2)(i+3)$ is therefore
$$
 \begin{aligned}
 U={}&(i+2)(i+3)c(r)\\
 &+(i+3)M n(n-1)\big[n(2r+n-1)-2(m-1)s\big]\\
 &+2n^3(n-1)M(M-1),\qquad m=n(M+i)+r+\epsilon.
 \end{aligned}
 \tag{6}
$$

**Coefficient certificate.** In each row below, expand (6) in nonnegative variables $x,y,z$, separately for $r,\epsilon\in\{0,1\}$. Every coefficient is nonnegative. The last column gives the least constant term over the four choices. The table is a finite polynomial calculation, reproduced in [certificate.py](certificate.py).

| $n$ | $s$ | $i$ | $M$ | Minimum |
|---|---|---|---|---:|
| $2x+5$ | $x+3$ | $0$ | $y+1$ | 288 |
| $2x+5$ | $x+3$ | $z+1$ | $y$ | 720 |
| $2x+6$ | $x+3$ | $0$ | $y+1$ | 756 |
| $2x+6$ | $x+3$ | $z+1$ | $y$ | 864 |
| $2x+7$ | $x+3$ | $0$ | $y+1$ | 1872 |
| $2x+7$ | $x+3$ | $z+1$ | $y$ | 1008 |
| $5$ | $2$ | $0$ | $y+1$ | 288 |
| $5$ | $2$ | $1$ | $y+2$ | 16 |
| $5$ | $2$ | $z+2$ | $y$ | 1200 |

The first six rows cover both roundings for $n\ge6$ and the upper rounding for $n=5$. The last three cover the lower rounding at $n=5,\ N\ge3$. This proves (5) in the required cases and finishes the binary lemma and (1).

## 5. Sharpness and a general test

The restriction on $n$ in (1) matters. In rank two the input $h_4[h_3]$ at $(9,3)$ has multiplicity one. The output $h_4[h_4]$ at $(11,5)$ has multiplicity zero. The two counts by first differences of partitions in the corresponding boxes are $3-2$ and $5-5$.

There is a quick test for any $1\le k\le n/2,\ m\ge k$. The operator $L_k$ is injective whenever
$$
 m\bmod n\ \ge\ 2k-1.
 \tag{7}
$$
Indeed take $H=X^n+Y^n$. With row labels equal to the output $Y$-degree plus $k$, the two entries up to a common factor are $(-1)^k j^{\underline k}$ at $j$ and $(m-j)^{\underline k}$ at $j+n$. A kernel chain must start at $r<k$ and end at $m-\epsilon$ with $\epsilon<k$. This forces $m\bmod n=r+\epsilon\le2k-2$.

A second test is $k\le m\le n-k$. Fix any nonzero $P$ of degree $m$ and consider $H\mapsto(P,H)_k$. In the chart $X=1$ this is a linear differential equation of order $k$ for $H(1,Y)$. The leading coefficient is $m^{\underline k} P(1,Y)$. To see this at any point, translate that point to zero and evaluate the contraction there. Only the term differentiating $H$ exactly $k$ times in $Y$ contributes to the highest derivative. Taylor recursion at a point where the leading coefficient is nonzero gives a solution space of dimension at most $k$. Thus the incidence variety of pairs $([P],[H])$ with zero transvectant has dimension at most $m+k-1<n$. Generic $H$ admits no such $P$.

These two tests cover every $k\le m<n$ if $n\ge3k-2$. The [higher-order argument](Even.md) gives injectivity for all $m\ge k$ when $k=4$ and $n\ge9$, or when $k\ge4$ is even and $n\ge40k$. Odd orders have a genuine exception at $m=n$ because $(H,H)_k=0$ there.

## 6. Ordinary Foulkes and the common shifts

Fix $a$ and use the two graded algebras
$$
 \mathcal S_b=\operatorname{Sym}^a(\operatorname{Sym}^b V),\qquad
 \mathcal T_b=\operatorname{Sym}^b(\operatorname{Sym}^a V).
$$
Multiplication on $\mathcal S$ is sitewise. On $\mathcal T$ use the polynomial algebra on $\operatorname{Sym}^a V$. There is a homomorphism $\Phi:\mathcal T\to\mathcal S$ induced by identifying their degree-one parts, the restriction to products of linear forms. Write $S_b(\lambda),T_b(\lambda)$ for Schur multiplicities and $\Delta_b=T_b-S_b$. The desired inequality is $\Delta_b(\lambda)\ge0$ for $b\ge a$.

Use $n=a$, and let $Q$ in $\mathcal T_1$ be the highest generator. The form $H$ built there from $D^jQ/j!$ has algebraically independent coefficients, the binary generators. Formula (3), the proof by translating the highest vector, and the generic binary rank argument all apply in this polynomial algebra. Indeed $P$ is simply $\sum_j X^{m-j}Y^j D^j F/j!$ there. Both actions commute with $\Phi$.

For $\sigma=(a-k,k)$ in an injective range, let $R_{\mathcal A}(b,\lambda;k)$ be the dimension of the cokernel of $L_k$ from the highest space at $(b,\lambda)$ to the one at $(b+1,\lambda+\sigma)$ in $\mathcal A=\mathcal S,\mathcal T$. Then
$$
 \Delta_{b+1}(\lambda+\sigma)-\Delta_b(\lambda)
 = R_{\mathcal T}(b,\lambda;k)-R_{\mathcal S}(b,\lambda;k).
 \tag{8}
$$
Both terms on the right are nonnegative. Their relative size remains an additional problem.

**A shift on the first differences.** Write $P_b$ for either multiplicity and set
$$
 \delta_b(B,\nu)=P_b(A,B,\nu)-P_{b-1}(A-a,B,\nu),\qquad A=ab-B-|\nu|.
$$
Use zero at an invalid shape and take $b\ge1,\ A\ge B$. This is the dimension of the image of the highest space in $\mathcal A/(Q)$. Indeed any highest vector divisible by $Q$ has highest quotient since all positive root operators kill $Q$ and the algebra is a domain.

The ring $\mathcal A/(Q)$ is a domain. For $\mathcal T$ this follows from the free generators. For $\mathcal S$, evaluation at $x_1=0$ has kernel exactly $(Q)$. A symmetric element vanishing there is divisible in the site polynomial ring by every $x_i$, and after division by $Q$ the quotient is still symmetric and has the required site degrees. In both rings $DQ$ survives modulo $Q$.

Since $L_1F=m(DQ)F-aQDF$, it acts on these images by multiplication by $m(DQ)$. In particular for $m>0,\ a\ge2$ one has
$$
 \delta_{b+1}(B+1,\nu)\ \ge\ \delta_b(B,\nu).
 \tag{9}
$$
No divisibility exception is necessary here. The two-box operator also has a simple leading term on powers of $Q$. Put $J=aQ D^2Q-(a-1)(DQ)^2$. Expanding (3) by the product rule gives
$$
 L_2(Q^t F)=Q^t L_2F+
 t\big(2m+(t+1)a-2\big) Q^{t-1}JF,\qquad t\ge1.
$$
For $m<2$ the first term uses $L_2F=0$. Since $J$ survives modulo $Q$, a nonzero highest vector with exact $Q$-divisibility $t\ge1$ has image of exact $Q$-divisibility $t-1$.

Equations (8) and (9) give reductions and monotonicity for individual spaces. The unrestricted Foulkes comparison remains open here.
