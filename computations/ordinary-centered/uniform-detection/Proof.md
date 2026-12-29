# Uniform detection by repeating products of determinants

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. A finite product and its repeating part

Fix $U=\mathbb C^r$ and a permutation-invariant ideal $I$ of the polynomial ring on countably many $U$-columns. We use finite permutations. A product $G$ of $k$ determinants of $r$ columns is **surviving** if $G\notin I$. Its order is $k$ and its degrees $d_i$ count occurrences of its labels. In a **repeating template**, copies share designated center labels and use mutually disjoint ordinary labels everywhere else. Every finite product of these copies must survive.

**Theorem 1.** There are constants $H,k_0$ depending only on $I,r$ with the following property. From any surviving product $G$ of order $k\ge k_0$, delete at most $H$ labels from its list of degrees. There is a repeating template of the **same order** with at most $r$ centers in which every retained label is ordinary and has its original degree. All additional ordinary labels have degree one.

In fact the entries in the determinants at all the retained labels can be kept exactly as they are. In the remaining places put fresh singletons and centers. The $H$ labels being set aside need not be the largest.

Suppose that the surviving orders are unbounded. Write $N_t=\#\{i:d_i\ge t\}$ and
$$
           \rho_t=\limsup_{k\longrightarrow\infty}\
                   \max_{G\text{ surviving of order } k} N_t/k .
$$
Dropping factors gives survival at every order. Use $d_1\ge d_2\ge\cdots$ in the following corollary.

**Corollary 2.** With a possible increase in $H$, the following hold for **every** surviving product at **every** order, simultaneously at every integer $t\ge1$:
$$
        \sum_{\substack{i>H\\d_i\ge t}}d_i\ \le\ t\rho_t k,\qquad
        N_t\ \le\ \rho_t k+H.                                         \tag{1}
$$
More generally let $\phi$ be any nonnegative function on positive degrees and let $R(\phi)$ be the supremum of the sum of $\phi$ on the ordinary degrees of a repeating template divided by its order. For any one $G$ a single exceptional set of at most $H$ labels works for all such $\phi$:
$$
                    \sum_{\text{retained }i}\phi(d_i)\le k R(\phi).    \tag{2}
$$

Indeed (2) follows directly from the template, allowing deletion of every positive degree at bounded orders. For the mass estimate, a template of order $k$ has ordinary mass at degrees at least $t$ at most $t\rho_t k$ by [rational redistribution, Section 4](../fractional-degrees/Proof.md#4-uniform-control-of-the-large-degrees). Replace each ordinary degree $d\ge t$ by $d/t$ positions of degree $t$ after taking a common multiple, and repeat. Removing the largest $H$ degrees minimizes the remaining mass. Counting the remaining degrees at least $t$ proves the second inequality in (1).

These conclusions apply to the [omission products](../simultaneous-splitting/Proof.md#6-omission-products) in the ordinary Foulkes investigation. They constrain an entire family of surviving tests. They leave the unrestricted conjecture open.

### 1.1. Idea of the proof

We use independent symmetric tensors for the ordinary columns of each positive degree. This converts disjoint products into ordinary multiplication in a polynomial ring with infinitely many variables. A zero of its defining ideal gives evaluations that can be reused in every copy. The central step is to detect an arbitrary nonzero class by a derivative of bounded order at such a zero. Derivatives at ordinary entries cost one whole label each. At a fixed center, a derivative costs only one letter.

For the derivative bound, the infinitely many degrees cause a difficulty. We handle them by freezing enough tensor entries at a generic point to recover a single finitely generated ideal in $r$ variables. We can then work with ordinary columns and a Rees algebra having a fixed number of variables per column.

## 2. A polynomial ring on tensor lists

Fix $s$ center columns $y_c$ with arbitrary polynomial coordinates, allowing $s=0$. For each $d\ge1$ take countably many tensor variables
$$
                   Q_{d,i}\in\operatorname{Sym}^d U .
$$
Let $S$ be the polynomial ring on all coordinates of these tensors and centers. Each polynomial uses just finitely many. Use all substitutions fixing the centers and replacing each tensor variable by a finite linear combination of contractions
$$
            Q_{d,i}\ \longmapsto\
            \sum_{e\ge d,j} C_{\psi_{e,j}}Q_{e,j},\qquad
                         \psi_{e,j}\in\operatorname{Sym}^{e-d}U^* .    \tag{3}
$$
The contraction is defined by $C_\psi(v^e)=\psi(v)v^d$. Coefficients are arbitrary and can be zero. These substitutions compose by multiplication of forms. Call an ideal stable if it is preserved by (3).

An ideal stable under the invertible substitutions alone is stable under all of (3). Indeed on the finite lists in question interpolate from the identity to (3), leaving other variables fixed. The diagonal blocks by degree are invertible except at finitely many parameters. The block triangular inverse has the same form. Polynomial interpolation proves the assertion. We will use this observation for colons and annihilators.

### 2.1. Ordinary columns with auxiliary variables

In the polynomial ring on actual columns $x_i\in U$ with the centers as coefficients, use the following correspondence. In degree $d_i>0$ at each used $x_i$, extend from powers $x_i^{d_i}$ to separate multilinear inputs $Q_{d_i,j_i}$, taking distinct variables at each degree. Call this the **lift**. Powers span the symmetric power, so the lift is unique. Conversely, restriction to powers returns the given polynomial.

* For a stable ideal $L\subset S$, its ordinary ideal consists in each ordinary multidegree of the polynomials whose lifts belong to $L$. Take the direct sum over multidegrees. This is a permutation-invariant ideal. Multiplication at an existing column uses contraction in (3), and new columns use fresh list entries.
* Given a permutation-invariant ideal homogeneous in the separate ordinary columns, take the stable ideal generated by all its lifts. Its ordinary ideal is exactly the starting ideal. In an expression in the generators after (3), project to degree one at each desired list entry and zero elsewhere. Every contributing generator term then uses separate tensor variables at all its positions. On restriction to powers it is the original ideal member with renamed ordinary columns, multiplied by the scalar forms from the contractions. Other multipliers are harmless.

Neither direction requires homogeneity at the centers. The ordinary ideal determines the stable ideal. Independent entry scaling isolates multihomogeneous components, and polarization by mixing each list, followed by extraction of the component linear in each new argument, gives multilinear elements of the ideal. Substitution back recovers the component up to a nonzero scalar.

Consequently stable ideals satisfy the ascending chain condition and are generated under (3) by finitely many multilinear polynomials. Indeed the ordinary ideals have the ascending chain condition by [fixed-row equivariant Noetherianity](https://arxiv.org/pdf/1310.1705#page=10), also with finitely many fixed variables as in [the word argument](../simultaneous-splitting/Proof.md#2-two-finiteness-facts). The same ordinary finiteness holds over localizations of polynomial coefficient rings over a field. One can contract to the polynomial ring first, apply the finite generation there and localize again.

We will also use this correspondence while holding finitely many additional tensor variables fixed. They are simply additional coefficient variables. Only the other entries are substituted or polarized.

### 2.2. Stable primeness

**Lemma 3.** A proper stable ideal $P$ which is prime for products of stable ideals is an ordinary prime ideal of $S$.

**Proof.** First $P$ is radical. Take $f$ in its radical. On finitely many lists, consider first just linear mixing within the degrees occurring in $f$. The ideal generated by the resulting polynomials on short lists of lengths
$$
                       D_d=\dim\operatorname{Sym}^d U
$$
has a power contained in $P$, say the $n$th power. Indeed the radical is stable, and this short-list ideal has a finite generating set in the radical.

We check that the product of $n$ copies of $f$ on **independent** long-list arguments belongs to $P$, keeping the same centers. On restriction after any linear mixing to the short lists this follows from the previous paragraph. Here and below one may pad with unused entries. In a finite-dimensional space with the given upper bounds on total degree per list and total center degree project orthogonally onto the complement of $P$ in that space, using the factorial polynomial metric. The projection commutes with unitary mixing of each list. It also commutes with truncating to the first $D_d$ entries and lifting by ignoring the others. The latter is an orthogonal projection preserving $P$. Thus the complementary component restricts to zero on the short lists after every unitary mixing. Each list of vectors in a space of dimension $D_d$ can be taken by such mixing to one with only its first $D_d$ entries possibly nonzero. Hence the complementary component vanishes everywhere.

Now (3) on these independent copies gives any product of $n$ substitutions of $f$, even with overlaps between the resulting lists. The stable ideal generated by $f$ has $n$th power in $P$, so $f\in P$.

Suppose $ab\in P$. For any ordinary prime $\mathfrak p$ containing $P$, if $a\notin\mathfrak p$, apply the interpolation path from the identity to any substitution (3) to the product. Modulo $\mathfrak p$ the polynomial in the path parameter obtained from $a$ is nonzero at zero, so that from $b$ is identically zero. In particular all substitutes of $b$ belong to $\mathfrak p$. More generally if **any** substitute of $a$ lies outside $\mathfrak p$, start the path there and end at any desired substitution. All interpolated maps are of form (3), so again every substitute of $b$ belongs to $\mathfrak p$. Thus the product of the two stable ideals generated separately by $a,b$ is in every such prime. It is in $P$ by radicality. Stable primeness finishes the proof. $\square$

## 3. A uniform derivative theorem

For an ideal $J\subset S$ write
$$
        D_n(J)=\{f:\partial^\alpha f\in J\text{ for all }|\alpha|\le n\},
                        \qquad D_0(J)=J .
$$
The derivatives include center coordinates. These are ideals by the product rule and are stable when $J$ is stable by the chain rule.

**Theorem 4.** For every stable ideal $L\subseteq S$ there is a finite $n$ for which
$$
                              D_n(\sqrt L)\subseteq L .                \tag{4}
$$

### 3.1. The eventual annihilator

Suppose otherwise. Choose a maximal stable counterexample $L$ by Section 2.1. Put $D_n=D_n(\sqrt L)$ for this proof. The stable ideals $(L:D_n)$ ascend, so for some $n_0$,
$$
                         P=(L:D_n)\qquad(n\ge n_0).                    \tag{5}
$$
This is proper and contains $\sqrt L$. To see the latter, (5) first gives $L\subseteq P$, and we now prove $P$ prime.

Indeed let $A,B$ be stable ideals with $AB\subseteq P$ and $B\not\subseteq P$. Then $B D_{n_0}\not\subseteq L$ but $B D_{n_0}\subseteq (L:A)$. This colon is stable and strictly larger than $L$. By maximality some $D_n$ with $n\ge n_0$ lies in it, since $\sqrt L\subseteq\sqrt{(L:A)}$. Hence $A\subseteq P$. Lemma 3 gives ordinary primeness as claimed.

### 3.2. Finitely many fixed entries

In the field $F=\operatorname{Frac}(S/P)$ take $W_d\subseteq\operatorname{Sym}^d U_F$ spanned by the images of all $Q_{d,i}$. These spaces are closed under contraction to lower positive degrees. Indeed if a contracted higher entry lay outside the span at $d$, it would increase the rank witnessed by a basis from the list at $d$. A nonzero minor exhibiting that increase comes from a larger minor in $P$ by substituting the contraction for one fresh degree-$d$ entry. This contradicts stability. It suffices to use contractions by a basis over $\mathbb C$ and extend scalars.

Thus the orthogonal spaces under the natural dual pairing form a homogeneous ideal
$$
                   J_F=\bigoplus_{d\ge1} W_d^\perp\ \subset F[U].
$$
Here $F[U]$ denotes a polynomial ring in $r$ scalar variables over $F$. Choose a finite degree bound $b$ for generators. Freeze all centers and finitely many list entries giving bases of the $W_d$ for $d\le b$. Write $A$ for the polynomial ring on these frozen coordinates and
$$
                    P_0=A\cap P,\qquad K=\operatorname{Frac}(A/P_0).
$$
One has $K\subseteq F$. Linear algebra on the frozen entries through degree $b$ gives an ideal $J\subset K[U]$ generated by finitely many homogeneous polynomials with $J_F=J\otimes_K F$. In particular the annihilator of its degree-$d$ part becomes $W_d$ after extension to $F$ for **every** $d$. All other formal list entries will be called fresh.

### 3.3. Lifting the coefficient field

We give the details of the change of coefficients so that polynomial identities over $K$ can be used before reducing modulo $P_0$. Choose a transcendence basis of $K$ from the images of the frozen coordinates. Let $k'$ be the field of rational functions in those coordinates over $\mathbb C$, embedded in $A_{P_0}$. Then $K/k'$ is finite separable. Form the local ring
$$
          A'=(A_{P_0}\otimes_{k'}K)_{\mathfrak m},
$$
where $\mathfrak m$ is the kernel of reduction on the first factor followed by multiplication into $K$. This is a localization of a polynomial ring over $K$ in the remaining frozen coordinates. The map $A_{P_0}\to A'$ is faithfully flat, being flat and local. Also
$$
                             A'/P_0A'=K .
$$
Indeed modulo $P_0$ the tensor product is $K\otimes_{k'}K$, a finite product of fields since the extension is separable. The chosen localization keeps the multiplication factor. The copy of $K$ from the second factor therefore gives a section of the residue map.

### 3.4. A Rees algebra on ordinary columns

With the frozen coordinates now as coefficients, use Section 2.1 on the fresh lists. Write $L_{\rm ord}$ for the ordinary ideal from $L$. Put
$$
        M=A'[x_i:i\ge1]/L_{\rm ord}A'[x_i:i\ge1]
$$
where the $x_i$ are actual $U$-columns. Let $T$ be the image in $M$ of the extended ordinary ideal from $D_{n_0+1}$. Let $B\subset M$ be the ideal generated by $P_0$ and $J(x_i)$ for every $i$, using the copy of $K$ in $A'$.

We claim that
$$
                                  BT=0 .                               \tag{6}
$$
First $P_0$ kills even the ordinary image of $D_{n_0}$ by (5), since it involves no fresh list entries. Take a homogeneous $j\in J$ and an ordinary polynomial whose fresh lift is in $D_{n_0}$. If $x_i$ is unused there, multiplication by $j(x_i)$ kills its class. Indeed the lift of $j$ evaluated at a fresh tensor entry is zero in $F$ by construction. To use (5), lift the coefficients of $j$ from $K$ to $A_{P_0}$ and clear a denominator outside $P_0$. The resulting lifted form is in $P$. The two factors use distinct fresh entries, so their product is in $L$ by (5). In $A'$ the coefficients agree with the ones in the copy of $K$ modulo $P_0A'$, which already kills the class in question.

For an ordinary lift in $D_{n_0+1}$ using $x_i$, expand in monomials of $x_i$ first. Each coefficient has lift in $D_{n_0}$, since it is obtained by a first derivative at that tensor entry in the monomial dual basis. The preceding disjoint argument kills each coefficient, and multiplication by the monomials of $x_i$ proves (6). The argument extends to the whole ideal by linearity and multiplication. This one derivative avoids assuming that multiplication of two polynomials using the same ordinary label lifts to multiplication on independent entries.

The Rees algebra $M[Bu]\subseteq M[u]$ has the ascending chain condition on permutation-invariant ideals. Indeed the algebra is an equivariant quotient of a polynomial ring with just $r$ column coordinates and one additional variable per fixed homogeneous generator of $J$ in each column, over $A'$, together with finitely many fixed variables for generators of $P_0$. Use Section 2.1. Its invariant graded ideal
$$
                      \bigoplus_{l\ge0}(T\cap B^l)u^l
$$
has homogeneous generators in bounded degrees up to permutations. Above their maximum degree all components vanish by (6), since each generator must be multiplied by at least one factor with a coefficient in $B$. We obtain a fixed $a\ge1$ such that
$$
                                T\cap B^a=0 .                          \tag{7}
$$

### 3.5. Derivatives force membership in the high power

Take $n\ge\max(n_0+1,a)$ and $f\in D_n$ multilinear on separate fresh list entries, with coefficients in the original center coordinates. Let $f_{\rm ord}$ be its polynomial on ordinary columns. In $A'$ expand the coefficients by Taylor's formula at the center values in $K$. Each difference of an actual coordinate and its residue in the coefficient field belongs to $P_0A'$. Thus terms of Taylor order at least $a$ already contribute to $B^a$.

For a Taylor coefficient of order $b'<a$, allow fewer than $a-b'$ fresh tensor inputs of the resulting polynomial to be arbitrary. Put every remaining input in its $W_d$ over $F$. The value is zero. Indeed expand the arbitrary inputs in coordinate bases. The resulting polynomials before evaluating center coordinates are derivatives of $f$ of orders less than $a$, up to constant factors, and belong to $\sqrt L\subseteq P$. The other entries may be replaced by arbitrary members of the corresponding lists, with repetitions, by stability of $P$. Evaluation in $F$ uses exactly the prescribed center residues. Taking the $F$-linear spans proves the assertion.

Choose over $K$ a complement to $J_d$ in the space of homogeneous forms of each used degree $d$. The dual of this complement is realized by the annihilator of $J_d$, which extends to $W_d$ over $F$. In the tensor product expansion of the Taylor coefficient on ordinary columns using these direct sums, each nonzero component uses $J_d$ in at least $a-b'$ positions. Otherwise test the factors there on the duals of $J_d$ annihilating the chosen complements and test all remaining factors on the annihilators of $J_d$, contradicting the preceding vanishing. Thus the coefficient is in the $(a-b')$th power of the sum of the column ideals $J(x_i)$. The Taylor term including its center differences contributes to $B^a$.

We have proved that $f_{\rm ord}$ has image in $T\cap B^a$ and vanishes in $M$. Faithful flatness in Section 3.3 implies vanishing after localizing the original ordinary quotient at $P_0$ already. There is some $q_f\in A\setminus P_0$ with $q_f f_{\rm ord}\in L_{\rm ord}$, hence
$$
                                  q_f f\in L .
$$

Finally choose finitely many multilinear generators of $D_n$ under (3), taking all their tensor entries fresh by renaming. Their original center variables need no renaming. The product $q$ of the resulting denominators is outside $P_0$ by primeness. Since each generator uses none of the frozen tensor entries, all substitutions of its arguments, including substitutions **into** the frozen lists, can be performed while leaving $q$ fixed. Thus $qD_n\subseteq L$. This gives $q\in P\cap A=P_0$ by (5), a contradiction. Theorem 4 follows. $\square$

## 4. Repetition with exceptional labels

Replace $I$ by the direct sum of its intersections with the individual column multidegree spaces. This is an ideal and does not change whether any product in question survives. For $s=0,\ldots,r$, designate $s$ labels as centers, regard their columns as $y_c$, and form the stable ideal $L_s$ from $I$ by Section 2.1. The bound $n_s$ in (4) is independent of which labels are chosen, by permutation invariance. Increase all $n_s$ if necessary to have $n_s\ge1$.

Fix a surviving product $G$. Its lift, with any such $s$ centers, lies outside $L_s$. Some derivative of order at most $n_s$ lies outside $\sqrt{L_s}$. It is nonzero at a common zero of $L_s$ over an extension field $E$ of $\mathbb C$. For instance take the fraction field modulo a prime containing $L_s$ and avoiding the derivative. No finite-dimensional Nullstellensatz for an infinite ring is required.

Write $y_c^*$ for the center values and $W_d^*$ for the span of the degree-$d$ entries and all contractions to degree $d$ from higher entries at this point over $E$. Every $W_d^*$ lies in $\operatorname{Sym}^d W_1^*$ by contraction in all but one letter. A polynomial in $I$ of one multidegree evaluates to zero on arbitrary separate ordinary inputs from the $W_d^*$ and the given center values. This follows by (3) and multilinearity, first with complex contraction covectors, then by extension of scalars.

The derivative test replaces at most $n_s$ ordinary inputs by arbitrary tensors and differentiates a total of at most $n_s$ individual center letters. Call the affected ordinary labels exceptional. The ordinary lift is multilinear, so no input requires two derivatives. In a nonzero term of the center product rule at most $n_s$ determinants have a changed center letter. All other center letters still have their given values.

### 4.1. Reaching full span

If
$$
                W_1^*+\langle y_c^*:1\le c\le s\rangle\ne U_E ,
$$
every determinant apart from those with a changed center letter must contain some exceptional ordinary label. Indeed expand the unchanged tensors in products of vectors from $W_1^*$. A determinant with all its letters in a proper subspace gives zero.

We can choose the centers and test so that this deficiency does not occur at sufficiently large order. Define $b_r=n_r+1$ and, recursively,
$$
                   b_s=n_s+n_s b_{s+1}\qquad(0\le s<r).
$$
Start with $k\ge b_0$. At stage $s$ we have at least $b_s$ determinants containing **all** the chosen centers, counting multiplicities. This is true at $s=0$. Apply the derivative test anew to the **whole original** product. If the span is deficient, at least $b_s-n_s$ of the indicated determinants each contain one of at most $n_s$ exceptional labels. For $s<r$ choose one occurring in at least $b_{s+1}$ of them and add it as a center. For $s=r$ the deficiency is impossible since the selected determinants have no other positions. Thus for some $s\le r$ we obtain a test with full span.

### 4.2. Restoring a template

Keep every ordinary label untouched by the derivative with its assigned tensor entry. For the remaining labels, including all centers, expand the nonzero differentiated evaluation multilinearly in individual letters. This is legitimate also for an exceptional symmetric tensor by polarization. Use for the individual letters a basis of $U_E$ selected from $W_1^*$ and the given center values. Some term remains nonzero.

At each of these individual places put a fresh singleton if the selected basis vector came from $W_1^*$, and the corresponding shared center otherwise. The center values can be used repeatedly. A determinant with the same center twice would have zero evaluation and cannot occur in the chosen term. This gives a product of the same order, with the unchanged labels in their original places. Its evaluation on ordinary tensor arguments and center values is nonzero. All copies can use these same values with separate ordinary names, so each product of copies also has nonzero evaluation. By the vanishing property above, each lies outside $I$. The bracket product itself has complex coefficients even though the certifying values may lie over an extension field.

This proves Theorem 1 with $k_0=b_0$ and $H=\max_{0\le s\le r}(s+n_s)$. $\square$

## 5. A consequence for disjoint products of ideals

Let $J$ be any permutation-invariant ideal homogeneous in each column degree, and fix $q\ge1$. Write $J^{\# q}$ for the ideal generated by products of $q$ elements of $J$ on pairwise disjoint finite sets of columns. Then for some $C=C(J,q)$ the following implication holds.

If every coefficient obtained from a polynomial $f$ by expanding in any set of at most $C$ columns belongs to $J$ in the remaining columns, then
$$
                                  f\in J^{\# q}.
$$
This includes expansion in the empty set. We can assume $f$ multihomogeneous by projecting onto degrees, since taking coefficients commutes with that projection on the remaining variables.

Indeed let $L$ be the stable ideal associated to $J^{\# q}$ with no centers. The lift of every homogeneous member of $J$ belongs to $\sqrt L$. Its $q$th power is obtained by identifying corresponding **formal** entries in the lift of a disjoint product of $q$ copies. Take $C$ from (4) for this $L$. All partial derivatives of the multilinear lift of $f$ of order at most $C$ are zero or lifts of the indicated coefficients in suitable coordinate bases, so that lift belongs to $D_C(\sqrt L)$. Apply Theorem 4 and return to ordinary columns. $\square$

## 6. Prescribed centers and the number of changed entries

Fix $p\ge0$ labels in advance as the allowed centers. Apply Theorem 4 with $s=p$ and denote its derivative bound by $n_p$. If every other degree is at most $D\ge1$ and
$$
                                 k>D n_p ,
$$
then one can obtain a repeating template of the same order by changing at most $D n_p$ individual determinant entries. Only the prescribed labels may serve as centers. The bound $n_p$ is independent of $D$.

Indeed if the test differentiates $c$ center letters and $l$ ordinary slots then $c+l\le n_p$. At most $c+D l$ determinants can be affected. Thus Section 4.1 already has full span at the first stage. In Section 4.2 keep the unchanged center letters in place and expand only the affected letters and ordinary slots. This uses at most $c+D l\le D n_p$ changes. In particular along a sequence where the $(p+1)$st largest degree is $o(k)$, prescribing the $p$ largest labels as centers gives $o(k)$ changes. A fixed bound on all other degrees gives $O(1)$ changes. $\square$

For the optimization problems on omission products, this last version keeps track of the labeled centers even when their degrees grow. The new product may have different exact threshold counts. A bounded number of changes can still affect which side of a prescribed equality a count lies on.
