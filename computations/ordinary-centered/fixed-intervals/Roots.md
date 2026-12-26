# The root count with a decomposable lowest component

This is the symmetry estimate for [the comparison](Proof.md). Fix $m\ge3$, $h=m+2$, $k\ge m+4$. On $U=\mathbb C^k$ take a nonzero vector on exterior powers of sizes $m,h,h+2,\ldots\le k$, with each component tensored with a fixed auxiliary vector. Call $m$ low and the other sizes high. The low component is a nonzero decomposable vector, and at least one high component occurs. Assume that the unit vector's row moment satisfies $0<N<I$.

Use the connected compact stabilizer in the row and auxiliary groups, as in [the earlier root count](../two-short/Roots.md). Its auxiliary action is scalar on each auxiliary space, its Lie algebra projects injectively to the row algebra and all special unitary row transformations fixing the vector are allowed. For a Hermitian direction in a maximal torus the values on subsets and row entries are respectively
$$
              w(S)=\sum_{i\in S}x_i-p_*,\qquad x_i-x_j\quad(E_{ij}).
$$
On supported subsets $w=0$. Call a subset negative if $w<0$. Count only the allowed sizes. Assume some subset is negative.

**Lemma.** The number $n$ of negative roots of the stabilizer satisfies
$$
                     n<\sum_{S\ {\rm negative}} (|S|-m+1).                 \tag{R}
$$
In particular a negative low subset contributes only one to the bound.

## 1. Coordinates and the roots with varying membership at high sizes

The low plane is invariant. Write $P$ for its $m$ indices in an orthonormal torus basis adapted to that plane and its orthogonal complement. Thus $P$ is the unique low support. Diagonalize the compressions of $N$ to the two blocks within the torus weight spaces. This is possible since $N$ commutes with the stabilizer. We need no assertion that $N$ preserves the low plane. Every index belongs to some support and is absent from another, by the strict moment inequalities.

Use classes of identical membership on all supports and write $e_C$ for the number of unordered pairs in $C$ with unequal values. Each class is within a single block. There are two possible classes constant on the high supports,
$$
       A=\bigcap_{Q\ {\rm high\ support}} Q,\qquad
       B=P\setminus\bigcup_{Q\ {\rm high\ support}} Q .
$$
Indeed $A\subset P^c$ and all indices outside the high union belong to $P$. Empty classes contribute zero. Call the other classes varying.

Here are the rules from the [replacement argument](../two-short/Roots.md#1-which-replacements-can-be-detected). A subset splits a class if it contains some but not all of its indices.

1. If a root matrix has a contributing elementary entry acting nontrivially on the vector, assign the root to a negative subset resulting from such a replacement. It is high, because entries preserve the two blocks. Distinct roots have distinct full torus characters, so there is at most one such assignment per subset. Call this a detection.
2. All remaining roots number at most $\sum_C e_C$. Indeed for their matrices $D$ each contributing entry $E_{ij}$ kills the vector, forcing $N_{ii}\ge N_{jj}$ by membership. The expectation of $[D,D^*]$ is $\sum |D_{ij}|^2(N_{ii}-N_{jj})=0$, since the two compressions are diagonal and $D$ is block diagonal. This gives identical membership, and an unequal pair determines the orientation and full character.
3. A detection splitting two classes must exchange indices in the same block. Also a detection cannot split a class $C$ of size at least three. Indeed the special unitary group on $C$ fixes every support, so its diagonal traceless torus is in the chosen maximal torus by commutation and maximality. The character of a crossing entry restricts there to a signed coordinate. For $|C|\ge3$ this specifies both the index and orientation and differs from zero and all internal differences. Hence a root matrix effecting this detection would have the form $e_i w^*$ or $w e_i^*$ with $w$ outside $C$. Its commutator with its adjoint belongs to the complexified stabilizer and centralizes the maximal torus, hence is diagonal. Thus $ww^*$ is diagonal, so the root matrix is a single entry. That entry kills the vector and cannot detect.
4. Every detected subset contains $A$ and avoids $B$. We give the basis detail for this assertion next.

To specify that choice, the common factor space consists of vectors $u$ with $u\wedge v_i=0$ for every high component $v_i$, and the missing space consists of vectors with $\iota_{u^*}v_i=0$ for each. These are the eigenvalue one and zero spaces of the normalized high row moment. In an adapted basis it is enough to use their intersections with the two blocks. Within each block those intersections are exactly the extremal eigenspaces of the compression of the normalized high moment, by positivity of that matrix and its complement. The compression differs from a positive multiple of the corresponding compression of $N$ by a scalar. Our basis therefore diagonalizes those intersections. They are invariant under the stabilizer, so its matrices preserve the coordinate spaces of $A,B$.

We assign the varying $e_C$ using high supports only. In the following counts, the capacity of each negative subset is $|S|-m+1$. Fractions of a unit may be assigned.

* Take high supports $R,T$ containing and omitting $C$. If $|R|\le |T|$ is possible, use such a choice. For $i\in C$ and $j\in T\setminus R$ with unequal values exchange the larger for the smaller in the appropriate support. All outputs are high and negative. For $u=|C|\ge3$ they are distinct, since they retain one or $u-1$ members in the two constructions. There are at least $u(u-M)$ of them where $M$ is the largest multiplicity of one value in $C$, and $e_C\le\binom u2-\binom M2<u(u-M)$ if $e_C>0$. Assign equally over the outputs. For $u=2$ with unequal values one output suffices.
* Otherwise $|R|\ge |T|+2$. For $u\ge3$ delete positive-sum pairs of $C$ from $R$ and add negative-sum pairs to $T$. All outputs are high and split only $C$. By the [pair inequality](../consecutive-window/Geometry.md#2-a-sharper-charge-at-the-smallest-size) the number of unequal pairs is at most twice the number of nonzero-sum pairs. Assign equally over the operations. Coincidence between the two lists requires $u=4$ and $R=T\cup C$, giving at most four units per output of size $|T|+2\ge m+4$. Otherwise the cost per output is at most two.
* In this second size order with $u=2$, write $C=\{i,j\}$ with $x_i<x_j$. If possible take $s\in R\setminus(T\cup C)$. Deleting $j,s$ from $R$ or adding $i,s$ to $T$ gives a negative high set since the changes sum to $x_i-x_j$. Use one unit there. If impossible for every choice, the only high supports are $T$ and $R=T\cup C$. We handle this case in Section 3.

Zero counts require no operations. All assignments so far include $A$ and avoid $B$. An internal pair operation for $u\ge3$ precludes detection and any other class assignment on its output. Other class assignments split at most two classes and cost at most one from each, plus at most one detection. Thus every high subset has received at most its capacity. **Every negative subset of size at least $m+4$ still has at least one unit available.** At size $h$ saturation requires two classes of size two and a detection, with both split classes in the same block.

## 2. Exchanges with the low support

For a high support $Q$ put
$$
                  I=Q\setminus P,\qquad J=P\setminus Q,\qquad
                  |I|=|J|+|Q|-m,\qquad x(I)=x(J),
$$
where $x$ of a set denotes its sum. Then $I\supseteq A$, $J\supseteq B$. Each unequal pair $i\in I,j\in J$ gives a negative subset,
$$
             P-j+i\quad(x_i<x_j),\qquad Q-i+j\quad(x_i>x_j).
$$
For this $Q$ all these outputs are distinct. Each has at least one unit left after Section 1. This is immediate at low sizes and above $h$. At $h$ saturation would require splitting two classes in the same block, impossible for an exchange across the blocks from $Q$, which is a union of whole classes.

First suppose $e_A=e_B=0$ and the postponed case of Section 1 does not occur. Some such unequal comparison must exist. Otherwise for every $Q$ with $J\ne\varnothing$ all values on $I,J$ are equal and hence zero by their sums and different sizes. Every member of $P$ is omitted somewhere, so all its values are zero. If a value outside $P$ is negative, exchanging it into $P$ gives an unused negative low subset, already proving strictness. If all are nonnegative, every one is zero by the support sums and variation. This contradicts the existence of a negative subset. Thus in all cases the bound is strict. In the rest of the proof assume $e_A+e_B>0$ or the postponed case occurs.

## 3. A supported size above the first high size

Suppose some high support $Q$ has size at least $m+4$. Use one with $J\ne\varnothing$ if possible.

For $B$ nonconstant in value, take all the comparisons of Section 2 between $B$ and $I$. They give strictly more than $e_B$ outputs since $|I|\ge |B|+4$, by the same largest-multiplicity count. All high outputs here meet $B$. Spread $e_B$ equally over them and the low outputs of these comparisons.

For $A$ with $e_A>0$ proceed as follows.

* If $|A|\ge3$, delete positive-sum pairs of $A$ from $Q$ and add negative-sum pairs to $P$. These outputs are high and split $A$, hence have their full capacity. They avoid $B$ on the deletion side and contain $B$ on the addition side, but additions have size $h$ whereas the high outputs used for $B$ have size $|Q|>h$. Thus there is no overlap. The pair inequality gives cost at most two per output, strictly below capacity, unless $|A|=4$ and $Q=P\cup A$. In that exceptional configuration $B$ is empty. By the preferred choice of $Q$, every support omitting any member of $P$ must have size $h$. Such a support contains $A$ and so omits at least two members of $P$. Use Section 4 below for $A,B$ instead.
* If $A=\{i,j\}$ with $x_i<x_j$, choose $s\in I\setminus A$, possible since $|I|\ge4$. Use one negative set among $Q-\{j,s\}$ and $P\cup\{i,s\}$. It splits $A$, avoids the outputs used for $B$ by size and has capacity at least three.

This proves strictness unless we still owe the postponed count. In that case the high supports are exactly $T$ and $Q=T\cup C$, $C=\{i,j\}$, $x_i<x_j$. Here $A=T$, $B=P\setminus C$, $|A|\ge h$, and every position outside $A\cup C$ belongs to $B$ by variation. We have
$$
                   x_i=-x_j<0,\qquad x(A)=x(B),\qquad |A|>|B| .
$$
If some $s\in A$ has $x_s>-x_j$, delete $j,s$ from $Q$. The negative high result splits $C$ and $A$. It cannot coincide with an internal operation on $A$ or a high comparison for $B$. No varying count has been used and no detection is possible since each supported size has a unique subset. This leaves strict room after assigning one unit. Otherwise $x(B)=x(A)<0$ and there is $s\in B$ with $x_s<x_j$. Exchange $j$ for $s$ in $Q$. This negative high result has size at least $m+4$ and can only have received part of one unit from $B$. A further unit still gives strictness.

## 4. A first high support omitting at least two low positions

Suppose $Q$ is a high support of size $h$ with $r=|J|\ge2$, using the notation of Section 2. Here $e_A+e_B>0$. This section applies whether or not higher supports also occur. It pays both counts directly from the capacities remaining after Section 1.

Let $d$ be the number of unequal pairs across $I,J$, and $e_I,e_J$ the internal counts. For each occurring value $t$ write $a_t,b_t$ for its multiplicity on $I,J$ respectively. Since $|I|=r+2$ and $|J|=r$,
$$
          d-e_I-e_J=\frac{\sum_t(a_t-b_t)^2-4}{2}\ge-1 .
$$
The inequality follows from integrality and $\sum_t(a_t-b_t)=2$. The exchanges supply at least $d$ units by Section 2. We need strictly more than $e_A+e_B\le e_I+e_J$.

If the values on $I$ are constant, say $t$, then $e_I=0$. Each of the $r-b_t$ other entries in $J$ gives $r+2$ unequal comparisons and at most $r-1$ internal pairs. This suffices since $e_B>0$. Otherwise, among the at least four entries of $I$ there are at least two pairs of nonzero sum. Indeed choose two unequal entries. Each other entry has nonzero sum with at least one of them.

For every such positive-sum pair delete it from $Q$. These negative low subsets still omit $r\ge2$ members of $P$, so are disjoint from the low exchanges. For every such negative-sum pair add it to $P$. These negative high subsets contain all of $P$, whereas the high exchanges still miss $r-1$ positions. They each have an available unit. If $B$ is nonempty they were unused in Section 1. Otherwise $|A|\ge2$, so they either fail to contain $A$ or equal $P\cup A$. The latter subset is a union of whole classes, so it received no varying class assignment. In all cases the outputs are distinct. The two additional units give the strict bound.

## 5. The remaining first high supports

Only size $h$ is supported above $m$ and every high support omits at most one member of $P$. Since each member is omitted somewhere, $|B|\le1$. We can assume $e_A>0$. We have $|A|\le3$ since each high support uses at most three positions outside $P$. Equality would force $P\cup A$ to contain all supports, impossible at $k\ge m+4$. Thus $A$ is a pair of unequal values.

For every $j\in P$ use a support omitting $j$ and an unequal comparison with some $i\in A$. A high result splits $A$ and provides three unused units, sufficient for strictness. Otherwise we have at least $m$ distinct negative low subsets, also sufficient. This proves (R). $\square$
