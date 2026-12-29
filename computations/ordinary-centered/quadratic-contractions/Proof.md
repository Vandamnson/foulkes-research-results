# Paired determinant tests in every rank at least three

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. An identity with arbitrary balanced factors

Fix $r\ge3$. In the bracket ring on $r$-row columns a bracket $[I]$ is an ordered maximal minor. The order of a monomial is the number of brackets. The degree at a label counts occurrences in the lists $I$. Its support consists of the labels of positive degree. A product is balanced when its support size equals its order, and the same definition applies to a polynomial in a fixed column multidegree. Write $R$ for reduction modulo the squares of the entries in the first row.

Given distinct selected labels $c$ and prescribed positive integers $d_c$, use the following product on separate new $(r-1)$-sets,
$$
 P(d)=
 \prod_c\left(\prod_{\nu=1}^{\lfloor d_c/2\rfloor}[c\,I_{c,\nu}]^2\right)
 \prod_{c:\ d_c\ {\rm odd}}[c\,J_c].                                \tag{1}
$$
All the sets $I_{c,\nu},J_c$ are pairwise disjoint and avoid all the selected labels. In particular different selected labels no longer share a bracket.

**Theorem 1.** There is a constant $C_r$ with the following property. Let $G$ be a bracket monomial with degrees at least $d_c$ at the selected labels. Put $p=\sum_c\lfloor d_c/2\rfloor$ and $o=\#\{c:d_c\ {\rm odd}\}$. Adjoin to $G$ disjoint nonempty balanced monomials, on labels outside $G$, numbering at least
$$
                           C_r(p+h)+o
$$
for an integer $h\ge1$. Then this product is a sum of bracket multiples of

1. products of $h$ balanced bracket polynomials killed individually by $R$ on pairwise disjoint label sets, or
2. the product $P(d)$ with the new labels taken from the added monomials.

The equality preserves every column degree. The multipliers can meet the retained factors. No degree or order bound on the added monomials is required. The constant is nonexplicit.

The [frame calculation](../paired-positions/Proof.md#2-interpolation-on-a-frame) gives a short explicit identity when the added monomials are the products of all maximal minors on $r+1$ columns. Here they can be **any** balanced monomials, with the first alternative allowed. The construction uses the adjugates of symmetric matrices.

## 2. Ordinary failures

Let $b=a+1$ and take a sequence of failures of the ordinary comparison
$$
          [s_\lambda] h_a[h_b]>[s_\lambda]h_b[h_a],
                         \qquad a\longrightarrow\infty .
$$
Choose $F$ to be any nonzero letter highest vector of this type in the kernel of
$$
        M=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj},\qquad
                         E_{ij}=z_i\cdot\partial_{z_j}.
$$
The vector lies in the symmetric polynomials of degree $b$ in each of $a$ slots with $a$ letter coordinates. Existence follows by matrix Cauchy and equivariance. Use $[I]$ for the determinant differential on the first $a-r$ rows at the slots outside $I$ in increasing order, signed by listing $I$ first. All products act without projection. The formal identities hold by exterior duality.

A fixed monomial $Q$ repeats if for every fixed number of disjoint copies their product acts nontrivially on $F$ infinitely often. A fixed polynomial is persistent relative to $Q$ if it retains that property after adjoining such copies on fresh labels. We take polynomials homogeneous in the individual labels. Relabeling preserves nonvanishing up to the orientation signs and a slot permutation.

**Corollary 2.** Suppose a nonempty balanced monomial $Q$ repeats. For a fixed bracket polynomial $B$, possibly using the selected labels, the following conditions are equivalent.

1. Some $B G$ persists, with $G$ supplying at least $d_c$ occurrences of each selected $c$.
2. $B P(d)$ persists with the new labels outside $B$ and the selected labels.

In fact use Theorem 1 on $G$ with extra copies of $Q$ and $h$ from the [squarefree-row theorem](../squarefree-descent/Proof.md#1-statement). Every summand of the first kind is excluded, even after multiplying by $B$ and additional operators. Keep an arbitrary further reserve of copies and drop multipliers of a nonzero summand by commutation. The alternatives in (1) with different fresh labels are equivalent by relabeling. The converse is immediate.

**Corollary 3.** Define
$$
 P_r(c)=\prod_{\nu=1}^{\lfloor (r+1)/2\rfloor}[c\,I_\nu]^2
       \ \begin{cases}
           [c\,J],& r\text{ even},\\
           1,& r\text{ odd}.
          \end{cases}                                                 \tag{2}
$$
For every fixed nonempty balanced $Q$, repetition of $Q$ is equivalent to repetition of $Q P_r(c)$, with all labels of $P_r(c)$ outside $Q$. In particular the simultaneous presence of arbitrarily many disjoint copies of (2) is necessary in the repeating balanced case.

Indeed if $Q$ has a label of degree at least $r+1$, arbitrarily many such labels can be supplied by disjoint copies, keeping further copies as reserve. Otherwise all degrees are $r$ by the average. Use [the growth proposition](../paired-positions/Proof.md#3-growing-the-number-of-high-degrees) to obtain persistent monomials with arbitrarily many labels of degree at least $r+1$. In either case use Corollary 2 with empty $B$ at the desired number of these labels with $d_c=r+1$, retaining as many further copies of $Q$ as needed. Conversely drop (2).

If arbitrarily many disjoint balanced monomials act nontrivially along the sequence, some fixed such $Q$ repeats on a subsequence by the finite list argument of Section 6. There is no assumption here about the last rows of $\lambda$. These necessary conditions do not establish repetition for an arbitrary sequence of failures.

## 3. A nonsingular quadratic contraction

Let $W$ be an $m$-dimensional complex space with a unitary structure. Consider a finite list of forms
$$
       f_i\in \operatorname{Sym}^{e_i} W\otimes\det_W^{-1},
                         \qquad e_i\ge0.
$$
We use determinant bases when writing the forms as ordinary polynomials in basis vectors. Choose orthogonal direct sums of invariant unitary tensor metrics. Suppose the list is nonzero and is a minimum for the action of $\mathrm{GL}(W)$. In particular, for every subspace $K\subset W$ the decomposition by exponent $j$ in $K$ gives
$$
                  \sum_{i,j}(j-\dim K)\|f_{i,j}\|^2=0                  \tag{3}
$$
by scaling $K$ and fixing its orthogonal complement.

Let $E$ be the linear span in $\operatorname{Sym}^2 W$ of all contractions of the forms to quadratics. Use any covectors of order $e_i-2$ for $e_i\ge2$. We regard quadratics as symmetric matrices on $W^*$.

**Lemma 4.** If $m\ge2$ then $E$ contains a nonsingular matrix.

Take $A\in E$ of largest rank $l$. Let $L$ be its image in $W$, and put $K=L^\perp$. Every $B\in E$ has zero block in $\operatorname{Sym}^2 K$. Indeed choose a basis respecting $L,K$ with $A$ nonsingular on its $l$-block. For each remaining row and column, the minor of $A+t B$ using the $l$-block and that row and column vanishes identically. Its linear term is the determinant of the block times the indicated entry of $B$. The argument includes $l=0$.

Consequently every $f_i$ uses at most one $K$ letter. If a monomial used two, contracting all letters other than those two by the corresponding monomial in the dual basis would retain a nonzero coefficient in $\operatorname{Sym}^2 K$. By (3), $\dim K\le1$. If the dimension is one, every component uses exactly one $K$ letter. Write $f_i=z g_i$ for a unit generator $z$ of $K$ and forms in $L$, omitting zero components.

In this last case $l=m-1\ge1$. The list of $g_i$ satisfies the analogue of (3) on every subspace of $L$ for the norms induced by multiplication by $z$. These norms are unitary on each symmetric power, and the twist on $L$ is again one inverse determinant. The linear contractions of the $g_i$ span $L$, since otherwise scaling a direction in the orthogonal complement of that span contradicts (3). Therefore $E$ contains $zL$. It also contains all quadratic contractions of the $g_i$, by contracting the $z$ as well. The first paragraph and (3) applied within $L$ show that some such linear combination $B$ has rank at least $l-1$. This bound permits $B=0$ for $l=1$.

If the rank is $l-1$, pair the remaining kernel direction with $z$ by adding a suitable $zv$, $v\in L$. If the rank is $l$, choose $v$ with $v^\mathsf T B^{-1}v\ne0$ and again add $zv$. In either case the resulting matrix in $E$ is nonsingular on $W^*$, contradicting $l=m-1$. This proves the lemma. $\square$

## 4. The span of adjugates

Now let $V=\mathbb C y\oplus W$ with $\dim V=r$ and $m=r-1$. Suppose a list of forms has the shape
$$
                          s_i=y f_i
$$
with $f_i$ as in Lemma 4. Write $U_2\subset\operatorname{Sym}^2 V$ for the span of the quadratic contractions of the $s_i$. It contains $y W$, because the contractions of the $f_i$ to linear forms span $W$ by (3). It also contains a nonsingular $A\in\operatorname{Sym}^2 W$ by contracting the $y$ first and using Lemma 4.

Let $\mathcal D(c;Q_1,\ldots,Q_{r-1})$ be quadratic in the column $c$ and multilinear in quadratic tensors, specified by
$$
            \mathcal D(c;v_1^2,\ldots,v_{r-1}^2)
                          =[c\,v_1\,\cdots\,v_{r-1}]^2 .
$$
This determines it uniquely. The span for $Q_i\in U_2$ is the span of $c^\mathsf T\operatorname{adj}(B)c$ for $B\in U_2$. To see this, take the determinant of $t c c^\mathsf T+\sum_i t_i v_i v_i^\mathsf T$. Its coefficient of $t\prod_i t_i$ is the squared bracket. The coefficient of $t$ alone as a polynomial in $t$ is the adjugate expression on $\sum_i t_i v_i v_i^\mathsf T$. By multilinearity and polarization the two spans agree.

**Lemma 5.** These polynomials span all quadratics in $c$.

For every column $v$ of length $m$ use the matrix in $U_2$ with blocks
$$
                  B(v)=
                    \begin{pmatrix}0&v^\mathsf T\\v&A\end{pmatrix}.
$$
Write $u=A^{-1}v$. The adjugate divided by $\det A$ is
$$
   \begin{pmatrix}
      1&-u^\mathsf T\\
      -u&uu^\mathsf T-(u^\mathsf T A u)A^{-1}
   \end{pmatrix}.                                                    \tag{4}
$$
The constant and linear terms span all entries meeting the first row or column. The quadratic parts span the image of the map
$$
                    Z\longmapsto Z-\operatorname{tr}(AZ)A^{-1}
$$
on symmetric matrices. Its eigenvalues are $1$ on the trace kernel and $1-m$ on $A^{-1}$. Since $m\ge2$ it is invertible, proving the assertion. $\square$

## 5. From the span to a polynomial identity

Fix first a maximum degree $M_0$ on the added balanced factors. As in the [finite list argument](../ternary-tetrahedron/Proof.md#3-a-finite-list-of-tensor-slots), take one list of $l_d=\dim\operatorname{Sym}^d V$ entries for each $1\le d\le M_0$. Write
$$
 X=\bigoplus_i \operatorname{Sym}^{d_i}V\otimes\det_V^{-1},\quad
 Y=\bigoplus_i y\operatorname{Sym}^{d_i-1}W\otimes\det_V^{-1},
 \qquad \mathcal B=\mathbb C[X]^{\mathrm{GL}(V)} .
$$
Every positive multihomogeneous invariant becomes a balanced bracket polynomial after polarization in its entries and evaluation on pure column powers. This follows from the central weights and the invariant theorem for vectors. An invariant vanishing on $Y$ gives a polynomial killed by $R$, since retaining the squarefree part requires one first-row letter in every polarized slot. On a column power $(t y+w)^d$ the coefficient of $t$ is $d\,y w^{d-1}$.

For an arbitrary list $x\in X$ form a matrix $L(x)$ with $\binom{r+1}{2}$ rows. Its columns are the coordinate vectors in a fixed basis of quadratics in $c$ of
$$
      \mathcal D(c;\eta_1\mathbin{\lrcorner}x_{i_1},\ldots,
                              \eta_{r-1}\mathbin{\lrcorner}x_{i_{r-1}}).
$$
Use all indices of degrees at least two, allowing repetitions, and bases of the spaces of contractions to quadratics. The normalization on column powers is $\eta\mathbin{\lrcorner} v^d=\eta(v^{d-2})v^2$. Let $\mathcal J$ be the polynomial ideal in $\mathbb C[X]$ generated by the restriction kernel on $\mathcal B$ and all maximal row-size minors of $L(x)$. When there are too few columns only the kernel is used.

We claim
$$
                           (\mathcal B_+)^n\subset\mathcal J            \tag{5}
$$
for some $n$ depending only on $r,M_0$. Suppose a common zero has a nonzero positive invariant. Use the [minimum and finiteness argument](../bounded-pieri/Proof.md#3-the-common-lines-of-a-minimum), with one marked line and all marks of multiplicity one, omitting the optional sign extension. For clarity, $Y$ is the fixed space for scaling $y$ alone. A minimum on $Y$ for the block group $\mathrm{GL}(\mathbb C y)\times\mathrm{GL}(W)$ is a full-group minimum by averaging Hermitian directions over the circle on $y$. Thus the block null cone is the intersection with the full null cone. It follows that the map of affine quotients is finite, by applying the Nullstellensatz to positive generators of the block invariant ring, averaging the multipliers and inducting on degree. The standard quotient and minimum facts here are as in [Brion, Kraft and Schwarz](https://www-fourier.univ-grenoble-alpes.fr/~mbrion/LunaSlice.pdf) and [Hoskins](https://www.math.ru.nl/~vhoskins/Kempf_Ness.pdf).

Since the restriction kernel vanishes, the closed quotient image contains the point in question. Hence the orbit closure of the common zero contains a nonzero minimum $s\in Y$ for the block group, using the unique closed orbit in the full quotient fiber. The rank deficiency of $L(x)$ is closed and invariant under changes of basis, so persists at $s$. But $s_i=y f_i$ with the $f_i$ satisfying (3), with norms induced under this identification. Lemma 5 shows that $L(s)$ has full row rank, a contradiction. This proves the common-zero assertion and (5) follows by the Nullstellensatz and finite generation of $\mathcal B$.

The same exponent works on arbitrary list lengths using all the corresponding generators. Here are the details. The restriction kernel and the span of the minors are stable under mixing entries of the same degree. For the minors use multilinearity in the arguments of $\mathcal D$ and then in the determinant columns. In each fixed list degree the span of products of $n$ positive invariants is also stable under mixing. It is generated under mixing by its part on the first $l_d$ entries of each degree. Indeed restrict to these entries by setting all others to zero, padding shorter lists when needed. This is an orthogonal projection preserving the subspace for unitary tensor norms. Inside the subspace, the orthogonal complement of the mixing span of the restricted part is stable under unitary mixing, hence under general linear mixing by density, and vanishes on the short lists. Every tuple can be mixed into those lists by the dimension choice. Thus the complement is zero. Restriction preserves products of positive invariants or kills them. This proves uniformity of (5).

Now use $n(p+h)$ of the added balanced groups. Their product, before evaluation on powers, is a product of multilinear positive invariants with disjoint entries. By (5) it lies in $\mathcal J^{p+h}$. Express it by the indicated generators and take the part of degree one in every entry. We can use multihomogeneous generators throughout. In each surviving summand the generators therefore occupy disjoint sets of entries. For each minor used, even its individual columns must use mutually disjoint lists of entries without any repetition, since each column has a fixed entry multidegree. The multiplier uses only the remaining entries at this stage.

If there are $h$ restriction-kernel factors we obtain the first alternative after evaluation. Otherwise use $p$ of the determinants, one per prescribed pair at the selected labels. For any quadratic $Q(c)$ and any such determinant $\Delta$ the adjugate identity for its square submatrix expresses $\Delta Q(c)$ as a sum of multiples of its column quadratics. The multipliers are linear in the coefficients of $Q$ and independent of $c$ when those coefficients are. After pure-power evaluation every column quadratic is $[c\,I]^2$ times a scalar polynomial in the entries of its own private set $I$.

To apply this to $G$, reserve two occurrences of the current label and view their factors as a quadratic in that label. As in the [frame substitution](../paired-positions/Proof.md#2-interpolation-on-a-frame), the coefficient operations preserve the degrees at other selected labels. Equivalently write the polynomial $G$ as a sum of ordinary monomials, grouping the desired pairs of coordinates in each term, and apply the adjugate identities simultaneously. The remaining single occurrences at the $o$ selected odd degrees can be handled before this step, as described next.

For each odd residual occurrence take one further fresh balanced group and use any bracket $[v_1\cdots v_r]$ in it. For a linear function $\ell$ in the selected column $c$, the determinant identity
$$
       [v_1\cdots v_r]\ell(c)=
                 \sum_{j=1}^r[v_1\cdots v_{j-1}\,c\,v_{j+1}\cdots v_r]\ell(v_j)
$$
supplies the extra bracket in (1). One can also apply this to ordinary coordinate monomials in parallel with the substitutions for the pairs. All retained new label sets are disjoint. We have an identity with polynomial multipliers preserving the original column multidegree. Average the multipliers over $\mathrm{SU}(V)$, fixing the retained bracket products and the left hand side, to obtain bracket multipliers by the invariant theorem. This proves the assertion for bounded $M_0$.

## 6. Uniformity in the added groups

Apply [fixed-row equivariant Noetherianity](../bounded-pieri/Proof.md#6-a-finite-list-of-hall-violations) to the ordinary polynomial ideal on $r$ rows and countably many columns generated by all nonempty balanced monomials. The [Hillar–Sullivant theorem](https://arxiv.org/abs/0908.1777) gives a finite sublist of these generators up to relabeling, after expanding finite orbit generators in the original ideal. Taking the given column degrees and averaging the multipliers as above, express each added group as a sum of bracket multiples of sublist members using only its own labels.

In each term the selected members retain disjoint supports. Use Section 5 with $M_0$ the largest individual degree on the finite sublist. This gives Theorem 1 with $C_r=n(r,M_0)$, treating any surplus added groups as further multipliers. $\square$

The same list proves the subsequence assertion of Section 2. If products of arbitrarily many disjoint balanced groups act nontrivially along the sequence, expand and take a nonzero summand. Some one sublist member occurs unboundedly often after passing to a subsequence. Dropping the other factors by commutation gives the claimed repetition.

The interpolation theorem concerns simultaneous lower bounds on incidences. It retains the selected labels and permits previously fixed factors through Corollary 2. It does not retain adjacencies between different selected labels. It gives no conclusion about the existence of a repeating balanced product in a sequence of ordinary failures. The unrestricted conjecture remains open.
