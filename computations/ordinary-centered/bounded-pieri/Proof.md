# Bounded multiplicities in determinant coefficient maps

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Results

For a list $d=(d_i)$ of nonnegative integers with $\sum d_i=rk$, let $V_r(d)$ be the span of products of $k$ maximal minors on $r$-component columns $v_i$, having degree $d_i$ at column $i$. Equivalently it is the space of special linear invariants in that multidegree. For $r=1$ the minors are individual coordinates. Let $m=(m_i)$ be nonnegative with $\sum m_i=k$. Adjoin $g$ rows of variables $x_{ji}$ above the old rows. Consider
$$
 \begin{aligned}
   C_{r,g}(m,d)\colon V_{r+g}(d+gm)&\longrightarrow V_r(d),\\
   P&\longmapsto \left[\prod_{j=1}^g\prod_i x_{ji}^{m_i}\right]P .
 \end{aligned}                                                        \tag{1}
$$
Only columns with $m_i>0$ are called marked.

**Theorem 1.** Fix positive integers $r,g,M,L$. There is $k_0$ depending only on these four integers such that
$$
 \boxed{\quad k\ge k_0,\quad k\text{ even},\quad
         m_i\le M,\quad d_i\le L\ \text{at every marked column}
           \quad\Longrightarrow\quad C_{r,g}(m,d)\text{ is onto}.\quad}  \tag{2}
$$
The number of columns and the degrees at unmarked columns are unrestricted. The threshold is nonexplicit. For one new row this gives a bounded-multiplicity version of a Pieri projection in **every fixed rank**, including the squarefree case $M=1$.

For odd $k$ and $g\ge2$ the map is zero, by swapping two new rows. For **odd** $k$ and $g=1$ we obtain exactness at the middle term for sufficiently large $k$ under the same bounds,
$$
      V_{r+1}(d+m)\ \xrightarrow{C_{r,1}(m,d)}\
      V_r(d)\ \xrightarrow{C_{r-1,1}(m,d-m)}\ V_{r-1}(d-m).             \tag{3a}
$$
Here $r\ge2$, and the outgoing map is set to zero if some $d_i<m_i$. The composition is zero since swapping the two extracted rows acts by $-1$. The rank-one case has the direct description in Section 5.

**Application to adjacent powers.** Fix $r\ge1$, let $b=a+1$, and suppose $\lambda\vdash ab$ gives a failure
$$
                        [s_\lambda] h_a[h_b]>[s_\lambda] h_b[h_a].
$$
Take any nonzero letter highest vector $F$ of type $\lambda$ in the kernel of the averaged one-letter transfer. Use $a$ letters and slots. A bracket $[I]$ is a signed determinant differential on the first $a-r$ letter coordinates omitting the $r$ slots in $I$.

**Theorem 2.** There are constants $A,H$ depending only on $r$ such that for $a\ge A$ every product of brackets nonzero on $F$ has the following property. View each factor as its $r$-set of omitted labels, allowing repetitions. There cannot be $H$ subcollections with pairwise disjoint label sets, each with more factors than distinct labels. We call such an excess of factors a Hall violation.

Moreover, one can choose a product $B$ of bounded size with $BF\ne0$ such that **every** further product on labels disjoint from $B$, nonzero on $BF$, admits a system of distinct representatives. In particular its factors can be assigned different labels from their respective omitted sets. If the maximum incidence of any label in an original nonzero product is $D$, the number of factors minus the number of labels is at most $O_r(D)$, also on every subcollection.

This bound has no first-row condition and allows arbitrary order of differentiation. It leaves open products admitting distinct representatives and the factors using labels of $B$. It does not settle the unrestricted comparison.

## 2. A restriction of invariant functions

The argument extends the [closed orbit and normal coefficient method](../marked-factors/Extension.md#2-common-factors-at-a-closed-orbit) to several degrees. Each kind of input has its own determinant twist.

Take $U$ of dimension $r$, $D=U\oplus\langle z_1,\ldots,z_g\rangle$ and $Z=z_1\cdots z_g$. Take a finite list of pairs $(m_i,d_i)$, temporarily of fixed length, omitting $(0,0)$ entries which do not affect (1). Put
$$
 \begin{aligned}
  X_i&=\operatorname{Sym}^{d_i+g m_i}D\otimes\det_D^{-m_i},
                     &X&=\bigoplus_i X_i,\\
  F_i&=Z^{m_i}\operatorname{Sym}^{d_i}U\otimes\det_D^{-m_i},
                     &F_0&=\bigoplus_i F_i .
 \end{aligned}
$$
Use $G=\mathrm{GL}(D)\times\{1,-1\}$, where the extra sign $\zeta$ acts by $\zeta^{m_i}$ on component $i$. Write $\chi(A,\zeta)=\zeta$. The torus scaling the $z_j$ independently with $U$ fixed has fixed space $F_0$. Use its centralizer $H$ in $G$. On $F_i$ the action is the one on $\operatorname{Sym}^{d_i}U\otimes\det_U^{-m_i}$ times the sign $\zeta^{m_i}$.

Put $\mathcal A=\mathbb C[X]^G$, $\mathcal B=\mathbb C[F_0]^H$. We prove that $\mathcal B$ modulo the image of $\mathcal A$ has finite dimension. Here the quotient is a vector space and an $\mathcal A$-module. Polynomial degrees distinguish different list entries, including repetitions.

For one new row also consider the spaces of functions transforming by $\chi$ on both sides. In the smaller space impose the additional requirement of vanishing when, for some splitting $U=\langle y\rangle\oplus U'$, every component is of the form
$$
                 (z_1 y)^{m_i} q_i,\qquad
                          q_i\in\operatorname{Sym}^{d_i-m_i}U'.         \tag{3}
$$
A negative exponent in the symmetric power means the zero space. Suppress choices of determinant bases throughout. We prove the same finite-dimensional cokernel assertion for this restricted module. Necessity of (3) follows by exchanging $z_1,y$ and taking $\zeta=-1$. This fixes the displayed list and negates a $\chi$-function.

We use reductive invariant theory, including finite generation, exactness of invariants and the unique closed orbit in an affine quotient fiber, as in [Brion, Kraft and Schwarz](https://www-fourier.univ-grenoble-alpes.fr/~mbrion/LunaSlice.pdf). We use the affine minimum criterion of Kempf and Ness, as described in [Hoskins, Sections 2–3](https://www.math.ru.nl/~vhoskins/Kempf_Ness.pdf). A closed orbit has a minimum for a unitary norm. A vector is a minimum if its norm has zero first derivative along all Hermitian directions. Two minima on the same orbit differ by a compact group element. The statements with the extra signs follow by a finite union of compact translates.

## 3. The common lines of a minimum

Choose compatible unitary tensor norms. If $s\in F_0$ is an $H$-minimum then it is a $G$-minimum. Indeed averaging a Hermitian direction over the compact part of the displayed torus leaves its first norm derivative at $s$ unchanged and gives a direction of $H$.

Take $s\ne0$ such a minimum. Some nonzero component must have $m_i>0$, since otherwise the center scales the nonzero components with strictly positive weights. Call a line $L=\langle v\rangle$ common if in the ordinary symmetric powers each component $s_i$ is divisible by $v^{m_i}$. The $g$ prescribed lines are common. In an orthonormal basis starting with a unit vector $v$, the norm condition for scaling this line is
$$
                \sum_{i,j}(j-m_i)\,\|s_{i,j}\|^2=0 ,
$$
where $s_{i,j}$ is the part of exponent $j$ on that line. For a common line all terms are nonnegative. Therefore each component has exponent exactly $m_i$ on that line, including zero exponent for all unmarked components. Any other common line is orthogonal to it. Indeed in a nonzero component with $m_i>0$ remove the $v$ power. A different linear factor must divide the remaining polynomial, which uses only the orthogonal complement. The common lines are consequently a finite orthogonal set.

In an adapted basis every permutation of the common lines, acting trivially on their complement, with $\zeta$ its sign, fixes $s$. A unitary transporter between two minima in $F_0$ carries the common lines to the common lines. We can correct it by one of these permutations to preserve each prescribed line, and then it belongs to $H$. Thus distinct closed $H$ orbits give distinct closed $G$ orbits. The null cone for $H$ is the intersection of $F_0$ with the null cone for $G$, by taking the closed orbit in each fiber.

Consequently $\mathcal B$ is finite over $\mathcal A$. Indeed the null cone equality and the Nullstellensatz put a power of each positive-degree generator of $\mathcal B$ in the ideal generated by the positive-degree restrictions in $\mathbb C[F_0]$. Averaging the coefficients puts that power in $\mathcal A_+\mathcal B$. The quotient is finite dimensional and the module claim follows by induction in degree. Over each closed quotient point there is at most one closed point of the smaller quotient.

## 4. Restriction in high degree

Write $K=G_s$, $K_0=H_s$. These stabilizers are complexifications of their compact parts. For instance for $u\exp(A)$ fixing $s$, with $u$ compact and $A$ Hermitian, convexity of the squared norm along $\exp(tA)s$ between the two minima forces $As=0$. This follows at once by diagonalizing $A$ in the representation. We can check stabilizer equivariance on the compact subgroups.

Put $N=(T_s Gs)^\perp$ in $X$, and $N_0=N\cap F_0$. These are normal spaces for the two orbits. Indeed the torus-fixed part of the larger tangent space is the smaller tangent space, by taking fixed vectors in the tangent map from the Lie algebra. For each common line $L$ let $\pi_L$ be the projection to exponent $m_i$ there in each component $i$. It preserves $N$ since it is averaging over a circle in the stabilizer. The projections commute, and the compact stabilizer permutes them. For a set $I$ of $g$ common lines put
$$
                      N_I=\Big(\prod_{L\in I}\pi_L\Big)N.
$$
For the prescribed set this is $N_0$.

Consider first an invariant on $F_0$ vanishing to order at least $j$ on $Hs$. Its order-$j$ normal coefficient at $s$ is a $K_0$-invariant homogeneous polynomial on $N_0$. Transport it to each $N_I$ by a permutation of common lines with its correcting sign. This is well-defined. In fact a transporter preserving the prescribed set can be composed with a permutation within that set to preserve the individual lines. The latter permutation, with correcting sign, is the identity on $N_0$. Any two prescriptions agree on the intersection. A permutation in their union carrying one set to the other fixes the intersection pointwise, since the exponents there equal $m_i$ at every line of the union.

For the $\chi$ case we have $g=1$. Transport with the character included. On intersections of two different $N_I$ the prescriptions are zero. To see this first take the prescribed line and one other common line. For a vector $n$ in the intersection, $s+t n$ has form (3) in adapted coordinates. The order-$j$ coefficient in $t$ is zero, and transport gives the assertion for any pair.

In either case write $p_I$ for the prescribed polynomial. For a nonempty collection $\mathcal J$ of the sets $I$, write $p_{\mathcal J}$ for the common restriction to their intersection and $\pi_{\mathcal J}$ for the product of all line projections in their union. An extension to $N$ is
$$
                  \sum_{\varnothing\ne\mathcal J}
                  (-1)^{|\mathcal J|+1}p_{\mathcal J}(\pi_{\mathcal J}n).
$$
On any one $N_I$ the terms cancel in pairs except for the singleton collection $\{I\}$. The formula respects the stabilizer action and the required character.

For completeness we explain the passage from this extension to polynomial functions. The embedding of the smooth closed orbit $Gs$ in $X$ has ideal $\mathfrak a$, and $\mathfrak a^j/\mathfrak a^{j+1}$ is the module of sections of the $j$th symmetric power of its conormal bundle, by local parameters and affineness. The bundle is homogeneous over $G/K$, so the extended normal coefficient gives an equivariant section, using the one-dimensional character also in the second case. Exactness of reductive invariants lifts the section to a polynomial of order at least $j$ with the specified transformation. Subtract its restriction. This raises the order along $Hs$ and preserves the compatibility (3) when imposed.

Here is why arbitrarily high orders suffice. Write $P$ for the full module of the indicated character on $F_0$, $P'$ for the compatible part, and $Q$ for the image from $X$. In the invariant case $P'=P=\mathcal B$. In the other case $P$ is finite over $\mathcal B$ by finite generation with a character variable and taking its degree-one component. Hence all are finite $\mathcal A$-modules. At a nonzero closed point of $\operatorname{Spec}\mathcal A$ of maximal ideal $\mathfrak m$ with preimage $Hs$, the maximal ideal $\mathfrak n$ of this preimage in $\mathcal B$ satisfies $\mathfrak n^h\subset\mathfrak m\mathcal B$ for some $h$, by finiteness and uniqueness.

Use the Rees algebra of the ideal of $Hs$ in $\mathbb C[F_0]$ with one further variable of order zero and the dual character, and take $H$-invariants. Its generators can be chosen homogeneous in order and in the further variable. At fixed degree one in that variable, large order forces arbitrarily many positive-order factors independent of that variable. Each lies in $\mathfrak n$ on forgetting the order. Hence sufficiently high order puts the difference in $\mathfrak mP$. Iterating the normal extensions finitely far gives $P'\subset Q+\mathfrak mP$. Applying the same order argument with $hq$ positive-order factors gives the inclusion with $\mathfrak m^q$ for each $q$. Localize and use Krull intersection on $P/Q$. This proves $(P'/Q)_{\mathfrak m}=0$. At points without preimage the full module already localizes to zero. Thus $P'/Q$ is supported at the origin and is finite dimensional. This proves the restriction assertion.

## 5. Coefficients, uniformity and Pieri

Identify polynomials of degree $d_i$ on column $v_i$ with linear functionals on $\operatorname{Sym}^{d_i} U$ evaluated on $v_i^{d_i}$. Thus $V_r(d)$ corresponds to multilinear functions on the list of $F_i$ invariant under $\mathrm{GL}(U)$ with the indicated twists. Indeed special linear invariance and total degree $rk$ give the scalar rule $\det^k$ before the twists. The additional sign acts by $\zeta^k$. The same description applies upstairs. Restriction to $F_0$ is (1) up to the nonzero factors
$$
                         \prod_i\frac{(d_i+g m_i)!}{d_i!\,(m_i!)^g},
$$
as one sees by expanding $(v_i+\sum_j x_{ji}z_j)^{d_i+g m_i}$ on each column. The products of maximal minors used in (1) span the whole upstairs space by the invariant theorem for vectors.

For odd $k$ and $g=1$, (3) in the smaller space means the multilinear functional on $\bigotimes_i\operatorname{Sym}^{d_i}U$ vanishes on all lists
$$
                 \big(y^{m_i} q_i\big)_i,\qquad
                 q_i\in\operatorname{Sym}^{d_i-m_i}U',
                      \quad U=\langle y\rangle\oplus U'.               \tag{4}
$$
This condition describes exactly the eventual image, with the same parameter dependence as in (2).

To see uniformity, first polarize unmarked columns into separate unmarked vectors of degree one. This preserves (4) by polarization in $U'$. After lifting, identify the split columns again, which commutes with extracting the marked coefficient. We may now assume there are only finitely many kinds $(m_i,d_i)$, bounded in terms of $M,L$ alone.

For a kind $(m,d)$ we need only $\dim\operatorname{Sym}^d U$ list entries of that kind in the restriction theorem. Here is a proof that also handles (4). Work in a fixed total polynomial degree above the finite-dimensional cokernel for these short lists, with all kinds included. For longer lists take a compatible function orthogonal to the image inside the prescribed character space, using invariant unitary metrics on the list indices and the factorial polynomial metric. Substitute zeros beyond the indicated lengths. This is adjoint to viewing a function of the shorter list as one on the longer list. The restriction is compatible, hence in the shorter image, so it is zero. The same reasoning works after arbitrary unitary changes within each kind, since both the image and the compatible space are stable. Every list can be brought to this form by such changes using the rank of the array of entries of each kind. The function is therefore zero. Shorter lists can be padded by zeros. Multilinearity is recovered by taking the part of degree one in each original argument. The total polynomial degree after splitting is at least $k/M$ since there are that many marked labels. For $r\ge2$, the condition (4) is exactly vanishing under the outgoing map in (3a). Take $y$ as the first coordinate direction and polarize the other coordinates in each column. The monomial extraction gives precisely the tests (4) up to nonzero factors, and all splittings follow by changes of coordinates. At $r=1$ the condition kills the target line when $d=m$ and is vacuous otherwise. This proves Theorem 1 and the odd assertion. $\square$

**Pieri version.** Let $E$ have a basis indexed by the marked labels, $D_m=\prod_i e_i^{m_i}\in\operatorname{Sym}^k E$, and $\beta$ be a partition with at most $r$ rows of width at most $k$. In the even range of (2), with $g=1$, the map
$$
          f\longmapsto \operatorname{pr}_{(k,\beta)}(D_m\otimes f)       \tag{5}
$$
is injective on every weight space of $\mathbf S_\beta E$ having entries at most $L$.

Indeed use $r$ unmarked basis vectors spanning a second space $W$ and take all multidegrees there together. In the rectangle of height $r$, the $W$ type $(k-\beta_r,\ldots,k-\beta_1)$ pairs only with $\beta$ on $E$. In the rectangle of height $r+1$ it pairs only with $(k,\beta)$ on $E$. Both multiplicities are one by the rectangle complement rule. Keep the terms in the large rectangle whose new row is supported on $E$ before extracting its monomial. This operation is equivariant on $E,W$ and lands in $\operatorname{Sym}^k E$ times the smaller rectangle. On the indicated $W$ multiplicity space it is a scalar times the Pieri inclusion. The surjectivity after monomial extraction from (2) on each nonzero weight ensures this scalar is nonzero. The adjoint, up to normalization, gives (5). This extends the [binary projection](../binary-omission-frames/Proof.md#8-a-projection-on-two-row-modules) in rank. That result has a stronger, explicit degree allowance in rank two.

## 6. A finite list of Hall violations

For clarity we give the two uniformity arguments in Theorem 2 separately. Use $r$ rows and countably many columns of formal variables. Work first with brackets of actual column vectors. Let $\mathfrak I$ be the ideal in this polynomial ring generated by all bracket monomials with more factors than distinct labels.

There is a finite list $\mathcal L$ of these bracket monomials, depending only on $r$, whose relabelings generate $\mathfrak I$. This is the fixed-row equivariant Noetherianity theorem of [Hillar and Sullivant](https://arxiv.org/abs/0908.1777), see also [Draisma, Theorem 2.3](https://arxiv.org/pdf/1310.1705#page=10). Indeed list the products with more factors than labels and form the ascending chain of ideals generated by the first finitely many and all their relabelings. They are stable under increasing injections of the column labels, so the chain stabilizes.

It follows that **each monomial with more factors than labels is a sum of bracket-monomial multiples of relabelings of members of $\mathcal L$**, using only labels of the original monomial and keeping the same multidegree. For this, take the original multidegree in the ideal expression. Nonnegative degrees exclude extraneous labels. Average the multipliers over the compact special unitary group in the rows, since all the original products and generators are invariant. The averaged multipliers are spanned by products of brackets by the first fundamental theorem. This proves the assertion in the invariant algebra.

All these identities hold on signed determinant differentials as well. The signed complementary minors of an $(a-r)$ by $a$ matrix of derivative symbols are decomposable $r$-vector coordinates by exterior duality. Thus every polynomial identity of the brackets applies, including at matrices of deficient rank.

## 7. Three disjoint sets

On symmetric polynomials in $a$ slots, of degree $b=a+1$ per slot, write
$$
      M_1=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{u j},\qquad
                    E_{ij}=z_i\cdot\partial_{z_j}.
$$
Here $u$ is a new slot. An ordinary failure supplies the vector $F$ in Theorem 2 by equivariance. Orient an old bracket by putting its ordered omitted set first, followed by the remaining slots in increasing order.

We use the [coefficient rule](../common-receiver/Proof.md#2-the-output-rule-as-a-coefficient-calculation) with $r$ omissions. A determinant on the output omits $r+1$ slots. In a summand of the average with receiver $w$, each omitted set containing $w$ drops $w$ and gives the old bracket on the rest. Every other omitted set must choose one of its labels, all choices distinct, and gives the old bracket on the unchosen entries. At fixed receiver and set of choices sum the old products first, then transfer to $w$ from every unchosen old slot.

Here is the verification for general $r$. Evaluate on products of powers of linear forms before the average. A differentiated receiver needs one of the linear factors supplied by the old donors. Its donor must be in the omitted set, since otherwise the determinant repeats a column. Each such factor is used at most once. The differentiation counts agree with applying the old minors followed by the transfers. An old donor included $j$ times in the differentiated lists incurs $j+1$ differentiations on its degree-$b$ power, whether or not chosen. The signs on choices within an omitted set alternate by moving the chosen label first. With the orientation by the ordered omitted set followed by the remaining labels, moving the receiver first in the whole list contributes a fixed sign and crossing the omitted set in a differentiated list contributes a sign depending only on $r$. Hence for fixed receiver and multidegree these are the signs for expansion of $(r+1)$-brackets along the new row up to a common sign. The products of powers span the input before symmetrizing.

Let $L$ be the largest number of factors in a member of $\mathcal L$. Group enough pairwise disjoint members into each of three sets to make the following possible. In each group the number $p_i$ of labels is even and at least $k_0(r,1,1,L)$ from Theorem 1, and there are at least $p_i+2$ brackets. One can use a fixed number of copies of just one type in all three groups, even in number per group. Having a sufficiently large constant number $H$ of disjoint members guarantees such a choice by the pigeonhole principle. All selected counts are bounded in terms of $r$.

Suppose such a product acts nontrivially. Keep $p_i$ brackets in each group and two others $e_i,e'_i$ there. Their combined differential, applied to $F$, gives $f\ne0$ since disregarded factors commute. Let
$$
 \begin{gathered}
         p=p_1+p_2+p_3,\qquad k=p+6,\qquad D=b-k,\\
         Z=\{\text{old slots outside the groups}\},\qquad |Z|=D+5 .
 \end{gathered}
$$
On $Z$ the degree is $D$ at every slot and the permutation character is $\operatorname{sgn}^k$. Take $a$ sufficiently large with respect to the selected counts.

For each group use $p_i$ output brackets on its own labels so that the coefficient choosing each of those labels once is the prescribed product of $p_i$ old brackets. Linear combinations suffice by Theorem 1 since every individual old degree is at most $L$. Add the output brackets omitting $e_i\cup\{u\}$ and $e'_i\cup\{t_i\}$, with distinct $t_1,t_2,t_3$ in $Z$. Any receiver other than $u$ misses at least two entire groups of labels. In each of those groups the internal choices must consume all its labels, so the two brackets through $u$ both require choosing $u$, which is impossible. At $u$ itself the second additional brackets must choose $t_i$. Varying those three labels in the differentiated identity $M_1 F=0$ gives
$$
                    \prod_{j\in J}E_{uj}f=0
                       \qquad(J\subset Z,\ |J|=D+2).                \tag{6}
$$

We include the short argument from the [two-omission test](../binary-omission-frames/Transfer.md#2-three-disjoint-blocks), since only the counts enter. After transferring from $D+1$ positions, every further transfer from the four remaining ones to $u$ vanishes. Thus on those four positions and $u$ only types with first part at most $D+1$ occur, by taking highest vectors in the common kernel with $u$ first. In particular $E_{xy}E_{xz}$ kills that result on remaining positions with $y,z\ne x$, allowing $y=z$. Commute this product past the transfers. For distinct $i,j$ outside $\{x,y,z\}$ in $Z$, take $D$ common donors avoiding all five and use either $i$ or $j$ last. At equal degrees vanishing of a transfer implies vanishing of the reverse by the factorial adjunction and commutator. Commuting the reverse with the other forward transfer and cancelling the common $D$ strict steps gives
$$
                       E_{ij}E_{xy}E_{xz} f=0 .                      \tag{7}
$$

On a pair of degree $D$ with the indicated swap, the types $(2D-h,h)$ have $h\equiv k\bmod2$. At even $b$ vanishing of a square of a transfer on the pair implies vanishing of its first power since $D-h$ is even. Apply this to (7) with $y=z$, on $E_{ij}f$. Either $f$ itself or some nonzero $E_{ij}f$ then transforms by $\det^D$ on at least $|Z|-2$ slots. Every cofactor includes all these slots. Twisting back gives a component of $F$ with character $\det^b$ there. By matrix Cauchy the full slot type of $F$ is $\lambda$, so all but at most $2p+4$ parts of $\lambda$ equal $b$ by interlacing. Such an ordinary failure is excluded for large $a$ by the [bounded-exception comparison](../reverse-growth/Theorem.md#1-statement).

At odd $b$ the first transfer on an equal-degree pair with this swap is injective since $D-h$ is odd. Thus $E_{xy}E_{xz}f=0$ throughout $Z$. Every type there has first part at most $D+1$. Indeed the exponential of a sum of transfers into $x$ raises its degree by at most one. Following by block lower triangular transformations with $x$ first cannot increase that degree, and these products are dense. Complement at width $D+1$. The resulting multilinear weight has trivial permutation character since $k+D+1$ is even. By Schur–Weyl duality this requires a row of length $|Z|=D+5$, exceeding the width. This too is impossible.

## 8. Consequences for arbitrary products

If a nonzero product contains $H$ disjoint subcollections violating Hall's condition, apply Section 6 separately to each. Some term remains nonzero and contains $H$ disjoint relabeled members of $\mathcal L$, contrary to Section 7. This proves the first assertion of Theorem 2.

Choose $B$ to be a nonzero product on $F$ of the largest possible number of disjoint members of $\mathcal L$, allowing the empty product. This number is less than $H$. If a further product on separate labels acting nontrivially on $BF$ had any subcollection with more factors than labels, Section 6 would again give a term with an additional disjoint member. This is impossible. Hall's marriage theorem now gives distinct representatives for every such further product.

Finally fix the multidegree of an original nonzero product, with $k$ factors on $m$ labels and maximum incidence $D$. Among all nonzero bracket monomials at that multidegree take one containing as many disjoint members of $\mathcal L$ as possible. Let $C$ be the union of the labels in those members. Its size is at most $rL(H-1)$. At most $D|C|$ factors meet $C$. The subproduct on the other labels has distinct representatives by the same maximality argument **within this multidegree**, since Section 6 preserved it. Thus
$$
                      k\le D|C|+m-|C| .
$$
This estimate depends only on the original multidegree. It applies to any nonzero subproduct as well, proving Theorem 2. $\square$
