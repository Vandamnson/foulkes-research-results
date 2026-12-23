# A power bound on the number of short rows in the ordinary Foulkes comparison

Research draft of 23 December 2026. We work in characteristic zero. The argument and the earlier project inputs used here await independent mathematical review.

## 1. A comparison and a multiplicity ratio

For $1\le a<b$ and $\lambda\vdash ab$ write
$$
       S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
It suffices to consider partitions of length at most $a$ by Pieri. Append zeros to length $a$. For $2\le s\le a$ put
$$
 \begin{gathered}
   q=b-a,\qquad d=s+q,\qquad c=b+s=a+d,\qquad
   w=\sum_{i=1}^{a-s}|\lambda_i-c|,\\
   g_j=\binom{2j-1}{j},\qquad r=g_d,\qquad
                          A=r\log(1+b/r).
 \end{gathered}
$$
The last $s$ rows may all be empty. The deviation $w$ concerns only the preceding rows. All logarithms are natural.

**Theorem 1.** Suppose that $c$ is even and
$$
            d\ge32,\qquad b\ge 2^{18}d^8,\qquad
                              w\le\frac{b}{512d^5}.                  \tag{1}
$$
Then
$$
                     \boxed{\qquad T\ge\exp(A/4)S .\qquad}          \tag{2}
$$
For $r\ge b$ this gives $T\ge 2^{b/4}S$.

**Corollary 2.** Uniformly over the gap $q$, if $c$ is even then
$$
             b\ge\exp(3000),\qquad s\le b^{1/8}/8,\qquad
                            w\le b^{3/8}
              \quad\Longrightarrow\quad S\le T .                  \tag{3}
$$
The onset in (3) is explicit and extremely large. The direct bound (1) does not require it.

The [preceding argument with normal derivatives](../hessian-slice/Jets.md#1-statement) covered growing $s$ with a size condition $b\ge (200d^3)^2 g_s$. It gave a larger allowance for $w$ at many parameters. The exponential dependence on $s$ in that condition came from assigning different normal monomials to all original ground coefficients. We use the derivatives here to construct a basis at a generic point. One basis works simultaneously for a whole multiplicity space. This lets us retain a large part of a symmetric power before taking invariants. Section 7 gives examples with $S>0$ and $s$ of order $b^{1/8}$. The unrestricted ordinary conjecture remains open.

## 2. Polynomial covariants of bounded degree

This section is independent of the Foulkes parameters. Let $d\ge5$, $H=\mathbb C^d$, $V=S^d H$ and $R_t=S^t V$, viewed as polynomials on $V^*$. Write $R=\bigoplus_t R_t$. For a vector space of polynomials with values in $U$, evaluation at a point means evaluating just the polynomial factor. A statement at a generic point holds on a nonempty Zariski open subset.

**Lemma 3.** Let $U$ be a nonzero polynomial representation of $\mathrm{GL}(H)$ of degree $d\rho$ for an integer $\rho\ge0$, with every weight entry at most the integer $D$. If
$$
                         t\ge 2d^2(D+6d),
$$
then at a generic $G\in V^*$ the map
$$
                   (R_t\otimes U)^{SL(H)}\longrightarrow U,
                                 \qquad P\longmapsto P(G)            \tag{4}
$$
is onto. The determinant character before evaluation is $\det^{t+\rho}$. Both parities of $t+\rho$ are allowed.

This gives an explicit degree estimate in the equal dimension and degree setting of [the earlier evaluation lemma](../paired-columns/Comparison.md#11-a-uniform-first-row-theorem). The weight bound rather than the dimension of $U$ governs the estimate.

**Proof.** Let $F\in V^*$ extract the coefficient of $x_1\cdots x_d$ and let $Y_\alpha(G')=G'(x^\alpha)$ for degree-$d$ exponents with at least two zero entries. These are the normal coordinates to the product orbit at $F$. We use [the Hessian equations](../hessian-slice/Jets.md#3-normal-coordinates-from-the-hessian) $Q_\alpha\in R_{2d-2}$. They vanish on every product of linear forms and satisfy
$$
                    Q_\alpha(F+zG')=zY_\alpha(G')+O(z^2) .
$$
Here and below the $O(z^2)$ notation is a statement of polynomial divisibility. Recall that these equations are minors comparing the Hessian determinant of a form with its $(d-2)$nd power. At the product of the coordinates their linearization, up to normalization, has factor $2-\sum_i\alpha_i(\alpha_i-1)$, nonzero for the indicated exponents.

### 2.1. Choosing a monomial for each weight

Fix a weight basis of $U$. For $v$ of weight $\eta$ we construct a normal monomial $M_\eta$ of degree $\ell=D+6d-\rho$ such that $M_\eta v$ has constant weight $(\Lambda^d)$ for $\Lambda=D+6d$. Use cyclic subscripts on the $d$ letters. Include one copy of each
$$
                   B_i=Y_{(d-1)\epsilon_i+\epsilon_{i+1}}
$$
and a second copy of $B_1$. Put $t_i=1+\mathbf1_{i=1}$. This part will be the same for every weight.

Choose residues $u_i$ modulo $d$ by
$$
                      u_i-u_{i-1}\equiv \eta_i-\Lambda\pmod d,
                   \qquad u_d=0 .
$$
They exist since $|\eta|=d\rho$. For each $i$ represent $u_i-t_i$ modulo $d$ as a sum of at most two numbers in $[2,d-2]$, with sum at most $d+1$. Use the empty sum for zero. The two exceptional residues $1,d-1$ use $3+(d-2)$ and $2+(d-3)$ respectively. For each summand $k$ include a factor
$$
                           Y_{(d-k)\epsilon_i+k\epsilon_{i+1}} .
$$
These are distinct in kind from the $B_i$ and their permutations. Denote the number of summands at $i$ by $m_i$ and put $v_i=t_i+\sum k$ at that index. The added weight at coordinate $i$ so far is
$$
                      a_i=d(t_i+m_i)-v_i+v_{i-1}.
$$
It is nonnegative, at most $4d+d+3\le6d$, and congruent to $\Lambda-\eta_i$ modulo $d$. Complete $M_\eta$ by including $(\Lambda-\eta_i-a_i)/d$ copies of $Y_{d\epsilon_i}$. These are nonnegative integers. All chosen symbols have at least two zero entries. Their total degree as a monomial in the symbols is $\Lambda-\rho=\ell$, by the weight sum.

### 2.2. A signed leading term

For each basis vector $v$ define the degree-$\ell$ tensor
$$
        f_v=\sum_{\pi\in\mathfrak S_d}
                   (\operatorname{sgn}\pi)^{t+\rho}\pi(M_\eta v).
                                                                    \tag{5}
$$
It is fixed by determinant-one diagonal matrices and transforms by $(\operatorname{sgn}\pi)^{t+\rho}$ under permutations. We claim it is the order-$\ell$ coefficient at $F$ of a member of the left side of (4), with every lower coefficient zero.

Here are details of the sign and the degree in [the compact projection argument](../hessian-slice/Jets.md#4-realizing-prescribed-leading-derivatives). Replace the symbols in (5) by their equations $Q_\alpha$ to get $P\in R_{t_0}\otimes U$, $t_0=(2d-2)\ell$. At every transform of the ground $F$ this polynomial vanishes to order at least $\ell$. Put $n=t-t_0$. Then
$$
              d(t_0+\rho)\le t+\rho,\qquad n\ge d(d-1) ,
$$
since $0\le\rho\le D$ and $t\ge2d^2\Lambda$. Consequently there is one multiplier $Q\in R_n$ such that for all coefficient functions $u$ of the degree-$d(t_0+\rho)$ action
$$
           \int_{SU(d)}Q(F\cdot g)u(g)\,dg
              =\int_{\mathcal L}\chi(l)^n u(l)\,dl .                 \tag{6}
$$
Here $(F\cdot g)(p)=F(gp)$, $\mathcal L$ consists of monomial matrices in $SU(d)$ and $\chi$ is the permutation sign. Both measures are Haar probabilities. The proof of the compact projection formula linked above twists the dual by $\det^{t+\rho}$, uses the first degree inequality to keep it polynomial, then applies [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) in degree $n$ to represent the conjugate of the character average. Formula (6) itself has no parity condition.

Average $QP$ over $SU(d)$ to obtain $C_v$. The coefficient of order $\ell$ at $F+zG'$ uses only the value of the multiplier at $F\cdot g$, since every lower derivative of $gP$ vanishes at $F$. For $l\in\mathcal L$ write $l=\zeta k$ where $\zeta^d=\chi(l)$ and $k$ is a permutation times a determinant-one diagonal matrix. Then $k$ fixes $F$. The order-$\ell$ coefficient of $lP$ is $\chi(l)^{t_0+\rho}\chi(l)^{t+\rho} f_v$ by (5). Including the character in (6) gives exponent $n+t_0+\rho+t+\rho=2(t+\rho)$. Thus $C_v(F+zG')=z^\ell f_v(G')+O(z^{\ell+1})$.

### 2.3. Simultaneous independence

Take a ground direction $G'$ whose coordinates indexed by $(d-1)\epsilon_i+\epsilon_j$ are zero except on the directed cycle $j=i+1$. On that cycle give $B_1$ value $d$ and the other $B_i$ value one. Give all other normal coordinates value one. This is possible since the monomial coordinates are independent.

Only permutations preserving the directed cycle survive in (5), precisely the cyclic rotations. For the identity the monomial value is $d^2$. For every other rotation it is $d$. These values are independent of the basis vector. Thus the evaluated vectors $f_v(G')$ are obtained from the original basis by one operator
$$
              d^2 I+d\sum_{\substack{\pi\ \text{rotation}\\\pi\ne1}}
                                (\operatorname{sgn}\pi)^{t+\rho}\pi .
$$
The second summand has operator norm at most $d(d-1)$ in a permutation-invariant Hermitian metric. The operator is invertible. The determinant of the columns $C_v(F+zG')$ consequently has nonzero term of degree $\ell\dim U$ in $z$. This proves the generic assertion, including simultaneous independence. $\square$

## 3. Completing a representation inside a polynomial module

Let $\mathcal M$ be a graded $\mathrm{GL}(H)$-equivariant $R$-module that is torsion-free over $R$. This means no nonzero element of $\mathcal M$ is killed by a nonzero ground polynomial. Take a finite-dimensional stable space $M$ in one grade, polynomial of combined core degree $dm$ for a nonnegative integer $m$. Define the spread of an irreducible label to be $\gamma_1-\gamma_d$, using zeros to length $d$.

**Lemma 4.** Suppose all types in $M$ have spread at most the nonnegative integer $D$. For $t\ge2d^2(D+6d)$ the image of multiplication satisfies
$$
        \dim (R_t M)^{SL(H)}
                \ \ge\ \frac{\dim M}{(dm+1)^{d^2}}.                 \tag{7}
$$

**Proof.** Fix an occurring type $W=\mathbf S_\gamma H$. The polynomial representation $U=W\otimes\det^{-\gamma_d}$ has degree $d(m-\gamma_d)$ and all weight entries at most $\gamma_1-\gamma_d$, by the highest weight bound. Its restriction to $SL(H)$ is $W$. By Lemma 3 there are $\dim W$ invariant tensors $C_j\in R_t\otimes W$ whose values form a basis over the fraction field of $R$.

For each equivariant linear map $A:W\to M$, form the elements
$$
                 \sum_i p_{ij} A(w_i),\qquad
                  C_j=\sum_i p_{ij}\otimes w_i
$$
using a basis $(w_i)$ of $W$. These are invariant by equivariance of multiplication. If all elements vanish, invert the matrix $(p_{ij})$ over the fraction field to see that every $A(w_i)$ becomes zero there. Torsion-freeness gives $A=0$. Thus for the multiplicity $m_\gamma$ of $W$ we have $m_\gamma\le(\dim W)\dim (R_t M)^{SL(H)}$. In particular the multiplicity copies need no separate choices of a generic point. The tensors used for this argument have values in $W$ itself.

Multiply by $\dim W$ and sum over $\gamma$. Matrix Cauchy gives
$$
   \sum_{\gamma\vdash dm,\ \ell(\gamma)\le d}(\dim\mathbf S_\gamma H)^2
     =\binom{dm+d^2-1}{d^2-1}\le (dm+1)^{d^2}.
$$
This proves (7). $\square$

## 4. How much of a symmetric power has small spread?

Let $D_r(N)=\dim R_N=\binom{N+r-1}{N}$, where $r=\dim S^d H=g_d$. We measure the size of an isotypic component by its full vector-space dimension.

**Lemma 5.** At least half the dimension of $R_N$ lies in components of spread at most
$$
                           3d\sqrt{N(1+N/r)} .                     \tag{8}
$$

**Proof.** On a polynomial representation let $\mathcal C$ denote the traceless quadratic Casimir, using the trace metric on matrices. It is the sum of squares of the actions of an orthonormal Hermitian basis of traceless matrices. Equivalently it is
$$
                     \sum_{i,j} E_{ij}E_{ji}
                        -\frac1d\left(\sum_i E_{ii}\right)^2 .
$$
On a type of size $dN$ its eigenvalue, by commuting the matrix units on a highest vector, is
$$
       \sum_i(\gamma_i-N)^2+\sum_{i<j}(\gamma_i-\gamma_j)
                          \ge \tfrac12(\gamma_1-\gamma_d)^2 .
$$
On $V=S^dH$ the eigenvalue is $2d(d-1)$.

For one traceless Hermitian generator let the eigenvalues on $V$ be $z_1,\ldots,z_r$. Their sum is zero, since the trace on the representation vanishes on commutators. The average squared eigenvalue on $R_N$ is the expectation of $(\sum_i n_i z_i)^2$ over a uniform weak composition of $N$ into $r$ parts. The generating series $\prod_i(1-x_i u)^{-1}$, differentiated at $x_i=1$, gives
$$
  \mathbb E n_i=N/r,\qquad
  \mathbb E n_i(n_i-1)=2\mathbb E n_i n_j
                  =\frac{2N(N-1)}{r(r+1)}\quad(i\ne j).
$$
The average is therefore $N(N+r)/(r+1)$ times $\sum_i z_i^2/r$. Summing over generators gives the exact trace
$$
                  \frac{\operatorname{tr}_{R_N}\mathcal C}{D_r(N)}
                       = 2d(d-1)\frac{N(N+r)}{r+1}.                 \tag{9}
$$
At least half the dimension has eigenvalue at most twice this mean. The spread bound follows, also for $N=0$. $\square$

## 5. Applying the construction to ordinary multiplicities

We use the [mixed model and normalization](../hessian-slice/Jets.md#2-a-slice-for-either-multiplicity). To specify the input, let $\delta$ be the last $s$ rows and let $\sigma,\theta$ be the positive deficits and excesses from $c$ above them, each in decreasing order. Then $|\sigma|+|\theta|=w$ and
$$
                     |\delta|+|\theta|-|\sigma|=sd .
$$
We suppose $|\delta|\le sd+w<c$, as holds under (1).

For core dimension $j=s,d$ respectively, the source and target use the polynomial algebra of modes
$$
   [f(x)Z^\alpha X^\beta],\qquad
       \deg f=j+|\beta|-|\alpha|\ge0,
$$
linear in the bracket contents. The variables $x$ span $H_j=\mathbb C^j$. The other alphabets have dimensions $\ell(\sigma)$ and $\ell(\theta)$. Each bracket has site degree one. Ground brackets have no $Z,X$ letters. Tensor with the auxiliary space $\mathbf S_\delta H_j$, and take the joint kernel of the derivations given inside brackets by
$$
                   x_i\partial_{Z_k},\qquad
              \partial_{x_i}\partial_{X_l},\qquad
              \partial_{Z_k}\partial_{X_l}.                         \tag{10}
$$
They are zero on the auxiliary space. Also select highest types $\sigma,\theta$ in the two other alphabets. In site degree $a,b$ respectively the multiplicities $S,T$ count the $\det^c$ components for the combined core action. The determinant twist comes from taking the complement at $c$. This gives symmetric sites because $c$ is even.

Write $x_*=\prod_{i=1}^j x_i$. The slice is defined by setting these selected coordinates to zero.
$$
                [(x_*/x_i)Z_k],\qquad [x_*x_i X_l],\qquad
                                  [x_*Z_k X_l].                      \tag{11}
$$
Let $U_j$ be the span of all unselected nonground modes, and write
$$
          \mathcal V_j=\bigoplus_{k=0}^w
                       [S^k U_j\otimes\mathbf S_\delta H_j]_{\sigma,\theta},
                 \qquad C=\dim \mathcal V_s .
$$
The subscript indicates joint highest vectors in $Z,X$.

Here are the two consequences of normalization. Over a variable ground $G$, restriction at (11) is injective on the joint kernel. To recall the argument, the translation matrices of the first two blocks are $(G(x_l x_*/x_i))_{il}$ and $(G(\partial_{x_l}(x_*x_i)))_{il}$. At the coefficient extractor $F$ of $x_*$ these are $I,2I$. The third block is then translated with scalar $G(x_*)$. The only commutator between the first two families lies in the central third family. Thus normalization is unique on the open set where the product of determinants and scalar is nonzero, and is constant along each orbit. Expanding in the ground monomials on the source gives
$$
                        S\le C D_{g_s}(a),                          \tag{12}
$$
since for each $k$ the ground degree is $a-k$.

Conversely, every element of $\mathcal V_d$ lifts to the joint kernel in site degree
$$
                               B=(2d+2)w .                          \tag{13}
$$
Indeed pull back by normalization and multiply the part with $k$ nonground brackets by $\Delta^w[x_*]^{w-k}$, where $\Delta$ is the determinant product times the scalar normalized to equal one at $F$. The first two parameters have denominators dividing their determinants, and the last uses at most one of each in its numerator before clearing. Hence the denominator of each divides $\Delta$, of degree $2d+1$. The number of parameters in a term is at most the number of $Z,X$ letters. This gives (13) and recovers the original element at $F$ on (11). The operation preserves tail types by equivariance in the two alphabets.

Insert $\mathcal V_s$ into $\mathcal V_d$ by multiplying each core monomial inside a bracket by $x_{s+1}\cdots x_d$ and including the auxiliary Schur module on the first $s$ letters. Unselected modes remain unselected since the added exponents are one. Lift a basis by (13). These $C$ lifts are independent over the ground fraction field. In fact their coefficient matrix in the nonground monomials and auxiliary basis already has rank $C$ on setting (11) to zero and evaluating at $F$, so some minor remains nonzero over that field.

Let $E$ be the span of all core transforms of these lifts. The joint kernel with the tail highest conditions is a graded torsion-free $R$-module, as it is contained in a free module over the ground polynomial ring and ground multiplication preserves (10). It is core-stable as a system of equations. $E$ has combined core degree $d(B+s)$ by the size identity above.

Choose integers $t,N\ge0$ with $B+t+N=b$. Let $L_N$ be the sum of the isotypic components of $R_N$ satisfying (8). In site degree $b-t$ put $M=L_N E$, the image of multiplication. This space is core-stable and
$$
    \dim M\ge \tfrac12 C D_r(N),\qquad
      \operatorname{spread}(M)
                   \le 3d\sqrt{N(1+N/r)}+d(B+s).                   \tag{14}
$$
The first bound uses the independence over the field just proved. For the second bound, each coordinate of each weight in an irreducible lies between its last and first parts. Thus every weight in a tensor product has coordinate differences at most the sum of the spreads of its factors. In particular this holds for the highest weights in any image. Here $\operatorname{spread}(M)$ means the maximum over its types, with zero allowed for an empty space.

The core degree of $M$ is $d(c-t)$. If for an integer $D$ at least the spread in (14) we have $t\ge 2d^2(D+6d)$, Lemma 4 gives
$$
 T\ \ge\ \frac{C D_r(N)}{2(dc+1)^{d^2}}
       \ \ge\ \frac{D_r(N)}{2(dc+1)^{d^2}D_{g_s}(a)}\,S .          \tag{15}
$$
Indeed $R_t M$ has the required site degree $b$, and total core degree $dc$ makes every $SL(H)$-invariant a $\det^c$ vector. This proves a finite criterion with $t$ still free.

## 6. The size estimates

We verify (2). For $d\ge32$ we have
$$
                    \sqrt r\ge512d^4,\qquad g_s\le r/3 .
$$
The first follows by checking $d=32$ and using $g_{j+1}/g_j=4-2/(j+1)$ thereafter. The same ratio gives the second. By (1), $\sqrt b\ge512d^4$ and $sd+w<c$. Set
$$
           D=\left\lceil 3d\sqrt{b(1+b/r)}\right\rceil+d(B+s),
                      \qquad t=2d^2(D+6d).
$$
Then
$$
 \begin{aligned}
 t+B &\le 6d^3(\sqrt b+b/\sqrt r)+(2d^3+1)(2d+2)w
                                      +2d^3s+12d^3+2d^2\\
     &\le 6d^3(\sqrt b+b/\sqrt r)+5d^4 w+3d^4
      \le \frac{18b}{512d}<\frac{b}{16d}.
 \end{aligned}
$$
Thus $N=b-t-B$ is nonnegative, and $D$ suffices in (14).

Using $\log(x/y)\ge(x-y)/x$ for $x\ge y>0$ gives
$$
 \begin{aligned}
 \log\frac{D_r(b)}{D_{g_s}(a)}
   &\ge \sum_{i=0}^{b-1}\log\frac{r+i}{g_s+i}
      \ge (r-g_s)\sum_{i=0}^{b-1}\frac1{r+i}\ge \frac23 A,\\
 \log\frac{D_r(b)}{D_r(N)}
   &\le (b-N)\log(1+r/N)\le A/5 .
 \end{aligned}
$$
For the second line, when $r\le b$ the loss is at most $r/(8d)$ and $A\ge r\log 2$. When $r\ge b$, $\log(1+r/N)\le2d$ since $r\le4^d$. The loss is at most $b/8$ and $A\ge b\log2$. Here $r\log(1+b/r)$ is increasing in $r$.

Finally,
$$
        A\ge \tfrac12\min(r,\sqrt b)\log b\ge256d^4\log b .
$$
For $r\le\sqrt b$ use the definition and otherwise use monotonicity. Hence $\log 2+d^2\log(dc+1)\le 3d^2\log b\le A/12$. Substituting into (15) proves (2). $\square$

**Uniformity in the gap.** To prove Corollary 2 put $y=\log b\ge3000$. If $q<2\exp(280)y$, we have
$$
        d\le b^{1/8}/8+2\exp(280)y\le b^{1/8}/6 .
$$
Check the second inequality at $y=3000$ and use the decrease of $y\exp(-y/8)$. Thus (1) applies for $d\ge32$. For $d<32$ use [the earlier finite result](../hessian-slice/Jets.md#1-statement) with $g_s\le4^{31}$. Its two size bounds hold since $b\ge\exp(3000)$ and $b^{3/8}\le b/(4d^3)$.

For $q\ge2\exp(280)y$ we may take $a>\sqrt b$ by quadratic stabilization. The deficits from $b$ total $M\le sb+w\le(s+1)b$. Apply [the two order bounds](../orbit-orders/Orders.md#1-two-bounds). If $q\ge b/4$ then $q(ab-M)\ge b^2(a-s-1)/4\ge\exp(280)b^2 y^2$, since $a-s-1\ge\sqrt b/2$ and $\exp(y/2)/8\ge\exp(280)y^2$. Otherwise $a>3b/4$, so the last $a-\lfloor b/2\rfloor$ rows give $\min(b,\lambda_{\lfloor b/2\rfloor+1})\ge b-4(s+1)\ge b/2$. This gives $q\min(b,\lambda_{\lfloor b/2\rfloor+1})\ge\exp(280)by$. These arguments use only the bound on $M$ in this gap range. $\square$

## 7. A family at the power scale

Take even $s\ge32$ tending to infinity and set
$$
  d=s+1,\quad b=(8d)^8,\quad a=b-1,\quad c=b+s,\quad
  u=\left\lfloor\frac{b}{4096d^5}\right\rfloor,\qquad l=u+sd/2 .
$$
Consider
$$
                \lambda=((c+2)^l,c^{b-d-u-l},(c-2)^u,0^s).
$$
The sum is $(b-d)c+sd=ab$, all counts are nonnegative, and $w=4u+sd\le b/(512d^5)$. Thus $s=b^{1/8}/8-1$, and $sb$ boxes have moved from $(b^a)$. Here $r\ge b$ eventually.

For positivity use [the squared determinant argument](../hessian-slice/Jets.md#7-positive-sources-at-distance-sb) with $u$ replacing the earlier number of deficit rows. On $l$ labelled sites take the squared $X$ determinant, and on the first $u$ also the squared $Z$ determinant. Insert $x_*$ on every site and pair $d$ additional copies of each of the $s$ letters into quadratic monomials on the last $sd/2$ sites. The resulting vector is highest in the two alphabets of types $(2^u),(2^l)$ in $Z,X$ order. It uses none of (11). Its symmetrization in the sites is nonzero since the squared determinants are fixed by permutations preserving the two sets of sites, and the orbit of the core monomials has nonnegative coefficients. Its core weight is balanced. Averaging over core permutations likewise gives a nonzero vector. The [order-zero projection lemma](../hessian-slice/Jets.md#4-realizing-prescribed-leading-derivatives) applies to the source since
$$
         s((2s+2)w+d)\le c,\qquad a-(2s+2)w\ge s(s-1)
$$
by (1). Hence $S>0$ and $T/S\ge 2^{b/4}$ eventually.

The earlier encoding criterion does not reach this sequence even if one optimizes its auxiliary parameter. In [Proposition 5 there](../hessian-slice/Jets.md#5-encoding-the-source-without-losing-permutation-symmetry) the number of available normal monomials is $\binom{K+R}{R}$ with $K\le4^d$, and the projection requires $R=O(b/d^3)$ since its order is at least $2dR$. Thus $\log\binom{K+R}{R}\le R\log(K+1)=O(b/d^2)$ by padding a sorted list to length $R$. But the required count has logarithm
$$
        \log\binom{a+g_s-1}{a}\ \ge\ a\log(g_s/a)
                                      =\Omega(bd)
$$
using $g_s\ge 3^{s-1}$ and $b=(8d)^8$. This compares specific sufficient conditions. It does not assert that all other approaches to this family fail. The present proof still requires an even reference $c$ and a small total deviation above the last $s$ rows.

## 8. A small independent certificate for the pairing

For $d=5$ there is also a direct calculation of a homogeneous basis for one representation in Lemma 4. It is independent of the estimates of Theorem 1. Let $H=\mathbb C^5$. The [matrix calculation](frame.py) gives
$$
       (S^{44}(S^5H)\otimes\operatorname{End}H)^{SL(H)}
                       \longrightarrow \operatorname{End}H
$$
onto by evaluation at a generic quintic. This is an upper bound on the degree needed for this example. No minimality is claimed.

Here is the construction to interpret the certificate. A list of $n$ edges consists of ordered five-tuples of vertices from $0$ to $n-1$, with every vertex used exactly five times. Place one copy of a symmetric quintic tensor at each vertex. Along all but the first edge contract against the alternating volume tensor. On the first edge leave the last covector as a row and send the first four covectors to the cofactor column whose pairing with a row $l$ is the determinant with $l$ as first row. Take their outer product, column times row. This gives a polynomial matrix $A(G)$ of degree $n$. For invertible $g$ it satisfies
$$
               A(G\cdot g)=\det(g)^n g^{-1} A(G)g
$$
by the determinant rule for the cofactors. In particular it represents an invariant tensor for the simultaneous special-linear action on the polynomial and the matrix by conjugation. For the polynomial representation convention of Lemma 3 one can tensor $\operatorname{End}H$ by $\det H$ without changing the special-linear action.

Use the two lists in the script with $n=8,10$ to obtain matrices $A,B$. Form all words through weighted degree 44 in $A,B$ and the three scalar matrices with entries $\operatorname{tr} A,\operatorname{tr}(AB),\operatorname{tr}(B^2)$. At degree 44 the test gives 166 products, of which 25 evaluated matrices are linearly independent. The evaluation point is a sum of fifth powers of eight integral covectors specified in the script. By multilinearity one sums over assignments of these eight covectors to vertices. The code groups assignments by their equality pattern and discards repetitions within an alternating block.

Over the prime field of order 1009 the determinant of the selected 25 flattened rows is 559. The determinant of their pairings $\operatorname{tr}(A_i A_j)$ is 700 in the same field. The matrices here have integral entries before reduction, so the minors are nonzero in characteristic zero. The trace pairing illustrates how (7) detects equivariant maps into the polynomial ring. The character estimates in the main proof require no finite-field assumption.
