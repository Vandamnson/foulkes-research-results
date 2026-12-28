# The ordinary Foulkes comparison through third part three

Research draft, 28 December 2026. We work over the complex numbers. The argument uses earlier drafts and exact finite calculations. Independent mathematical review and proof assistant verification are pending.

## 1. Result

**Theorem.** Let $1\le a\le b$ and let $\lambda$ be a partition of $ab$ with $\lambda_3\le3$. Then
$$
                      [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].             \tag{1}
$$
There is no bound on the height, the two leading parts or the gap. The unrestricted conjecture remains open in this work.

It suffices to consider odd gaps and
$$
          \lambda=(A,B,3^{r-1}),\qquad A\ge B\ge3,\quad r\ge3.
$$
Indeed we have the drafts for [third part at most two](../hook-reflection/Proof.md), [threes, twos and ones](../hook-generators/Proof.md), [threes and ones](../hook-coefficients/Proof.md), [threes and twos](../transvectants/Proof.md), [a single three](../three-with-ones/Proof.md) and [all even gaps](../three-rectangle/Proof.md). With $s=r+1$, assume $a\ge s+2$, since the source vanishes for $a<s$ and $s\le a\le s+1$ is covered by [the one-short comparison](../one-short/Proof.md#1-ordinary-results).

Use binary special linear characters $U_j=\operatorname{Sym}^j\mathbb C^2$, $[l]=(z^l-z^{-l})/(z-z^{-1})$, $[l]!=\prod_{j=1}^l[j]$, $G(n,c)=\operatorname{Sym}^c U_n$, $E_i^M=\bigwedge^i U_{M-1}=G(i,M-i)$. Thus $[l]=U_{l-1}$ at positive length. Negative Gaussian parameters give zero. Write $V\succeq W$ when $V-W$ has nonnegative multiplicity $\mu_j$ at every $U_j$, and call $V$ genuine if $V\succeq0$.

Put $v=r-1$, $\nu=(3^v)$, $p=3v$. At $n$ symmetric sites of degree $c$ define
$$
   K_{n,c}=\sum_{A+B=nc-p,\ A\ge B\ge3}
                   [s_{(A,B,\nu)}]h_n[h_c]\, U_{A-B}.
$$
These are the transverse highest vectors of type $\nu$ invariant under shears adding combinations of the two binary rows to the transverse rows. Write $P_{n,c}$ for their image on retaining only monomials occupied at all sites, meaning of positive transverse degree at each. We use the [exact four corrections](../rectangular-correction/Proof.md#1-result)
$$
             K_{b,a}-K_{a,b}=
             \sum_{n=s}^p \big(G(a,b-n)P_{n,a}-G(b,a-n)P_{n,b}\big)
                 +\sum_{\rm rows}(Z_{b,a}-Z_{a,b}).                          \tag{2}
$$
All four correction differences are genuine by [the marked-partition comparison, Theorem 2](../three-rectangle/Proof.md#1-result). At $r=3$ we shall combine two of them with one occupied term. For $n>a$ the occupied contribution is genuine. At $n=a$ use generation by symmetric multilinear coefficients from degree $n$ onward, valid for $n\ge s+2$ by [the incidence calculation](../one-short/Proof.md#3-occupied-sites).

A term $V G(n,c-g)$ in $P_{n,c}$ contributes $V D_{n-g}(n)$ to (2), where
$$
 D_h(n)=G(a,b-n)G(n,a-n+h)-G(b,a-n)G(n,b-n+h).
$$
Here $D_0(n)=0$ by the Gaussian factorial formula. For $n<a$ and $2\le h\le n-2$, $n\ge5$, we have $D_h(n)\succeq0$ by [positive twists](../odd-exterior/Proof.md#1-the-comparison) and [adjacent twists](../adjacent-twists/Proof.md#1-the-result).

We first combine $n=s,s+1$. Further site counts use two layers of relations governed by powers of a repeated linear factor. At a single internal degree the two layers can interact. We detect enough independent generators there by [a determinant construction](Generators.md) and handle one exceptional pair by a third transvectant. At $n=2r$ we compare the image of the connecting map itself.

## 2. The first two terms

Set $C(n)=-D_{-1}(n)$, $C_2(n)=-D_{-2}(n)$ and let primes indicate orders $a-1,b-1$. Here write
$$
             x=a-s-1,\quad y=b-s-1,\quad d=y-x,\quad
             D=x+y,\quad L=s+1+D.
$$
By [the two occupied formulas (8) and (9)](../one-short/Proof.md#4-the-first-two-site-counts), the contribution at $s,s+1$ is
$$
\begin{aligned}
 R={}&-C_2(s)+G(3,s-4)D_1(s+1)+[2][s+2]C(s+1)-[2]C_2(s+1)\\
   ={}&G(3,s-4)D_1(s+1)+[L-1]C'(s)+\frac{[x][y]}{[L]}C(s).                 \tag{3}
\end{aligned}
$$
Indeed [identities (3) and (4) for the hook](../end-twos/Proof.md#2-cancellation-at-a-single-two) give
$$
\begin{aligned}
 [s+2]C(s+1)-C_2(s+1)&=[L]C'(s),\\
 [2][L]C'(s)-C_2(s)&=[L-1]C'(s)+[L+1]D'_1(s)-[s+1]C(s),\\
 [L]D'_1(s)&=[s]\big(C(s+1)+C(s)\big).
\end{aligned}
$$
Use $[s][L+1]C(s+1)=[x+1][y+1]C(s)$ by factorial cancellation, and $[s][L+1]-[s+1][L]=-[D+1]$, $[x+1][y+1]-[D+1]=[x][y]$.

The middle term of the last line of (3) is genuine by [the hook sign theorem](../hook-classification/Proof.md#2-the-criterion-at-every-gap), since $s\ge4$. In particular the last term of (3) is a Laurent polynomial. To see its sign put
$$
        t=s-1,\qquad i=x-1,\qquad j=y-1,\qquad N=t+i+j+3 .
$$
Using the [factorial formula for a hook](../hook-recurrence/Proof.md#1-the-binary-character), that term equals
$$
       [d][N+2]\,
       \frac{[N]!}{[t]![i]![j]![t+i+3][t+j+3][i+2][j+2]}.                  \tag{4}
$$
Its multiplicities are nonnegative by [the coefficient estimates](Estimates.md#1-the-early-rational-product).

### The first positive twist

For $n=s+1$ the remaining term of (3) is $G(3,n-5)D_1(n)$. We also need the sign of $G(3,n-8)D_1(n)$ at $n=r+3$ below. For $n\ge6$ the [first twist comparison](../occupied-splitting/Proof.md#5-the-first-positive-twist) treats gaps at least two. At gap one [the adjacent comparison](../adjacent-twists/Proof.md#1-the-result) gives the sign except at $a-n=1$ and at $a-n=2$ with $n=7,9$. The latter products are checked in [special.py](special.py).

At $a-n=1$ and gap one we have $D_1(n)=G(4,n-1)(U_2-U_0)$. For $m\ge1$ the cubic $G(3,m)$ has $\mu_2+\mu_6\ge\mu_0$ by [the hook inequalities (12)](../end-twos/Proof.md#5-the-free-terms), using the one-row hook and parity. Pair each scalar with a $U_2$ or a $U_6$. The former pair suffices by Clebsch–Gordan. The latter gives $U_2-U_0+U_4+U_8$ after multiplication by $U_2-U_0$, so use $\mu_4 G(4,n-1)\ge\mu_0 G(4,n-1)$ from the same inequalities. Unused positive orders give genuine products directly. For $m=n-8=0$ use the whole early sum (3) at $s=6,a=9,b=10$ together with $D_1(8)$. Their scalar multiplicities are $42,-1$ and the sum is genuine by [direct calculation](special.txt). This use of $R$ occurs only once.

At $s=4,n=5$ the early comparison is proved in [the small-width calculation](Estimates.md#2-the-first-twist-at-five). This completes the first two terms, with the stated allowance for one subsequent term.

## 3. The two layers of relations

Fix $n=r+J$ with $3\le J$ and $n\le\min(a-1,p)$. Work over $R_n=\operatorname{Sym}(U_n)$ in binary degree $c$. Symmetric multilinear coefficients supply this polynomial ring by binary factorization and preserve occupancy. We use a subscript $g$ for internal degree in its Koszul complex and put
$$
                    k=r-J,\qquad
           \alpha=J^2-2r+2,\qquad \beta=J^2-J-2r-2 .
$$

### The two Koszul complexes

We give the details needed to combine the calculations in [the occupied case, Section 2](../shared-row/Proof.md#2-the-occupied-character-in-binary-degree) and [the rectangular interaction](../rectangular-correction/Proof.md#2-the-two-constituents). On the product of $n$ binary lines form the shear cochains of the occupied quotient, in transverse type $\nu$ and symmetric site invariants. At a site of positive transverse degree $d$ the sheaf is $\mathcal O(-d)$ tensored with the degree-$d$ symmetric power of the transverse space. The differential replaces transverse letters by binary ones and discards terms becoming pure. Use common twist $c$. At $c<0$ hypercohomology vanishes below $n$. At $c=0,1$ it vanishes entirely. Indeed after transposing the transverse alphabet and using three variables, site degrees are at most three. At zero only pairs and triples can occur, and at one only singles and triples. Triples give determinant factors, at most $v$, while the other sites use an exterior power of a three-dimensional space by the permutation signs, at most three, as in [the site calculation](../occupied-splitting/Proof.md#32-the-two-smaller-widths). Here $n\ge v+4$.

At $c\ge2$ the section row suffices. Denote the resulting graded complex, truncated to $c\ge2$, by $\mathcal E$. Write $\mathcal K$ for the operation of applying the Koszul complex of the binary coefficients $U_n$ with exterior index $j$ in degree $-j$, taking the total complex. Then
$$
 H^d(\mathcal K\mathcal E)_g=0\quad(d<0),\qquad
        V_g=H^0(\mathcal K\mathcal E)_g=0\quad(g<2\ \text{or}\ g>n).          \tag{5}
$$
In fact before truncation the whole complex is acyclic by absence of base points of the symmetric multilinears. Its quotient by the subcomplex at $c\ge2$ has cohomology only from $c<0$ and in total degree at least $n-(n+1)=-1$. This quotient is acyclic for $g>n$ since $c=g-j$ with $j\le n+1$. Taking the long exact sequence gives (5).

At each $c\ge2$ resolve the occupied quotient by the **outer** Koszul complex on pure generators $U_c$. In this model of $\mathcal E$ let $\mathcal L$ be the subcomplex of shear kernels, with terms $\bigwedge^j U_c\,K_{n-j,c}$ in degrees $-j$. Its image on degree-zero cohomology is the occupied module $P=\bigoplus_{c\ge2}P_{n,c}$. Write $\mathcal Q$ for the quotient complex. These constructions respect the binary coefficient action. On labeled sites one multiplies by a symmetric multilinear coefficient in all the slots, including the exterior ones. This commutes with the outer maps and with the shears.

In $\mathcal Q$ the only row after shear cohomology is at height $v$. It has the two successive constituents in [formula (6) of the rectangular calculation](../rectangular-correction/Proof.md#2-the-two-constituents). That calculation extends to $c\ge2$ here. The first position is fixed in the shuffle rule, and the centered shape after removing the leading row must have all parts two by the centered size test. The shapes $(2^{r-1})$ and $(2^r)$ are realized by the determinant square with site degrees at most two. Each has multiplicity one from $r$ and $r+1$ sites respectively. The smaller binary type at any site count is a submodule for both actions, since it cannot map to the larger by adding the available binary order. On the two associated quotients the actions are binary multiplication by the [maximal first-letter calculation](../binary-tableaux/Tableaux.md#5-outer-cohomology-of-the-retained-term). In particular the highest binary multiplier adding one to the twist preserves the same dehomogenized vector, and the inclusion on increasing the site count is independent of the twist.

The outer cohomology of each constituent alone is concentrated at exterior index $J$ and $J-1$, respectively. Therefore $\mathcal Q$ is represented in the derived category by a triangle
$$
        \mathcal B[-k]\longrightarrow\mathcal Q
               \longrightarrow\mathcal A[1-k]\longrightarrow\mathcal B[1-k],
$$
where the two graded modules are
$$
 \begin{aligned}
       \mathcal A_c&=G(J,c-J)U_{rc-r+1-J},\\
       \mathcal B_c&=G(J-1,c-J+1)U_{(r+1)c-r-J-2}.                            \tag{6}
 \end{aligned}
$$
We use cohomological shifts, so the two degrees are $k$ for $\mathcal B$ and $k-1$ for $\mathcal A$. To see the triangle directly, truncate the shear columns at their single cohomology row and use its short exact sequence of outer complexes. For the individual modules the evaluation kernel on the binary line is $U_{c-1}\mathcal O(-1)$. The initial twists are $rc-r+1$ and $(r+1)c-r-3$, nonnegative. When the exterior powers survive, i.e. $c\ge J$ or $c\ge J-1$, the respective final twists in (6) are also nonnegative, using $r\ge3,J\ge3$. Thus the exterior evaluation sequences give exactly (6). Dividing by the point brackets and Vandermonde in the moving points identifies the $R_n$ actions as restriction to forms $x^r W$ and $x^{r+1}W$, with $W$ of degrees $J,J-1$ respectively, as in [the one-row computation](../shared-row/Proof.md#21-the-two-cohomology-degrees). No splitting between these two modules is assumed.

### Taking the inner Koszul complex

If $J>r$, $\mathcal Q$ is in strictly negative degrees. The long exact sequence gives only $P$ in degree zero of $\mathcal E$. By (5) its numerator over $R_n$ consists of the genuine $V_g$, $2\le g\le n$. Here and below the numerator $(N_g)$ means the character is $\sum_g N_g G(n,c-g)$, by the Koszul Euler identity.

At $J=r$ the same reasoning gives only degree zero in $\mathcal E$, with
$$
                  P_{n,c}=\sum_{g=2}^n V_g G(n,c-g)
                                   -\mathcal B_c+ I_c,\qquad
                  I_c=\operatorname{im}(\delta_r:\mathcal A_c\to\mathcal B_c).
                                                                               \tag{7}
$$
Indeed the quotient of $H^0(\mathcal E)$ by $P$ is the cokernel of the connecting map. This is an exact sequence of modules. We return to (7) in Section 5.

Suppose $J<r$. The complex $\mathcal Q$ has no negative cohomology, so $\mathcal L$ is quasi-isomorphic to $P$ in degree zero. In particular its Euler character gives the first formula in [the finite calculation (7)](Generators.md#6-the-finite-generator-calculation). At internal degree $g$ the inner Koszul cohomology of the two outside objects in the triangle for $\mathcal Q$ is as follows. Use
$$
       a_g=\alpha-(g-r)(J+1),\qquad b_g=\beta-(g-r)J.
$$
For each entry take the absolute bracket length and the indicated exterior character. A zero length contributes nothing.

| Module | Signed length | Exterior character | Degree if positive | Degree if negative |
|---|---|---|---|---|
| $\mathcal A[1-k]$ | $a_g$ | $E_{n-g}^r$ | $r-1-g$ | $r-g$ |
| $\mathcal B[-k]$ | $b_g$ | $E_{n-g}^{r+1}$ | $r-1-g$ | $r-g$ |

Indeed apply [the two Tor degrees](../shared-row/Proof.md#22-koszul-homology-of-the-repeated-root-module). For initial degree $j=J,J-1$ and repeated factor of degree $M=n-j$, the evaluation kernel is $U_{M-1}\mathcal O(-j-1)$ by polarization. Exterior index $g-j$ gives $E_{g-j}^M=E_{n-g}^M$. Its line twist is the initial twist in (6) at $c=j$, decreased by $(g-j)(j+1)$. Adding one gives the signed length in the table, and first line cohomology raises total degree by one.

For $g\le r$, $\mathcal K\mathcal Q$ is supported in degrees at least $-1$. By (5) and the sequence of $\mathcal L,\mathcal E,\mathcal Q$ there is no higher Tor of $P$ at $g$. Thus its numerator at $g$ is the genuine $T_g=(P/U_n P)_g$. At $g=r$ it contains $H^{-1}(\mathcal K\mathcal Q)_r$. In particular
$$
           T_r\succeq [\max(0,\alpha)]E_J^r+
                                  [\max(0,\beta)]E_J^{r+1}                 \tag{8}
$$
unless $\alpha>0>\beta$. Only in this case can a degree $-1$ term from $\mathcal A$ map to a degree zero term from $\mathcal B$. Since $\beta=\alpha-J-4$, the window is exactly $1\le\alpha\le J+3$. The [generator proposition](Generators.md#1-the-bound) supplies (8) in the window too, with one exception $J=3,r=4$. We handle this pair without using (8).

For $g>r$, $\mathcal K\mathcal Q$ is in strictly negative degrees. Hence $\mathcal K\mathcal E$ has only $V_g$ in degree zero at this $g$ by (5) and the same sequence, since $\mathcal K P$ has no positive terms. The numerator of $P$ there is the difference of the Euler characters, giving
$$
           V_g+(-1)^{g-r}\big([a_g]E_{n-g}^r+
                                      [b_g]E_{n-g}^{r+1}\big).              \tag{9}
$$
All terms vanish beyond $n$. This argument uses the Euler characteristic only after retaining the actual quotient at degree $r$.

### The last two coefficients

In the three cases above
$$
             V_n=0,\qquad
             V_{n-1}=\begin{cases}
                         G(3,v-4)&J=3,\\
                         0&J>3.
                       \end{cases}                                           \tag{10}
$$
Indeed the Euler character of $\mathcal E$ has numerator supported in degrees $2,\ldots,n$. At $J<r$ this follows also by the calculation just made at $g>r$, and the two highest coefficients are the stated Koszul groups there. Apply [evaluation at two negative twists](../hook-generators/Proof.md#2-evaluating-the-occupied-series-at-two-negative-twists) to the Euler character at large $c$. For clarity the [pole calculation](../boundary-generators/Proof.md#3-the-polynomial-term-at-infinity) applies with $m=v$, $f=0$, $\rho=J$ in its notation. The first polynomial part has degree at most $v+1<v+2$, and the additional part from the second variable has degree at most $v+2$ in site count, below $n=v+1+J$. The fixed pair vanishes. The moving pair contributes only to the second coefficient and gives the hook $\mathbf S_{(v-J,1^J)}U_3$, zero for $J\ge v$ or $J\ge4$. Removing a full column gives (10). This argument uses the pole computation itself, without the positive-$f$ assumption of its application there.

All genuine coefficients in degrees at most $n-2$ contribute genuine terms since $g\ge2$. The coefficient (10) at $n-1$ was handled in Section 2. It remains to compare (8) together with the signed terms in (9), and to handle (7).

## 4. Comparing the signed terms

For a fixed site count put $x=a-n$, $y=b-n$, $D=x+y$, $d=y-x$. We use
$$
        T_i(x,y)=G(x+i,y-i)-G(x-i,y+i).
$$
This two-argument notation distinguishes an exterior difference from a generator $T_g$. By [the common-root identity](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference),
$$
      D_h(n)=\sum_{i=1}^{\min(h,y)}
                    E_i^h G(n-i,D+h)T_i(x,y)\qquad(h\ge1).                  \tag{11}
$$
Consider the sum
$$
  [\max(K,0)]E_J^M D_J(n)
       +\sum_{h=0}^{J-1}(-1)^{J-h}
                        [K-(J-h)B] E_h^M D_h(n),\qquad B=n-M+1.             \tag{12}
$$
For $3\le J<r$ we need $(M,K)=(r,\alpha),(r+1,\beta)$ by (8)–(9), using $g=n-h$. We also use $(r+1,\beta)$ for $J=r\ge4$. Thus $M\ge J+1$. Temporarily exclude $r=4,J=3$.

At each $i\le\min(J,y)$ this is $E_i^M T_i(x,y) R_i(K)$ summed over $i$, by $E_h^M E_i^h=E_i^M E_{h-i}^{M-i}$. Here $R_i(K)$ is [the line Koszul sum (1)](../end-twos/Syzygies.md#1-a-koszul-sum) with that note's parameters
$$
       B=n-M+1,\qquad n'=M-i,\qquad k'=M-J,\qquad
                       S=n-i,\qquad p'=D+J .
$$
In particular $R_i(K)$ is genuine. We have $M\ge5$, so [Lemma 2 there](../end-twos/Syzygies.md#3-a-layer-comparison) says the first factor $V=E_i^M T_i(x,y)$ can lose only at the scalar, and then $M,i$ are odd with $\mu_2 V\ge-\mu_0 V$. Thus a loss in the product must still be at the scalar by Clebsch–Gordan. Every term of (12), including its individual summands in (11), has parity $v$ in its binary orders. Indeed $D_h(n)$ has parity $n+nh$ since $ab$ is even, $E_h^M$ has parity $h(M-h)$ and the bracket has parity $K-(J-h)B-1$. Summing gives $v$ modulo two for both choices. Thus a possible loss also requires $v$ even, i.e. $r$ odd, so $M=r$.

For $|K|\ge2$ use $\mu_2 R_i(K)\ge\mu_0 R_i(K)$ by Lemma 1 of the same note. At $|K|=1$ use $\mu_2+\mu_4\ge\mu_0$ there and $\mu_4 V\ge-\mu_0 V$ by Lemma 2. The exception in that lemma is $M=5,i=1,x=5,y=6$. Here $r=5$ and $|\alpha|=1$ require $J=3$, $\alpha=1$. The product at this single index is genuine by [direct evaluation](special.txt) of (12) after (11).

### Zero length at the cutoff

At $K=0$ we need only $M=r$ and $r=J^2/2+1$, hence $J\ge4$ even and $k'\ge5$. The kernel bundle $\mathcal H$ in [the proof of Lemma 1](../end-twos/Syzygies.md#1-a-koszul-sum) is the kernel of the Koszul contraction with multiplication by $x^B$ in exterior degree $k'$ over the projective line of $x$. We claim all its splitting degrees are at most $-2$.

Evaluate the symmetric factor at a general point $z_0\in U_S^*$. The result belongs to the $k'$-th exterior power of the kernel of
$$
        U_{n'-1}\mathcal O\longrightarrow\mathcal O(B),\qquad
                 w\longmapsto z_0(x^B w).
$$
Indeed the induced Koszul differential is contraction by this functional, and one can first argue at the generic point of the line. Its linear system has dimension $\min(n',B+1)$ for general $z_0$. To see this take a sum of that many evaluations at distinct points and use independence of their two lists of powers by Vandermonde. Finitely many general $z_0$ suffice to make the evaluations injective on the symmetric factor, since powers of vectors in any dense open set span. If $n'\ge B+1$, the kernel is the sum of $n'-B-1$ trivial lines and $B$ copies of $\mathcal O(-1)$ by complete evaluation. Its $k'$-th exterior power has degrees at most
$$
                  -k'+n'-B-1=-(i+2).
$$
If $n'<B+1$ the kernel has no constant section, so all its summands have degrees at most $-1$, and the exterior power has degrees at most $-k'$. This proves the claim by the injection into a sum of these bundles.

Now $R_i(0)=H^1(\mathcal H(-1))$. The equivariant filtration by line degree has cohomology pieces which are products of genuine representations with $U_{j-1}$ for $j\ge2$, by the splitting bound. Therefore $\mu_2 R_i(0)\ge\mu_0 R_i(0)$, completing the proof of (12).

### The exceptional pair

Let $r=4,J=3$, so $n=7$. Discard the genuine term $T_r D_3(n)$. The remaining signed part in (9) contributes
$$
     C D_2(7)-B_* D_1(7),\qquad
     C=E_2^4+[7]E_2^5,\qquad B_*=[5]E_1^4+[10]E_1^5 .                       \tag{13}
$$
The terms through $D\le43$ are checked in [special.py](special.py). At $D\ge45$ the $i=2$ term of (11) is genuine. In fact $T_2$ is genuine at $x<2$, and for $x>2$ by [the large exterior classification](../exterior-drops/Proof.md#4-applying-the-classification). For $x=2$, $T_2=G(4,d)-1\succeq U_4-1$ since $d$ is odd and $U_4$ has a quadratic invariant. Both $E_2^4=U_4+U_0$ and $E_2^5=U_6+U_2$ give genuine products with $U_4-1$.

For the $i=1$ term it suffices to prove
$$
                [2]C G(6,D+2)\succeq B_* G(6,D+1).                           \tag{14}
$$
Indeed the difference has only odd orders and $U_e T_1$ is genuine at every odd $e>0$. At $x=1$ use $T_1\succeq U_2-U_0$ and at $x>1$ the exterior classification leaves only a genuine remainder plus $U_{R-2}+U_{R+2}-U_R$ with even $R>0$. Each such product with odd order is genuine.

At orders $1,3,5,7,9,11,13$ the multiplicity lists of $[2]C,B_*$ are respectively
$$
                  (3,4,5,4,3,2,1),\qquad (1,1,2,2,1,1,1).
$$
Over the polynomial ring in a binary sextic $F$ map each $U_j$ of $B_*$ with $j\ge3$ into a separate $U_j$ of $[2]C$ by the third transvectant $(F,\cdot)_3$. Map $U_1$ to a spare $U_7$ by multiplication by $F$. These maps are injective over the ring since they are so at $F=X^3Y^3$. Indeed the third transvectant is diagonal there on $X^{j-t}Y^t$, with entries up to normalization
$$
     \sum_{i=0}^3 (-1)^i\binom3i
                   (3)_{3-i}(3)_i(j-t)_i(t)_{3-i},
$$
using falling factorials. All are nonzero for the stated six values of $j$ by [the integer list](special.txt), with opposite entries on reversing $t$. Each map increases coefficient degree by one, giving (14). This proves (13) without requiring the failed generator bound at this pair.

## 5. The connecting map at $n=2r$

Here $J=r$ and (7) applies. For $r\ge4$, $\mathcal B$ first occurs at $c=r-1$ with character $[r^2-2r-2]$, and $I$ first becomes possible at $r$. The surjection from $H^0(\mathcal E)$ onto $\mathcal B/I$ induces a surjection on generators. Thus $V_{r-1}$ covers that whole first coefficient of $\mathcal B$. In the rest of $-\mathcal B$ the numerator at $g\ge r$ is
$$
                  (-1)^{g-r}[b_g] E_{n-g}^{r+1}
$$
by the evaluation kernel computation in Section 3. Here $b_r=\beta=r^2-3r-2\ge2$. Its contribution is exactly (12) for $(M,K)=(r+1,\beta)$. This leaves the image term of (7).

Put $w=c-r$ and $l=rc-2r+1$. For $c=a,b$ we have $c\ge 2r+1$. By [the kernel formula (10)](../rectangular-correction/Proof.md#4-kernel-and-cokernel) the image is
$$
 I_c=U_lG(r,w)-U_{l-2r}G(r,w-2)-U_{l+w-2r+2}G(r-1,w-2).
$$
Use the restriction identity $U_lG(t,w)=U_{l-t}G(t,w-1)+U_{l+w}G(t-1,w)$ from that same calculation twice to remove the first subtraction, and twice more on the term $U_{l+w}G(r-1,w)$ to remove the second. We obtain
$$
        U_{l+2w}G(r-2,w)+U_{l+2w-r}G(r-2,w-1)
                      +U_{l+w-r-1}G(r-1,w-1).
$$
One more restriction on the first and last terms gives five rows, listed by their order $u$ and Gaussian factor.

| $u$ | Factor |
|---|---|
| $l+3w$ | $G(r-3,w)$ |
| $l+2w-r+2$ | $G(r-2,w-1)$ |
| $l+2w-r$ | $G(r-2,w-1)$ |
| $l+2w-r-2$ | $G(r-2,w-1)$ |
| $l+w-2r$ | $G(r-1,w-2)$ |

Write $x=a-2r$, $y=b-2r$. For each first Gaussian index $t$ put $s'=2r-3-t$ and $E=u(a)+1$. Then $E\ge 2r+x$, $u(b)+1=E+(s'+3)(y-x)$. Its contribution from (7) is
$$
 \begin{aligned}
    &[E]G(t,x+s')G(y,t+x+s'+3)\\
    &\hspace{10mm}-[E+(s'+3)(y-x)]G(t,y+s')G(x,t+y+s'+3).
 \end{aligned}                                                               \tag{15}
$$
Each is genuine by [the comparison for the image](Estimates.md#3-the-five-rows-at-the-connecting-map). This completes the case $r\ge4$.

### The six sites at $r=3$

At $r=3$, $n=p=6$ the total occupied degree forces a single transverse letter at each site and no cochain factors. The section row is $\mathbf S_{(3,3)}U_{c-1}$ by Cauchy. Its numerator has $V_2=1,V_3=U_2,V_4=1$ and no other terms. In fact $V_5=V_6=0$ by (10) and the first three follow by evaluating the Schur functor at $c=2,3,4$. Explicitly the values are $1,U_6+U_2,G(6,2)+U_2 U_6+1$ by the two-row determinant. Thus its contribution to (2) is $D_4(6)+U_2D_3(6)+D_2(6)$ before subtracting the cokernel.

By [the second line of the cokernel calculation (10)](../rectangular-correction/Proof.md#4-kernel-and-cokernel), for $c=a,b$ the cokernel is $U_{6c-12}+U_{6c-16}$. Combine these subtractions with the last two correction rows in (2), whose parameters $(h,t,M,\beta)$ are $(3,1,6,-12),(4,1,6,-16)$. Each subtraction supplies the missing index zero with negative sign in [the marking formula (13)](../rectangular-correction/Proof.md#6-marked-partitions). At $t=1$ every partition containing a part at least $h$ had weight one. Subtracting all partitions leaves minus the rectangle of width $h-1$. This applies to both orientations since $a,b\ge7$. With $x=a-6$, $y=b-6$ split the difference by exact height $k=x+1,\ldots,y$. Removing a column gives $q^k\mathcal G(h-2,k)$, where $q=z^{-2}$ and $\mathcal G$ is the ordinary Gaussian polynomial. By reflection in [formula (15) there](../rectangular-correction/Proof.md#6-marked-partitions), the combined contribution of the subtraction and the two rows is minus
$$
          \sum_{(h,\beta)=(3,-12),(4,-16)}
                  \ \sum_{k=x+1}^y [ab+\beta+1-hk]\,G(h-2,k).                \tag{16}
$$
The [six-site estimate](Estimates.md#4-the-six-site-cost) proves that $D_4(6)$ dominates (16). The other two terms $U_2D_3(6)$ and $D_2(6)$ are genuine. This completes the last site count and proves (1). $\square$
