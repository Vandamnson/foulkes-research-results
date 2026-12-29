# Redistributing degrees in repeated determinant products

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Statement

Let $U=\mathbb C^r$, and let $I$ be any ideal of the polynomial ring on countably many $U$-columns invariant under finite permutations of the columns. Call a product of determinants of $r$ columns surviving if it lies outside $I$. Its order is the number of determinants. The degree $d_i$ of column $i$ is its total number of occurrences.

A template is a fixed product of positive order with some labels designated as centers. Different copies share their centers, using mutually disjoint ordinary labels everywhere else. A finite list of templates repeats jointly in the presence of a fixed factor $B$ if
$$
                     B\prod_i T_i^{\# n_i}\notin I
                     \qquad\text{for every } n_i\ge0 .                \tag{1}
$$
Here $\#$ indicates copying with fresh ordinary labels. The polynomial $B$ may use any centers and its own private labels. The template entries are determinants, and $B$ may be an arbitrary polynomial. We can take $B=1$.

**Theorem 1.** Fix any template $T$ in such a list. For each ordinary position $\ell$ of $T$ of positive degree $d_\ell$, choose rational numbers
$$
            q_{\ell e}\ge0\quad(1\le e\le d_\ell),\qquad
            \sum_{e=1}^{d_\ell}e q_{\ell e}=d_\ell .                   \tag{2}
$$
For some positive integer $n$, there is a new template of order $n\operatorname{ord}(T)$, with the individual center degrees multiplied by $n$, and with precisely $nq_{\ell e}$ ordinary positions of degree $e$ for each pair $(\ell,e)$. It repeats jointly with the entire original list in the presence of $B$. Finitely many such replacements may be required at once.

Thus a position of degree three can be exchanged across copies for three positions of degree two per two copies, up to a further common multiple. Literal splitting of that position separately in each copy could not do this. The construction preserves the indicated counts. It need not preserve which labels meet in a determinant.

Write $N_t=\#\{i:d_i\ge t\}$. Suppose there are surviving products of unbounded order and put
$$
                 \rho_t=\limsup_{k\to\infty}
                    \frac1k\max_{\text{surviving at order }k}N_t .
$$
Dropping factors gives survival at every smaller order.

**Theorem 2.** There is a constant $C$ independent of $t$ such that after removing the $C$ largest degrees, every surviving product at every order $k$ satisfies
$$
                 \sum_{\substack{i\ \mathrm{remaining}\\d_i\ge t}}d_i
                         \le t\rho_t k+O_t(1).                         \tag{3}
$$
The additive constant can depend on $I,r,t$. In particular
$$
                    (t+1)\rho_{t+1}\le t\rho_t.                       \tag{4}
$$
At any fixed $t$, if $N_t\ge\rho_t k-O(1)$, then $N_{t+1}=O(1)$ and the total excess $\sum(d_i-t)_+$ outside these $C$ positions is bounded. Thus a family with $\rho_t=1$ has a uniform restriction at orders where $N_t$ is within a constant of $k$.

These statements apply to the [ideal of eventual vanishing of omission products](../simultaneous-splitting/Proof.md#6-omission-products), in particular to the [ordinary adjacent investigation](../threefold-threshold/Proof.md#1-statement). They concern the structure of surviving products and do not give the unrestricted comparison.

## 2. A common evaluation

First pass to the ideal $J=(I:B)$ in the variables at the centers and all fresh ordinary columns, by intersecting the colon ideal with that subring. It is stable under permutations of the ordinary columns. We may replace $J$ by its multihomogeneous part, the ideal spanned by its elements homogeneous in every column. This does not change membership of the products considered in (1).

For each positive degree $d$ used at an ordinary position take formal lists of tensors in $\operatorname{Sym}^d U$. Use vector variables at the centers. An ordinary column of degree $d$ in a polynomial corresponds to a multilinear input on its symmetric power, by evaluation on powers. Let $\mathcal J$ be generated in the formal list ring by the following polynomials.

* Take any column-homogeneous member of $J$ using ordinary degrees from the indicated types and arbitrary center degrees.
* Extend multilinearly in the ordinary powers, still using vectors at the centers. At each ordinary position substitute an arbitrary linear combination of tensor entries of the corresponding type.

The same construction works for all list lengths. By definition it respects linear mixing and restriction of the lists, and these ideals are multigraded by tensor entries and by centers.

**Lemma 3.** On lists of lengths $D_d=\dim\operatorname{Sym}^d U$, there is a point of the zero locus of $\mathcal J$ where each original template has a nonzero multilinear evaluation, with the same center values. Conversely any simultaneous nonzero evaluations at such a point certify (1).

**Proof.** The converse follows by evaluating a product on independent ordinary arguments, reusing tensor values as desired. If it belonged to $J$, its extension would vanish.

For necessity take the product $A$ of one copy of each template. For every $n$ its $n$-copy multilinear extension on long lists with separate arguments lies outside the corresponding $\mathcal J$. Otherwise project an ideal expression to degree one at each actual ordinary argument, zero on any padding entries and the prescribed center degrees. Expanding the linear combinations, every contributing generator uses distinct entries at all its ordinary positions. On returning to powers it lies in $J$ by relabeling. The multipliers become polynomials in the same ring, contradicting survival with $B$.

Suppose all assignments of the entries of $A$ to the short lists vanish on the zero locus. There are finitely many assignments. By the Nullstellensatz a sufficiently high power of each belongs to the short-list ideal. For large $n$ every product of $n$ of these assignments belongs to that ideal by the pigeonhole principle. By multilinearity the same holds when the arguments are arbitrary linear combinations.

Here it matters that this gives the product on **separate** long lists, without symmetrizing the copies. In the finite-dimensional component of fixed center degrees and fixed total degree per ordinary type, project orthogonally to the complement of the long-list ideal for the factorial polynomial metric. The projection commutes with unitary list mixing. Restriction to the first $D_d$ entries and lifting by ignoring the others is another orthogonal projection preserving the ideal, so commutes with the first. Short-list ideal members lift into the long-list ideal. The preceding paragraph now implies that the complementary component restricts to zero after every unitary list mixing. Every list can be brought to a short list by such mixing since the span of its entries has dimension at most $D_d$. The complementary component is therefore zero. This contradicts the long-list nonmembership and proves the lemma. $\square$

### 2.1. Allowing contraction

Fix this point. For each $e$ enlarge the allowable tensor values of degree $e$ to include the span of all contractions of tensors at this point of degrees $d\ge e$ down to degree $e$, introducing a new type if needed. The converse of Lemma 3 remains true for these values, including for new templates.

Indeed, to test a polynomial belonging to $J$ on a contracted argument, multiply it in that column by the scalar form of degree $d-e$ specifying the contraction. On powers this is exactly dual to the contraction, with the conventional normalization of the symmetric tensor pairing. The result stays in $J$. Do this separately on all contracted arguments and use multilinearity. This argument needs only the ideal property and permutation invariance on the ordinary columns.

## 3. Keeping the one-factor expectation

Choose the usual unitary structure, with symmetric powers realized in tensor powers with the induced norm. For $Q$ a unit symmetric tensor of degree $d$, and $A$ a Hermitian endomorphism of $U$, write
$$
       \mu_Q(A)=\langle (A\otimes 1^{\otimes(d-1)})Q,Q\rangle .
$$
For $d=1$ this is the usual quadratic form on a unit vector. The infinitesimal action of $A$ on $Q$ has expectation $d\mu_Q(A)$ by symmetry. The same definitions work for tuples of such tensors of total squared norm one, summing the quadratic expressions on the entries.

For $1\le e\le d$ take all contractions of $Q$ on its last $d-e$ factors by the ordered tuples of a fixed orthonormal dual basis. Regard them as **one** vector $C_e(Q)$ in the direct sum of $r^{d-e}$ copies of $\operatorname{Sym}^e U$. The group acts only on the symmetric powers in this direct sum. By expanding in the last factors,
$$
                   \|C_e(Q)\|=1,\qquad
                   \mu_{C_e(Q)}(A)=\mu_Q(A).                           \tag{5}
$$
The individual contractions can have different norms or vanish. Identity (5) concerns the whole vector.

### 3.1. Taking a norm minimum

At the point of Lemma 3 write $Q_\ell$ for each tensor in the nonzero evaluation of $T$, and $y_c$ for each used center value of degree $b_c$ in $T$. Let
$$
          v=\bigotimes_\ell Q_\ell\ \otimes\
                         \bigotimes_c y_c^{\otimes b_c}.
$$
Polarizing the center positions gives an $\mathrm{SL}(U)$-invariant linear functional on this tensor product nonzero at $v$, since the original determinants give such contractions. The norms on the orbit are bounded away from zero. Take a sequence $g_i\in\mathrm{SL}(U)$ approaching the infimum of $\|g_iv\|$. Normalize each separate factor of $g_iv$ to norm one. This normalizes the entire product, since tensor product norms multiply. Pass to limits of the unit factors, denoted $\bar Q_\ell,\bar y_c$. Their tensor product is a norm minimum on its orbit. Indeed for any fixed $g$ the ratios $\|g g_i v\|/\|g_i v\|$ have limit at least one by the defining infimum.

Taking the derivative of squared norm along any traceless Hermitian $A$ yields
$$
                \sum_\ell d_\ell \mu_{\bar Q_\ell}(A)
                         +\sum_c b_c \mu_{\bar y_c}(A)=0 .              \tag{6}
$$
The separate normalizations have no bearing on the ideal membership argument. We return to the original point before certifying any new template.

### 3.2. Redistributing the degrees

Choose $n_0$ clearing the denominators in (2). Form the vector
$$
 v'=\bigotimes_{\ell,e} C_e(\bar Q_\ell)^{\otimes n_0 q_{\ell e}}
                \ \otimes\ \bigotimes_c \bar y_c^{\otimes n_0 b_c}.
$$
It has norm one. By (2), (5) and (6) its corresponding derivative vanishes for every traceless Hermitian $A$. The squared norm along $\exp(tA)$ is convex by diagonalization, so by polar decomposition $g=k\exp(A)$ with $k\in\mathrm{SU}(U)$ it is a norm minimum. By the [Kempf–Ness criterion, Lemmas 3.4 and 3.5](https://www.math.ru.nl/~vhoskins/Kempf_Ness.pdf#page=6) its orbit is closed. As it is nonzero, some positive-degree homogeneous invariant on this tensor product is nonzero there. For example separate the disjoint closed orbit and zero by a polynomial, average over the special unitary group, and take a nonzero homogeneous component.

Let the degree of such an invariant be $l$. It is still nonzero for large $i$ with the limiting factors in $v'$ replaced by the individually normalized $g_i Q_\ell,g_i y_c$. Apply $g_i^{-1}$ simultaneously in the tensor product representation. On a contracted factor this gives, up to its original normalizing scalar, a contraction of $Q_\ell$ by the basis covectors precomposed with $g_i$. Indeed $g_i^{-1}$ cancels the action on the first $e$ letters and there is no group action on the index set of the direct sum. On the centers the original $y_c$ are restored up to nonzero scalar. Removing the normalizations preserves nonvanishing by homogeneity.

Polarize the invariant into a multilinear invariant on $l$ copies of the tensor product. Expand the direct sums. At least one choice of an individual contraction at each ordinary input has nonzero value, since their sum was nonzero. Restrict its ordinary inputs to powers of separate columns, and its repeated center inputs to the same vector per center. This gives a nonzero invariant polynomial on columns. Indeed separate powers span every symmetric power, and the center specialization already has a nonzero evaluation on the selected tensors.

Expand the polynomial by the invariant theorem for vectors in products of determinants of the given degrees. Some summand has nonzero multilinear evaluation at the original centers and the chosen contractions. By Section 2.1 this certifies the new template with
$$
                       n=n_0 l .
$$
The total vector degree is $nr\operatorname{ord}(T)$ by (2), giving the stated order. Everything has returned to values from one initial tensor point. All the new templates may therefore be used jointly with each other, the original list and $B$. For finitely many prescribed mixtures one may take a common multiple by grouping copies. This proves Theorem 1. $\square$

## 4. Uniform control of the large degrees

We first record that for a repeating template of order $k_0$, the sum $M_t$ of its **ordinary** degrees at least $t$ satisfies
$$
                            M_t\le t\rho_t k_0 .                        \tag{7}
$$
For each such position choose $q_{\ell t}=d_\ell/t$ with all other entries zero. Keep the smaller positions at their original degrees. By Theorem 1 some multiple admits a repeating template having $nM_t/t$ ordinary positions of degree $t$. Repetition and the definition of $\rho_t$ prove (7), even when a fixed multiplier was present, since it can be dropped.

Take $C$ to be the [simultaneous splitting bound](../simultaneous-splitting/Proof.md#1-the-statement) of $I$, independent of $t$. In a surviving product prescribe for every $d\ge2t$ a splitting into parts in $[t,2t-1]$. One may take $\lfloor d/t\rfloor$ parts of size $t$ then add the remainder to the last. Simultaneous splitting gives a surviving product with at most $C$ exceptional original labels left unsplit. Call the exceptions centers. All other degrees are now bounded by $2t-1$, and the total of those at least $t$ outside the centers equals that total in the original product after removing the exceptions.

Use the [finite template description with named centers](../surviving-profiles/Proof.md#31-bounded-degrees-outside-fixed-positions) with $C$ centers, permitting unused ones. Decomposition on bounded ordinary degrees gives a surviving expression with the same individual degrees, factored into bounded templates on disjoint ordinary sets. Their surviving multiplicity vectors are a finite union of boxes, by dropping factors and Dickson's lemma. For each unbounded coordinate of a box the corresponding template repeats, so (7) applies. The bounded coordinates contribute a uniformly bounded additive term depending on $t,I,r$ and the finite lists. Summing proves (3) with the exceptions removed. Removing the $C$ largest degrees instead can only decrease the sum.

In particular $(t+1)(N_{t+1}-C)\le t\rho_t k+O_t(1)$, proving (4) on taking upper limits. Also the excess outside the removed positions is at most
$$
                    t(\rho_t k-N_t+C)+O_t(1).
$$
Each remaining position above $t$ contributes at least one. This proves all of Theorem 2. $\square$

## 5. An exact-order consequence for optimization

Consider a sequence of maximizing products at their respective orders for a score $\sum_i f(d_i)$ with $f(0)=0$. Suppose that outside a bounded number of positions every degree is bounded. If the number of degree-$d$ positions tends to infinity, then
$$
                          \frac{f(d)}{d}\ \ge\ \frac{f(e)}e
                              \qquad(1\le e\le d).                     \tag{8}
$$
Indeed use the same bounded decomposition with the exceptional positions named as centers, preserving the full multidegrees. Pass to a subsequence with the multiplicities of each template fixed or tending to infinity. Let $B$ be the product of the fixed copies. The remaining types repeat jointly in the presence of $B$ by dropping factors, and one has an ordinary position of degree $d$. Apply Theorem 1 to this position alone with $q_{\ell e}=d/e$. In each sufficiently late selected product replace exactly $n$ copies and retain all other copies and $B$. Joint repetition proves survival at the **same order** and with the same individual center degrees. If (8) failed, this would be a strict improvement.

For additional restrictions the argument requires that the replacements preserve them. For a score given by several affine pieces the same calculation is valid when the profiles stay in one such piece. In particular a comparison across a change of slope needs a separate check.

## 6. An integer limit

There is a further restriction on the whole sequence of thresholds. For $1\le s\le r$ and $D\ge2$, consider a template of $D$ determinants with the following form. Each determinant uses the same $s$ ordinary labels, each of them having degree $D$. It also uses the same $c$ centers, for some $0\le c\le r-s$. Fill its remaining $r-s-c$ places by fresh singleton labels, all different across the $D$ determinants. As usual only the centers are shared between copies of the template.

Let $e$ be the greatest $s$ allowing repetition of such templates for arbitrarily large $D$, taking $e=0$ if no positive $s$ works.

**Theorem 4.** For some nonnegative integer $B_0$ depending on the ideal and rank,
$$
              e\le t\rho_t,\qquad (t-B_0)\rho_t\le e
                        \quad(t>B_0).                                 \tag{9}
$$
In particular
$$
                    \lim_{t\to\infty}t\rho_t=e,\qquad
                    \rho_t=e/t+O(t^{-2}) .
$$
When $e=0$ there is a fixed threshold above which the number of labels is uniformly bounded on **every surviving product**.

For the lower bound, drop determinants to obtain order $t$ in the indicated templates and repeat. This gives $t\rho_t\ge e$ even for small $t$. For $e=r$ total degree gives the result with $B_0=0$. Assume $e<r$ and fix $D$ for which the displayed template with $e+1$ ordinary labels is impossible for every choice of centers.

### 6.1. A uniform radical bound

In $r$ variables consider any subspace $L$ of the forms of degree $D$. Let $E$ be the span of its common zero vectors, and let $I(E)$ be the ideal generated by the linear forms vanishing on $E$. There is a bound $B$ depending only on $r,D$ with
$$
                              I(E)^B\subseteq (L).                     \tag{10}
$$

Here is a proof of uniformity. Use as parameters a list $f_i$ of $\dim\operatorname{Sym}^D U$ forms, allowing zeros, and a linear form $\ell$. We need a uniform power of $\ell$ belonging to $(f_i)$ whenever $\ell$ vanishes on their common zeros. Work by Noetherian induction on the parameter space, reducing a closed subvariety to its finitely many irreducible components.

On an irreducible component take its function field $K$. If $f_i=0$, $y\ell=1$ have no solution over an algebraic closure of $K$, the Nullstellensatz gives a polynomial identity for one in this ideal. It descends to $K$ by solving the finite linear system for coefficients with the same degree bound. Substituting $y=1/\ell$ and clearing powers yields $\ell^n\in(f_i)$, taking $n=1$ directly for identically zero $\ell$. Clearing parameter denominators gives the same containment on a nonempty open subset. Otherwise the coordinates of one solution are algebraic over $K$. Invert a common parameter denominator to make them integral over the localized coordinate ring. The finite extension obtained by adjoining them has a point over every point of this open subset by lying over. Its residue fields at closed complex points are $\mathbb C$, so the specialized system has a solution there and the vanishing premise fails. In either case apply the induction on the proper closed remainder. This proves uniformity of $n$.

Choose a basis of at most $r$ linear forms defining $E$. Each has its $n$th power in $(L)$. The pigeonhole principle proves (10) with $B=r(n-1)+1$.

### 6.2. Applying the bound to the tensor point

Take any nonempty repeating template and a certifying point of Lemma 3. Write $W_d\subseteq\operatorname{Sym}^d U$ for the spans after all contractions as in Section 2.1, using zero for unavailable degrees. Its vectors $W_1$ and the center values span $U$. Indeed every $W_d$ lies in $\operatorname{Sym}^d W_1$ by contraction in all but one factor, and a deficient span would annihilate every determinant in the nonzero evaluation.

Set
$$
       L=W_D^\perp\subseteq\operatorname{Sym}^D U^*,\qquad
       E=\operatorname{span}\{v:v^D\in W_D\}.
$$
The indicated powers give exactly the common zero vectors of $L$. If $\dim E\ge e+1$, take $e+1$ independent such vectors and complete to a basis with center values and vectors from $W_1$. Form $D$ determinants using the same powers on these $e+1$ ordinary positions, the indicated centers, and separate degree-one inputs with the chosen $W_1$ values. Their evaluation is a nonzero product of determinants of a basis. Section 2.1 certifies repetition, contrary to the choice of $D$. Thus $\dim E\le e$.

Contraction closure makes $\bigoplus_{d\ge1}W_d^\perp$ an ideal, so (10) is contained in it. Choose coordinates adapted to $E$. Every monomial occurring in $W_d$ must have at most $B-1$ letters outside $E$, since otherwise the dual monomial belongs to $I(E)^B$. Put $B_0=B-1$. In any nonzero term of the polarized determinant evaluation, at most $\dim E$ letters per determinant can lie in $E$. It follows that for every repeating template of order $k_0$,
$$
                    \sum_{\ell\ {\rm ordinary}}(d_\ell-B_0)_+
                                \le e k_0 .                            \tag{11}
$$

Finally, $\rho_t$ is attained as the number of ordinary positions of degree at least $t$ per determinant in a repeating template. Indeed use the [finite lists and boxes](../surviving-profiles/Proof.md#3-finite-descriptions) at threshold $t$. There must be an unbounded coordinate. Its template can be repeated separately, and the largest ratio on such coordinates is an upper bound in the limit since the fixed coordinates and center count contribute only a bounded error. Apply (11) to a maximizing template to get (9). If $e=0$, take any fixed $t>B_0$. Then $\rho_t=0$ and (3) bounds $N_t$ uniformly. $\square$

### 6.3. Size of the error

In rank two take $I=(y_i^2:i\ge1)$ for columns $(x_i,y_i)$. Then
$$
                     \rho_t=\frac{1}{t-1}\qquad(t\ge2).
$$
Indeed a surviving monomial in an order-$k$ bracket product uses exactly $k$ copies of $x$. Each label counted by $N_t$ needs at least $t-1$ of them. For equality take two labels $L,R$, use $[L R]^2$, and attach $t-2$ distinct fresh singleton labels to each of $L,R$ by brackets with the singleton last. The term with a $y$ on every singleton and one on each of $L,R$ has coefficient $-2$. This template repeats, has order $2(t-1)$ and contributes two labels counted by $N_t$. Consequently $e=1$ and the order of the error in (9) for $\rho_t$ is sharp.
