# Singletons in balanced products of determinants

Research draft of 29 December 2026, developed with OpenAI Codex. Work in characteristic zero, using $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Statement

Take $b=a+1$ and a partition $\lambda\vdash ab$ at which the ordinary comparison fails,
$$
                    [s_\lambda]h_a[h_b]>[s_\lambda]h_b[h_a].
$$
Use $a$ coordinates in each of $a$ slots, and let $F$ be a nonzero letter highest vector of this type in the kernel of
$$
          M=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj},\qquad
                    E_{ij}=z_i\cdot\partial_{z_j}.
$$
Here $u$ is the new slot and the input is symmetric of degree $b$ per slot. Such a vector exists by equivariance and matrix Cauchy.

Fix $r\ge2$. For an ordered $r$-set $I$ of slot labels write $[I]$ for the determinant differential on the first $a-r$ coordinates at the slots outside $I$ in increasing order, with sign given by the list $I$ followed by those slots. Use commuting products without projection. The degree of a label in a product is its number of occurrences in the bracket lists, and the support is the set of labels of positive degree. A singleton has degree one. Call a nonempty product with $k$ brackets on exactly $k$ labels balanced.

**Theorem 1.** There are constants $A,H,L$ depending only on $r$ such that for $a\ge A$ the following hold.

1. A product of $H$ mutually disjoint balanced products each having a singleton kills $F$.
2. There exists a bracket polynomial $B$ of at most $L$ factors acting nontrivially on $F$ such that any further monomial on fresh labels acting nontrivially on $BF$ has the following property. Every nonempty subcollection of $k$ factors uses at least $k$ labels, and if it uses exactly $k$ labels, **each of them occurs at least twice within that subcollection**. Also on the fresh labels the map $f\mapsto BfF$ factors through retaining the squarefree part of one row in the formal $r$-row bracket polynomial.

Constants are nonexplicit. A bracket polynomial here is homogeneous in the degrees at the individual labels. Disjointness means disjoint supports and fresh labels are those outside the stated fixed support.

The [squarefree-row proof](../squarefree-descent/Proof.md#1-statement) deals with polynomials whose indicated row coefficients are zero. A singleton in a balanced product can still have a nonzero row coefficient. We will use its forced choice in that row to restrict a second row. The proof permits any degrees on the other labels. No row length is assumed. The number of factors after the initial $B$ in part 2 is unrestricted.

## 2. A repeating product and a maximal choice

For ordinary $r$-row columns write $R f$ for reduction modulo the squares of the coordinates in the first row, called $y$. In a product of $k$ brackets each term uses $k$ letters of that row. In particular $R f=0$ on fewer than $k$ labels, and on $k$ labels the only surviving possibility is to use $y$ once at every label. These identities apply to the signed differential operators by exterior duality.

Suppose along a sequence of ordinary failures with $a\to\infty$ there is a fixed balanced monomial $Q$ with a singleton such that arbitrarily many disjoint copies can act nontrivially on $F$. More precisely, for each fixed number of copies this happens infinitely often. A fixed polynomial will be called persistent if it retains this property on adjoining disjoint fresh copies of $Q$. We may drop factors by commutation. Tuples below have nonempty factors of positive bracket count. All relabelings are allowed by symmetry up to the bracket orientation signs.

Among products of disjoint polynomials $P_i$ with $R P_i=0$ and support size at most their bracket count, maximize the number $p$ of factors subject to persistence. The empty product is allowed. This maximum is finite by [the squarefree-row theorem](../squarefree-descent/Proof.md#1-statement). Write $P=P_1\cdots P_p$. Call the sum over these factors of bracket count minus support size the surplus $e$. If a maximizing tuple can have positive surplus, use such a tuple. No upper bound on the sizes of these fixed factors is needed.

A fixed nonpersistent product vanishes eventually with sufficiently many fresh copies of $Q$, and with any further commuting multipliers. This follows directly from the negation of persistence. The same number of copies suffices for finitely many such products and all their relabelings. We will use the following consequence throughout. In the presence of the maximum $p$ disjoint factors as above, any additional polynomial on fresh labels with $R f=0$ and support size at most its bracket count is excluded, allowing a sufficient reserve of further copies. This applies even to any proposed replacement tuple of size $p$, since persistence of its product with the additional factor would contradict maximality.

## 3. Private groups of labels

For the differentiated equation $MF=0$ we use the [output rule](../bounded-pieri/Proof.md#7-three-disjoint-sets). Add a row $x$ above the $r$ old rows of the bracket columns. A bracket of size $r+1$ means a determinant differential on the output omitting those labels. At receiver $w$, set its column to the first coordinate vector for $x$. Keep exponents at most one in $x$ on the other labels, calling the positions of exponent one marks. At each fixed mark set use the old bracket coefficient on the slots other than $w$, followed by one transfer into $w$ from every unmarked old slot. The sum over receivers is zero with the orientation signs. At a fixed receiver the overall sign is common for a fixed multidegree.

For each $P_i$ include some additional disjoint copies of $Q$ in a private group. If the resulting bracket count is $m$, pad its support by old degree-zero positions to size $m$. Use $m$ output brackets on the group, increasing the desired degree at every position by one. A receiver outside forces every label in the group to be marked. We can prescribe the resulting coefficient to be $P_i$ times the chosen copies of $Q$. Indeed take the number of copies sufficiently large, keeping all old degrees bounded. For even $m$ use surjectivity of the [bounded coefficient map](../bounded-pieri/Proof.md#1-results). For odd $m$ use exactness there. The outgoing coefficient is zero since the whole product is killed by $R$, also when a degree-zero position is present.

When the receiver is in such a group, every internal coefficient has $m$ old brackets on at most $m-1$ labels. It is thus itself an allowed replacement for $P_i$ in the exclusion of Section 2. The other groups are unchanged. Use further separate groups each giving an even sufficiently large number of brackets in copies of $Q$, with every label forced as before. They supply the reserve. Only one group can be hit, and the unhit reserve may be made as large as needed. All these groups are disjoint from the next construction.

## 4. Three donors and an extra singleton

On a separate set of $k$ labels take a product $G$ of disjoint copies of $Q$ with $k$ even and sufficiently large, and at least four singleton labels. Its average degree is $r$. If any of its brackets contains two singletons, then $R G=0$, since both would have to supply $y$ in the same bracket. This contradicts persistence in the presence of $P$. Thus the singletons occur in different brackets.

Take any three singletons $i,j,l$ and choose a fourth $c$. Write their four factors, orienting as needed, as
$$
                 [i A_i]\,[j A_j]\,[c A_c]\,[l A_l].
$$
Each $A$ lists $r-1$ other labels. Use the four output factors
$$
                     [u i A_i]\,[u j A_j]\,[u c A_c]\,[c l A_l].        \tag{1}
$$
Use $k-4$ further output factors on the $k-4$ labels outside these four singletons in $G$. Prescribe their all-marked coefficient to be precisely the remaining product of $G$. This is possible by the bounded coefficient theorem since $k-4$ is large and even, and degree-zero positions are allowed. We use the indicated linear combination, with the internal exponents fixed. Together with (1) each label of $G$ other than $i,j,l$ has output degree one more than its old degree. The three donors $i,j,l$ have output degree one, and $u$ has degree three.

We check the coefficient of each mark set on these $k+1$ labels, before any transfers.

* If the receiver is elsewhere, $k$ marks are needed here. At least two of $i,j,l$ are marked, since just one label can go unmarked. The old support thus has at most $k-1$ labels. This coefficient is excluded by Sections 2–3, including for a hit on a private group.
* At a receiver among the $k+1$ labels, any mark on a surviving member of $i,j,l$ again reduces the old support below $k$. In particular a receiver among $i,j,l$ is impossible since it requires $k-1$ marks with at least two other labels unmarked. Receiver $c$ has output degree two and needs $k-2$ marks, impossible with the three donors unmarked.
* Consider any remaining receiver other than $u$. The old support has at most $k$ labels. Test $R$ in the old rank. The five labels $u,i,j,c,l$ would have to supply $y$ in just the four displayed factors, which is impossible. In detail, each of $i,j,l$ must supply $y$ in its only bracket, since none is marked in $x$. In particular $l$ supplies $y$ in the last factor of (1), so $c$ can supply $y$ only in the third factor. Thus all three factors containing $u$ already use their $y$ row elsewhere. It is impossible for $u$ to supply its required $y$, whether or not it is marked in $x$. This argument applies to each old product after the choices, even if the receiver occurs in one of the $A$ lists. Thus the coefficient is excluded by Section 2.
* At receiver $u$ exactly $k-3$ marks are needed. They must be all positions of $G$ other than the three donors. The $k-4$ auxiliary output factors must use all of their own labels. The last factor in (1) therefore chooses $c$. We get exactly $G$ up to sign.

The extra singleton $c$ is useful for parity. Simply sending all three donor factors through $u$ would leave an odd number of factors when $k$ is even.

## 5. The transfers on the singleton positions

Denote the full old derivative at $u$ by $g$, so $g$ is $P G$ times the added copies of $Q$ applied to $F$. Write $K$ for the full bracket count, $D=b-K$, $I$ for **all** singletons of $G$, and $Z$ for all old labels outside the support of the full product. We have
$$
              |Z|=D-1+e,\qquad |I|\ge4 .
$$
Slot degrees are $D$ on $Z$ and $D+1$ on $I$. The reserve in Section 3 can be fixed before passing far out in the sequence, since the active products and possible hit coefficients are fixed up to relabeling. Persistence ensures $g\ne0$ infinitely often. Write $T_J=\prod_{j\in J} E_{uj}$. Varying the zero-degree positions in the private groups and the three prescribed donors in (1) gives
$$
               T_J T_A g=0\qquad
                   (J\subset Z,\ |J|=D-1,\ A\subset I,\ |A|=3).       \tag{2}
$$
The underlying derivative $g$ does not depend on these choices, apart from harmless nonzero factors.

For distinct $i,j\in I$ use $J$ and two members of $I$ avoiding $i,j$ as common first donors. These $D+1$ transfers are strict, since the donor degree exceeds the current receiver degree. At the last step $i$ or $j$ gives zero at equal degrees. The reverse transfers then vanish as well by the factorial norm identity
$$
      \|E_{uv}f\|^2-\|E_{vu}f\|^2=(\deg_v f-\deg_u f)\|f\|^2.
$$
The commutator of one reverse with the other forward transfer gives $E_{ij}$, so cancelling the strict steps yields
$$
                           E_{ij}g=0\quad(i\ne j\in I).                 \tag{3}
$$
Thus $g$ transforms by $\det^{D+1}$ on $I$.

In $R G$, swapping two singleton labels acts trivially since only their single $y$ letters survive. Thus the difference from the original is excluded by maximality. Permutations on $I$ consequently act on $g$ by $\operatorname{sgn}^K$, the orientation twist on the signed complementary minors. For $g\ne0$, (3) requires $K\equiv D+1\bmod 2$, so $b$ must be odd.

## 6. When there is an extra zero position

Suppose $e\ge1$. For each $J$ in (2), $v=T_Jg$ still has the determinant character on $I$. All cubic products of transfers from $I$ to $u$ kill $v$. Indeed the products from three distinct donors do by (2), and conjugating on $I$ gives the same assertion for three independent linear combinations of the transfers. These are dense among triples. It follows that every type on $\{u\}\cup I$ in $v$ has first part at most $D+1$. Exponentiating any sum of transfers into $u$ raises the degree $D-1$ there by at most two. Following by block lower triangular transformations with $u$ first cannot increase this degree further, and the resulting products are dense in the group. Thus $E_{iu}v=0$ for $i\in I$, since the degree at $i$ is already $D+1$.

Commuting through $T_J$ gives
$$
                       \sum_{z\in J} T_{J\setminus\{z\}}E_{iz}g=0 .
$$
Choose $W\subset Z$ of size $D$. For each $w\in W$ use $J=W\setminus\{w\}$ and multiply by $E_{uw}$. This gives all sums omitting one of the $D$ quantities
$$
                    T_{W\setminus\{z\}} E_{iz}g,\qquad z\in W .
$$
The quantities are therefore zero for $D\ge2$. Cancelling the strict steps yields
$$
                         E_{iz}g=0\qquad (i\in I,\ z\in Z).             \tag{4}
$$

Equations (3)–(4) imply that on $I\cup Z$ all types have first part $D+1$. Take highest vectors on $Z$ in the common kernel, which is stable under that group. They are highest with $I$ first. In particular all types on $Z$ have width at most $D+1$. Complement at that width. The resulting weight is multilinear, and permutations act trivially since $D+1+K=b+1$ is even. Schur–Weyl duality forces a single row in the complement. Thus all but at most one part on $Z$ are $D+1$.

Every cofactor uses all slots in $Z$, so after twisting back some type in $F$ on $Z$ has all but at most one part equal to $b+1$. The full slot type is $\lambda$ by matrix Cauchy, and interlacing implies that all but boundedly many parts of $\lambda$ equal $b+1$, as $a-|Z|$ is fixed. This is impossible along a sequence of ordinary failures by the [bounded-exception comparison](../reverse-growth/Theorem.md#1-statement).

## 7. When all the fixed factors are balanced

We may now take $e=0$ with **no** persistent maximizing tuple of positive surplus. For $i\in I$ write its unique factor as $[i A]$. Replacing $i$ by $t$ anywhere else on the existing support gives zero on $F$ with the chosen product for large enough reserve. Here and below the tuple, active product and private blocks are fixed before choosing this reserve.

* If $t$ is in $G$, the resulting product in place of $G$ has fewer labels than brackets. The same holds if $t$ is in an added copy of $Q$, combining that copy with $G$. In the latter case set aside just that one copy when counting the reserve. The conclusion follows from Section 2.
* If $t$ is in $P_j$, combine $P_j$ with the moved product from $G$. Their new support has size at most their total bracket count minus one. This gives a factor killed by $R$ in place of $P_j$ and would give positive surplus in a tuple of size $p$. Nonpersistence follows from the choice of tuple. This works for a linear combination $P_j$ as well, since its support is fixed.

Thus the cofactor relation in the first $n=a-r$ derivative coordinates gives
$$
             E^0_{ii}g+(-1)^K\sum_{t\in Z} E^0_{it}s_{it}g=0,          \tag{5}
$$
where $E^0$ uses only the first $n$ coordinates, and $s_{it}$ swaps the slots. Indeed $\sum_t\partial_{(z_t)_c}[t A]=0$ for each $c\le n$ by expansion with a repeated row. The other differential factors commute with it. At a position $t\in Z$ the moved product gives $(-1)^K s_{it}g$ by symmetry of $F$. Multiply by $(z_i)_c$ after differentiation and sum over $c$.

Here are the details removing the remaining $r$ coordinates from (5). We may choose the original $G$ with $|I|\ge r+2$. Decompose by degree in the last $r$ letter coordinates, called tail degree. Take the nonzero component of largest total tail degree over $I$. It still transforms by $\det^{D+1}$ on $I$. At a point where it is nonzero one can use a nonsingular column operation within $I$ to concentrate the tail rows on at most $r$ of these columns. The determinant character preserves nonvanishing. Hence a nonzero component $v$ resolved by tail degrees at every position, with that maximal total, has at least two positions $I_0$ in $I$ with zero tail degree. Write $Z_0$ for the zero-tail positions in $Z$. The projection to $v$ commutes with the group on $I_0$, because there it requires total tail degree zero.

For $i\in I_0$ project (5) to this component. A term with $t\notin Z_0$ would require greater total tail degree on $I$ before the swap, since the restricted transfer does not affect the tail degrees. For $t\in Z_0$ the same component contributes before the swap and all coordinates can be used. Thus
$$
                 (D+1)v+(-1)^K\sum_{t\in Z_0} E_{it}s_{it}v=0 .         \tag{6}
$$
The [determinant compression estimate](../double-matchings/Proof.md#8-keeping-track-of-the-two-unused-coordinates) gives
$$
                  |\langle E_{it}s_{it}v,v\rangle|\le\|v\|^2 .
$$
For clarity, set $l=|I_0|\ge2$. On these positions and $t$ the only types restricting to the determinant and the indicated weight are
$$
          (D+1+m,(D+1)^{l-1},D-m),\qquad 0\le m\le D .
$$
Each has a single such line. Remove $D-m$ determinants and realize the line by $\det(z_{I_0})^{m+1}(z_t)_1^m$ in $l$ coordinates. The removed determinants affect the compressed swap only by a sign. In the normalized squared determinant vector the reduced state at slot $i$ is scalar by unitary invariance. The normalized trace on its degree-$(m+1)$ monomials, with the indicated pure power at $t$, has magnitude
$$
                       \frac{m+l}{\binom{m+l}{l-1}}\le1 .
$$
Indeed the diagonal entries are $m+1$ on the pure first power, one on the $l-1$ monomials with $m$ first letters and one different letter, and zero otherwise. The bound follows at $m=0$ and by consecutive ratios. This argument is independent of the number of tail coordinates.

Pairing (6) with $v$ would give $D+1\le |Z_0|\le |Z|=D-1$, impossible. This rules out the repeated $Q$ in Section 2.

## 8. Passing to arbitrary sizes

To obtain part 1 of Theorem 1 apply [fixed-row equivariant Noetherianity](../bounded-pieri/Proof.md#6-a-finite-list-of-hall-violations) to the ideal in the ordinary polynomial ring on $r$ rows and countably many columns generated by all balanced bracket monomials having a singleton. A finite list of these generators suffices up to relabeling. Taking the given multidegree and averaging the multipliers over the compact special unitary group expresses each such monomial as a sum of bracket multiples of relabeled generators on its own labels. These identities hold also after cofactor substitution.

If part 1 failed, take $a\to\infty$ with nonvanishing products of arbitrarily many disjoint factors as there. Expand each by the finite list, take a nonzero term and drop the multipliers. Some fixed balanced generator with a singleton then repeats arbitrarily many times along a subsequence. This contradicts Sections 2–7.

Combine this finite list with the finite list for the squarefree kernel in [the squarefree-row proof, Section 7](../squarefree-descent/Proof.md#7-uniformity-over-all-polynomials). Choose a largest possible number of mutually disjoint members of this combined list whose product $B$ acts nontrivially, allowing the empty product. Part 1 and that earlier theorem bound both counts. On labels disjoint from $B$, either kind of additional relation is impossible by the generating expressions and maximality. A subcollection on fewer labels than factors is in the squarefree kernel. This gives part 2 and finishes the proof. $\square$

The result leaves open products using more labels than factors and balanced products without singletons. It does not establish the unrestricted comparison.
