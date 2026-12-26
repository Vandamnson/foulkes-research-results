# Negative roots when the smallest size has two extra copies

This note gives the symmetry count used in [the comparison](Proof.md). Fix $m\ge1$, $h=m+2$, $k\ge h+1$. A unit vector on the exterior powers of $\mathbb C^k$ of sizes $m,m+2,\ldots$ has coefficients in auxiliary spaces on which the connected compact stabilizer acts by scalars in each size. We work with the stabilizer in the product of the row and auxiliary groups. All special unitary row changes fixing the vector with identity on the auxiliary spaces are allowed. Assume that the row Lie algebra projection of the stabilizer is injective. At least one supported size is at least $h$. Call size $m$ low and all larger allowed sizes high.

Use a maximal torus of the stabilizer and a row eigenbasis diagonalizing the row moment in its weight spaces. Assume that every position occurs in some supported subset and is absent from another. All supported sets have value zero on a Hermitian test direction, with values on subsets of the form
$$
                         w(A)=b_*+\sum_{i\in A}x_i ,
$$
where $x_i-x_j$ is the value on the elementary row matrix $E_{ij}$. Write $D_0,D_+$ for the numbers of negative low and high subsets. Let $n$ count the negative roots of the stabilizer. Assume $D_0+D_+>0$.

**Lemma.** We have
$$
                             n\le 2D_0+4D_+ .                               \tag{R}
$$
If $D_+=0$ and $n=2D_0$, then $h=3$ and there is just one supported high subset. If also the low coefficient space used by the vector is a line, then $k=4$ and the two supported subsets are complementary.

## 1. Which replacements can be detected

Partition the positions into classes of identical membership on the entire support. A subset *splits* a class if it contains some but not all of it. Let $e_C$ be the number of unordered pairs with distinct $x_i$ in a class $C$.

As in [the elementary root count](../two-sided-window/Roots.md#1-replacement-and-membership-classes), each negative root can be counted in one of two ways.

* If an elementary entry of its matrix acts nontrivially on the vector, choose a nonzero coordinate of that action. This gives a negative subset by a single replacement. We call this a detected root. At most one detected root can use any one subset since the full torus character is fixed across the auxiliary space in that size.
* Otherwise each contributing entry $E_{ij}$ kills the vector, so every support containing $j$ contains $i$. The diagonal moment then has $N_{ii}\ge N_{jj}$. The root matrix $B$ and its adjoint kill the vector (the scalar auxiliary action has no roots). Taking the expectation of $[B,B^*]$ gives $\sum|B_{ij}|^2(N_{ii}-N_{jj})=0$. Each contributing pair therefore has identical membership. These roots are bounded by $\sum_C e_C$, since a single unequal pair fixes the negative orientation and character.

We need two restrictions on detected roots.

**Claim.** A detected subset cannot split a class of size at least three. If it splits a class of size two it must split a second class of size two.

For a class $C$ of size at least two the row special unitary group on $C$ fixes the vector, since its supports use the whole class or none of it. The diagonal traceless torus on $C$ belongs to the chosen maximal torus by commutation and maximality. Accordingly the character of an entry with exactly one index in $C$ restricts to a signed coordinate on this smaller torus. It differs from the trivial character and all differences of two coordinates there. For $|C|\ge3$ it also specifies the index in $C$ and the orientation. A detected subset splitting $C$ must arise from a crossing entry.

For $|C|\ge3$, the entire root matrix is therefore of the form $e_i w^*$ or $w e_i^*$ for a torus eigenvector $w$ outside $C$. Its commutator with the adjoint is diagonal in our basis, since it belongs to the complexified stabilizer and centralizes the maximal torus. It follows that $ww^*$ is diagonal, so the root matrix has only one entry. That entry kills the vector and cannot detect the root.

For $C=\{i,j\}$, opposite signed coordinates coincide on the smaller torus. Up to naming $i,j$, the root matrix must have the form
$$
                           B=e_i w^*+w' e_j^*
$$
for torus eigenvectors outside $C$. Both terms must be nonzero by the preceding one-entry argument. Put $W=\operatorname{span}(w,w')$. In each size write the vector as
$$
                          v_0+e_i\wedge e_j\wedge v_2
$$
with exterior factors of $v_0,v_2$ outside $C$, allowing zero components. The equations for $B,B^*$ say up to signs that
$$
                  \iota_{w^*}v_0=w'\wedge v_2,\qquad
                  \iota_{(w')^*}v_0=w\wedge v_2 .                          \tag{4}
$$
If $\dim W=1$, the two sides have disjoint degrees in $W$, so both vanish. The vector uses that line exactly when it uses $C$. The special unitary group on the resulting three-plane fixes the vector. The diagonal changes on $e_i,e_j$ and the line $W$ with trace zero commute with the maximal torus, so lie in it. This forces $W$ to be a coordinate line, contrary to the class size.

If $\dim W=2$, the terms of degree zero in $W$ on the left of (4) show that $v_0$ has no term of degree one in $W$, since the two contraction functionals span its dual. The terms of degree two on the right similarly show that $v_2$ has no term of degree one there. Thus the special unitary group of $W$ fixes the vector. Take an orthogonal torus eigenbasis in $W$. The traceless diagonal direction with eigenvalues $1,-1$ on that basis and zero elsewhere commutes with the torus and belongs to it. The two lines are therefore coordinate lines. These coordinates have identical membership, and the replacement splits their class too. A larger class has just been excluded. This proves the claim.

## 2. Classes of at least three positions

We distribute $e_C$ units for each nonconstant class, meaning $e_C>0$, among negative subsets. Each output used for a class will split that class and at most one other. We may use fractional amounts.

Let $u=|C|\ge3$. Choose supports $P,Q$ containing and omitting $C$ respectively. Prefer any choice with $|P|\le |Q|$ if one exists.

**Exchanges.** For $|P|\le|Q|$ we have $|Q\setminus P|\ge u$. For each $i\in C$, $s\in Q\setminus P$ with unequal values, exchange $i$ for $s$ in $P$ when $x_i>x_s$, or $s$ for $i$ in $Q$ otherwise. The negative outputs are distinct, since they retain $u-1$ or one positions of $C$, and a single swap specifies both letters given its starting set. If $M$ is the largest multiplicity of one value in $C$, the number of outputs is at least
$$
                     u(u-M)> M(u-M)+\binom{u-M}2\ge e_C .
$$
Distribute equally, using less than one unit per output. No detected root can use any of these sets by Section 1.

**Deletions and additions.** Otherwise $|P|>|Q|$. Delete each positive-sum pair of $C$ from $P$ and add each negative-sum pair to $Q$. All resulting sets are allowed since $|P|\ge m+2$. Each splits only $C$. If $A$ counts nonzero-sum pairs, then $e_C\le2A$ by the [pair inequality](../consecutive-window/Geometry.md#2-a-sharper-charge-at-the-smallest-size). Divide $e_C$ equally over these $A$ operations. The cost per low output is at most two as additions are high. Per high output it is at most four, since within each procedure the outputs are distinct. No other class or detected root can use any of these outputs.

## 3. Classes of two positions

Let $C=\{i,j\}$ with $x_i<x_j$, so $e_C=1$. We specify a distribution with the following alternatives.

1. Use a single negative high set splitting $C$ and at most one other class.
2. Divide equally over at least three distinct negative low sets splitting $C$ and at most one other class.
3. Use one negative low set splitting only $C$.

For the rest of this section suppose alternative 1 is unavailable. Write $P,Q$ for any supported sets containing and omitting $C$.

If $|P|\le|Q|$ use exchanges with $s\in Q\setminus P$ as in Section 2. For each $s$ there is at least one unequal pair and hence one negative set. This is impossible with both sets high. If $P$ is low and $Q$ high, at least four such positions occur and all negative exchanges start at $P$, giving alternative 2. If both are low and $|P\setminus Q|\ge3$, there are at least three distinct outputs. Indeed one exchange from each set could meet only if $|P\setminus Q|\le2$.

If $|P|>|Q|$ and $|P|\ge h+2$, the sets must agree outside $C$. Indeed $|P|-|Q|\ge2$ by parity, so any disagreement outside $C$ forces some $s\in P\setminus(Q\cup C)$. Delete $j,s$ from $P$ or add $i,s$ to $Q$. Both operations give high sets and the changes sum to $x_i-x_j<0$, again impossible.

Consequently, if a high $Q$ exists and we have not already used alternative 2, all $P$ are high and equal to $Q\cup C$. Every other omitting support must then equal this $Q$ by the same arguments. This contradicts variation outside $C$. Hence we can assume every high set contains $C$, and all $Q$ are low. Every high $P$ has size $h$ by the preceding paragraph.

For these $P,Q$ put $r=|Q\setminus P|=|P\setminus(Q\cup C)|$. For $s\in Q\setminus P$ we have $x_s\ge x_j$, by the high exchange from $P$. Thus exchanging $s$ for $i$ in $Q$ gives a negative low set. For $s\in P\setminus(Q\cup C)$ we have $x_s+x_i\ge0$ by high addition to $Q$. Thus deleting $s,j$ from $P$ gives a negative low set.

* If $r\ge2$, the two lists of $r$ low sets are disjoint, since the exchanges from $Q$ retain at least one element outside $P$. This gives alternative 2.
* If $r=1$, each outside difference is a singleton class since both supports are unions of classes. The output splits only $C$, giving alternative 3.
* If $r=0$ for every such choice, the high $P$ and low omitting $Q=P\setminus C$ are each unique. Since $k>h$, an outside position must occur in some further support. It must be a low set $P'$ containing $C$ with $|P'\setminus Q|\ge3$. Use the low exchanges above, giving alternative 2.

This establishes the alternatives. A low set used in alternative 3 cannot receive a detected root by Section 1 and cannot receive another class contribution. In alternative 2 each low set gets at most $1/3$ from this class. If it splits two classes of size two it can receive one detected root and at most $2/3$ from classes. If it splits a larger class, detection is impossible and the other class could only be using exchanges with charge less than one. Thus **every low set used by a two-element class has total charge strictly below two**.

## 4. Strictness and the exceptional support

The preceding distributions prove (R). A high set used in Section 2 for deletions or additions takes at most four and is used only there. Any other high set takes at most one from each of two classes plus at most one detected root. A low set takes at most two, and only the deletions of Section 2 could use its full capacity. Indeed two exchange charges from larger classes are each strictly less than one and forbid detection.

Suppose $D_+=0$ and $n=2D_0$. Then $D_0>0$. Every negative low set must be used at full capacity by deletions, and no nonconstant class can use exchanges or the two-position procedure. Every high support has size $h$. Indeed a larger support could undergo any two flips while staying high. All such changes would be nonnegative, so by decomposing any even set of flips into pairs it would minimize over the entire parity class, a contradiction.

For a nonconstant class $C$ using deletions, all containing supports must be high and all omitting supports low by the preferred choice in Section 2. No pair in $C$ has negative sum by addition to an omitting support, and $e_C=2A$ by equality. This forces three values
$$
                              -p,p,p,\qquad p>0.                              \tag{5}
$$
Indeed for nonnegative entries $e_C\le A$. Otherwise there is only one negative entry $-p$, the others at least $p$, and $\binom{u-1}2\le A\le u-1$ since $e_C\le A+u-1$. For $u=4$ equality forces the three positive values all equal to $p$, giving $e_C=3<6$. For $u=3$ the only possibility is (5), because a larger positive value would give $2A\ge4>3$.

Choose a high support $P$ containing $C$. Every position $s\in P\setminus C$ has $x_s\le-p$. Otherwise deleting it and a positive member of $C$ gives a negative low set retaining two members of $C$. This cannot be a full-capacity deletion from any class. Such a deletion splits just its own three-element class and retains only one member there.

In fact no such $s$ exists. All high supports contain $C$ and have size $h$. Every position outside $P$ has value at least $p$, by exchanging with a positive member of $C$ in $P$. Hence no other high support can omit $s$, since it would have to replace one or more values at most $-p$ by values at least $p$. A low support omitting $s$ would omit also the negative member of $C$, so adding both to it gives a negative high set. Both conclusions contradict variation. Thus $P=C$, $h=3$, and this is the unique supported high set.

Now $m=1$. If the low coefficients use just a line, their row moment has rank one. The unique high support gives a diagonal row moment in this basis, so the low moment is diagonal as well. There is only one supported singleton and it is disjoint from $C$. Variation gives $k=4$. This proves the lemma. $\square$
