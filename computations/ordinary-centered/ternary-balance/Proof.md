# Excluding repeated balanced products of ternary determinants

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent review and formal verification are pending, including for the earlier inputs.

## 1. The restriction on an ordinary failure

Take $b=a+1$. Suppose the ordinary comparison fails at $\lambda\vdash ab$,
$$
                 [s_\lambda]h_a[h_b]>[s_\lambda]h_b[h_a].
$$
On $a$ vector arguments of dimension $a$ let $F$ be any nonzero letter highest vector of this type in the kernel of the transfer
$$
      M=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj},
                         \qquad E_{ij}=z_i\cdot\partial_{z_j}.
$$
Here $u$ is a new slot and the input is symmetric of degree $b$ in each slot. Such a vector exists by equivariance and matrix Cauchy.

Use the signed determinant differential $[ijk]$ in the first $a-3$ letter rows and the columns outside $i,j,k$, in increasing order. The sign lists $i,j,k$ first. These commuting operators satisfy the ordinary ternary bracket identities by exterior duality. We work without projection.

For a monomial $G$ in these brackets the order $k$ is the number of brackets and the degree $d_i$ counts occurrences of $i$ in the omitted triples. Write
$$
      s=|\operatorname{supp}G|-k,\quad n_j=\#\{i:d_i=j\}\ (j\ge1),
           \quad H=\#\{i:d_i\ge4\},\quad L=n_1+n_2.
$$
The support consists of labels of positive degree. Call $s$ the excess, $s=0$ balanced, degree one a singleton, and degree at least four heavy. A monomial is regular if all positive degrees are three. For a polynomial use the same definitions in a fixed column multidegree.

**Theorem 1.** There are absolute constants $A,N$ such that for $a\ge A$ a product of $N$ nonempty balanced monomials on mutually disjoint supports kills $F$.

In particular it suffices to test repetition of
$$
                        T=[123][124][134][234].
$$
Indeed the [four-label theorem](../ternary-tetrahedron/Proof.md#1-main-statement) reduces failure of Theorem 1 to a sequence with $a\to\infty$ along which for every fixed $n$, $n$ disjoint copies of $T$ act nontrivially infinitely often. We call this repetition. Relabeling only gives orientation signs and permutations of the slots.

The argument has two parts.

1. If $T$ repeats then a fixed nonregular balanced monomial repeats. We force a large degree, then include that position among the donors in a new transfer.
2. A nonregular balanced monomial cannot repeat. We construct a polynomial using a common formal column, extract a fixed coefficient, and within it carry out a sequence of binary transfers. They force too many singletons.

The theorem concerns the determinants with **three** omitted positions. It leaves open the existence of long products with an excess of labels, even when the excess is positive in every subcollection. It does not give the unrestricted ordinary comparison.

## 2. Persistence and earlier inputs

Use any specified nonempty repeating balanced $Q$. Say a fixed polynomial persists if it acts nontrivially infinitely often after adjoining any fixed number of fresh disjoint copies of $Q$. Let $R$ denote reduction of a ternary bracket polynomial modulo the squares in the first row.

Maximize the number $p$ of disjoint private factors whose product persists. Use nonzero multihomogeneous polynomials of positive order of the following kinds.

* Those killed by $R$ with support size at most their order. This includes every polynomial with fewer labels than brackets.
* Even-order balanced polynomials with a singleton.

In Part I only, we also include **all even-order balanced nonregular polynomials** under the assumption that no nonregular balanced monomial repeats. Finiteness of $p$ and validity of this enlargement follow from [Corollary 2 of the ternary weight argument](../torus-weights/Proof.md#1-a-bracket-identity) with threshold three. For the two original classes see [the private factor argument](../surplus-labels/Proof.md#2-a-maximum-and-private-sets-of-labels).

Call $G$ viable if $PG$ persists for some tuple $P$ of size $p$ on labels outside $G$. In particular $s\ge0$. The private tuple may change between steps. A viable monomial has viable subproducts. A viable polynomial with a fixed finite expansion has a viable summand, since nonpersistence of a fixed product means eventual vanishing with sufficiently many fresh copies. This can be imposed simultaneously for any finite list of exclusions and all their relabelings, also before multiplication by further commuting operators.

We will use the following consequences of [the singleton induction](../surplus-labels/Proof.md#3-induction-and-attached-positions), which there holds for **all tuples of size $p$** before the last enlargement in its Section 6.
$$
 \begin{array}{c|cc}
            s&0&1\\ \hline
    \text{necessary bound on }n_1& n_1<8& n_1<31
 \end{array}                                                          \tag{1}
$$
These bounds are independent of the maximum degree. In the even balanced case just one singleton already violates viability. The induction also works for our enlarged class in Part I. In fact all new private factors are even, so their private coefficients use even surjectivity. A hit in a private set has support strictly smaller than its order and still supplies a replacement. Every exclusion used in the induction is retained, and it treats arbitrary attachments to the private positions.

## 3. A second large degree when no degree two is available

For Part I suppose $T$ repeats and no nonregular balanced monomial repeats. Take $Q=T$ and the enlarged class of Section 2. Write $D_1\ge D_2$ for the two largest degrees, counting positions separately. By the [ternary weight bound](../torus-weights/Proof.md#1-a-bracket-identity), uniformly over viable monomials,
$$
                        H\le C D_1\qquad(0\le s\le2).                 \tag{2}
$$

**Lemma 2.** For viable monomials with $0\le s\le2$ and $n_2=0$, then $D_2\ge c H$ for some $c>0$ once $H$ is sufficiently large.

**Proof.** Suppose along a sequence of viable monomials $H\to\infty$ and $D_2=o(H)$. The degree sum gives
$$
                  2n_1+n_2=3s+\sum_{d_i\ge4}(d_i-3).                \tag{3}
$$
Thus $n_1\ge H/2$ and (1) forces $s=2$. There is a unique largest position by (2).

We give the modification of the [singleton proof, Sections 3–5](../surplus-labels/Proof.md#3-induction-and-attached-positions) at $s=2$. There one distinguishes a bounded number $b_0=3+s+\delta+\sigma\le7$ of factors at singleton positions and uses the other factors in part 3 of the output construction. If two singletons lie together, simply dropping their factor already contradicts (1), losing at most three singleton labels and decreasing $s$. Otherwise perform the descending attachment induction $j=3,2,1,0$ there. The order of the part 3 polynomial is made even by $\sigma$, and arbitrarily large by padding with $T$. The number of padding copies may depend on **all** degrees of the fixed monomial, including $D_1$.

The only estimate using the maximum degree in the singleton count is [Section 4.1 of that proof](../surplus-labels/Proof.md#41-receiver-in-the-remaining-set-away-from-the-c_nu). The fresh part 3 left in that case has excess at most one. There are two possibilities.

* If the receiver is not the largest position, its occurrence count in part 3 is at most $\max(3,D_2)+1$. The number of surviving singletons there is at least
$$
                  n_1-b_0-s-(s+\max(3,D_2)+1).
$$
  This tends to infinity, contrary to (1) or to nonnegative excess.
* If the receiver is the largest position, the surviving part 3 has maximum degree at most $\max(3,D_2)+1$. It retains at least $H-1-3b_0$ heavy labels. In fact every old heavy label other than the receiver and those in distinguished factors occurs there with its original degree plus one before marks, and loses at most one. This contradicts (2) or nonnegative excess.

For the other receivers, the exclusions of Sections 4.2 and 4.3 of the singleton proof leave fresh subproducts of excess at most one, with at least $n_1-b_0-s-(s+3)$ original singletons. Moving an endpoint in its Section 5.2, after dropping the attached factors, uses $n_1-j-2$ as the lower bound when the smaller-excess exclusion is needed. All suffice by (1). In particular no estimate involving $D_1$ is needed in these cases. The transfer identities of Section 5, with arbitrarily many interchangeable singletons, then give the same determinant and the same contradiction by either the unused zero position or the cofactor compression. All these arguments apply separately to each sufficiently late fixed monomial in the putative sequence. This proves Lemma 2. $\square$

## 4. Forcing nonregular repetition

For any large integer $t$, [Theorem 1 on the donor staircase](../donor-staircase/Proof.md#1-statement) gives a viable monomial satisfying
$$
        H\ge t,\qquad L\le6t,\qquad 0\le s\le2,\qquad
                          s=2\ \Longrightarrow\ n_1\ge3.              \tag{4}
$$
Among these maximize $H$, then minimize
$$
                        W=\sum_{d_i\ge4}d_i^2.
$$
This is possible by (3), which gives $H\le2L$. The heavy degrees sum to at most $3H+2L\le15H$.

Use the [extended donor choice](../donor-staircase/Proof.md#3-the-donor-choice) with $h=4$. Take the largest degree as one donor. Set $q=\min(n_1,s+2)$ and use $q$ singletons and $s+3-q$ positions of degree two for the others. If there are too few twos, (3) implies $q=s+2$ when $H$ is large, so there are no twos. In this case take the two largest degrees and $s+2$ singletons. Every large donor used has degree at least $c' H$ by (2) and Lemma 2, so in particular at least five. Both choices have $4+s$ positions, with the first two degrees in decreasing order at least three and two. Thus the strict staircase holds.

We check that the viable alternative given by the donor argument still satisfies (4). It has $H'\ge H$, and $L'\le L$ because no donor has degree three and a large donor remains heavy unless removed. Write $x,y$ for the numbers of marked singleton and degree-two donors, $w_1$ for the indicator of a singleton donor as receiver, and $\delta$ for an external receiver. Then
$$
          s'=s+\delta-x,\qquad n_1'\ge q-x-w_1+y.
$$

* For an external receiver at least four donors are marked. In the one-large-donor case $x+y\ge3$. In the two-large-donor case $x\ge2$. If $s=2$ then $q\ge3$ and there are at most three nonsingleton donors, giving $x\ge1$. Thus $s'\le2$. If $s'=2$, either $s=1,x=0$, which forces $y\ge3$, or $s=2,x=1$, which forces $y\ge2$. In either case $n_1'\ge3$.
* Internally $s'\le s$. To have $s'=2$ requires $s=2,x=0$. If $q=4$ or $w_1=0$ the count suffices. Otherwise $q=3,w_1=1$, and at least three other donors must be marked by inequality (5) of the donor argument. At least two have degree two.

Maximality now forces a tie in $H$. Only a large donor can be the receiver in a tie. At least $(c'H)^2$ is lost from $W$. Every other old heavy degree increases by at most one, giving a total increase of at most $2\cdot15H+H$. Exactly one new heavy label enters, of degree four, since all the others survive and the newly heavy degrees come from three or from $u$. Hence
$$
                         W'\le W-(c'H)^2+31H+16<W
$$
for sufficiently large $t$. This contradicts the minimum. It proves that repetition of $T$ forces repetition of some fixed nonregular balanced monomial.

## 5. A product with a common formal column

For Part II start afresh with a repeating nonregular balanced $Q$. Use only the original two classes of Section 2 for $p$, with persistence relative to this $Q$. By the singleton theorem $Q$ has no singleton, so its positive degrees include two and at least one greater than three.

Use distinct new column labels $A_j,B_j,c_j,d_j,p_j,q_j$ for $1\le j\le n$. Here $d_j$ is a label within the displayed products. Define
$$
 \begin{aligned}
  U(A,B,c,d)&=[A B c]^2[A B d]^2,\\
  B_0&=\prod_{j=1}^n U(A_j,B_j,c_j,d_j),\qquad
  C=\sum_{j=1}^n \tau_j c_j,\qquad
  \mathcal E=[\tau_1^2\cdots\tau_n^2],\\
  Z_n&= B_0\,\mathcal E\prod_{j=1}^n[C\,p_j\,q_j]^2 .
 \end{aligned}                                                        \tag{5}
$$
The notation $C$ denotes a linear combination of formal columns, and $\mathcal E$ extracts the indicated coefficient. The expression is balanced of order $6n$. The degrees in each group are $4,4,4,2,2,2$ respectively. We will retain the **whole** coefficient in (5) through several steps.

**Lemma 3.** For every fixed positive $n$, the polynomial $Z_n$ is viable.

We prove this using a calculation on symmetric tensors. First, on each column of degree $e$ take the monomial tensor $xy z^{e-2}$ in a basis $x,y,z$ of determinant one. The multilinear evaluation of $Z_n$ on these tensors is nonzero. Here are the raw coefficients, before dividing by multinomial factors.

* In $U$, requiring one $x$ and one $y$ at each column gives coefficient $16$ of the indicated monomial. For example write $[A B c]$ at $c_z=0$ as $(A_y B_z-A_z B_y)c_x+(A_z B_x-A_x B_z)c_y$ and similarly for $d$. Squaring and extracting gives the result.
* Extracting $xy$ at each of $p_j,q_j$ from its squared bracket gives $-2 C_z^2$. The remaining coefficient in $C_z^{2n}$ is $(2n)!/2^n$ times $\prod_j(c_j)_z^2$.

Thus the raw coefficient is $16^n(-2)^n(2n)!/2^n$. To get the tensor evaluation divide by $12^{3n}2^{3n}$.

### 5.1. The necessary minimum

We give the argument on a finite list of symmetric tensors of the positive degrees occurring in $Q$, with each entry twisted by the inverse determinant under $\mathrm{GL}_3$. Use the ideal generated by the following polynomials on this list.

1. Invariants vanishing on lists of tensors $y f_i$ with all $f_i$ binary forms in a fixed complementary plane.
2. Evaluations of even balanced bracket polynomials with a singleton on arbitrary contractions of the list entries to their required degrees.
3. Evaluations of $Z_n$ on such contractions.

A contraction from degree $d$ to degree $e$ on a pure power $v^d$ gives $\eta(v^{d-e})v^e$ for an arbitrary covector tensor $\eta$. Different arguments may use the same entry before polarization. The evaluation of any bracket polynomial on tensors means its multilinear extension from powers. The generating spaces are stable under change of basis and mixing entries of each degree.

Suppose some evaluation of $Q$ on the list is nonzero at a common zero of the ideal. By [the closed-orbit argument for balanced products](../ternary-tetrahedron/Proof.md#3-a-finite-list-of-tensor-slots), the first equations give a representative on the closed orbit which is a minimum of the form
$$
                           y f_i,\qquad f_i\in\operatorname{Sym}^{e_i-1}W
$$
in determinant bases, where $W$ is the orthogonal complementary plane and $e_i$ is the input degree. All the equations persist on this orbit since their common zero set is closed and stable. The specified evaluation of $Q$ persists by invariance. Thus some $f_i$ of degree at least three is nonzero.

We show that in a suitable basis $x,z$ of $W$ every nonzero entry is proportional to $xy z^{e_i-2}$. Contractions on $W$ can first be taken leaving the $y$ intact. A nonzero $f_i$ also supplies a scalar by full contraction, so we have the tensor $y$ available.

We use this simple consequence of the second equations. If a binary bracket invariant on the available binary contractions of the $f_i$ is nonzero and its order exceeds the number of its arguments, append a scalar for each unit of that excess. Its order now equals its number of arguments. Take a sufficiently large even power on separate copies, and use the [bounded coefficient theorem](../bounded-pieri/Proof.md#1-results) with $r=2,g=1$, marking each position once. It lifts the binary polynomial to a balanced ternary bracket polynomial of even order, giving every argument one additional $y$. The scalar positions become singletons. The evaluation is nonzero up to the nonzero polarization factors, contradicting the second equations. This works for multilinear tensor evaluations by polarization, with the positions separate before using the given contractions.

Let $E$ be the span of all cubic contractions of the $f_i$. It is nonzero. The discriminant vanishes on $E$, since otherwise its polarization on four cubics has order six and exceeds the number of arguments. Here a nonzero evaluation on linear combinations gives one on individual contractions by multilinearity and the binary invariant theorem.

All cubics in $E$ have a common square factor, say $z^2$. Indeed, if some cubic has a double and a simple factor, write it as $xz^2$ after rescaling. For $a x^3+b x^2z+c xz^2+d z^3\in E$, the discriminant after adding $t$ times this form to $xz^2$ has coefficient $-4a$ at $t$. Once $a=0$ it has coefficient $b^2$ at $t^2$. Hence $a=b=0$. If all nonzero forms are pure cubes then two independent cubes would have a nonsingular sum, so the assertion follows also in that case.

Take $x$ orthogonal to $z$ now. Every $f_i$ of degree at least three has $x$ exponent at most one, as seen by contracting to cubics. Each binary quadratic $f_i$ also has this property.

* If $E$ contains $z^2 x'$ with $x'$ independent of $z$, pair two copies of this cubic with the proposed quadratic by the binary invariant $[12]^2[13][23]$. It is nonzero if the quadratic has a nonzero $x^2$ term. In the basis $x',z$ the two copies of the cubic each send their $x'$ to the double bracket and their remaining $z$ to the quadratic. Equivalently the coefficient of $x'_1 z_1^2 x'_2 z_2^2 (x'_3)^2$ is $-2$. The order is four on three arguments.
* In the pure case take two copies of $z^3$ and three of the quadratic, pairing by $\prod_{j=3}^5[1j][2j]$. This is nonzero for a nonzero $x^2$ term and has order six on five arguments.

Both possibilities of nonzero evaluation were excluded above. Lower degrees already have $x$ exponent at most one. The derivative of the squared norm under scaling of $x$ is zero at the minimum. With the twist, the terms of exponent $j$ contribute proportionally to $(j-1)$ times their squared norms. Thus exponent one is forced in every nonzero component. This proves the claimed form of the minimum.

A nonzero entry of degree at least four now supplies both $xy z^2$ and $xy$ by contraction. The calculation in (5) contradicts the third equations.

### 5.2. Polarization and persistence

Use a short list with $\dim\operatorname{Sym}^e\mathbb C^3$ entries of each available degree $e$. The argument shows that every evaluation of $Q$, also on arbitrary linear combinations of entries within each degree, vanishes on the common zero set. Let $\mathcal W$ be the full span of these functions. The Nullstellensatz applied to a basis and the pigeonhole principle put all products of some fixed number of elements of $\mathcal W$ in the ideal. This use of the entire span allows independent copies of $Q$.

The same number suffices on arbitrarily long lists. For clarity, in the specified product degree the span of products is stable under linear mixing. Its restriction to the short list lies in the ideal, and its part on this short list generates the span by mixing. Indeed the orthogonal complement of the mixing span of that part inside the product space is stable under unitary changes of labels, hence all invertible linear changes. Its elements restrict to zero on the short list by orthogonal projection. Every point of the long list can be moved into the short one by the tensor dimension bound, so the complement vanishes. The ideal on the long list contains the short generators and is stable under mixing. This is the [list argument for tetrahedra](../ternary-tetrahedron/Proof.md#4-products-on-separate-label-sets).

Apply this result to separate copies of $Q$ and take degree one in each input. On powers, the first generators give balanced polynomials killed by $R$ because the sole possible squarefree row in a balanced product uses each label once. For the other two generators, contraction of powers gives the required bracket factor and scalar multipliers. Every surviving use of a generator occupies separate labels for its arguments, since no input has degree above one in the extracted expression. Average the multipliers over the special unitary group and apply the invariant theorem for vectors. This expresses the product of copies as a sum of bracket multiples of private factors or of $Z_n$ on fresh positions.

Start with a persistent tuple of size $p$. The private factors in this identity are excluded by maximality. Keeping any additional reserve and dropping multipliers from surviving terms gives viability of $Z_n$. All choices of its labels are equivalent by permutation. This proves Lemma 3. $\square$

## 6. Binary transfers with the column held in common

Set $t=31$. In a binary bracket polynomial $R_0$ on labels disjoint from $B_0$ write $R_0(C)$ for substitution
$$
                                [ij]\longmapsto[C\,i\,j].
$$
We will change the binary polynomial inside a product
$$
                       B_0\,\mathcal E\,R_0(C)                          \tag{6}
$$
of the form in (5). Its binary order stays $2n$. The labels of $B_0$ have their degrees fixed by (5) and $\mathcal E$, and all other labels keep their binary degrees. Thus the ternary excess is exactly the binary excess. In particular a surviving expansion with negative binary excess is impossible.

The following choices are made in advance. Split the $n$ doubled pairs of (5) into $t$ disjoint batches of sizes $m_0,\ldots,m_{t-1}$. In each step include one more batch in the active binary monomial. At step zero start with the empty monomial. At step $j$ the active old order before adding the batch is $2\sum_{i<j}m_i$. Use only the first two fresh pairs in the batch for the further list, with the rest for the main list of [the simultaneous coefficient theorem](../receiver-jets/Proof.md#2-simultaneous-coefficient-statement) in rank two, $h=3$. The prior active positions are also in the further list. The donor choices are given below. Thus the required main list size is bounded once the earlier batches have been fixed, by finiteness of the possible previous multidegrees and marks. Choose each batch large enough both for that theorem and for a separate all-marked output realizing its doubled pairs by [even coefficient surjectivity](../bounded-pieri/Proof.md#1-results). We can ensure also that $B_0$ admits the latter all-marked lift in rank three, since its order is $4n$, all its degrees are bounded by four, and $n=\sum m_j$ can be made sufficiently large. All these numbers are fixed before Lemma 3 is used.

### 6.1. The output polynomial

At the start of a step assume viability of (6) where $R_0$ is the current active monomial times all batches still to be added. The starting case is Lemma 3. Choose a tuple $P$ witnessing this viability. Use the current monomial and the next batch in the binary output of the [donor argument](../donor-staircase/Proof.md#3-the-donor-choice). Use separate all-marked binary lifts for each later batch. In **every** binary output triple insert the column $C$ at the end, giving ternary output brackets of size four. Take $\mathcal E$ of this entire polynomial and multiply by the separate all-marked lift of $B_0$. Add private sets for the current tuple and a sufficient ordinary reserve of $Q$ as in Section 2. These last sets are outside (6).

We verify the coefficient calculation before any transfers. Use the [output rule](../bounded-pieri/Proof.md#7-three-disjoint-sets) with a new first row of coordinates $X_i$. The receiver supplies its full exponent and all other exponents are at most one.

* A hit in the base set of $B_0$ leaves the base lift with $4n$ old brackets on at most $4n-1$ positions. This is an additional private factor and is excluded. For this argument distribute the marks among the base lift and the remaining polynomial first. Overlap with the remaining multipliers does not affect vanishing.
* Otherwise all base positions have to be marked by the base lift. No additional mark can be taken there. Consequently $X_C=\sum_j\tau_j X_{c_j}$ can be set to zero in the other factors. With $w_i=(X_i,v_i)$ and $v_i$ a ternary column, the identity
$$
 [w_i\,w_j\,w_l\,(0,C)]
      = X_i[C\,v_j\,v_l]-X_j[C\,v_i\,v_l]+X_l[C\,v_i\,v_j]            \tag{7}
$$
  follows by expansion. Thus all binary coefficient identities apply. For nonzero $C$ the brackets on the right are binary brackets on the quotient by its span, with induced area form. The identities hold polynomially before extracting $\mathcal E$. Every term after extraction uses the same individual degrees at the $c_j$, so the orientation sign at fixed receiver and marks is common.
* A hit in a later batch of order $e$ leaves at most $e-1$ positions there. Combine that batch with $B_0$. For each distribution of powers in $\mathcal E$ they use at most $4n+e-1$ labels in order $4n+e$. Indeed all anchor labels $c_j$ already belong to $B_0$. This is again excluded. If unhit, every later batch supplies its doubled pairs **inside the same coefficient**.

The private sets work exactly as in the donor argument. At a hit in such a set use the replacement tuple. At every surviving receiver we can therefore apply the binary coefficient theorem and expand into binary monomials before extracting $\mathcal E$. The later batches remain attached in (6), so the induction preserves their joint dependence on $C$.

### 6.2. Counting binary singletons

Use $s$ for the excess of the current binary monomial, $H_2$ for the number of binary degrees above two, and $n_1$ for its singletons. Adding the unused doubles changes none of them. The binary degree sum gives
$$
                  n_1=2s+\sum_{d_i>2}(d_i-2)\ \ge\ 2s+H_2 .         \tag{8}
$$

At step zero take three fresh degree-two donors. At all subsequent steps we will have $s=1$ and at least three singletons. Use three of those singletons and one fresh degree-two donor. In both cases the number of donors is $s+3$ and the two highest donor degrees are at least two and one respectively. All other active positions are initially marked.

Some competing binary monomial, with the later batches retained as in (6), must give a viable ternary polynomial. Indeed there are only finitely many competing expressions, so otherwise they vanish with a sufficiently large ordinary reserve. At the target, the total old ternary order $K$ includes the private and reserve sets. With $D=b-K$ the unmarked slots outside all sets number $D-1-s$ and have slot degree $D$. Every base slot is marked. The donors have slot degrees $D+d_i$ with their binary degrees $d_i$. Transfer from the outside slots and then the donors in increasing degree. The receiver ends at degree $D+2$ and every step is strict. The factorial norm argument in [the donor proof](../donor-staircase/Proof.md#3-the-donor-choice) gives injectivity. This contradicts viability of the current polynomial.

For a viable alternative use the binary rules from that proof, justified here by (7). Each step increases $H_2$ by at least one. Internally $s'\le s$ and externally $s'=s+1-x$ where $x$ counts marked singleton donors. At the first step $s'\le1$. At any later step an external receiver requires at least three donor marks, hence $x\ge2$, again giving $s'\le1$. Negative excess is excluded. Excess zero would give a balanced polynomial of even order $6n$ with a singleton by (8), excluded by the private maximum. Thus $s'=1$, and (8) gives at least three singletons as required.

After $31$ steps a viable (6) has excess one and at least $33$ singleton labels, all outside the base. Expanding it gives a viable ternary monomial of the same multidegree, contradicting (1). This rules out repetition of any nonregular balanced $Q$. Together with Part I and the four-label theorem this proves Theorem 1. $\square$

## 7. Consequence on fresh labels

There is a bounded-order nonzero test $B$ on $F$ such that any further nonempty product on fresh labels acting nontrivially on $BF$ uses strictly more labels than factors in **every** nonempty subcollection. Indeed apply [fixed-row equivariant Noetherianity](../bounded-pieri/Proof.md#6-a-finite-list-of-hall-violations) to the monomials of nonpositive excess. Their disjoint multiplicity is bounded by Theorem 1 and the row-kernel theorem for negative excess. As in [the uniform singleton reduction](../singleton-blocks/Proof.md#8-passing-to-arbitrary-sizes), fix a maximal disjoint nonvanishing tuple from a finite generating sublist up to relabeling, and take its product as $B$. Include the empty choice if necessary. The bound is unconditional within the stated sequence of ordinary failures for all sufficiently large $a$.

This result does not bound the total number of additional brackets. The remaining problem includes products of positive excess on fresh labels.
