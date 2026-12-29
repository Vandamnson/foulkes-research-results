# Permutation primes in a fixed number of rows and their containments

Research draft of 29 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

## 1. Statements

Work over $\mathbb C$ and put
$$
                 R=\mathbb C[x_i:i\in\mathbb N],\qquad
                 x_i=(x_{1i},\ldots,x_{ri})
$$
for a fixed positive integer $r$. The group $\mathfrak S$ of finite permutations acts on the column index. Throughout, invariant means invariant under this group. An **$\mathfrak S$-prime** is a proper invariant ideal $P$ such that $L M\subseteq P$ for invariant ideals implies $L\subseteq P$ or $M\subseteq P$. Put
$$
 \operatorname{rad}_{\mathfrak S} I
    =\{f:\langle\sigma f:\sigma\in\mathfrak S\rangle^b\subseteq I
                         \ \text{for some } b\ge1\}.
$$
This is an invariant ideal by the binomial expansion.

For one row, Nagpal and Snowden give a [classification and a containment theorem](https://arxiv.org/abs/2107.13027), as well as a description of the equivariant spectrum. The present argument takes a different route using the [intersection theorem for multihomogeneous ideals](../bounded-changes/Proof.md#2-exact-tests-in-ordinary-rings). It grew out of the study of determinant products in the adjacent Foulkes problem. No Foulkes hypothesis is needed for these results.

A datum $A$ consists of

* a finitely generated field extension $K/\mathbb C$,
* a proper ideal $J\subset K[x]$ on a single column $x$ of $r$ independent coordinates, and
* an ordered list $y_1,\ldots,y_p\in K^r$, possibly empty, of center values. Values may repeat.

Designate $p$ distinct column labels as centers. Put
$$
 Z_A=(x_c-y_c:1\le c\le p)+\sum_{i>p}J(x_i)
            \ \subseteq\ R_K=K\otimes_{\mathbb C}R ,
$$
where the centers are numbered first, and write
$$
                       P_A=\bigcap_{\sigma\in\mathfrak S}
                                     \sigma(R\cap Z_A) .
$$
Thus in testing a polynomial one places any subset of its columns injectively at centers and takes independent copies of $K[x]/J$ for all remaining columns. Require zero in the tensor product over $K$ for every such placement. The injections remember multiplicities of the center values.

**Theorem 1.** The $\mathfrak S$-primes are precisely the $P_A$. For any proper invariant ideal $I$ there are finitely many data $A$, each with $I_K\subseteq Z_A$, and integers $a\ge1$, $n\ge0$ such that
$$
 \begin{aligned}
 I&=\bigcap_{A,\sigma}\sigma\bigl(R\cap(I_K+Z_A^a)\bigr),\\
 \operatorname{rad}_{\mathfrak S} I&=\bigcap_A P_A,\qquad
                   (\operatorname{rad}_{\mathfrak S} I)^a\subseteq I, \\
 \bigl(\partial^\alpha f\in\operatorname{rad}_{\mathfrak S} I
                       \ \text{for all }|\alpha|\le n\bigr)
                 &\quad\Longrightarrow\quad f\in I .
 \end{aligned}                                                        \tag{1}
$$
The last test includes order zero. The first equality involves $I$ itself and expresses a structural property of its thickenings.

**Theorem 2.** There is a finite geometric criterion for $P_A\subseteq P_B$. Specialize the homogenized single-column ideal of $A$ with its Hilbert function fixed, jointly with its list of centers. Its limiting ideal must be contained in the homogenized ideal of $B$. Each center of $B$ must either belong to the zero set of the limiting ideal or match a distinct center of the same specialization of $A$. Unused centers of $A$ impose no further matching conditions. One specialization satisfying all these requirements suffices and is necessary.

Sections 4–6 specify this as an incidence test in a finite product of Grassmannians and projective spaces. Section 7 describes equality of presentations. Section 8 constructs equations up to permutation radical.

## 2. Removing the grading

Let $\widetilde R$ have an extra coordinate $h_i$ on each column. Put $\epsilon(h_i)=1$ and let $\epsilon$ fix the $x$ coordinates. Use the ideal
$$
       I^h=\bigoplus_D
           \{F\in\widetilde R_D:\epsilon F\in I\},
$$
where $D$ ranges over the finite-support column multidegrees. Every $f\in R$ has a unique lift of each multidegree $D$ bounding its separate column degrees. It is
$$
          F=\prod_i h_i^{D_i}\ f((x_i/h_i)_i).
$$
In particular $I^h$ is saturated for multiplication by every $h_i$.

Apply [Theorem 3 of the bounded changes draft](../bounded-changes/Proof.md#2-exact-tests-in-ordinary-rings) to $I^h$. It gives finitely many homogeneous tests with a common exponent $a$. Write a test's center values as $(z_c,t_c)$ and its homogeneous single-column ideal as $L\subseteq K[x,h]$. Let $\widetilde Z$ be its ideal of center differences and external $L$ relations. For a multihomogeneous form, membership in $I^h$ is exactly membership in $(I^h)_K+\widetilde Z^a$ in all tests and placements.

Replace $L$ by its image $J$ at $h=1$. If $J$ is the unit ideal discard the test. Otherwise delete the zero-height centers, and replace the remaining centers by $y_c=z_c/t_c$. These new data satisfy $I_K\subseteq Z_A$. Indeed place the labels of a lift of $f\in I$ away from the deleted centers, keeping its desired assignments to the remaining centers. Evaluate those centers at $(z_c,t_c)$, and put external heights equal to one. The nonzero powers of $t_c$ can be canceled. This works for any placement, by invariance. The same argument includes extension by scalars.

We prove the first equality of (1). One containment follows from invariance. Suppose $f$ belongs to the right side, and choose its lift $F$ on the active labels.

For each retained datum and each placement of active labels there is a finite identity expressing $f$ in $I_K+Z_A^a$. Only finitely many placements matter up to renaming external labels. Allow additional external labels and all retained centers in these identities.

Homogenize each identity to a sufficiently high common multidegree, using the following choices.

* An element of $I$ lifts into $I^h$. Use such elements as generators of $I_K$.
* A center relation lifts to a coordinate of $x_c-(z_c/t_c)h_c$, which vanishes at $(z_c,t_c)$.
* An external generator of $J$ can be taken to be the specialization of a homogeneous generator of $L$.

Homogenize each multiplier separately and supply any further necessary powers of the heights. Equality holds since dehomogenization is injective in one multidegree. Thus $F$ times a monomial in the heights belongs to $(I^h)_K+\widetilde Z^a$ for that placement, with the extra external labels chosen away from every homogeneous center.

Take more dummy labels than the maximum number of original centers plus the maximum number of extra external labels used in any identity, using zero for the latter maximum if no tests were retained. Take $M\ge a$ at least all exponents in the height monomials just used. Increase $M$ to ensure $h^M\in L^a$ in each discarded test. This is possible because homogenizing a representation of $1$ in the specialized ideal gives a power of $h$ in $L$.

Multiply $F$ by $h_i^M$ for **every active and dummy label**. The resulting lift passes every original homogeneous test.

1. If any of these labels is at a zero-height center, the product lies in $\widetilde Z^a$.
2. In a discarded test there is an external dummy label, which again puts the product in $\widetilde Z^a$.
3. In any remaining case use the chosen identity, taking its extra external labels among the external dummies. The active and dummy factors supply the required powers there. Any extra height at an unused center of nonzero height is invertible modulo $\widetilde Z^a$, since it is a nonzero scalar plus a nilpotent element.

Hence the product belongs to $I^h$. Its specialization is $f$, proving the first equality. In particular at least one test was retained, since otherwise this argument with $f=1$ contradicts properness.

## 3. Primes and ordinary derivatives

Every $P_A$ is $\mathfrak S$-prime. If $f,g$ are outside it, place translates of them at the same fixed centers, each with nonzero image and with disjoint ordinary labels. The product has nonzero image since it is the tensor product over $K$ of the two images. Overlapping center assignments cause no problem since all centers have scalar values. Apply this to witnesses from any two invariant ideals outside $P_A$.

Let $P$ be the intersection of the finitely many $P_A$ of Section 2. Then $I\subseteq P$ and $P^a\subseteq I$ by the first equality of (1). Thus $P$ is contained in the permutation radical, and the reverse follows from the primeness just proved. If $I$ itself is $\mathfrak S$-prime it equals its permutation radical. Primeness applied to the product of the finitely many $P_A$ shows that it equals one of them.

For the derivative assertion we give the affine version of [the tensor argument](../bounded-changes/Proof.md#7-using-bounded-ordinary-derivatives). For each $A$ take $\ell$ so that
$$
         \partial^\alpha g\in J\quad(|\alpha|\le\ell)
                                    \quad\Longrightarrow\quad g\in J^a .
$$
The primary decomposition and Taylor argument there works for any ideal in a finite polynomial ring over a characteristic-zero field. No grading enters that step.

Expand $f$ at the center values. A coefficient of center order $b<a$ belongs to a tensor product of finite single-column polynomial spaces $V_i$ with separate degree bounds. At each such space take
$$
         D_i: g\longmapsto
                   ([\partial^\alpha g]\bmod J)_{|\alpha|\le\ell} .
$$
Decompose $V_i$ into a complement to $V_i\cap J$, a complement to $\ker D_i$ in $V_i\cap J$, and $\ker D_i$. The last space lies in $J^a$.

Suppose the derivatives of $f$ through order $a(\ell+1)$ belong to $Z_A$. Applying $D_i$ on any subset of fewer than $a-b$ positions and reduction modulo $J$ elsewhere gives zero on that Taylor coefficient. On the selected positions $D_i$ is injective on the direct sum of the first two spaces. On the others only the first space survives, again injectively. Thus each component with no kernel factor and fewer than $a-b$ factors in $J$ vanishes, by choosing the subset of its $J$ factors. Each remaining term, including its center differences, lies in $Z_A^a$. The same is automatic at center orders at least $a$. Taking a common derivative bound and using every placement now gives $f\in I$ by the first equality in (1). This proves Theorem 1. $\square$

## 4. A finite parameter space

For a datum $A$ let $S=\mathbb C[h,x]$ with its ordinary grading. Let $L_A\subseteq S_K$ be the homogeneous ideal obtained from $J$ by the full lift of Section 2 on one column. Write $S_d$ for the degree-$d$ space. Thus $S_d$ identifies by $h=1$ with $E_d=\mathbb C[x]_{\le d}$. Write
$$
                  W_A(d)=((L_A)_d)^\perp\subseteq (S_d^*)_K .
$$
This is the dual of the image of $E_d$ in the ordinary quotient after scalar extension. In particular each $W_A(d)$ contains functionals on the quotient of the degree-bounded space, including functionals detecting nilpotents. We use the entire dual. A finite center $y$ determines the evaluation vector $\operatorname{ev}_{y,d}$ on $E_d$.

We recall an elementary finiteness fact. For a fixed Hilbert function $H$ of a homogeneous quotient on $r+1$ variables, there is a finite $D(H)\ge1$ bounding the generating degrees of **all** homogeneous ideals with that function, over any extension field.

Indeed there are only finitely many monomial ideals with that Hilbert function. Otherwise pass diagonally along pairwise distinct such ideals, making the membership of each monomial eventually constant. The limiting monomial ideal has the same Hilbert function. Its finitely many generators eventually lie in every ideal in the sequence, forcing equality by the Hilbert function. For each homogeneous ideal take its initial monomial ideal in one fixed graded order. The standard monomials form a basis degree by degree by row reduction. Lifting the minimal generators of the initial ideal and reducing leading terms gives generators of the homogeneous ideal in the same degrees. Take a common bound over the finite list.

When $H$ is supplied as a rational Hilbert series one can find such a bound by a finite tree search. At each degree enumerate all extensions of the current monomial choices giving the prescribed count in that degree. Stop a branch if its generated ideal already has the full Hilbert series, computable by inclusion-exclusion on the monomial generators. In that case no further generators are possible. An infinite branch would define a monomial ideal with the given function, whose finite generation would have stopped the branch. Finite branching thus implies termination.

Use $H(d)=\dim W_A(d)$ and $D=D(H)$. Define $X_A(N)$ for any $N\ge1$ as the Zariski closure over $\mathbb C$ of the parameter point
$$
       \bigl((W_A(d))_{0\le d\le N},\,([1:y_c])_{1\le c\le p}\bigr)
         \quad\text{in}\quad
         \prod_{d=0}^N\operatorname{Gr}(H(d),S_d^*)\ \times\
                              (\mathbb P^r)^p .                         \tag{2}
$$
For a point over an extension field, closure over $\mathbb C$ means its locus defined by all the equations over $\mathbb C$ holding there. It is irreducible. One may also take the closure of the image of a rational map on an irreducible variety with the given function field. We use geometric points in a common algebraically closed extension containing the fields under discussion.

For $N'\ge N$ the projection from $X_A(N')$ onto $X_A(N)$ is surjective. Its image is closed by projectivity and contains the defining point. In particular a geometric point through degree $D$ extends successively to all degrees. The annihilators of the resulting subspaces form a homogeneous ideal $L^*$, since multiplication by each variable carrying one part into the next is a closed incidence condition. It has the fixed Hilbert function, so is generated through $D$. Thus $L^*$ is uniquely determined by the original point. No saturation of $L^*$ is assumed.

### 4.1. Precise containment criterion

Let $B$ have $q$ centers $z_1,\ldots,z_q$. Then $P_A\subseteq P_B$ if and only if there is a point $((W^*(d))_{d\le D},(Y_c)_c)$ of $X_A(D)$ such that

1. $W_B(d)\subseteq W^*(d)$ for every $0\le d\le D$.
2. A subset of the $q$ centers can be matched injectively to the $p$ indices of the $Y_c$, with $[1:z_j]=Y_c$ on each matched pair. At every unmatched index $j$ one has $\operatorname{ev}_{z_j,d}\in W^*(d)$ for all $d\le D$.

These requirements may equivalently be checked in degree $D$ alone at the chosen point. Indeed a lower-degree form in the limiting ideal may be multiplied by a power of $h$ to reach degree $D$. Both the homogeneous ideal for $B$ and the ideals of finite points are saturated for $h$. The requirements then hold in every degree by the generating bound for $L^*$. The matching stays fixed. Centers at infinity in the limit can be left unused.

## 5. Sufficiency

Let $f\in P_A$ and take $N\ge D$ bounding the separate degrees of $f$. Regard $f$ as an element of a tensor product of copies of $E_N$. For any placement at a subset of the centers of $A$, it evaluates to zero with arbitrary $W_A(N)$ inputs at the remaining positions. This is equivalent to zero in the tensor quotient because duals separate the images of the finite spaces. At a center use the degree-$N$ homogenization, which agrees with the polynomial at height one.

These vanishings are closed conditions on (2), for instance by restricting the multilinear form to the indicated subspaces in Grassmannian charts. The expressions at each used projective center are homogeneous. Hence they hold throughout $X_A(N)$. Lift the point of Section 4.1 to this space.

For any placement in $B$ use the matched centers where prescribed. At all other positions, the ordinary functionals of $B$ and the unmatched center evaluations belong to $W^*(N)$. The resulting evaluation is zero. Thus $f\in P_B$.

## 6. Necessity by a separating polynomial

Suppose the criterion fails. Put $l=\dim W_B(D)$ and choose a basis $v_1,\ldots,v_l$ of it, working over the chosen extension. Form the following closed incidence set over $\mathbb C$ in
$$
             (S_D^*)^l\times(\mathbb A^r)^q\times X_A(D) .
$$
Its coordinates in the first two factors are denoted $Q_1,\ldots,Q_l$ and $w_1,\ldots,w_q$. Require

* $Q_i\in W^*(D)$ for every $i$,
* some partial matching of the $w_j$ to the centers of the point of $X_A(D)$, with agreement as in Section 4.1, and $\operatorname{ev}_{w_j,D}\in W^*(D)$ at every unmatched index.

The matching condition is a finite union of closed conditions. Projection off $X_A(D)$ has closed image $Y$ by projectivity. The tuple $(v_1,\ldots,v_l,z_1,\ldots,z_q)$ is outside $Y$, by the degree-$D$ version of the criterion. Choose a polynomial $G(Q,w)$ over $\mathbb C$ vanishing on $Y$ and nonzero on this tuple.

### 6.1. Recovering the nonreduced ordinary quotient

Return to the original data of $A$. Choose any placement of the $q$ variables $w_j$, setting some to distinct indexed centers and leaving the others as separate ordinary columns. Let $Q_i$ range independently over $W_A(D)$. Whenever the ordinary $w_j$ are geometric points of $V(J_A)$ their evaluations belong to $W_A(D)$, so $G$ vanishes for these arguments. Here $J_A$ denotes the original affine one-column ideal in the datum, and the letter $V$ denotes its zero set.

Parametrize $Q_i$ by linear coordinates in a basis of $W_A(D)$. In these parameters and the ordinary $w_j$ the Nullstellensatz puts some power of the specialized $G$ in the sum of the corresponding $J_A(w_j)$. This is ordinary ideal membership after passing to an algebraic closure and descends by field extension. There are only finitely many placements up to renaming, so one exponent $b\ge1$ works for every placement. Thus
$$
       G^b\big|_{Q_i\in W_A(D)}=0
$$
as a polynomial in the linear parameters with values in the **tensor product of the ordinary quotients** after every placement of the $w_j$. The power is taken before polarization. It remains nonzero at the tuple for $B$.

### 6.2. First polarize, then repeat

Select a multihomogeneous component in the separate $Q_i$ of $G^b$ which is still nonzero on the tuple for $B$. This component retains every vanishing just proved since each parametrization in the $Q_i$ is linear. Polarize it in each $Q_i$, with the normalization recovering the component on the diagonal. The result is multilinear in a finite list of fresh arguments in $S_D^*$, with polynomial coefficients in the $w_j$. It vanishes when these arguments belong to $W_A(D)$ under every placement in Section 6.1, and is nonzero on the appropriate repetitions of $v_i$ and the values $z_j$.

A linear polynomial functional on $S_D^*$ is an element of $S_D$, hence gives an ordinary polynomial of degree at most $D$ by setting $h=1$. Apply this at each fresh argument, using one new column per argument. The result is a polynomial $f$ over $\mathbb C$ on the $w_j$ and the fresh columns. Its image is zero under every placement for $A$ in which **all fresh columns are ordinary**, by the tensor duality in Section 5. For $B$ its image is nonzero with all $w_j$ at the indicated centers and all fresh columns ordinary.

Now use $p+1$ copies of $f$ sharing the same $w_j$, with separate fresh columns in each copy. In any placement for $A$, at least one copy has only ordinary fresh columns. Its zero image kills the product. In the indicated placement for $B$ the product is a tensor power of a nonzero vector over a field. Thus the product belongs to $P_A\setminus P_B$. This proves necessity, and completes Theorem 2. $\square$

## 7. Equality of presentations

Delete any center lying in the zero set of its own $J$. Using a column at that center amounts to specializing an ordinary quotient, so the deletion does not change the ideal. Call the resulting list minimal.

**Corollary 3.** For minimal lists, $P_A=P_B$ if and only if the two homogeneous quotient Hilbert functions agree, the numbers of centers agree, and after permuting one list the two closed loci (2) at the common generating bound $D$ coincide.

**Proof.** Containment in both directions gives both dimension inequalities in every degree by Section 4.1. With equal dimensions, a witnessing point for $P_A\subseteq P_B$ has $W^*(d)=W_B(d)$ through $D$. Thus every center of $B$ must match a center at the witnessing point, since an unmatched one would belong to the zero set of the single-column ideal of $B$ by generation through $D$. The opposite containment forces equal list lengths. We obtain inclusion of $X_B(D)$ in $X_A(D)$ after reordering, since the parameter point of $B$ belongs to that closed locus. The reverse containment gives the other dimension inequality on these irreducible loci, so the first inclusion is equality. Conversely equality of loci gives both containments by Theorem 2. $\square$

## 8. Constructing equations up to permutation radical

The separating argument is uniform in $B$. Write $n_D=\dim S_D$ and $s=(p+1)n_D$ for the source datum $A$ of the containment test.

**Proposition 4.** It suffices to impose the center conditions of Section 4.1 on a suitable sublist of at most $s$ centers of $B$. In particular a finite system of equations for $P_A$ up to permutation radical can be constructed from the closed incidence images of Section 6 with
$$
                           1\le l\le n_D,\qquad 0\le q\le s .
$$

**Proof.** From the list of degree-$D$ evaluation vectors of the centers of $B$, take a basis of their span **from the list** and remove the selected indices. Repeat on the remaining list for $p+1$ rounds, stopping on exhaustion. Keep all selected indices. For any candidate point of $X_A(D)$ passing the test on these indices, at most $p$ selections can be outside $W^*(D)$. Any omitted vector was in the span at every round. If it were outside $W^*(D)$, each of the $p+1$ disjoint bases would have needed an outside vector. Thus all omitted indices may be left unmatched, proving the bound even with repeated values.

For each pair $l,q$ choose finitely many polynomial equations defining the corresponding closed affine image $Y$. For each such polynomial perform Section 6.1 using all placements for $A$, then Section 6.2 for **every** multihomogeneous component in the formal lists. Include the resulting products of $p+1$ copies in a finite set $\mathcal F$. The proof of membership in $P_A$ works for all these products. If $P_A\not\subseteq P_B$, the selected centers of $B$ and a basis of $W_B(D)$ fail the incidence test. Some defining equation is nonzero on that tuple. Some component of its powered form is still nonzero there. The corresponding product of copies is outside $P_B$.

The invariant ideal generated by $\mathcal F$ therefore has permutation radical $P_A$, by Theorem 1 applied to that ideal and primeness of $P_A$. This construction presupposes the defining parameter data. It gives no efficiency bound. $\square$

## 9. Examples

**Colliding roots in one row.** Over an algebraic closure a proper nonzero one-variable ideal has a generator $\prod_i(x-t_i)^{e_i}$. Homogenization gives a binary form, whose projective class determines the homogeneous ideal. In a degeneration the roots may coalesce or move to infinity. Indeed the product of the homogeneous linear factors defines a morphism from a product of projective lines to the space of binary forms up to scalar. Each degree piece above the generator degree is its product with the whole space of forms in the complementary degree, of constant dimension. The closed image of the joint root and center locus therefore supplies the limits of Section 4.

At a finite root of $B$, the generator of $B$ must divide the limiting generator there, so the required multiplicity is bounded by the sum of the incoming multiplicities. A finite center of $B$ may be absorbed by an incoming ordinary root. Otherwise distinct indexed centers must supply its copies. These are the multiplicity and center counting rules in [Nagpal and Snowden, Theorem 1.12](https://arxiv.org/pdf/2107.13027#page=5). The simultaneous specialization requirement retains algebraic relations among the parameters. In fact project the joint projective closure of the ordered parameters onto the indices used for a match or for a root multiplicity. By properness this is the closure of their projection. Its finite part is the affine closure in the partial diagonal test of that theorem.

For example, for $J_A=(x(x-t))$ with $t$ transcendental and no centers, the limit $t=0$ gives containment in the prime for $J_B=(x^2)$, and no specialization gives containment for $(x^3)$. A separating polynomial for the latter is $x_i x_j(x_i-x_j)$ on distinct columns.

**Two rows.** Take $J_A=(y,x(x-t))$ on one column $(x,y)$ with a single center $(0,t)$. Use $t$ transcendental. At $t=0$ the ordinary quotient has a nilpotent direction along the $x$ axis, with ideal $(y,x^2)$. The center specializes to the origin. Thus there is containment for this latter datum with no centers.

Keeping $(y,x^2)$ but prescribing the center $(0,1)$ destroys containment. The two requirements on $t$ are incompatible. An explicit separator is
$$
                              y_i x_j(y_i-x_j)\qquad(i\ne j).
$$
For $A$, either $y_i=0$ or $i$ is the unique center, when the expression vanishes by the ordinary relation at $j$. For the proposed target set $i$ to the center and take $j$ ordinary. The class is $x_j\ne0$. Even with no centers, changing the target to $(x,y^2)$ fails, as witnessed by $y_i y_j$. The reduced ordinary supports alone cannot detect this change.

**Shared scalar.** The invariant ideal generated by all $x_i-x_j$ in one row has the presentation $J=(x-t)$ with $t$ transcendental and no centers. Its quotient is a polynomial ring in the common value. Setting that value to a single complex number would add a relation.

These statements concern permutation ideals and their containments. They do not establish the injectivity needed for the ordinary Foulkes conjecture.
