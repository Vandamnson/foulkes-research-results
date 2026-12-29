# A bound at the fourth part from the end for adjacent powers

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending, including for all earlier inputs.

## 1. Results

Let $b=a+1$, let $\lambda$ be a partition of $ab$, and write
$$
             S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Take $a$ parts, padding by zeros. Longer partitions have $S=0$ by Pieri.

**Theorem 1.** There exist absolute constants $A,L$ such that
$$
                    a\ge A,\qquad \lambda_{a-3}\ge L
                        \quad\Longrightarrow\quad S\le T .
$$
The thresholds are nonexplicit. This concerns the ordinary comparison, with no parity or first-row restriction. It leaves open the adjacent case with bounded fourth part from the end.

On polynomials symmetric in $a$ vector slots of degree $b$ each, with $a$ letter coordinates, put
$$
            E_{ij}=z_i\cdot\partial_{z_j},\qquad
            M=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj},
$$
where $u$ is a new slot. At a failure $S>T$, take any nonzero letter highest vector $F$ of type $\lambda$ in the kernel of $M$. It exists by equivariance and matrix Cauchy.

Use the signed determinant differential $[ijk]$ in the first $a-3$ letter coordinates on all slots outside $i,j,k$ in increasing order. The sign lists $i,j,k$ first. By exterior duality these commuting operators satisfy the identities of determinants on three-component columns. Call a monomial nonzero when it acts nontrivially on $F$, without projection.

**Theorem 2.** There are constants $A',K$ such that at every such failure with $a\ge A'$ every product of $K$ ternary brackets kills $F$.

The [previous bound](../fixed-labels/Proof.md#1-statement) makes $\lambda_{a-2}$ bounded at sufficiently large failures. Theorem 2 bounds $\lambda_{a-3}-\lambda_{a-2}$. In fact if this difference is at least $K$, apply [determinant detection](../binary-omission-frames/Transfer.md#1-a-necessary-condition-on-the-kernel) with three omissions and residual type $\lambda-(K^{a-3},0,0,0)$. The joint kernel over all choices of a common decomposable letter form and all omitted sets, after projection to this residual type, is stable under both general linear groups on the full matrix component. The component is irreducible by Cauchy. The adjoints include multiplication of the residual highest polynomial by the $K$th power of the leading minor of order $a-3$, giving a nonzero highest polynomial of type $\lambda$. Hence the joint kernel is zero. For a letter highest vector, expanding the common form in coordinate minors, the residual sum of the first $a-3$ letter weights must be at most the corresponding highest sum for the residual type. Each minor must therefore use exactly the first $a-3$ coordinates. This proves the indicated detection even before projection, so Theorem 2 implies Theorem 1.

We prove Theorem 2 by contradiction. Suppose $a\to\infty$ along failures with products of unbounded order acting nontrivially, passing to a subsequence where those orders tend to infinity. Let $\mathcal D$ consist of finite ternary monomials nonzero infinitely often, up to injective relabeling. By commutation and finiteness of the patterns at each fixed order, $\mathcal D$ has members of every order. It is closed under dropping factors. If a member is a finite linear combination of bracket monomials, some summand is in $\mathcal D$. A fixed finite list of nonmembers vanishes eventually, simultaneously over all relabelings by symmetry.

We select successively larger finite patterns in $\mathcal D$. At each such fixed test size all arguments on $F$ apply sufficiently far out in the original sequence, with $a$ arbitrarily large compared with that test size.

## 2. Degrees and the choice of objective

For a product of $k$ brackets write $d_i$ for the number of omitted triples containing $i$. Set
$$
 \begin{aligned}
   N&=\#\{i:d_i\ge1\},& R&=\#\{i:d_i\ge2\},& H&=\#\{i:d_i\ge3\},\\
   s&=N-k,& \tau&=R-k,& n_1&=s-\tau .
 \end{aligned}
$$
Here $n_1$ counts singletons. Call positions counted in $H$ high. We use two consequences of the [exclusion of repeated balanced products](../ternary-balance/Proof.md#1-the-restriction-on-an-ordinary-failure) and [bounded-degree decomposition](../ternary-tetrahedron/Proof.md#6-a-gap-in-the-absence-of-tetrahedra).

* For each fixed maximum degree bound $L_0$ there is $c_{L_0}>0$ such that $s\ge c_{L_0}k-O_{L_0}(1)$ on products obeying that bound.
* Uniformly on all products in $\mathcal D$, $k-H\ge c k-O(1)$ for some $c>0$. Indeed the total degree above the first three at the high positions, plus the total degree at the other positions, is $3(k-H)$. Drop at most $3(k-H)$ brackets to bring every degree down to at most three. The original support size was at most $H+3(k-H)$. Apply the first assertion to the remaining product to obtain the claim.

Use exact rational coefficients in the following functions, with $t_+=\max(t,0)$,
$$
 \begin{aligned}
      V(s)&=-0.56(s+1)_++1.10\min(s+3,0),\\
      U(\tau)&=-0.40(\tau+2)_++1.10\min(\tau+4,0),\\
      P&=H+V(s)+U(\tau).
 \end{aligned}                                                        \tag{1}
$$
The negative slopes sum to more than $-1$. This ensures a strictly positive gain when a high label appears in the sampling argument below. The steeper positive slopes prevent missing marks at very numerous singleton or zero positions. The short constant intervals allow a fixed list of special donors at the transitions.

**Lemma 3.** Along an unbounded sequence of orders $k$, every maximizer of $P$ in $\mathcal D$ at that order has only boundedly many labels of degree above a fixed constant. Both bounds are independent of the orders in the chosen sequence.

### 2.1. Splitting the columns

First remove the shifts in (1), obtaining the homogeneous piecewise linear function
$$
             P_0=H-0.56s_++1.10\min(s,0)
                      -0.40\tau_++1.10\min(\tau,0).
$$
The difference $P-P_0$ is bounded. Let $\rho$ be the limsup of the maximum of $P_0/k$ over $\mathcal D$ at order $k$.

For each positive label of degree below three retain a single tensor entry of its degree. For a high label retain a designated entry of degree three, four or five congruent to its degree modulo three, splitting the remaining incidences into entries of degree three on fresh labels. On column powers, identification of the fragments with their original label recovers the original monomial.

On these split labels expand the polynomial as a sum of products on disjoint sets of entries, each factor of bounded positive order. This uses only degrees one through five. For clarity, polarize the degree-$j$ columns to inputs in $\operatorname{Sym}^j\mathbb C^3$. On lists of these tensors of length their respective dimensions take finite multihomogeneous generators of the special linear invariant ring. On longer lists their transforms by mixing entries of each type generate by the [short-list argument](../receiver-jets/Proof.md#6-selecting-a-repeated-regular-product). Taking the component multilinear in the entries makes the sets of entries of the individual factors disjoint. On column powers expand each factor by the invariant theorem for vectors. Identify the fragments and retain a summand in $\mathcal D$. This gives bounded pieces, possibly overlapping after identification, with exactly the starting multidegree.

Credit each piece with its order and with the contributions to $N,R,H$ of the genuine or designated entries it contains. Extra fragments get no credit. These assigned vectors sum to the actual vector $(k,N,R,H)$ of the product. In any subcollection of pieces the actual vector is its assigned vector plus
$$
                             l(0,1,1,1),
$$
where $l$ counts labels with an extra fragment present but the designated entry absent. The reason is that an extra fragment already has degree three. Thus the actual $P_0$ exceeds or equals the assigned $P_0$ plus $0.04l$. This inequality holds across changes of slope as well.

### 2.2. Grouping and sampling

Choose one closed cone of linearity of $P_0$ containing the full assigned vector, using the signs of $s,\tau$. Group the pieces into sets of uniformly bounded total order whose assigned vectors lie in that same cone. Indeed there are finitely many piece vectors. The nonnegative integer multiplicity vectors mapping into the cone form a finitely generated monoid. To see this, triangulate the rational polyhedral cone of multiplicities, use integral ray generators in each simplicial part and subtract the integer parts of the coefficients. The possible integral remainders lie in a bounded parallelepiped. A decomposition into the resulting generators gives the grouping. Use a common bound $L_1$ on group orders over the finitely many cones. Assigned scores now add on every union of groups.

The total order in groups of assigned score per order greater than $\rho$ is uniformly bounded. Otherwise keep just those groups. The finitely many possible ratios give a positive gap above $\rho$, and the actual score is at least the assigned one. This contradicts the defining limsup by closure under subproducts. Consequently
$$
                        P_0\le \rho k+C
$$
uniformly for some $C\ge0$, including at order zero. Approaching the limsup requires unbounded total order of groups of ratio exactly $\rho$, again by finiteness of the ratios. Keeping those groups gives arbitrarily large orders with $P_0\ge\rho k$. At these orders every maximizer of $P$ has $P_0\ge\rho k-J$ for a fixed $J$.

For such a maximizer perform the decomposition and grouping again. Select each group independently with probability $1/2$. Every label of degree greater than $3L_1$ has an extra fragment in a different group from its designated entry. With probability at least $1/4$ the designated group is absent and an extra group present. Write $B_1$ for the number of these labels. Comparing the expected score with the uniform upper bound on all subproducts gives
$$
             \tfrac12 P_0+0.01 B_1\le\tfrac12\rho k+C.
$$
Thus $B_1$ is bounded, proving Lemma 3. $\square$

At each of these orders choose a maximizer of $P$ minimizing
$$
                              W=\sum_i d_i^2 .
$$
After passing to a subsequence, exactly $p$ sorted degrees tend to infinity and all others are uniformly bounded. Call those $p$ positions centers. This follows by applying the bounded-or-diverging subsequence choice to the bounded number in Lemma 3. The choice of $W$ was made **before** this passage, so there is no restriction on the number of centers in any competing profile.

## 3. Simultaneous coefficients with cancelling weights

Use four-row columns $x_i z+v_i$ with $D=\mathbb Cz\oplus U_0$, $U_0=\mathbb C^3$. The old and new bracket spaces are respectively the spans of products of three-row and four-row determinants in prescribed column multidegrees. An exponent pattern specifies the powers of $x_i$ to extract, of total $k$.

We will take old degrees $d_i$ as in Section 2, choose $k-h$ distinct old labels to mark, and give each old label output degree $d_i$ plus its mark, zero or one. The new label $u$ has output degree $h$, a fixed integer at least three. The target has full exponent $h$ at $u$ and exactly the specified marks elsewhere. There are three lists.

* Main positions are marked, with old degrees bounded independently of $k$, allowing zero. A protected degree $p_0\in\{0,1,2\}$ occurs on a number of these positions tending to infinity.
* Ordinary positions are unmarked. Split any larger degrees into individual old vector occurrences and identify the positions again after the construction.
* A fixed auxiliary list has fixed old degrees and marks and positive output degrees. The arguments at these positions and $u$ are taken together as one tensor.

A main miss changes a one to zero. A full main receiver of old degree $d$ takes exponent $d+1$. Each positive ordinary direction takes exponent one on a split ordinary entry. All unspecified main and ordinary positions stay as at the target. Auxiliary exponents are arbitrary within the output degrees, subject to the total $k$.

**Lemma 4.** For sufficiently many protected positions one may realize any desired old bracket polynomial at the target and impose all of the following zeros simultaneously. In the last line fix any bound on the number of changes, independent of $k$.

| Exponent at $u$ | Main changes | Positive ordinary directions |
| --- | --- | ---: |
| $h$ | Only misses away from $p_0$, and exclude the target itself | 0 |
| $\epsilon=0,1$ | A full receiver of degree $d\ge2$ and $m<d$ misses away from $p_0$, subject to the exception below | 0 |
| 1 | An optional full receiver of degree $d\ge2$ and any bounded number of misses away from $p_0$ | 0 or 1 |

For the second row when $p_0=2,\epsilon=1,d\ge3$, one of the misses may instead be at the protected degree. In the last row, if all main degrees are at least two, $p_0=2$, there are no auxiliaries, and the target monomial contains a number tending to infinity of brackets entirely on marked positions, we allow any bounded number of positive ordinary directions.

### 3.1. What changes in the extension proof

The first two lines are the [simultaneous coefficient lemma](../ternary-degree-growth/Proof.md#2-a-simultaneous-coefficient-lemma) with the [extended degree and auxiliary choices](../many-ternary-labels/Proof.md#2-coefficients-and-transfers). We explain the extra conditions of the last row and their compatibility with the same construction.

Use the form lists $X,Y$ and groups $G,H_0$ of that proof. Thus $G=\mathrm{GL}(D)\times\{\pm1\}$ with sign character $\chi$, and $Y$ is the fixed space for scaling $z$, with centralizer $H_0$. The main components are
$$
 X_d=\operatorname{Sym}^{d+1}D\otimes\det_D^{-1}\otimes\chi,\qquad
 Y_d=z\operatorname{Sym}^{d} U_0\otimes\det_D^{-1}\otimes\chi .
$$
The ordinary pair is $D,U_0$. Use the coefficient input
$$
    V_0=\left(\operatorname{Sym}^h D\otimes
              \bigotimes_{i\text{ auxiliary}}\operatorname{Sym}^{d_i+m_i}D\right)
                       \otimes\det_D^{-h-\sum_{i\text{ auxiliary}}m_i},
$$
where $m_i$ is the prescribed mark. We use polynomial functions on the lists linear in the input. As in the cited proof, the character is $1$ or $\chi$, chosen on multilinearization by parity of the main list length.

On fixed finite lists, a changed position corresponds to a derivative at $Y$. A full main receiver, a miss and a positive ordinary position have respective weights $d,-1,+1$ for scaling $z$. In the last row these weights can have nonempty subsets summing to zero. We include all data operations obtained by deleting such subsets, keeping the same input exponent subspace of $V_0$ and the specified zero value. Every resulting operation is still in the last row. In particular its exponent at $u$ is one, so it never reduces to the desired target. The first two rows have no such nonempty subsets.

### 3.2. Normal and tangent parts of the new conditions

Recall the [normal complement construction](../ternary-degree-growth/Proof.md#22-the-choice-of-a-normal-complement). Work at a norm minimum $s_0$ on a closed $H_0$ orbit, with the protected list nonzero and, when two or more positive directions are required, the marked forms jointly spanning $U_0$. Use the stable normal complement to the orbit tangent there containing every full receiver direction and every missed direction away from the protected degree. When joint spanning is imposed it contains the positive ordinary directions as well. The normal polynomial is a sum over mutually orthogonal common lines, one of them $\mathbb Cz$. Each summand projects the coefficient input onto the prescription requiring **all** $h$ letters at $u$ on that line.

One letter $z$ and $h-1$ letters of $U_0$ exclude every such prescription. This proves all the new zeros on normal directions, including the lower operations of Section 3.1. The proof with two or more positive directions uses the joint spanning hypothesis here.

For one positive direction without joint spanning, decompose it at $s_0+n$ into a normal part and a tangent $T(s_0+n)$ for $T:U_0\to\mathbb Cz$ killing $z$. Here $n$ lies in the weight-zero normal space, and the decomposition is available in formal series by inverting a spanning minor. Use the successive equivariant polynomial lifts to arbitrarily high Taylor order from the [normal lifting proof](../receiver-jets/Proof.md#4-a-polynomial-on-the-normal-space). Differentiating infinitesimal equivariance through the other directions at a point, with $T$ fixed there, moves $T$ to the coefficient input or one of those other directions.

* On the input, the exponent at $u$ stays one or becomes two. Both are strictly between zero and $h$, excluding every common line.
* On the full receiver direction $T$ gives zero.
* On a missed main direction $T$ produces a direction in $Y$. The resulting operation is a derivative **along $Y$** of the lower operation with this miss and the positive direction removed. That lower operation vanishes to arbitrarily high order on $Y$ at the minimum. Indeed on the weight-zero normal space this follows by the normal calculation, and the $H_0$ action supplies the remaining directions in $Y$ since the data spaces are $H_0$-stable.

Only boundedly many Taylor orders are consumed. This proves the required local approximation with the new mixed conditions. The single protected miss in the second row uses the opposite tangent correction already proved in the cited lemma, with no positive ordinary direction.

### 3.3. The module action

Write $\mathcal A=\mathbb C[X]^G$ and $\mathcal B=\mathbb C[Y]^{H_0}$. Use the direct sum $\mathcal P$ of the equivariant polynomial data spaces on $Y$, including direction arguments and the specified subspaces of $V_0$. In addition to ordinary scalar multiplication $S_a$ by the restriction of $a\in\mathcal A$, use the action
$$
       (L_a f)_I=\sum_{J\subseteq I}(\partial_J a)|_Y\, f_{I\setminus J}.
$$
Here $I$ lists the derivative arguments in a data component. The factors use the indicated sublists of arguments. Only weight-zero sublists $J$ contribute by torus invariance. The deletions in Section 3.1 make this well-defined. Equivalently it is the product rule on the indicated Taylor coefficients. The product rule gives associativity and makes the actual data map $\mathcal A$-linear for this action. The desired values with all other components zero form a submodule on which $L_a=S_a$, because no required zero reduces to the target.

Filter by vanishing of every component of order below $j$. The successive quotients have the ordinary scalar action, hence are finite $\mathcal A$-modules by finiteness of $\mathcal B$ over $\mathcal A$ and the usual invariant argument with coefficient variables. Thus $\mathcal P$ with the new action is finite as well.

For any maximal ideal $\mathfrak m$ of $\mathcal A$ we compare the two filtrations by powers of $\mathfrak m$. Set $N_a=L_a-S_a$. Every $S_a$ commutes with all $L_b$ because the scalar on $Y$ is independent of the direction variables. Consequently all the $S_a,L_b,N_c$ commute. Each $N_a$ strictly raises the order filtration. If $r_0$ is the greatest derivative order, expand a product of $j+r_0$ scalar multiplications $S_a$ with $a\in\mathfrak m$ as a product of $L_a-N_a$. At most $r_0$ factors $N_a$ can occur in a nonzero term, so the image lies in $\mathfrak m^j\mathcal P$ for the new action.

The [Rees algebra and localization argument](../ternary-degree-growth/Proof.md#24-uniformity) now applies. The arbitrarily high ordinary ideal powers from normal approximation give arbitrarily high powers for the actual module action by the comparison just proved. Krull intersection in the quotient by realizable data kills the obstruction at every good point. The powers of the bad-set ideals act on desired data by ordinary restriction. High protected degree handles the zero protected list. For the spanning clause one greedily chooses disjoint all-marked brackets, whose number tends to infinity by the main degree bound. Contracting the three symmetric tensor inputs of each such bracket, with other indices open, puts its entries in the ideal of the deficient spanning locus. This supplies the required high powers exactly as in the cited proof.

The same restriction to lists of the respective fixed tensor dimensions, followed by linear mixing and multilinearization, gives uniformity for arbitrary list lengths. All the derivative conditions are stable under mixing within each type. On powers of columns this gives the bracket polynomial by the invariant theorem, with only nonzero binomial factors in extracting the coefficients. Identification of split positions sums the corresponding patterns. This proves Lemma 4. $\square$

## 4. The receiver counts

For the chosen monomial $G$ give the target coefficient the value $G$ in Lemma 4. We use the [output coefficient rule](../bounded-pieri/Proof.md#7-three-disjoint-sets) on $MF=0$. At receiver $w$ take its full output exponent and keep exponents zero or one elsewhere, of total $k$. Replace the resulting coefficient by old bracket operators and then transfer to $w$ from each remaining position with exponent zero. The signs are common at fixed output multidegree, receiver and exponent pattern. A surviving old coefficient requires a monomial in $\mathcal D$ of its multidegree. Indeed for each fixed $k$ there are only finitely many alternatives up to relabeling. All exclusions apply to the old coefficients before transfers.

Leave the centers unmarked and mark every other high position. Besides the mark count $k-h$, write $j,z_0,q$ for the numbers of marked singletons, marked zeros and unmarked twos. A two here means a label of degree two. Put all marked repeated positions in the main list, with some additional marked positions as specified below. Unmarked positive positions will be called donors, as will the unused zeros.

At $w\ne u$, let $\epsilon=0,1$ be the exponent at $u$. The new old label $u$ then has degree $h-\epsilon\ge2$. Use the following counts, always **excluding the receiver**.

| Count | Meaning |
| --- | --- |
| $m,m_2$ | Missed marks on repeated positions, and the number of these on twos |
| $\gamma,\eta$ | Missed singleton and zero marks |
| $x,y,c'$ | New marks on initially unmarked twos, singletons and centers |

Count after identifying any split powers. A prime on a profile statistic denotes its new value in the old coefficient.

At $u$ or any originally repeated receiver other than an unmarked two, write $d$ for the old receiver degree if $w\ne u$. Then
$$
 \begin{aligned}
    s'&=s+\eta-y,\qquad \tau'=\tau+\gamma-x,\\
    m&=x+y+c'-\gamma-\eta+
       \begin{cases}0&(w=u),\\d-h+\epsilon&(w\ne u),\end{cases}\\
    H'-H&=m_2+
       \begin{cases}0&(w=u),\\
       {\bf1}_{h-\epsilon\ge3}-{\bf1}_{d\ge3}&(w\ne u).
       \end{cases}
 \end{aligned}                                                        \tag{2}
$$
The first line uses that $u$ replaces a lost repeat. The second counts exponents, and the third counts high positions. A center losing one unit is still high for all the large orders under consideration.

At any other receiver write $e=1$ if it is an unmarked two and zero otherwise. Write $\delta=1$ if it was outside the old support, including a marked zero, and zero otherwise. Its old degree is $1-\delta+e$. Then
$$
 \begin{aligned}
    s'&=s+\eta-y+\delta,\qquad \tau'=\tau+1+\gamma-e-x,\\
    x+y+c'&=h-1+\delta-e-\epsilon+m+\gamma+\eta,\\
    H'-H&=m_2+{\bf1}_{h-\epsilon\ge3}.
 \end{aligned}                                                        \tag{3}
$$

We will use the following consequence of minimizing $W$ at equal $P$. At a bounded-degree receiver or at $u$, if only boundedly many positions change, a mark at any center makes $W$ strictly smaller for sufficiently large orders. Indeed a degree $d_c$ loses $2d_c-1$ in its square while the other gains are bounded. At a receiving center of degree $d$, if there are at most $d+O(1)$ changes on bounded positions, their total gains are at most $O(d+1)$ whereas $d^2$ is lost. Other centers never gain. Thus both possibilities are excluded whenever the score does not decrease.

## 5. Selected products without centers

Suppose $p=0$. Then every degree in the selected products is bounded and $s$ tends to infinity by Section 2. Take $h=3,z_0=0$, and use
$$
 \begin{array}{c|cc}
        & j & q\\ \hline
   \tau\le-4 &-\tau-3&0\\
   \tau=-3   &1&1\\
   \tau\ge-2 &0&\tau+3 .
 \end{array}                                                         \tag{4}
$$
These choices give $k-3$ marks. There are enough twos because $k-H$ grows linearly.

If $\tau\to-\infty$, include all marked singletons on the main list and use $p_0=1$. Otherwise take $\tau$ fixed or tending to $+\infty$. Then the marked twos are arbitrarily numerous, so take $p_0=2$. When $\tau$ is fixed put the marked singletons and unmarked twos in the auxiliary list. For $\tau\to+\infty$ split the unmarked twos into ordinary positions and use no auxiliaries. In this case the spanning clause of Lemma 4 is available. Indeed the repeated labels contribute at least $2(k+\tau)$ incidences, so at least $2\tau$ brackets are entirely on repeats. With bounded degrees and $k-H-3$ twos available to mark, one can cover entirely a number tending to infinity of these brackets. Choose the marks this way before constructing the output.

### 5.1. Target and marked repeated receivers

In (2) the change $\Delta U=U(\tau')-U(\tau)$ is nonnegative.

* For $\tau\le-4$ we have $x=0$ and $\tau+\gamma\le-3$. For $\tau\le-5$ any $\gamma>0$ gains at least $1.10$.
* For $\tau=-3$ the new value is in $[-4,-2]$.
* For $\tau\ge-2$ the gain is $0.40\min(x,\tau+2)$.

We have $s'\ge-3$ since there are at most $s+3$ singleton donors, so $\Delta V=0.56\min(y,s+1)$. Since the high count drops by at most one, $y\le1$. Hence the gain is $0.56y$ and the protected singleton list when present never has a miss.

At $u$ or when the indicator difference in (2) is nonnegative, $m_2=y=0$, and $x=0$ if $\tau\ge-1$. Thus $x\le1$ and any changed two among the donors is auxiliary. At $u$ only nonprotected main misses and auxiliary changes are possible, so the first row of Lemma 4 leaves only the target. At a marked repeated receiver $m\le d-1$, so the second row applies.

The remaining possibility is $d\ge3,\epsilon=1$. Then
$$
                      m_2+0.56y+\Delta U\le1 .
$$
If $m_2=1$, then $y=0$ and $x\le1$, with any changed two among the donors auxiliary. Thus $m\le d-1$ and the second row, including its exception, applies. If $m_2=0$, then no protected main label misses its mark. We have $x+y\le3$ by the three cases for $\Delta U$, so $m\le d+1$. The last row of Lemma 4 applies. With fixed $q$ there is at most one ordinary positive direction. With diverging $q$ the spanning clause is available. This is the step where a zero sum among derivative weights is allowed.

### 5.2. All other receivers

In (3), $\Delta U\ge-0.40$. For $\tau\le-4$ the new value lies between $\tau+1$ and $-2$, for $\tau=-3$ it is between $-3$ and $-1$, and for $\tau\ge-2$ it is at least $-2$ and at most $\tau+1$. Again $s'\ge-3$. Therefore $y$ is bounded, since otherwise its gain at $V$ tends to infinity. We may use $\Delta V=0.56(y-\delta)$.

Also $\Delta U\ge0.40(x+e-1-\gamma)$. This is equality for $\tau\ge-2$. For the other two cases use $\tau'\ge\tau$ and the lower bound $-0.40$ on the slopes. Substituting (3) gives
$$
 \begin{aligned}
  0\ge P'-P
    &\ge m_2+1-\epsilon+0.56(y-\delta)+0.40(x+e-1-\gamma)\\
    &=m_2+1.40(1-\epsilon)+0.40m+0.16(y-\delta).
 \end{aligned}
$$
Consequently $\epsilon=1,m=0,y\le\delta$ and $x+e=1+\delta+\gamma-y\ge1+\gamma$. This is impossible at $\tau\le-4$. At $\tau=-3$ it forces $\gamma=0$, and at $\tau\ge-2$ there are no marked singletons.

At least one of the two additional exponent units after the mark at $u$ is on an unmarked two. For fixed $q$ at most one ordinary position is positive, including a possible singleton receiver. For diverging $q$ at most two ordinary positions are positive after splitting, counting both units at a full quadratic receiver. The last row of Lemma 4 gives the zero. Thus the target is isolated.

## 6. Selected products with centers

Now $p\ge1$. Use $h=p+3$ in rows A–C below, and $h=p+2$ in rows D–F. Let $r_1$ be the number of unmarked singletons. In row E take $r_1=1$ if $n_1>0$ and $r_1=0$ otherwise.

| Row | Condition | $z_0$ | $j$ | $r_1$ | $q$ |
| --- | --- | ---: | ---: | ---: | ---: |
| A | $s\ge0,\ \tau\ge-2$ | 0 | 0 | $s-\tau$ | $\tau+3$ |
| B | $s\ge0,\ \tau=-3$ | 0 | 1 | $s+2$ | 1 |
| C | $s\ge1,\ \tau\le-4$ | 0 | $-\tau-3$ | $s+3$ | 0 |
| D | $s=0,\ \tau\le-4$ | 0 | $-\tau-2$ | 2 | 0 |
| E | $s=-1,-2$ | $-s-1$ | $n_1-r_1$ | $r_1$ | $1-r_1$ |
| F | $s\le-3$ | $-s-2$ | $n_1$ | 0 | 0 |

The count of marks is $k+\tau-p-q+j+z_0=k-h$. In A there are $k-H-3$ marked twos, tending to infinity. In the other rows with $\tau$ bounded there are $k+\tau-H-q$ marked twos, also tending to infinity. If $\tau$ tends to minus infinity, $q=0$ so the choices are possible regardless of the number of twos.

Pass to a subsequence with a fixed row and each count fixed or divergent. When $z_0$ tends to infinity put the marked zeros on the main list with $p_0=0$. Otherwise if $j$ tends to infinity put the marked singletons on the main list with $p_0=1$. If both are bounded use $p_0=2$ with the marked repeated labels. Here bounded $j,z_0$ force $\tau$ bounded below by the table. In all cases include any other divergent marked list on the main list, keeping fixed numbers of marked zeros and marked singletons auxiliary. Put the unmarked twos in the auxiliary list if $q$ is fixed. Also put the singleton donors in D and E there. All other unmarked labels are ordinary, in particular the centers.

### 6.1. Target, marked repeated receivers and centers

In (2) both $\Delta V,\Delta U$ are nonnegative.

* In A–D, $s'\ge-3$ and any $y>0$ strictly increases $V$. For A, $\tau'\ge-3$ and any $x>0$ gains at $U$ unless $\tau=-2$. In B, $\tau'\in[-4,-2]$. In C and D, $\tau\le\tau'\le-2$.
* In E, $s'\in[-3,-1]$. When $n_1>0$, $\tau\le\tau'\le s-1\le-2$. Otherwise $\tau=s$ and $\tau-1\le\tau'\le\tau$, so $U$ cannot decrease.
* In F, $s\le s'\le-2$ and $\tau\le\tau'\le s\le-3$.

In particular $H$ can lose at most one, so a miss on a divergent marked singleton or zero list is impossible. Indeed a divergent $j$ requires $\tau\to-\infty$ and $x=0$, and any $\gamma>0$ then gains at least $1.10$. Likewise a divergent $z_0$ occurs only in F with $s\to-\infty$, and any $\eta>0$ gains at least $1.10$.

Suppose a center of degree $d$ receives. When $h\ge4$, $H$ cannot drop. Equality of the score forces $y=0$ in A–D, with $y\le1$ elsewhere, and $x\le1$ everywhere. There are at most $d+O(1)$ other changes by (2) and the bounds on low misses. The decrease of $W$ in Section 4 excludes the receiver. When $h=3$ we have $p=1$ and are in D–F. A hit on that sole center leaves a bounded maximum degree and $s'\le0$. This contradicts the first gap in Section 2, even if the score drops.

Consider $u$ or a marked repeated receiver. First suppose the indicator difference in (2) is nonnegative or the receiver is $u$. Then $m_2=0$ and the score ties. Again $x\le1$, and $y=0$ in A–D. In E at most one of the two kinds of low donors is present, and F has neither. Thus $x+y\le1$. The number of changes is bounded by (2), so $c'=0$ by minimality of $W$. All changed low donors are auxiliary. At $u$ the first row of Lemma 4 leaves only the target. At a repeated receiver $m\le d-1$ and the second row applies.

It remains to consider a marked receiver with $h=3,\epsilon=1,d\ge3$ in D–F. We have $m_2\le1$. When $m_2=1$, the same tie argument forces $c'=0,x+y\le1$, and $m\le d-1$. Use the second row of Lemma 4, allowing its single protected miss. When $m_2=0$ no protected mark is missed. There is only one center and the only other possible donor marks are auxiliary. As $x+y\le2$ here, (2) gives $m\le d+1$. A mark at the center corresponds to a single positive ordinary direction before identifying its split columns. The last row of Lemma 4 applies with no spanning requirement.

### 6.2. Other receivers

For (3) we have $\Delta V\ge-0.56$ and $\Delta U\ge-0.40$. Here are the details for the bounds.

* In A–D we have $-3\le s'\le s+1$. In E we have $-3\le s'\le0$. In F, $s\le s'\le-1$.
* In A, $\tau'\in[-2,\tau+1]$. In B, $\tau'\in[-3,-1]$. In C and D, $\tau+1\le\tau'\le-1$. In E with $n_1>0$, $\tau+1\le\tau'\le s\le-1$, and otherwise $\tau=s$ and $\tau\le\tau'\le\tau+1$. In F we have $\tau+1\le\tau'\le s+1\le-2$.

Thus the increase of one in $H$ always suffices to exclude the term. We need only consider $h=3,\epsilon=1,m_2=0$ in D–F. If $j$ or $z_0$ diverges, then $\tau\to-\infty$, $q=0$ and $\tau'\ge\tau+1$. From the displayed ranges $\Delta U\ge1.10-0.40>0.56$ for sufficiently large orders. This excludes the term, including any hit on an unbounded list of marked singletons or zeros.

Otherwise the low positions of positive output degree are auxiliary in D–F. The only possible ordinary change is a single mark on the center. The count $m$ is bounded by (3) and no marked two is missed. Apply the last row of Lemma 4 again. This completes the isolation of the target.

## 7. The final transfers

Write $g=GF$, $D_0=b-k$ and $Z$ for the set of slots of old bracket degree zero. Then
$$
    |Z|=D_0-1-s,\qquad \deg_i g=D_0+d_i,\qquad
                   \prod_{i\text{ unmarked}} E_{ui}g=0 .               \tag{5}
$$
The last identity is the isolated target. There are $D_0+h-1$ transfers. We choose a sufficiently large fixed test from the selected sequence. All necessary exclusions up to relabeling now hold eventually in the original sequence, whereas $g$ is nonzero infinitely often.

Use the donors in increasing order of degree. By the factorial inner product and commutator,
$$
            \|E_{ui}f\|^2-\|E_{iu}f\|^2
                        =(\deg_i f-\deg_u f)\|f\|^2
$$
on a weight vector. Each transfer with strictly larger donor degree is injective. Center transfers, when present, are all strict, since $h$ is bounded and each center degree diverges along the choices of tests. Cancel those final factors in (5).

For A, B and the cases with $q\ge1$ of (4), there are $D_0-1-s$ zeros, $s+3-q$ singletons and $q$ twos before the centers. The receiver reaches degree $D_0+2-q\le D_0+1$ before the twos and finishes at $D_0+2$. Every step is strict. In D there are $D_0-1$ zeros and two singletons. In E there are $D_0$ zeros and a single positive donor before the centers. These cases are strict as well. Each contradicts $g\ne0$.

### 7.1. Equality on zeros

In F, $D_0+1$ zero donors remain after cancellation. Any such subset of $Z$ may be used since we are free to vary the $-s-2\ge1$ zero marks. The derivative $g$ is unchanged. Take any $i,j\in Z$ distinct, use $D_0$ other zero donors as common first steps, and then take $i$ or $j$ last. Both last transfers kill the common result at equal degrees. Their reverses therefore kill it as well. Commuting one reverse with the other forward and cancelling the common strict steps gives $E_{ij}g=0$. Thus the slots of $Z$ carry $\det^{D_0}$.

Every old cofactor uses every position of $Z$ and intertwines the slot action there up to the inverse determinant. Hence $F$ has a constituent $\det^b$ on $Z$. The full slot type of $F$ is $\lambda$ by matrix Cauchy. By interlacing all but at most $2(a-|Z|)=2(k+s)$ parts of $\lambda$ equal $b$. This contradicts the [bounded-exception comparison](../reverse-growth/Theorem.md#1-statement), since the test order is fixed before $a$ tends to infinity.

### 7.2. Equality on singletons

In C and the case $q=0$ of (4) the donors left are $Z$ and $s+3$ singletons. They may be any such subset of the $s-\tau\ge s+4$ singleton labels $I$. All but the last transfer are strict. The same commutation with $s+2$ common singletons besides $Z$ gives $E_{ij}g=0$ for distinct $i,j\in I$. Thus $g$ transforms by $\det^{D_0+1}$ there. We have $|I|\ge5$, since $s\ge1$ in C and $s$ tends to infinity in (4).

Moving a singleton incidence to any other label of the support vanishes on $F$ eventually. Indeed the move reduces $s$ by one, keeps $\tau$ or increases it by one to at most $-3$, and cannot decrease $H$. It strictly improves (1). This applies also to a move onto a center. The case of a repeated column in a determinant is already zero.

We give the last step using the [cofactor and determinant compression argument](../singleton-blocks/Proof.md#7-when-all-the-fixed-factors-are-balanced). For $i\in I$ let $[iA]$ be the factor at $i$. Expand the repeated-row relation $\sum_t\partial_{(z_t)_j}[tA]=0$ for $j\le a-3$. Multiply by $(z_i)_j$ after applying the other derivatives and sum over $j$. If $E^0$ uses only these first letter coordinates and $\sigma_{it}$ swaps slots, the result is
$$
                E^0_{ii}g+(-1)^k\sum_{t\in Z} E^0_{it}\sigma_{it}g=0.
$$
Here a move to an unused slot is the transposed product up to the determinant sign.

Maximize total degree in the last three letter rows on $I$ in a nonzero component of $g$, then resolve by those tail degrees at all slots. Since the maximal component retains the determinant character, at a nonvanishing evaluation one may concentrate the three tail rows on at most three slots of $I$ by a nonsingular column operation. Thus some resulting nonzero component $f$ has at least two zero-tail positions $I_0$ on $I$ and retains the determinant character on $I_0$. Projecting the identity at $i\in I_0$ gives
$$
                (D_0+1)f+(-1)^k\sum_{t\in Z_0} E_{it}\sigma_{it}f=0 ,
$$
where $Z_0$ is the zero-tail subset of $Z$. Indeed a positive tail at $t$ would require a larger tail total on $I$ before the swap. The cited compression estimate gives $|\langle E_{it}\sigma_{it}f,f\rangle|\le\|f\|^2$, using only the determinant character on at least two slots and degree $D_0$ at $t$. It follows that $D_0+1\le |Z_0|\le D_0-1-s$, impossible.

All cases contradict membership in $\mathcal D$. This proves Theorem 2 and hence Theorem 1. $\square$

The proof uses the uniform gap $k-H\ge ck-O(1)$, obtained here using three omissions. With more omissions the count of labels of degree at least three need not be below $k$ by this argument. Neither the general adjacent case nor the unrestricted ordinary conjecture follows.
