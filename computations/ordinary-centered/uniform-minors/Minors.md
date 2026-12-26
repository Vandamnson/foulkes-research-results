# A dimension-independent bound for the common kernel of contraction minors

Companion to [the growing-offset comparison](Proof.md). Work over $\mathbb C$. Let $m\ge2$, $U=\mathbb C^q$, $q\ge m$, and $R=\operatorname{Sym}(\bigwedge^m U)$. Use the variables $x_S$ for increasing $m$-subsets. Define the contraction matrix of partial derivatives by
$$
        C(\partial)_{i,J}=\partial_{i,j_1,\ldots,j_{m-1}},
$$
where the subscripts alternate, repeated indices give zero, and an increasing subscript $S$ means $\partial/\partial x_S$. The column index $J$ is an increasing $(m-1)$-subset.

**Lemma.** For every $l\ge0$, every highest type $\xi$ in the common kernel in $R_l$ of the minors of size $m+2$ satisfies
$$
       \boxed{\qquad \sum_{i\ge m+2}\xi_i\le m^2-1,\qquad
                \xi_m\ge l-m .\qquad}                    \tag{1}
$$
The bound is independent of $q$ and has no degree threshold. It gives another proof of the kind of control needed in the [fixed-interval argument](../fixed-intervals/Proof.md#3-what-a-kernel-forces). The earlier [chart method](../exterior-minors/Minors.md) used a bound depending on the dimension. Both estimates in (1) are sharp uniformly in $q,l$ for each even $m$.

## 1. Alternating across separate factors

Embed $R_l$ in $U^{\otimes ml}$ by symmetric averaging over $l$ blocks of $m$ positions, with alternation in each block. For a set $A$ of tensor positions write $P_A$ for the orthogonal projection alternating those positions. Let $s=m+2$.

For a vector $v$ in the common kernel,
$$
     P_A v=0\quad\text{if }|A|=s\text{ and all its positions are in distinct blocks}.      \tag{2}
$$
Indeed by symmetry and alternation we can take the first position of each of the first $s$ blocks. Extract coefficients on the other $m-1$ positions in each, with lists $J_1,\ldots,J_s$, and keep the last $l-s$ blocks symmetric. Alternating the first positions with prescribed distinct indices $i_1,\ldots,i_s$ gives the signed sum over permutations of the rows in the product of $\partial_{i_t,J_t}$. Polarization supplies a common factor independent of the permutation, since each ordered choice of $s$ blocks in the derivatives has the same normalization. This is exactly a multiple of a minor. It is zero also for repeated lists, by alternating the rows. The same calculation in reverse gives equivalence, including the automatic case $l<s$. In particular the common kernel is invariant under the row group.

## 2. A maximal nonzero alternation

Take a nonzero highest vector $v$ of type $\xi$ in this kernel. The case $l\le m$ follows at once since there are at most $m^2$ boxes and the tail excludes the first $m+1$ rows. Suppose $l\ge m+1$. Choose a largest set $B$ meeting each block at most once with
$$
                     w=P_B v\ne0,\qquad t=|B|.
$$
We have $1\le t\le m+1$ by (2) and nesting of alternating projections. Call the $l-t$ blocks disjoint from $B$ untouched. Let $D$ consist of $B$ and all positions in the untouched blocks. For every $i\in D\setminus B$, maximality gives $P_{B\cup\{i\}}w=0$. As $w$ is already alternating on $B$, expansion by the cosets of the subgroup fixing $i$ gives
$$
                           w=\sum_{j\in B}(i\,j)w .                       \tag{3}
$$

**Claim.** $P_A w=0$ for every $(t+1)$-subset $A\subseteq D$.

Induct downwards on $|A\cap B|$, starting with $A\supset B$, which is maximality. Choose $i\in A\setminus B$ and apply $P_A$ to (3). Each $j\in A\cap B$ gives $-P_Aw$. For $j\in B\setminus A$ the term is $(i\,j)P_{(i\,j)A}w$, zero by induction since the new set contains one more member of $B$. Thus $(1+|A\cap B|)P_Aw=0$, proving the claim.

Consequently, on the positions of $D$ only types of length at most $t$ occur in $w$. Indeed the common kernel of all such alternations is invariant under permutations of $D$. In any Specht module of a shape with a column of length $t+1$ or more, a nonzero polytabloid alternates on the first $t+1$ places of that column. Irreducibility and Schur–Weyl duality give the assertion, allowing all positions outside $D$ as coefficients. In particular $t\ge m$. Otherwise there is an untouched block and alternation on any $t+1$ of its positions fixes $w$, a contradiction.

## 3. The untouched rectangle

On $D$ the vector belongs to
$$
                 \bigwedge^t U\otimes
                    \operatorname{Sym}^{l-t}(\bigwedge^m U),
                       \qquad m\le t\le m+1 .
$$
The only type of length at most $t$ on these positions is
$$
                          \nu=((l-t+1)^m,1^{t-m}).
$$
To see this, take a highest vector of such a type. Its weight uses only the first $t$ letters, so compute on $\mathbb C^t$ instead. The first factor is the determinant. In the second factor the exterior power is either the determinant or the determinant times the dual defining representation. Its symmetric power is irreducible of type $((l-t)^m)$ in either case. This also works when $l=t$.

The projection $P_B$ is equivariant, so $w$ is still a nonzero highest vector of full type $\xi$. Only $t(m-1)$ tensor positions lie outside $D$. By containment $\xi$ includes $\nu$. Hence
$$
                 \xi_m\ge l-t+1\ge l-m,\qquad
                 \sum_{i>m+1}\xi_i\le t(m-1)\le m^2-1 .
$$
This proves the lemma. $\square$

## 4. Sharpness

Let $m$ be even, $l=m+1$, $q=m(m+1)$. Exterior multiplication maps $\operatorname{Sym}^{m+1}(\bigwedge^m U)$ onto $\bigwedge^q U$ since even forms commute and disjoint coordinate wedges give the volume. The determinant type therefore occurs in the source. All order-$(m+2)$ derivatives vanish by degree. Its $m$th part is one and its tail beyond $m+1$ has $m^2-1$ boxes. This establishes sharpness over all degrees and dimensions. It makes no assertion of sharpness in every large degree.
