# Ordinary Foulkes multiplicities with an unrestricted fourth row

Research draft, 16 December 2026. Independent review and formal verification are pending. The unrestricted problem remains open in this work.

## 1. The result

For integers $b\ge a\ge2$ and $\lambda\vdash ab$, put
\[
          S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a] .
\]
Work in characteristic zero, extending scalars to the complex numbers. Missing entries of a partition are zero.

**Proposed theorem.** For $a\ge 10^{120}$ the following implication holds.
\[
   \boxed{\qquad \lambda_2\le(1+10^{-7})a,\qquad
                    \lambda_5\le0.004a\quad\Longrightarrow\quad S\le T .\qquad}     \tag{1}
\]
There are no further conditions on the third and fourth rows, the height or the total size below the fourth row. In particular this gives the ordinary comparison along sequences with $\lambda_2=a+o(a)$ and $\lambda_5=o(a)$, eventually.

Write
\[
    \lambda=(ab-|\mu|,\mu),\quad \mu=(m,w,v,\eta),\quad
         p=|\eta|,\quad u=\eta_1,\quad \nu=(w,v,\eta).
\]
The new case is an intermediate fourth row $v$. A single bound on the largest part of an auxiliary three-letter shape had required $v$ almost as large as $a$. We couple by the skew diagram of that shape inside the target. It becomes enough to control the largest part by $w$ and the smallest part by $v$. An exterior power construction will keep the smallest part within half the fourth-row budget.

The diagonal is equality and length above $a$ gives zero source by Pieri. For $m\le a$ use the centered argument in Section 2. When $v\le0.01a$, apply [the three-site result, equation (1)](../three-sites/Boundary.md). For $w<0.98a$ apply [the distributed shear estimate, equation (1)](../distributed-shear/Comparison.md), since
\[
       64\lceil80\sqrt m\log a\rceil+1
          \le 5120\sqrt{1.01a}\log a+65<0.02a
\]
in the stated range. Thus we may assume
\[
 \begin{gathered}
 b>a,\quad \ell(\lambda)\le a,\quad a<m\le(1+10^{-7})a,\\
 0.98a\le w\le m,\qquad 0.01a\le v\le w,\qquad u\le0.004a .
 \end{gathered}                                                       \tag{2}
\]
The argument for (2) is given below. Section 3 also gives finite certificates using the same coupling with smaller parameters.

## 2. The dimension comparison

Use three scalar letters $x,y,z$, spanning $B$, and further letters $Y$ of dimension at least $\ell(\eta)$. Treat the letters as the defining representation. We call each vector argument a site. Let $I_j(\xi)$ be the multiplicity of $\xi$ on $j$ sites with sum zero, in the space of site-symmetric polynomials. Equivalently count highest vectors. A raising operator replaces a later letter by an earlier one as a derivation. Define
\[
   J=m-a-1,\quad N=a-3,\quad
   D=I_{a+1}(\mu)-I_a(\mu),\qquad
   Z=\sum_{t=0}^{J} Z_a^\nu(t),
\]
where $Z_a^\nu(t)$ counts site-symmetric polynomials on $a$ centered sites of $x$ degree $t$ and highest shape $\nu$ in the other letters. We use
\[
                                T-S\ge D-Z .                       \tag{3}
\]

Here are the details. Restriction by a zero site on centered symmetric polynomials is onto. First extend by subtracting means, then use sums of positive-degree single-site monomials as generators. They generate by expanding products and inducting on the number of distinct sites. Extend each sum to the larger set. Semisimplicity gives surjectivity on highest spaces. Thus $D$ is a kernel dimension.

The multiplicity of $(jf-|\mu|,\mu)$ in $h_j[h_f]$ is counted by the vectors in $I_j(\mu)$ of site degrees at most $f$ in their translation-invariant extension. Indeed homogenize each site to degree $f$ using a new first letter. After dehomogenizing, raising into that letter is simultaneous differentiation, imposing translation invariance. The first rows needed in (2) are legal since $|\mu|+m\le4.04a+0.004a^2<a^2$.

Separate the sum-zero permutation representation on $j$ sites into its counterpart on the first $j-1$ sites and the line of the last coordinate balanced equally by the others. The first subspace misses the last independent site. Degree in the separated line therefore controls last-site degree. By matrix Cauchy and branching this degree is $|\mu|-|\xi|\le m$, where $\xi$ interlaces $\mu$. This gives $S=I_a(\mu)\le I_b(\mu)=T$ for $m\le a$.

At $j=a+1$ imposing the last-site cap suffices by symmetry. Terms above degree $a$ have dimension at most the sum of $I_a(\xi)$ over the corresponding interlacing shapes. Each such $\xi$ interlaces $\nu$ and $0\le|\xi|-|\nu|\le J$. By branching in $x$ the sum is at most $Z$. Multiplication by a power of the initial pure degree-$a$ form increases the outer degree to $b$ injectively in the symmetric algebra. Thus $T\ge I_{a+1}(\mu)-Z$, proving (3) since $S\le I_a(\mu)$.

Let $\mathcal U$ be the space of symmetric polynomials on $N$ independent sites, $Y$-highest of shape $\eta$ and of scalar multidegrees bounded by $(J,w,v)$. Empty sites are allowed. Then
\[
                           Z\le(4a)^7\dim\mathcal U .                \tag{4}
\]
In each summand of $Z$ eliminate one site by centering. On two more sites set $Y=0$. This is injective because the highest equations make the polynomial invariant under adding combinations of $y,z$ to the later letters, simultaneously at all sites. Where the chosen two rows of $y,z$ are invertible the restriction determines the value. Take coefficients in the six scalar entries at these sites. Counting their exponents and $t$ gives (4).

## 3. Fitting a scalar shape by skew columns

For integers $H\ge0$ and even $E>0,F\ge0$ suppose
\[
           E+F\ge u,\qquad 3E+\min(0,F-u)>H,\qquad
           \Lambda=4E+F,\qquad \beta=(m,w,v)-(\Lambda,\Lambda,\Lambda).
\]
On $N$ independent sites take symmetric polynomials highest of shape $\eta$ in $Y$, requiring positive total degree and scalar degree at most $H$ at each site in every monomial. Write $f_\rho$ for the multiplicity of a scalar shape $\rho$ of length at most three. In the shape conditions below pad with zeros.

For $\rho\subseteq\beta$ put $h_j=\beta'_j-\rho'_j$, the heights of the skew columns. Set $\tau_i=\#\{j:h_j\ge i\}$. We claim
\[
                    D\ge \sum_{\rho\subseteq\beta,\ I_4(\tau)>0} f_\rho.             \tag{5}
\]
In particular a sufficient test for one summand is
\[
            \rho_1\le w-\Lambda,\qquad \rho_3\le v-\Lambda,\qquad
                              \rho_1-\rho_2\ge46 .                  \tag{6}
\]

Fill each skew column from top to bottom by $1,2,\ldots,h_j$. The entry in row $i$ of column $j$ is $i-\rho'_j$, weakly increasing to the right. The reading word is lattice since each entry greater than one has its predecessor above in its column. Thus the Littlewood–Richardson rule gives $V_\beta$ in $V_\rho\otimes V_\tau$ for scalar irreducibles $V_\xi$. This argument works even if some columns are empty.

Under (6) the columns $\rho_2<j\le\rho_1$ contain row two but miss row one. Their heights are one or two. Thus $\tau_1-\tau_3\ge46$ and an adjacent difference is at least $23$. This implies $I_4(\tau)>0$ as follows.

On four centered distinguished sites the three scalar columns lie in the three-dimensional sum-zero representation. Choose a basis whose initial line or plane, of the order with this large difference, has trivial stabilizer in the permutation group. Such a choice exists because every nonidentity permutation acts nonscalarly, so preserves only a proper closed subset of the corresponding projective space of lines or planes. For each of the $23$ nonidentity permutations take a linear form on the corresponding exterior power killing the permuted exterior line but nonzero on the original wedge. These are linear combinations of initial minors. Use the forms among the factors for the columns of $\tau$ and fill out all other columns with minors nonzero at that basis. Their product is highest. In the permutation sum only the identity survives at the chosen basis. This proves the positivity assertion.

### 3.1. Recovery on four distinguished sites

For any summand of (5) choose a nonzero highest vector counted by $I_4(\tau)$. Extend to independent distinguished sites by centering these four alone. Coupling to the copies of $V_\rho$ on the free sites gives $f_\rho$ vectors highest of shape $\beta$ in the scalar letters, independent even after centering the distinguished block. Indeed the copy of $V_\tau$ restricts injectively and the free copies are in direct sum.

For each ordered distinguished block let $P$ have as rows the first three scalar rows $b_i=(x_i,y_i,z_i)$ of that block, with $Q$ the corresponding rows of $Y$. On the free sites substitute
\[
                     Y_l\longmapsto Y_l-b_lP^{-1}Q .
\]
Multiply by all four maximal minors of the distinguished scalar matrix, each to power $E$, and also by $(\det P)^F$. Sum over ordered blocks. This is equivariant under scalar basis changes and changes of the later letters. It is invariant under simultaneous shears $Y_l\mapsto Y_l+b_lA$, since $Q$ changes by $PA$. The determinant factors raise all three scalar parts by $\Lambda$. Thus the sum is highest of shape $\mu$.

Each coefficient of a scalar monomial before substitution is spanned by products of $u$ initial minors in $Y$. By matrix Cauchy this follows by translating a joint highest product on the site indices and expanding by multilinearity. For a row list $L$ and initial columns $C$ we have
\[
         \det(Y_L-b_LP^{-1}Q)_C
                =(\det P)^{-1}\det\begin{pmatrix}P&Q_C\\b_L&(Y_L)_C\end{pmatrix}.
\]
Clearing denominators therefore uses just $(\det P)^u$. At each pivot site the remaining scalar degree is at least $3E+F-u$ and at the fourth site at least $3E$. Each free site retains positive total degree. Thus the centered sum lies in the kernel counted by $D$.

On the centered locus set the first three scalar rows to $t$ times an indeterminate basis, the corresponding $Y$ rows to zero and determine the fourth site by centering. Reduce modulo the sum of the ideals of scalar degree $H+1$ or greater at each free site. Every wrong distinguished set disappears. For all orders of the surviving set $P^{-1}=O(t^{-1})$ since every triple of the basis and the negative of its sum is independent. No correction contributes to the leading coefficient. At power $3\Lambda+|\tau|$ this coefficient is the original coupled vector on the centered distinguished basis and its negative sum, times $24$ times the basis determinant to power $\Lambda$. The signs agree by evenness of $E,F$. The free scalar degree bound preserves this coefficient in the quotient.

In a relation consider the highest such power of $t$. Different $\rho$ in that coefficient are separated by the free scalar isotypic components. At fixed $\rho$ we have independence by construction. Descending in degree proves (5).

### 3.2. A finite certificate beyond the complementary shape

For $a=21$, $b=m=w=22$ and $v=18$ with empty $\eta$, take $H=5$, $E=2$ and $F=0$. Thus $\beta=(14,14,10)$. The earlier [complementary coupling](../fixed-block/Block.md) required $\rho_1\le10$ and used $\tau_i=\beta_i-\rho_{4-i}$. Its exact positivity test supplies only $69$ dimensions. The skew test (5) gives
\[
        \sum f_\rho=2{,}080{,}274,\qquad Z=2{,}072{,}446,\qquad
                              T-S\ge7{,}828.
\]
The sum has $216$ nonzero contributions, the largest $373{,}838$. This calculation precedes any use of the large thresholds.

For the largest contribution $\rho=(14,14,10)$ the skew diagram is empty. The distinguished factor is a constant. The determinant powers alone bring the free scalar shape up to $(22,22,18)$. For another example take $\rho=(14,13,9)$. The two remaining boxes lie in different columns, so the filling in Section 3 gives $\tau=(2)$. The sum of the squares of the first scalar entries supplies the distinguished factor. This summand contributes $213{,}435$ dimensions.

For reproduction, extract the highest coefficients by the three-letter Weyl denominator from
\[
                    [t^{a-3}]\prod_{1\le |d|\le5}(1-tX^d)^{-1},
                               \qquad d\in\mathbb Z_{\ge0}^3.
\]
Compute $I_4(\tau)$ by averaging the Schur character over the sum-zero permutation representation. For the actual ordinary multiplicities use the full multisets of degree-$b$ forms on $a$ sites and conversely, with the four-letter Weyl denominator. Here are three comparisons. The certificate column is the right side of (5) minus $Z$.
\[
 \begin{array}{c|r|r|r}
 (a,b,v)&Z&\text{certificate}&T-S\\ \hline
 (21,22,16)&1{,}328{,}512&-667{,}220&16{,}176{,}427{,}183\\
 (21,22,18)&2{,}072{,}446&7{,}828&30{,}408{,}047{,}987\\
 (25,26,16)&6{,}866{,}480&4{,}148{,}777&323{,}127{,}715{,}989
 \end{array}
\]
In the last line all contributions lie outside the complementary range. In the first line the displayed certificate is insufficient. The independent ordinary count still gives strictness.

## 4. Two inequalities for small monomials

Let $B_r(n)$ be the sum of the degrees of the $n$ cheapest distinct monomials in $r$ variables including the constant, with $B_r(0)=0$. Counting deficits up to a trial degree gives
\[
                     B_r(n)=\max_{t\ge0}\left(tn-\binom{t+r}{r+1}\right)
\]
for integral $t$, with equality at the degree of the last selected monomial. Set $C_2(n)=B_2(n)$ except $C_2(2)=2$. Set $C_3(n)=B_3(n)$ except $C_3(2)=2$, $C_3(3)=4$.

**Binary estimate.** For any $n$ nonnegative integers $l$ with at most two occurrences of each value,
\[
                         C_2(n)/2\le 2n/3+0.22\sum l.               \tag{7}
\]
**Ternary estimate.** For any $j$ distinct pairs $(l,h)$ of nonnegative integers,
\[
                    C_3(j)/3\le 2j/3+0.22\sum l+0.08\sum h.        \tag{8}
\]

The exceptional values satisfy the estimates directly. For (7) at trial degree $t\ge2$ sum the positive parts of $X-0.22l$ with $X=t/2-2/3$, allowing two copies of each integer. By convexity each value is bounded above by its integral over the centered unit interval. For (8) use centered unit squares, with $X=t/3-2/3$ and $t\ge3$. Integrating on the shifted half-line and quadrant respectively gives the sufficient inequalities
\[
 \frac{(t/2-2/3+0.11)^2}{0.22}\le\frac12\binom{t+2}{3},
 \qquad
 \frac{(t/3-2/3+0.15)^3}{6\cdot0.22\cdot0.08}\le\frac13\binom{t+3}{4}.
\]
Smaller trial degrees give the result immediately. For the first inequality multiply right minus left by $19{,}800$. At $t=2,3,4$ the values are $21{,}911,18{,}911,10{,}511$. At $t=5$ the value and successive forward differences are
\[
                          6611,\ 10500,\ 24300,\ 9900.
\]
For the second multiply by $114{,}048$. At $t=3,4,5$ the values are $448295,742315,1018575$. At $t=6$ the value and successive forward differences are
\[
                      1265171,\ 243044,\ 60576,\ 102144,\ 38016.
\]
The last difference in each list is constant. This proves the inequalities for all integers required.

## 5. An exterior vector with a small last coordinate

Fix $L=10^6$, $G=40000$, $R=50000$ and put
\[
 M=(L+1)^2,\qquad K=\bigoplus_{i=0}^{R}\operatorname{Sym}^i B .
\]
Equip $K$ with the standard unitary structure on each degree, using normalized monomials as an orthonormal basis. For a unit vector $f$ in a representation write $A_f$ for the Hermitian matrix defined by
\[
             \operatorname{tr}(A_f X)=\langle f,\mathrm d\pi(X)f\rangle
\]
on Hermitian $X$. For the exterior product of orthonormal vectors these matrices add, by differentiating a determinant.

Take a list of $j$ distinct pairs $(l,h)$ in $[0,L]^2$, with $j\ge1$. We claim there is a unit decomposable $f\in\bigwedge^j K$ of some homogeneous total degree, with
\[
       A_f=\operatorname{diag}(P,P,Q),\quad
       P\ge Q,\quad P\le 2j/3+0.22\sum l+0.08\sum h,\quad
                              Q\le\tfrac12\sum h.                 \tag{9}
\]
If $P>Q$ we will also have exact $z$ degree $Q$. The distinction is useful because the two equal coordinates may admit a large spread of individual weights.

### 5.1. Balanced frames in two or three letters

In $r=2$ or $3$ letters one can choose $n$ orthonormal homogeneous vectors with exterior degree $C_r(n)$ and matrix $(C_r(n)/r)I$. Here each vector is homogeneous, with degrees possibly differing across the frame. For $n=1$ use the constant, and for $n=r+1$ take also all linear monomials. For $2\le n\le r$ adjoin $n-1$ rows of the unitary Fourier matrix on the normalized pure squares to the constant.

For larger $n$ fill all degrees strictly below the final degree $t$ of the cheapest $n$ monomials. In degree $t\ge2$ keep the pure powers in reserve and take whole cyclic orbits of other monomials until at most $r$ places remain. Each orbit has size at most $r$ and equal total exponent at every coordinate. Fill the remainder by Fourier rows on the pure powers. Their expected exponents are equal, and a single off-diagonal letter replacement never joins two different pure powers in degree at least two. Each diagonal expectation of an off-diagonal operator on a monomial is zero as well. This proves the assertion without increasing the last degree except at the specified small values.

### 5.2. Grouping pairs and switching frames

Group the given pairs by $s=\lfloor h/2\rfloor$ reduced modulo $G$. For a group of size $n_s$ use a balanced binary frame on $x,y$ multiplied by $z^s$, mapping normalized binary monomials to the corresponding normalized ternary monomials. This embedding at fixed $s$ commutes with the binary unitary group, as one sees from the normalized letter-replacement coefficients. Distinct groups are orthogonal. The exterior product has diagonal matrix
\[
           (P_0,P_0,Q_0),\qquad P_0=\tfrac12\sum_s C_2(n_s),
                            \qquad Q_0=\sum_s s n_s\le\tfrac12\sum h .
\]
The $z$ degree is exactly $Q_0$, so replacements between $z$ and another letter have zero expectation.

Each group has at most $26(L+1)$ members, since for each $l$ there are at most two $h$ values for every lift of $s$ in $[0,\lfloor L/2\rfloor]$. Thus the last binary degree is at most $7300$, by $\binom{7302}2>26(L+1)$. Adding $s<G$ keeps the degree below $R$.

First count the members with $h<2G$ in each group. Each $l$ occurs at most twice there, so (7) applies. For each remaining member the increment of $C_2(n_s)/2$ is at most $3650$, including the exceptional value. This is covered by $0.08h$ because $h\ge80000$. Hence $P_0$ satisfies the upper bound on $P$ in (9).

If $P_0\ge Q_0$ we are done. Otherwise switch to the fully balanced ternary frame of size $j$ and take $P=Q=C_3(j)/3$. Its last degree is at most $20000$ since $\binom{20003}3>M$. The first-part bound follows from (8). For $j\ge4$ the first frame used $j$ distinct orthonormal vectors of specified degrees, so
\[
                C_3(j)=B_3(j)\le 2P_0+Q_0<3Q_0 .
\]
This also holds with a weak final inequality for $j=1$. At $j=2$ the switch implies $Q_0\ge1$. At $j=3$ it implies $Q_0\ge2$, since $Q_0=1$ would give groups of sizes two and one with $P_0=1$. Thus the bound on $Q$ always holds. This proves (9).

**Two columns of the same height.** Take the four labels $(0,0),(1,0),(2,0),(0,2)$. The groups have sizes three and one. The first frame is the constant and the three scalar letters. Its matrix is the identity. Replace $(0,2)$ by $(3,0)$, giving the four labels $(0,0),(1,0),(2,0),(3,0)$. Now the frame is purely binary, with matrix $\operatorname{diag}(2,2,0)$. This zero last entry is necessary for the bound in (9).

For an example of the switch take $(0,0),(0,2),(0,4),(0,6)$. The first construction gives the four powers of $z$ from zero through three, with matrix $\operatorname{diag}(0,0,6)$. Switching gives the constant and all three linear letters, again with matrix the identity. The last coordinate now lies below the first-frame value $6$, and the first-entry estimate comes from the ternary inequality.

## 6. From column data to a scalar highest weight

For counts $c_{lh}$ of low pairs in $[0,L]^2$ let $d=\sum c_{lh}\le a$. Let $W$ be any finite-dimensional space and suppose $\mathbf S_\alpha W$ occurs in
\[
                      \bigotimes_{l,h}\operatorname{Sym}^{c_{lh}} W .
\]
By matrix Cauchy the multiplicity equals the dimension of the corresponding weight in $\mathbf S_\alpha\mathbb C^M$. In particular there is a semistandard tableau of shape $\alpha$ with these multiplicities. Its columns each consist of distinct labels. We claim $\mathbf S_\alpha K$ contains a scalar highest weight $\sigma$ with
\[
 \begin{aligned}
 \sigma_1&\le2d/3+0.22\sum l c_{lh}+0.08\sum h c_{lh}+\mathcal E,\\
 \sigma_3&\le\tfrac12\sum h c_{lh}+\mathcal E,\qquad
                        \mathcal E=10^{42}\sqrt a .
 \end{aligned}                                                     \tag{10}
\]
The assertion includes $d=0$.

### 6.1. A rectangular block

Apply (9) to each column of the tableau. For a group of $n$ columns with the same $(j,P,Q)$ we need only one corresponding exterior vector $f$. Its power $f^{\otimes n}$ lies in $\mathbf S_{(n^j)}K$, since a decomposable wedge is a translate of a highest wedge for $\mathrm{GL}(K)$.

Take a trace-orthonormal real basis $X_i$ of all Hermitian three by three matrices, including a diagonal basis. The positive Casimir operator $\mathcal C=\sum_i\mathrm d\pi(X_i)^2$ preserves each irreducible and is scalar there by unitary invariance of the trace pairing. On a highest weight $\gamma$ its eigenvalue is at least $\|\gamma\|^2$ by just the diagonal terms. Each generator on $f$ has operator norm on its homogeneous degree at most $jR$, by embedding in tensor powers. The expectation on $f^{\otimes n}$ is therefore at most
\[
                  9n(jR)^2+n(n-1)(2P^2+Q^2) .
\]
Indeed the part acting on different factors is the sum of squared expectations, given by (9). Choose an irreducible summand with nonzero projection of this vector and eigenvalue at most that upper bound.

Let $\gamma$ be its highest weight. The central degree is $n(2P+Q)$. If $P>Q$ the vector has exact $z$ degree $nQ$, so $\gamma_3\le nQ$, since every weight of $V_\gamma$ has every coordinate at least $\gamma_3$. Write $v_0=n(P,P,Q)$. Then
\[
       (\gamma-v_0)\cdot v_0=n(Q-P)(\gamma_3-nQ)\ge0 .
\]
The inequality also holds when $P=Q$. Hence $\|\gamma-v_0\|^2\le\|\gamma\|^2-\|v_0\|^2\le 9n(jR)^2$.

### 6.2. Joining the groups

Group by $(j,P,Q)$ only, including the case $P=Q$. The number of groups is less than $10^{47}$ since $j\le M$ and $P,Q$ are nonnegative multiples of $1/6$ bounded by $MR$. More precisely the unbalanced case uses a half-integer $P$ and an integer $Q$, with the balanced case contributing at most one further choice per $j$ from the ternary switch. Thus
\[
           \#\text{groups}\le M\big((2MR+1)(MR+1)+1\big)<10^{47}.
\]
For each group choose the scalar highest vector just constructed. Realize the rectangular modules as auxiliary highest spaces in $\operatorname{Sym}(K\otimes\mathbb C^M)$ by matrix Cauchy. Multiplication gives a nonzero highest vector for both groups, since this algebra has no zero divisors. Its auxiliary shape is $\alpha$, and its scalar weight is the sum of the chosen highest weights. Different columns in a group need not have the same entries. Their common $P,Q$ satisfy the bounds for each original column, so these bounds add.

The sum of norm errors is at most $3R\sum j\sqrt n$, with one term per group. Since $\sum j n=d$ and $\sum j\le M\,10^{47}$, Cauchy–Schwarz bounds this by $3R\sqrt{aM\,10^{47}}<10^{42}\sqrt a$. This proves (10).

## 7. Making the site labels disjoint

Return to the upper space $\mathcal U$ in (4). Set
\[
 H=\lfloor a/10^4\rfloor,\quad E=2\lceil(H+1)/2\rceil,\quad
 F=2\lceil u/2\rceil,\quad q=\lfloor a^{1/3}\rfloor .
\]
Thus the requirements of Section 3 hold and
\[
                          \Lambda\le0.0044a+9 .                     \tag{11}
\]

Record each scalar label $(i,l,h)$ for the monomial $x^iy^lz^h$ separately for sites with positive $Y$ degree and pure sites of $Y$ degree zero. A label is low if $i=0$ and $l,h\le L$. At a fixed list of counts the representation in $Y$, before extracting shape $\eta$, is
\[
         \bigotimes_{i,l,h}\operatorname{Sym}^{c_{ilh}}W,
                 \qquad W=\bigoplus_{r=1}^p\operatorname{Sym}^r Y ,             \tag{12}
\]
where the counts here are for positive sites only. This follows by taking the stabilizers of identical labels. The pure sites supply one dimension at a fixed list. Different lists are in direct sum. We only use total $Y$ degree $p$. For $p=0$ there are no positive sites.

### 7.1. High labels

For all other labels use the injection
\[
 \begin{aligned}
 l'&=\lfloor l/5\rfloor,\qquad h'=\lfloor h/16\rfloor,\\
 i'&=51000i+2\big(16(l\bmod5)+(h\bmod16)\big)+((l'+h')\bmod2).
 \end{aligned}
\]
The degree is even and above $R$. For the inverse first divide $i'$ by $51000$ to recover $i$. Halve the remainder, rounding down. Its quotient and remainder upon division by $16$ give $l\bmod5$ and $h\bmod16$, respectively. Also
\[
       i'+l'+h'\le52000i+0.22l+0.08h,\qquad h'\le h/16 .          \tag{13}
\]
Indeed the residual term in $i'$ is at most $159$, covered by the slack in the first inequality since $i\ge1$ or $l>L$ or $h>L$. The assigned high degree in total is below $0.31a$ by (2) and $\sum i\le J\le10^{-7}a$.

Fewer than $3100$ high sites have assigned degree exceeding $H$. In a fixed order reassign each distinct offending group a separate label $(r,0,0)$, with $H/2<r\le H$ and $r\equiv200\pmod{51000}$. These labels are vacant, even and plentiful. Both inequalities in (13) persist. Record the original class, label and count for each such group. For a fixed record the reassignment is reversible. No bound on the number of possible unmodified high lists is needed.

### 7.2. Selecting the low data

Record also all $2M$ low counts. Together with the high exceptions and their list length, this takes at most $(4a)^{2M+20000}$ values, since five entries suffice per exception. If $\mathcal U=0$, (3) and (4) already prove the comparison. Otherwise fix a record retaining at least its reciprocal fraction of the dimension.

There are at most $0.31a$ high sites, so the largest low group has at least $a/(4M)>q$ sites. Detach $q$ of them from a largest group with a fixed tie rule. If this group is positive, polarize the corresponding factor of (12) into the remaining symmetric power and $q$ separate $W$ factors. Multiplication back gives a left inverse up to a nonzero scalar. If pure there is just the trivial factor.

Let $d,e$ count the remaining low positive and low pure sites. Write $c_{lh}$ for the low positive counts left over, and $l_0=\sum l c_{lh}$, $h_0=\sum h c_{lh}$. These data are fixed. Decompose the low positive tensor factors of (12) as in Section 6. Take one shape $\alpha$ and one copy of $\mathbf S_\alpha W$. The loss is at most $(4a)^{M+M^2}$ because there are at most $(a+1)^M$ shapes and every multiplicity is bounded by the dimension of $\mathbf S_\alpha\mathbb C^M$, at most $(a+1)^{M^2}$ by the Weyl formula. Here we choose the summand of largest multiplicity at $\eta$ after tensoring with all other factors and summing over high lists.

### 7.3. Keeping the small third part on high sites

Include the total positive count in the $20000$ slots of Section 7.2. This fixes the high class sizes. On these sites take the scalar-stable space with positive or pure classes as specified, all scalar degrees even in $(R,H]$, and total scalar degree at most
\[
                   A=52000J+0.22(w-l_0)+0.08(v-h_0).
\]
After (13) this space contains all relabeled high factors in direct sum. Their $z$ degree is at most $(v-h_0)/16$.

Take $Y$ highest shape $\eta$ in the tensor product of this full high space with the selected $\mathbf S_\alpha W$ and the detached $W$ factors, if present. The scalar group acts here on high sites only. By the preceding injections the sum of weight spaces of $z$ degree at most $(v-h_0)/16$ has dimension at least the retained dimension. Any irreducible meeting these weights has highest weight $\gamma$ with
\[
                       \gamma_1\le A,\qquad \gamma_3\le(v-h_0)/16 .
\]
Thus one such $\gamma$ has at least the retained dimension divided by $(4a)^{12}$ copies. Indeed the number of shapes and their dimensions are bounded by $(a+1)^3$ and $(a+1)^9$ respectively. The scalar group need not preserve the low-$z$ weight subspace.

## 8. Finishing the comparison

The low positive sites, allowing scalar monomials in $K$, give $\operatorname{Sym}^d(K\otimes W)$. This contains $\mathbf S_\alpha K\otimes\mathbf S_\alpha W$. Choose the scalar constituent $\sigma$ from (10). Give $r=\lfloor e/3\rfloor$ of the pure low sites degree two and the other $e-r$ degree one. These factors contain a scalar constituent of weight
\[
                               (e-r,2r,0).
\]
Indeed $\operatorname{Sym}^r(\operatorname{Sym}^2 B)$ contains $\operatorname{Sym}^{2r} B$ by polarization, and the claim follows by Pieri since $e-r\ge2r$. Its first part is at most $2e/3+1$.

Give the detached sites distinct degrees, choosing any $q$ of the first $2q$ odd integers above $R$. At each chosen degree $t$ take $\operatorname{Sym}^t B$, with a $W$ factor if positive. Together the scalar factors contain the one-row weight $(P_*)$ with
\[
                     q\le P_*\le q(R+4q+1)<10^{-6}a .
\]
Each chosen degree is below $H$. Degrees in this class, in the low class and in the high class are disjoint, separately for pure and positive sites. The decomposition of the symmetric power of a direct sum therefore realizes the full tensor product on $N$ sites. Different detached choices are in a direct sum preserved by scalar basis changes.

For each choice take the Cartan component of the four scalar constituents. This retains all selected copies of $\gamma$. The resulting scalar shape $\rho$ has $\rho_1-\rho_2\ge P_*$ and
\[
 \begin{aligned}
 \rho_1&\le 2(d+e)/3+0.22w+0.08v+52000J+\mathcal E+P_*+1
                                      <0.973a,\\
 \rho_3&\le h_0/2+(v-h_0)/16+\mathcal E
                                      \le v/2+\mathcal E .
 \end{aligned}
\]
Here $\mathcal E\le 10^{-18}a$ for $a\ge10^{120}$. Using $w\ge0.98a$, $v\ge0.01a$ and (11) gives both row bounds of (6). Every site is nonempty and obeys the scalar cap.

There are at least $2^q$ choices of detached degrees. One resulting $\rho$ retains a fraction at least $(4a)^{-3}$ of the copies. Adding the losses from (4) and Section 7 and applying (5) gives
\[
                    D\ge \frac{2^q}{(4a)^{10^{25}}}Z
                                          \ge 2^{q/2} Z .          \tag{14}
\]
Indeed $2M+20000+M+M^2+12+3+7<10^{25}$ and $10^{25}\log_2(4a)\le q/2$ by using $q\ge a^{1/3}/2$ and monotonicity from $10^{120}$. Equation (3) proves (1), with strictness in (2) when $Z>0$.

## 9. Full height and an intermediate fourth row

Take odd $a\ge10^{120}$, $b=a+1$, $1\le s\le a-4$ and even integers $v,u$ with
\[
              0.01a\le v\le a,\qquad 2\le u\le0.004a.
\]
Then
\[
           \lambda=(ab-2b-v-us,\ b,\ b,\ v,\ u^s)
\]
satisfies (2). In particular, $v$ can be the largest even integer at most $a/2$ and the height can be exactly $a$.

For $S>0$ on $a$ sites take initial determinants of sizes $s+4,4,3$ on nested sets of sites, with respective powers $u,v-u,b-v$. Complete each site to degree $b$ with the first letter. This is highest. The site average is nonzero by evenness, testing on real inputs with positive first coordinates and nonzero chosen minors.

For $J=0$ we have $Z=I_a((b,v,u^s))$. On centered sites take initial determinants of sizes $s+2,2,1$ with the same powers. Their average is again nonzero. The specified columns can be chosen freely and balanced in a spare column. Consequently (14) gives
\[
                    S\ge1,\qquad T-S\ge 2^{\lfloor a^{1/3}\rfloor/2}-1.
\]

The new part of the argument controls one intermediate row by its own budget. Applying the same idea to more rows requires simultaneous control of several small parts after the scalar highest weights are ordered. More generally the proof still requires a small fifth row and restricts how far the second row exceeds $a$. It gives no conclusion about the kernel of the canonical map.
