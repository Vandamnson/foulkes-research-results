# A uniform increment at odd width in the ordinary Foulkes comparison

Research draft of 23 December 2026. The proposed proof and its earlier inputs await independent review. We work in characteristic zero.

## 1. A common bound at both parities

For $1\le a\le b$ and $\lambda\vdash ab$ put
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 M=\sum_i(\lambda_i-b)_+ .
$$
Here $M$ counts the boxes moved from $(b^a)$. We may suppose $\ell(\lambda)\le a$ by Pieri and pad with zeros. For $2\le a<b$ write
$$
 q=b-a,\qquad d=q+1,\qquad c=b+1,\qquad e=\lambda_a .
$$
Delete the bottom row and take the two tail diagrams
$$
 \sigma=(c-\lambda_{a-1},\ldots,c-\lambda_1)_+,\qquad
 \theta=(\lambda_1-c,\ldots,\lambda_{a-1}-c)_+
$$
using positive parts only. Put $h=|\sigma|$, $v=|\theta|$, and
$$
                         w=h+v=\sum_{i<a}|\lambda_i-c| .
$$
Thus $e+v-h=d$.

**Theorem 1.** Suppose $2\le a<b$ with $b$ odd. Then
$$
           \boxed{\qquad b\ge 8w+10^4d^6
                            \quad\Longrightarrow\quad S\le T .\qquad} \tag{1}
$$

**Corollary 2.** Uniformly for $1\le a\le b$,
$$
 \begin{array}{lll}
 b\ge\exp(1800),\ b\text{ odd}, & M\le 1.02b &\Longrightarrow\quad S\le T,\\
 b\ge\exp(30000),\ \text{either parity}, & M\le (1+10^{-9})b
                                            &\Longrightarrow\quad S\le T .
 \end{array}                                                         \tag{2}
$$
The onsets in (2) are explicit and impractically large. The result leaves open the unrestricted ordinary conjecture.

The [previous odd-width estimate](../odd-spread/Spread.md#1-statement) included $32d(\sigma_1+\theta_1)$ in the required lower bound on $b$. The bound here removes both terms, at the expense of a larger additive function of the gap. For fixed gap a linear increment was already available. The main point in (2) is that the fraction does not shrink with the gap.

There are two different operations in the proof. We correct contractions direction by direction using ordered matchings. For the shears we take a polynomial in ground modes of determinant type, and extend one alternating tensor for each occurrence of a deficit letter. The ground factors can be shared by the alternating tensors. A bound on the quadratic Casimir then shows that projecting the lift keeps all the inputs.

**Deduction of the corollary.** The [uniform even-width result](../colored-twos/Labels.md#1-a-fixed-fraction-of-a-second-row) supplies the even case. Assume $b$ odd, $M\le1.02b$ and $y=\log b\ge1800$. Equality holds if $a=b$ or $a=1$. We may take $a>\sqrt b$ by [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex).

When $q\ge2\exp(280)y$, apply [the two order bounds](../orbit-orders/Orders.md#1-two-bounds). If $q\ge b/4$ then $q(ab-M)\ge b^2(a-2)/4\ge\exp(280)b^2y^2$. Otherwise $a>3b/4$ and $\min(b,\lambda_{\lfloor b/2\rfloor+1})\ge b-8$, by summing the deficits of at least $b/4$ rows. Thus $q\min(b,\lambda_{\lfloor b/2\rfloor+1})\ge\exp(280)by$.

Take $q<2\exp(280)y$ and assume $S>0$. By [the disjoint transfer comparison](../disjoint-transfer/Surplus.md) we may take $e<13q<b$. For $K=\lfloor b/50\rfloor$ the [exterior count](../rectangle-window/Comparison.md#8-odd-width-and-a-change-of-reference) gives
$$
                           w\le6K+43q+4 .
$$
Indeed, at reference $b$ an alternating monomial has at most one empty site and at least $2a-2-M$ degree-one sites. At most $M-b+e$ of these can use a deficit letter other than the first. The rest must use distinct excess letters. Subtracting the number of excess letters from $M$ gives $v\le3K+15q+2$, and $w=2v+e-d$ gives the bound. Now $8\cdot6K\le0.96b$ and
$$
  8(43q+4)+10^4d^6
         \le 8(86\exp(280)y+4)+10^4(3\exp(280)y)^6 < 0.04b .
$$
The last inequality and $(\sqrt b-2)/4\ge\exp(280)y^2$ follow by substitution at $y=1800$ and monotonicity of the polynomial to exponential ratios. This proves (2) by (1). $\square$

## 2. A polynomial model and the input space

We use the [symmetric slice at reference $c$](../odd-spread/Spread.md#2-the-slice-at-reference-b-plus-one). The core has $D=1$ letter in the source and $D=d$ letters in the target. The tails $Z,X$ have types $\sigma,\theta$ respectively. A mode is one polynomial generator
$$
 [p(x)Z^\eta X^\nu],\qquad s=|\eta|,\quad t=|\nu|,\quad
                              \deg p=D+t-s ,
$$
with linearity inside brackets. The number of brackets in a product is its site degree, $a$ or $b$ in the two problems. Besides the separate highest conditions take the common kernel of the derivations induced inside each bracket by
$$
        A_{ij}=x_i\partial_{Z_j},\qquad
        B_{il}=\partial_{x_i}\partial_{X_l},\qquad
        C_{jl}=\partial_{Z_j}\partial_{X_l}.                          \tag{3}
$$
Ground modes have $(s,t)=(0,0)$. The source core weight is $c-e$. In the target take $H=\mathbb C^d$ for the core. The desired core type $(c^{d-1},c-e)$ is equivalent to taking $\det^c$ in the combined action with an auxiliary $S^eH$, by duality. The auxiliary factor is untouched by (3). This is the [mixed harmonic realization](../rectangle-window/Comparison.md#2-matrix-and-polynomial-models) with the even reference $c$. Indeed after dualizing the site representation and twisting by the determinant to power $c$, the positive types start with $c-e$ in the source and $(c^{d-1},c-e)$ in the target. The remaining positive parts are $\sigma$, the negative parts come from $\theta$, and the permutation character is trivial because $c$ is even. All constructions involve finitely many bidegrees at the stated totals.

In the source set the one ground coordinate to one and all modes of bidegrees
$$
                           (1,0),\ (0,1),\ (1,1)                     \tag{4}
$$
to zero. This is injective on the joint kernel in fixed site degree. With nonzero ground the first two families of translations clear the first two sets of coordinates independently and the last family clears the third. Homogeneity restores the ground. Separate the restriction by the list of remaining bidegrees $(s_i,t_i)$, $1\le i\le k$. We have
$$
           t_i\ge1,\qquad s_i\le1+t_i,\qquad
           \sum_i s_i=h,\quad \sum_i t_i=v,\quad k\le w .
$$
Indeed a site with $t_i=0$ in the source would be ground or in (4). Each such list is considered up to permutation.

For a fixed list, insert $x_2\cdots x_d$ inside each bracket, preserving its tail letters. Tensor with $x_1^e$, apply $\prod_{j=2}^d x_j\partial_{x_1}$ in the combined action, and average over core permutations. This is the earlier slice injection. Its initial core weight $(k+d,k,\ldots,k)$ becomes $((k+1)^d)$. Each monomial has nonnegative coefficients in the output, at least one positive. Forgetting the core powers recovers the original monomial, so different inputs have disjoint monomial supports. Let $f$ denote the result on this list. It has the two prescribed tail types, site degree $k$, and the indicated balanced weight and core permutation symmetry. We will construct a lift whose projection recovers $f$ by an injective operator.

## 3. Clearing contractions one direction at a time

A core direction $u=\sum_i u_i x_i$ is a linear form. Define rational functions in the mode algebra
$$
 \begin{aligned}
           R(u)&=[u^d],\\
           D_l(u)&=\frac{[u^{d+1}X_l]}{(d+1)R(u)},\\
           E_{jl}(z)&=\frac{[z^d Z_jX_l]-d[z^{d-1}Z_j]D_l(z)}{R(z)} .
 \end{aligned}                                                       \tag{5}
$$
Here $z$ is another core direction. Direct differentiation gives
$$
 B_{im}D_l(u)=u_i\delta_{ml},\qquad
 C_{pm}E_{jl}(z)=\delta_{pj}\delta_{ml},\qquad
 C_{pm}D_l(u)=B_{im}E_{jl}(z)=0 .                                    \tag{6}
$$
For instance the two terms in the numerator of $E$ give the same derivative under $B_{im}$. Neither denominator is differentiated. All of (5) except $R$ have site degree zero.

Consider one bracket with ordered core factors $u_1,\ldots,u_p$, ordered tail letters $Z_{j_1},\ldots,Z_{j_s}$ and $X_{l_1},\ldots,X_{l_t}$, where $p=d+t-s$. Give each $Z$ position its own auxiliary direction $z_i$. Sum over partial matchings of the $X$ positions with distinct positions among the core and $Z$ factors. For a matching of size $j$ take

* sign $(-1)^j$,
* factor $D_l(u)$ for each pair of a core position $u$ and $X_l$, and $E_{jl}(z)$ for each pair of a $Z_j$ position with assigned direction $z$ and $X_l$, and
* one bracket containing exactly the unmatched factors.

Call the sum $N$. The remaining bracket still has site difference $d$.

**Lemma 3.** $N$ is killed by all $B,C$. On the slice (4) it is the original bracket wherever the denominators are nonzero.

**Proof.** Differentiating the unmatched bracket contracts an unused pair. Its term cancels the derivative of the corresponding factor in the matching with that pair added, by (6). This is a bijection on ordered positions, including when letters coincide. The nonempty matching terms vanish on (4). $\square$

Use the following polynomial versions for each site.

* If $t\le d$, take a common $u$ at all $p$ core positions and multiply by $R(u)^t$. This clears all $D$ factors of core pairs and gives degree $p+dt$ in $u$.
* If $t>d$, keep all $p$ directions independent and multiply by $\prod_{j=1}^p R(u_j)$. Each position is used at most once, so the degree in each $u_j$ is $d+1$.
* In both cases multiply also by $\prod_{j=1}^s R(z_j)^2$ to clear the $E$ factors. The degree in each $z_j$ is $2d$.

The new expressions are polynomial in all directions, including points where a denominator was zero. For site $i$ let $l_i=t_i$ in the first case and $l_i=p_i=d+t_i-s_i$ in the second. Then $l_i\le2t_i$. The product of all such expressions has site degree
$$
                    k+\sum_i l_i+2h\le3w .                          \tag{7}
$$
It is in the joint $B,C$ kernel. Polarize in the directions. Regard the tail positions as ordered tensors, with their entries allowed to vary linearly. In particular this construction respects the two tail groups. Direction labels on $Z$ positions refer to the positions, independently of the values of the letters placed there.

## 4. Extending alternating tensors to impose the shears

Write $x_*=x_1\cdots x_d$, and let $F$ extract its coefficient in $S^dH$. The **target slice** in this proof sets the following sets of modes to zero, keeping the ground variable for now.
$$
                   (s,0)\quad(s>0),\qquad (0,1),\quad (1,1).          \tag{8}
$$
This includes entire bidegrees. No active site of Section 2 is lost since $t_i\ge1$ and the list excludes (4). The extra equations with $s>1$ matter here.

Let $m$ be the smallest even integer at least $\max(h,d(d-1))$. There is a ground polynomial
$$
              J\in S^m(S^dH),\qquad gJ=\det(g)^m J,\qquad J(F)=1 .
$$
Indeed on $d$ rows of a matrix $g$ the function $\det(g)^m$ is symmetric in the rows and has degree $m$ in each. By [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) it is the restriction $J(F\cdot g)$ of a ground polynomial, where $(F\cdot g)(p)=F(gp)$. This is the canonical evaluation up to a nonzero scalar, since $(F\cdot g)(u^d)=d!\prod_i(gu)_i$. By complete reducibility we may take the preimage in the determinant type, and evaluation at the identity gives the normalization.

Let $\omega=x_1\wedge\cdots\wedge x_d$, written as the unnormalized alternating tensor. We can express $J$ as a linear combination of the following polynomials. Take $m$ copies of $\omega$, distribute their $dm$ positions into $m$ brackets of size $d$ by a permutation, and multiply the brackets. Indeed $H^{\otimes dm}$ maps equivariantly onto the ground space of site degree $m$. Its $\det^m$ part is spanned by permutations of $\omega^{\otimes m}$ by Schur–Weyl duality, since the multiplicity space is the irreducible Specht module of shape $(m^d)$. Fix any such expression for $J$.

**Lemma 4.** For the product of Section 3, one can impose all of (3) by adding $m$ sites, with restriction on (8) equal to $J$ times the original product restricted there.

**Proof.** Keep the $h$ positions of the $Z$ letters distinct, even for repeated letters. Regard the product after clearing denominators as a multilinear function $W(y_1,\ldots,y_h)$ of the positive letters put in those positions. First use formal separate letters. Lemma 3 gives the contraction equations for every core and formal positive letter against every $X$ letter. They continue to hold if any of the $y_j$ are replaced by arbitrary vectors in $H\oplus Z$, including core letters. In fact a derivative in an output positive letter pulls back to a linear combination of all the old positive derivatives, by the chain rule inside every bracket. Here $Z$ also denotes the space of deficit letters.

Use one distinct copy of $\omega$ for each $y_j$ in each summand defining $J$. In place of the $d$ positions for that copy and the single slot $y_j$ in $W$, insert the alternating tensor
$$
                        x_1\wedge\cdots\wedge x_d\wedge y_j .
$$
Send its first $d$ positions to the same ground positions as before, and its last position to the designated input of $W$. Leave unused copies of $\omega$ unchanged. All ground brackets produced this way are free of $X$, so contractions kill them. The other factors are killed by the preceding substitution argument. For $y_j$ drawn from $Z$, a shear adds a linear combination of $x_i$ to $y_j$ while fixing the core. The alternating tensor is unchanged. This proves the $A$ equations. The construction is multilinear and equivariant in the $Z$ and $X$ inputs.

In the expansion of each extended tensor, keeping $y_j$ in the last slot gives exactly $\omega\otimes y_j$. Every other term puts a $Z$ letter into an added ground bracket. Even if several such letters reach the same bracket, that bracket is zero on (8). Hence the restriction is exactly the asserted product. $\square$

Pad with $l_0=3w-k-\sum_i l_i-2h$ additional copies of $[x_*]$. The resulting lift has site degree $b_0$ and combined core degree $dm_0$ where
$$
                           b_0=m+3w,\qquad m_0=b_0+1 .
$$
Indeed each extended alternating tensor still uses $d$ core letters and one $Z$ letter in total. Now use the site difference $d$ and $e+v-h=d$, including the auxiliary factor.

## 5. The operator recovered on the slice

We give the precise choice of input to the polarized construction. Equip the spaces with the usual unitary inner products, taking monomials of each symmetric power to be orthogonal with squared norms the products of exponent factorials. Bracket spaces with different bidegrees are orthogonal. Use tensor product inner products and give the coordinate generator of the determinant line norm one. Take the inner product linear in its first argument.

Define a tensor space $\mathcal E$ with the following core factors.

1. Take $\det^m H$ and $l_0$ copies of $S^dH$.
2. For each $Z$ occurrence use $S^{2d}H$.
3. For each site with $t_i\le d$ use $S^{p_i+dt_i}H$. For each with $t_i>d$ use $p_i$ copies of $S^{d+1}H$.
4. Include the auxiliary $S^eH$ and the ordered $Z,X$ tensors for all tail occurrences.

On the first line send the unit determinant generator to $J$, and each copy of $S^dH$ to the corresponding ground bracket. Evaluation at ground $F$ then pairs against the unit vector $\xi$ given by the determinant generator and the $l_0$ copies of $x_*$. In particular $\xi$ is permutation invariant since $m$ is even.

Define a core-equivariant map $\Phi$ from $\mathcal E$ to the unnormalized mode algebra with auxiliary factor as follows. On the first line use the ground maps just described. In lines 2 and 3 use only the **empty** matching of Section 3 with all its clearing factors and polarize. For instance the single small-site factor uses
$$
            u^{p_i+dt_i}\longmapsto [u^d]^{t_i}
                                      [u^{p_i}Z^\eta X^\nu]
$$
with the indicated tail positions. For independent directions $u_j$ the output is $\prod_j [u_j^d]$ times the bracket with core product $\prod_j u_j$. Each $z$ direction provides $[z^d]^2$. Finally multiply all the brackets. The map is equivariant also in the two tails. Its image uses none of the modes set to zero in (8).

Let $\Psi$ be $\Phi$ followed by setting the ground to $F$, with codomain the product space of the prescribed list of $k$ nonground bidegrees together with the auxiliary factor. For each repeated bidegree its site space is a symmetric power of the corresponding one-bracket space with the induced unitary inner product. It commutes with core permutations and determinant-one diagonal matrices. On all tail inputs of the required highest types and with first line fixed at $\xi$, the lift of Sections 3 and 4 agrees with $\Phi$ on (8) with **variable** ground. This follows from Lemmas 3 and 4. In the full lift the first line means using the extended alternating tensors and padding as in Section 4.

**Lemma 5.** For the output $f$ of Section 2, $\Psi^*f$ has first tensor factor $\xi$ in line 1 and has the required highest tail types. It is nonzero if $f$ is nonzero. In the other core factors its monomial support has the following description, where $\alpha_i$ denotes the core exponent at an ordered site of a monomial of $f$.

* Each factor in line 2 uses $x_*^2$.
* At a site with $t_i\le d$ the factor uses $x_*^{t_i}x^{\alpha_i}$.
* At a site with $t_i>d$ every factor uses one of the monomials $x_* x_j$.

The auxiliary factor stays unchanged.

**Proof.** The first line follows by evaluation at $F$. The other assertions on monomials follow by transposing multiplication and the coefficient extractions in the displayed maps. On a small site the adjoint multiplies the output monomial by $x_*^{t_i}$ up to a positive factor. On a large site first distribute the $p_i$ letters among the ordered linear slots by tensor polarization, then multiply each by $x_*$. The attached $Z$ directions use the adjoint of $[z^d]^2$ evaluated at $F$, giving $x_*^2$ up to scale. Before passage to unordered sites these adjoints are injective. For example, with independent directions the adjoint of multiplying the linear slots is a nonzero multiple of symmetric inclusion, and multiplication by $x_*$ on each slot is injective. Passing from symmetric brackets to ordered ones by adjunction is itself injective, since their multiplication is onto the specified list of bidegrees. Tail equivariance passes to the adjoint by unitary equivariance and complexification. $\square$

Let $\Pi$ denote the orthogonal projection onto the sum of the core isotypic components of first row at most $c$, using this same convention in both spaces. Feed $\Psi^*f$ into the actual lift and then project by $\Pi$. The joint kernel of (3) is core stable and the projection commutes with restriction to (8). Since $\Phi$ is equivariant, the result on that slice after specializing $G=F$ is
$$
                  U f=\Psi\Pi\Psi^* f,\qquad
                 \langle U f,f\rangle=\|\Pi\Psi^* f\|^2 .            \tag{9}
$$
Only the equivariance of $\Phi$ on the slice with variable ground is needed to move $\Pi$ to the input side. Specializing $G=F$ before projecting would not justify this step.

## 6. A bound on the off-diagonal operators

Let $V=\Psi^* f$. It has balanced weight $(m_0^d)$ by the determinant-one diagonal symmetry and total degree. For an action on any specified subset of core factors write
$$
            \mathcal D(V)=\sum_{i\ne j}\|E_{ij}V\|^2 ,
                 \qquad E_{ij}=x_i\partial_{x_j}
$$
with the operators acting by the tensor product rule. We prove for the whole action
$$
             \sqrt{\mathcal D(V)}\le (2w+15 d^3\sqrt b)\|V\| .      \tag{10}
$$
Normalize a nonzero $V$ to have norm one. We use four groups of factors. Each estimate below remains valid with spectator spaces, by expansion in an orthonormal basis there.

**Fixed factors.** In lines 1 and 2 the off-diagonal images from different factors are orthogonal since the factors have fixed weights. The determinant factor contributes zero. The individual $x_*$ and $x_*^2$ factors have squared coefficients at most six per root. Their total squared contribution is at most
$$
                      6d^2(l_0+h)\le24d^2 b .
$$

**Large sites.** Put $u=\sum_{t_i>d}p_i\le2v$. The $u$ factors are in the tensor power of the subspace with orthonormal basis $x_*x_j/\sqrt 2$. On this space the compression of $E_{ij}$ for $i\ne j$ is twice the ordinary matrix unit. Indeed only the monomial with doubled letter $j$ remains in that subspace after the replacement. The contributions leaving it are mutually orthogonal for different tensor positions, since each leaves the subspace on just one position. At a fixed position and root, distinct input monomials have distinct outputs and the squared coefficient $\alpha_j(\alpha_i+1)$ is at most six. Thus the part leaving the subspace has squared norm at most $6u$ per root.

The compressed contribution summed over roots is bounded by $4u(u+d-1)$. On $H^{\otimes u}$ the full sum of squared norms of the matrix units uses the Casimir $ud\,I+2\sum_{a<b}(a\,b)$ by expanding over tensor positions. Its operator norm is at most $u(u+d-1)$. Thus the squared contribution is at most
$$
                    4u(u+d-1)+6d^2u\le 4u^2+16d^2b
$$
using $u\le 2v\le 2b$.

**Small sites.** Let $k'$ be their number. A factor has degree $p_i+dt_i$ and all exponents in Lemma 5 are at most $2d+2$. The following sparsity is essential. Before the final permutation choose the first letter to be $x_1$. The transfers affect at most $d-1$ sites. At all unaffected small sites the monomials are fixed at
$$
                          x_*^{t_i}(x_* x_1^{t_i-s_i}) .             \tag{11}
$$
When $s_i=t_i+1$ the expression in parentheses means $x_*/x_1$. For any fixed choice of which letter becomes the first, the same bound holds with that letter in (11). Reordering equal brackets does not alter the baseline because it depends only on the bidegree. Decompose $V$ into at most $d$ orthogonal pieces by assigning each basis term to one possible first letter. All other factors can be spectators. In particular, for the estimate on small sites we may hold their spectator indices fixed in the monomial basis.

Fix a piece and a root $E_{ij}$. In the normalized monomial basis a replacement has coefficient at most $2d+3\le4d$. Separate replacements acting on exceptional positions from those acting on positions at baseline.

* On exceptional positions a column of the operator matrix has at most $d$ entries, and a row has at most $k'$. For a fixed output and position the predecessor is unique.
* On baseline positions a column has at most $k'$ entries, and a row at most $d$. Indeed the acted-on position must now be exceptional and there are at most $d$ such positions in the output.

The operator norm in each case is at most $4d\sqrt{dk'}$ by the absolute row and column sums. Adding the two parts and recombining the $d$ orthogonal input pieces by Cauchy–Schwarz bounds the squared norm per root by $64d^4k'$. Thus this group costs at most $64d^6 k'$.

**Auxiliary factor.** The full Casimir on $S^eH$ gives at most $e(e+d-1)$.

Take square roots and add, by the triangle inequality in the direct sum over roots. We obtain
$$
  \sqrt{\mathcal D(V)}
     \le 5d\sqrt b + 2u+4d\sqrt b +8d^3\sqrt b + e+d .
$$
Here $u+e\le 2v+e=w+d$. Hence $2u+e+d\le2w+3d$, and $d\ge2$ gives (10).

## 7. Injectivity and projection to the determinant

On a core irreducible of label $\gamma$ the full Casimir acts by $\sum_i\gamma_i(\gamma_i+d+1-2i)$. This follows immediately by evaluating $\sum_{i,j}E_{ij}E_{ji}$ on a highest vector and using the commutators. On weight $(m_0^d)$ the diagonal contribution is $dm_0^2$. The difference is
$$
                \sum_i(\gamma_i-m_0)^2+\sum_{i<j}(\gamma_i-\gamma_j)
                        \ \ge\ (\gamma_1-m_0)^2 .                  \tag{12}
$$
If $\Pi V=0$ for nonzero $V$, every type contributing to (12) has $\gamma_1>c=b+1$. This forces $\sqrt{\mathcal D(V)}>(c-m_0)\|V\|$ by orthogonality. But $b_0\le4w+d^2$ and (1) gives
$$
              b_0+2w+15d^3\sqrt b\le6w+d^2+0.15b<b .
$$
This contradicts (10). By (9) the projection is injective on our input. Its evaluation at ground $F$ on (8) retains the original list of nonground bidegrees, so the images for different lists are independent.

Finally put $n=b-b_0$. We have $n\ge d(d-1)$ and $m_0+n=c$ even. Apply [the compact projection formula](../repeated-parts/Window.md#9-applying-the-width-estimate-for-odd-b) to the sum of the projected lifts. For clarity, there is a common ground multiplier $Q_0\in S^n(S^d H)$ for which every matrix coefficient $g\mapsto u(g)$ of types of size $dm_0$ and first row at most $c$ satisfies
$$
 \int_{SU(d)}Q_0(F\cdot g)u(g)\,dg
                =\int_{\mathcal L}\chi(l)^n u(l)\,dl .
$$
Here $(F\cdot g)(p)=F(gp)$, the measures are Haar probability, $\mathcal L$ consists of monomial matrices in $SU(d)$, and $\chi$ is the sign of the underlying permutation. The cited proof represents the conjugate of the character average by a polynomial of degree $n$ in each row using the dual twisted by $\det^c$, followed by [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex).

Multiply by $Q_0$ and average over $SU(d)$. The joint kernel is preserved and total degree selects precisely $\det^c$. For evaluations on (8) at ground $F$, $u(l)=\chi(l)^{m_0}u(1)$. Indeed $\Psi,\Psi^*$ and $\Pi$ respect core permutations and determinant-one diagonal unitaries, so $Uf$ retains both symmetries of $f$. Write $l$ as a product of such matrices and a scalar of $d$th power $\chi(l)$ and use total degree $dm_0$. Explicitly, evaluating the restriction at $F$ intertwines the action of the permutation and determinant-one diagonal part. The resulting vector $Uf$ is fixed by it. The right side therefore recovers $u(1)$ since $m_0+n=c$ is even. The final map is injective on the whole source slice. Taking the specified tail types and removing the auxiliary factor proves Theorem 1. $\square$

## 8. Concentration at both ends

Take growing odd $q$, $b=2^q+1$, $a=b-q$, and $s=\lfloor b/40\rfloor$. Consider the partition
$$
                 \lambda=((b+1)+2s+d,(b+1)^{a-3},b+1-2s,0).
$$
Then $\sigma=(2s)$, $\theta=(2s+d)$, $w=4s+d$, and $M=b-1+2s$. Thus $M/b\to1.05$, beyond the odd allowance in (2). The right side of the lower bound on $b$ in (1), divided by $b$, tends to $4/5$. The [previous sufficient bound](../odd-spread/Spread.md#1-statement) divided by $b$ tends to infinity because both deviations are concentrated in one row apiece.

The source multiplicity is positive. On the one-core slice take the monomial
$$
                         [x_1 Z_1^2 X_1^2]^s [x_1^3 X_1^2]^{d/2} .
$$
It is nonzero and highest in the two one-letter alphabets. With one core letter the [normalization of the earlier construction](../rectangle-window/Comparison.md#9-normalization-with-a-degree-bound) uses only powers of the single ground variable. At most $3w$ powers suffice, and $s+d/2+3w\le a$ eventually. Pad by ground to site degree $a$ and recover the nonzero monomial by restriction. The core weight is $a+v-h=c$ as required.

This example compares the stated sufficient inequalities. It does not test the rank of any prescribed canonical map. Two empty rows already cost $M\ge2b$ and lie outside (2).
