# Growth of a single degree in ternary omission products

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending, including for the earlier inputs.

## 1. Result and scope

Let $b=a+1$. Consider an ordinary failure at a partition $\lambda$ of $ab$,
$$
                  [s_\lambda]h_a[h_b]>[s_\lambda]h_b[h_a].
$$
Take a nonzero letter highest vector $F$ of type $\lambda$, symmetric of degree $b$ in each of $a$ vector arguments of dimension $a$, in the kernel of
$$
      M=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj},
                    \qquad E_{ij}=z_i\cdot\partial_{z_j}.
$$
Here $u$ is a new argument. Such a vector exists by matrix Cauchy and equivariance.

Use the signed determinant differential $[ijk]$ on the first $a-3$ letter coordinates, on all columns except $i,j,k$ in increasing order. The sign lists $i,j,k$ first. These are commuting operators satisfying the ternary bracket identities by exterior duality. There is no projection after applying them.

A product is called nonzero on $F$ when it acts nontrivially. Let $k$ be the number of brackets, $d_i$ the number of omitted triples containing $i$, and set
$$
 \begin{aligned}
   s&=\#\{i:d_i>0\}-k, &\tau&=\#\{i:d_i\ge2\}-k,\\
   H&=\#\{i:d_i\ge3\}, &v&=\sum_i (d_i-2)_+ ,\\
   P&=v+\min(0,\tau+2).
 \end{aligned}                                                       \tag{1}
$$
We have $v+\tau=k-s$ and $P=\min(v,k+2-s)$.

**Theorem 1.** For every fixed $L$ there exist $A_L,K_L$ with the following property. Suppose $a\ge A_L$, $k\ge K_L$ and some product of order $k$ is nonzero on $F$. Then some product of the **same** order nonzero on $F$ has a label of degree greater than $L$.

In fact choose among the nonzero products of order $k$ by the following rule.

1. If any has $\tau\ge-4$, restrict to these and maximize $(P,H,\tau)$ lexicographically.
2. Otherwise minimize $s$, then maximize $\tau$, then $H$.

Every maximizer by this rule has maximum degree greater than $L$. The constants need not be effective. Both parities of $k$ are allowed.

Thus, on a putative sequence of failures admitting nonzero products of every fixed order eventually, one cannot bound the number of times a label may occur across the fixed tests. The conclusion is existential at each order. It allows other nonzero products with all degrees small.

We prove this by contradiction along a sequence with $a,k\to\infty$ and a selected product of maximum degree at most $L$. We may take $L\ge3$. The [exclusion of repeated balanced products](../ternary-balance/Proof.md#1-the-restriction-on-an-ordinary-failure) and the [bounded-degree decomposition](../ternary-tetrahedron/Proof.md#6-a-gap-in-the-absence-of-tetrahedra) give
$$
                   s\ge c_L k-O_L(1),\qquad k-H\ge s/2 .               \tag{2}
$$
Indeed $3k\ge3H+(k+s-H)$. Only the selected product needs the bound $L$. The competing terms will be tested against all nonzero products at that order.

## 2. A simultaneous coefficient lemma

For $r$ rows let $V_r(d)$ be the space spanned by products of maximal minors of column degrees $d$. Write $U=\mathbb C^3$, $D=\mathbb Cz\oplus U$, and $w_i=x_i z+v_i$ with $v_i\in U$. The coefficient of a pattern is the coefficient of the specified powers of the $x_i$ in a four-row bracket polynomial. Here the symbol $z$ denotes a basis vector, separate from the slot arguments in Section 1.

Prescribe the following data of a target of degree $3k$ in the old columns.

* A main list of marked labels has degrees $1\le d_i\le L$. Choose $p=1$ or $2$. The number of degree-$p$ labels on this list tends to infinity.
* An ordinary list of unmarked labels has degree one at each label.
* A fixed auxiliary list has positions of old degree one marked, and positions of old degree two unmarked. Either kind may be absent. Write $a_0$ for the number of marked auxiliaries.
* The total number of marks is $k-3$. There is also a new label $u$ of old degree zero.

The output degrees are $d_i+1$ at marked labels, $d_i$ at unmarked labels, and three at $u$. The target pattern prescribes exponent one at the marks, zero on all other old labels, and three at $u$. All patterns below have exponent sum $k$. A main miss means exponent zero in place of one. A main receiver of degree $d$ uses exponent $d+1$. A positive ordinary position has exponent one. Unless specified, main and ordinary exponents agree with the target. The auxiliary exponents are arbitrary within their output degrees.

**Lemma 2.** For sufficiently many degree-$p$ main labels, any element of $V_3(d)$ can be prescribed as target coefficient of an output in $V_4$. The following coefficients can simultaneously be required to vanish.

| Exponent at $u$ | Changes on main list | Positive ordinary positions | Additional conditions |
| --- | --- | ---: | --- |
| 3 | Only misses away from degree $p$ | 0 | Exclude the target itself |
| $\epsilon=0,1$ | One receiver of degree $d\ge2$ and $m<d$ misses elsewhere | 0 | No misses at $p$, with the one exception below |
| 1 | None | 0 or 1 | None |

In the second row with $p=2$, $\epsilon=1$ and $d\ge3$, one of the $m$ misses may be at degree two.

For $p=2$ with every main degree at least two and no auxiliaries, one may also impose the last row with **two** positive ordinary positions under either of the following sufficient conditions along the sequence.

* $\sum_{\rm main}(d_i-2)\to\infty$.
* The number of brackets of the desired monomial with all three labels on the main list tends to infinity, counting multiplicity.

All thresholds are uniform in the other list lengths, keeping $L,p$ and the auxiliary counts fixed. Ordinary labels can be identified after construction. In particular an unmarked old quadratic can be split into two ordinary positions, then identified. The two positive directions cover the full exponent at such a receiver.

### 2.1. The finite lists

We give details of the extension from [one derivative](../receiver-jets/Proof.md#3-form-lists-and-restriction) to the coefficient conditions here. Start with fixed finite lists. Put $G=\mathrm{GL}(D)\times\{\pm1\}$ with sign character $\chi$ on the second factor. A main label of degree $d$ contributes the pair
$$
 X_d=\operatorname{Sym}^{d+1}D\otimes\det_D^{-1}\otimes\chi,
 \qquad
 Y_d=z\operatorname{Sym}^d U\otimes\det_D^{-1}\otimes\chi .
$$
An ordinary label contributes $D,U$. Take their sums $X,Y$. For the torus scaling $z$ the fixed space of $X$ is $Y$. Denote the centralizer of the torus by $H_0$. The coefficient argument space is
$$
 V=\left(\operatorname{Sym}^3D\otimes
              \bigotimes_{\text{auxiliary}}\operatorname{Sym}^2D\right)
                         \otimes\det_D^{-3-a_0}.
$$
Let $A\subset V$ be the subspace with the target exponents at $u$ and the auxiliaries.

Take polynomial functions on $X$, linear in $V$, transforming by $1$ or $\chi$. Data consist of the restriction to $Y$ with argument in $A$, together with all the operations listed for zero values. For a change on the main or ordinary list take the derivative into the specified weight space, with the remaining value evaluated on $Y$. A full main receiver gives weight $d$, a miss weight $-1$, an ordinary change weight $+1$. For each row use the corresponding exponent subspaces of $V$. In the first row with no derivative we require a wrong auxiliary pattern. With any main miss, the sum of the auxiliary exponents must already differ from the target sum. We allow arbitrary directions of the indicated types, and take mixed derivatives for simultaneous changes. Multilinearization will recover each individual pattern.

Every nonempty subcollection of the derivative weights in one operation has nonzero sum. For the second row this is exactly where $m<d$ enters. Thus multiplication by an invariant on $X$ acts on every component by restriction to $Y$, by the product rule and the torus weights.

By the [closed orbit argument](../bounded-pieri/Proof.md#3-the-common-lines-of-a-minimum),
$\mathcal B=\mathbb C[Y]^{H_0}$ is finite over $\mathcal A=\mathbb C[X]^G$ and its quotient map to $\operatorname{Spec}\mathcal A$ is injective on closed points. In particular the module of all $H_0$ data is finite over $\mathcal A$, by finite generation with the indicated coefficient and direction variables. Let $\mathcal Q$ be the image of the data map, $\mathcal P'$ the space of desired data with zeros in the other components. We use the finite $\mathcal A$-module $(\mathcal P'+\mathcal Q)/\mathcal Q$.

### 2.2. The choice of a normal complement

Take a norm minimum $s_0$ of a closed $H_0$ orbit in $Y$ at which the degree-$p$ list is nonzero. When using the two-positive condition, suppose also that the marked forms in $U$ jointly span $U$, meaning they do not all belong to symmetric powers of a proper subspace. Call such a minimum good.

By the closed orbit argument it is a $G$ minimum. Its common lines are the linear factors common to all nonzero marked entries in $D$, including $\mathbb Cz$. They are mutually orthogonal. Every marked entry has exactly one factor on each common line with all remaining letters orthogonal to these lines, and every ordinary entry is in their orthogonal complement. In fact the derivative of the norm under scaling any common line forces the lowest possible weights, zero, on all components. Permutations of these lines, corrected by the sign on the second factor of $G$, stabilize $s_0$. The compact stabilizer permutes the lines and the stabilizer $K$ is its complexification.

Use simultaneous weights for scaling the common lines, including the indicated determinant twists. We choose a $K$-stable normal complement $N$ to the orbit tangent containing the following spaces.

1. Every weight space of weight at least two on some common line.
2. In the main lists of degrees different from $p$, every part of weight $-1$ on at least one common line.
3. When using the two-positive condition, all directions in the ordinary list into the span of the common lines.

Their sum is stable under the compact stabilizer. It meets the orbit tangent trivially, as may be checked one simultaneous weight at a time. The first weights do not occur in the Lie algebra. In a grade of weight $-1$ on a common line the Lie maps send that line to its complement. On the degree-$p$ list this action is injective, by multiplication by the image of a generator after removing the common factor from a nonzero entry. This includes a map from one common line to another. The third space uses only grades $+1$ at one common line and zero on all others. In such a grade the Lie maps from the residual space to that line act injectively on the marked lists, by joint spanning for the original line and transport to the others. The zero multigrade is absent from this sum. This proves the assertion, and complete reducibility supplies $N$.

For a common line $B$ let $\pi_B$ be projection to weight zero on that line in $N$, and $\rho_B$ projection in $V$ to the prescription $A$ transported to $B$. In particular $\rho_B$ requires the full cubic at $u$ to be on $B$. For a desired function $f$ on $Y$ linear in $A$, take its restriction $f(s_0+n,\cdot)$ to the original weight-zero part of $N$. Transport this to each common line by the corrected permutation, including the chosen character, and write the transported functions as $f_B$. Use the following polynomial on the normal space with coefficient argument $v_0$,
$$
                         q(n,v_0)=\sum_B f_B(\pi_B n,\rho_B v_0).
$$
The construction is $K$-equivariant with the given character. Indeed after transporting the image line back, a compact stabilizer element preserves the original line and its complement, hence is in $H_0$. This also gives independence of the transport. On $N_0=N\cap Y$ and $A$ only the original line contributes and the prescribed value is obtained.

### 2.3. Checking the mixed derivatives

Use the normal polynomial at a formal base point $s_0+n$ with $n\in N_0$. For directions already in $N$ we may differentiate $q$ in the given directions.

* With $u$ full only the original line can contribute. A wrong auxiliary pattern is excluded there, as is any derivative involving a missed main label in a normal direction of weight $-1$.
* With a main receiver the original line is excluded by the exponent at $u$. When $\epsilon=1$, no different line can supply the full cubic either. When $\epsilon=0$, the receiver direction consists entirely of letters $z$ in a marked component. It has weight $-1$ at every other common line, so the projection there kills it.
* With one letter $z$ at $u$, no common line gives a full cubic. This includes two positive ordinary directions when they were placed in $N$.

There are two tangent corrections. To justify them, lift $q$ through arbitrarily high Taylor order on $s_0+N$ to a $G$ polynomial of the prescribed character linear in $V$. At each order the remaining homogeneous normal coefficient defines an equivariant section of the corresponding conormal symmetric power on the smooth closed affine orbit. The power of its ideal modulo the next power gives these sections, so exactness of reductive invariants supplies the lift while preserving the lower orders. This is the [successive lifting argument](../receiver-jets/Proof.md#4-a-polynomial-on-the-normal-space). We apply infinitesimal equivariance to these approximations. The orders lost under the finitely many differentiations are bounded.

For the possible single missed degree-two direction in the second row decompose that direction into an element of $N_{-1}$ and $T(s_0+n)$ with $T$ mapping $z$ into $U$ and killing $U$. Such decompositions exist over formal series by a spanning minor invertible at zero. For a tangent direction, differentiating the equivariance identity through the other directions replaces in turn one of those directions by its $T$-image, or the coefficient argument by its $T$-image, with an overall minus sign. This identity is pointwise in $T$ at the base point. The other missed directions are killed by $T$. If $T$ acts on the coefficient argument, the exponent at $u$ stays one or drops to zero, and the main receiver is still full. If it acts on the receiver, its new weight is $d-1\ge2$, still in $N$, and the exponent at $u$ stays one. In all cases the previous zero calculations apply.

For a single ordinary positive derivative without joint spanning, decompose the direction in the same way with $T:U\to\mathbb Cz$ killing $z$. There are no other derivatives. Acting on the coefficient argument leaves the exponent at $u$ one or raises it to two. Neither can give a full cubic on any common line. This proves the third row without the spanning condition.

### 2.4. Uniformity

We detail how the good minima give the thresholds used here. Equivariance and the surjective differential of $H_0\times(s_0+N_0)\to Y$ at the base point give arbitrarily high vanishing order of the data errors along $H_0s_0$. Write $\mathfrak m,\mathfrak n$ for the corresponding maximal ideals of $\mathcal A,\mathcal B$. Finiteness and the single closed preimage imply $\mathfrak n^c\subset\mathfrak m\mathcal B$ for some $c$. Use the invariant Rees algebra of the ideal of $H_0s_0$ with the coefficient and derivative argument variables of order zero. At fixed degree in these variables sufficiently high order forces arbitrarily many positive-order factors independent of them in each expression by homogeneous generators. Each such factor belongs to $\mathfrak n$ on forgetting order. Thus the errors are in arbitrarily high powers of $\mathfrak m$ times the ambient data module. Krull intersection after localization in the quotient by $\mathcal Q$ proves that the obstruction vanishes locally. Points without preimage have zero local data module. See also the [module argument for first derivatives](../receiver-jets/Proof.md#5-from-taylor-coefficients-to-a-uniform-bound).

The support is therefore contained in the images of the bad sets, which are closed on the smaller quotient by reductivity and then on the larger by finiteness. There is always the bad set with zero degree-$p$ list, and when the extra row of conditions is needed there is also the set without joint spanning. A power of the product of their vanishing ideals in $\mathcal A$ annihilates the obstruction. We can impose sufficiently high powers of the respective ideals in $\mathcal B$ on the desired data. Indeed by the single closed preimage and the Nullstellensatz a power of each smaller-quotient ideal lies in the extension of the corresponding larger-quotient ideal. Only the latter factors need to be pulled outside the data map. The remaining multipliers in $\mathcal B$ preserve the space of desired data.

High degree in the degree-$p$ list forces the first ideal power. Use multihomogeneous generators of $\mathcal B$ and of the desired coefficient module over $\mathcal B$. Arbitrarily large list degree requires arbitrarily many factors of positive degree in that list, all vanishing when the list is zero.

When joint spanning is required all main degrees are at least two. Give a main entry of degree $d$ the nonnegative grading $d-2$, and an ordinary one grading zero. An invariant in $\mathcal B$ of positive grading vanishes without joint spanning. In fact if it uses $l$ main entries counting multiplicities, it has determinant weight $l$ before twisting, hence total old degree $3l$ and fewer than $l$ ordinary letters. If all main forms lie in a plane the missing direction cannot occur $l$ times. Finite generation again gives the desired high ideal power when the grading tends to infinity.

For the second spanning criterion, work first in the full list ring. Split each marked tensor into separate vector occurrences. A bracket on three marked entries vanishes on every joint plane. View the multilinear form of the desired product as a contraction using symmetric tensors, one per label. Choose all-marked brackets on disjoint label sets, greedily retaining at least a fraction $1/(3L)$ of the given brackets. For each chosen bracket leave its other tensor indices open. Every component of the resulting tensor vanishes on the bad list, by alternating three vectors in a plane. Contracting the remaining indices expresses the desired polynomial in a high power of the full bad-set ideal. The invariant Rees algebra of this ideal gives high powers of the bad ideal in $\mathcal B$ by the same homogeneous generation argument as above. If both bad ideals are needed, the two separate high-power containments give their product after increasing the thresholds. Indeed the intersection of sufficiently high powers of two ideals on a finite module lies in any fixed product power, by Artin–Rees applied to the second fixed ideal power times the module and the filtration by the first ideal.

Finally it suffices to take lists of length $\dim Y_d$ per main type and $\dim U$ for ordinary entries. The relevant desired spaces are stable under list mixing, including the subspace lying in a given power of the full bad-set ideal. Restriction to shorter lists preserves the conditions. In a fixed list multidegree by type, the desired functions under consideration are spanned by translates of their short-list parts. Indeed an element orthogonal to that span in the factorial polynomial metric restricts to zero on the short lists, since restriction followed by ignoring the other entries is orthogonal projection and belongs to the short space. The same applies after unitary mixing, and every list can be brought to a short one. Short extensions can ignore extra entries, and the derivative conditions are preserved by linear mixing. This proves uniformity.

Project to degree one at each actual list entry, with character $\chi$ to the power of the main list length. The total inverse determinant twist is $k$. The invariant theorem for vectors on column powers now gives four-row bracket polynomials, and the same statement on the fixed part gives the old polynomials. Each coefficient operation is the indicated evaluation or mixed derivative by multilinearity, up to nonzero binomial factors. Divide out the factor on the desired coefficient. Identifications of split unmarked positions sum the corresponding patterns. This proves Lemma 2. $\square$

## 3. Selecting the old degree pattern

Write $G$ for a selected monomial, $g=GF$, $D_0=b-k$ and $Z$ for the old slots outside its support. Then
$$
                   |Z|=D_0-1-s,\qquad \deg_i g=D_0+d_i .
$$
There are $k-3$ initially marked positions. The target receiver $u$ therefore has $D_0+2$ donors, namely all unmarked old positions including $Z$.

We recall the [transfer coefficient rule](../bounded-pieri/Proof.md#7-three-disjoint-sets). Apply a four-row bracket polynomial as an output determinant differential to $MF=0$. At each receiver $w$ take the full exponent there, and at each other position take exponent zero or one. Apply the resulting old coefficient as a ternary bracket differential, and then transfer to $w$ once from each remaining position of exponent zero. The signs at fixed receiver and exponent pattern are common in a fixed output multidegree. Old slots are identified by relabeling, since $F$ is symmetric. A nonzero old coefficient on $F$ requires some nonzero old monomial of its multidegree. Thus the extremal inequalities apply before any transfers.

We first show that the designated construction leaves only the target. When comparing profiles we use primes for the competing old degrees. At $w\ne u$ let $\epsilon$ be the exponent at $u$. In these cases the new old label $u$ has degree $3-\epsilon$.

### 3.1. The branch with no $\tau\ge-4$

All repeated labels, meaning degree at least two, are marked. Complete the marks with $-\tau-3$ arbitrary singletons. Thus all positive unmarked degrees are one. After a subsequence either the number of marked singletons tends to infinity, or it is fixed. In the first case put all marks on the main list with $p=1$. In the second put the marked singletons in the auxiliary list and take $p=2$. The number of main twos then tends to infinity by (2).

At $u$ any change of pattern marks an unmarked singleton, losing support. An external receiver requires at least two such singleton marks, while adding just one label. Either kind of singleton receiver requires at least one other unmarked singleton to be marked, with no net support gain from replacing the receiver. All these terms contradict minimal support.

Suppose a marked repeated label of old degree $d$ receives. No unmarked singleton may be marked, again by minimal support. The label $u$ replaces the lost repeated position. Missing any marked singleton now increases $\tau$, which is excluded by the second choice. Thus there are exactly $m=d-3+\epsilon$ misses on the other repeated labels. When $p=2$, write $m_2$ for their number at degree two. Then
$$
             H'-H=m_2+{\bf1}_{\epsilon=0}-{\bf1}_{d\ge3}\le0 .          \tag{3}
$$
So $m_2\le\epsilon$, with a miss at degree two requiring $d\ge3$. For $p=1$ there are no misses at the protected degree. The second row of Lemma 2 kills every remaining competitor.

### 3.2. The branch with $\tau\ge-4$

Maximize $(P,H,\tau)$ as specified in Section 1. Mark every position of degree at least three, and use the following choices. Write $q$ for the number of unmarked twos.

| $\tau$ | Marked singletons $a_0$ | Unmarked twos $q$ |
| --- | ---: | ---: |
| $-4$ | 1 | 0 |
| $-3$ | 1 | 1 |
| $-2$ | 0 | 1 |
| $\ge-1$ | 0 | $\tau+3$ |

In particular $\tau=q-3-a_0$. The count of marked twos is $k-H-3-a_0$, tending to infinity by (2). For $a_0=1$ there are enough singletons since their number is $s-\tau$. Use $p=2$ throughout, with all marked repeated labels on the main list.

After a subsequence either $q$ is fixed or $q\to\infty$. When fixed, take the marked singleton if present and all $q$ unmarked twos in the auxiliary list. Ordinary positions are then precisely the unmarked singletons. When $q\to\infty$ split every unmarked two into two ordinary labels, keeping no auxiliaries. We verify the additional spanning criterion for this last case in Section 3.3.

For a competing term let $m$ be the number of main misses and $\gamma$ the number of marked singleton misses. Let $x,y$ count new marks on initially unmarked twos and singletons respectively. **Omit the receiver** in all four counts. Count a split position after identification, since it has exponent at most one unless it is the receiver.

#### Target or main receiver

At $w=u$ or a main receiver of prescribed degree $d$,
$$
 \begin{aligned}
        s'&=s-y,\qquad \tau'=\tau+\gamma-x\ge-4,\\
        m&=x+y-\gamma &&(w=u),\\
        m&=d-3+\epsilon+x+y-\gamma &&(w\text{ main}).
 \end{aligned}                                                       \tag{4}
$$
The first line counts the labels that disappear or change from one to two or back. For a main receiver the replacement by $u$ preserves the repeated count. The last two lines count exponents of total $k$.

When $\tau\le-2$, both $\tau,\tau'$ are at most $-2$ by the table. Thus $P'-P=y$. When $\tau\ge-1$ we have $\gamma=0$, $v'-v=x+y$ and $\tau'\ge-3$. A drop of the correction $\min(0,\tau+2)$ requires $x=\tau+3\ge2$, and the drop is only one. Hence in this range any $x+y>0$ strictly raises $P$.

It follows that $P'=P$, $y=0$, and $x\le1$ with $x=0$ when $\tau\ge-1$. At $u$ a degree-two main miss would raise $H$. Thus the first row of Lemma 2 kills every change there. At a main receiver, (3) holds by maximality of $H$. As $m\le d-1$, the second row kills the term.

#### Other receivers

Let $e=1$ for an initially unmarked degree-two receiver and zero otherwise. Direct counting gives
$$
              \tau'=\tau+1-e+\gamma-x,\qquad v'-v=m+1-\epsilon .        \tag{5}
$$
Indeed $u$ adds one repeated label and the receiver costs one precisely when $e=1$. All main misses add one to $v$ and the new label contributes $1-\epsilon$.

Since $e+x\le q$, $\tau'\ge-2-a_0\ge-3$. At $\tau=-4$ the correction in $P$ strictly increases, excluding the term. At $\tau=-3$ it cannot decrease, and at $\tau\ge-2$ it stays zero. Consequently $m=0$ and $\epsilon=1$, with $H'=H$. At $\tau=-3$ equality requires $e+x=1$ and $\gamma=0$. At $\tau\ge-2$ the tie rule maximizing $\tau$ forces $e+x\ge1$, and there is no marked singleton.

In all surviving cases there are at most two exponent units at the initially unmarked positive labels, counting the full receiver if there. Indeed the old marks total $k-3$, $u$ supplies one, and an initially marked singleton receiver supplies one additional unit above its mark. At least one unit is on a degree-two donor. Thus with fixed $q$ at most **one** ordinary position supplies a unit. With diverging $q$ at most two split ordinary positions do. Apply the last row of Lemma 2, with its additional clause in the latter case.

### 3.3. When the number of unmarked twos diverges

The total number of incidences at repeated labels is $2(k+\tau)+v$. Every bracket contributes at most two to this count unless all three labels are repeated. Thus at least $2\tau+v$ brackets are entirely on repeated labels. Here $\tau\to\infty$. Since all degrees of the selected product are at most $L$, greedy selection gives a number tending to infinity of these brackets on disjoint label sets. All labels of degree at least three are already marked. Choose the marked twos to cover all three places in a number tending to infinity of the selected brackets, possible since $k-H-3$ tends to infinity. This is the second sufficient condition of Lemma 2. The choice is made before constructing the output polynomial.

## 4. The remaining transfers

At the target take the old coefficient equal to $G$. Section 3 gives
$$
                         \prod_{i\text{ unmarked}}E_{ui}\,g=0.         \tag{6}
$$
For a weight vector $f$, the factorial metric gives
$$
              \|E_{ui}f\|^2-\|E_{iu}f\|^2
                       =(\deg_i f-\deg_u f)\|f\|^2 .
$$
Transfer first from $Z$, then from unmarked singletons, then from unmarked twos. The first $|Z|=D_0-1-s$ donors are strict. If $q\ge1$, every singleton is used before the receiver reaches degree $D_0+1$, and the final degree-two donor sees receiver degree $D_0+1$ against its own $D_0+2$. This contradicts $g\ne0$.

It remains to treat Section 3.1 and $\tau=-4$ of Section 3.2. The unmarked positive labels are $s+3$ singletons and can be chosen arbitrarily in the full singleton set $I$, of size $s-\tau\ge s+4$. We keep the same $G$. For distinct $i,j\in I$ use $Z$ and $s+2$ other singletons avoiding $i,j$ as common first donors. These transfers are strict. At the last step the degrees agree, so both forward transfers from $i,j$ and their reverses kill the common result by (6) and the norm identity. Commuting a reverse with the other forward and cancelling the common strict steps gives
$$
                           E_{ij}g=0\qquad(i\ne j\in I).
$$
Thus the slots of $I$ carry $\det^{D_0+1}$.

Replacing one singleton label $i$ in its bracket by any other label on the support gives zero on $F$. In Section 3.1 this follows by minimal support. At $\tau=-4$ the support drops by one and $\tau$ stays $-4$ or becomes $-3$, raising $P$ by one. This conclusion includes the trivial case of a repeated column in the modified bracket.

We recall the [cofactor and determinant estimate](../singleton-blocks/Proof.md#7-when-all-the-fixed-factors-are-balanced) to finish. Let $E^0$ use only the first $a-3$ letter coordinates and $\sigma_{it}$ swap two slots. The repeated-row identity $\sum_t\partial_{(z_t)_c}[t A]=0$ for $c\le a-3$ in the factor $[i A]$, with all other factors applied, gives
$$
                  E^0_{ii}g+(-1)^k\sum_{t\in Z}E^0_{it}\sigma_{it}g=0.
$$
Here moving to an unused position gives the swapped product by symmetry of $F$ and the complementary determinant signs.

Maximize total degree in the last three letter coordinates over $I$ in a nonzero component of $g$, then resolve by these degrees in every slot. The determinant character lets us concentrate those three rows on at most three columns of $I$ by a nonsingular column operation at a nonvanishing evaluation. Thus one such component $f\ne0$ has a set $I_0\subset I$ of at least two zero-tail slots by (2). It keeps the determinant character on $I_0$. Write $Z_0$ for the zero-tail slots in $Z$. Projecting the last identity at $i\in I_0$ gives
$$
                (D_0+1)f+(-1)^k\sum_{t\in Z_0}E_{it}\sigma_{it}f=0.
$$
A positive tail degree at $t$ would require a larger total on $I$ before the swap. The cited estimate gives
$|\langle E_{it}\sigma_{it}f,f\rangle|\le\|f\|^2$,
using only the determinant on at least two positions and degree $D_0$ at $t$. Consequently
$$
                         D_0+1\le |Z_0|\le D_0-1-s,
$$
impossible by (2). This proves Theorem 1. $\square$

The theorem forces arbitrarily many occurrences of a label in some tests. It supplies no control over how the remaining two places of those triples are distributed. Excluding all such concentrated products, or controlling them in a different comparison, remains necessary for this approach.
