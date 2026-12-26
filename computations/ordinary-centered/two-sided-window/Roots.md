# Counting roots without going below the supported sizes

Use [the setup of the regularity proof](Moments.md#2-negative-subsets). Let $\mathcal A$ be the family of supported subsets of the $k$ row positions. It varies in every position, has one parity and every member has value zero for
$$
                      w(B)=cz+\sum_{i\in B}x_i,\qquad x_i=y_i+z.
$$
Suppose $k\ge3$. Put $m=\min_{B\in\mathcal A}|B|$, and let $D$ count negative subsets of the given parity having size **at least $m$**.

**Lemma.** If the connected compact stabilizer has scalar core and its Lie algebra embeds in the row algebra, then the number $n$ of roots negative on the test direction satisfies $n\le4D$.

## 1. Replacement and membership classes

Use the maximal torus and row basis of [the regularity proof](Moments.md). The complex root spaces are one-dimensional and inject into the row algebra. Their core actions vanish since the core action is scalar. For each negative root the elementary entries $E_{ij}$ of a nonzero root operator $B$ have $x_i<x_j$ and the full character of the root.

If some contributing $E_{ij}$ acts nontrivially on the vector $v$, choose a nonzero exterior coordinate in $E_{ij}v$. It has the root character under the full torus. This follows because $v$ is fixed and all core monomials of one degree have the same torus character, including the determinant twist. That coordinate comes from one replacement on a supported subset. It is negative, has size at least $m$ and can account for at most one root, by distinct characters.

For each remaining root, every contributing $E_{ij}$ kills $v$. Membership of $j$ in a supported set then forces membership of $i$, since replacement on sets containing just $j$ of the two positions is injective. Hence $N_{ii}\ge N_{jj}$ on the diagonal row moment. As $B,B^*$ both kill $v$,
$$
                   0=\langle v,[B,B^*]v\rangle
                           =\sum_{ij}|B_{ij}|^2(N_{ii}-N_{jj}).
$$
Every contributing pair therefore has identical membership in all supported sets. This is the [commutator argument](../odd-support/Geometry.md#3-counting-the-symmetries).

Partition positions into classes of identical membership. Supported sets are unions of classes. Assign each remaining root to one of its contributing pairs. Each unordered pair can be assigned at most once, since its direction and full character are determined. It suffices to bound the number of unequal-value pairs in each class.

## 2. Exchanging with outside positions

Fix a class $C$ of size $u\ge2$ with unequal values. Choose supported sets $P,Q$ containing and omitting $C$ respectively. If $u=2$ take them differing at an outside position as well. Such a choice exists since otherwise all outside memberships would be constant.

Suppose $|P|\le |Q|$. There are at least $u$ positions $s\in Q\setminus P$, all outside the class. For each such $s$ and $i\in C$ we can obtain negative sets as follows.

* If $x_i>x_s$, exchange $i$ for $s$ in $P$.
* If $x_i<x_s$, exchange $s$ for $i$ in $Q$.

Both exchanges preserve size. The resulting sets split $C$ and at most one other class. For $u\ge3$ the two constructions retain $u-1$ or one positions of $C$ respectively, so all outputs for this class are distinct. If $M$ is the largest multiplicity of any value in $C$, there are at least $u(u-M)$ outputs. There are at most $u(u-M)$ unequal pairs since each meets the complement of a fixed largest equal-value group. For $u=2$ a single output suffices and at least one is obtained.

When $|P|>|Q|$ and $u=2$, pick an outside position $s$ where the sets differ. If $s\in Q\setminus P$ the preceding exchanges work. Otherwise write $x_i<x_j$ for the class values. Delete $j,s$ from $P$ or add $i,s$ to $Q$. The changes sum to $x_i-x_j<0$, and $|P|-2\ge|Q|$ by parity. Again one negative set suffices. These procedures together use at most two charges per set, since every charged class is split and at most two classes are split.

## 3. Flipping two members of the same class

It remains to take $|P|>|Q|$ and $u\ge3$. For every pair in $C$ with positive sum of values, delete the pair from $P$. For every pair with negative sum, add it to $Q$. Again $|P|-2\ge|Q|$ ensures all sets obtained have size at least $m$. These sets split just $C$, so no other class can charge them. We use only one procedure per class.

Let $A$ be the number of nonzero-sum pairs. There are at most $3A$ unequal pairs. For each pair of opposite nonzero values, at each third position at least one incident sum with the pair is nonzero. A nonzero-sum pair is used at most $2(u-2)$ times, giving at most $2A$ opposite nonzero pairs. Unless $u=4$, the two constructions retain different numbers of positions in the class, so all $A$ outputs are distinct.

When $u=4$ at least $A/2$ distinct sets occur. Here there are at most $2A$ unequal pairs. Indeed if $A\ge3$ this follows from the total of six. Four or more zero sums among four values that are not all equal require two copies each of $x,-x$ with $x\ne0$, giving four unequal pairs. This follows by grouping the zero entries together and pairing opposite nonzero value groups. Thus the charge is at most four per output. Crucially, such an output contains exactly two positions of this class of four, so **it cannot arise by one replacement** from a union of classes.

All outputs except in this last case receive at most three charges from membership classes and at most one from Section 1. In the last case they receive at most four in total. This proves the lemma. $\square$
