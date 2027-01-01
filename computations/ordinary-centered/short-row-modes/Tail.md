# Short rows in the positive-sign reverse comparison

Research draft, 1 January 2027. Work over the complex numbers. We use the [quantitative evaluation theorem](../symmetric-tensor-evaluation/Proof.md) and its Section 4. We adapt the [normalization on the ground variables](../reverse-growth/Seed.md) and the [multiplication of harmonic highest vectors](../harmonic-products/Algebra.md#2-a-product-inequality). This appendix supplies the short rows in the second case of [the main proof](Proof.md).

## 1. The assertion

Let $b=a+g>a$, $c=b+k>b$ even, $d=c-a=k+g\ge17$. Suppose as in the [common row comparison](../sparse-changes/Proof.md) that
$$
 \lambda=(c+\alpha_1,\ldots,c+\alpha_p,c^{a-p-r},c-\omega_r,\ldots,c-\omega_1),
 \qquad \beta=(c^g,\omega).
$$
Fix a cut $h$, with $h\ge3$ and $g+1\le h\le g+r$. Write $\theta=(\beta_{h+1},\ldots,\beta_{g+r})$, $H=p+r+g+d$. Allow empty $\alpha,\theta$ and give missing parts value zero. We assume throughout that the source multiplicity is nonzero.

Write $K,Z,Y$ for the three alphabets of dimensions $h,g+r-h,p$, with $K,Z$ considered in order as the full positive alphabet and $Y$ negative. In the symmetric algebra on
$$
     E_d=\bigoplus_{v\ge0}\operatorname{Sym}^{d+v}(K\oplus Z)
                               \otimes\operatorname{Sym}^vY
$$
a harmonic highest vector is a highest vector for both row groups killed by all summed contractions $\partial_{x_i}\partial_{y_j}$ and $\partial_{z_k}\partial_{y_j}$ acting by derivations on the algebra. Its ordinary algebra degree counts sites.

A trimming of a partition $\rho$ decreases some of the successive differences $\rho_i-\rho_{i+1}$, including the last difference to zero, preserving nonnegativity. Put
$$
      K_0=100H^2,\qquad Q=H^2(d+2K_0+1).
$$
Each changed difference must **remain** at least $Q+2$ after the decrease.

**Lemma.** Let $\theta',\alpha'$ be trimmings of $\theta,\alpha$ respectively, with the unchanged partitions allowed. Let $\nu$ be any partition of length at most $h$. Set $M=|\theta'|+|\alpha'|$. There is an absolute polynomial $P$ such that for every integer $L$ satisfying
$$
 \begin{split}
       hL+|\nu|+|\theta'|-|\alpha'|&\equiv0\pmod d,\\
       L&\ge P(H)(1+M+|\nu|),
 \end{split}                                                     \tag{1}
$$
there is a nonzero harmonic highest vector of type
$$
                 ((L+\nu_1,\ldots,L+\nu_h,\theta'),\alpha').
$$
Its number of sites is the first left-hand side in (1) divided by $d$.

The rank and the lengths of the short rows can thus grow without a rank-dependent exponential cost in the correction. The use of the actual source is important when the number of tiny parts exceeds the number of available linear letters.

## 2. Selecting few symmetric factors

First work abstractly with products of symmetric powers $\operatorname{Sym}^u Z\otimes\operatorname{Sym}^v Y$, called factors here. Some classes of identical factors may be required to transform trivially under their permutations. Start with a nonzero vector of isotypic pair $(\theta,\alpha)$ in such a product.

One can select at most $H^2$ whole factors carrying some pair of types $(\chi,\psi)$ with
$$
    \chi\subseteq\theta,\quad\psi\subseteq\alpha,\quad
    \theta_i-\chi_i,\ \alpha_j-\psi_j\ \in\{0,2,3,\ldots\}              \tag{2}
$$
for every part. The selected identical factors still obey their permutation conditions.

Indeed embed the product in two tensor powers. Order the individual tensor positions in each power with selected factors first. Initially select none. Maintain a nonzero isotypic projection on the selected positions, writing its types as $\chi,\psi$. We claim that for any cell $C$ addable to $\chi$ in $\theta$, one may select one more factor so that the new selected types contain $\chi+C,\psi$. An identical claim holds for the other alphabet.

Use Schur–Weyl duality and the orthogonal Young basis of $[\theta]$. The projected vector has tableaux of initial shape $\chi$ on the selected positions. In this space the span of the tableaux with next cell $C$, under all permutations of the remaining positions, is the entire space. Indeed, fix any initial tableau of shape $\chi$. The completions are standard skew tableaux on $\theta/\chi$. They form a connected graph under allowed adjacent swaps, since linear extensions of a finite partial order are connected by swapping adjacent incomparable elements. In particular one may bring the minimal cell $C$ to the front. Young's adjacent-transposition formula has a nonzero coefficient on the swapped tableau whenever that tableau is standard. This proves the span assertion for every initial tableau. The other factors and the other alphabet are mere multiplicity spaces in this argument.

Consequently some ordering of the remaining positions has nonzero projection onto next cell $C$. Keep its first position and reorder the others so the entire factor containing it comes next, doing likewise in the other alphabet. These reorderings do not affect the indicated projection. Projecting further on the two enlarged initial segments gives some extending pair with nonzero image. The corresponding enlarged segment projection was already nonzero on the *original* vector, since the nested isotypic projections commute. It therefore retains the required permutations within all selected classes. In particular this step does not replace an actual symmetric power by a larger tensor product.

If $\theta_i-\chi_i=1$, fill this last cell of row $i$ by forcing the next required cell in its column, starting from above it if needed. Every such next cell is addable, since the missing column index is precisely $\chi_i+1$ before filling row $i$. After at most $H$ steps row $i$ is saturated and remains saturated. Treat the other alphabet the same way. There are at most $H$ rows, proving (2).

## 3. Filling rows of width at least two

For any alphabet $Z$, the algebra on four copies of $\operatorname{Sym}^2 Z$ and one copy of $Z$ contains every partition $\rho$ all of whose nonzero parts are at least two.

To prove this let $j=\ell(\rho)>0$ and $\mu_i=2\lfloor(\rho_i-2)/2\rfloor$. The even partition $\mu$ occurs on one symmetric matrix by products of initial principal determinants. The sorted row lengths of $\rho/\mu$ form the partition $\xi=(3^k,2^{j-k})$, for some $0\le k\le j$, and
$$
                         c^\rho_{\mu,\xi}>0.                         \tag{3}
$$
For any skew shape its sorted column lengths give a conjugate constituent by filling each column downwards with $1,2,\ldots$. The filling is semistandard with lattice reading word. Conjugating all three partitions proves the sorted-row assertion used here.

To obtain $\xi$, take the three other symmetric matrices $A,B,C$ on the first $j$ rows and put
$$
                  D=B A^{-1} C-C A^{-1} B .
$$
Use $\det A$ times the Pfaffian of the initial $k$-by-$k$ skew matrix from $D$. If $k$ is odd, border the skew matrix by the first $k$ entries of the vector and their negatives, with zero diagonal. Use Pfaffian one at $k=0$. This has the required highest type by simultaneous congruence, since the leading submatrices transform by congruence under the highest triangular group. It is a polynomial. Expand along the extra vector if present. For $D=M-M^{\mathsf t}$ every Pfaffian minor is a linear combination with signs of minors of $M$ obtained by splitting its indices in half, by expanding the exterior power of the underlying alternating form. With $M=B A^{-1} C$ the minors have denominator at most $\det A$ by Cauchy–Binet and complementary minors. Finally it is nonzero, since at $A=I$ and a diagonal $B$ with distinct entries, $D$ ranges over all alternating matrices as $C$ varies. The first and remaining matrix alphabets are disjoint, so (3) finishes the proof.

## 4. Recovering the short types with few modes

A mode on $Z,Y$ of bidegree $(u,v)$ means a copy of $\operatorname{Sym}^u Z\otimes\operatorname{Sym}^v Y$. On the target side use the symmetric algebra of the modes with $u+v>0$, $0\le u\le d+v$, and multiplicities
$$
 N_{uv}=\dim\operatorname{Sym}^{d+v-u} K
       -h\mathbf1_{(u,v)\in\{(1,0),(0,1)\}}-\mathbf1_{(u,v)=(1,1)}. \tag{4}
$$

By the determinant twist, dualizing the resulting rational weight, the nonzero source supplies type $(\omega,\alpha)$ in the symmetric algebra of modes at site difference $k$ with positive alphabet $\mathbb C^{h-g}\oplus Z$. Indeed the determinant changes the permutation character by $\operatorname{sgn}^c=1$, and the Cartan summand embeds in the mixed product, as in [the site character argument](../sparse-changes/Proof.md#2-removing-the-incidence-equations). Ignore the first $h-g$ rows of the positive highest condition. Taking a nonzero coefficient in the pure first-row-alphabet variables, and splitting the other modes by monomials on those rows, gives type $(\theta,\alpha)$ in the symmetric algebra on modes with
$$
    0\le u\le k+v,\quad u+v>0,\qquad
    M_{uv}=\dim\operatorname{Sym}^{k+v-u}\mathbb C^{h-g} .             \tag{5}
$$
The extraction is valid since the two short row groups act only on the displayed modes.

We claim that (4) affords type $(\theta',\alpha')$. For all bidegrees in (5), $N_{uv}\ge M_{uv}$. There are at least four surplus copies for $(2,0),(0,2)$ and one for $(1,0),(0,1)$, including when these degrees are absent from (5). Indeed multiply the monomials in (5) by the last core letter to power $g$. This leaves unused every monomial in the first $h-1$ letters. For the bidegrees where a subtraction or surplus is needed, $d+v-u\ge15$, so there are at least $1+15(h-2)\ge h+4$ such monomials.

Take a nonzero component of type $(\theta,\alpha)$ with fixed counts at each copy in (5). For $v<K_0$ retain the prescribed symmetric powers. For every individual factor with $v\ge K_0$, forget permutation conditions and polarize it into factors with $K_0\le v'\le2K_0$, $0\le u'\le k+v'$, preserving both totals. This gives an embedding by the Cartan inclusion for symmetric powers. The splitting is possible by first splitting $v$ and then allocating $u$ within the bounds.

Apply §2. The selected pair $\chi,\psi$ has each size at most $Q$. It occurs in the target algebra while leaving the indicated surplus copies free. For the selected small factors this follows from $N_{uv}\ge M_{uv}$ and their actual symmetric powers. Each selected large chunk can be split once more into two factors with distinct positive $v_1,v_2$ summing to its $v'$, avoiding all second degrees of selected small factors and both degrees already used for earlier chunks. There are at most $2H^2$ forbidden degrees at a step and $v'\ge100H^2$. Divide $u'$ into $u_i\le k+v_i$ correspondingly. Use the Cartan inclusion and place each resulting factor in its own available mode from (5) inside (4). This explains the intermediate polarization even when the original site degrees are unbounded.

The row differences in (2) are still zero or at least two after replacing $\theta,\alpha$ by $\theta',\alpha'$. A row that decreased still has length at least $Q+2$. Thus the skew shapes $\theta'/\chi,\alpha'/\psi$ have sorted row lengths covered by §3, separately in the unused pure modes on $Z$ and $Y$. The two Littlewood–Richardson inclusions give the claimed occurrence in (4). Its ordinary algebra degree is at most $M$ since all modes have positive total degree.

## 5. Clearing the equations at polynomial cost

Here are details of the ground slice with the degree bound needed in (1). Work in the finite collection of all modes with $u+v\le M+2$, including ground $(0,0)$. Write the generators as products of letters $x,z,y$ in $K,Z,Y$. Extend the following single-site operators by derivations to the symmetric algebra.
$$
  A_{ik}=x_i\partial_{z_k},\qquad
  B_{ij}=\partial_{x_i}\partial_{y_j},\qquad
  C_{kj}=\partial_{z_k}\partial_{y_j}.
$$
All kill the ground and strictly lower $u+v$. Their only nonzero brackets up to order are $[B_{ij},A_{lk}]=\delta_{il} C_{kj}$. The generated unipotent group therefore admits ordered exponential parameters in the three families. It preserves the indicated finite collection. On the dual the point transformations are computed by evaluating these ordered exponentials of the generators.

At a dual point denote the ground by $F\in(\operatorname{Sym}^d K)^*$. Normalize the following dual coordinates to zero.
* For each $k$ use $x_i^{d-1}z_k$ for all $1\le i\le h$. The $A$ parameters give translations with matrix $(F(x_i^{d-1}x_l))_{i,l}$.
* For each $j$ use $x_i^{d+1}y_j$ for all $1\le i\le h$. The $B$ parameters give the diagonal translation matrix with entries $(d+1)F(x_i^d)$.
* For each $k,j$ use $x_1^d z_k y_j$. After the first two normalizations the $C$ translation factor is $F(x_1^d)$.

The product $D(F)$ of the two determinants and the last factor is nonzero at the Fermat point, where the functional is one on pure powers and zero on all other monomials. On $D\ne0$ the parameters giving normalization are unique, so the normalized point is invariant under the unipotent group. Normalization is equivariant under the two short row groups by the common choices for every short index. The $A$ and $B$ parameters have respective determinant denominators, and the $C$ formulas use at most one parameter of each earlier kind per term before dividing by $F(x_1^d)$. Thus all parameters have common denominator $D$ of degree $2h+1$ and are homogeneous of degree zero in the input point. On a mode $(u,v)$ the ordered exponential uses products of at most $u+v$ parameters.

The normalized free nonground generators have exactly the multiplicities (4), with no relations because the normalized affine fibers at fixed $F$ are unrestricted in the remaining coordinates. Pull back a homogeneous nonzero highest polynomial supplied by §4 and multiply by $D^M$. The result is a nonzero polynomial killed by all $A,B,C$ and highest for the two short groups with types $\theta',\alpha'$. Its site count $m_0$ is at most $(2h+2)M$. This remains valid for $M=0$ using the constant polynomial.

## 6. Restoring the core

The simultaneous kernel with the indicated short highest conditions is stable under $\operatorname{GL}(K)$. Choose an irreducible copy of type $\xi$ in it. Put
$$
        u=|\xi|=dm_0-|\theta'|+|\alpha'|,\qquad
        m_1=(hL+|\nu|-u)/d,\quad j=L-\xi_1,\quad
        \ell=h\xi_1+|\nu|-u .
$$
Here a missing first part is zero. By (1), $m_1$ is integral. For $P$ sufficiently large,

$$
       j\ge0,\qquad L\ge\theta'_1,\qquad
       m_1\ge (B(h,d)+h)(1+\ell),
$$
where $B$ is the explicit polynomial $(16(h+d))^{16}$ of the evaluation theorem. For instance one may take
$P(H)=100(H+1)^5(1+(16H)^{16})$, since $u\le3(H+1)^2 M$ and $\ell\le3(H+1)^3 M+|\nu|$.

The skew shape $(\xi_1^h)+\nu$ minus $\xi$ has size $\ell$. Choose any Schur constituent of type $\mu$ of this skew shape. By the evaluation theorem on $K^*$, embeddings of
$\det^j\otimes\mathbf S_\mu K$ in $\operatorname{Sym}^{m_1}(\operatorname{Sym}^d K)$ can be chosen with evaluations spanning the entire dual at a generic ground point. Indeed $dm_1=hj+\ell$, and one may project the tensor power maps to the specified Schur summand.

Take the nonzero inclusion of $\mathbf S_{(L^h)+\nu}K$ into the product of $\mathbf S_\xi K$ and $\det^j\otimes\mathbf S_\mu K$ from the Littlewood–Richardson rule. Multiply on our chosen copy of the former factor $\mathbf S_\xi K$ by each ground embedding of the latter factor. At least one result on the included type is nonzero. Otherwise at every generic point the evaluation of the $\xi$ copy would contract this inclusion to zero against every value of the second factor. The map by this contraction on $(\mathbf S_\xi K)^*$ is injective by irreducibility and nonzero inclusion. This contradicts the nonzero $\xi$ copy. This generic-point argument is unchanged by the presence of nonground variables.

The ground factors have zero contractions and are killed by $A$. Every equation used above is a derivation, so taking the core highest line gives the required harmonic vector, with all cross raising equations imposed. This proves the lemma.

## 7. Restoring arbitrary positive tail lengths

One convenient consequence keeps $\alpha$ intact. Suppose $h$ and the original $\beta,\alpha$ are fixed as above. For each tail gap at position $i$, let $j=h+i$. If the gap is at least
$$
                    Q+2+d+d \lceil B(j,d)\rceil ,
$$
reduce it to the unique value in $[Q+2,Q+2+d)$ of the same residue modulo $d$. Otherwise leave it intact. The resulting $\theta'$ has polynomial size in $H$. Every removed strip at position $i$ has width $W_i$ divisible by $d$. Its rectangle $(W_i^j)$ is supplied by the evaluation theorem at rank $j$ and degree $jW_i/d$, using $\ell=0$. Regard it on the full positive alphabet by taking the first $j$ letters. It is harmonic as there is no $Y$.

For $i<h$ choose $\nu_i-\nu_{i+1}$ equal to the least nonnegative residue of $\beta_i-\beta_{i+1}$ modulo $d$, and let $\nu_h$ be the residue of $\beta_h$. Thus $|\nu|\le h^2d$. Take $L$ the least multiple of $d$ above the bound (1) with $M=|\theta'|+|\alpha|$. The congruence follows from $|\beta|-|\alpha|=bd$. The lemma and multiplication by the rectangles give a harmonic highest vector of type
$$
            ((R+\nu_1,\ldots,R+\nu_h,\theta),\alpha),
       \qquad R=L+\theta_1-\theta'_1
                  \le\theta_1+(16H)^{41}(1+|\alpha|).
$$

For this last bound, $Q\le202 H^4$, so every retained gap in $\theta'$ is at most $2H(16H)^{16}$. Thus $|\theta'|\le2H^3(16H)^{16}$. Substitute the displayed $P$ and allow a further $d$ for rounding.

Consequently whenever $\sigma_i=\beta_i-R-\nu_i$ for $1\le i\le h$ are nonnegative, they form a partition by the choice of the successive differences of $\nu$. Multiplication by the nonzero harmonic vector embeds the entire highest space of type $\sigma$ in the core ground algebra. The total number of sites becomes $b$ by the weight equation. The [harmonic realization](../harmonic-products/Algebra.md#1-harmonic-realization) and the dualized determinant twist give
$$
                       T\ \ge\ [s_\sigma] h_{|\sigma|/d}[h_d].       \tag{6}
$$
For example if $H=a^{o(1)}$, $|\alpha|\le a^{.8}$ and $\beta_h-\beta_{h+1}\ge a^{.85}$, the smallest core part in (6) is at least $(1-o(1))a^{.85}$.

More generally one may trim $\alpha$ in the lemma, leave a residual negative partition $\alpha-\alpha'$ for a later mixed product, and omit some or all of the added rectangles if a later mixed product is to supply those tail strips instead. In this use one must still check the congruence in (1), which holds when the trimmed gaps have been reduced by multiples of $d$ and the residues above are used. The mixed products remain injective under multiplication by the chosen highest vector since the entire algebra is a domain. No comparison of source and target counts is asserted by (6) alone.
