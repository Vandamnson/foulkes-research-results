# A four-label test for all balanced products in rank three

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Main statement

For three-row columns write $[ijk]$ for an ordered maximal minor and put
$$
                    T(1,2,3,4)=[123][124][134][234].
$$
Call this the tetrahedron. An order-$k$ bracket product is balanced if it uses exactly $k$ distinct labels. A label's degree counts its appearances in the bracket lists. Write $R$ for reduction modulo the squares of all entries of the first row. For a polynomial in a fixed column multidegree, balanced again means that the support size equals the order.

**Theorem 1 (bracket identity).** For every positive integer $h$ there is an $N$ such that every product of $N$ nonempty balanced bracket monomials on mutually disjoint label sets is a linear combination of bracket multiples of the following two kinds of product.

1. A product of $h$ balanced bracket polynomials killed individually by $R$, on pairwise disjoint label sets.
2. A product of $h$ tetrahedra on pairwise disjoint four-sets.

All the labels in each term belong to the original support. Multipliers can meet the displayed factors and the equality preserves the original column multidegree. There is no bound needed on the orders or individual degrees of the initial monomials.

For application to ordinary multiplicities take $b=a+1$ and suppose
$$
                   [s_\lambda]h_a[h_b]>[s_\lambda]h_b[h_a].
$$
Let $F$ be any nonzero letter highest vector of this type in the kernel of the averaged transfer
$$
                M=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj},
                    \qquad E_{ij}=z_i\cdot\partial_{z_j}.
$$
The input has $a$ letter coordinates and is symmetric of degree $b$ in each of $a$ slots. Such a vector exists by matrix Cauchy and equivariance. Interpret $[ijk]$ as the determinant differential on the first $a-3$ letter coordinates at all slots outside $i,j,k$ in increasing order, with sign given by listing $i,j,k$ first. All products act without projection. Formal identities on three-row columns hold by exterior duality.

**Corollary 2.** Given $h$, there are constants $A,N$ such that for $a\ge A$, if a product of $N$ nonempty disjoint balanced monomials acts nontrivially on $F$, a product of $h$ disjoint tetrahedra acts nontrivially on $F$. In particular, along any sequence of failures with $a\to\infty$ the following conditions are equivalent.

* For each fixed $h$, some product of $h$ disjoint nonempty balanced monomials acts nontrivially infinitely often.
* For each fixed $h$, the product of $h$ disjoint tetrahedra acts nontrivially infinitely often.

In that event for each fixed $H$ there are also nonzero tests of bounded order with more than $H$ labels of degree at least four, on a subsequence with arbitrarily large $a$.

Indeed use Theorem 1 with the larger of the requested number and the constant from the [squarefree-row theorem](../squarefree-descent/Proof.md#1-statement). This excludes the first kind and one may drop multipliers and excess tetrahedra. The converse uses the tetrahedra themselves. Each tetrahedron has degree three at every label, so the last assertion follows by the [marked receiver theorem](../receiver-jets/Proof.md#1-a-consequence-for-the-adjacent-transfer).

The first implication also holds with any further fixed bracket multiplier present on labels disjoint from the original balanced products. Keep that multiplier throughout the identity and drop only the newly introduced multipliers. Thus it preserves compatibility with any fixed auxiliary pattern when one passes to a reserve of tetrahedra.

The fixed four-label test allows one to use the same reserve throughout the rank-three balanced case. Neither repetition of this test nor its vanishing has been established for all potential failures.

## 2. The cubic calculation

Let $V$ have dimension three. The polynomial $T$ has a unique multilinear extension $\mathcal T$ to four arguments in $\operatorname{Sym}^3 V$ by sending $v_i^3$ to the column $v_i$ in the displayed formula for $T$. We identify symmetric tensors with polynomials in basis vectors. For a basis $y,x,z$ of determinant one and a quadratic $q=A x^2+B xz+C z^2$,
$$
             \mathcal T(yq,yq,yq,yq)=\frac{(B^2-4AC)^2}{54}.           \tag{1}
$$
To see the scalar, the coefficient of the product of all twelve column entries in $T$ is $24$. Expand the four determinants. Of the $6^4$ terms, exactly 24 use all three rows at each label and they have positive sign, as checked in the [expansion](incidence.py). One can also count by indexing each determinant by its missing label. Assigning the first row gives a derangement on four letters. Each of the three double transpositions leaves two four-cycles of available positions, and each of the six four-cycles leaves one eight-cycle. Alternating the two remaining rows around each cycle gives $3\cdot4+6\cdot2=24$. Switching the rows on any such cycle flips an even number of determinant signs. Simultaneous relabeling preserves the sign since every pair occurs twice. For the two types one may take the three row assignments $(12)(34),(13)(24),(14)(23)$ or $(1234),(13)(24),(1432)$ respectively, each giving positive product. Each cubic power has coefficient $6$ at $yxz$, so the value at $q=xz$ is $24/6^4$. Under a change of basis on $\langle x,z\rangle$ both sides transform by the fourth power of the determinant. Nonsingular quadratics form one orbit, and polynomiality gives (1) everywhere.

For a list of symmetric tensors $f_i\in\operatorname{Sym}^{d_i}V$ let $D_3(f)$ be the linear span of all their contractions to cubics, using arbitrary covectors of order $d_i-3$ on entries with $d_i\ge3$. The convention for a contraction on a pure power is
$$
                  \eta\mathbin{\lrcorner}v^d=\eta(v^{d-3})v^3 .
$$
The vanishing of $\mathcal T$ on all four-tuples from $D_3(f)$ is a closed condition invariant under change of basis and separate scalar multiplication of the entries.

## 3. A finite list of tensor slots

For the moment fix a maximum degree $m$. Use a fixed finite list of entries of degrees $1\le d_i\le m$. Under $G=\mathrm{GL}(V)$ twist each entry by the inverse determinant, and set
$$
  X=\bigoplus_i \operatorname{Sym}^{d_i}V\otimes\det_V^{-1},\qquad
  Y=\bigoplus_i y\operatorname{Sym}^{d_i-1}W\otimes\det_V^{-1},
                  \quad V=\mathbb C y\oplus W.
$$
Write $B=\mathbb C[X]^G$. Each multihomogeneous invariant of positive polynomial degree $k$, when polarized in its entries and evaluated on pure powers, gives a balanced bracket polynomial. Indeed the center requires the total column degree to be $3k$, and the special linear invariant theorem expresses the result in $k$ brackets.

Let $J$ be the ideal of $\mathbb C[X]$ generated by both of the following sets.

* The kernel of restriction $B\to\mathbb C[Y]$.
* The functions $\mathcal T(\eta_1\mathbin{\lrcorner} f_{i_1},\ldots,\eta_4\mathbin{\lrcorner} f_{i_4})$ with arbitrary admissible contractions and indices, which may repeat.

Both sets are stable in span under $G$ and under mixing entries of the same degree. For the first kind, vanishing on $Y$ gives exactly the $R$ condition after polarization and pure-power evaluation. In fact all $k$ labels have to supply the distinguished row once. Writing the polarized power inputs as $(t_i y+w_i)^{d_i}$ with $w_i\in W$, the coefficient of the product of the $t_i$ is the evaluation on the $y w_i^{d_i-1}$ times the product of the $d_i$. Such tensors span the corresponding spaces. We take separate multihomogeneous components when polarizing.

**Lemma 3.** Every common zero of $J$ annihilates $B_+$, the positive-degree invariants.

We give details of the quotient step. Let $H=\mathrm{GL}(\mathbb C y)\times\mathrm{GL}(W)$. The action of the first factor on $Y$ is trivial after the twist. The inclusion $Y\subset X$ induces a finite map of affine quotients
$$
                              Y/\!/H\longrightarrow X/\!/G .
$$
This is the [common-line minimum argument](../bounded-pieri/Proof.md#3-the-common-lines-of-a-minimum) with one added row and all mark multiplicities one. Here no sign extension is needed. Recall that for a complex reductive group acting linearly, each quotient fiber contains a unique closed orbit, with a minimum for an invariant compact-form norm. A zero first derivative along every Hermitian direction characterizes a minimum. See [Brion, Kraft and Schwarz on affine quotients](https://www-fourier.univ-grenoble-alpes.fr/~mbrion/LunaSlice.pdf) and [Hoskins on the minimum criterion](https://www.math.ru.nl/~vhoskins/Kempf_Ness.pdf).

Indeed $Y$ is the fixed space for scaling $y$ alone. At an $H$-minimum, averaging the Hermitian directions over the circle scaling $y$ shows that every first norm derivative for $G$ also vanishes. Thus the null cone on $Y$ is the intersection with that on $X$, by taking minima on the closed $H$-orbits. For a finite homogeneous generating set of $\mathbb C[Y]^H$, powers of its positive-degree generators lie in $B_+\mathbb C[Y]$ by the Nullstellensatz. Averaging the coefficients puts those powers in $B_+\mathbb C[Y]^H$. Induction on degree gives module finiteness.

Suppose a common zero of $J$ has a nonzero positive-degree invariant. The vanishing on the restriction kernel and the closed image of the finite quotient map give a representative $s$ in $Y$ of the same quotient point, chosen to be an $H$-minimum. It is nonzero and a $G$-minimum too. Its orbit lies in the closure of the original orbit, so the contraction equations hold at $s$.

Write $s_i=y q_i$ in determinant bases. Take all contractions of the $q_i$ to quadratics in the two-dimensional space $W$. Formula (1) implies that **every linear combination** of these quadratics is singular. Indeed their products with $y$ belong to $D_3(s)$ up to nonzero scalars, and the four arguments in the equations can be chosen independently. A linear subspace of binary quadratics consisting of singular forms lies in a single line of squares, since the sum of squares of two independent linear forms is nonsingular. Consequently for some line $\mathbb C x\subset W$, each $q_i$ of degree at least two is a multiple of $x^{d_i-1}$. To verify this, contract all but two letters in a basis starting with $x$. A coefficient with a letter outside $\mathbb C x$ would leave a nonzero such coefficient in some quadratic contraction.

Complete to an orthonormal basis of $W$ with $z\perp x$. In the norm condition for scaling $z$ each component of exponent $j$ contributes
$$
                       (j-1)\|s_{i,j}\|^2 .
$$
For $d_i\ge3$ only $j=0$ occurs. For $d_i=1,2$ only $j\le1$ occurs. Thus every nonzero component must have $d_i=2$ with $q_i$ proportional to $z$. Now scaling $x$ gives strictly negative derivative, a contradiction. This proves the lemma.

## 4. Products on separate label sets

For each $d=1,\ldots,m$ use exactly $l_d=\dim\operatorname{Sym}^d V$ entries of that degree in Section 3. By Lemma 3 and finite generation of $B$, for some $n$ one has
$$
                              (B_+)^n\subset J.
$$
Indeed take powers of a finite set of positive-degree generators of $B$ large enough to lie in $J$ by the Nullstellensatz and use the pigeonhole principle. In particular every product of $n(2h-1)$ positive-degree invariants belongs to $J^{2h-1}$.

This inclusion holds with the **same** exponent on lists of arbitrary finite lengths. For the details pad shorter lists by zero entries. In fixed polynomial degrees in the different lists, let $U$ be the subspace spanned by products of $n(2h-1)$ positive-degree invariants. It is stable under linear mixing within each list. Its part on just the first $l_d$ positions per list generates $U$ by such mixing. To see this, choose unitary tensor metrics on the spaces of polynomials. Setting all other positions to zero is an orthogonal projection preserving $U$. The orthogonal complement in $U$ of the span of the translates of the indicated part is stable under unitary mixing, hence under general linear mixing by density. All its members restrict to zero on those first positions. But every tuple can be mixed into those positions by the dimension bound on each list, so this orthogonal complement vanishes. Restriction of the products gives products of positive-degree invariants or zero, and the ideal on the longer list contains the shorter generators and is stable under all the mixing. This proves the inclusion.

Take that many disjoint balanced monomials of maximum degree at most $m$. Each gives an invariant multilinear in its tensor entries by replacing a pure power with a general symmetric tensor at each position. For their product, take a generating expression in $J^{2h-1}$ and extract the part of degree one in each entry of the long list. In each nonzero summand the $2h-1$ generators now use pairwise disjoint sets of entries. The other entries occur in the multiplier. Indeed we can use multihomogeneous generators, and nonnegative degrees force each entry to occur only once. This step avoids identifying a disjoint product with a symmetrized power on a shorter list.

Evaluate on column powers. A generator from the first set is a balanced bracket polynomial killed by $R$. A generator from the second set gives a tetrahedron times the four scalar polynomials $\eta_i(v_i^{d_i-3})$. At least $h$ of the generators come from one set. Retain their bracket factors and combine everything else into the multiplier. Average these multipliers over $\mathrm{SU}(V)$, which fixes the retained factors and the original product. The special linear invariant theorem now gives bracket multipliers, preserving every individual column degree. This proves Theorem 1 with bounded $m$.

## 5. Removing the degree bound

In the ordinary polynomial ring on three rows and countably many columns take the ideal generated by **all** nonempty balanced bracket monomials. By [fixed-row equivariant Noetherianity](../bounded-pieri/Proof.md#6-a-finite-list-of-hall-violations) it is generated up to relabeling by a finite sublist of these monomials. This uses the theorem of [Hillar and Sullivant](https://arxiv.org/abs/0908.1777). The sublist can be taken from the specified generators by expanding any finite orbit generating list in the original ideal.

Take the individual column multidegrees and average the multipliers as above. Every balanced monomial is a sum of bracket multiples of sublist members on its own labels. In each term obtained from a product on disjoint sets, the chosen sublist members still use mutually disjoint sets. Apply Section 4 with $m$ the maximum individual degree on the sublist, then restore the multipliers. This finishes Theorem 1. $\square$

## 6. A gap in the absence of tetrahedra

**Corollary 4.** Fix $h,m$. At sufficiently large adjacent ordinary failures, if the product of $h$ disjoint tetrahedra kills $F$, then every monomial of order $k$ and maximum degree at most $m$ acting nontrivially on $F$ uses at least
$$
                             k+\epsilon_m k-C_{m,h}
$$
labels, for constants $\epsilon_m>0$ and $C_{m,h}$. The same bound applies to each subcollection with its own order.

Use now the special linear invariant ring on the fixed lists of Section 4, with twists immaterial. Take a finite multihomogeneous generating set. On arbitrary lists the invariant ring is generated by the translates of these generators under mixing. Indeed apply the orthogonal complement argument of Section 4 to the full invariant space in each list degree. Express the given product as a multilinear invariant in the tensor entries, expand it by these generators, take the degree-one part at each position and then evaluate on column powers. We obtain products of bracket polynomials on disjoint sets as in Section 4. All orders of the individual positive-degree factors are bounded by a constant $K_m\ge1$, for instance the largest total column degree of the fixed generators divided by three, increased to one if necessary. Expand further into bracket monomials and retain one nonzero term.

There are at least $k/K_m$ disjoint factors. Fewer than a constant $H$ can use fewer labels than their order by the [Hall restriction](../bounded-pieri/Proof.md#1-results). Fewer than $N$ can be balanced by Corollary 2. Each other factor contributes at least one to the excess of labels over order. Thus one can use $\epsilon_m=1/K_m$ and $C_{m,h}=N+(K_m+1)H$. Commutation gives the subcollection assertion. $\square$

The rank-three step uses that any linear space of singular binary quadratics lies in a single line of squares. The proof gives no analogous classification for general omission rank. The case of a linear excess of labels, as well as tests of unbounded individual degree, remains relevant to the ordinary comparison.
