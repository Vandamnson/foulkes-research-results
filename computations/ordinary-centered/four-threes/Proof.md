# Ordinary Foulkes multiplicities through third part four

Research draft, 28 December 2026. We work over the complex numbers. Schur multiplicities are the same in characteristic zero. This argument depends on earlier research drafts and finite calculations. Independent mathematical review and formal verification are pending.

## 1. Result

**Theorem.** For $1\le a\le b$ and $\lambda\vdash ab$ with $\lambda_3\le4$,
$$
                      [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].              \tag{1}
$$
There is no other restriction on the partition or the gap. The unrestricted conjecture remains open in this work.

We use the following earlier arguments.

| Condition | Draft |
|---|---|
| Third part at most three | [Occupied threes](../occupied-threes/Proof.md) |
| At least two fours below the leading two parts | [Two moments](../rank-compensation/Proof.md) |
| A single four and at least one one in the tail | [Single four](../single-four/Proof.md) |
| A single four followed by threes and twos | [Four with twos](../four-twos/Proof.md) |
| A single four followed by twos only | [Even tail](../even-four/Proof.md) |
| The tail consists of one four alone | [Three rows with third part four](../super-characters/Four.md) |

It remains to prove (1) for
$$
        \lambda=(A,B,\nu),\quad A\ge B\ge4,\qquad
        \nu=(4,3^{r-1}),\quad r\ge2.
$$
Set $M=r+2$, $N=M+1$, $p=|\nu|=3r+1$. Assume $b>a\ge M$ by equality and Pieri. Two different shear constituents have the same cohomological degree. Their interaction is a second transvectant. We use its image explicitly when the number of occupied sites reaches $2r+3$. Before this threshold there is a different interaction, at binary degree $r+1$. The [generator estimate](Generators.md) controls that one. We also need a cancellation over the first three numbers of sites.

Use binary special linear characters $U_j=\operatorname{Sym}^j\mathbb C^2$, $[j+1]=U_j$, $[0]=0$, $[-j]=-[j]$, $G(n,k)=\operatorname{Sym}^k U_n$, $E_i^m=\bigwedge^i U_{m-1}=G(i,m-i)$. A Gaussian with a negative argument is zero. Write $c_j(V)$ for multiplicity at $U_j$, and $V\succeq W$ for comparison in all these multiplicities. A character is genuine when it dominates zero.

At $n$ symmetric sites of degree $c$ use the characters
$$
 K_{n,c}=\sum_{A+B=nc-p,\ A\ge B\ge4} [s_{(A,B,\nu)}] h_n[h_c]\,U_{A-B},
 \qquad Y_{n,c}=\sum_{s=M}^{p}G(c,n-s) P_{s,c}.
$$
Here $P_{s,c}$ is the image of the highest space defining $K_{s,c}$ when we retain only terms involving a transverse letter at every site. We take highest vectors for the transverse alphabet and invariants for the shears adding binary letters to transverse ones, leaving the binary group action intact. This realizes $K$ since the remaining highest condition is just the binary one.

## 2. Two cohomology constituents

We use the [full and occupied shear complexes on the product of binary lines](../four-splitting/Proof.md#2-geometry-and-the-section-range), taking the transverse type $\nu$ and symmetric site invariants, with cohomological signs. For $c\ge2$ the degree-zero full hypercohomology is $K_{n,c}$. It vanishes at $c=2$ by the odd part in $\nu$. All positive full hypercohomology has degree $r$. With $S=\operatorname{Sym}(U_c)$ acting by pure binary sites, it forms an extension
$$
 \begin{gathered}
        0\longrightarrow B'\longrightarrow V\longrightarrow A'\longrightarrow0,\\
 A'_n=U_{nc+1-M}\quad(n\ge M),\qquad B'_n=U_{nc-M-3}\quad(n\ge N),             \tag{2}
 \end{gathered}
$$
with each term zero before its starting site count. Both subquotients have ordinary binary multiplication by pure sites and by symmetric multilinear binary coefficients. These facts are [Lemmas 2 and 3 in the single-four calculation](../single-four/Proof.md#3-the-positive-shear-terms), with inserted second parts zero and two and no twos or ones. This includes the transition from degree two to three.

### A nonzero cross term

For $c\ge3$ put $D=Mc-M+1$. Multiplication by a pure site, from $U_D$ at $M$ sites to the smaller type $U_{D+c-4}$ at $N$ sites, is a multiple of the second transvectant. We show this multiple is nonzero.

Use the [highest representatives (1)](../single-four/Proof.md#3-the-positive-shear-terms) there, multiplied by the same wedge of the $r$ cochains dual to replacement by the second binary letter $Y$. In the first representative, for each $(M-1)$-subset $I$ of the $M$ sites put
$$
 H_I=\det_I(X,Z_1,\ldots,Z_r)^2\,\prod_{j\notin I}X_j^2\prod_j X_j^{c-2},
 \quad
 S_1=\sum_I H_I\sum_{i\in I} Z_{1i}/X_i,\qquad
 S_2=\sum_I H_I\sum_{i=1}^M Z_{1i}/X_i .
$$
The first coefficient is $F=MS_1-(M-1)S_2$. In the second representative include $Y$ in the determinant and use subsets of size $M$ at $N$ sites. The coefficient of the pure monomial $Y_N^2 X_N^{c-2}$ at the last site is
$$
                         (M+1)S_1-M S_2 .
$$
Indeed its determinant must use the last slot and both copies must supply $Y$ there. No transverse entry can remain there. The special linear raising equation $\sum X_i\partial_{Z_{1i}}F=0$ makes $F$ orthogonal, in the factorial monomial product, to
$$
                 \sum Z_{1i}\partial_{X_i}\sum_I H_I=cS_2-2S_1.
$$
Thus the pairing with the extracted coefficient is
$$
               \frac{(M+1)c-2M}{Mc-2M+2}\|F\|^2>0 .
$$
The representatives are orthogonal to boundaries by the adjoint shuffle equations, as in [the lifting calculation](../single-four/Proof.md#lifting-the-highest-classes). Symmetrizing the newly multiplied site preserves the pairing with the second representative. The binary types are orthogonal for the compact group, so this proves the assertion on cohomology.

### The correction to the occupied expansion

Resolve the occupied quotient by the outer Koszul complex on pure binary sites $U_c$, with exterior index $j$ in degree $-j$. For (2) the connecting maps at $M+j$ sites, $c\ge3$, are
$$
 \delta_j:\bigwedge^j U_{c-1}\otimes U_{D-j}
                \longrightarrow \bigwedge^{j-1} U_{c-1}\otimes U_{D+c-j-3}.
$$
Here and below a factor with a zero exterior space makes a zero term. For $j\ge r+1$ we use
$$
 \begin{aligned}
 \ker\delta_j
       &= U_{D-3j}\bigwedge^j U_{c-3}
              + U_{D+c-4j+2}\bigwedge^{j-1}U_{c-4},\\
 \operatorname{coker}\delta_j
       &= U_{D+3c-3j-1}\bigwedge^{j-3} U_{c-3}
              + U_{D+3c-4j-2}\bigwedge^{j-3}U_{c-4}.                         \tag{3}
 \end{aligned}
$$
These are [the two formulas (10) for the second transvectant](../rectangular-correction/Proof.md#4-kernel-and-cokernel). For $c=3$ a negative subscript on the space being wedged is interpreted as the zero space. To check their range here, the cycle computation uses the action at the initial site count, determined above, and depends on the initial binary order only through $D$. The restriction and lifting steps there use $D>c$, $D\ge3j-1$ for $j\le c-1$, and $D-j\ge j-1$ for $j\le c$. All hold since $M\ge4$. The restriction of the output in the cokernel calculation also has enough degree since $D+c-j-3\ge2(j-1)-1$ for $j\le c$. The last case $j=c+1$ has zero input and a single output $U_{D-4}$. Both sides vanish for $j>c+1$. This verifies the same proof for $j\ge M-1$ here, one earlier than the lower index in that application.

For $c\ge M$ define
$$
 Z_{n,c}(g,t,m,\beta)=
       \sum_{j=t}^{\min(n-m,c+1-g)}
        (-1)^{j-t}G(c,n-m-j)\bigwedge^j U_{c-g}\,U_{mc+\beta-gj}.
$$
We have
$$
                       K_{n,c}=Y_{n,c}+\sum Z_{n,c}(g,t,m,\beta)                \tag{4}
$$
with the following four rows.

| $g$ | $t$ | $m$ | $\beta$ |
|---|---|---|---|
| 3 | $r+1$ | $M$ | $1-M$ |
| 4 | $r$ | $M+1$ | $-M-1$ |
| 3 | $r-1$ | $M+3$ | $-M-9$ |
| 4 | $r-1$ | $M+3$ | $-M-13$ |

Indeed the subcomplex of shear kernels has Euler character $\sum_i(-1)^i E_i^{c+1}K_{s-i,c}$ at $s$ sites. Its image in degree zero of the total complex is $P_{s,c}$. The quotient by this subcomplex has just the row (2) after shear cohomology. As in [the four-term calculation](../rectangular-correction/Proof.md#5-proof-of-the-four-term-formula), its cohomology in negative total degrees accounts for the rest of the subcomplex Euler character since the total complex has none. At exterior index $i\ge r+1$ this gives $\ker\delta_i$ at $s=M+i$ and $\operatorname{coker}\delta_{i+1}$ at $s=M+i+1$, with sign $(-1)^{i-r-1}$. Substitute (3) and invert the exterior series by the symmetric series. The four new exterior indices are $i,i-1,i-2,i-2$ respectively, proving (4).

The [marked-partition estimate](Comparisons.md#1-the-four-rows) gives $Z_{b,a}\succeq Z_{a,b}$ for all rows with $t\ge2$. For $r=2$ we count the last two rows together with the contribution from seven occupied sites. If $r=2$ and $a<7$, every correction in the source vanishes. In this case simply use $K_{b,a}\succeq Y_{b,a}$ by [lifting occupied products](../common-roots/Many.md#2-separating-the-numbers-of-sites).

## 3. The inner Koszul complex

Fix $s=M+J$ with $2\le J$ and $s\le p$. Work over $R_s=\operatorname{Sym}(U_s)$ acting in binary degree by symmetric multilinear coefficients. For a graded character $H$ write its numerator as $\sum_g H[g]T^g$, meaning $H_c=\sum_g H[g]G(s,c-g)$. This is the Euler numerator given by taking the Koszul complex $\mathcal K$ on $U_s$, with exterior index $i$ in degree $-i$. For complexes use the graded Euler character.

Let $\mathcal E$ be the occupied hypercohomology complex restricted to $c\ge2$. Write $\mathcal L$ for the subcomplex of shear kernels in the outer model of $\mathcal E$ and $\mathcal Q$ for the quotient. Multiplication by multilinears includes all exterior slots of the outer resolution, commuting with the differential. At $c=2$ take $\mathcal L=0$. Here the outer model and the positive row use line cohomology as in [the low-degree calculation](../single-four/Proof.md#4-crossing-from-degree-two-to-three). Equivalently after removing the kernel subcomplex at each full site count, the columns have cohomology only at height $r$ throughout $c\ge2$, so we can use that row with its actual multiplication actions.

By [the low twist vanishing](../single-four/Proof.md#low-twists-and-the-inner-koszul-complex), at $c=1$ the occupied complex is acyclic since $s\ge r+4$. At $c\le0$ it has no cohomology below $s$. The multilinear coefficients have no common zero, by factorization of binary forms. Thus the full inner Koszul complex before truncation is acyclic. Its quotient supported at $c\le1$ has no total cohomology below $s-(s+1)=-1$ and is acyclic at internal degrees $g>s+1$. The long exact sequence gives
$$
 H^i(\mathcal K\mathcal E)_g=0\quad(i<0),\qquad
            V_g=H^0(\mathcal K\mathcal E)_g=0\quad(g<2\text{ or }g>s+1).       \tag{5}
$$

Put $k=r+1-J$. The outer evaluation for the two subquotients of (2) gives a triangle
$$
             \mathcal B[-k]\longrightarrow\mathcal Q
                  \longrightarrow\mathcal A[1-k]\longrightarrow\mathcal B[1-k]
$$
with graded modules at $c\ge2$
$$
 \mathcal A_c=G(J,c-J)U_{Mc+1-M-J},\qquad
 \mathcal B_c=G(J-1,c-J+1)U_{Nc-M-J-2}.                                     \tag{6}
$$
Indeed the kernel of evaluating $U_c$ on a binary line is $U_{c-1}\mathcal O(-1)$. Its exterior powers with the starting twists of (2) have no higher cohomology. The surviving twists in (6) are nonnegative whenever their Gaussian factors are nonzero. Thus only indices $J,J-1$ survive. As in [the computation with two constituents](../occupied-threes/Proof.md#the-two-koszul-complexes), dividing by the point brackets and the Vandermonde in the moving points identifies the actions with restriction to forms $x^M W$ and $x^N W$ with $W$ of degree $J,J-1$, respectively.

### The cutoff when $3\le J\le r$

For $J\le r$ the triangle has no negative cohomology. Since $\mathcal L$ is concentrated in nonpositive degrees it identifies with the module $P=P_{s,\bullet}$ in degree zero, and
$$
          P_{s,c}=\sum_{i=0}^J(-1)^i E_i^{c+1}K_{s-i,c}.                      \tag{7}
$$
This also holds at $J=0,1$ by the same outer calculation, with no use of (5).

For $J\ge3$ use
$$
 \alpha=J(J+1)-2r-1,\quad \beta=J^2-2r-6,\quad
 a_g=\alpha-(g-r-1)(J+1),\quad b_g=\beta-(g-r-1)J .
$$
The two ends of the triangle after applying $\mathcal K$ have, at degree $g$, the following cohomology. Use the absolute bracket length times the exterior factor and omit a zero length.

| Term | Signed length | Exterior factor | Degree for positive length | Degree for negative length |
|---|---|---|---|---|
| $\mathcal A[1-k]$ | $a_g$ | $E_{s-g}^M$ | $r-g$ | $r+1-g$ |
| $\mathcal B[-k]$ | $b_g$ | $E_{s-g}^N$ | $r-g$ | $r+1-g$ |

To verify the table, start (6) at $c=j$ with $j=J,J-1$ respectively. Apply [the line Koszul formula](../shared-row/Proof.md#22-koszul-homology-of-the-repeated-root-module). For multiplicity $m=s-j$ of the repeated factor, the line evaluation kernel is $U_{m-1}\mathcal O(-j-1)$. The exterior index is $g-j$. Its twist is the starting order in (6) less $(g-j)(j+1)$. Adding one gives the signed length, and using first line cohomology raises the degree by one.

For $g\le r+1$ there is no cohomology in $\mathcal K\mathcal Q$ below $-1$. Thus by (5) the numerator of $P$ at $g$ is its genuine generator character, with no higher Tor. It contains $H^{-1}(\mathcal K\mathcal Q)_g$. At $g=r+1$ this gives the lower bound
$$
        [\max(0,\alpha)] E_{J+1}^M+
                          [\max(0,\beta)] E_{J+1}^N                            \tag{8}
$$
unless $\alpha>0>\beta$, when a differential between the two displayed rows could intervene. Since $\beta=\alpha-J-5$, this means $1\le\alpha\le J+4$. The [proposition on generators](Generators.md#1-the-comparison-at-the-cutoff) proves (8) in this interval too.

At $g>r+1$ the same table is in strictly negative degrees. The complex $\mathcal K\mathcal L$ is nonpositive, so $\mathcal K\mathcal E$ has only $V_g$ at this $g$. Thus the numerator of $P$ is
$$
               V_g+(-1)^{g-r-1}\big([a_g] E_{s-g}^M+[b_g] E_{s-g}^N\big).     \tag{9}
$$

### The change at $J=2$

Now $s=N+1$ and the first row of the table still applies. The second repeated-root module starts at degree two. Its line model extending to $c=1$ has twist $-3$ there, which adds first cohomology $[2]$. The argument of [the truncated line sequence (10)](../end-twos/Proof.md#4-the-term-at-m1), now with $w=0$ and $l=g-1$, gives
$$
 0\to(\operatorname{Tor}_{g-2}\mathcal B)_g\to[2+2l]E_l^N
       \to[2]E_l^{N+2}\to(\operatorname{Tor}_{g-3}\mathcal B)_g\to0,
$$
with no other indices. The first group vanishes for $g-2\ge N-2$ by the interpolation proof of Lemma 3 there. Its parameter $v=N-2$ gives exactly the initial order $N-3$ in (6), and $v<s$ as required.

For $g\le M$ the cohomology in $\mathcal K\mathcal Q$ is still in degrees at least $-1$. Indeed the earliest possible degree from the second row is $k-(g-2)=r+1-g$. In the first row at $g=M$ the length $2-2r$ is negative. Thus the numerator of $P$ through degree $M$ consists of genuine generators. For $g>M$ both rows are strictly negative after the stated vanishing. As above the Euler numerator of $\mathcal E$ at this $g$ is just $V_g$. With $h=s-g$ the numerator of $P$ is $V_g$ plus
$$
  (-1)^{3-h}\left([2]E_{h+2}^{N+2}-[2N+2-2h]E_h^N+
                                      [5-2r-3(3-h)]E_h^M\right).             \tag{10}
$$
Outside the interval $-2\le h\le1$ the formula is unused or zero. At $h=1,-1,-2$ its values are respectively
$$
                   [2]G(3,r-2)-[r],\qquad [2][N+2],\qquad -[2].
$$
For the first identity both sides have Laurent degree at most three in $z^r$ over $\mathbb Q(z)$ by the Gaussian formula, so the [interpolation test](early.py) suffices. We will use that for $r=2$ the generator at $g=M=4$ is
$$
                           V_* = U_9+2U_5+2U_3+U_1,                           \tag{11}
$$
by [direct extraction](ordinary.py) in (7).

### At and past the threshold

At $J=r+1$ both $\mathcal L$ and $\mathcal Q$ are in nonpositive degrees. Hence $\mathcal E$ is concentrated in degree zero by nonnegativity of occupied cohomology. By (5) its numerator consists of $V_g$. From the exact sequence in degree zero,
$$
         P_{s,c}=\sum_g V_g G(s,c-g)-\mathcal B_c+I_c,\qquad
                              I_c=\operatorname{im}\delta_J .                 \tag{12}
$$
Here the subtracted quotient is the cokernel of $\delta_J$ including in degree two, where $\mathcal A_2=0$.

For $r\ge3$ the module $\mathcal B$ starts at degree $r$, one earlier than $\mathcal A$. The surjection onto $\mathcal B/I$ induces a surjection on generators. Thus $V_r$ covers $\mathcal B_r=[r^2+r-4]$. The remaining numerator of $-\mathcal B$ for $g\ge r+1$ is
$$
                         (-1)^{g-r-1}[b_g] E_{s-g}^{N}
$$
by the same table calculation. Here $\beta=r^2-5>0$. We compare $I$ separately. For $r=2$ we will instead use the entire cokernel in (12).

At $J>r+1$ we have $\mathcal Q$ in strictly negative degrees. Thus $\mathcal E$ has only $P$ in degree zero, with numerator $V_g$ by (5).

## 4. The last shifts for $J\ge2$

At $g\ge s-1$ the Euler numerator of $\mathcal E$ is $V_g$ in all cases of Section 3. We claim
$$
      V_{s+1}=V_s=0,\qquad c_2(V_{s-1})\ge c_0(V_{s-1}).                      \tag{13}
$$
Use [the three continued twists (10)](../neighboring-tails/Proof.md#4-three-twists-and-the-shift-identity), which apply to this Euler numerator since it is supported between $2$ and $s+1$ by (5). Write $Y_t$ for the coefficient at site power $u^s$ for $t=-1,0,1$. The transverse transpose is $(r,r,r,1)$. We give the boundary calculation since here the total degree $r+1$ of the last two variables exceeds the second part by one.

After multiplying by the Vandermonde use the exponents $r+3,r+2,r+1,1$. For $x_1$ the polynomial part at infinity has degree at most $r+3$. For equality one must take the leading Vandermonde term in $x_1$, all $t+2$ pairs $x_1x_2$, and use each of the remaining $r+1$ letters in $x_3,x_4$ with $x_1$. At most $t+3$ of these letters can avoid $x_2$, by the exterior factors on the pairs $x_1x_3,x_1x_4$. The $x_2$ exponent is already at least
$$
                      2+(t+2)+(r+1)-(t+3)=r+2 .
$$
Here the two is the remaining Vandermonde degree in $x_2$, necessarily its leading term since every available last letter occurs with $x_1$. Thus no single $x_2$ factor can be used. The maximum site degree is $t+2+r+1-(t+1)=r+2$, using the leading denominator in $x_1$. This is below $s$. The [fixed poles](../neighboring-tails/Proof.md#41-the-poles-independent-of-the-site-variable) have degree at most $r+1-t<s$ as well. This proves $Y_{-1}=0$.

For a moving first pole, the remaining $x_2$ polynomial part has degree at most $r+3$ and we need $r+2$. Thus at most one of the last letters can be used without $x_2$, counting a missing leading Vandermonde power against this same allowance. By the [single-variable cancellation table](../hook-generators/Proof.md#3-eliminating-the-first-two-transverse-variables), at $t=0$ the isolated factors in $x_2,x_3,x_4$ are one. Interactions involving the first slot now have site degree zero. There are at most two pairs $x_2x_3$, and at most one site using $x_4$ together with $x_2$ (a pair or a triple). These give at most three powers of $u$. A pair $x_3x_4$ would cost two unused letters. Together with the first prefactor this gives at most $r+3<s$. There is no second moving pole, so $Y_0=0$.

At $t=1$ let the first pole be $1/(uz^a)$ with $a=\pm1$ locally. Its prefactor has highest site degree $r$ with coefficient $z^{ar}/(1-z^{-2a})$. The factor in $x_2$ alone is
$$
                \frac{1+z^{-3a} x_2}{1-uz^{-a} x_2}.
$$
Its leading coefficient at infinity is $-z^{-2a}/u$ and the next coefficient has site degree at most $-1$. The two pairs can now supply four powers. Each remaining site power needs a letter without $x_2$, so the bound is $r-1+4+1=r+4$. For equality all three copies of $x_2x_3$ and one of $x_2x_4$ are used, taking $x_3$ from the last Vandermonde. The remaining single is $x_3$ with highest coefficient $uz^{-a}$, and the other $r-4$ letters use $x_1x_2x_3$. In particular a triple $x_2x_3x_4$ cannot intervene at equality since $x_4$ is used by the pair. Summing over $a$, the extra term at $J=2$ is
$$
          -U_2 G(3,r-4)\sum_{a=\pm1}
               \frac{z^{a(r-2-1-(r-4))}}{1-z^{-2a}}
                      =-U_1U_2G(3,r-4).
$$

The moving pair is evaluated by [the two-pole formula](../four-twos/Proof.md#the-two-moving-poles), using the polynomial $V_r(z_0)$ there. The two leading exponents agree before the Vandermonde shift. Therefore (10) of the continued twists, with $Y_{-1}=Y_0=0$, gives the two vanishings in (13) and
$$
                 V_{s-1}=Y_1=[z_0^{r-2-J}]V_r(z_0)
                            -\mathbf1_{J=2}U_1U_2G(3,r-4).                    \tag{14}
$$
For $J=3$ use [the sign at offset five](../four-twos/Proof.md#the-sign). At $J=4$ the coefficient is $U_2G(3,r-5)$ from the hook with leg three. Later it vanishes. At $J=2$ use [the progression test](early.py). Only odd $r$ matter by parity. For $r\ge40$ the difference of multiplicities at two and zero is a quasipolynomial of degree at most two and period dividing twelve by the same Gaussian expansion as in the cited sign argument. Indeed the new term also uses the denominator $(1-q)(1-q^2)(1-q^3)$ at $q=z^{-2}$, with a fixed factor of order at most three. Its coefficient arguments have nonzero half-integral slopes and absolute constant terms below 20. The signs of those arguments have stabilized. The calculation tests the earlier values directly, then nonnegative initial differences through order two on each progression. This proves (13).

## 5. The first three numbers of sites

For $s\le a$ a numerator coefficient at shift $g$ in $P_{s,\bullet}$ multiplies
$$
 D_{s-g}(s),\qquad D_h(s)=G(a,b-s)G(s,a-s+h)-G(b,a-s)G(s,b-s+h)
$$
in $Y_{b,a}-Y_{a,b}$. Counts $s>a$ give only target terms. We use the following comparisons at $s\le a$.

* $D_0(s)=0$ by factorial cancellation. For $s\ge5$ and $2\le h\le s-2$ use the [positive](../odd-exterior/Proof.md#1-the-comparison) and [adjacent](../adjacent-twists/Proof.md#1-the-result) twist theorems.
* At $s\ge6$ we have $F D_1(s)\succeq0$ for any genuine $F$ with $c_2(F)\ge c_0(F)$. Indeed use the [first positive twist](../occupied-splitting/Proof.md#5-the-first-positive-twist) at gaps of at least two. At the adjacent gap the theorem just cited leaves only a scalar loss covered at two, or a product with $U_2-1$. For every positive $j$, $(U_2-1)U_j$ is genuine, and $(U_2-1)(1+U_2)$ is genuine as well.
* Put $C(s)=-D_{-1}(s)$, $C_2(s)=-D_{-2}(s)$ and let primes decrease both orders $a,b$ by one. Then $[l]C(s)$ is genuine for $l\ge2$, $s\ge4$ by [the hook sign theorem](../hook-classification/Proof.md#2-the-criterion-at-every-gap).

### The first two numerators

We have
$$
 \begin{aligned}
 P_{M,c}&=[r] G(M,c-M-1),\\
 P_{N,c}&=A G(N,c-N+2)+B G(N,c-N+1)+H G(N,c-N)-G(N,c-N-2),\\
 A&=[r-2]G(3,r-3),\\
 B&=[r-1][r+1][r+2]+[r][r-2]^2,\qquad H=[r]^2+[r-1][r-3].                  \tag{15}
 \end{aligned}
$$
The first formula follows from [the identity with three full columns](../single-four/Proof.md#5-two-first-site-identities) at $w=0$. For the second, (7) gives $K_{N,c}-[c+1]K_{M,c}$. We justify a short interpolation certificate for all $c\ge3$ and $r\ge2$.

Use [the marked-slot calculation](Generators.md#5-the-small-indices) for $K_{N,c}$ with $\delta=(3)$. The inequalities on unused slots hold since $r\ge2$. There are at most four distinguished sites, counting the mark and the at most three dual letters. If $l$ sites are distinguished, the empty sites give
$$
                  E_{N-l}^{c-2}=\prod_{i=2}^{N-l+1}[c-i]/[N-l]!.
$$
This includes the vanishing range. The remaining binary factors have Laurent degree at most $l$ in $z^c$ with parity $l$. This follows by expanding the symmetric and exterior factors at each positive slot count by Gaussian factorials, counting the marked slot separately. The incidence factors and the subtractions outside the site series are independent of $c$. Every term contains $\prod_{i=2}^{N-3}[c-i]$ as a Laurent polynomial. The same holds for $[c+1]K_{M,c}$ and the proposed expression for $P_{N,c}$. After formal division the degree is at most four with even parity. Thus it suffices to test the five twists $c=N-2+u$, $0\le u\le4$, where that common factor is nonzero.

At these twists $E_{N-l}^{c-2}=G(N-l,u+l-4)$ has degree at most four in $z^r$ (or is zero). The distinguished factors add at most four. The proposed answer also has degree at most eight by the same product formula, as does the pure-site subtraction. Therefore the [seventeen specializations](early.py) at $2\le r\le18$ verify the identities over $\mathbb Q(z)$ and prove (15).

### Cancellation

At $s=N+1$, by (10) and (14), the numerator coefficient of twist one is
$$
                W=V_{s-1}+[2]G(3,r-2)-[r].
$$
For $r\ge3$,
$$
        B-[r]\succeq0,\qquad W-[2][N]\succeq0,                               \tag{16}
$$
and both differences have $c_2\ge c_0$. Indeed $[r-2]^2$ contains a scalar and all terms left in $B-[r]$ have a positive-order factor. For $r=3$ the second difference is $U_4+2U_2$ by (14). At $r=4$ or $r\ge6$, $G(3,r-2)$ contains $U_{r+2}$ by counting solutions of $2i+3j=r-4$, and for $r=5$ one uses $U_9+U_5+U_3$ directly. Thus $[2]G(3,r-2)$ covers $[2][N]=U_{r+3}+U_{r+1}$, as well as the disjoint $[r]$. For the latter use $U_r$ in the cubic when $r-3$ is representable by $2i+3j$, and at $r=4$ use $U_2$ instead. These counts are within the range where the numerator factors of the Gaussian have not entered. None of the subtractions affects orders zero or two at $r\ge4$, so (13) and the factor $[2]$ give the sign assertion.

At $r=2$ we have $W=0$ and $B-[r]=[2][5]$. In this case $(B-[r])D_1(N)$ is genuine too, since $D_1(N)=C(N)+C(M)$ by [the hook identities (3)](../end-twos/Proof.md#2-cancellation-at-a-single-two).

For $a=M$, the target contribution at $N$ includes $B\,G(M,b-N)$ by (15). This covers the entire source $[r]G(M,b-N)$. For $a=N$ the contribution at $M,N$ is
$$
          A D_2(N)+(B-[r])D_1(N)+[r]C(N)+C_2(N)
$$
by the same identity, and $C_2(N)=G(N,b-N-2)$ at these orders. Hence we may assume $a\ge N+1$.

Use $L=a+b-N$. The remaining negative twists give
$$
 \begin{aligned}
 C_2(N)-[2][N+2]C(N+1)+[2]C_2(N+1)
        &=[N+1]C(N)-[L]C'(M)-[2][L-1]C'(N)\\
        &=[N+1]C(N)+[L-2]C'(M)-[2][N]D_1(N+1).
 \end{aligned}                                                              \tag{17}
$$
These are precisely [the two bracket identities (3) and (4)](../end-twos/Proof.md#2-cancellation-at-a-single-two) and $[2][L-1]-[L]=[L-2]$. Combining (15) and (17) leaves, besides the genuine twists at least two,
$$
       (B-[r])D_1(N)+([r]+[N+1])C(N)+[L-2]C'(M)
                       +(W-[2][N])D_1(N+1).
$$
This proves the first three comparisons together for $r\ge3$.

### Six sites at $r=2$

At $r=2$ it remains to prove
$$
                  V_*D_2(6)\succeq[2][5]D_1(6)                               \tag{18}
$$
using (11). Put $x=a-6,y=b-6$, $D=x+y$, $T_i=G(x+i,y-i)-G(x-i,y+i)$. The [common-root formula](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference) gives the difference in (18) as
$$
        [2]T_1\big(V_*G(5,D+2)-[5]G(5,D+1)\big)+V_* T_2 G(4,D+2).
$$
In the parentheses multiply a binary quartic by the variable quintic over the polynomial ring on quintics. This injects the source into the $U_9$ component of the target, since multiplication by a nonzero form is injective.

The [small test](early.py) covers $D\le44$. At larger even $D$ both exterior differences are genuine by symplectic exterior transfer. At odd $D$ and $x<i$ use genuineness directly. At $x=i$ we have $T_i\succeq U_{2i}-1$ by the quadratic invariant on $U_{2i}$, and both $[2] (U_2-1)$ and $V_*(U_4-1)$ are genuine. For $x>i$, by [the large exterior classification](../exterior-drops/Proof.md#4-applying-the-classification) with $i=1,2$, the only possible loss has the form $U_{j-2}+U_{j+2}-U_j$ with $j\ge2$ even, plus genuine remainder. Its product with any odd order is genuine by Clebsch–Gordan. This proves (18).

## 6. Completing the comparison

For $s=M+J\le a$, $J\ge3$, the genuine numerator terms of Section 3 contribute genuine differences by (13) and the twist comparisons in Section 5. In this statement we reserve the terms in (8), use $V_r$ first for the subtraction in (12) when $r\ge3$, and retain $V_2$ at $s=7,r=2$ for the estimate below. We now compare the signed terms.

### The signed sums

For $J\le r$ combine (8) and (9). With $\rho=J+1$ we need the sign of the following expression for $(m,K)=(M,\alpha),(N,\beta)$ and $B_0=s-m+1$,
$$
    [\max(K,0)] E_\rho^m D_\rho(s)+
      \sum_{h=0}^{\rho-1}(-1)^{\rho-h}
                  [K-(\rho-h)B_0] E_h^m D_h(s).                             \tag{19}
$$
At $J=r+1$, $r\ge3$, the remaining part of $-\mathcal B$ in (12) gives the same expression at $(N,\beta)$ since then $\beta>0$. In all these uses $m\ge5$ and $m>\rho$.

Put $x=a-s$, $y=b-s$. By [the signed sum identity (12)](../end-twos/Syzygies.md#4-the-signed-relation-sum), (19) is the sum over $1\le i\le\min(y,\rho)$ of
$$
      E_i^m T_i R_i(K),\qquad T_i=G(x+i,y-i)-G(x-i,y+i).
$$
Here $R_i$ is the [line Koszul sum (1)](../end-twos/Syzygies.md#1-a-koszul-sum) at parameters
$$
              B=B_0,\quad n=m-i,\quad S=s-i,\quad
              k'=m-\rho,\quad p'=x+y+\rho .
$$
Indeed expand $D_h(s)=\sum_i E_i^h G(s-i,x+y+h)T_i$ and use $E_h^m E_i^h=E_i^m E_{h-i}^{m-i}$. All $R_i(K)$ are genuine since $1\le k'\le m-i$. At even gaps use exterior Lefschetz for $T_i$.

At odd gaps the [exterior estimate](../end-twos/Syzygies.md#3-a-layer-comparison) shows that $E_i^m T_i$ can have a loss only at zero, requiring odd $m,i$. This loss is covered at two, so any loss after multiplication must still be at zero. Every expanded product at twist $h$ has parity
$$
       K-(\rho-h)B_0-1+h(m-h)+s+sh\equiv r-1\pmod 2
$$
for either choice of parameters. Thus a loss requires $r$ odd and $m=M$. Now $\alpha$ is odd. If $|\alpha|\ge2$, the Koszul sum has $c_2\ge c_0$ by Lemma 1 there. For $|\alpha|=1$ it has $c_2+c_4\ge c_0$ and the exterior estimate covers the loss also at four. The sole exception to the latter estimate requires $M=5$, hence $r=3,J=3,\alpha=5$. This proves (19).

### The image and the seven-site exception

At $J=r+1$ and $r\ge3$, let $w=c-J$ and $l=Mc+1-M-J$. By (3),
$$
           I_c=U_l G(J,w)-U_{l-2J}G(J,w-2)
                          -U_{l+w-2J+2}G(J-1,w-2).
$$
Apply the [restriction identity (11)](../rectangular-correction/Proof.md#4-kernel-and-cokernel) exactly as in [the five-row calculation](../occupied-threes/Proof.md#5-the-connecting-map-at-n2r). It gives the following sum for $c=a,b\ge s=2J+1$.

| Order | Gaussian |
|---|---|
| $l+3w$ | $G(J-3,w)$ |
| $l+2w-J+2,\ l+2w-J,\ l+2w-J-2$ | $G(J-2,w-1)$ for each |
| $l+w-2J$ | $G(J-1,w-2)$ |

These rows have genuine comparison by [the image estimate](Comparisons.md#2-the-image). In detail, if $n$ is the first Gaussian index, its second is $c-s+\sigma$, where $\sigma=s-3-n$. Its binary length at $a$ is at least $a$, and the increment to $b$ is $(\sigma+3)(b-a)$.

For $r=2$ and $a\ge7$, (3) and (12) subtract $U_{7c-13}+U_{7c-17}$ at $s=7$. The numerator $V_2$ here is $U_1$ since only $\mathcal B_2$ contributes at degree two. Together with the last two rows of (4) these terms have genuine comparison by [the seven-site estimate](Comparisons.md#3-seven-sites).

All other terms, including every count above $a$, have now been accounted for. This proves (1). $\square$

The [ordinary calculation](ordinary.py) extracts the original plethysms by the transverse involution before comparing the full Euler formula, the three-column rule, the numerator signs and the convolved corrections. It includes $132$ ordinary comparisons. A [second check](cycles.py) uses cycle traces. The [map calculation](maps.py) tests ranks of the connecting maps on exterior cycles and compares alternating sums with marked partitions. The rank tests are performed modulo a prime and serve as checks of the characteristic-zero calculation.
