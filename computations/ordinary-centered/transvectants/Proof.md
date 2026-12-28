# A transvectant comparison for sections

Research draft, 28 December 2026. Work over the complex numbers. Independent mathematical review and formal verification are pending.

## 1. A section inequality

Use $U_m=\operatorname{Sym}^m\mathbb C^2$ and let $\mu_m$ denote the multiplicity of $U_m$. Take $i\ge3$ odd. On $Z\times\mathbb P(U_i)$ with $Z$ an integral projective variety with $\mathrm{SL}_2$ action, let $\mathcal F$ be any equivariant coherent torsion-free sheaf. Twists below are by the second factor. Write
$$
  A=H^0(\mathcal F(h)),\qquad B=H^0(\mathcal F(h-1)),\qquad C=H^0(\mathcal F(h-2)).
$$
Assume that multiplication $B\otimes U_i\to A$ is onto. We identify binary representations with their duals using the invariant pairing.

**Theorem 1.** Put $R=2i+2$. Then
$$
                \mu_R(A)\ \le\ \sum_{u=2,6,\ldots,4i+2}\mu_u(A).              \tag{1}
$$

The key point is that first transvectants add copies on the right of (1). Their overlaps with ordinary products can all be charged to independent relations on the left and a single additional term on the right.

### Products and first transvectants

Write $a(u),b(u),c(u)$ for the respective multiplicities. An order-$s$ covariant in $B$ means an invariant in $B\otimes U_s$, viewed as a binary form with section coefficients. Denote the universal order-$i$ form by $L$. Its coefficients are the linear coordinates on the second factor. Multiplication of covariants by $L$ is injective, as one sees over the function field by torsion-freeness. In particular
$$
                                   a(s+i)\ge b(s).
$$
There is a second map to order $s+i$ from order $s+2$ in $B$. In auxiliary binary variables $x,y$ it sends $f$ to
$$
                       (f,L)_1=f_xL_y-f_yL_x .
$$
Suppose its output is divisible by $L$ over the function field. Over an algebraic closure, $L$ has $i$ simple projective roots since its coefficients are generic. At each root the gradient of $L$ is nonzero and kills the radial vector. The determinant equation forces the gradient of each component of $f$ to kill the radial vector there too. Euler's identity, with $s+2>0$, gives vanishing of $f$ at every root. Thus $L$ divides $f$.

This divisibility holds globally. If $s+2<i$ the form is zero. Otherwise multiplication by $L$ gives a subbundle
$$
       U_{s+2-i}\otimes\mathcal O(-1)\longrightarrow U_{s+2}\otimes\mathcal O,
$$
since it has full column rank at every point. Tensoring this locally split inclusion and its locally free quotient by $\mathcal F(h-1)$ leaves the quotient torsion-free. Generic membership implies membership everywhere, and uniqueness makes the quotient covariant invariant. Conversely $(Lg,L)_1=L(g,L)_1$, with $(g,L)_1$ an order-$s$ covariant in $B$. Taking the second map modulo the first therefore gives
$$
                    a(s+i)\ge b(s)+b(s+2)-c(s+2-i),                         \tag{2}
$$
using zero at negative indices. Also
$$
                                      b(i)\ge c(2)                            \tag{3}
$$
by the first transvectant from order two in $C$, which is injective since $2<i$.

### Independent relations

The multiplicity of $U_R$ in $B\otimes U_i$ is $\sum_{s=i+2,i+4,\ldots,3i+2} b(s)$. We claim that
$$
            a(R)\le\sum_{s=i+2,i+4,\ldots,3i+2}b(s)
                             -\sum_{r=6,10,\ldots,2i} c(r).                  \tag{4}
$$
Use the equivariant map
$$
 C\otimes\bigwedge^2 U_i\longrightarrow B\otimes U_i,\qquad
       g\otimes(y\wedge x)\longmapsto (gy)\otimes x-(gx)\otimes y .
$$
Its image consists of relations by commutativity of section multiplication.

For each indicated $r$ we need one copy of $U_R$ in $U_r\otimes\bigwedge^2 U_i$ whose projection after multiplying the first two binary factors to order $r+i$ is nonzero. Write $z,y,x$ for the binary letters of orders $r,i,i$ and use brackets for determinants. Put $j=(r-2)/2$, so $2\le j\le i-1$. Antisymmetrize in $y,x$ the highest vector
$$
                       [y,x][z,x]^{j-1}z_1^{r-j+1}y_1^{i-1}x_1^{i-j}.
$$
It has weight $r+2i-2j=R$. On setting $y=z$ the swapped term vanishes and the other survives, which proves the projection claim.

Now take each copy of $U_r$ in $C$. After passing to $B\otimes U_i$ the largest possible order in $B$ is $r+i$. At that order the displayed projection is followed by the highest product map on multiplicity spaces from $C$ to $B$. This map is injective by the same multiplication by $L$ as above. Hence the resulting relations are independent at fixed $r$. They are independent together by projecting at the largest $r+i$ present in any dependence, proving (4).

### Summation

Use (2) at $s=i,i+4,\ldots,3i-2$ and the ordinary product at $s=3i+2$. The resulting orders $s+i$ are distinct and all occur on the right of (1). The sum of the lower bounds is
$$
       b(i)+\sum_{s=i+2,i+4,\ldots,3i+2} b(s)
                         -\sum_{r=2,6,\ldots,2i} c(r).
$$
By (3) and (4) this is at least $a(R)$. This proves Theorem 1. $\square$

## 2. Application to threes and twos

Use the [reduction to the scalar](../last-layer/Proof.md#6-earlier-sections) for
$\lambda=(A,B,3^\ell,2^w)\vdash ab$, $A\ge B\ge3$, $\ell\ge1$, $w\ge3$. Put $M=\ell+w+2$, $t=w-2$, $X=a-M$, $Y=b-M$, $D=X+Y$. In the remaining comparison $Y=X+1$ and $1\le i<\min(X,t)$. Write $W_i$ for the section space in [the first-site formula](../first-site/Proof.md#5-the-first-t-terms). Its exterior multiplier is
$$
          T_i=E_{X+i}^D-E_{X-i}^D,\qquad E_j^D=\operatorname{Sym}^{D-j}U_j .
$$
If $X=i+1$ with $i\ge3$ odd, symmetry of Gaussians gives
$$
                 T_i=E_2^{2i+3}-U_{2i+2}
                        =\sum_{u=2,6,\ldots,4i+2}U_u-U_{2i+2}.
$$
The last equality follows by weight subtraction in $\operatorname{Sym}^{2i+1}U_2$.

Apply Theorem 1 with $Z=\mathbb P(U_{M-i})$ and the torsion-free sheaf from the section construction with its first twist fixed. Indeed the free generators span the sections, with $t-i\ge1$ linear factors left on the second projective space. Removing one of them gives sections at twist one less, which proves surjectivity of the required multiplication. The theorem gives $\mu_0(W_i T_i)\ge0$ by self-duality. All other multiplicities were already nonnegative. This settles this entire index in the reduction, including $t=i+1$ where there is only one linear factor left.

### Four further pairs

At $i>1$ the only other pairs $(X,i)$ in [list (11)](../last-layer/Proof.md#6-earlier-sections) are
$$
                              (5,3),(6,3),(7,3),(7,5).
$$
Continue to write $a(u),b(u),c(u)$ at the last three twists giving $A=W_i$. For $(7,3)$ we have by [direct weight subtraction](higher.py)
$$
                   T_i\succeq -2U_0+4U_2-U_4+5U_6+U_8+7U_{10}.
$$
Here $\succeq$ compares irreducible multiplicities. By the quotient of $B\otimes U_3$,
$$
             a(0)\le b(3),\qquad a(4)\le b(1)+b(3)+b(5)+b(7).
$$
The highest products give $a(6)\ge b(3),\ a(8)\ge b(5),\ a(10)\ge b(7)$, and the first transvectant gives $a(2)\ge b(1)$ since $1<3$. These cover both losses.

For the other three pairs [the same computation](higher.py) gives
$$
                   T_i\succeq -U_2+U_{2i-2}+U_{2i+2}+U_{4i}.
$$
We have $a(2)\le b(i-2)+b(i)+b(i+2)$, and
$$
             a(2i-2)\ge b(i-2)+b(i)-c(0),\qquad a(2i+2)\ge b(i+2)
$$
by (2) and the highest product. If $t-i\ge3$, the space $C$ is still spanned by sections with a linear factor to spare. Indeed the same resolution calculation applies after lowering the twist by two. If $d(u)$ denotes the multiplicities at twist three less, then $c(0)\le d(i)$ by surjectivity, and $a(4i)\ge d(i)$ by three highest products. This proves the scalar comparison in that range.

In the remaining cases of the earlier reduction $t\ge X$, so only $t=X=i+2$ at $i=3,5$ remains here. The [short calculation](higher.py) applies [the pairing test and formula (12)](../last-layer/Proof.md#6-earlier-sections) with $H=4$. Indeed $U_e T_i$ has losses only at $e=0,2$. The calculation checks both initial second differences at all even $8\le n=M-i<160$ by exact products and at $n\ge160$ by polynomial bounds. They are nonnegative. Thus all terms at $i>1$ in the earlier reduction are settled.

## 3. Differentiating at the linear factor

Here we prove a comparison for multiplicities on a projective line. Its application at $i=1$ is in Section 4.

### Setup

Let $n\ge2$, let $H$ be a binary form of degree $n$, and let $L$ vary over the projective line of linear forms. Take finite-dimensional binary representations $P_q$ and maps
$$
           d_q(F):P_q\to P_{q-1}\qquad(q\ge1)
$$
equivariantly linear in a form $F$ of degree $n+1$. Suppose $d_1(F)d_2(F)=0$ identically. Fix $p\ge2$ and put
$$
         E_q=P_q\otimes\operatorname{Sym}^{p-q} U_n^*,\qquad E=E_0 .
$$
These are vector-valued polynomials in $H$. Suppose a bundle $\mathcal B$ on the line has an equivariant resolution
$$
     \cdots\to E_2\mathcal O(-2)\xrightarrow{d_2(LH)}
           E_1\mathcal O(-1)\xrightarrow{d_1(LH)} E\mathcal O
                   \to\mathcal B\to0 .                                       \tag{5}
$$
Suppose also that $\mathcal B$ has splitting degrees in $[0,2]$. Write
$$
             \mathcal B\simeq\bigoplus_{j=0}^2 L_j\otimes\mathcal O(j),
             \qquad W=H^0(\mathcal B)=\sum_{j=0}^2 L_j U_j.                   \tag{6}
$$
One may use an equivariant splitting. Indeed the filtration by maximal degree is equivariant, and each successive splitting exists by the usual splitting on the line. A section of the quotient map of bundles can be chosen equivariantly by taking invariants in the finite-dimensional space of maps, using reductivity.

**Lemma 2.** If $R\ge108$ and $R+4\le n\le6(R+3)$, then for each $j=0,1,2$
$$
               \mu_0(L_j)\ \le\ \sum_{14\le k\le2R-14}\mu_k(W).              \tag{7}
$$

We first construct maps for the full range of orders. The restriction to the orders in (7) requires a separate injectivity argument.

### Relations among the constant generators

Use a basis $x,y$ for the linear forms. The natural map $E\to W$ is onto with kernel
$$
                           d_1(xH)d_2(yH)E_2 .                               \tag{8}
$$
In fact the kernel bundle of $E\mathcal O\to\mathcal B$ is a quotient of $E_1\mathcal O(-1)$, so its first cohomology vanishes. Its sections are a quotient of $H^1(E_2\mathcal O(-2))$ by the same argument one step further and acyclicity of $\mathcal O(-1)$. In coordinates $L=\alpha x+\beta y$, applying $d_2(LH)$ to $u/(\alpha\beta)$ gives
$d_2(xH)u/\beta+d_2(yH)u/\alpha$. Splitting on the two opens and applying $d_1(LH)$ gives (8), up to sign.

Fix $\lambda\in (L_j^*)^{\mathrm{SL}_2}$. Composing the quotient in (5) with the projection in (6) and $\lambda$ gives a homogeneous $E^*$-valued polynomial $v(L)$ of degree $j$. It determines $\lambda$, and
$$
                              v(L)d_1(LH)=0 .
$$
Consequently
$$
        v(L)d_1(xH)=-\beta u(L),\qquad v(L)d_1(yH)=\alpha u(L)                 \tag{9}
$$
as maps on $E_1$, for a polynomial $u$ of degree $j-1$, zero when $j=0$. This follows from coprimality of the coordinates.

For any $A\in\operatorname{End}(U_n)$ let $\partial_A$ denote the derivative on $E$ in the direction $AH$ at $H$. In particular it acts only on the polynomial factor. Polarization of $d_1(F)d_2(F)=0$ gives $d_1(F)d_2(G)=-d_1(G)d_2(F)$ for arbitrary forms $F,G$. Thus on a relation (8),
$$
 \begin{split}
 v(L)\partial_A\big(d_1(xH)d_2(yH)c\big)
   &=v(L)\big(-d_1(yH)d_2(xAH)+d_1(xH)d_2(yAH)\big)c\\
   &=-u(L)d_2(L\cdot AH)c .                                                   \tag{10}
 \end{split}
$$
The term from differentiating $c$ vanishes by (8). The argument $L\cdot AH$ in (10) means ordinary multiplication of the forms.

### Cancelling the derivative of a relation

For $T\in\operatorname{Hom}(U_n,U_{n-j})$, form the tensor
$$
        (x\otimes y-y\otimes x)^j(1\otimes T)
             \ \in\ U_j\otimes\operatorname{End}(U_n).                        \tag{11}
$$
The second letters act by multiplication after $T$. Expand this as $\sum_\nu L_\nu^j\otimes A_\nu$, possible since powers span. Evaluate it by the linear extension of
$$
                      L^j\otimes A\ \longmapsto\ v(L)\partial_A .
$$
The result is independent of expansion. It vanishes on (8). For $j=0$ this follows directly from (10). For $j\ge1$, (10) factorizes through the operation that takes one letter from the first factor of (11) by polarization and multiplies it into the second factor. That operation kills (11), by antisymmetry of each bracket. Explicitly $\sum_\nu L_\nu^{j-1}\otimes (L_\nu\cdot A_\nu)=0$.

We obtain an equivariant map
$$
                 \Phi_\lambda:\operatorname{Hom}(U_n,U_{n-j})\to W^*           \tag{12}
$$
linear in $\lambda$, since the bracket and all the maps used are invariant or equivariant.

### A fact about the Clebsch–Gordan basis

In a weight space of $U_a\otimes U_b$, use the standard product weight basis. If a vector has at most $r$ nonzero coordinates there and its projections vanish on $2r$ consecutive summands **present in that weight space** in the Clebsch–Gordan decomposition, the vector is zero.

To see this, use the diagonal Cartan operator on the first factor alone. In the product basis it is diagonal with distinct eigenvalues on the given weight space. In the Clebsch–Gordan basis it is tridiagonal with all neighboring entries nonzero. Indeed the three first-factor Lie operators transform as $U_2$, so they couple only orders $k$ and $k,k\pm2$. Between $k$ and $k+2$ the coupling cannot vanish identically. Otherwise the sum of the summands through $k$ would be invariant under both Lie algebras separately, since it is invariant under the diagonal action. This contradicts irreducibility for the product group. The nonzero coupling $U_2\otimes U_k\to U_{k+2}$ is proportional to ordinary multiplication. Its Cartan component multiplies by a nonzero multiple of $xy$, nonzero on every input weight. The reverse entries are nonzero by self-adjointness for a compact-form invariant product.

Now if the vector were nonzero, a polynomial of degree at most $r-1$ in this operator could isolate one nonzero product coordinate. By tridiagonality at least two consecutive vanishing projections would persist. A nonzero eigenvector cannot have this property, by the three-term equations and the nonzero neighboring entries. This proves the fact.

### Injectivity on the indicated orders

Suppose the restriction of (12) to every order $14\le k\le2R-14$ is zero. Write $v(L)$ in coordinates as a sum of the $j+1$ monomials in $\alpha,\beta$ times coefficient vectors. Pair the $P_0^*$ component with an arbitrary element of $P_0$. This leaves polynomials $v_b$ of degree $p$ on $U_n^*$ indexed by the power $0\le b\le j$ of $\beta$.

For $\xi\in U_n^*$, write $m_b:U_{n-j}\to U_n$ for multiplication by $x^b y^{j-b}$. Evaluating the transpose of the polynomial derivative in (11) at $\xi$ gives the tensor
$$
                 \sum_{b=0}^j(-1)^b\, m_b^*\xi\otimes\nabla v_b(\xi)
                        \quad\in\ U_{n-j}^*\otimes U_n .                     \tag{13}
$$
Indeed $v(L)$ pairs on $x^{j-b}y^b$ as $v_b/\binom jb$ after pairing with the chosen generator. This cancels the binomial in the bracket expansion. The transpose of $\partial_A$ acts on $v_b$ by differentiation along $A^*\xi$, giving the displayed formula. By hypothesis all the indicated projections of (13) vanish, using the dual pairing of the multiplicity-free tensor products.

We show that the linear map from $j+1$ arbitrary vectors in place of the gradients in (13) to those projections is injective for general $\xi$. It is enough to show this for one $\xi$, since maximal rank is open. Use dual coordinates indexed by the monomials $x^{n-a}y^a$. Choose $\xi$ with coefficient one at
$$
                  a=\left\lfloor\frac{(2l-1)n}{12}\right\rfloor,
                             \qquad 1\le l\le6,
$$
and zero elsewhere. Each $m_b^*\xi$ has six nonzero coordinates at indices $a-j+b$. All $6(j+1)$ indices are distinct and in range by $n\ge112$. In any fixed weight the tensor has at most $6(j+1)\le18$ product coordinates, as the second index is determined by the weight and the first index. At every weight of absolute value at most $R+7$, the supported Clebsch–Gordan orders between $14$ and $2R-14$ include at least 36 consecutive ones. Indeed the full list starts at the larger of $j$ and the absolute weight and ends at $2n-j$, in steps of two, and $R\ge108$. Hence (13) vanishes in all these weight spaces by the preceding fact.

For any second index $0\le d\le n$ we can choose one of the six $a$ with $|a-d|\le\lceil n/12\rceil$. The weight of the resulting product coordinate at $b$ is
$$
                -(n-j)+2(a-j+b)+n-2d=2(a-d)+2b-j,
$$
of absolute value at most $2\lceil n/12\rceil+2\le R+7$. That coordinate recovers the entry at $d$ of the vector for $b$ up to sign, with no other summand contributing. Thus every vector vanishes, proving the required injectivity.

Returning to the gradients, they vanish on a dense open set and hence identically. Since $p>0$, all $v_b$ vanish. As the generator used was arbitrary, $v(L)=0$ and $\lambda=0$. This proves injectivity from the invariant space into the equivariant maps from the indicated summands in (12). Each summand occurs once, so (7) follows. $\square$

## 4. The first exterior multiplier

**Theorem 3.** For all $1\le a\le b$ and $\lambda=(A,B,3^\ell,2^w)\vdash ab$ with $A\ge B\ge3$, $\ell,w\ge1$,
$$
                       [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].             \tag{14}
$$
In particular no condition on the gap, the number of rows or equality of the leading two parts is needed in this family.

Use [the one-two case](../end-twos/Proof.md#1-results), [the two-two case](../first-site/Proof.md#1-the-ordinary-comparison) and [the reduction to the scalar](../last-layer/Proof.md#6-earlier-sections). After Section 2 of this note we need only treat $W_1 T_1$ in that reduction. Thus
$$
   \ell\ge2\ \text{even},\quad t=w-2\ge5,\quad 2\le X\le t,\quad
   Y=X+1,\quad D=2X+1,\quad n=M-1=\ell+t+3 .
$$
Put $R=X(X+1)-2$. Here $T_1=E_X^D-E_{X-1}^D$ has top order $R+2$. The [line splitting in the first-site proof](../first-site/Proof.md#5-the-first-t-terms) gives
$$
                   W_1=\sum_{j=0}^2 L_j U_{t-1+j},                            \tag{15}
$$
where the $L_j$ use the indexing of (6). All weights of $W_1$ are even.

### Identifying the bundle

Explicitly, use [resolution (4) on two sites](../two-sites/Proof.md#the-modules-for-both-expressions) with $k=w,c=2$ there. Its shifts are $g+q$ with $g=M-t$, $0\le q\le w$. Write $P_q$ for its free coefficient spaces. Since successive shifts differ by one, the differential is linear in the degree-$M$ form. Pull back by $F=LH$ and twist by $(M+D,g)$. The pullback is exact by flatness. Push to the line of $L$. At position $q$ the first twist is $p-q$ with $p=D+t$, hence at least $D-2>0$. All the free terms are acyclic for pushforward, so the pushed complex has zero homology in negative degrees and presents the bundle in the line splitting. This is precisely (5). The splitting degrees are in $[0,2]$ by the [embedding used there](../first-site/Proof.md#5-the-first-t-terms). Restoring the twist $t-1$ gives (15).

### Comparable indices

Take $X\ge10$. For $e\ge4$ any loss in $U_e T_1$ requires $e=R$ and is a single scalar. We also have
$$
         \mu_u(U_e T_1)\ge3\quad
         (R-2\le e\le R+2,\quad 12\le u\le2R-12,\quad u\equiv e\bmod2).         \tag{16}
$$
At $10\le X\le21$ these assertions are [checked directly](lines.py), including possible extra losses in $T_1$ at zero and two. At $X\ge22$ use [the exterior classification](../exterior-drops/Proof.md#3-the-exterior-differences) for the first assertion. For the second, at orders $R+2,R,\ldots,R-10$ the multiplicities of $T_1$ are
$$
                              1,-1,1,0,1,0,2.
$$
Indeed the two normalized Gaussian series through index six are the partition series and its shift by one, by their product formula. Highest multiplicities introduce another factor $1-q$. These seven orders all belong to $[|e-u|,e+u]$ and all other multiplicities are nonnegative. Their sum is four, proving (16).

It now suffices to take $|t-R|\le1$. There is a unique $j_0\in\{0,1,2\}$ with $t-1+j_0=R$. Only the scalar needs testing, and the loss is at most $\mu_0(L_{j_0})$. Assume $n\le6(t+2)$. Then $R\ge108$ and $R+4\le n\le6(R+3)$. Apply (7). In its right side, a copy of $U_u$ in $L_j$ contributes at most $j+1\le3$ by (6), and only if $12\le u\le2R-12$. Its parity is that of $e=t-1+j$ by (15). Hence that same copy contributes at least three scalars to $W_1T_1$ by (16). This covers the loss in full.

### A larger first index

For $X\ge5$ put $H_*=R+2$. We prove the required sign whenever
$$
             n\ge6(t+2),\qquad n+D-2\ge110,\qquad n\ge3H_* .                 \tag{17}
$$
This covers the rest of the $X\ge10$ range just considered. We will show $B_h(W_1)\ge0$ for even $2\le h\le H_*$, where $B_h=\mu_h-\mu_{h-2}$. This suffices by [the pairing test](../last-layer/Proof.md#2-central-differences), since $[2]T_1\succeq0$ and every $U_e T_1$ is genuine for $e\ge H_*$.

Write $p=D+t$, $w=t+2$. In the [first-site formula (3)](../first-site/Proof.md#1-the-ordinary-comparison) we have
$$
 W_1=\sum_{j=0}^w(-1)^{w-j}[w+1-j][j-2]E_j^{n+1}G(n,D+j-2),                    \tag{18}
$$
using the signed bracket, including at $j=0,1$. Set $V(q)=nq(n+q+1)$. Use [the bounds for the Fourier integral (7)](../last-layer/Proof.md#3-both-gaussian-indices-large), in units of
$$
                        \frac8\pi\, t\binom{n+1}w
                               \frac{\binom{n+p}p}{V(p)^{3/2}} .
$$
For the leading term $j=w$, the second Gaussian $E_w^{n+1}$ has variance parameter $V_0=w(n+1-w)(n+2)\le V(p)$. After expanding the bracket $[t]$ we need only shifts of absolute value $h'\le H_*+t-1\le n/2$, giving $(h')^2/V(p)\le1/(4p)\le1/64$. The proof of (8) there, retaining $V_0/V(p)$ and the shift ratio, gives a lower bound
$$
                       \frac{5.5-29.4/64}{2^{3/2}}-0.34>1.43 .
$$
Indeed the principal interval estimates use $S=V(p)+V_0\ge V(p)$ and the upper parameter of the second Gaussian is at most $n+p$. The earlier restriction $V_0/V(p)\le1/2$ is unnecessary for this bound.

At $j=w-l$ with $l\ge1$ the bracket dimensions in absolute value give at most $(l+1)t$. Each downward step in the binomial $\binom{n+1}j$ costs at most $w/(n+2-w)\le1/5$ as a ratio. For $D-1\le q\le p$, the downward ratio of the normalized Gaussian dimensions is
$$
          \frac q{n+q}
            \left(\frac q{q-1}\frac{n+q+1}{n+q}\right)^{3/2}
            \le\frac13\left(\frac{10}9\frac{111}{110}\right)^{3/2}
            <\frac25 .
$$
Here $q\le3t+1$ since $X\le t$, and $q\ge10$. Each Gaussian used satisfies the two index bounds of the integral estimate by (17) and $D-2\ge9$. The combined absolute contribution of all other terms is therefore at most
$$
                6.9\sum_{l\ge1}(l+1)(2/25)^l<1.26 .
$$
This gives the desired nonnegative second differences.

### Short exterior dimensions

At $2\le X\le9$ retain only those $t\ge\max(5,X)$ with some $e\in[t-1,t+1]$ giving a loss in $U_e T_1$. This is a finite set of widths by the bound $e<R+2$. Use the [calculation](lines.py) of the second differences at even $2\le h\le R+2$.

* At $X\le4$ apply [the partial fractions for (12)](../last-layer/Proof.md#6-earlier-sections) at each fixed $D,t$ with $n\ge160$, and direct products at $n<160$.
* At $5\le X\le9$ use direct products below the cutoff in (17). In increasing $j$ in (18) the two successive Gaussian ratios are $[n+2-j]/[j]$ and $[n+D+j-2]/[D+j-2]$. Use the symmetric coefficient recurrence and the two-bracket formula of [the finite Gaussian calculation](../last-layer/Proof.md#5-the-remaining-ranges). Check each product dimension and use $n=t+5,t+7,\ldots$ in each range.

All [these tests](lines.txt) give nonnegative second differences. The pairing test again finishes the comparison. This completes the proposed proof of Theorem 3. $\square$

Together with [the threes and ones comparison](../hook-coefficients/Proof.md), [the mixed case](../hook-generators/Proof.md) and [the two-column tails](../hook-reflection/Proof.md), this leaves only the pure threes $\lambda=(A,B,3^\ell)$ among tails with $\lambda_3\le3$, subject to any further cases already covered there. The unrestricted ordinary conjecture remains open in this work.
