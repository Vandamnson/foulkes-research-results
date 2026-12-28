# An exact correction in the ordinary Foulkes comparison

Research draft of 28 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. Work over $\mathbb C$, hence in characteristic zero.

## 1. Ordinary multiplicities

Take $b>a\ge1$, $\lambda=(A,B,\nu)\vdash ab$, $A\ge B\ge\nu_1$. We consider
$$
                     [s_\lambda]h_b[h_a]\ \ge\ [s_\lambda]h_a[h_b].          \tag{1}
$$
Throughout, powers in a partition indicate repetition.

**Theorem 1.** Let $b-a$ be even. Then (1) holds for
$$
              \nu=(3^v,2^w,1^f),\qquad v\ge1,
$$
in each of the following families, without any lower bound on $a$ or restriction on the first two parts.

* $w,f\ge1$.
* $w\ge2$, $f=0$ and $v+w$ odd.
* $f\ge2$, $w=0$ and $v$ even.

In the second family the parity condition on $v+w$ can also be omitted when $a<2v+w+3$. In the third the parity condition on $v$ can be omitted when $a<2v+f+2$.

**Theorem 2.** Let $\sigma$ be any nonempty partition with all parts at least three. Write
$$
     v=\ell(\sigma),\qquad q=\sigma_1,\qquad z=\#\{i:\sigma_i=q\},
     \qquad e=|\sigma|-3v .
$$
Take $\nu=(\sigma,2^w,1^f)$. If $b-a$ is even then (1) holds whenever
$$
  \boxed{\qquad w+f\ge e+q-1,\qquad 2w>e,\qquad
                   2f>v+e+q-3-z.\qquad}                                     \tag{2}
$$
For instance every $q\ge3$ allows $(q,2^{q-2},1^{q-2})$. Another family covered below is $(4,1^f)$ for all $f\ge4$.

The point is to retain the entire character for the first two rows. The [tableau comparison](../binary-tableaux/Tableaux.md) used only a range of its weights. Here the two ends of a binary string both enter and yield a centered tableau polynomial multiplied by a second, explicit string. The [exterior transfer](../even-gap-transfer/Proof.md) controls the resulting character for one parity of the inner gap. In particular this gives ordinary inequalities at arbitrarily small $A-B$.

We give a more general criterion in Sections 2–6. It includes a formula for the correction when one positive shear cohomology term survives. No claim is made for arbitrary positive cohomology, and the unrestricted conjecture remains open in this work.

## 2. The criterion

Put $p=|\nu|$, $m=\ell(\nu)$, $L=m+2$, $q=\nu_1\ge3$. We may suppose $L\le a$ by the horizontal strip rule. Impose the following generation hypothesis from [Counting determinant incidences, Section 1](../root-contraction/Incidences.md#1-generation).
$$
 \begin{gathered}
    q\le L-1,\qquad
    q+\sum_i(\nu_i-2)_+\le L-1\quad\text{or}\quad
                    p+q+\binom q2<3(L-1).
 \end{gathered}                                                               \tag{3}
$$
Here $q\le L-1$ is required in both alternatives.

Set $\nu_{m+1}=0$. Make the list
$$
 \begin{gathered}
  1\le t\le m,\qquad \nu_{t+1}\le h\le\nu_t-1,\qquad
  \rho=(\nu_1-1,\ldots,\nu_t-1,h,\nu_{t+1},\ldots,\nu_m),\\
                         |\rho|\ge2\ell(\rho)+f(\rho).                        \tag{4}
 \end{gathered}
$$
Discard zeros before taking length. The function $f$ counts parts equal to one. Unlike a test near the first row, this list includes $t=m$ and $h=0$ when allowed. For each retained pair set
$$
  r=t+1,\qquad \beta=-p-2(h-t),\qquad
  I_n=\dim(\mathbf S_\rho E_n)^{\mathfrak S_n},\qquad e_M=I_M-I_{M-1},
                                                                                \tag{5}
$$
where $E_n$ is the sum-zero representation on $n$ coordinates, $I_0=0$, and $M\ge1$. The increments $e_M$ are nonnegative by Section 4. In fact $I_n=0$ for $n\le\ell(\rho)$.

Use $\mathrm{SL}_2$ characters, $U_i=\operatorname{Sym}^i\mathbb C^2$ for $i\ge0$, $[i]=U_{i-1}$ for $i\ge1$, $[0]=0$, and $G(i,j)=\operatorname{Sym}^j U_i$, zero for $j<0$. Write $X\succeq Y$ when $X-Y$ is genuine, allowing zero. For $W>H\ge r$ put
$$
 \begin{aligned}
   C(H,W,r)&=G(W,H-r)G(r,W-r-1)-G(H,W-r)G(r,H-r-1)\\
   &=\frac{[W-H][H+W-r]!}{[H][W][r-1]![H-r]![W-r]!}.
 \end{aligned}                                                               \tag{6}
$$
Define for each pair in (4)
$$
 \begin{aligned}
    D_{a,b}(\rho,t,h)
       &=\sum_{M=1}^b e_M
          \sum_{H=\max(a-M+1,r)}^{\min(a,b-M)}
                              [E]\, C(H,W,r),\\
    W&=a+b-M+1-H,\qquad E=ab+\beta+1-HW .
 \end{aligned}                                                               \tag{7}
$$
Use empty sums as zero and omit terms with zero $e_M$. Throughout the ranges of application $W>H$ and $E\ge1$.

**Theorem 3.** Assume (3) and an even gap $b-a$. The following are sufficient for (1).

1. Every pair in (4) satisfies $a<\ell(\rho)+1+r$. An empty list suffices.
2. The list has just one pair, and the multiplicity at $U_{A-B}$ in (7) is nonnegative. In particular it suffices that each $M\le b$ with $e_M>0$ be odd.

Section 5 gives the exact character identity behind part 2 at either parity of $b-a$. Section 6 gives additional tests for individual summands of (7). An example in Section 7 shows why the string $[E]$ matters.

## 3. The part generated by occupied sites

On $n$ symmetric sites of degree $c$ put
$$
       K_{n,c}=\sum_{\substack{A'+B'=nc-p\\ A'\ge B'\ge q}}
        [s_{(A',B',\nu)}]h_n[h_c]\,U_{A'-B'} .
$$
The notation $[s_\mu]$ means Schur coefficient. Use two binary letters and $m$ transverse letters. Let $\mathfrak u$ be the abelian Lie algebra of shears adding binary linear forms to the transverse letters. The transverse $\nu$ multiplicity space in the shear invariants is $K_{n,c}$, since a Levi highest vector in these invariants is already a full highest vector. In particular $K_{n,c}=0$ for $n<L$.

Let $P_{s,c}$ be the image of $K_{s,c}$ on keeping monomials of positive transverse degree in every site, or equivalently on setting the pure binary generators of the outer polynomial algebra to zero. Thus $P_{s,c}=0$ unless $L\le s\le p$. Put
$$
                     Y_{n,c}=\sum_{s=L}^{\min(n,p)}P_{s,c}G(c,n-s).
                                                                                \tag{8}
$$
We always have $K_{n,c}\succeq Y_{n,c}$. Indeed lift the $P_{s,c}$ equivariantly and multiply by pure binary generators. In a relation take the lowest total degree in the pure generators among the coefficients of the lifted vectors. At that degree only their reductions contribute. Their linear independence and the independence of monomials in the pure generators force all coefficients of that degree to vanish.

**Lemma 4.** Under (3), $Y_{b,a}\succeq Y_{a,b}$ for even $b-a$.

**Proof.** The symmetric multilinear binary forms on $s$ sites act by raising $c$ by one. They generate a polynomial ring $R=\operatorname{Sym}U_s$ by binary factorization and commute with the projection onto occupied sites. The generation argument in [Counting determinant incidences](../root-contraction/Incidences.md#1-generation) gives
$$
                           R_{c-s}P_{s,s}=P_{s,c}\qquad(c\ge s\ge L).         \tag{9}
$$
We recall why the hypothesis is exactly (3). At degree $c\ge s+1$, span the full space by products of $q$ initial minors of heights $2+\nu'_j$ times binary polynomials filling all site degrees, followed by averaging. The initial minors span on taking binary highest vectors, and binary translation gives the full space. Each minor can be made to use site one. If it omits the site, there is a free binary linear factor there. Adjoin the site and a duplicate binary row to the minor. Expanding the zero determinant along that row puts site one into the minor.

Write $I_i$ for the set of minors using site $i$ and $d_i=|I_i|$. Then $d_1=q$, $\sum_{i>1}d_i=p+q$, and $\sum_{i>1}|I_i\setminus\{1,2\}|=\sum_j(\nu_j-2)_++q-2$. On the product of $s$ projective lines the symmetric multilinear system has no base points. Its exact Koszul complex, twisted by the degrees $c-d_i$, shows that the obstruction to multiplication from one degree lower is bounded by
$$
                  H^u\big(\mathcal O((c-d_i-1-u)_i)\big),\qquad 1\le u\le s,
$$
with constant exterior factors, by successive connecting maps. For $j=s-u$ a nonzero group needs at least $s-j$ sites with $d_i\ge j+2$, so $j\le q-2$. For $j\ge1$ this needs at least $j(s-j-1)\ge s-2$ incidences outside the first two minors and site one, impossible under the first bound. Under the second bound $q\le L-2$, since $p\ge L+q-3$ excludes $q=L-1$. The requirement off site one is at least $(j+2)(s-j-1)\ge3(s-2)$ total incidences, again impossible.

For $j=0$ every $d_i\ge2$. Two sites other than the first must have identical two-element $I_i$. Under the first bound at least two have $I_i=\{1,2\}$, and under the second more than $\binom q2$ sites have $d_i=2$. For these two sites top cohomology requires degree $-2$ on each. Their transposition acts by the Künneth sign $-1$ on the tensor product of their one-dimensional first cohomologies. The minor product is fixed by the transposition, so we only need the symmetric part of the coefficient before averaging. The obstruction vanishes there. This proves generation and then (9) by projection.

For $s\le a$, [the exterior transfer, Theorem 3 and (5)](../even-gap-transfer/Proof.md#3-one-map-at-all-twists) therefore gives
$$
                  G(a,b-s)P_{s,a}\succeq G(b,a-s)P_{s,b}.
$$
It applies to an arbitrary equivariant module satisfying (9). For $s>a$ only the target has a summand. This proves the lemma. $\square$

## 4. Positive shear cohomology

We work at $c\ge L$, with $q\le L-1$. Write $H^t_{n,c}$ for shear cohomology after taking the transverse $\nu$ multiplicity space, so $H^0_{n,c}=K_{n,c}$. Pure binary generators act on these spaces by increasing $n$. The relevant outer algebra is $S=\operatorname{Sym}U_c$.

**Lemma 5.** Only the pairs (4) can supply positive shear cohomology. If there is just one pair, its row is isomorphic as a graded $S$-module to a direct sum, with $e_M$ copies for each $M$, of
$$
                        U_{nc+\beta}\quad(n\ge M),                            \tag{10}
$$
zero below $M$, with $U_c$ acting by multiplication of binary forms.

**Proof.** For $n=0$ there is no such transverse weight since the shear duals supply at most two occurrences of a given transverse letter. For $n>0$ an irreducible $\gamma$ in the full space satisfies $\ell(\gamma)\le n$, so $\gamma_1\ge c$. By [Kostant's theorem, in Kapranov and Pimenov, Theorem 1.3.6](https://arxiv.org/pdf/1504.00339#page=13) the possible Levi highest weights in degree $t$ have coordinates
$$
                   \eta_i=\gamma_{\pi(i)}+i-\pi(i)
$$
for shuffles with $t$ inversions, increasing separately on the first two and the remaining positions. If $\pi(1)>1$, then $\pi(3)=1$ and $\nu_1=\gamma_1+2$ is impossible. Thus $\pi(1)=1$, $\pi(2)=t+2$, and for $t>0$ we get precisely
$$
        h=\gamma_{t+2},\qquad
        \nu_{t+1}\le h\le\nu_t-1,\qquad \gamma=(nc-|\rho|,\rho).
$$
Here $|\rho|=p+h-t$, and the binary highest weight is $nc-|\rho|-(h-t)=nc+\beta$. Conversely if $\ell(\rho)\le n-1$ the first part is at least $c$, since $\rho_1\le q-1$, and the specified shuffle gives this Levi type.

Dehomogenizing the first letter at each site identifies the full highest multiplicity with the $\rho$ highest space on $n$ centered points, of dimension $I_n$. Indeed the missing highest equations are precisely translation invariance. Each individual degree on the other letters is at most $\rho_1$ by the horizontal strip rule on the product at fixed site degrees. Homogenizing to degree $c$ therefore recovers the original highest space. Cauchy's identity on the sum-zero representation gives (5).

On centered points the invariant algebra is generated by sums of single-site monomials of degrees at least two. For generation multiply sums and subtract coincidences inductively, then use the equivariant projection to centered points. At degree two a symmetric power of a symmetric square contains only diagrams with all rows even. This also follows by restricting highest polynomials on symmetric matrices to diagonal matrices, using triangular elimination on a dense open set. To obtain $\rho$ the total number of site sums is at least $\ell(\rho)$, by Pieri. The even diagram can occupy at most $\ell(\rho)-f(\rho)$ rows, so at least $f(\rho)$ sums have degree at least three. This gives (4).

Finally, multiplication by the pure highest generator, the $c$th power of the first letter, injects full highest multiplicities from $n$ to $n+1$ in the polynomial algebra. It also gives this injection on the top binary part in cohomology. To see this, in a full $\gamma$ summand the slice of maximal first-letter weight is $\mathbf S_\rho$ on the remaining letters, generated by the full highest vectors. The multiplication is equivariant for these remaining letters and maps this slice to the corresponding one at $n+1$. On the slice, cochains of maximal first-letter weight use only duals of shears from the second binary letter. Hence their complexes on $\mathbf S_\rho$ are identical before and after multiplication, tensored with the indicated map of multiplicity spaces. The shuffle has first coordinate $\gamma_1$ and multiplicity one for a single full summand. This proves the assertion on highest spaces, as in [the maximal-slice argument](../binary-tableaux/Tableaux.md#5-outer-cohomology-of-the-retained-term).

In the single-pair case the only possible action has output $U_{(n+1)c+\beta}$, the top summand of $U_c U_{nc+\beta}$. It is determined by the map of highest spaces. Choose complements successively in the nested multiplicity spaces. This gives (10), proves $e_M\ge0$, and finishes the lemma. The monotonicity of $I_n$ itself uses only multiplication on full highest vectors. $\square$

## 5. The exact formula

For a pair in (4) and $e_M>0$ one has
$$
                  (M-1)c+\beta\ge0 \qquad(c\ge L).
                                                                                \tag{11}
$$
Indeed $M-1\ge\ell(\rho)$ and $\beta=-|\rho|+t-h$. If $h=0$ the assertion follows immediately. For $h>0$ we have $\ell(\rho)=m+1$, so $\ell(\rho)(c-q+1)\ge h$.

**Proposition 6.** If no pair survives (4), then $K_{n,c}=Y_{n,c}$. If just one survives, there is an exact equality of binary characters
$$
 \begin{aligned}
     K_{n,c}&=Y_{n,c}+\sum_M e_M Z_{n,c}(M),\\
     Z_{n,c}(M)&=\sum_{j=r}^{\min(c,n-M)}
             (-1)^{j-r}U_{Mc+\beta-j}\,
                     \bigwedge^j U_{c-1}\ G(c,n-M-j).                       \tag{12}
 \end{aligned}
$$
In particular for the two orientations, in the single-pair case,
$$
              K_{b,a}-K_{a,b}=Y_{b,a}-Y_{a,b}+D_{a,b}(\rho,t,h).             \tag{13}
$$
Here $a,b\ge L$ and the gap may be odd.

### 5.1. Which part of the Koszul resolution contributes

At fixed total site count $s$ take the outer Koszul complex in degree $-j$ with terms
$$
      \bigwedge^j U_c\otimes
           \operatorname{Sym}^{s-j}(\operatorname{Sym}^c\mathbb C^L).
$$
It resolves the quotient by the pure binary generators. Take the full shear cochain complex and the transverse multiplicity, calling the total complex $\mathcal C$. Let $\mathcal A$ be the subcomplex of degree-zero shear kernels, with terms $\bigwedge^j U_c\otimes K_{s-j,c}$, and let $\mathcal R=\mathcal C/\mathcal A$. Taking outer cohomology first shows $H^{<0}(\mathcal C)=0$, and the map $H^0(\mathcal A)\to H^0(\mathcal C)$ has image precisely $P_{s,c}$ by projection. Thus the long exact sequence gives
$$
 \begin{aligned}
       Q_{s,c}&=\sum_{j\ge0}(-1)^j \bigwedge^j U_c\,K_{s-j,c}\\
               &=P_{s,c}+\sum_{i<0}(-1)^{i+1}H^i(\mathcal R).                \tag{14}
 \end{aligned}
$$
Here and below negative site counts are zero. In particular $H^{-1}(\mathcal R)$ enters with a plus sign. The reciprocal exterior and symmetric series give $K_{n,c}=\sum_{s\le n}Q_{s,c}G(c,n-s)$.

Taking shear cohomology first in $\mathcal R$, only terms with $j\ge t+1=r$ and $s-j\ge\ell(\rho)+1$ can meet negative total degrees. This proves Theorem 3, part 1, already. Indeed for $s\le a$ those terms are absent by its hypothesis, hence $K_{a,b}=Y_{a,b}$, and $K_{b,a}\succeq Y_{b,a}$ by Section 3. This argument needs no control of differentials between several positive rows.

With only one pair the shear spectral sequence of $\mathcal R$ has a single row. For the copy of (10) starting at $M$ set $J=s-M\ge0$. The outer homology on this copy is zero for $J>c$, and for $J\le c$ it is concentrated at $j=J$ and equals
$$
                  \bigwedge^J U_{c-1}\otimes U_{Mc+\beta-J}.
$$
Indeed on $\mathbf P^1$ the kernel of evaluation $U_c\mathcal O\to\mathcal O(c)$ is $U_{c-1}\mathcal O(-1)$ by division by the point bracket. Take the exterior complex of order $J$ of this line quotient and twist by $Mc+\beta$. Its terms are $\bigwedge^j U_c\otimes\mathcal O((s-j)c+\beta)$. By local splitting it is exact except for the exterior power of the kernel on the left. The terms have no higher cohomology and neither does that kernel by (11). This computes the outer homology after taking sections. In (14) its total degree $t-J$ contributes precisely for $J\ge r$ with sign $(-1)^{J-r}$. This proves (12). The same argument with no available row gives the empty-list assertion.

### 5.2. Keeping both ends of each string

Let $z$ be the binary torus parameter, $u=z^{-2}$, and $(u)_i=\prod_{k=1}^i(1-u^k)$. Use ordinary Gaussian binomials in $u$ and set
$$
  F_r(l,c;u)=\sum_{j=r}^{\min(l,c)}(-1)^{j-r}
     u^{\binom{j+1}2}
     \genfrac{[}{]}{0pt}{}{c}{j}_u\,
     \genfrac{[}{]}{0pt}{}{l+c-j}{c}_u .
$$
An empty sum is zero. This polynomial is symmetric in $l,c$ for nonnegative arguments. Indeed the $j$th unsigned term counts partitions in the rectangle with $j$ marked distinct positive part sizes, by removing one copy of each selected size. The alternating sum weights a partition with $k\ge r$ corners by $\binom{k-1}{r-1}$ and the others by zero. Transposition preserves the number of corners.

Writing $F(u)=F_r(n-M,c;u)$, (12) gives
$$
      (1-u)Z_{n,c}(M)=z^{nc+\beta}
                       \big(F(u)-u^{nc+\beta+1} F(u^{-1})\big).             \tag{15}
$$
The first exponent of $u$ in the unsigned $j$th product is $\binom{j+1}2$. Multiplication by $1-u$ cancels the denominator of the long string and gives the second monomial with extra exponent $Mc+\beta-j+1$. The two Gaussians are reciprocal of combined degree $j(c-j)+c(n-M-j)$, giving exactly the reversed term in (15).

We recall the step in [the corner calculation, Lemma 3](../binary-tableaux/Tableaux.md#3-corners-in-consecutive-rectangles). For $W>H\ge r$ it reads
$$
 \begin{aligned}
  P_H(u)&=F_r(H,W-1;u)-F_r(H-1,W;u)\\
     &=u^{H+\binom r2}
        \frac{(1-u^{W-H})(u)_{H+W-r}}
          {(1-u^H)(1-u^W)(u)_{r-1}(u)_{H-r}(u)_{W-r}} .                   \tag{16}
 \end{aligned}
$$
The difference is zero for $H<r$. For a direct verification, subtract the two unsigned $j$ terms. The result is $u^H(1-u^{W-H})A_j$ with
$$
     A_j=\frac{u^{\binom j2}(u)_{H+W-1-j}}{(u)_j(u)_{H-j}(u)_{W-j}}.
$$
Putting $B_j=A_j(1-u^j)(1-u^{H+W-j})/((1-u^H)(1-u^W))$ gives $A_j=B_j+B_{j+1}$, with $B_{H+1}=0$. This proves (16) by cancellation. It is the major index polynomial of standard tableaux of shape $(W-r,H-r+1,1^{r-1})$ by [Stanley's hook formula as stated in Swanson, Theorem 10](https://arxiv.org/pdf/1701.04963#page=5).

The sum of the least and greatest exponents in (16) is $HW$, and
$$
                       z^{HW}P_H(z^{-2})=C(H,W,r)
$$
by (6). The two lines of (6) agree by the Gaussian factorial formula and $[W][H-r]-[H][W-r]=-[r][W-H]$. Using symmetry of $F_r$ move the shorter side from $\max(0,a-M)$ to $\min(a,b-M)$ at constant side sum $a+b-M$. If $M>a$, the initial rectangle has height zero and both initial polynomials are zero. The difference $F_r(b-M,a;u)-F_r(a-M,b;u)$ is exactly the sum of (16) over (7). In this range $H\le\min(a,b-M)$ and $W\ge\max(a,b-M)+1$. Also $HW\le a(b-M+1)$, giving $E\ge (M-1)a+\beta+1\ge1$ by (11).

Finally the contribution of $P_H$ to the difference in (15), divided by $1-u$, is
$$
          z^{ab+\beta-HW}\frac{1-u^{ab+\beta+1-HW}}{1-u}\ C(H,W,r)
                        =[E]\, C(H,W,r).
$$
This proves (13).

## 6. Positivity and the families in Section 1

When $W-H$ is even, $C(H,W,r)\succeq0$ by [the exterior transfer, (4)](../even-gap-transfer/Proof.md#3-one-map-at-all-twists) used with $a=H$, $b=W$, $s=r$. This is the injective direction of that comparison, one twist below the isomorphism. For $H=r$ the second term is zero at either parity. Since $W-H=a+b-M+1-2H$, an odd $M$ gives an even inner gap for even $b-a$. Theorem 3, part 2 follows from (13) and Lemma 4.

Here are two other sufficient tests for $[E]C(H,W,r)\succeq0$, valid at either inner parity.

* If $H\le E\le W$, expand $[E][W-H]=[W][E-H]+[H][W-E]$. The result is
$$
  [E-H]G(H,W-r)G(r-1,H-r)
       +[W-E]G(W,H-r)G(r-1,W-r).                                             \tag{17}
$$
* If $E\ge HW-2H-r(r-1)$, the entire coefficient sequence of $C$ fits in degrees zero through $E$ in step-two notation from its highest weight. Its coefficients are nonnegative by (16). When taking the adjacent coefficient difference after multiplying by $[E]$, only the first copy of this sequence enters through the middle, since the second starts at index $E$ and the middle is at most $(2E-1)/2$.

**Proof of Theorem 2.** Here $p=3v+e+2w+f$. The first inequality of (2) gives (3) since $\sum_i(\nu_i-2)_+=v+e$ and $L=v+w+f+2$. Both $f$ and $w$ are positive. For $t<m$ we have $t\ge z$, $h\le q-1$, $\ell(\rho)=m+1$, and the final $f$ ones are unchanged. Therefore
$$
       |\rho|-2\ell(\rho)-f(\rho)
                \le v+e+q-3-z-2f<0 .
$$
For $t=m$ one has $h=0$ and $\rho$ consists of the $v$ reduced parts of $\sigma$ followed by $w$ ones. Thus $|\rho|-2\ell(\rho)-f(\rho)=e-2w<0$. The list is empty. $\square$

**Proof of Theorem 1.** In all three families $w+f\ge2$, so $3+v\le L-1$ gives (3). At width three every positive part of $\rho$ has size at most two. Thus (4) requires all its parts to be two. Directly from the shuffle the possibilities are
$$
\begin{array}{c|c|c|c|c|c}
 \text{condition}&(t,h)&\rho&r&\beta&M\\ \hline
 f=0 &(v,2)&(2^{m+1})&v+1&v-2m-4&m+2\\
 w=0 &(m,0)&(2^v)&m+1&m-2v&v+1
\end{array}
$$
To verify the last column, for $\rho=(2^k)$ the centered algebra argument in Lemma 5 allows exactly $k$ quadratic generators. They give multiplicity at most one by triangular elimination. At $n=k+1$ the determinant square on $E_n$ is trivial under $\mathfrak S_n$, so the multiplicity is one. By monotonicity this gives just one increment, at $M=k+1$.

When $w,f\ge1$ the list is empty. In the other two families it has just one row. The parity in Theorem 1 makes $M$ odd, or at $a<M+r$ one can use part 1 of Theorem 3 outright. This proves all assertions. $\square$

For the additional family $(4,1^f)$ with $f\ge4$, condition (3) holds. For $t<m$ the size test fails, since $|\rho|\le f+6$ and $\ell(\rho)=f+2$ with at least $f$ ones. The only pair has $t=m,h=0,\rho=(3)$. On centered points only the cubic site sum can supply this type. It vanishes for two points and is nonzero for three, for example at $1,1,-2$ in one coordinate. Hence $M=3$ is the only increment. This also gives (1) at every even gap.

## 7. Size of the correction and limits of the proof

At $a=9,b=13,\nu=(3,2,2)$ the increment starts at $M=5$. The dimensions of the terms of (12), from the [character check](obstruction.txt), are

| Term | Source | Target |
| --- | ---: | ---: |
| Occupied at 5 | 15,079,680 | 18,548,530 |
| Occupied at 6 | 60,540,480 | 129,729,600 |
| Occupied at 7 | 24,594,570 | 83,243,160 |
| Correction | 272,129 | 2,807,199 |

The difference of the correction terms has a term at weight $96$, above every weight of the difference from (8).

At $a=7,b=9,\nu=(3,1,1,1)$ one has $M=2,r=5,\beta=2$. The step $H=6,W=9$ gives $E=12$. The trivial multiplicity of $C(6,9,5)$ is $-1$. The entire product $[12]C(6,9,5)$ is genuine, as verified in the checks. Thus evenness of the original gap alone does not justify discarding the extra string. We do not prove positivity of every such product here.

There are two other limitations. Several surviving pairs can interact through the outer differential, as in [the three-correction example](../binary-interaction/Interaction.md). And generation in degree $s$ can fail for tails close to a rectangle, for example $(3^{s-2})$ at $s$ sites. The source there first appears in degree $s+2$ by the determinant and binary Vandermonde. These limitations concern the proof, and give no failure of (1).
