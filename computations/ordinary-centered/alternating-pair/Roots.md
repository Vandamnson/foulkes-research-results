# The two-form and higher even sizes

We use the following setup in the [comparison](Proof.md). Let $U$ have dimension $k\ge5$ and let
$$
           v=\bigoplus_{i=2,4,6,\ldots\le k} v_i,\qquad v_i\in\bigwedge^i U
$$
be a unit vector with $v_2\ne0$, some higher term nonzero, and row moment $0<N<I$. Each $v_i$ may carry a fixed auxiliary unit vector. Use the connected compact stabilizer in the row and auxiliary groups. Assume it acts by scalars on each auxiliary space, has injective Lie algebra projection to the row group and allows every special unitary row transformation fixing all $v_i$. Use a maximal torus and a Hermitian direction with values
$$
                       w(S)=x(S)-p_*,\qquad x(S)=\sum_{j\in S}x_j
$$
on the subsets, and differences $x_i-x_j$ on row entries $E_{ij}$. All supported subsets have value zero. Every position varies in membership by the moment inequalities. A high set has even size at least four. Write $D_2,D_+$ for the counts of negative pairs and negative high sets. Let $n$ be the number of negative roots of the stabilizer.

**Lemma.** Suppose $D_2+D_+>0$. For $k\ge6$,
$$
                            n<D_2+\sum_{S\ {\rm high},\ w(S)<0}(|S|-1) .                                   \tag{R}
$$
For $k=5$ assume in addition that the masses at two and four are both $1/2$. Then (R) holds unless the decreasing row spectrum $\tau$ satisfies
$$
                       \tau_1=\tau_2,\qquad\tau_2=\tau_3,\qquad\text{or}\qquad\tau_3=\tau_4 .
$$

We give the high-set argument here. The [second part](Planes.md) proves the lemma when the only high term is a decomposable four-vector, when there is also a volume term in dimension six, and when no high set is negative. These cases will be set aside throughout this note. In particular, when all high terms are in size four, no three positions occur in every high support. Otherwise the four-vector is decomposable.

## 1. Detection

Choose a unitary torus basis diagonalizing $N$. Use classes of identical membership on the entire support. A set splits a class if it contains some members and omits others. Let $e_C$ be the number of unequal-value pairs internal to $C$.

Use the [replacement and membership argument](../two-short/Roots.md#1-which-replacements-can-be-detected). If some contributing entry of a root matrix acts nontrivially on a supported summand, assign this root to a negative subset obtained by that one replacement. **Prefer a high set whenever possible.** The full torus character permits at most one such detected root per subset. All other negative roots number at most $\sum_C e_C$ by the commutator with the adjoint. A detected set cannot split any class of size at least three. If it splits a two-member class it splits a second two-member class.

We need one consequence of that last assertion. If a negative pair splitting a class $C$ detects a root assigned at size two, then the second class $D$ has **identical high membership** to $C$. Indeed the crossing matrix in the cited argument has the form
$$
                       e_i w^*+w' e_j^*,\qquad C=\{i,j\},
$$
with nonzero $w,w'$ supported on $D$. Since no entry detects at a high size, high supports containing $C$ must contain $D$ and conversely. This uses the two orientations separately. In particular a pair meeting $C$ and an index whose high membership differs from that of $C$ cannot detect at size two.

## 2. Distributing the class counts

For $e_C>0$ let $u=|C|\ge2$. We distribute $e_C$ units over negative sets, each splitting $C$ and at most one other class. Take supports $P,Q$ containing and omitting $C$ respectively.

**High exchanges.** If $4\le|P|\le|Q|$ use the [equal or increasing size count](../singleton/Roots.md#2-counting-unequal-pairs). The identical proof works at even sizes. Exchange $i\in C$ with $s\in Q\setminus P$ in the direction giving a negative set. Use at most one unit per high output for $u=2$ and strictly less than one per output for $u\ge3$.

**A containing support of size at least six.** For $u\ge3$ we may always take a supported low pair $Q$, which necessarily omits $C$. Delete positive-sum pairs of $C$ from $P$ and add negative-sum pairs to $Q$. This gives only high outputs splitting just $C$. They are distinct except possibly for $u=4$ and $P=Q\cup C$. In that configuration take a different containing support of size at least six or a different omitting support, including a high one, if possible. Either change avoids the coincidence. If neither change is possible, the supports are $P,Q$ and possibly $C$ itself. Variation forces $C$ to occur so as to omit both letters of $Q$, and $k=6$. This is the four-vector and volume case set aside above. Thus the [pair inequality](../consecutive-window/Geometry.md#2-a-sharper-charge-at-the-smallest-size) gives at most two units per high output.

For $u=2$ write $C=\{i,j\}$ with $x_i<x_j$. If there is an outside difference between $P$ and $Q$ use a single negative high output. When $s\in Q\setminus P$ and $Q$ is high, exchange with a member of $C$ of different value. When $s\in P\setminus(Q\cup C)$ delete $j,s$ from $P$ or add $i,s$ to $Q$, whose changes sum to $x_i-x_j<0$. These choices cover a low $Q$ since $|P|\ge6$.

If no such choice exists then $P=Q\cup C$ for all these choices. The containing support of size at least six and the omitting support are unique, with the latter high. Every low support is $C$, and a containing support of size four would have allowed a high exchange. Thus the supports are $C,Q,Q\cup C$. Here $x(C)=0$ by the two high values and $p_*=0$ by the low pair. We have $x(Q)=0$, so choose $s\in Q$ with $x_s\ge0$. Deleting $j,s$ from $P$ gives a negative high set, using one unit.

**Containing high supports all of size four.** If one exists, the absence of a high exchange means every high support contains $C$. With $u\ge3$ this forces a decomposable four-vector. For $u=2$ every high support is $C\cup R$ for a pair $R$ outside $C$. The pairs $R$ have no common member. Choose a low omitting support $Q$. For each $s\in R\setminus Q$ the deletion of $j,s$ from $C\cup R$ or addition of $i,s$ to $Q$ gives a negative set. If possible use one such high set. Otherwise the negative pairs $\{i\}\cup(R\setminus\{s\})$ take the unit equally. There are at least two distinct pairs. Indeed if both members of some $R$ lie outside $Q$ we are done. Otherwise all $R\ne Q$ would have to meet $Q$ at the same position if there were only one output. Then all $R$, including $Q$ if present, would contain this position. Each output meets $C$ and a position absent from some high support, so cannot detect at size two.

**No containing high support.** Now $C$ itself is a supported pair. Exchange with any high support $Q$. For each $s\in Q$ at least one of the two values in $C$ differs from $x_s$. Exchange in the direction giving a negative set. Use one high output if available. Otherwise distribute equally among at least four distinct negative pairs from replacing a position of $C$ with $s$. These pairs cannot detect at size two since $C$ is absent from all high supports.

## 3. Strictness when a high set is negative

Every negative pair used by a class gets strictly less than one unit in total. There is at most one contribution of at most $1/2$ from a common high pair and at most one of at most $1/4$ from an absent pair, with no detection. Other negative pairs take at most one detection each. Every negative high set takes at most three units. To attain three it must split two classes of size two with one unit from each, and detect a root. Indeed internal pair operations receive no detection and the exchanges by larger classes cost strictly less than one. These estimates give the weak form of (R).

Assume equality. Every negative high set must have size four since larger ones have capacity at least five. Choose a negative high set $T$. It splits two nonconstant two-member classes $C,D$. Each uses its entire unit there. Thus **no other negative high set can split either class**, since it too would need a full unit there. As $T$ detects, at least two contributing entries must give the same target coordinate to cancel. In fact the only possible starting sets are
$$
                        P=F\cup C,\qquad Q=F\cup D,\qquad
                        F=T\setminus(C\cup D).
$$
Both must occur, since the source and destination specify the replacement uniquely. Thus $x(C)=x(D)$, and no third class can have identical high membership to $C$ or $D$ by comparing $P,Q$. Consequently **no negative low pair splitting either class is possible**. It could neither detect at size two nor receive its full unit.

Write $c,C'$ for the smaller and larger value positions of $C$, and $d,D'$ for those of $D$. In particular $x_c+x_d<x(C)$. A low support equal to either class would make $\{c,d\}$ negative, impossible. Every low support $L$ therefore omits both classes. Each $s\in L$ satisfies $x_s\le x_c$, by exchanging it for $c$ in $L$. If $s\notin F$, exchanging $C'$ for $s$ in $P$ produces a negative high set splitting $C$ and different from $T$. Hence $L=F$, both of size two. Thus $x(F)=p_*$ and $x(C)=x(D)=0$.

We now check all high supports $R$.

* If $R$ contains $C$ and omits $D$, replacing $C'$ by $d$ gives a negative high set, which must equal $T$. Thus $R=P$. Likewise $Q$ is the unique support with the other pattern.
* If $R$ omits both classes and $s\in R\setminus F$, exchange $s$ with a member of $C$ of unequal value using $P,R$. This gives a negative high set splitting $C$ but leaving $D$ empty. Thus $R\subseteq F$, impossible by size.
* If $R$ contains both classes, delete $C',D'$. Both have positive value. The resulting negative set splits both classes. It cannot be a low pair and must therefore be $T$, giving $R=F\cup C\cup D$.

Every support now contains $F$, contrary to variation. This proves (R) in the stated cases. $\square$
