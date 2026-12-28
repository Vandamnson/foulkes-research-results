# Two consecutive degrees of binary forms

Research draft, 28 December 2026. Work in characteristic zero. This proof uses earlier drafts and finite computations. Independent review is pending.

## 1. A binary inequality

Write $U_j=\operatorname{Sym}^j\mathbb C^2$, $[j+1]=U_j$, $[0]=0$, $[-j]=-[j]$, $G(n,r)=\operatorname{Sym}^r U_n$ and $E_i^n=G(i,n-i)=\bigwedge^i U_{n-1}$. Negative powers give zero except where explicitly extended by the Euler convention. Use $\mu_e$ for the multiplicity at $U_e$ and $\succeq$ for comparison of all multiplicities. Call a character genuine when it dominates zero. Put
$$
 D_t(s;x,y)=G(s+x,y)G(s,x+t)-G(s+y,x)G(s,y+t).
$$

**Theorem.** Let $n\ge5$, $0\le x<y$, $D=x+y$ odd. Then
$$
 [3]\left([n-1]D_{n-3}(n;x+1,y+1)-D_{n-2}(n;x+1,y+1)
                          +D_{n-1}(n+1;x,y)\right)\succeq0 .                \tag{1}
$$

Use $N=n+D-1$. For $1\le i\le n-1$ set $k=n-i$ and
$$
 T_i=E_{x+i}^D-E_{x-i}^D,\qquad T'_i=E_{x+1+i}^{D+2}-E_{x+1-i}^{D+2}.
$$
Use the same formulas outside the range, in particular $T_0=0$. At $k\ge3$ put $r=k(N+3)-2n+3$ and $W_i=[r]E_i^n$. At $k=2$ put $W_i=[3]G(2,N+1)$, and take $W_{n-1}=W_n=0$. These are all genuine.

The following two sets of coefficients will be used only in this note.
$$
\begin{aligned}
 P_i&=[3]\big([n-1]E_i^{n-3} G(k,N)-E_i^{n-2}G(k,N+1)\big)+W_i,\\
 C_i&=[3]E_i^{n-1}G(k+1,N)-[D+2]W_i-W_{i+1}.
\end{aligned}                                                               \tag{2}
$$
Thus $P_i=0$ for $k\le2$. We claim that the left side of (1) equals
$$
 \boxed{\displaystyle
        \sum_{i=1}^{n-1}\left(P_i T'_i + C_i T_i +
                                W_i\big([D]T_i-T_{i+1}\big)\right).}          \tag{3}
$$
Indeed the [common-root expansion](../odd-exterior/Proof.md#2-reduction-to-small-gaussian-indices) gives the terms without $W$. Including $W$ changes nothing, since
$$
              T'_i=T_{i-1}+([D+2]-[D])T_i+T_{i+1}
$$
by removing the two endpoint weights from $U_{D+1}$ before taking exterior powers. The subtraction in the last term of (3) makes it possible to replace a negative coefficient at index $i+1$ by a cost at index $i$.

We prove each product in (3) genuine. The [reassembly check](identities.py) tests the identities and the individual signs.

## 2. Neighboring exterior powers

**Lemma 1.** For every $i\ge1$ one has $[D]T_i\succeq T_{i+1}$.

If $i>x$, exterior multiplication suffices. Otherwise put $B_j=E_j^D$, $Z_j=B_j-B_{j-1}$, $K=x-i$, $J=\min(x+i,y-i)$ and $D=2h-1$. Then $T_i=B_J-B_K$. For $y-x<2i$ sum $[D]Z_j\succeq Z_{j-1}$ from $K+1$ through $J$, using [the two exterior inequalities](../binary-kernel/Exterior.md#1-statement). For $y-x>2i$ and $J\ge8$, stop that sum at $J-1$ and use $[D]Z_J\succeq B_{J+1}$, leaving a genuine surplus $B_{J-2}$.

For $y-x>2i$ and $2\le J\le7$, stop the sum at $J-2$. The remaining inequality, with $h\ge J+1$, is
$$
  [D] (B_J-B_{J-2})-B_{J+1}+B_{J-3}
       =[J] E_{J+1}^{2h}-[2h+1-J]E_{J-2}^{2h}\succeq0 .                    \tag{4}
$$
The identity follows from $[D]B_j-B_{j+1}=[j]E_{j+1}^{D+1}$ and exterior duality. Here and in (3), exterior indices outside their range give zero.

Here is the certificate for (4), implemented in [neighbor.cpp](neighbor.cpp). At output $U_{2u}$ in $[r]E_l^{2h}$ use the coefficient of
$$
 q^{(l(2h-l)+r-1)/2-u}\quad\text{in}\quad
 (1-q^r)\prod_{t=1}^l (1-q^{2h-l+t})/(1-q^t).
$$
This is weight subtraction with $q=z^{-2}$, where $z$ is the torus variable. All weights are even. Only $0\le u<(J+1)h$ needs testing. Put $u=m h+a$ with $0\le a<h$ and $b=h-1-a$. First cancel $1-q^J$ from the term with $l=J+1$. Expand the remaining numerators. Each argument of a reciprocal denominator has the form $c h-a+e$ with integral $c$ and $|e|<45$, by substitution of the two pairs $(l,r)$ in (4). At nonnegative arguments the coefficient is polynomial of degree at most $J-1$ on each residue modulo $p=\operatorname{lcm}(1,\ldots,J+1)$ by partial fractions. At negative arguments it vanishes.

For $h\le90$ test directly. For $h\ge91$, keep each of $a,b$ below 45 fixed and otherwise use its residue progression starting in $[45,44+p]$. On these sets every argument stays on one branch, as is seen by separating $c\le-1$, $c=0$, $c=1$ and $c\ge2$. The program checks nonnegative initial mixed differences through total order $J-1$. It groups the progressions by $h$ modulo $p$, starting at $91\le h\le90+p$ and adding one period to the starting $h$ if the two large residues require it. The binomial basis gives (4) throughout.

For arithmetic, $h\le90+8\cdot840$, so the Gaussian recursions have entries at most $\binom{2h}{l}$, with an additional factor of at most four for subtraction and $2^7$ for differences. Signed 128-bit integers suffice. See [output](neighbor.txt). This proves Lemma 1. $\square$

## 3. Exterior tests for a coefficient

Use variables $0\le X<Y$, $m=X+Y$ odd and
$$
                  F_i=E_{X+i}^m-E_{X-i}^m .
$$
We will take $X=x$ for $C_i$ and $X=x+1$ for $P_i$.

* When $i>X$, $F_i$ is genuine.
* When $i=X$, we have $F_i\succeq U_{2i}-1$ by multiplication with powers of the quadratic invariant on $U_{2i}$. A sufficient condition for $V F_i\succeq0$ at genuine $V$ is nondecrease of its multiplicities in steps of two through $2i$. In fact only inputs $U_e$ with $e<i$ could lose at output $e$, and $U_{2i-e}$ supplies that output.
* For $2\le i<X$, the [last-layer exterior test](../last-layer/Proof.md#the-exterior-factor) gives $[2] F_i\succeq0$ and $U_e F_i\succeq0$ for $e>2i+2$. Thus nondecrease through $2i+4$ suffices. Pair copies at each $e\le2i+2$ still unpaired with copies at $e+2$, working upwards. A pair equals $[2]U_{e+1}$.
* For $i=1<X$ at $m\ge45$, use the [exterior classification](../exterior-drops/Proof.md#3-the-exterior-differences). The only possible loss comes from
$$
              Q_R=U_{R-2}-U_R+U_{R+2},
$$
with genuine remainder, at $R=X(X+1)-2$ for $Y=X+1$, or at $R=2$ for $X=3$, $Y-X\ge3$. At $R\ge2$ the only possible losses from $U_e Q_R$ occur at output $R$ for $e=0$, or output zero for $e=R$. They are supplied respectively by input $U_2$ and by either neighbor of $U_R$ at distance two. These facts follow by Clebsch–Gordan.

### Four fixed values of the Gaussian index

**Lemma 2.** For $k=2,3$ the coefficients $C_i$ are genuine. For $k=3,4$ the coefficients $P_i$ are genuine. In each of these ranges their multiplicities are nondecreasing in steps of two through $2i$ when $X=i$, and through $2i+4$ when $X>i$.

The proof by polynomials on residue classes is in Section 6. This handles the products in the lemma by the tests above, with one extra check at $P_1$, $k=4$. For $1<X$ and $m\le43$ the [small calculation](signs.py) checks the products directly. At $m\ge45$ the condition at $R=2$ follows from nondecrease. For the adjacent gap we have $X\ge22$ and $R$ exceeds the highest possible order of the coefficient, at most $4m+20$ by (2) with $n=5$. No input at $R$ occurs, and any loss from $U_0$ is covered at two.

The remaining coefficient $C_i$ at $k=1$ is $[3]G(2,N)$, $i=n-1\ge4$. We may suppose $i\le x$. The [same calculation](signs.py) tests $D\le43$. Otherwise the multiplicity of each even order from two through $2N-2$ is one or two, and that of zero is at most one. Indeed $G(2,N)$ has one copy every four steps down from $2N$. For $x=i$, at every positive even $e<i$ the interval from $2i-e$ through $2i+e$ supplies at least two copies. At zero use the input $2i$. For $x>i$, the only possible losses are from $Q_R$ with $R\le2i+2$, by the exterior classification. At $R=2$ the loss can only be at exterior index $j=3,4$ in Theorem 3 of the classification. Its formula (4) supplies three additional orders $2i-2,2i,2i+2$, disjoint from $0,2,4$ since $D\ge45$ and $i=(D+1)/2-j$. All three occur in $[3]G(2,N)$, so they cover the potential scalar loss. The input at two covers any loss at output two. At $R\ge4$ both neighbors occur. This proves the required product sign.

## 4. The coefficients C at larger indices

Take $k\ge4$. Set $S=(k+1)N+2$, $H=E_i^{n-1}$. Consider
$$
             V=[3]G(k+1,N)-[D+2][i+1][r]-[k][r-N-3].
$$
Append $U_{S-2}$ at $i=1$, $U_{S-6}$ at $i=2$, and nothing at $i\ge3$, to obtain $\widetilde V$.

**Lemma 3.** $\widetilde V$ is genuine and $\mu_2\widetilde V\ge\mu_0\widetilde V$.

Write $l$ for the deficit from $S$ in steps of two. In the first negative term the long string $[r]$ has order at least the sum of the other orders. Its multiplicity at $l$ is therefore the number of solutions to
$$
        a+b=l-i+1,\qquad 0\le a\le i,\qquad 0\le b\le D+1.
$$
The last such $l$ is $N+i-k+1$. The second negative term then has multiplicity one from $N+i-k+2$ through $N+i+1$. Thus all costs occur at $0\le l\le2N-3$ and are bounded by $\lfloor(l+3)/2\rfloor$, using $\min(i+1,l-i+2)$ in the first range where nonempty.

For the positive term a lower bound on this entire interval is the multiplicity at the same deficit for $[3]G(5,N)$. Use reciprocity to view the Gaussian as $\operatorname{Sym}^5 U_N$. Multiplication by a power of a highest vector in the symmetric algebra is injective and increases the order by $(k-4)N$. This also works with the fixed factor $[3]$.

Let $F(l)$ be the coefficient of $q^l$ in
$$
                    \frac{1}{(1-q)(1-q^2)(1-q^4)(1-q^5)}
$$
and zero for $l<0$. The quintic multiplicity is $F(l)-\sum_{j=1}^5F(l-N-j)$ by weight subtraction, since no two distinct numerator shifts can occur here. For $l\le N$ the first two factors alone give $\lfloor l/2\rfloor+1$. At odd $l\ge5$ there is at least one additional partition. At $l=1,3$ a shortfall needs respectively $i=1,2$, as in the definition of $\widetilde V$.

At $N<l\le2N-3$ put $a=l-N-1$, $b=2N-3-l$, so $N=a+b+4$. At $a<4$ keep $a$ fixed, otherwise start at each residue in $[4,23]$. Start $b$ in $[0,19]$ and take steps of 20 on all free variables. Every argument uses a fixed branch of $F$. Its nonnegative branch is polynomial of degree at most three on these progressions by partial fractions. The [quintic calculation](signs.py) checks nonnegative initial mixed differences after subtracting $\lfloor(l+3)/2\rfloor$. See [output](signs.txt).

Finally both subtractions in $V$ have minimum order at least $(k-1)N-2i>2$. The same is true of the two possible additions. Thus the last claim holds by Clebsch–Gordan for $[3]G(k+1,N)$. $\square$

### Restoring the exterior factor

We have
$$
\begin{aligned}
 C_i={}& H V + A+B,\\
 A={}&[D+2][r]\big([i+1]H-E_i^n\big),\\
 B={}&[r-N-3]\big([k]H-E_{i+1}^n\big).
\end{aligned}                                                               \tag{5}
$$
Both parentheses are genuine by ordinary multiplication onto a symmetric power, using $H=G(i,k-1)$. We replace $V$ by $\widetilde V$ and subtract the added term times $H$ from $A$.

* At $i=1$ the first parenthesis is $[k-1]$, and $[D+2][r]$ starts with $U_{S-1}$ and $U_{S-3}$. Their sum times $[k-1]$, after subtracting $U_{S-2}[k]$, leaves $U_{S-2}[k-2]$.
* At $i=2$ the first parenthesis equals $[k-1][k+1]$ by the Gaussian product formula. It contains all positive orders of $H=G(2,k-1)$, each once. The long product starts with $U_{S-4}$ and $U_{S-6}$. Use the latter for the positive orders and $U_{S-4}U_2$ for the possible scalar of $H$.

Denote the genuine remainder by $\widetilde A$. This already proves genuineness of $C_i$. Assume $x\ge i$.

The product $H T_i\widetilde V$ is genuine by [the exterior comparison, Lemma 2](../end-twos/Syzygies.md#3-a-layer-comparison), with exterior dimension $n-1$. Indeed the only possible loss in $H T_i$ is at zero with at least the corresponding multiplicity at two. Apply Lemma 3. For $n-1=4$ here, $i=1$ and $H=U_3$. This gives a genuine $H T_i$ directly by the tests of Section 3, with [the small calculation](signs.py) when $1<x$, $D\le43$.

All orders of $\widetilde A$ and $B$ are at least
$$
             (k-1)(N-i)-2i\ \ge\ (k-1)(k+2i)-2i>2i+2 ,
$$
by the lower order in Lemma 3 before tensoring by $H$. Thus $i=x$ and $i\ge2$ are settled by Section 3.

It remains to treat $1=i<x$. If $D\le43$, the small calculation tests $C_1 T_1$ for $4\le k\le11$. For $k\ge12$ the displayed lower bound exceeds $\deg T_1\le D^2/4$ using $N-i=D+k-1$. The weights of $T_1$ are nonnegative by [the finite exterior calculation](../first-site/Proof.md#applying-the-exterior-signs), so these long inputs suffice.

If $D\ge45$, we need only check that in $\widetilde A$ and $B$ each multiplicity at a possible $R$ from Section 3 is bounded by the sum of its two neighbors at distance two. Every product of two positive-order strings has this property by Clebsch–Gordan. All the terms left in $\widetilde A$ have that form. The second parenthesis of (5) is $E_2^k$ at $i=1$. If this includes a scalar it includes $U_4$ as well. In the product of $1+U_4$ with $[r-N-3]$ the two neighbors of the doubled middle multiplicity each occur once. The other products involve two positive orders. This proves the sign for $C_i T_i$.

## 5. The coefficients P at larger indices

Take $k\ge5$, $X=x+1$, $Y=y+1$ and $m=D+2$. Use
$$
 S_i(q)=\sum_{j=0}^q (-1)^{q-j}[q+1-j]E_j^n G(k,D+j)\overline G(i,j-2-i),
$$
with $\overline G$ the binary Euler convention of the [common-root identity](../common-roots/Binary.md#1-the-calculation-with-free-coefficients). The second factor of Gaussian type equals $E_i^{j-2}$ for $j\ge2$ and has values $(-1)^i,(-1)^i[i+1]$ at $j=1,0$ respectively. We use
$$
\begin{aligned}
 P_i&=S_i(n-2)+[2]S_i(n-3)+[n-3]E_i^{n-3}G(k,N),\\
 S_i(n-2)&=E_i^{n-2}G(k,N+1)-[r-2]E_i^n .                                 \tag{6}
\end{aligned}
$$

Here is a verification. For $l=1,3$ the sum
$$
 \sum_{j=0}^n(-1)^j[l-j]E_j^n G(k,N+1-j)\overline G(i,k-2-j)
                       =[l+k(N+1)-2i]E_i^n
$$
follows by expanding the Gaussian products and $[l-j]$ in powers of $z^j$. Indeed $\sum_j(-1)^j E_j^n u^j=\prod_{a=0}^{n-1}(1-u z^{n-1-2a})$ vanishes for all the resulting powers $u=z^b$ except $b=\pm(n+1)$. For $b=-n-1$ the product is $\prod_{a=1}^n(1-z^{-2a})$. Cancelling with the Gaussian denominators gives $z^{l+k(N+1)-2i} E_i^n/(z-z^{-1})$, and the opposite power gives the reflection. At $l=1$, separating $j=0$ and reversing the rest gives the second line of (6). At $l=3$ the right side is $W_i$. In (2) its $j=0$ term cancels and its $j=1$ term uses $[3][n-1]-[2][n]=[n-3]$. The remaining sum gives the first two terms of the first line of (6) by $[a+1]-[2][a]=-[a-1]$.

We recall the earlier signs that we will use.

1. In the common-root expansion of $D_t(n;X,Y)$ at $2\le t\le n-2$, the individual product $E_i^t G(n-i,m+t)T'_i$ is genuine at $i<t$. See [the individual estimates for odd differences at least three](../odd-exterior/Proof.md#2-reduction-to-small-gaussian-indices) and [the adjacent calculation](../adjacent-twists/Proof.md#2-successive-exterior-powers). The adjacent calculation for a positive twist of at least two needs an allowance only at $i=t$. Thus the last term of the first line of (6) and the first term of its second line are both genuine after multiplication by $T'_i$.
2. The term $S_i(n-3)T'_i$ is genuine. This is [the first-site expansion (3)](../first-site/Proof.md#1-the-ordinary-comparison) at $M=n$, $w=n-3$, $\ell=1$, with $i\le n-5=t$. For $i<t$ use the [odd parity case there](../first-site/Proof.md#applying-the-exterior-signs). At $i=t$ use [the last-layer sign (3)](../last-layer/Proof.md#1-ordinary-comparison), whose first Gaussian index is then five.

### An ideal of binary forms

For $S=S_i(n-2)$ we need a short extension of the section argument. Use the ideal of the rational normal curve of degree $n$, increasing its grading by two. This is the [line resolution (4)](../two-sites/Proof.md#the-modules-for-both-expressions) with $l=1$, starting in degree four. The $p$th position has shift $4+p$. As in the [section calculation](../first-site/Proof.md#section-spaces), pull back by multiplication from $\mathbb P^k\times\mathbb P^i$ and twist by $(n+m,k)$. The map is finite flat. In position $p$ the two remaining twists are at least $-p$, so the alternating sum of sections with the Euler convention gives the genuine space of sections spanned by the generators. It has character $S$. The last factor has at least one linear coefficient to spare, since $k\ge5$.

For $i=X$ the last multiplication argument there gives $S U_{2i}\succeq S$, and for $i>X$ the result is immediate. At $i=1$ the line splitting in the same calculation gives
$$
                   S=\sum_{e=k-4}^{k-2} L_e U_e
$$
with genuine $L_e$. Indeed the generating shift is four and the embedding into the free module of shift two bounds the splitting degrees before the last twist by two. The last twist restores $k-4$.

Suppose $i<X$. The key simplification of (6) is that the term subtracted there has no constituents below
$$
                  B_0=r-3-ki=k(D+k)-2i .                                    \tag{7}
$$
If $U_e T'_i$ can lose only at outputs at most $b$, then $B_0>\deg T'_i+b$ suffices. In that case these outputs coincide with the positive product from item 1, while all higher outputs are nonnegative since $S$ itself is genuine.

For $m\le43$ the [ideal tests](signs.py) compute the maximum possible negative output $b$ by weight subtraction. For a character $F=z^l\sum_j f_j z^{-2j}$ the multiplicity in $U_e F$ at order $l+e-2j$ is $f_j-f_{j-e-1}$, with zero outside the list. The checks include nonnegative weights, so only $e<l$ needs testing. For $k\ge26$ the bound (7) exceeds $2\deg T'_i$ since $2i<m$, $\deg T'_i\le m^2/4$ and $m\le43$. At smaller $k$ omit $i=1$ if the three line orders all work. After the support test only ten products need direct evaluation.

Take $m\ge45$. For $i\ge2$ any loss now requires $Y=X+1$ and exterior index $j=X+1-i$ equal to two, three or four. Its output is at most $b=2i+2$ at $j=2$, or $b=2$ otherwise, by the $Q_R$ test. We have $\deg T'_i=j(m-j)$, $m=2i+2j-1$. Substitution gives $B_0>\deg T'_i+b$ already at $k=5$.

For $i=1$ at a gap of at least three it suffices to take $X=3$, $b=2$, $\deg T'_1=4(m-4)$. Again (7) suffices. At the adjacent gap put $R=X(X+1)-2$. Unless $k-4\le R\le k-2$, each line order works by the $Q_R$ test. In the remaining range $k\ge R+2$ and $B_0>\deg T'_1+R=2R+2$. This proves the comparison for $S T'_i$ and completes (6).

## 6. Proof of Lemma 2

The [calculation](edges.cpp) uses a decomposition into cones and polynomials on residue classes. We give the details both to specify the certificate and to explain why the computation covers unbounded parameters.

Let $i=5-k+I$, $D=2H+1$ with $I,H\ge0$. Test the multiplicity $c(u)=\mu_{2u}$ for all $u\ge0$. All weights are even by (2). Also test $c(u)-c(u-1)$ for
$$
 \begin{aligned}
 &H\ge i,\quad 1\le u\le i+2,\\
 &H\ge i-1,\quad 1\le u\le i\qquad\text{for the coefficients }P_i .
 \end{aligned}
$$
These ranges cover the assertion at $X=i$ and $X>i$ for both sets of coefficients.

### Coefficients and changes of polynomial

In each product of (2), use $[j]=G(1,j-1)$ and $E_i^{n-b}=G(k-b,i)$. This gives a sign and a list of pairs $(l,t)$ representing $G(l,t)$ with $l\le4$ constant and $t$ affine in $I,H$. In particular when $k=3$ the subtraction of $W_{i+1}$ in $C_i$ uses $[3]G(2,N+1)$. For $k=2$ the whole coefficient is $[3] ([n-1]G(3,N)-[D+2]G(2,N+1))$.

In this product $c(u)$ uses the coefficient at $\sum lt/2-u$ of
$$
              (1-q)\prod_{(l,t)}\prod_{j=1}^l\frac{1-q^{t+j}}{1-q^j}.
$$
Cancel one denominator of length one. Expanding the numerator gives arguments
$$
                   aI+bH-u+t_0
$$
of the reciprocal of the remaining denominator. For $c(u-1)$ add one. At each nonnegative argument the coefficient is polynomial on each residue class modulo the least common multiple of the denominator indices, by partial fractions. The total degree is at most $\sum l-2$, at most five. Negative arguments give zero. The routine computing the changes of polynomial records these affine forms, together with the inequalities of the test.

### A covering by unimodular cones

It suffices to partition the nonnegative octant so the homogeneous part of each form has a constant weak sign on each cone. Include the two initial sectors cut by $I=H$. For the other cuts consider the lines $aI+bH$ together with zero, omitting lines whose two coefficients are nonpositive. Start with the boundary vectors $p,q$ in the $(I,H)$ plane for a sector. Whenever the order of two lines is reversed across these vectors, subdivide at $p+q$. All pairs of consecutive vectors have determinant one. This terminates because a positive crossing ray is rational and successive subdivisions containing it follow the subtractive Euclidean algorithm on its two integral coordinates in the current basis. There are finitely many crossing rays.

Consider two consecutive lines in the common order at or above zero. Lift $p,q$ to the lower line by appending their values as third coordinates. Increase the height of $p$ one unit at a time until it reaches the upper line, then do the same for $q$. At each step take the two current vectors and the new one as generators of a cone. These cones fill the region between the lines, since one linear boundary is increased at one endpoint in each step. Above the last line append the vertical unit vector. Each determinant has absolute value one, so every lattice point in a cone has nonnegative integral coordinates on its three rays. Boundary overlap does no harm.

### Residues and differences

For each ray coordinate choose a threshold. For every form with constant term $t_0$ and slope $a$ on that ray, impose
$$
   \left\lceil -t_0/a\right\rceil\quad(a>0,\ t_0<0),\qquad
   1+\left\lfloor t_0/(-a)\right\rfloor\quad(a<0,\ t_0\ge0)
$$
as lower bounds on the threshold, and take the maximum with zero. Below threshold keep the coordinate fixed. From threshold on take all residue progressions with the common period. Since no two ray slopes of the same form have opposite signs, every form now stays on one branch throughout each progression product. This also fixes whether the additional growth test applies.

The sampling routine evaluates the actual multiplicities by finite product recursion. For a polynomial of total degree $d$ on a progression product it suffices to take samples whose step counts sum to at most $d$. The routine checks all initial mixed forward differences, which are the coefficients in the product binomial basis. If a higher difference is negative it may split one coordinate into its initial point and the remaining progression and require both tests to succeed. The [output](edges.txt) reports the successful checks. The maxima are for $n,H,u$ among evaluations.

In the finite product recursion $n,H\le5000$ is checked, so every index in an individual Gaussian factor update is below $65536$. Each partial product of Gaussian coefficients is bounded in dimension by $65536^7$, including after any update within a Gaussian by the formula for the shorter Gaussian. Weight subtraction and the sum of at most three signed products fit in signed 128-bit arithmetic. The program checks the smaller bound $2^{62}$ before storing a row, then uses 128-bit arithmetic for differences of order at most five. This proves Lemma 2 and finishes (1). $\square$
