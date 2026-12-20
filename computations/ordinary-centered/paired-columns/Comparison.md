# Paired columns and multiplicity growth in the Foulkes comparison

Research draft of 20 December 2026. Independent mathematical review is pending.

**Main result for review.** Section 15 proposes the ordinary characteristic-zero comparison for all sufficiently large $b$, simultaneously for $1\le a\le b$, under the sole shape condition $\lambda_1\le b+2$. We first prove the fixed-gap case and a separate growth estimate. Sections 11–14 address uniformity. The unrestricted conjecture remains open.

## 1. A bound on the first row alone

Let $b=a+q$ with $q\ge1$. For $\lambda\vdash ab$ write
$$
            S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Throughout, the field is $\mathbb C$. By Pieri we need consider only partitions of length at most $a$. We append zeros to get $a$ rows, including in conditions on the shortest rows.

**Theorem 1.** For each fixed $q\ge1$, for all sufficiently large $a$,
$$
                    \boxed{\qquad \lambda_1\le b+2
                          \quad\Longrightarrow\quad S\le T .\qquad}       \tag{1}
$$
There are no restrictions on the other rows. Both parities of $b$ are allowed. The proof of (1) uses the earlier [full-column comparison](../disjoint-transfer/Surplus.md) and [bounded-exception theorem](../reverse-growth/Theorem.md) from this project. Both remain research drafts. The argument for the growing number of changed rows uses a separate multiplicity estimate below.

Here is the issue in (1). At even width $c=b+2$ the source becomes a symmetric power of quadratic forms after taking a complement. Its multiplicities are at most one. If the last row is missing, many of the other rows can still be shorter than $c$. The remaining deficits have size close to $b$ and can form an arbitrary even partition of that size. We construct the target by first treating small individual deficits, then removing pairs of columns of all possible heights.

The next statement allows a source of higher multiplicity. Fix $h\ge1$ as well as $q$. Write
$$
       d=h+1,\qquad p=h+q,\qquad D=p+1,\qquad c=b+d=a+D .
$$
Assume $c$ is even and $\lambda_1\le c$. Use $E$ for the sum of the last $h$ rows. Let $\beta$ be the decreasing list of deficits below $c$ among the first $a-h$ rows, dropping zeros. Thus
$$
                         |\beta|=b-dp+E .                          \tag{2}
$$
Use zero for a missing part. Define $N_z=\binom{2z}{z+1}$.

**Theorem 2.** For each fixed $h,q\ge1$ there are $\epsilon,C>0$ such that, for all sufficiently large $a$ in the indicated parity,
$$
 \begin{aligned}
  E\le\epsilon b,\qquad \beta_1\le\epsilon b
  \quad&\Longrightarrow\quad T\ge C b^\kappa S ,\\
  \kappa&=\begin{cases}
           1 & p=2,\\
           N_p-p^2-N_h+1 & p\ge3 .
          \end{cases}
 \end{aligned}                                                      \tag{3}
$$
The exponent is positive. For $p=3$ one has $N_3=15$ and $N_2=4$. Thereafter $N_p/N_{p-1}=2p(2p-1)/((p+1)(p-1))>2$ and $N_p-N_{p-1}>p^2$ by induction.

Theorem 2 bounds the **largest** of the remaining deficits. Their sum can be asymptotic to $b$ even when every one is bounded. For instance at $h=1$ and even $b$, take a zero last row and $\beta=(2^{(b-2p)/2})$. Then $S=1$ and (3) gives growth on the target. In the [previous growth estimate](../fixed-gaps/Comparison.md), the total excess at this reference width would be zero. More generally (3) treats large collections of small rows without requiring their total size to be small.

No explicit onset is obtained. The estimates concern ordinary multiplicities and leave the unrestricted conjecture open.

## 2. Complementing at an even width

For $n\ge\ell(\lambda)$ and a rectangular width $c$ at least $\lambda_1$, write $\lambda^{\vee,n}$ for the partition obtained by reversing the deficits below $c$ in $n$ padded rows. When $|\lambda|=nf$ and $c$ is even,
$$
       [s_\lambda] h_n[h_f]
          =[s_{\lambda^{\vee,n}}]h_n[h_{c-f}] .                     \tag{4}
$$
For odd $c$ the outer function on the right is $e_n$. Indeed the multiplicity on the left counts permutation invariants on the weight $(f^n)$ of the Schur module by matrix Cauchy. Dualizing and twisting by $\mathrm{det}^c$ gives the complementary module, with weight $((c-f)^n)$ and the permutation character changed by $\operatorname{sgn}^c$. This proves the assertion for either parity.

Under (2), write $\gamma=(c-\lambda_a,\ldots,c-\lambda_{a-h+1})$ and $\Gamma=(c^q,\gamma)$. The two spaces are now ordinary polynomial highest spaces of types
$$
  \begin{array}{c|c|c}
       &\text{algebra component}&\text{type}\\ \hline
   S&\operatorname{Sym}^a(\operatorname{Sym}^d(H\oplus W)) &(\gamma,\beta)\\
   T&\operatorname{Sym}^b(\operatorname{Sym}^D(U\oplus W)) &(\Gamma,\beta)
  \end{array}                                                       \tag{5}
$$
where $H,U,W$ have dimensions $h,p,\ell(\beta)$. The first block of letters in either row will be called the core. A bracket $[f]$ is a linear generator, with $f$ a monomial of degree $d$ or $D$ in the respective row. Replacing one letter by another acts inside one bracket at a time, extended by the product rule. Highest means killed by every infinitesimal replacement of a later letter by an earlier one.

**Profiles on the source.** Group the generators by their degree $j$ in $W$. Write
$$
     A_j=\operatorname{Sym}^{d-j}H,\quad a_j=\dim A_j,\quad
     B_j=\operatorname{Sym}^{D-j}U,\quad
     V_j=\operatorname{Sym}^j W,\qquad 1\le j\le d .
$$
The core-only generators are called ground generators. A profile consists of counts $k_j$ and partitions $\nu_j\vdash k_j$ of length at most $a_j$ with
$$
                   \sum j k_j=|\beta|,\qquad \sum k_j\le a.
$$
Write $m(\nu)$ for the multiplicity of $\mathbb S_\beta W$ in $\bigotimes_j\mathbb S_{\nu_j}V_j$. Define
$$
                  M=\sum_\nu m(\nu)\prod_j\dim\mathbb S_{\nu_j} A_j .
$$
Cauchy decomposition of $\operatorname{Sym}^{k_j}(A_j\otimes V_j)$ gives
$$
                      S\le C_0 b^{N_h-1}M .                        \tag{6}
$$
We have forgotten the core conditions and counted all ground products of the remaining length, using $N_h$ variables. No factor counting profiles is lost since the target will use them all.

For a contributing profile, $\nu_1$ is contained in $\beta$ by the Littlewood–Richardson rule. Thus
$$
                  k_1\le a_1\beta_1,\qquad
                  \sum_{j\ge2}k_j\le|\beta|/2 .                     \tag{7}
$$
These inequalities are the source of the available ground degree. We first prove (3) for $p\ge3$. The binary case and the deduction of (1) follow in Sections 8 and 9.

## 3. Polynomials from a ground form

We record two facts about $U=\mathbb C^p$ for $p\ge3$, $D=p+1$. Write $Z=(\operatorname{Sym}^D U)^*$ for the space of ground values and $R=\mathbb C[Z]$ for the ground algebra.

**Lemma 3.** There is a fixed $n_0$ and a list of $p$ tensors in $R_{n_0}\otimes U$, invariant under $SL(U)$, whose values are a basis of $U$ over the fraction field of $R$. Moreover the algebra of $SL(U)$ invariants in $R$ has at least $N_p-p^2+1$ algebraically independent homogeneous elements of positive degree.

Here $R_l$ denotes bracket count $l$. A tensor in the statement can be read as a polynomial vector depending on the ground form. A change of core letters acts on its coefficients as well as on the vector.

**Proof of the basis assertion.** We give details of the balanced form argument used in the [earlier projection calculation](../reverse-growth/Balanced.md). Use the Hermitian metrics induced by a unitary basis, with inner products linear in the second variable. A unit vector $F\in Z$ is balanced when
$$
                     \langle F,AF\rangle=0
$$
for every infinitesimal traceless Hermitian matrix $A$. There is a balanced $F$ whose line stabilizer in $SU(p)$ is the center and whose infinitesimal stabilizer in $\mathfrak{gl}_p$ is zero.

Indeed start with the normalized sum of the $D$th powers of the coordinates. It is balanced and its infinitesimal orbit has the $p^2$ independent monomials $x_i^{D-1}x_j$. Its exact linear stabilizer consists of coordinate permutations and $D$th roots of unity on the coordinates. The Hessian determinant is proportional to $\prod x_i^{D-2}$, so every symmetry must permute the coordinate hyperplanes, proving this description. In the orthogonal complement of the orbit, only the scalar stabilizers act trivially. The monomials $x_i^{D-2}x_j^2$ for distinct indices force the permutation to preserve each two-element support. Comparing them with $x_i^{D-2}x_j x_k$ for three distinct indices forces all phases equal.

Choose a normal vector $w$ fixed by no nonscalar member of that finite group. Write the starting form as $F_0$. Small real perturbations $F_0+t w$ can be balanced by a change $\exp A(t)$ with $A(t)$ traceless Hermitian and $A(t)=O(t^2)$. Indeed the derivative of the balancing equations in the matrix directions is the positive definite real form $2\operatorname{Re}\langle A F_0,B F_0\rangle$, and their derivative along $w$ is zero. Apply the implicit function theorem and normalize the length. This gives $F(t)=F_0+t w+O(t^2)$.

If arbitrarily small nonzero parameters had a nonscalar unitary line stabilizer, multiply it by a phase so that it fixes $F(t)$ exactly. Pass to a convergent subsequence with limit $g$ fixing $F_0$. The group elements differ from $g$ by $O(|t|)$ by injectivity of the infinitesimal orbit map. Projecting the first variation onto the normal space now gives $gw=w$. Thus $g$ is scalar. Such a scalar fixes the whole representation, and the local injectivity at the identity is uniform near $F_0$ by the same nonzero minor of the derivative. This excludes the sequence.

At the resulting balanced vector $F$ form the following polynomial map for $v\in U$, using Haar probability on $SU(p)$.
$$
              L_v(z)=\int g v\,\langle g F,z\rangle^n\,dg .
$$
It is equivariant, hence gives an invariant tensor in $R_n\otimes U$ by complexification. Take $n\equiv-1\pmod p$. At $z=F$ the absolute value of the scalar factor before raising to $n$ is maximal only at the center. Each central neighborhood contributes identically since $1+Dn\equiv0\pmod p$. In exponential coordinates near the identity the coefficient is
$$
        \langle\exp(X)F,F\rangle
             =1-\tfrac12\|XF\|^2+O(\|X\|^3)
$$
for $X$ traceless skew-Hermitian. The first variation vanishes by balance. The quadratic form is positive definite. Rescaling $X$ by $n^{-1/2}$, the resulting integrand is dominated on a small chart by a fixed Gaussian times a constant times $\|v\|$. Off the central neighborhoods the decay is exponential. Therefore $n^{(p^2-1)/2} L_v(F)$ tends to a positive scalar times $v$. For a single sufficiently large $n=n_0$ the maps on a basis are independent at $F$, hence generically.

**Proof of the dimension assertion.** Evaluate the monomials of degree at most $l$ on the orbit of a generic ground form $z$. Their span over $\mathbb C(z)$ has dimension $O((1+l)^{p^2-1})$. On a dense chart in $SL_p$ solve for one entry by the determinant equation, then clear denominators of degree $O(l)$ and count polynomials in the remaining $p^2-1$ entries. Express the evaluations in a maximal independent sublist. All coefficients are invariant rational functions of $z$ by right translation. Over the field they generate, evaluation at the identity gives the same upper bound on the span of the monomials. A maximal algebraically independent subset of the ground coordinates over this field therefore has at most $p^2-1$ members. This gives the asserted lower bound on transcendence degree. The numerator and denominator of a reduced invariant fraction are invariant by unique factorization and the absence of nontrivial characters of $SL_p$. Their homogeneous parts are invariant too. This gives the required homogeneous choices.

**Lemma 4.** Fix $\delta>0$. If a partition $\eta$ of length $p$ satisfies $\eta_p\ge\delta b$ and $D$ divides $|\eta|$, then for sufficiently large $b$ its multiplicity in $R$ is at least $C_\delta b^{N_p-p^2}$.

**Proof.** In every height $i\le p$ we have some nonzero ground highest polynomial of rectangular weight $(J_i^i)$, by the [discriminant construction](../harmonic-products/Algebra.md#4-a-multiplier-at-any-fixed-dge2). In one variable use the generator. Make all these widths and the determinant widths of the independent elements of Lemma 3 equal to one common multiple $J$ by taking powers. We may take $D\mid J$.

Reduce each column count $\eta_i-\eta_{i+1}$ modulo $J$, giving a bounded partition $\alpha$. Its size is divisible by $D$. Use the average in Lemma 3 with $v\in U^*$ and a large $n\equiv1\pmod p$. The central condition is now $Dn-1\equiv0\pmod p$. This gives $p$ polynomial covectors spanning over the fraction field of $R$. Pair products of $k=|\alpha|$ such covectors with a highest tensor of type $\alpha$ in $U^{\otimes k}$. Some pairing is nonzero by spanning. It is a highest polynomial of weight $\alpha+(t^p)$ by $SL_p$ equivariance, with $pt=k(Dn-1)$ by scalar degree. Take the constant one if $k=0$. Since $D\mid k$ and $D=p+1$, we have $D\mid t$.

Ground invariants of every sufficiently large determinant width divisible by $D$ exist by the same integral with the trivial representation and $n$ any sufficiently large multiple of $p$. Their width is $Dn/p$. Multiply by one such invariant so that the total shift is divisible by $J$. All adjustments are bounded since only finitely many $\alpha$ occur.

Now fill every remaining height below $p$ with the indicated ground rectangles. At full height there remain $\gg b$ packets of width $J$. Use arbitrary monomials of that prescribed factor count in the $N_p-p^2+1$ independent determinant polynomials. Their number is $\gg b^{N_p-p^2}$. The other factors are common and nonzero, so independence is preserved.

## 4. Rectangles in Schur functors of a symmetric power

We need to keep many independent coefficients while making their core weights almost equal. We do this before imposing the equations that mix the two blocks of letters.

**Lemma 5.** Let $B=\operatorname{Sym}^m U$ with $m\ge2$. For every $1\le l\le\dim B$ there is a $J>0$ such that $\mathbb S_{(J^l)}B$ contains a nonzero $SL(U)$ invariant.

**Proof.** We construct an $l$-plane in $B$ with an orthonormal basis $v_i$ satisfying
$$
                   \sum_{i=1}^l \langle v_i,A v_i\rangle=0          \tag{8}
$$
for every traceless Hermitian $A$. In the normalized monomial basis, partition the monomials other than pure powers into orbits under cyclic permutation of the $p$ letters. Each whole orbit satisfies (8). The diagonal weights add to a constant vector and off-diagonal replacements have zero diagonal entry. While more than $p$ dimensions remain to be filled, take any unused whole orbit. There is one since the pure powers account for just $p$ dimensions, and its size is at most $p$.

Complete the plane with as many vectors as needed from the unitary Fourier basis of the pure powers. Each of those vectors satisfies (8) individually. All its squared coefficients are $1/p$, and no single off-diagonal replacement connects two pure powers since $m\ge2$.

Let $P=v_1\wedge\cdots\wedge v_l$. Then $\langle P,AP\rangle=0$ by (8) and $\|P\|=1$. Since $P$ is decomposable, $P^{\otimes n}$ lies in the copy of $\mathbb S_{(n^l)}B$ generated by the tensor power of the highest wedge under $GL(B)$. Its squared projection norm onto $SU(p)$ invariants is
$$
                       \int_{SU(p)}\langle P,gP\rangle^n\,dg .
$$
The modulus of the matrix coefficient reaches one exactly on the line stabilizer $L$. The phase character of $L$ has zero differential by (8), hence finite image since $L$ is a compact Lie group. For multiples $n$ of its order the integrand descends to $SU(p)/L$. In exponential coordinates normal to the Lie algebra of $L$ at the identity coset, the expansion of Lemma 3 applies with quadratic form $\|XP\|^2$. It is positive definite there since $XP=0$ implies $X$ is in the Lie algebra of $L$. The invariant measure has positive smooth density in this chart. The Gaussian limit therefore gives a positive leading term of order $n^{-\dim(SU(p)/L)/2}$, with exponential decay off the chart. When the quotient is a point the integral is one. Some such $n=J$ gives a nonzero projection as required.

**Keeping the dimension.** For $j\ge2$ with $D-j\ge2$ put $B=B_j$. We have $\dim B\ge a_j$, for instance by adding $q$ fixed letters to the monomials of $A_j$ after inclusion of $H$ in $U$. Fix $0<\theta<1$ and a common multiple $J$ of the widths from Lemma 5 for all needed $j,l$. Multiples are allowed by the multiplication argument below. Write $\nu=\nu_j$ and split it as $\nu=\xi+\tau$ by specifying the column counts
$$
 \Delta_l\tau=J\left\lfloor(1-\theta)\Delta_l\nu/J\right\rfloor,
 \qquad \Delta_l\nu=\nu_l-\nu_{l+1}.
$$
Then $|\xi|\le\theta k_j+O(1)$ and $\Delta_l\xi\ge\theta\Delta_l\nu$. There is an injection of $GL(U)$ modules
$$
  \mathrm{det}^{w_j}\otimes\mathbb S_{\xi}B_j
       \ \hookrightarrow\ \mathbb S_{\nu_j} B_j,\qquad
              p w_j=(D-j)(k_j-|\xi|) .                            \tag{9}
$$
Indeed in $\operatorname{Sym}(\mathbb C^{a_j}\otimes B_j)$ take highest vectors for the first group. By Cauchy the space at a given row weight is the corresponding Schur functor on $B_j$. Multiply by a fixed product of the rectangular invariants of Lemma 5 at row heights $l$ with the prescribed widths. It has row weight $\tau$, transforms by the indicated determinant by scalar degree and is nonzero in this polynomial ring. This proves injectivity.

With $\xi_j=\xi$, Weyl's dimension formula gives
$$
           \dim\mathbb S_{\xi_j}B_j
            \ \ge\ \theta^{\binom{a_j}{2}}\dim\mathbb S_{\nu_j}A_j . \tag{10}
$$
Indeed one may first use an $a_j$-dimensional subspace of $B_j$, and every difference of parts in the formula retains at least a fraction $\theta$. This is why reducing the varying part to a small fraction costs only a constant.

There is one possible linear factor among $j\ge2$. When $q=1$ and $j=d=p$ we have $A_p=\mathbb C$, so $\nu_p=(k_p)$. Retain the entire factor $\operatorname{Sym}^{k_p} U$ without applying (9). Write $m=k_p$ in this case and $m=0$ otherwise. Below $\mathcal J$ is the set of $2\le j\le d$ with $D-j\ge2$.

## 5. Eliminating the mixed raising operators

The following construction also works for $p=2$. Let $x_1,\ldots,x_p$ be the core letters and $y_i$ the letters of $W$. Work over the fraction field $K$ of the ground ring $R$. Choose a nonzero ground polynomial $P$ of character $\mathrm{det}^u$, with $u>0$. We may use a determinant polynomial of Lemma 3, or the discriminant at $p=2$.

Write $L_{ik}=y_i\partial_{x_k}$ and $R_{hi}=x_h\partial_{y_i}$, both acting inside brackets by the product rule. Set
$$
                s_{ki}=\frac{L_{ik}P}{uP} .
$$
The commutator gives
$$
       R_{hi'}s_{ki}
           =\delta_{i'i}\frac{(x_h\partial_{x_k})P}{uP}
           =\delta_{i'i}\delta_{hk}.                               \tag{11}
$$
Normalize every bracket by substituting
$$
                   y_i\longmapsto y_i-\sum_k s_{ki}x_k .   \tag{12}
$$
inside it and taking coefficients outside the bracket. Apply this substitution simultaneously, once, leaving the coefficients $s_{ki}$ themselves unchanged during substitution. Let $\mathcal N$ denote the resulting algebra map. Every output is killed by every $R_{hi}$, by (11). The map commutes with $GL(U)\times GL(W)$. Indeed the collection $L_{ik}P/P$ transforms as the images of the basis of $U^*\otimes W$ under the equivariant map $L\mapsto LP/P$ because the character cancels. Contracting the dual index with $x_k$ gives exactly (12).

**Independent variables.** For one $y_i$ the first layer consists of $[y_i f]$ for $f\in B_1$. The $p$ derivations in (11) take these linear variables to $[x_h f]\in K$. They have a right inverse given by the $s_{ki}$. Thus (12) projects the space of these variables onto the simultaneous kernel, of dimension $\dim B_1-p$ over $K$. This projection has the same coefficient matrix for every $i$. It leaves enough dimensions since
$$
        \dim B_1-p=\binom{2p-1}{p}-p
             \ \ge\ \binom{2p-3}{p-1}\ \ge\ a_1 .
$$
The first inequality follows by Pascal's rule, including equality at $p=2$. In each higher layer $j\ge2$ every normalized bracket is the original variable plus a polynomial in strictly lower layers over $K$. Consequently all the normalized higher variables are algebraically independent over the field of all first-layer variables and ground values. We may retain just $a_1$ independent copies of $W$ in the projected first layer and use all higher layers freely.

**The denominator bound.** For any polynomial $f$ of $W$-type $\beta$ with polynomial ground coefficients,
$$
                         P^{p\beta_1}\mathcal N(f)
                    \quad\text{is polynomial}.                     \tag{13}
$$
To see this, first put an arbitrary numerical $p$ by $\dim W$ matrix $C$ in place of the $s_{ki}$ and scale it by a parameter $z$. By changing basis in $W$, at most $p$ letters need be affected by this substitution. In every weight of $\mathbb S_\beta W$, the total weight on these letters is at most $p\beta_1$, since in each of the $\beta_1$ columns a particular letter can occur at most once. Thus the degree in $z$ is at most $p\beta_1$ for every $C$. All higher homogeneous terms in the matrix entries vanish identically. Specialize to $C=(s_{ki})$ to get (13).

This bound applies to the whole type after forming its highest vectors. Applying a separate bound to each factor could instead charge for every box of $\beta$.

## 6. Independent copies over the ground field

Return to $p\ge3$. Write $v_1,\ldots,v_p$ for the polynomial vectors of Lemma 3. Each transforms as a tensor by $\mathrm{det}^t$ where
$$
                           t=(Dn_0+1)/p .
$$
We will substitute these vectors in selected core slots. In scalar terms, a substituted slot carries the original one core letter and the $Dn_0$ letters in its coefficients.

**First layer.** Among the degree $p$ monomials in the $v_i$ choose $a_1$ whose normalized first-layer images are independent over $K$ for a single tail letter. Such a choice exists by Section 5 because the $v_i$ are a basis over $K$. Fix this list for all letters and profiles. Each copy of $W$ so obtained transforms in the core by $\mathrm{det}^{pt}$. Before normalization the entries are polynomial.

**Higher layers.** In the free polynomial algebra of the higher variables take the Cauchy summand $\mathbb S_{\nu_j}B_j\otimes\mathbb S_{\nu_j}V_j$. For $j\in\mathcal J$ use (9) on the core factor. In the varying factor $\mathbb S_{\xi_j} B_j$ replace the core basis by the $v_i$ in each of its $(D-j)|\xi_j|$ slots. This operation leaves the fixed multiplier in (9) alone. It produces $\dim\mathbb S_{\xi_j} B_j$ independent polynomial tensors over $K$, each transforming by
$$
                    \mathrm{det}^{w_j+t(D-j)|\xi_j|} .
$$
Indeed the change of basis over $K$ is invertible before the injection (9). In the possible linear layer keep the entire $\operatorname{Sym}^m U$.

**Combining the layers.** In each profile take a basis of the $m(\nu)$ highest vectors of weight $\beta$ in the tensor product of the $W$ factors. Use the full Schur space on the chosen $a_1$ labels in the first layer. Form the polynomials with the indicated substitutions of $v_i$, then apply (12) and finally the common factor $P^{p\beta_1}$ of (13). All substitutions other than (12) have polynomial coefficients in $R$. Thus the outputs are polynomials. Each is highest on $W$ and killed by the mixed raising operators. With
$$
 \begin{aligned}
          r={}&\sum_{j\in\mathcal J} w_j
             +t\left(p k_1+\sum_{j\in\mathcal J}(D-j)|\xi_j|\right)
             +u p\beta_1 ,
 \end{aligned}                                                       \tag{14}
$$
we have constructed at least
$$
               c_\theta m(\nu)\prod_j\dim\mathbb S_{\nu_j}A_j
       \quad\text{copies of}\quad \mathrm{det}^r\otimes\operatorname{Sym}^m U
 .   \tag{15}
$$
by (10). The constant is independent of $\beta$, $W$ and the profile. Here a copy is a $GL(U)$ module in the polynomial algebra over $\mathbb C$.

We need the stronger fact that the union of the resulting bases, including every coefficient of $\operatorname{Sym}^m U$, is independent over $K$. Indeed the selected first-layer variables and all higher normalized variables generate a free polynomial algebra over $K$. In this algebra the multidegrees $k_j$ separate, and Cauchy is a direct sum for the partitions $\nu_j$. Within a summand the changes of basis and the injections used above preserve independence over $K$, and choosing the $W$-highest vectors is an ordinary tensor factor selection. The common clearing factor is nonzero in $K$. This proves the assertion even though the original unnormalized layer degrees can mix in the outputs.

## 7. Completing the core weight

Write $G=\Gamma$ and define
$$
               \eta=G-(r^p)-(0,\ldots,0,m).
$$
This is the highest weight of the Cartan component in
$$
              \mathbb S_G U\otimes
                    (\mathrm{det}^r\otimes\operatorname{Sym}^m U)^* .
$$
Consequently $\mathbb S_\eta U\otimes\mathrm{det}^r\otimes\operatorname{Sym}^m U$ contains $\mathbb S_G U$ by tensor-Hom adjunction and semisimplicity. We check that $\eta$ can be supplied in many ways by ground polynomials.

In (14), the sum of the $w_j$ is at most $(p-1)\sum_{\mathcal J} k_j/p$. The weight in $W$ used by these layers is at least $2\sum_{\mathcal J} k_j$. The possible last linear layer uses $pm$ more boxes of $\beta$. Thus
$$
 \begin{aligned}
          r+m
            &\le \max\left(\frac{p-1}{2p},\frac1p\right)|\beta|
                    +O(\theta|\beta|+\beta_1+1)\\
            &\le \tfrac12 b+O((\theta+\epsilon)b+1) .
 \end{aligned} \tag{16}
$$
Here we used (7), $|\xi_j|\le\theta k_j+O(1)$ and (2). The constants in the errors depend only on $h,q$ and fixed polynomial choices, independently of $\theta,\epsilon$. Since $G_p\ge c-E$, choose first $\theta$ then $\epsilon$ sufficiently small. This makes $\eta$ a partition with $\eta_p\ge b/4$ for large $b$.

Each copy in (15) has total letter degree $pr+m+|\beta|$, divisible by $D$ because it consists of polynomials in degree-$D$ brackets. Also $|G|+|\beta|=Db$, so $D\mid|\eta|$. Apply Lemma 4. Multiplying each copy in (15) by ground polynomials realizes a tensor product over $\mathbb C$ with the ground ring, injectively across all profiles by the independence over $K$. Taking the indicated core component and its highest line preserves independence. All mixed operators still annihilate these polynomials since they kill the ground ring. Their total weight forces exactly $b$ brackets.

Combining (15) over the profiles therefore gives
$$
                  T\ge C_1 b^{N_p-p^2} M .
$$
Together with (6) this proves (3) for $p\ge3$.

## 8. Binary cubics and a consequence for even partitions

Here $p=2$, hence $h=q=1$ and $d=2$. We give the target construction with $n$ brackets and two core weights $G_1\ge G_2$ satisfying
$$
   |G|+|\beta|=3n,\qquad |G_i-n|\le \sigma n,\qquad
                      \beta_1\le \sigma n .   \tag{17}
$$
for a sufficiently small fixed $\sigma>0$. In our application $n=b$, $G=(c,c-E)$, so (17) holds on decreasing $\epsilon$ and taking $b$ large.

The profiles have $k_1+2k_2=|\beta|$, $\nu_j=(k_j)$, and $k_1\le\beta_1$ when $m(\nu)>0$. In the first layer use the determinant of the three columns
$$
               ([x_1 f])_f,\qquad ([x_2 f])_f,\qquad ([y_i f])_f ,
                 \qquad f=x_1^2,x_1x_2,x_2^2 .                      \tag{18}
$$
The first two columns are generically independent, as is seen by giving value one to the two pure ground cubes and zero to the other ground variables. The determinant is invariant under adding either ground column to the third. It therefore spans the single projected first-layer direction over $K$ for each $i$. Its core character is $\mathrm{det}^4$, from $\det(\operatorname{Sym}^2 U)$ and $\det U$.

Take the Cauchy component $\operatorname{Sym}^{k_2}U\otimes\operatorname{Sym}^{k_2}(\operatorname{Sym}^2 W)$ in the second layer. Form the $m(\nu)$ copies as in Section 6 with (18) for the first layer. Use (12) and (13) with the binary cubic discriminant $P$ of degree four and character $\mathrm{det}^6$. For example on values $(A,B,C,D')$ of the four monomials in order, one may take
$$
           A^2(D')^2-6ABCD'+4AC^3+4B^3D'-3B^2 C^2 .
$$
This is killed by the two off-diagonal core replacements by differentiation. We obtain independent copies over $K$ in the sense of Section 6, with
$$
          m=k_2,\quad r=4k_1+12\beta_1,\quad
                     l=n-3k_1-k_2-8\beta_1 .
$$
Here $l$ is the remaining ground bracket count. Normalization has degree zero as an operation on bracket count because $s_{ki}$ is a ratio of polynomials of the same degree.

Now $\eta=(G_1-r,G_2-r-k_2)$ has size $3l$. Its second part $s$ and $l$ are both $n/2+O(\sigma n)$, so $\eta$ is a partition for small $\sigma$. Its multiplicity on the ground is the weight count at $s$ minus that at $s-1$ for $\operatorname{Sym}^l(\operatorname{Sym}^3 U)$. The weights count partitions in an $l$ by $3$ rectangle by the monomial basis. By the Gaussian binomial formula the difference is
$$
        [z^s]\frac{(1-z^{l+1})(1-z^{l+2})(1-z^{l+3})}
                          {(1-z^2)(1-z^3)}
                = H(s)-\sum_{i=1}^3 H(s-l-i),                       \tag{19}
$$
since $s<2l$. Here $H(v)$ counts nonnegative solutions of $2x+3y=v$. It vanishes for negative $v$ and equals $v/6+O(1)$ otherwise, by counting $y$ of a fixed parity. Thus (19) is at least $c_0 n$ for small enough $\sigma$ and large $n$. The tensor argument of Section 7 gives $T\ge c_0 b M$. Since $N_1=1$, this proves the remaining case of Theorem 2.

**Corollary 6.** For fixed $p\ge2$ and $D=p+1$ there exist $\sigma,c_0>0$ such that for large $n$ the following holds. Let $G$ be a partition with $p$ parts, each within $\sigma n$ of $n$. If all parts of $\beta$ are even, $\beta_1\le\sigma n$ and $|G|+|\beta|=Dn$, then
$$
    [s_{(G,\beta)}]h_n[h_D]\ \ge\ c_0 n^{e_p},\qquad
             e_2=1,\quad e_p=N_p-p^2\ \ (p\ge3).                    \tag{20}
$$

**Proof.** Take only the second layer with $\nu_2=(|\beta|/2)$. The type $\beta$ occurs in $\operatorname{Sym}^{|\beta|/2}(\operatorname{Sym}^2 W)$, as is seen by multiplying leading principal minors of the symmetric matrix of brackets. At $p=2$ apply the preceding calculation with $k_1=0$. At $p\ge3$ use (9) on $B_2$, then Sections 5–7 with this one profile, $n$ in place of $b$ and $G$ as given. Only $|\beta|\le(1+p\sigma)n$, $G_p\ge(1-\sigma)n$ and $\beta_1\le\sigma n$ are needed in (16) and the last-part estimate. These hold by assumption and the size equation. Thus a single copy already suffices in (15).

## 9. Removing the other row restrictions

We now prove Theorem 1. Suppose there is a sequence of failures with fixed $q$ and $a\to\infty$. Take $c=b+2$. By [Surplus, Theorem 2](../disjoint-transfer/Surplus.md), $\lambda_a\ge13q$ already suffices. Pass to a subsequence with $e=\lambda_a$ fixed and the parity of $b$ fixed. Let $\rho=\lambda^{\vee,a}$. Then $\rho_1=c-e$ and $|\rho|=2a$.

**Odd width.** By (4) a nonzero source requires the weight $\rho$ to occur in $\bigwedge^a(\operatorname{Sym}^2\mathbb C^a)$. There must be a product of distinct quadratic monomials of this weight. At least $\rho_1-2$ distinct letters other than the first must occur, since only one square of the first letter is allowed. Their total degree is $2a-\rho_1$. Hence among the last $a-1$ entries of $\rho$ at most $a+1-\rho_1$ are zero and at most $2a-2\rho_1+2$ exceed one. Both bounds are constant. All but boundedly many rows of $\lambda$ have length $c-1$. The [bounded-exception theorem](../reverse-growth/Theorem.md) contradicts failure.

**Even width.** Now $S=[s_\rho]h_a[h_2]$, which equals one for $\rho$ with all parts even and zero otherwise. To recall the argument, regard the quadratic brackets as the entries of a generic symmetric matrix. On the open set where the leading principal minors are nonzero, simultaneous additions of earlier rows and columns to later ones reduce the matrix to a diagonal matrix. A highest polynomial is therefore determined by its restriction to this diagonal. There can be at most one monomial of the given weight there and the weight must be even in each part. Products of leading principal minors realize every such partition.

Thus in a failure $S=1$. All parts of $\lambda$ are even. Put $p=q+1$, $D=p+1$, and $\beta=(\rho_2,\rho_3,\ldots)$ omitting zeros. The target is
$$
                T=[s_{(c^q,c-e,\beta)}]h_b[h_D],\qquad
                        |\beta|=b-2p+e .                            \tag{21}
$$
If $\ell(\beta)$ stays bounded along a subsequence, all but boundedly many rows of $\lambda$ have length $c$. Again the bounded-exception theorem applies. Thus $l=\ell(\beta)$ tends to infinity. The parts of $\beta$ are even, so it is a sum, component by component, of pairs of columns $(2^t)$. Set aside one pair of the largest height $l$.

**Handling the other pairs.** We construct highest polynomials in the one algebra $\operatorname{Sym}(\operatorname{Sym}^D(\mathbb C^{p+l}))$. A polynomial using fewer letters stays highest by using the initial letters. For each removed group $\zeta'$ of pairs with $n'=|\zeta'|$ we need the weight $((n')^p,\zeta')$ in $n'$ brackets.

* For a pair of height $t$ take $n'=2t$ and $\zeta'=(2^t)$. By (20) this works for every $t\ge t_0$ with a fixed $t_0$.
* For the finitely many $1\le t<t_0$ take an even common multiple $J$ of the rectangular widths at heights $p$ and $p+t$ in degree $D$, using the [discriminant construction](../harmonic-products/Algebra.md#4-a-multiplier-at-any-fixed-dge2). Remove groups of $J/2$ pairs of the same height $t$. Multiply a rectangle of height $p+t$ and width $J$ by one of height $p$ and width $J(t-1)$, using the constant one for width zero. The resulting weight is $((Jt)^p,J^t)$ and the bracket count is $Jt$.

After removing all these groups let $\zeta$ consist of the unused short pairs. It has bounded size since each of finitely many heights has fewer than $J/2$ pairs left. Combine $\zeta$ with the reserved pair. On subtracting all removed weights, the exact remaining data are
$$
 \begin{aligned}
         \beta_*&=(2^l)+\zeta,\qquad n_*=2p-e+|\beta_*|,\\
         c_*&=n_*+2,\qquad G_*=(c_*^q,c_*-e).
 \end{aligned}                                                       \tag{22}
$$
In particular $n_*\to\infty$, $\beta_{*,1}$ is bounded, $G_{*,i}=n_*+O(1)$ and $|G_*|+|\beta_*|=Dn_*$. All parts of $\beta_*$ are even. Apply (20) once more. This is the reason for reserving a tallest pair. It absorbs every bounded residue, even if $2p-e$ is negative.

Multiplication by the product of the previously chosen nonzero polynomials is injective. We recover exactly (21), since the bracket counts add to $b$ and the removed core weights were all constant. In fact $T\ge c_0 n_*^{e_p}$ tends to infinity, contradicting $T<S=1$. This proves (1).

## 10. Examples and scope

**Moving more than one row.** Take $q$ fixed, $b\equiv2p\pmod4$, $p=q+1$ and $k=(b-2p)/4$. For large $b$ set
$$
                \lambda=((b+2)^{a-1-k},(b-2)^k,0).
$$
Then $\beta=(4^k)$ and $S=1$. The number of boxes moved from $(b^a)$ is $b+2k$, asymptotic to $3b/2$. Theorem 2 gives $T\gg b^{e_p}$. This example lies beyond the fixed-gap estimate of $b+O(\sqrt b)$ moved boxes for even $b$ in the [rectangle paper](../rectangle-window/Comparison.md).

**Growing multiplicities on both sides.** Fix $q=1$ and any $h\ge2$, and take $b$ of the parity of $h+1$. Use $c=b+h+1$ and let the last $h$ rows vanish. Choose $\beta$ with all parts even, $|\beta|=b-(h+1)^2$ and $\beta_1=o(b)$, for example all parts two. The row count fits for large $b$. By (5) the source has core $(c^h)$ and degree $d=h+1$. Applying (20) with core dimension $h$ and $n=a$ gives $S\gg a^{e_h}$. Theorem 2 then gives a growing factor between the two multiplicities. Thus the estimate applies when the source itself has arbitrarily large multiplicity.

**Where the proof stops.** Already for cubic forms after complementation, the source can have large multiplicities and its labels need not consist of paired columns. Multiplication in Section 9 carries independent vectors from the reserved group, but it supplies no general bound on how fast the source grows when the removed groups are put back. The quantitative argument in Sections 4–8 avoids this problem when the remaining deficits have small maximum and the core lengths are close to the bracket count. It does not treat a general list of large and small deficits together. Moreover the frame, rectangle widths and thresholds in that argument depend on the gap. We handle the dependence on the gap for (1) in the next sections. The multiplicity issue remains.

## 11. A uniform first-row theorem

We now give a quantitative version of the ground argument. This allows us to remove the fixed-gap hypothesis from (1).

**Theorem 7.** For all sufficiently large $b$, simultaneously for all $1\le a\le b$ and all $\lambda\vdash ab$,
$$
                \boxed{\quad \lambda_1\le b+2
                             \quad\Longrightarrow\quad S\le T .\quad}    \tag{23}
$$
There is no numerical onset in this statement. In addition to Theorem 1 and the full-column comparison we use the [interpolation draft, Theorem A](../slot-interpolation/main.tex) and the [mixed](../mixed-center/Mixed.md) [harmonic model](../harmonic-products/Algebra.md#1-harmonic-realization). We will explain separately how each enters. Theorem 2 remains a fixed-parameter estimate.

The issue is uniformity as the smaller of $a$ and $q$ grows more slowly than every positive power of $b$. A fixed-dimensional existence argument gives no control on that scale. We first prove that the required ground degree can be bounded by a polynomial in the dimension, form degree and number of tensor slots.

**Lemma 8.** Let $r\ge3$, $D\ge4$, $U=\mathbb C^r$, $Z=(\operatorname{Sym}^D U)^*$, $R=\mathbb C[Z]$. There are an absolute $A$ and a unit vector $F\in Z$ depending only on $r,D$ with the following property. Let $V$ be a unitary $SU(r)$ subrepresentation of a tensor product of $k$ factors $U$ or $U^*$, with central action $\zeta^v$ at $\zeta I$. For
$$
           n\ge(r+D+k)^A,\qquad Dn+v\equiv0\pmod r ,
$$
evaluation at $F$ maps $(R_n\otimes V)^{SL(U)}$ onto $V$. This also holds for direct sums with multiplicity and the same slot and character bounds. For $V$ trivial we can choose a ground invariant nonzero at $F$.

In this lemma and its proof all powers in bounds are absolute. Write $H=r+D$ and use Frobenius norm for matrices. On symmetric tensors use the induced Hilbert norm. We first isolate a balanced vector uniformly separated from its other unitary translates outside small central neighborhoods.

### 11.1. A quantitative perturbation

Take the normalized Fermat form $F_0=r^{-1/2}\sum_i x_i^D$ on the dual letters. For every infinitesimal matrix $X$ the orthogonality of the monomials in the orbit derivative gives
$$
 \|XF_0\|^2
     =\frac1r\left(D^2\sum_i|X_{ii}|^2+
                       D\sum_{i\ne j}|X_{ij}|^2\right)
      \ge H^{-1}\|X\|^2 .                                          \tag{24}
$$
In general the operator norm on $Z$ is at most $D\|X\|$ by the tensor product rule. Form a unit vector $w$ in the normal space by listing the distinct normalized monomials $x_i^{D-2}x_j^2$ and $x_i^{D-2}x_j x_k$ with indices distinct in each expression. Give them distinct consecutive positive integer coefficients starting at one, then normalize.

For a nonscalar monomial unitary $g_0$ with $D$th roots of unity on its nonzero entries,
$$
                           \|g_0w-w\|\ge H^{-8}.                    \tag{25}
$$
Indeed a nonidentity permutation moves some two-element support. The coefficient magnitudes then differ by at least the inverse of the normalizing factor. If just phases act, a nonscalar choice moves at least one monomial by the comparison in Lemma 3, by a phase differing from one by at least $2\sin(\pi/D)$. There are at most $2r^3$ monomials, so the normalization costs at most $(2r^3)^{3/2}$, sufficient for (25).

Take $t=H^{-M}$ with $M$ a sufficiently large absolute integer. There is a balanced unit vector
$$
                 F=F_0+t w+O(H^3t^2).                               \tag{26}
$$
Here are uniform details. For traceless Hermitian $A,B$ let $\Phi(A)$ be the functional of $B$ with value $\langle f,Bf\rangle$ at $f=\exp(A)(F_0+t w)$. Use the real Frobenius pairing to identify the functional with a matrix. Orthogonality to the infinitesimal orbit gives $\|\Phi(0)\|\le Ht^2$. The derivative $J$ at $A=0,t=0$ has least eigenvalue at least $2/H$ by (24). On $\|A\|,t\le H^{-2}$ the derivative in $A$ differs from $J$ in operator norm by at most $C H^3(\|A\|+t)$. Indeed each of two differentiations of the matrix exponential costs at most a factor $D$ in its power series bound $e^{D\|A\|}$, and the testing matrix of norm one costs at most another $D$. Thus $A\mapsto A-J^{-1}\Phi(A)$ contracts the ball $\|A\|\le2H^2t^2$ into itself. Exponentiating the solution and normalizing gives (26). These estimates hold for every sufficiently large $M$ with constants independent of it.

### 11.2. Separation from the center

For $g\in SU(r)$ we claim
$$
 |\langle gF,F\rangle|>1-t^4/2
       \quad\Longrightarrow\quad
       \min_{\zeta^r=1}\|g-\zeta I\|<H^{-10}.                        \tag{27}
$$
Multiply $g$ by a scalar phase to obtain a unitary $u$ with $\|uF-F\|\le t^2$. This is possible since scalar unitaries act by the $-D$th power. Then $\|uF_0-F_0\|\le3t$. The real part of the sum of the $D$th powers of the entries of $u$ is at least $r(1-9t^2/2)$ by the Fermat formula. Each row contributes at most the $(D-2)$nd power of its largest modulus by the squared row norm. It follows that in each row the largest modulus is $1-O(rt^2)$, and the sum of the squares of the other moduli is $O(rt^2)$. The large entries lie in different columns by unitarity. The real part of the $D$th power of each large entry is at least $1-O(rt^2)$, by bounding the contribution of the remaining entries in that row. Its phase therefore lies within $O(\sqrt r\,t)$ of a $D$th root of unity.

Consequently $u=g_0\exp X$ with $g_0$ a monomial unitary fixing $F_0$ and $\|X\|\le C H^2t$, by the local unitary logarithm. Project $uF-F$ onto the normal space in (26). The term $g_0XF_0$ projects to zero because $g_0$ preserves the orbit tangent space. The remaining error after $t(g_0w-w)$ is $O(H^6t^2)$, by the exponential series and (26). Thus (25) forces $g_0$ scalar for sufficiently large $M$. Finally $g$ is within $O(H^2t)$ of a scalar unitary. By the determinant condition that scalar is within $O(r H^2t)$ of an $r$th root of unity, using the telescoping determinant difference on unitary columns. This proves (27). Fix one $M$ large enough for all these estimates.

## 12. Projection with a polynomial degree bound

**Proof of Lemma 8.** For $v_0\in V$ use the equivariant map
$$
              z\longmapsto\int_{SU(r)}g v_0\,\langle gF,z\rangle^n\,dg .
$$
We show that at $F$ the resulting operator has positive definite Hermitian part. The central translates of the integrand coincide by the congruence of Lemma 8.

Write $a(g)=\langle gF,F\rangle$. In $\|X\|\le 2H^{-10}$ with $X$ traceless skew-Hermitian, balance, (24) and (26) give
$$
 \begin{aligned}
  a(\exp X)&=1-\tfrac12\|XF\|^2+O(H^3\|X\|^3),\\
  |a(\exp X)|&\le \exp(-c\|X\|^2/H),\qquad
                  |\arg a(\exp X)|\le C H^3\|X\|^3 .
 \end{aligned}                                                       \tag{28}
$$
Indeed $\|XF\|\ge\|X\|/(2\sqrt H)$ and the Taylor remainder is bounded by $e^{D\|X\|}D^3\|X\|^3/6$. The logarithm about a central point at distance below $H^{-10}$ is traceless, since its trace is an integral multiple of $2\pi i$ with absolute value less than one. Its norm is between the distance and twice the distance, by the eigenangle formula.

On each central ball of matrix radius $n^{-2/5}$, the Hermitian part of the integrand operator is at least $\tfrac12|a|^n I$. In fact the phase error is $O(H^3 n^{-1/5})$ and the error from the action on $V$ is at most $2k n^{-2/5}$, by the tensor product rule. Both are small for $A$ large. These balls are disjoint and inside the charts of (28). On the ball of radius $1/n$ about the identity we also have $|a|^n\ge1/2$ by (28).

The Haar probability of that last ball is at least $(1+2n\sqrt r)^{-2r^2}$. A maximal $1/n$-separated set in the group has at most $(1+2n\sqrt r)^{2r^2}$ elements by packing ambient real balls of half that radius. The balls of radius $1/n$ cover and have equal measure. Outside all the $n^{-2/5}$ balls, the norm of the integral is at most
$$
                 \exp(-c n^{1/5}/H)+\exp(-n H^{-4M}/2)              \tag{29}
$$
by (27) and (28). This is less than one quarter the indicated lower bound for the Haar probability, by choosing $A$ large. Indeed $H,k\le n^{1/A}$ and the negative exponents dominate $2r^2\log(1+2n\sqrt r)$ uniformly. The integral at $F$ is therefore invertible. Complexification of the invariant tensor gives the assertion.

**Corollary 9.** There is an absolute $B$ such that for $r\ge3$, $D\ge4$, every partition $\eta$ of length $r$ with
$$
                D\mid|\eta|,\qquad \eta_r\ge(r+D)^B
$$
occurs in $\operatorname{Sym}^{|\eta|/D}(\operatorname{Sym}^D\mathbb C^r)$.

**Proof.** Choose an even integer $L$ between $2(r+D)^A$ and $4(r+D)^A$. At every height $3\le i\le r$ the trivial representation in Lemma 8 at $n=iL$ supplies the rectangle of width $DL$. For height two use a rectangle of width $2D$ by the construction just below, and take its $L/2$ power. Height one is immediate.

Reduce the column counts at heights below $r$ modulo $DL$ and remove all columns of height $r$ for the moment. Call the remaining partition $\alpha$, with $k=|\alpha|\le r^2 DL$. Set $n=(k+r\eta_r)/D$, integral by the reductions. Lemma 8 applies to $\mathbb S_\alpha U^*$ since $Dn-k=r\eta_r$ and $B$ can be chosen so that $n\ge(r+D+k)^A$. An invariant tensor gives a nonzero $SL(U)$ homomorphism from $\mathbb S_\alpha U$ into $R_n$. Its $GL(U)$ type is $\alpha+(\eta_r^r)$ by total degree. Restore the removed shorter rectangles by multiplication.

**A useful rectangle.** For $m\ge2$ and $i\le\binom{2m}m/2$, a rectangle of width $2m$ and height $i$ occurs in $2i$ brackets of degree $m$. Use the complementary subsets in the [ground invariant construction](../unequal-rows/Ground.md). Pair up $2i$ sites, assigning to each pair a different unordered pair of complementary $m$-subsets of $[2m]$, one subset at each site. For each index take a determinant on the sites containing it, in order of the site pairs. Symmetrize the product of these $2m$ determinants. On $i$ basis vectors each repeated twice, sites with identical vectors must carry disjoint subsets for a nonzero term. Hence they form an assigned pair. All determinants then have the same sign and at least one assignment survives. This gives the height-two choice above and will also be used in the second layer.

## 13. Even width when the gap grows

We work along any sequence with $q\to\infty$ and $b$ growing faster than every fixed power of $q$. In a putative failure, Section 9 again gives $0\le e<13q$. Put $p=q+1$, $D=p+1$. At even $b$ with $S>0$ we have (21) and $S=1$. We must deal with arbitrary sizes of the even parts of $\beta$. All polynomial bounds in this section have absolute exponents.

**A second-layer estimate.** For any core dimension $r\ge p$ and even partition $\omega$ (all parts even), let $G$ have $r$ parts and $|G|+|\omega|=Dn$. Suppose $G_r\ge\omega_1$. The following is sufficient for the occurrence of $(G,\omega)$ in $n$ brackets of degree $D$. Put $k=|\omega|/2$ and write $k=2rf+s$, $0\le s<2r$. When $f>0$ require $r\le\binom{2(D-2)}{D-2}/2$. Always require
$$
 \begin{aligned}
   &r\le\binom{2D}D/2,\\
   &G_r-2(D-2)f-2Dr\omega_1-(D-2)s\ \ge\ (r+D)^B .
 \end{aligned} \tag{30}
$$
Use zero for the largest part of the empty partition.

Indeed take the second-layer Cauchy summand with row index $(k)$. The $W$ factor contains $\omega$ by the quadratic minors. In $\operatorname{Sym}^k(\operatorname{Sym}^{D-2}U)$ take $f$ copies of the width $2(D-2)$ rectangle of Section 12 and the Cartan factor $\operatorname{Sym}^{(D-2)s}U$ from the remaining $s$ brackets. Multiplication by the rectangles is injective. Normalize with a ground rectangle of width $2D$ in (12), clearing by (13). Since no first-layer variable was selected, the entire second-layer space remains independent over $K$. The core representation is now
$$
          \mathrm{det}^{2(D-2)f+2Dr\omega_1}\otimes
                                   \operatorname{Sym}^{(D-2)s}U .
$$
The last part after the subtraction in Section 7 is precisely the left side of the second inequality in (30). The ground size is divisible by $D$ by the same letter count. Corollary 9 and the tensor argument give the result. A variant avoids the second-layer rectangle when the tail is small. Take $f=0$, $s=k$ without division, dropping the requirement $s<2r$. The proof then uses just the Cartan factor.

**Separating the heights.** Write $\beta$ as paired columns of heights $t$. Take $T_0=p^{10}$, an integer. For each $t<T_0$ remove as many groups of $D$ pairs as possible, temporarily leaving all pairs of height at least $T_0$ in place. A removed group has tail $( (2D)^t)$ and costs $2Dt$ brackets with core weight $((2Dt)^p)$. Its existence follows from Section 9 with $J=2D$, now using the explicit rectangles of Section 12. All heights $p+t$ here are polynomial in $p$, hence eventually below $\binom{2D}D/2$.

Let $\beta_*$ be the remaining tail. It consists of the tall pairs and a short remainder of size at most $2D T_0^2$. The prospective $G_*,n_*$ are given by (22) with this $\beta_*$ in place of the reserved-pair formula. In particular
$$
                    \beta_{*,1}\le |\beta_*|/T_0+2D T_0 .           \tag{31}
$$
Take an absolute integer $L>B+40$. If $|\beta_*|\ge p^L$, then $n_*\sim|\beta_*|$ and the smallest core part $n_*+2-e$ is asymptotic to $|\beta_*|$. Apply (30) with $r=p$ and $\omega=\beta_*$. Indeed $2(D-2)f\le|\beta_*|/2$, the clearing cost in (31) is $o(|\beta_*|)$ after multiplication by $2Dp$, and $(D-2)s=O(p^2)$. This gives the remaining polynomial. Multiplying the removed groups proves $T>0$.

**When short heights carry the mass.** Suppose instead $|\beta_*|<p^L$. The removed groups account for $b-O(p^L)$ boxes by (21). Some single height $t<T_0$ accounts for at least $b/(2T_0)$ boxes. Put back all its groups, say $R$ pairs. Thus $2R$ grows faster than every fixed power of $p$. Write the retained tail as
$$
                            \widetilde\beta=((2R)^t)+\zeta .
$$
Initially $\zeta=\beta_*$. We must ensure that the last of the original $p$ core entries still dominates the first entry of this tail after the removals. The precise requirement, by (22), is
$$
                 |\widetilde\beta|-\widetilde\beta_1
                                      \ge 2e-2p-2 .                \tag{32}
$$
This holds automatically for $t>1$. At $t=1$, restore further removed groups of heights greater than one to $\zeta$ until (32) holds if necessary. Each increases the left side by at least one, and the original partition satisfied (32). Groups of height one have no effect on it. At most $O(p)$ additional groups are needed, so $|\zeta|$ is still polynomial in $p$.

Use the remaining count $n_*=2p-e+|\widetilde\beta|$. Include the first $t$ tail entries in the core, giving dimension $r=p+t$ and partition
$$
       G=\big((n_*+2)^q,n_*+2-e,2R+\zeta_1,\ldots,2R+\zeta_t\big),
       \qquad \omega=(\zeta_{t+1},\zeta_{t+2},\ldots).
$$
Here missing parts are zero. The core has last part at least $2R$. All costs in the variant of (30) with $f=0$ are polynomial in $p$, and $r$ is eventually below the rectangle threshold. Thus (30) applies again. Restoring the other groups by multiplication gives $T>0$, as required. This argument needs no fixed list of possible exceptional heights.

## 14. Odd width when the gap grows

We first record that $S\le1$ also at odd width under the first-row bound. For $r$ letters the identity
$$
 \det\big(x_i^{r-j}+(-1)^{j-1}x_i^{r+j}\big)_{i,j=1}^r
       =\det(x_i^{r-j})_{i,j=1}^r
                      \prod_{i\le j}(1+x_i x_j)                    \tag{33}
$$
follows by divisibility and degree. The left side is alternating. Each row vanishes at $x_i^2=-1$ and two rows become proportional at $x_i x_k=-1$. The product of these factors and the Vandermonde has the maximum possible degree and the lowest-degree term fixes the constant. On expanding by columns, each choice of high exponents yields a different set of exponents. Dividing by the Vandermonde and using the Weyl formula therefore gives coefficients of absolute value at most one. The product on the right is the character of the exterior algebra of the symmetric square, so (4) proves the bound.

Continue with $q\to\infty$, $b$ growing faster than any fixed power of $q$, and $e=\lambda_a<13q$. Assume $b$ odd and $S>0$. With $\rho$ as in Section 9, move the reference width from $b+2$ to the even width $c'=b+1$. Set $p=q+1$, $D=p$. On $b$ padded rows the deficits and excesses at $c'$ are
$$
   (G,\omega),\quad (1^s),\qquad
       G=((c')^q,c'-e),\quad
       \omega=(\rho_2-1,\rho_3-1,\ldots)_+ ,
$$
where the subscript keeps just positive parts, and $s$ counts zeros among $\rho_2,\ldots,\rho_a$. The distinct quadratics argument of Section 9 gives
$$
      s\le a+1-\rho_1=e-p,\qquad
           |\omega|=e-p+s,\qquad L=|\omega|+s=O(p).                  \tag{34}
$$

**The mixed algebra.** Dualize the site representation and twist by $\mathrm{det}^{c'}$ as in (4). Since $c'$ is even, the permutation character is still trivial. By the [rational Cauchy identity](../mixed-center/Mixed.md#1-rational-cauchy-identity) and [harmonic realization](../harmonic-products/Algebra.md#1-harmonic-realization), $T$ is the dimension of the following highest space. Use positive letters $x,y$ for the core $U$ and tail $W$ of dimensions $p,\ell(\omega)$ and negative letters $z$ for $s$ excess coordinates. Use $b$ brackets with positive degree minus negative degree $D$ in each. Require highest weights $(G,\omega)$ and $(1^s)$ and impose all contractions $\partial_x\partial_z,\partial_y\partial_z$, each acting within one bracket at a time by the product rule. The total number of letters in the two alphabets is at most $b$ by construction, as required by the identities.

Use only the ground $[f(x)]$ of degree $D$ and two layers
$$
         [y_i f(x)]\quad(\deg f=D-1),\qquad
         [z_i f(x)]\quad(\deg f=D+1).
$$
No generator used contains both $y$ and $z$, so all the contractions between them vanish. Take $F$ from Lemma 8 and a ground invariant $P$ nonzero there with polynomially bounded bracket count $l$ and character $\mathrm{det}^u$. This is possible by Lemma 8 with $V$ trivial since $D=p$, and then $u=l$.

**Two projections.** Normalize the $y$ layer by (12). For the $z$ layer let $B_{ki}$ be the derivation sending a ground generator $[f]$ to $[z_i x_k f]$ and set
$$
      d_{ki}=\frac{B_{ki}P}{(l+u)P},\qquad
         [z_i f]\longmapsto [z_i f]-\sum_k d_{ki}[\partial_{x_k}f] .
                                                                    \tag{35}
$$
Indeed contracting $B_{ki}P$ in $x_h,z_j$ gives $\delta_{ij}$ times $(l\delta_{hk}+x_k\partial_{x_h})P$. Here $l$ comes from differentiating the extra $x_k$ at each possible ground factor. Thus the contraction of $d_{ki}$ is $\delta_{ij}\delta_{hk}$, proving (35) kills that layer's contractions. The mixed raising operators for $y$ kill the $z$ formulas, and the $x,z$ contractions kill the $y$ formulas. Both substitutions are equivariant for the three separate linear groups. In (35) the images $B_{ki}P/P$ transform like $x_k z_i$, paired with the dual index of the derivative.

At the fixed ground value $F$, these operations project the spaces of first-layer variables onto spaces of dimensions
$$
                   \dim\operatorname{Sym}^{D-1}U-p,\qquad
                   \dim\operatorname{Sym}^{D+1}U-p
$$
per respective tail letter. This follows from the right inverse equations just as in (11). The surviving variables in the two layers are independent because the original layers are separate. These dimensions exceed $\ell(\omega)$ and $s$ respectively for large $p$ by (34).

**Preserving a nonzero image.** Let $E$ be the space of highest vectors on $y,z$ of types $\omega,(1^s)$ in the free product of the two layers, using $|\omega|$ and $s$ generators respectively. It carries a core representation with
$$
                      k_0=(D-1)|\omega|+(D+1)s
$$
tensor slots. At $F$ the joint projection on $E$ is nonzero by Cauchy, since there are enough surviving labels for both partitions. The products of initial minors on independent surviving labels give an explicit choice.

It matters that a core component selected before projection might be lost. We therefore prescribe the value of a tensor at $F$. Put $\alpha=(e^q,0)$, so $G=\alpha+((c'-e)^p)$. Take
$$
               n=b-(l+1)L,\qquad V=E\otimes\mathbb S_\alpha U^* .
$$
The tensor-slot bound $k_0+|\alpha|$ is polynomial in $p$. Further,
$$
                  Dn+k_0=|G|-p u L ,
$$
using (34). This verifies the central congruence $Dn+k_0-|\alpha|\equiv0\pmod p$. Since $n$ grows faster than any fixed power of $p$, Lemma 8 supplies an invariant tensor whose value at $F$ survives the joint projection on $E$. The statement with multiplicity spaces follows by applying the lemma on each copy separately.

Apply the projections to its layer factors and clear by $P^L$, one possible denominator per layer generator. This is an equivariant operation, and the image is nonzero since $P(F)\ne0$. The tensor gives a nonzero $SL(U)$ map from $\mathbb S_\alpha U$ into the desired harmonic space with $b$ brackets. The core degree is $|G|$, so its core type is $G$. A highest vector in this image is killed by the mixed raising operators as well, proving $T>0$. Together with (33) this proves the comparison in this range.

## 15. Joining the ranges

**Proof of Theorem 7.** The diagonal $a=b$ is equality. Suppose there is a sequence of failures with $a<b$, $b\to\infty$ and $\lambda_1\le b+2$. By (4), Section 9 and (33) we have $S=1$ and $T=0$ on this sequence. The number of boxes among the first $b$ columns satisfies
$$
                  N_b=\sum_i\min(\lambda_i,b)\ge a(b-2).
$$
By [Theorem A of the interpolation draft](../slot-interpolation/main.tex), a failure requires $q N_b<b^2\exp(C\sqrt{\log b})$ for large $b$. Since $a+q=b$, this implies
$$
                  \min(a,q)\le 4\exp(C\sqrt{\log b}) .              \tag{36}
$$
Pass to a subsequence on which the same term is smaller. The larger degree $b$ grows faster than every fixed power of that smaller term.

If the smaller term is $q$, either it is fixed on a subsequence, contradicting Theorem 1, or it tends to infinity. The full-column bound gives $e<13q$ in the latter case. Sections 13 and 14 contradict failure for each parity.

If the smaller term is $a$, then the size equation implies
$$
                         \lambda_a\ge b-2(a-1).
$$
For $a\ge4$ this exceeds $(2a)^B$ eventually by (36). Corollary 9 at $r=D=a$ gives $T>0$ directly.

For completeness, at $a=1,2,3$ it suffices to check $4\le b\le7$. At $b\ge8$ subtract four from all $a$ rows, which is possible by the last-part bound. The source is unchanged by (4) since the complementary partition and parity are unchanged at $b-4$. For the target multiply by a highest vector of weight $(4^a)$ in four brackets of degree $a$. Such a vector occurs for all three values of $a$. Here are the small checks. Each entry gives the number of labels with $S=1$ and the minimum $T$ on those labels, in that order.
$$
 \begin{array}{c|cccc}
    a\backslash b&4&5&6&7\\\hline
    1&(1,1)&(1,1)&(1,1)&(1,1)\\
    2&(2,1)&(1,1)&(2,1)&(1,1)\\
    3&(3,1)&(2,1)&(3,1)&(2,1)
 \end{array}
$$
One reproducible calculation uses $C_{n,d}(w)=[x^w]h_n[h_d]\left(x\right)$, starting with $C_{0,d}(w)=\mathbf1_{w=0}$. Take zero outside nonnegative weights and use
$$
           n C_{n,d}(w)=\sum_{j=1}^n
                   \sum_{u\ge0,\ |u|=d} C_{n-j,d}(w-ju),
$$
by logarithmically differentiating the symmetric power series. Alternate at $w_i=\lambda_i+\pi(i)-i$ over permutations of the $a$ indices by the Weyl formula. The rectangle at $b=4$ gives $T=1$ for each $a$ here. This completes the proof of (23).

**Limit of the uniform theorem.** The interpolation input reduces the small first-row range to two regimes. In one the whole desired target weight has a long last row relative to its dimension. In the other the ground dimension can be of the order of the gap, even though the original partition has nearly $b$ rows. Extending (23) to unrestricted first rows would require additional multiplicity estimates. The argument for (23) uses $S\le1$ essentially, and the separate gain (3) only covers the stated distributions of deficits. None of these implications establishes injectivity for the canonical map or resolves the unrestricted ordinary comparison.
