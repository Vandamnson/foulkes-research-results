# One determinant multiplier for a fixed placement of a permutation prime

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. The statement

Let $U=\mathbb C^r$ and let $R$ be the polynomial ring on countably many columns in $U$. Suppose $I$ is a proper column-multihomogeneous ideal stable under finite permutations $\mathfrak S$ of the columns and under $\mathrm{GL}(U)$ acting on the rows. For questions about multihomogeneous determinant polynomials these hypotheses on the grading and the row action can be imposed by taking the multihomogeneous part of the intersection of the row translates. Membership for such polynomials is unchanged since they transform by a character.

By [the homogeneous intersection theorem](../bounded-changes/Proof.md#2-exact-tests-in-ordinary-rings) use a finite irredundant presentation
$$
             P_1\cap\cdots\cap P_l=\operatorname{rad}_{\mathfrak S}I,
                  \qquad(\operatorname{rad}_{\mathfrak S}I)^a\subseteq I .    \tag{1}
$$
Here the $P_i$ are incomparable permutation primes. To obtain this presentation take the multihomogeneous parts of the placement kernels from the theorem without their thickenings and intersect over placements. Each is a permutation prime by the disjointness argument in Section 2 below. Their intersection has $a$th power in $I$ by the test exponents and contains $I$, giving (1) by [the definition of permutation radical](../affine-tests/Proof.md#1-statements).

Fix one component $P$. Its datum over a finitely generated extension $K/\mathbb C$ consists of a proper homogeneous one-column ideal $J\subset K[U]$ and scalar center values $y_1,\ldots,y_p\in U_K$. Write
$$
                     W_d=J_d^\perp\subseteq \operatorname{Sym}^d U_K .
$$

Assume $W_1+\langle y_1,\ldots,y_p\rangle=U_K$, or equivalently that the ideal of maximal determinants is outside $P$. Discard any center in $V(J)$. This does not change $P$ since such a center is a specialization of an ordinary column.

Choose fixed labels $C=\{c_1,\ldots,c_p\}$. The **fixed placement kernel** $Q$ tests $c_j$ at $t_j y_j$ for independent indeterminates $t_j$, using independent copies of $K[U]/J$ at every other label, over the field $K(t_1,\ldots,t_p)$. Take the kernel on $R$. The independent scales test each multidegree separately. Then $P=\bigcap_{\sigma\in\mathfrak S}\sigma Q$.

**Theorem 1.** There is a fixed multihomogeneous linear combination $G$ of products of maximal determinants, allowing constants, and a finite set $F$ containing its support and $C$, such that
$$
              GQ\subseteq I,\qquad
              GH\in I\ \Longleftrightarrow\ H\in Q                      \tag{2}
$$
for all polynomials $H$ using only $C$ and labels outside $F$. In particular $H$ may reuse the designated center labels of $G$ to arbitrary degrees. Its other labels are fresh.

For multihomogeneous $H$, the right side of (2) means that the evaluation with the indicated centers and every choice of independent ordinary tensors in the $W_d$ is zero. It sees the full quotient, including nilpotents. Neither the number of ordinary labels nor their degrees enter the choice of $G$. This permits exact calculations in a selected quotient when a common multiplier can be maintained in all the expressions being compared.

## 2. Separating the placement

Let $\Sigma$ be the finite-support permutations fixing every designated center. Then $Q$ is $\Sigma$-prime. Indeed two nonzero images can be made ordinary-disjoint by such permutations. They multiply to a nonzero tensor over the parameter field with its independent scales. This is the criterion for primeness against products of $\Sigma$-invariant ideals. It implies $P$ is prime against products of $\mathfrak S$-invariant ideals by passing to all translates. Here and below an ideal outside another means it is not contained in it. Every other global component $P_j\ne P$ is outside $Q$ since containment in $Q$ would imply containment in $P$ by full permutation invariance.

Classify placements by the partial injection $\pi$ specifying which designated labels land at which center indices. The remaining designated labels are ordinary, and other columns can use the unused center indices. Let $Q_\pi$ be the intersection of all placement kernels of this type. They are multihomogeneous and $\Sigma$-invariant. There are finitely many, with intersection $P$. A full permutation gives $Q_\pi=\pi Q$ up to inversion of the convention, so containment in $Q$ implies equality by finite order.

**Every nonfull type has $Q_\pi\not\subseteq Q$.** Take an unmatched designated label $c_j$. Choose $d$ with $y_j^d\notin W_d$, possible by the deletion of redundant centers. Let $m=\dim W_d$. There is an alternating multilinear form on $m+1$ copies of $\operatorname{Sym}^d U$ with complex coefficients nonzero at $y_j^d$ and a basis of $W_d$. One may take a nonzero coordinate minor over the parameter field. Use this form on $c_j$ and $m$ fresh column powers. Its value at the fixed placement is nonzero by tensor duality. If all these arguments are ordinary, its value is zero *in the ordinary quotient* because it vanishes on every $m+1$ independent tensor arguments from a space of dimension $m$. Take $p+1$ copies sharing $c_j$ and using separate fresh columns. Every placement of the nonfull type has at least one copy with only ordinary arguments. At $Q$ the product stays nonzero because $c_j$ is scalar and the remaining inputs are independent. This gives the required separation, also for $m=0$.

We record row stability. The global components are precisely the minimal permutation primes over $I$ by primeness and the finite product criterion. Hence the row group permutes them and fixes each one by irreducibility of the group. Indeed inclusion in a row translate of a fixed ideal is Zariski closed on the row group by testing each polynomial in its finite-dimensional coefficient space. Now each row translate $gQ$ is $\Sigma$-prime containing $P$. Therefore some $Q_\pi\subseteq gQ$. The finitely many choices again give closed subsets covering the row group, so one choice works for *every* $g$. At the identity this implies $Q_\pi=Q$ by the preceding separation. Consequently $Q\subseteq gQ$ for every $g$ and the inverse gives equality.

## 3. The annihilator

For multihomogeneous $\Sigma$-invariant ideals $N$ outside $Q$ take
$$
               J'=\bigcup_{N\not\subseteq Q}(I:N)=(I:N_0)
$$
for one such $N_0$. This holds because products of two eligible $N$ remain outside $Q$ by $\Sigma$-primeness, and the directed union stabilizes by [equivariant Noetherianity with finitely many labels fixed](../simultaneous-splitting/Proof.md#2-two-finiteness-facts). We have $J'\subseteq Q$ by primeness and $J'$ is multihomogeneous, $\Sigma$-invariant and row-stable. For each such $N$,
$$
                       Nf\subseteq J'\quad\Longrightarrow\quad f\in J'          \tag{3}
$$
because $N_0N$ is eligible.

Take $M$ the product of all $Q_\pi$ not equal to $Q$ and all other $P_j$. Then $M\not\subseteq Q$, while $MQ\subseteq\operatorname{rad}_{\mathfrak S} I$. Hence $Q^a\subseteq J'$ by using $M^a$ in the union. For the least $e\ge1$ with $Q^e\subseteq J'$, the ideal $N_0 Q^{e-1}$ is outside $J'$ by (3), and its product with $Q$ lies in $I$. Thus the row-stable multihomogeneous ideal $(I:Q)$ has an element outside $J'$.

## 4. Obtaining a bracket polynomial

Write $\mathfrak D$ for the ideal of all maximal determinants. This is a multihomogeneous $\Sigma$-invariant ideal outside $Q$ by the spanning assumption.

Start with a homogeneous $f\in(I:Q)\setminus J'$ of degree $b$. For a square matrix $D$ whose columns are arbitrary complex linear combinations of the available columns, and any constant matrix $B$, the polynomial
$$
                       f(B\operatorname{adj}(D)x)
$$
is in $(I:Q)$. Indeed each coefficient in $B$ of $f(Bx)$ is there by row stability and interpolation, and we can substitute polynomial matrix entries even if $D$ overlaps the support of $f$. The displayed polynomial is $\mathrm{SL}(U)$-invariant by $\operatorname{adj}(AD)A=\det(A)\operatorname{adj}(D)$.

If all such polynomials were in $J'$, interpolate in $B$ and substitute $B=D$ to get $(\det D)^b f\in J'$ for all $D$. The span of $(\det D)^b$ contains every product of $b$ determinants. On any finite label list of size at least $r$ this is the irreducible rectangular representation of the column linear group by matrix Cauchy, and the span is a nonzero subrepresentation. Thus $\mathfrak D^b f\subseteq J'$, impossible by (3) and spanning. This includes $b=0$.

We have therefore obtained an $\mathrm{SL}(U)$-invariant outside $J'$ in $(I:Q)$. Keep one such multihomogeneous component $G$. It is a bracket polynomial by the invariant theorem. Its orbit satisfies
$$
                    GQ\subseteq I,\qquad (I:\langle\Sigma G\rangle)=Q .         \tag{4}
$$
Indeed the orbit annihilator is multihomogeneous and $\Sigma$-invariant. If outside $Q$ it would force $G\in J'$ by (3).

For $H$ outside $Q$ take more than $|\operatorname{supp}G|$ copies of $H$ sharing the designated centers and with separate ordinary columns. Their product is outside $Q$ by tensor independence. By (4) some translate of $G$ times that product is outside $I$. Keep one copy with ordinary support avoiding the translate, dropping the others. By $\Sigma$-invariance and disjointness we get $GH\notin I$ for any ordinary labels disjoint from $G$. Take $F$ to be the union of $C$ with the support of $G$. This proves (2). $\square$

## 5. Additional labels on the ordinary zero set

Let $X=V(J)$ over an algebraic closure of $K$. Fix $b$ further ordinary labels. For each list $\lambda$ of $b$ irreducible components of $X$, with repetitions allowed, define $Q_\lambda$ as follows. Keep the original centers and the ordinary quotient on all other labels. At the new $b$ labels take independent generic points of the respective components. Contract the resulting kernel to $R$.

**Proposition 2.** For each inclusion-minimal kernel $Q_\lambda$ from this finite collection there is a multihomogeneous bracket multiplier $G'$ with the criterion
$$
                       G'H\in I\quad\Longleftrightarrow\quad H\in Q_\lambda
$$
whenever $H$ uses only the two sets of designated labels and columns away from the support of $G'$ and a fixed finite set. In particular one can retain any finite collection of nonvanishing tests attainable at a single tuple of points of $X$ by selecting a suitable minimal kernel.

**Proof.** Choosing a generic point on a component amounts to first taking the quotient by its minimal prime and then embedding into a function field. Indeed the product of the chosen components is irreducible over the algebraically closed parameter field, and the remaining independent tensor factors preserve this injection. The components are homogeneous since $X$ is a cone.

Let $\Sigma'$ fix both sets of designated labels pointwise. Each $Q_\lambda$ is multihomogeneous and $\Sigma'$-prime by the same disjointness argument. We have
$$
               Q\subseteq\bigcap_\lambda Q_\lambda,\qquad
                 \left(\bigcap_\lambda Q_\lambda\right)^a\subseteq Q
$$
for some fixed $a$. On the $b$ designated columns the sum of the copies of $\sqrt J$ is nilpotent modulo the copies of $J$. For example take $a=b(e-1)+1$ if $(\sqrt J)^e\subseteq J$ after scalar extension. Modulo the radicals the tensor product embeds into the direct sum of the component tests, by tensoring the injections into the direct sums of minimal-prime quotients.

After removing redundant components the intersection presents the minimal $\Sigma'$-primes over $Q$. They are row-stable by the connectedness argument of Section 2. Use Sections 3–4 for the ideal $Q$ with group $\Sigma'$ and the chosen minimal kernel $Q_\lambda$. For the ideal $M$ there take just the product of the other components. The power containment just proved suffices. The determinant ideal remains outside $Q_\lambda$ by using the original centers and fresh ordinary columns. This gives a second multiplier $G_1$. Choose the new designated labels and the ordinary labels of $G_1$ away from the first multiplier $G$. Then $G'=GG_1$ works by applying (2) first to $G_1H$, then the second criterion to $H$.

For simultaneous nonvanishings choose any list of components containing the given tuple. Nonzero values there give nonvanishing at the corresponding generic points. Passing to a minimal kernel contained in this one retains all these nonvanishings. $\square$

One may thus arrange finitely many disjoint bases of $\langle X\rangle$ with ordinary columns made generic on suitable components. The number of such labels is chosen before the size of the multiplier is known.

There is also a limitation. Within $Q$, multiplying by any fixed polynomial outside $Q$ cannot remove an ordinary direction on fresh labels. Two polynomials outside $Q$ sharing only the designated scalar centers have nonzero product modulo $Q$, by tensor independence over the field of center scales.

## 6. Selecting a component at the top-degree optimum

For an ideal as in Section 1 with unbounded surviving orders, use the function $\Gamma$ of [the largest-degree formula](../top-degrees/Proof.md#1-a-uniform-formula). At a fixed parameter $t>0$ let $q_*$ be the largest dimension of $\langle V(J)\rangle$ among optimal tests. A component of (1) can be chosen with an optimal test of this dimension, even if the original optimum was witnessed by a redundant test.

Indeed take its placement prime $P_0$, and choose a retained $P$ contained in $P_0$. Products constructed by the original test survive modulo $P$. The retained test for $P$ is spanning, and every product outside $P$ evaluates nontrivially in one placement of this test. The upper estimate by projecting away shared directions in [Sections 3–4 of that proof](../top-degrees/Proof.md#31-passing-to-the-residual-space) applies to all of them without changing any entries. Conversely every nonzero evaluation there gives survival modulo $I$. Thus its limiting optimum at $t$ is exactly $\Gamma(t)$.

For $D_k\to\infty$, $D_k=o(k)$, the original test supplies products with normalized top sum tending to $\Gamma(t)$ and $D_k N_{D_k}/k$ tending to $q_*$ by [the splitting construction](../top-degrees/Proof.md#6-when-high-degrees-can-occur-on-many-labels), where $N_d$ counts degrees at least $d$. The excess bound in the retained test forces its coherent span to have dimension at least $q_*$, hence exactly that dimension. Theorem 1 applies to this component.

For [adjacent ordinary Foulkes failures](../coherent-direction/Proof.md#1-the-restriction), this selects an optimal component with a nonzero pure-power direction if the fixed-rank family has unbounded orders. The multiplier criterion requires an actual common factor in the expressions being tested. A change of labels inside the factor can invalidate it. No conclusion for the unrestricted conjecture follows on its own.

## 7. An example with a thickening

Let $p=r-1\ge1$, $e\ge2$, $a\ge1$. For a column $i$ write $\mathfrak m_i$ for its coordinate ideal. Set
$$
      P=\sum_{|B|=p+1}\prod_{i\in B}\mathfrak m_i^e,\qquad I=P^a .
$$
For $P$ allow $p$ arbitrary generic scalar centers and the single-column quotient by $\mathfrak m^e$ elsewhere. Indeed a monomial survives some placement exactly when at most $p$ labels have degree at least $e$. For the designated labels $c_1,\ldots,c_p$ take
$$
       G=[c_1\cdots c_p w]^{e(a-1)}\prod_{\nu=1}^e [c_1\cdots c_p z_\nu]
$$
on distinct further labels. Each designated degree is $ea$. A product of $a$ generators as in $I$ must use at least $a$ groups of $e$ occurrences outside the designated labels. If all fresh degrees of a multihomogeneous $H$ are below $e$, only $a-1$ groups are available at $w$. Every term of $GH$ is then outside the monomial ideal, and $GH\ne0$ for $H\ne0$ in the polynomial ring. A fresh degree at least $e$ supplies the last needed group and puts every term in $I$. This verifies (2) in the example, including arbitrary degrees on the designated labels.
