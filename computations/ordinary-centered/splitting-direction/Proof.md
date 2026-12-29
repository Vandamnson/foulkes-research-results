# Recovering dual-number factors from symmetric tensors

Research draft of 29 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

## 1. The three constructions

Let $V=\mathbb C^d$, $d\ge1$, and let $E=Z\oplus V$ with $Z$ of dimension $g\ge1$, ordered basis $z_1,\ldots,z_g$, and coordinate forms $\xi_i$ vanishing on $V$. Use $z_L=\prod_{i\in L} z_i$. A datum $W$ is a homogeneous ideal $J$ of the polynomial ring $K[V]$ over a finitely generated extension $K/\mathbb C$, with no linear or constant relations. Use the spaces
$$
     W_e=J_e^\perp\subseteq\operatorname{Sym}^e V_K,\qquad
     B_e=\bigoplus_{L\subseteq[g]} z_L W_{e-|L|}\subseteq\operatorname{Sym}^e E_K
     \quad (e\ge1),\qquad W_0=K,\quad W_j=0\ (j<0) .
$$
The $W_e$ are closed under contraction into the preceding spaces. On symmetric products of vectors write $\partial_\ell$ for contraction by a covector as a derivation. The graded algebra with dual spaces $B_e$ in positive degrees is
$$
                   A^+=A\otimes_K K[\xi_1,\ldots,\xi_g]/(\xi_1^2,\ldots,\xi_g^2),
                 \qquad A=K[V]/J.                                      \tag{1}
$$
In particular $B_1=E_K$. The original algebra $A$ may already have dual-number factors. We want to recover the $g$ added ones even when all the factors look alike.

An order-$k$ bracket polynomial in dimension $d$ is a linear combination of products of $k$ maximal determinants, homogeneous separately at each column. Its degree-$e$ dependence on a column is read as a linear functional on $\operatorname{Sym}^e V$, by evaluating on powers. Nonzero on $W$ means nonzero for some independent choices of these arguments in the corresponding $W_e$. They need not be powers.

For an order-$l$ bracket polynomial on $E$, put the $i$th column equal to $v_i+\sum_{j=1}^g x_{ji}z_j$. An **old coefficient** is the coefficient at a squarefree monomial in the $x_{ji}$. It can be nonzero only for $l$ marks per row, a mark being an exponent one. It is an order-$l$ bracket polynomial on $V$ by expansion in the first $g$ rows. Choosing a mark set $L$ at a column of degree $e$ tests the functional at
$$
                          (e)_{|L|} z_L v_i^{e-|L|},
$$
with $(e)_j=e(e-1)\cdots(e-j+1)$ and zero if $j>e$. A column of residual degree zero can be omitted.

Fix a finite nonempty collection of data, possibly over different fields. Fix $D\ge2$ containing all generating degrees of their ideals. Work over algebraically closed extensions as needed. For each datum let $Y$ be the closure over $\mathbb C$ of the tuple
$$
                       (h B_e)_{1\le e\le D}
$$
in a product of Grassmannians, where $h$ is a matrix of independent indeterminates over its field. This convention means taking the equations over $\mathbb C$ satisfied by that point. The closure is irreducible and row-invariant. Choose $W$ by maximizing first $\sum_{e=1}^D\dim B_e$ and then $\dim Y$. Keep this choice for the rest of the proof.

**Proposition 1.** A datum with the same $Y$ has the same spaces $W_e$ in all degrees up to a simultaneous change of basis after embedding the parameter fields separately over $\mathbb C$ into a common extension. For each datum with a different $Y$ there is a bracket polynomial nonzero on $W$ and zero on that datum.

**Proposition 2.** Let $H\ge0$ and let $f$ be a bracket polynomial nonzero on $W$. There is a bracket polynomial $T$ on $E$ with at least one old coefficient nonzero on $W$. Every old coefficient is a sum of the following two kinds of terms.

1. A copy of $f$ on distinct labels times a bracket polynomial on the other labels.
2. A bracket polynomial vanishing on each datum of the collection even if up to $H$ arguments are replaced by arbitrary tensors of the same degrees.

The summands can be taken of the multidegree of the coefficient. In the first kind the copy is allowed to depend on the summand.

The third result, Proposition 3 in Section 5, gives a polynomial whose Taylor expansion to any prescribed finite order follows the different possible choices of the $g$ lines. It will be important to control perturbations of individual tensor arguments.

## 2. Splitting lines

A splitting line in the degree-one part of the algebra (1) is the line of the generator of a graded tensor factor of dual numbers, with a complementary graded algebra generated in degree one. In a splitting along a form $\ell$, a **splitting vector** $v$ satisfies $\ell(v)=1$ and the elements of $E^*$ annihilating $v$ generate the complementary algebra.

In a decomposition $C\otimes K[\ell]/(\ell^2)$ a square-zero linear form $a+t\ell$, $a\in C_1$, satisfies $ta=0$ by comparing the coefficient of $\ell$ in the square. Thus every other splitting line lies in $C_1$. In turn, in its own decomposition the original $\ell$ must be in its complementary factor. Quotienting by $\ell$ shows that the other line splits $C$. Repeating, we can write the algebra as a remaining algebra without splitting lines tensored with $q$ copies of the dual numbers. The splitting lines are exactly those $q$ coordinate lines, with $g\le q\le d+g$.

In particular the splitting lines are independent. A normalized splitting vector for one line is annihilated by all the others. In (1), a splitting line other than the added lines lies in $V^*$, and its splitting vector lies in $V$. For any such pair $(\ell,v)$, swapping $z_i$ with $v$, fixing $\ker\xi_i\cap\ker\ell$, preserves the $B_e$. Indeed the two factors separate simultaneously. In the complementary space of linear forms annihilating $v$, we have $\xi_i$ and the subspace of those forms also vanishing on $z_i$. Setting $\xi_i=0$ shows these latter forms generate the remaining algebra. Their relations already hold in the full algebra since they use no $\xi_i$ and the original tensor decomposition along $\xi_i$ is free over its complement. This gives the simultaneous decomposition with the specified vectors. Several swaps for distinct old and new factors commute, since each fixes the vectors and covectors of the others. Permuting the added factors is allowed as well.

For a fixed normalized $\ell$, splitting vectors form an affine space. In one splitting, changing the vector corresponds to a shear of each complementary generator by a multiple of $\ell$. Since $\ell^2=0$, this preserves the ideal exactly when the corresponding directional derivative of every complementary relation lies in the complementary ideal. These are linear conditions on the change. In particular the choices can be made over the field of definition of the tuple and normalized line. One can average a choice over a finite Galois extension to see this.

Each splitting line is reduced and isolated in the equations for a square-zero form. At $\xi_i$ in the chart $\ell(z_i)=1$, the equations
$$
                     \partial_\ell^2 S=0\qquad(S\in B_2)
$$
for $S=z_i w$, $w\in\ker \xi_i$, give all linear coordinates of the chart. The other cases follow by a swap. There may be additional square-zero forms which are not splitting directions.

## 3. Separating the data

**Proof of Proposition 1.** The tuple through $D$ determines the full enlarged ideal by generation. For two data with the same $Y$, identify generic translates over a common field extension. This is possible by embedding the two parameter fields with generic matrix entries over the common function field of $Y$ into one extension. By Section 2 quotienting the resulting algebra by any $g$ splitting lines gives the same graded algebra up to isomorphism. It recovers $A$, hence all $W_e$ up to the induced change on the degree-one space.

Suppose the generic selected tuple is contained term by term in a tuple from the closure of another datum. Maximality of the sum of dimensions gives equality of every subspace. The other closure therefore contains $Y$. Maximality of $\dim Y$ and irreducibility give equality of closures. By invariance this test for containment also works before the generic row change.

Take lists of tensors spanning the selected $W_e$ through degree $D$. For a different $Y$ the lists cannot belong to the closed set where each list is contained in the corresponding space of a tuple in the **ordinary** orbit closure of that other datum. Closedness follows by projectivity of the Grassmannians. Such an inclusion would imply the corresponding inclusion of the enlarged tuples by adjoining the same $g$ variables. Indeed the direct sums defining $B_e$ use fixed summands indexed by $L$ and give morphisms of the Grassmannians.

Separate by a polynomial over $\mathbb C$ vanishing on the indicated closed set and nonzero on the selected lists. For any polynomial $R$ on tensor inputs $S$, the expression
$$
                   (\det D_*)^N R(D_*^{-1}S)                            \tag{2}
$$
with a free square frame $D_*$ of vector columns is polynomial for $N$ sufficiently large. Apply the inverse to every tensor letter. Taking $N$ strictly larger than the number of letters in any monomial clears denominators and gives zero on singular frames. The result transforms by the character $\det^N$.

Apply (2) in $V$. The original separation persists since the other set is row-invariant and $W_1=V_K$. Keep a multihomogeneous component nonzero on the selected lists and polarize repeated arguments, including frame vectors, into separate copies. These operations preserve vanishing on every relevant list of subspaces by linearity of the subspaces. Restrict each tensor input to a vector power on its own label. Powers span the ambient symmetric power, so the resulting polynomial represents exactly the polarized functional. It is a bracket polynomial by the invariant theorem for vectors. This proves Proposition 1. $\square$

## 4. Coefficients containing a prescribed factor

**Proof of Proposition 2.** A nonzero constant $f$ only requires $T=1$. Otherwise use lists of tensor variables called probes, enough in each degree through $D$ to span every $B_e$ in the collection. Use separate auxiliary tensors $X_i$ of degrees $e_i+g$ for the positive-degree labels of $f$, of degrees $e_i$.

For each datum take the simultaneous closure over $\mathbb C$ of the enlarged tuple and its **ordered** lines $[\xi_1],\ldots,[\xi_g]$ under generic changes of basis. Take the union over the collection. Consider the incidence with a projective line list $([\ell_j])_{j=1}^g$ given by these conditions.

* There is a tuple paired with that line list in the union, containing the probes in its respective subspaces.
* For every probe or auxiliary tensor $S$ we have $\partial_{\ell_j}^2 S=0$ for each $j$.

This incidence is closed by projectivity. At probes spanning the selected $B_e$ the only possible line lists consist of distinct splitting lines. To see this, first work at a generic row change. Section 3 forces equality of the tuple and of the tuple closures.

In each such simultaneous closure the generic line list has the asserted property. The property is constructible since a change of coordinates exhibiting the graded tensor decomposition is tested through the generating degree $D$ by polynomial conditions. More explicitly in such coordinates the relation spaces through $D$ must be the sums of multiples of the indicated squares and extensions of their intersections with the polynomial ring on the remaining coordinates. The condition therefore holds on a dense open of the simultaneous closure. The generic tuple has finitely many splitting lines by Section 2. Thus the simultaneous closure is generically finite over the tuple closure, and its exceptional closed subset has smaller dimension than the tuple closure. It cannot meet the generic fiber. Now undo the row change.

Add to the incidence the condition that $f$ evaluates to zero on the list
$$
                     \left(\partial_{\ell_1}\cdots
                         \partial_{\ell_g}X_i\right)_i                  \tag{3}
$$
after **every** linear map $E\to V$ applied to the tensor letters. Call the resulting incidence bad. The added condition is closed by taking coefficients in a generic linear map. It makes sense even when the $\ell_j$ become dependent. At independent lines, (3) takes values in the symmetric powers of the common kernel of dimension $d$ by the square-zero equations. There it suffices to use one identification of this kernel with $V$ by the determinant character.

The projection of the bad incidence forgetting all lines is closed. At selected spanning probes, one can choose $X_i\in B_{e_i+g}$ avoiding this projection. Indeed for the coordinate list (3) maps the allowed spaces onto the $W_{e_i}$. For any other possible list the same holds up to an identification by Section 2. Use nonvanishing of $f$ on $W$ and intersect the finitely many nonempty open conditions on the product of the auxiliary spaces.

Take a separating polynomial and apply (2) in $E$. The result $P$ vanishes on the projected bad set and is nonzero at some selected inputs with an invertible frame. Fix the line list to be $[\xi_j]$, and restrict all probes and auxiliaries of degree $e$ to
$$
               \bigoplus_{L\subseteq[g]} z_L\operatorname{Sym}^{e-|L|}V ,
$$
omitting negative degrees. Use its affine coordinate ring, leaving the frame unrestricted. Let $\mathfrak a$ be the ideal of functions vanishing on the incidence with those fixed lines, before imposing badness. Put $F_0=f((\partial_{\xi_1}\cdots\partial_{\xi_g}X_i)_i)$. By the Nullstellensatz and a further power, for some $s\ge1$ we have in this restricted ring
$$
                       P^s\in (F_0)+\mathfrak a^{H+1}.                  \tag{4}
$$
Both ideals are graded in each individual tensor variable and frame vector by independent scaling. Take a component of the unrestricted $P^s$ still nonzero at selected inputs. Its restriction satisfies (4) in the corresponding degree.

Polarize separately before taking vector powers. For instance an entry of polynomial degree $l$ is replaced by a linear combination of $l$ distinct entries and we take the coefficient of the product of all $l$ scalar parameters. When applied to each product on the right in (4), this assigns disjoint copies to different factors. Restrict to powers on fresh labels to obtain $T$. Taking an old coefficient evaluates each polarized argument within the restricted space. In the first ideal $F_0$ survives only on copies marked in every row, where it gives a nonzero constant times an actual copy of $f$. Its other factor uses separate labels.

On the second ideal one of the $H+1$ factors has none of the exceptional labels. In that factor the probe copies for each original entry lie in the linear space $B_e$ of the datum in question, since they are evaluated at $z_L$ times ordinary tensors. Any linear combination in this entry is allowed by the incidence with fixed lines. This includes every simultaneous change of basis in $V$. The polarized factor therefore vanishes. In this argument auxiliary tensors need only be squarefree in the specified directions, and the frame is free.

The old coefficient itself is invariant under $\mathrm{SL}(V)$. Average the two contributions over the compact special unitary group of $V$. In the former, copies of $f$ are invariant so the remaining multipliers become bracket polynomials. In the latter the vanishing persists since it holds in all bases, and this contribution also becomes a bracket polynomial. All the multidegrees are kept. Finally $B_e$ is spanned by the indicated choices $z_L W_{e-|L|}$ and $B_1$ allows every frame vector. Expanding a nonzero selected evaluation shows that at least one old coefficient is nonzero on $W$. This proves Proposition 2. $\square$

## 5. Recovering the ordered lines to finite order

Let $\mathcal Z$ be the irreducible closure over $\mathbb C$ of generic probe lists in a generic tuple of $Y$, with enough entries to span each subspace. Write $S_*$ for the generic list. Its tuple is recovered by taking spans. Choose a common normalization $\ell(w_*)=1$ for all splitting lines there, with a vector $w_*$ over $\mathbb C$ outside the finitely many hyperplanes. Choose a splitting vector $v_\ell$ for each such $\ell$, compatibly with field automorphisms fixing $S_*$, possible by Section 2.

**Proposition 3.** Fix $n,k,L_1,\ldots,L_g\ge0$. There is a tensor-valued polynomial $P(S)$ over $\mathbb C$ with the following expansion, for arbitrary perturbations of $S_*$ through order $n$.
$$
          P(S)=h(S)\!\!\sum_{(\ell_1,\ldots,\ell_g)}
               \bigotimes_{j=1}^g
                    \left(\widetilde\ell_j^{\otimes L_j}\otimes
                          \widetilde v_{\ell_j}^{\otimes k}\right).       \tag{5}
$$
Here $h$ is scalar and nonzero at $S_*$, and the sum is over ordered choices of distinct splitting lines at $S_*$. Tildes are power series through the given order extending the chosen covectors and vectors, with $\widetilde\ell(\widetilde v_\ell)=1$. If a line in the sum admits a lift in the normalization chart with
$$
                  \partial_{\widetilde\ell}^2 S_i=0
                        \quad\text{for every probe }i,
$$
the covector used in (5) is exactly that lift. Such a lift is unique when it exists. No splitting of the perturbed algebra is required.

**Proof.** Localize the polynomial ring of the ambient probe space at the prime ideal of $\mathcal Z$, obtaining a local ring with maximal ideal $\mathfrak p$ and residue field $K_0=\mathbb C(\mathcal Z)$. In its completion use a coefficient field isomorphic to $K_0$. Indeed lift a transcendence basis of the residue field, invert all nonzero polynomials in these lifts, and lift a primitive element for the remaining finite separable extension by Hensel's lemma. Extend the coefficient field to a finite Galois extension containing all splitting lines and the compatible vectors. Work in the resulting complete local ring.

Choose $d+g-1$ fixed linear combinations over $\mathbb C$ of the scalar equations $\partial_\ell^2 S_i=0$ whose Jacobian in the $d+g-1$ chart coordinates is invertible at every splitting line of $S_*$. This is possible by the degree-two calculation in Section 2, spanning by the lists and the finitely many nonempty open conditions on combinations. For each line solve **only these equations** with the specified residue by Hensel's lemma. Take the splitting vectors in the extended coefficient field and renormalize to have pairing one with the lifted covectors. The splitting vectors need only have the prescribed pairings at order zero with the other covectors. This construction commutes with the Galois action, so the tensor sum in (5) belongs to the original completion, component by component.

Modulo $\mathfrak p^{n+1}$ we can represent the sum in the original local ring. Clear all denominators by one scalar polynomial $h$ nonzero at the generic point. This gives $P$. Substituting any generic list and any perturbation in a truncated multivariate series ring over a common extension sends $\mathfrak p$ into the nilpotent ideal of positive-order terms. The substitution extends to the completion and, after extending the residue field, to the Galois extension by separability. The chosen equations retain an invertible Jacobian. Thus any normalized solution of all the equations with the given residue agrees with the covector used in the corresponding summands. This proves the assertion. $\square$

A useful case is a generic frame applied to the selected list. If the probes remain squarefree in each of the original fixed directions during a perturbation, and the frame itself varies invertibly, the normalized transforms of those directions remain solutions to every order. Formula (5) follows those varying transforms exactly. The other splitting lines may move away from the common square-zero locus. The proof uses only their values at order zero and the existence of series expansions beyond that order.
