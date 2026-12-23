# Negative Koszul degrees in the ordinary Foulkes comparison

Research draft of 23 December 2026. Work over $\mathbb C$. Independent mathematical review of this argument and its inputs is pending.

## 1. What changes when the exterior cutoff is negative

Write $\lambda=(A,B,\nu)\vdash ab$, $b>a$, $4\le L=\ell(\lambda)\le a$, $p=|\nu|$, $q=\nu_1\ge3$. Assume
$$
                              2B\le L(L-2q).                                    \tag{1}
$$
Set $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. We use the [outer Koszul complex of the positive shear cohomology calculation](../binary-drops/Drops.md#2-taking-the-two-cohomologies-in-order), with its truncation **before incidence**. A family in its cohomology will have a starting site count $M$, an integer $w$, a degree $d$ at that starting count, and an order $K$. With $U_j=\operatorname{Sym}^j\mathbb C^2$ it has the form
$$
 \mathcal L_K(M,w)_{s,c}
     = U_{Mc-p-2w-Kj}\otimes\bigwedge^j U_{c-K},\qquad
          j=s-M,\qquad \text{cohomological degree }d-j,                        \tag{2}
$$
zero outside $0\le j\le c-K+1$. We give the precise filtration hypothesis in Section 2.

In the [preceding calculation](../binary-ties/Ties.md#6-parameter-bounds-and-the-comparison) a layer enters the signed sum at $j\ge d+1$, with sign $(-1)^{j-d-1}$. The proof there ensures $d\ge-1$. If $d=-2$, the whole layer enters with the opposite sign. We prove that **all layers starting in negative degree together give a nonnegative difference**, with no lower bound on $d$. The proof groups these layers by an ordinary module of relations on the affine binary chart.

Let $G(H,W)$ be the area generating polynomial of partitions in a rectangle of sides $H,W$, zero for a negative side. Use $F_{r,K}(H,W)$ from [the marked-part comparison](../binary-jets/Jets.md#1-the-comparison). It counts partitions with at least $r$ distinct sizes $\ge K$, with weight $\binom{n-1}{r-1}$ for $n$ such sizes.

**Theorem 1.** Suppose the filtration of Section 2 exists at a common order $1\le K<L/2$ satisfying
$$
                         (L-K+2)^2-(L-2)>B.                                  \tag{2a}
$$
Every $K\le q$ qualifies under (1). Denote the multiplicities of (2) by $b^d_{M,w}$. Define
$$
 \begin{aligned}
 P_n(x)&=\sum_{d<0,M,w}(-1)^{d+1} b^d_{M,w}x^wG(K-1,n-M),\\
 Q_n(x)&=\sum_{d\ge0,M,w} b^d_{M,w}x^wF_{d+1,K}(n-M,ab/n)
                                      \qquad (n=a,b).
 \end{aligned}                                                                 \tag{3}
$$
Then $P_n-P_{n-1}$ is coefficientwise nonnegative for every $n\ge0$, taking $P_{-1}=0$. In particular
$$
                T-S\ \ge\ [x^B]\,(P_b-P_a+Q_b-Q_a)\ \ge\ 0.                       \tag{4}
$$
Here $P_n$ is defined at all integer site counts regardless of the degree. Negative powers of $x$ are allowed.

The conclusion about $P_n$ holds even though individual terms in its definition can contribute negatively. Section 7 gives an example inside the ordinary comparison. The filtration hypothesis for general $\nu$ remains a separate question. This is not a resolution of the unrestricted conjecture.

## 2. The input and the finite comparison

For each number of symmetric sites $n\ge0$ and site degree $c\ge a$, take the Lie algebra cochains of the shears adding the two binary letters to the transverse letters in $S^n(S^c\mathbb C^L)$. Extract the transverse type $\nu$, quotient by the degree-zero kernels, and take the good truncation through shear degree $L-3$, using the kernel there. Write $\mathcal A(n,c)$ for this bounded complex. The pure binary sites act by outer multiplication. The complex at $s,c$ in Theorem 1 is
$$
            \bigoplus_{j=0}^s \mathcal A(s-j,c)\otimes\bigwedge^j U_c
$$
with the outer Koszul differential as well as the shear differential. The exterior position is $-j$. We take its total cohomology at every $s\ge0$ and $c\ge a$.

**Filtration hypothesis.** For each fixed sum of site count and total degree assume a finite filtration by binary equivariant subspaces, with quotients (2) tensored with constant multiplicity spaces. Use the second weights from binary size $sc-p$, so the highest vector of the $j=0$ string has second weight $w$. Require the filtrations to be compatible with the following operations, with the operations on (2) as in [the polynomial model](../binary-triples/Triples.md#2-families-of-binary-representations).

* Coefficient multiplication by any symmetric multilinear binary polynomial on the $s$ sites raises $c$. On (2) it is multiplication at $M$ copies of $X$ and $j$ free arguments $Y_i$.
* At fixed $c$, contraction by any functional on $U_c$ lowers $s$ by one and raises the cohomological degree by one. On (2) it is contraction in a free argument, with the usual choice of signs. Contraction preserves the filtration indexing at fixed sum of site count and total degree. We require the multiplicities to hold uniformly across $s,c$.

To state the numerical bounds, assume that each label arises from
$$
 M=m+t,\quad w=h-v+\sigma,\quad d=v-t,\quad
 m\ge L,\quad 1\le v<L-2,\quad 1\le h\le q-1,                                 \tag{5}
$$
where $\sigma$ is a sum of $t$ distinct orders in $1,\ldots,K-1$. There is no requirement $t\le v+1$. A filtration using different orders $k\le K$ with the analogous bounds can always be refined to this form. Use the exact sequence [of bracket restriction](../binary-ties/Ties.md#3-restrictions-and-natural-maps)
$$
 0\to\mathcal L_{k+1}(M,w)\to\mathcal L_k(M,w)
        \to\mathcal L_{k+1}(M+1,w+k)\to0 .                                     \tag{6}
$$
The last family starts one degree lower, and $k$ is appended to the set of used orders.

Here are details of the degree estimates since this refinement can increase the shifts. Put $P=p+2w$. At every stage $p+w\le Lq+tK$, $w\ge-(L-2)$ and $P\le Lq+2tK$. Hence
$$
             Mc-P-Kc\ge L(L-K-q)+t(c-2K)>0.                                  \tag{7}
$$
This proves the required nonnegative twists in (2) and (6), including the kernel of (6). For incidence we need only the vanishing in degrees at least two of [the simultaneous incidence calculation](../binary-incidence/Incidence.md#2-a-vanishing-theorem-for-higher-orders-of-divisibility). We check the extension beyond its stated parameters. In the section model the two degrees are $Mc-P-Kj,c+1-j-K$ with $c\ge s=M+j$, so (7) suffices. The computation of [the signed loss in (8) there](../binary-incidence/Incidence.md#4-weight-exclusion) still applies since $M>2K$. In the possible top cohomology of the last factor use its notation $y_0=M-z$, $0\le y_0\le K-2$, $i\ge z$ and $F\ge z(M+y_0-2K+3)$. In nonnegative line degree the loss is at least
$$
 \begin{aligned}
       -2(L-2)+(s-y_0)^2+z+F
       &\ge -2(L-2)+2z(M-K+2)\\
       &\ge -2(L-2)+2(L-K+2)^2>2B .
 \end{aligned}
$$
In line degree at most $-2$ the estimate there gives a strict lower bound $M^2-2(p+w)$, since $z\ge(M+3)/2$. This is at least
$$
                   L(L-2q)+2t(L-K)+t^2\ge2B .
$$
The other terms of the resolution cannot contribute in degrees at least two. We do not use the extra assertion about degree one.

Apply the [reduction to negative cohomology](../binary-tableaux/Tableaux.md#4-reducing-the-obstruction-to-one-shear-degree) with the good truncation justified in [the many-drop proof](../binary-drops/Drops.md#2-taking-the-two-cohomologies-in-order). By the preceding vanishing the incidence spectral sequence has only columns zero and one in the relevant weight range. Thus the lower bound uses incidence Euler characters on the strictly negative degrees before incidence, as in [the three-correction calculation (14)](../binary-triples/Triples.md#6-incidence-after-the-outer-calculation). The omitted contribution is incidence degree one at prior degree $-1$, with positive sign. Above $a$ sites one uses the negative degrees directly. At each fixed $s$ these Euler characters are additive on the filtration.

The [common-root identity and binary string calculation](../binary-triples/Triples.md#7-the-comparison-for-each-family) therefore yield the difference at $n=b$ and $n=a$ of the following expression for a layer, where $c=ab/n$ and $u=n-M$,
$$
       x^w\sum_{j\ge0,\ j>d}(-1)^{j-d-1}
           x^{Kj+\binom j2}G(c-K+1-j,j)G(c,u-j).                              \tag{8}
$$
In the highest-weight difference the other end of the long string is out of range since $Mc-p-2w-Kj-(B-w)\ge L(L/2-K)+t(c-K)>0$. If $d\ge0$ the sum gives the marked polynomial in (3), whose difference is nonnegative since $M\ge K-1$. If $d<0$ every exterior order occurs. Cancelling the signed subset series on $K,\ldots,c$ against the multiset series on $0,\ldots,c$ leaves
$$
                  (-1)^{d+1}x^wG(K-1,u).
$$
This proves the first inequality of (4). It remains to handle all these full sums together.

## 3. Passing to the affine binary chart

Use the product of the first coordinates to take the direct limit as $c$ increases. This sets each first coordinate equal to one and removes the site degree bound. Write $y$ for the second coordinate on that chart and let $\mathcal A$ be the resulting complex summed over $n$. It is a complex over
$$
                   R_\infty=\mathbb C[z_0,z_1,z_2,\ldots],
$$
where $z_i$ adds a pure binary site $y^i$ by symmetric multiplication. We use bidegrees (site count, second binary weight), so $\deg z_i=(1,i)$. Finite homogeneous spaces and a uniform lower bound on the second weight at each site count follow from the fixed transverse degree, the bounded shear exterior degree and the polynomial description on this chart. In fact the only negative second weights in the cochain generators come from the shear duals. Filtered direct limits of vector spaces are exact, so the quotient, the good truncation and cohomology all pass to this limit.

There is an operator $\partial$ induced by the binary translation $y\mapsto y+\alpha$. It has bidegree $(0,-1)$, commutes with the complex differential, and satisfies
$$
            \partial(z_i f)=z_i\partial f+i z_{i-1}f,\qquad \partial z_0=0.     \tag{9}
$$
On cochains the action includes the shear duals. We will use $\partial$ on the Koszul complex as well, by the identical rule on the exterior generators.

Two useful properties are
$$
     H^l(\mathcal A)=0\ (l\le0),\qquad
                z_0:H^l(\mathcal A)\longrightarrow H^l(\mathcal A)
                          \ \text{is injective for all }l.                    \tag{10}
$$
The first is by construction. For the second, filter each internal shear cohomology by its second offsets as in [the tableau calculation, Lemma 4](../binary-tableaux/Tableaux.md#5-outer-cohomology-of-the-retained-term). At a fixed offset the map is multiplication by the first binary letter to the site degree on the binary string, tensored with the injection of the nested multiplicity spaces. On the chart it is identity on the polynomial in the cluster coordinate and the same injection. The offset filtration is finite and respected by this map. This proves (10).

Let $\mathcal K_\infty$ be the Koszul complex of $\mathcal A$ on all $z_i$, and $\mathcal K_{<K}$ its version on $z_0,\ldots,z_{K-1}$ only. Take total complexes with each exterior variable in degree $-1$. At fixed site count $\mathcal K_\infty$ is the direct limit of the original double complexes. Contraction $\iota_i$ extracting the exterior coefficient of $y^i$ makes sense by taking $c\ge i$ in this limit. It is compatible with the transition map setting the first coordinate to one. On cohomology $\partial$ preserves the intersection of the kernels of $\iota_i$ for $i\ge K$, since $[\partial,\iota_i]=-(i+1)\iota_{i+1}$.

## 4. Removing the large exterior indices

On the affine chart a layer (2) consists of alternating polynomials in $j$ arguments $Y_i$ with coefficients in $\mathbb C[X]$, divisible by $\prod_i(Y_i-X)^K$. At each finite polynomial degree the original homogeneous degree bounds disappear as $c$ increases. Projection onto the $Y$ powers of degree at least $K$ gives an isomorphism
$$
  (Y-X)^K\mathbb C[X,Y]\ \longrightarrow\ \bigoplus_{i\ge K}\mathbb C[X]Y^i .
$$
Indeed division by the monic polynomial $(Y-X)^K$ uniquely supplies the missing powers below $K$. The isomorphism is homogeneous for total second degree. Taking exterior powers over $\mathbb C[X]$ identifies the contractions $\iota_i$, $i\ge K$, with ordinary exterior contractions. In a layer the joint kernel consists of the single $j=0$ term $\mathbb C[X]$ starting at site count $M$, weight $w$ and degree $d$. There $\partial$ acts as differentiation in $X$.

**Lemma 2.** Inclusion identifies $H(\mathcal K_{<K})$ with the joint kernel of $\iota_i$, $i\ge K$, on $H(\mathcal K_\infty)$. This space inherits a filtration with one copy of $\mathbb C[X]$ at $(M,w,d)$ per layer above. In particular $\partial$ is surjective at each site count and cohomological degree, and
$$
          (1-x)\operatorname{Hilb}_{x} H^d(\mathcal K_{<K})_M
                              =\sum_w b^d_{M,w}x^w.                           \tag{11}
$$
Here $\operatorname{Hilb}_x$ counts the second weights.

**Proof.** First remove one index $i\ge K$ from the full Koszul complex. On cohomology the differential $\iota_i$ is exact on each layer: wedge with $Y^i$ on the projected exterior algebra is a contracting homotopy. Thus it is exact on the filtered cohomology, and its kernel has the corresponding kernel filtration, by the long exact sequence or by lifting a cycle and correcting by a boundary. The filtrations here are finite along any fixed sum of site count and cohomological degree, since $m+v$ is that sum, there are finitely many shear degrees and the used orders form a subset of $1,\ldots,K-1$. Equivalently one can use the induced finite filtrations in the three adjacent positions of this exactness test.

Let $D$ be cohomology of the Koszul complex with that index omitted and $C$ cohomology with it present. The one-variable cone sequence, suppressing the shifts, reads
$$
               D\xrightarrow{z_i}D\xrightarrow{\alpha}C
                     \xrightarrow{\beta}D\xrightarrow{z_i}D .
$$
Contraction on $C$ is $\alpha\beta$ up to sign. Its image equals its kernel. Since $\operatorname{im}\alpha$ lies between them, $\alpha(\ker z_i)=\alpha(D)$. Thus $D=\ker z_i+z_iD$. Multiplication by $z_i$ gives $z_iD=z_i^2D$. Site counts are bounded below and $z_i$ adds a site, so $z_iD=0$. It follows that $\alpha$ identifies $D$ with $\ker\iota_i$.

The remaining contractions on $D$ are the restrictions of those on $C$. Their associated layers are the exterior algebras with the removed basis vector omitted. We may therefore remove any finite sequence of the high indices by the same argument. At fixed site count and second weight only finitely many indices can occur in any relevant complex, by the lower bound in Section 3. This proves the joint-kernel description, also for induced filtrations. The final inclusion commutes with $\partial$, since the initial segment $0,\ldots,K-1$ is stable under lowering. On each final quotient the translation derivative of $\mathbb C[X]$ is onto, so it is onto on the full filtered space. This proves (11). $\square$

## 5. A free complex on the remaining variables

Put $R=\mathbb C[z_0,\ldots,z_{K-1}]$ and $\mathfrak m=(z_0,\ldots,z_{K-1})$. We explain the use of a minimal free complex to avoid assuming equivariant splittings for translation.

**Lemma 3.** There is a bounded complex $\mathcal F$ of bigraded free $R$-modules representing $\mathcal A$ over $R$, with differential zero modulo $\mathfrak m$, and
$$
                  \mathcal F^d/\mathfrak m\mathcal F^d
                         \simeq H^d(\mathcal K_{<K}) .
$$
It carries an operator lifting $\partial$ on these quotients, satisfying (9) and commuting with the differential. The induced operator on each $\overline{\mathcal F}^d=\mathcal F^d/z_0\mathcal F^d$ is surjective at every site count.

**Proof.** Use the free complex with terms $R\otimes\bigwedge^j\langle z_0,\ldots,z_{K-1}\rangle\otimes\mathcal A^l$ in degree $l-j$, with the Koszul differential for the differences of the $z_i$ actions on the two outside factors and the differential of $\mathcal A$. It resolves $\mathcal A$ because the differences can be changed to independent polynomial variables by translating the first variables by the commuting operators on the last factor. Explicitly, substitution of $z_i$ plus the last-factor action in a polynomial in the first variables is invertible by the opposite substitution. This gives the ordinary polynomial Koszul complex as a complex of vector spaces with its augmentation. The diagonal translation operator acts on all three factors and commutes with the differential. Reduction modulo $\mathfrak m$ gives $\mathcal K_{<K}$ up to the exterior sign convention.

In the reduction choose a homogeneous basis of contractible pairs $u,du$ and representatives for a basis of cohomology. Lift the $u$ and the representatives, and take the actual differentials of the lifted $u$ as the other members of the pairs. This is a free basis, since the change of basis is invertible modulo $\mathfrak m$ and all nonconstant entries decrease the site count of the generator they multiply. The inverse thus terminates in each site count. The pairs form a contractible subcomplex that is a graded direct summand term by term. Its quotient is $\mathcal F$. A graded section of the quotient can be made into a chain section by correcting its differential defect using the contracting homotopy of the pairs. Indeed if $s$ is the section, $\Delta=ds-sd$ lands in the pairs, $d\Delta+\Delta d=0$, and $s-h\Delta$ is a chain section for their homotopy $h$.

Compose this chain section, the original translation operator and the quotient. This gives (9), and induces the natural translation on cohomology after reduction modulo $\mathfrak m$. Because $\partial z_0=0$ it descends modulo $z_0$. Filter $\overline{\mathcal F}^d$ by the site count of its free generators, in increasing order. On a quotient the operator is the sum of translation on the generator space and translation on $\mathbb C[z_1,\ldots,z_{K-1}]$ modulo $z_0$. The first is surjective by Lemma 2, and the second is locally nilpotent. The sum is surjective by successively taking a preimage on the first factor and correcting the error on the second, which terminates by nilpotence on each polynomial. This can be done homogeneously, raising second weight by one. The filtration is finite at fixed site count, so surjectivity passes to the full space. $\square$

## 6. The sign of the full sums

**Proof of Theorem 1.** By (10) and the long exact sequence for multiplication by $z_0$ on the free complex, $\overline{\mathcal F}$ is exact in all negative degrees. Let
$$
       Z=\operatorname{im}(\overline{\mathcal F}^{-1}
                                     \longrightarrow\overline{\mathcal F}^{0}).
$$
The negative part of the complex is a resolution of $Z$. Its translation is onto in each site count since $Z$ is a quotient of $\overline{\mathcal F}^{-1}$ with its operator from Lemma 3. Consequently
$$
 \begin{aligned}
 \operatorname{Hilb}_{x}(\ker(\partial:Z_n\to Z_n))
    &=(1-x)\operatorname{Hilb}_{x}(Z_n)\\
    &=(1-x)\sum_{d<0}(-1)^{d+1}
                          \operatorname{Hilb}_{x}(\overline{\mathcal F}^d_n).
 \end{aligned}                                                                 \tag{12}
$$
The first equality uses surjectivity from weight $i$ to weight $i-1$ for every $i$. By Lemmas 2 and 3, after weighting site count by $y$ and summing over $n$ the right side becomes
$$
         \sum_{d<0,M,w}(-1)^{d+1} b^d_{M,w}y^M x^w
                                     \prod_{i=1}^{K-1}(1-yx^i)^{-1}.
$$
In (3) the generating function of $P_n$ has the same expression with the product beginning at $i=0$, by counting multisets of $n-M$ integers between zero and $K-1$. This proves the identity
$$
             \boxed{P_n(x)-P_{n-1}(x)
                         =\operatorname{Hilb}_{x}(\ker(\partial|Z_n)).}         \tag{13}
$$
In particular $P_b-P_a$ is a sum of genuine Hilbert series. This proves the remaining inequality in (4). $\square$

Formula (13) uses no choice of ranks in a filtered spectral sequence. It does require the **actual** cohomology and its contraction-compatible filtration. An arbitrary list of layers with nonnegative multiplicities need not give a nonnegative $P_n-P_{n-1}$.

## 7. An example with both signs

Take $L=12$, $\nu=(5,4^9)$, $m=L$, $v=1$, $h=4$. The only internal pair has $h-v=3$ and $\rho=(4^{11})$. Its increment at $m=12$ is one. The representation on the sum-zero space of $\mathfrak S_{12}$ is the fourth determinant power and the preceding space has insufficient dimension. Before refinement this yields one order-one layer with starting degree one. Take $K=5$. Applying (6) gives one layer for each subset $D\subseteq\{1,2,3,4\}$, with
$$
         M=12+|D|,\qquad w=3+\sum_{i\in D}i,\qquad d=1-|D| .
$$
The pieces of $P_n$ with $|D|=3$ enter negatively. At $n=15$, coefficient $x^9$ in the increment $P_{15}-P_{14}$ from this block receives a negative unit from $D=\{1,2,3\}$.

For this one block the full signed answer can also be evaluated directly. Subtracting successive site counts removes the factor for zero. Expand the remaining product on parts $1,2,3,4$. For any underlying partition with at least two distinct sizes the choice of subset contributes its number of distinct sizes minus one, by the alternating binomial sum starting at two. The other partitions contribute zero. The coefficient just described in the combined increment is therefore the count at area six with exactly three positive parts at most four and this weight. The partitions $(4,1,1),(3,2,1),(2,2,2)$ give $1,2,0$. The combined coefficient is three. For $a=14,b=15,B=9$ this is the contribution from the full sums at $m=12$. Including every $m$ and the marked terms, the [ordinary calculation](ordinary.txt) gives the lower bound $5$ and actual difference $1417-346=1071$.

For more general $\nu$ different layers can interact, so this direct calculation for a split block no longer suffices. The proof of (13) uses the whole complex in that situation. In particular the [forced differential](../binary-interaction/Interaction.md#3-a-forced-rank-one-differential) still prohibits treating all initial pairs as independent.
