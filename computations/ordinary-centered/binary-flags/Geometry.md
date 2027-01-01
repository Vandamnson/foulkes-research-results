# The binary complete intersection and canonical lifting

Use the notation of [Flags](Proof.md) and [Paired](Paired.md). Let $Q_i=x_0^{a-i}y^i$ in the degree-one piece of $T$, and use the same letters for their images in $S$. Thus in $S$ these are nonzero scalar multiples of the coefficients of $\prod_{l=1}^a(x_l+t y_l)$. Write $J_j=(Q_0,\ldots,Q_{j-1})$ and $\Phi:T\to S$ for restriction to products of linear forms. Write $U$ for the upper triangular unipotent group. All representations are in characteristic zero.

## 1. The source quotient

**Proposition 1.** If $1\le j\le a$, $b\ge j$, $\lambda=(A,B,\nu)$ is a partition and
$$
 m=A-B\ge M_j-1,\qquad B-\nu_1\ge c_j-1,\qquad b\ge\nu_1+j-1,        \tag{1}
$$
then
$$
   F_j^X(b,B)=\dim ((X/J_j)_b^U)_\lambda,\qquad X=S,T.
$$
Every highest vector on the right lifts to a highest vector in $X_b$. In particular both dimensions are nonnegative, without imposing a bound on $x=B-jb$.

The argument for $T$ is Proposition 1 of Flags. For $S$, take the Koszul complex of the $j$ coefficients, first before taking site invariants. Use the degree-$b$ diagonal grading, so the term in exterior degree $s$ has site degrees $b-s$. Split the complex by transverse degrees $d_l$ at the individual sites. For $d_l\le \nu_1$ at every site, the remaining binary complex is the complex of global sections on $(\mathbb P^1)^a$ of the Koszul complex twisted by $\mathcal O(b-d_1,\ldots,b-d_a)$. The transverse factors $\bigotimes_l\operatorname{Sym}^{d_l}Y$ are unchanged.

On that product of projective lines, the zero locus of the $j$ coefficients has underlying set given by at least $j$ of the $x_l$ being zero. Indeed a polynomial $\prod_l(x_l+t y_l)$ has vanishing order at least $j$ at zero exactly in this case. The locus is a union of coordinate subvarieties of codimension $j$. The ambient variety is smooth and the $j$ equations therefore cut out a complete intersection. In particular the sheaf Koszul complex is a resolution, including the nonreduced structure. Every term has degrees $b-d_l-s\ge-1$, so has zero higher cohomology by the cohomology of $\mathbb P^1$ and Künneth. Global sections are consequently exact in positive Koszul degrees, and the cokernel in degree zero is the space of sections on the intersection.

The omitted degree profiles have some $d_l>\nu_1$. Their transverse representations have only types of width greater than $\nu_1$, by Pieri. Thus every positive Koszul homology group has only such types, also after taking site invariants, which is exact.

To see why this is sufficient for highest lifting, use the upper triangular parabolic with Levi $L=\mathrm{GL}_1\times\mathrm{GL}_1\times\mathrm{GL}(Y)$ and nilradical $\mathfrak u$. Take its Lie algebra cochains on the Koszul complex and retain the $L$-type $(A,B,\nu)$. This is an exact extraction of a multiplicity space. Taking Koszul homology first, all positive Koszul degrees disappear in this type, since $\mathfrak u^*$ is polynomial in $Y$ and tensoring cannot decrease transverse width. The total degree zero is therefore the desired highest space in the quotient.

Taking Lie algebra cohomology first, filter the exterior factors by their upper triangular weights as in Flags. The needed $L$-labels have the form
$$
         (A-as+d,B-d,\nu),\qquad |I|=s,\quad d=\sum_{i\in I}i ,
         \quad I\subseteq\{0,\ldots,j-1\}.
$$
Each simple gap is at least $-1$. By the parabolic version of [Kostant's theorem](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/05B04F7EE47628E3EFFD49B04DD152AA/S0010437X0200074Xa.pdf/div-class-title-local-intersection-cohomology-of-baily-borel-compactifications-div.pdf#page=11), positive cohomology has $L$-highest weights $w(\gamma+\rho)-\rho$ with $w$ a nonidentity permutation and $\gamma$ a highest weight in $S_{b-s}$. Each such weight has a simple gap at most $-2$. Thus only cohomological degree zero remains. The resulting complex of highest spaces computes the desired quotient in degree zero, with zero homology in negative total degrees because of the first computation. This gives lifting and the asserted alternating sum. $\square$

The same proof permits a singular output label if all of (1) still hold. At a second gap of $-1$ these assumptions force $j=1$, so the only shifted second gap is itself $-1$. The resulting highest space vanishes.

## 2. Restriction to two centered groups

Assume $j<a$. Let the first group consist of $j$ sites with coordinates $(r_i,1,v_i)$ and the second of $a-j$ sites with coordinates $(1,s_i,w_i)$. Here $v_i,w_i$ are transverse vectors. Impose
$$
 e_l(r_1,\ldots,r_j)=0\ (1\le l\le j),\qquad
 \sum v_i=0,\quad\sum s_i=0,\quad\sum w_i=0 ,
                                                               \tag{2}
$$
where each sum runs over its own group. Use both permutation groups of sites. Assign scalar powers $-1,-1,1,0$ to $r,v,s,w$, respectively, and let the transverse letters act in the two vector alphabets. The ring of this slice has character
$$
                         Z_j\mathcal I_{a-j}(Y+z).
$$

**Proposition 2.** Under (1) restriction of highest vectors is an injection
$$
 ((S/J_j)_b^U)_\lambda
       \longrightarrow \left(Z_j\mathcal I_{a-j}(Y+z)\right)_{x,\nu},
                  \qquad x=B-jb,                                  \tag{3}
$$
where the right side means the transverse highest space in the indicated scalar degree. Hence
$$
            0\le F_j^S(b,B)\le [z^x s_\nu]Z_j\mathcal I_{a-j}(Y+z).
$$

By the proof of Proposition 1 every relevant site profile gives actual sections on the complete intersection. It suffices to test such sections on the open subsets where $y_i\ne0$ at $j$ chosen sites and $x_i\ne0$ at all other sites. These subsets contain the generic points of every irreducible component. A complete intersection in a smooth ambient variety is Cohen–Macaulay and has no embedded associated points, so a section of a line bundle vanishing on this union is zero. Symmetry allows us to use one choice of the $j$ sites.

Normalize the nonzero coordinates to one, carrying the transverse coordinates with them by homogeneity. The defining equations on this chart are exactly $e_l(r)=0$ for $1\le l\le j$. Indeed the factor $\prod(1+t s_i)$ is a unit modulo $t^j$. The remaining mean conditions of (2) can be imposed by the unipotent action. First send $y$ to $y+c x_0$ to center the $s_i$. In the first group redivide by $1+c r_i$, which are units with product one by the elementary relations. This does not change the value of the section. Next send each transverse letter to itself plus a combination of $x_0,y$. Since both scalar means are zero, the two coefficients center the two vector groups independently. These substitutions are valid over the coordinate ring with nilpotents, as the invariance identities are polynomial identities in the shear parameters. Finally scaling the $y$ row and renormalizing the first $j$ sites shows that the residual scalar power is $B-jb$. This proves (3). $\square$

## 3. A surjective canonical restriction

**Theorem 3.** Assume (1), $j<a$, and either of the following numerical hypotheses.

* The stability bound $b\ge x+\Omega_j(\nu)$ of Flags holds.
* One has $a\ge2j+3$ and the bound (1) of Paired holds.

Then the composition
$$
 ((T/J_j)_b^U)_\lambda
    \xrightarrow{\ \bar\Phi\ }((S/J_j)_b^U)_\lambda
    \longrightarrow\left(Z_j\mathcal I_{a-j}(Y+z)\right)_{x,\nu}
                                                               \tag{4}
$$
is onto. Consequently the first arrow is surjective and the second is bijective.

Rescale the degree-one identification by $\binom aj$ so $u=Q_j$ evaluates to one. This changes the degree-$b$ map by one nonzero scalar. The product of linear forms evaluated on the slice can be written
$$
 \begin{aligned}
  &\prod_{i\le j}(t+r_i+V\cdot v_i)
        = t^j+\sum_{\ell=2}^j\sum_{q=1}^\ell
                        t^{j-\ell} E_{\ell,q}(V),\\
  &\prod_{i>j}(1+t s_i+V\cdot w_i)
        =1+\sum_{2\le d+q\le a-j} t^d H_{d,q}(V).
 \end{aligned}
$$
Here $V$ is a tuple of auxiliary scalar variables, subscripts give their total degree in the second index, and the two sums reflect (2). The polarized coefficients of the first family generate the first ring in (3), and those of the second family generate the second ring. This is the polarized Newton identities argument of Flags, using elementary rather than power sum generators.

Filter the space at $(x,\nu)$ by products in these generators. Give priority to greater total number of factors, and at equal total number to greater number of first-group factors. This decreasing filtration terminates. Every first-group factor uses at least one transverse letter, their total negative power $s$ is at most $p+c_j$ in the quotient, and the second-group factors have total ordinary degree at most $x+s+p$. In each step take the span of products at or beyond that step. This definition permits relations among the generators.

**The stable range.** In the polynomial ring $T/J_j$ set
$$
 u=Q_j=1,\qquad Q_{j+1}=0,\qquad A_{j-1,1}=A_{j,1}=0 ,
$$
using the polarized notation of Paired. Restriction of homogeneous highest vectors of degree $b$ to this affine space is injective. Indeed on the dense open set $u\ne0$ use scalar multiplication to set $u=1$. The shear $y\mapsto y+c x_0$ then changes $Q_{j+1}$ by $(j+1)c$ and fixes $u$. Once $Q_{j+1}=0$, the two shears adding $x_0,y$ to each transverse letter can kill the two remaining indicated frame coefficients independently. All other coefficients are free. Their scalar powers are $i-j$ on $A_{i,r}$, since rescaling $y$ requires renormalizing $u$. Hence their alphabet is exactly $\mathcal A_j$ of Flags. The target calculation of Theorem 4 of Flags identifies the dimension of the highest space with the full coefficient of $\mathcal S[\mathcal A_j]$ under the stability bound. Thus the restriction onto that coefficient is surjective as well.

Return to the product of the two groups in (2). Its $u$ and $Q_{j+1}$ already have the prescribed values. The two remaining frame coefficients vanish modulo products of two generators, so centering them by the two shears changes each of the other coefficients by terms that are zero modulo products of two generators. Every generator $E_{\ell,q}$ or $H_{d,q}$ therefore lifts to a free coefficient modulo products of two generators. By descending through the finite filtration by total number of factors, every coefficient in the right side of (4) lifts. The map preserves the scalar power and the transverse group action, so highest spaces pass onto highest spaces by complete reducibility. This proves the theorem in the stable range. This argument uses only the target computation in Flags and gives an alternative proof of its source stabilization.

**The paired range.** Here we use the finer filtration including the number of first-group factors.

Evaluate the lifts from Sections 2–4 of Paired on the slice. One has $u=1$, $P_1=0$. Modulo products of two generators, $A_{j-\ell,q}$ for $\ell\ge2$ gives a nonzero scalar times $E_{\ell,q}$ when $1\le q\le\ell$, and $A_{j+d,q}$ for $d\ge0$ gives a nonzero scalar times $H_{d,q}$ when $2\le d+q\le a-j$. The scalars account for polarization. The two frame coefficients involving $A_{j-1,1},A_{j,1}$ are zero modulo products of two generators. Thus the frame substitution and the unpaired contractions preserve the stated first terms.

For a paired contraction the central assignment of indices gives its prescribed product of second-group generators. Every other surviving assignment of the same total factor count has at least one first-group generator. Indeed in a pair centered at $j$ an off-center assignment has a smaller index. An index $j-1$ gives zero to first order. In a pair centered at $j+1$ on transverse singletons, index $j$ also gives zero to first order. In the pair with intended indices $j,j+1$ the reversed assignment has the singleton at $j$ and gives zero to first order. Thus in all cases the unwanted terms are deeper in the filtration. The scalar coefficients of the prescribed terms are nonzero and unchanged by averaging among equal factors.

The cost bound of Paired applies componentwise to each contributing product, since the first group has height at most $j-1$ and scalar coinvariant degree at most $c_j$. The vectors obtained after multiplying by $u^b$ are actual highest vectors in the quotient, and multiplication does not change their evaluations on the slice. Applying the transverse highest projection is compatible with each filtration step by complete reducibility. The preceding leading terms therefore span every successive quotient. Descending through the finite filtration gives surjectivity of (4). By Proposition 2 the second arrow is injective, proving both claims. $\square$

## 4. A recurrence for the canonical rank defect

Write $H_X(b,B)$ for the highest space in $X_b$ at $\lambda$ and
$$
            N_b(B)=\operatorname{coker}(\Phi:H_T(b,B)\to H_S(b,B)).
$$
Use $L_0=Q_0$ and the operators $L_i$ from [the binary raising operators](../centered-raising/Proof.md). They commute with $\Phi$ and induce maps on these cokernels.

Under (1), for $X=S,T$ one has
$$
 \ker\left(H_X(b,B)\longrightarrow ((X/J_j)_b^U)_\lambda\right)
      =\sum_{i=0}^{j-1} L_i H_X(b-1,B-i).                         \tag{5}
$$
To prove this, pass from $J_i$ to $J_{i+1}$ one generator at a time. Multiplication by $Q_i$ from the preceding quotient of degree $b-1$ is injective in the required transverse type. For $T$ this is regularity. For $S$, the proof in Section 1 realizes both spaces on the binary intersection at level $i$, and the next coefficient is regular there since the locus cut by the first $i+1$ has codimension $i+1$. In applying this to the source degree $b-1$, the width condition is $b-1\ge\nu_1+i-1$, which follows from (1). At $i=0$ it is ordinary multiplication in a domain.

The preceding highest quotient at $(b-1,B-i)$ lifts to highest vectors by Proposition 1. Indeed for $i\ge1$ the first gap is $m'=m-a+2i\ge M_i-1$, and $B-i-\nu_1\ge c_i-1$. In the singular second-gap case it is zero by the same cohomology calculation. Modulo $J_i$ the operator $L_i$ is multiplication by $a^{\underline i}(m')^{\underline i}Q_i$, a nonzero multiple for a legal predecessor since $m'\ge i$ when $j\ge2$ and $a\ge2$. Its image is contained in the kernel of the next quotient. This kernel has dimension $F_i^X(b-1,B-i)$ by the difference formula and surjectivity of highest lifting. Hence the images fill each kernel, and (5) follows.

By (5), in the range of Theorem 3,
$$
             \boxed{\quad N_b(B)=\sum_{i=0}^{j-1}L_iN_{b-1}(B-i).\quad}           \tag{6}
$$
For $j=1$ the defect cannot increase at the indicated step. For $j=3$ the generators in (6) are $Q_0,L_1,L_2$. The equality is a statement about images in the cokernel. Injectivity of $L_2$ separately on the two highest spaces does not imply injectivity on the cokernel.
