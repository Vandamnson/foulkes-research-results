# Opening the moments with exterior row factors

Companion to [the comparison](Proof.md). Work over $\mathbb C$. We give the geometry for both parities. The comparison in this directory uses odd exterior degrees.

## 1. Statement

Let $F_0$ have dimension $t\ge2$, let $F=F_0\oplus\mathbb C^g$ have dimension $f=t+g$ with $g>0$, and let $U$ have dimension $k\ge3$. Fix one parity and use all indices $0\le i\le k$ of that parity, denoted by $\mathcal I$. For $m\ge0$ and $s=m+g$ put
$$
 W_0=\bigoplus_{i\in\mathcal I}\operatorname{Sym}^{m+i}F_0\otimes\bigwedge^i U,
 \qquad
 W=\bigoplus_{i\in\mathcal I}\operatorname{Sym}^{s+i}F\otimes\bigwedge^i U .
$$
Write $P_{0i},P_i$ for the two symmetric power dimensions. Assume $s+\min\mathcal I\ge4$ and $P_i-P_{0i}\ge8$ for every $i$. Use [unnormalized moments](../moment-padding/Padding.md#1-statement) for the two unitary groups. For a unit vector the difference of the core and row traces is $m$ or $s$ respectively.

**Lemma 1.** Let a unit vector in $W_0$ have positive definite core moment $M$ and row moment $N$. Suppose the eigenvalues of $N$ are strictly between zero and one and their list $\tau$ satisfies
$$
        \sum_{i\in A}(1-\tau_i)+\sum_{i\notin A}\tau_i>1
       \quad\text{for every subset }A\subseteq\{1,\ldots,k\}
                       \text{ of the opposite parity}.              \tag{G1}
$$
Then $(M\oplus 1_g,N)$ is the moment of a vector in $W$ at which the derivative of the moment map is onto the full pair of Hermitian matrix spaces. Here $1_g$ is an identity matrix. Thus a neighborhood of this pair is attained. The eigenvalues may repeat.

## 2. Retaining the row supports

In each nonzero source component let $L_i\subseteq\bigwedge^i U$ be its support on the row side, obtained by contracting the symmetric factor against arbitrary covectors. First use the full unitary group of each $L_i$ separately. Its moment is positive definite there and $\dim L_i\le P_{0i}$. Multiply by the $g$ new variables one after another, normalizing within each summand. Up to the last step this preserves the row moments, adding a unit entry to the core each time.

At the last step use the [padding lemma](../moment-padding/Padding.md). The old degrees are at least three. This gives a vector $v$ in the space using the $L_i$ with the same padded moments and no infinitesimal unitary stabilizer for these enlarged groups except the common scalar relation. Indeed this follows by differentiating (P1) there.

Here is the extension when $\sum_i\dim L_i=1$. The only place two rows were needed in that lemma was its case of a strictly negative minimum $c$ among the old core eigenvalues of a testing direction. In the torus coordinates there, if the old form $\phi$ has at least two monomials, multiply one of them by a variable of value $c$. This gives weight $c$, above the vectors (P4) and below zero. It cannot be discarded since no nonmonomial polynomial divides a monomial. If $\phi$ is a monomial, full core support forces every variable to occur. Its connected stabilizer after compensating scalars is diagonal by unique factorization, so there is no root cost. The pure power of degree $q+1$ on a variable of minimum value has weight at most $c$ and is not divisible by $\phi$, since the old core dimension is at least two. Here $q$ is the old degree.

Regard $v$ as a vector in $W$. Its row moment for $U$ is $N$ since the full row density matrices on the exterior spaces have been preserved, with zero on $L_i^\perp$. Let $K$ be the connected compact stabilizer in $\mathrm U(F)\times\mathrm U(U)$. Each element preserves every $L_i$ in the exterior representations by the support property. By the preceding paragraphs the core action of $K$ is scalar. Its action on $U$ is faithful at the Lie algebra level since $s+i>0$ and some component is nonzero.

For a nonzero Hermitian direction $H$ of $K$, take core value $c$ and row eigenvalues $h_j$ in a weight basis of a maximal torus containing its direction. Define
$$
                 h'_j=h_j+c,\qquad w=-sc,\qquad
                 d(S)=\sum_{j\in S} h'_j-w .
$$
Let $\mathcal A$ consist of subsets of row indices whose exterior monomials have nonzero coefficients in $v$. Every $S\in\mathcal A$ has $d(S)=0$. The row moment commutes with $K$ and can be diagonalized within the torus weight spaces. In this basis averaging the incidence vectors of $\mathcal A$ with the squared coefficient norms gives $\tau$ up to permutation. Thus every index is present sometimes and absent sometimes.

There must be a set of the allowed parity with $d(S)<0$. Otherwise $\mathcal A$ consists of minimizers. If some $h'_j=0$, the zero coordinates allow the required parity and each nonzero coordinate has fixed membership in every minimizer. This forces all $h'_j=0$, then $w=0$ and $H=0$. Without zeros, the unconstrained minimizing subset consists of the negative coordinates. If of allowed parity it is unique. Otherwise every minimizing subset differs from it in exactly one position. Averaging contradicts (G1).

## 3. Counting the symmetries

Let $D$ be the number of subsets of allowed parity with $d(S)<0$. Write $n(H)$ for the number of roots of $K$ negative on $H$. We claim
$$
                              n(H)\le7D .                            \tag{G2}
$$
Distinguish roots by their full torus characters. The complex root spaces are one-dimensional and inject into $\operatorname{End}(U)$. For each negative root, the nonzero entries $i,j$ of its operator on $U$ have $h_i<h_j$ and that same character.

If some such entry satisfies $E_{ij}v\ne0$, the vector $E_{ij}v$ has the root character. A nonzero exterior coordinate in it has that character as well, since the core action is scalar on each degree. It is one of the $D$ sets. Distinct roots use different sets, accounting for at most $D$ roots.

For any remaining root, every nonzero entry of its operator $B$ has $E_{ij}v=0$. Thus every member of $\mathcal A$ containing $j$ contains $i$, so $N_{ii}\ge N_{jj}$. Both $B$ and its adjoint kill $v$ and have zero core action since they are root operators. Consequently
$$
                   0=\langle v,[B,B^*]v\rangle
                         =\sum_{i,j}|B_{ij}|^2(N_{ii}-N_{jj}) .
$$
All differences with nonzero coefficients vanish. Hence $i,j$ occur together or are both absent in every member of $\mathcal A$. Partition the indices into classes by this identical membership. For each class of size $l\ge2$ the number of remaining roots assigned there is at most the number of unordered pairs with unequal values of $h'$, since the sign orders the two entries and the entry determines its torus character. Assign each root just once.

Choose supported sets $P,Q$ containing and omitting the whole class respectively. All supported sets are unions of classes.

* If $l\ge3$, each pair with nonzero sum of its two $h'$ values gives a negative set. For positive sum delete the pair from $P$, and for negative sum add it to $Q$. Each resulting set splits just this class, and it is obtained at most twice, once in each construction. Write $A_0$ for the number of nonzero sums. Pairs of unequal values with zero sum number at most $2A_0$. Indeed for each opposite nonzero pair and each third index one of the two incident sums with that index is nonzero. Each nonzero-sum pair can serve at most $2(l-2)$ times. Thus at most $3A_0$ roots are charged to at least $A_0/2$ negative sets.
* For $l=2$ with unequal values $a<b$, choose $P,Q$ differing at an additional index $x$. This is possible since $k\ge3$ and otherwise every outside index would have constant membership across the entire family. If $x\in P\setminus Q$, deleting $x$ and the higher member from $P$ or adding $x$ and the lower member to $Q$ gives a negative set, since the two changes sum to $a-b$. If $x\in Q\setminus P$, exchange the higher member for $x$ in $P$, or exchange $x$ for the lower member in $Q$. Again the two changes sum to $a-b$. Such a set splits the class and possibly the class of $x$ too. Each set used this way can serve at most two size-two classes.

Sets used by the first construction split just one class of size at least three. Sets used for size two split at least that size-two class. These collections are disjoint. Thus the remaining roots cost at most $6D$ even allowing overlap with the sets used for the first $D$ roots. This proves (G2).

## 4. The extra symmetric coordinates

In each target symmetric power let $X_i$ be the core support of $v$ there, with $X_i=0$ for absent summands. It has dimension $\dim L_i\le P_{0i}$. The orthogonal complement $X_i^\perp$ gives at least eight copies of every exterior weight. Row derivatives of $v$ have core factors in $X_i$. Core derivatives have torus character zero since $v$ is fixed and the core action of $K$ is scalar. It follows that all the negative directions in
$$
                    \bigoplus_i X_i^\perp\otimes\bigwedge^i U
$$
are perpendicular to the entire complex infinitesimal orbit. Their dimension is at least $8D>n(H)$ by (G2) and $D>0$. The [transverse criterion](../moment-padding/Padding.md#2-a-criterion-at-a-vector-with-symmetries) applies. The acting group has no infinitesimal kernel, since two different exterior degrees occur, $s>0$ and the representation on $U$ includes the first or second exterior power with $k\ge3$. The criterion gives a regular preimage of the same moment pair. $\square$
