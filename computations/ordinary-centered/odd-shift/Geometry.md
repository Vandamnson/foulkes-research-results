# A binary quadratic times an alternating form

Use [the one-form reduction](Proof.md#2-reduction-to-one-exterior-power). Suppose $k\ge6$, $2\le h\le k-2$, and a unit $v\in\bigwedge^h U$ has row moment $N$ with eigenvalues strictly between zero and one. Take $F=\mathbb C^2$, $d=h-2$. We show that the representation $\mathcal R$ of [the comparison](Proof.md#3-at-least-six-positions) has a regular preimage at
$$
                         ((d+2)I_2,N).
$$
We also verify finite-order avoidance. The first part uses only the three sizes $h-2,h,h+2$ with their determinant twists. In particular the rotations on the binary quadratic need to be included in the symmetry count.

## 1. Weights in the transverse space

Use unit monomials and take $XY\otimes v$ in size $h$ times the unit determinant factor. Its moment is the specified one. The connected unitary stabilizer $K$ preserves the line of $XY$, hence acts diagonally on $X,Y$ by preservation of the two factors. Choose a maximal torus and a row eigenbasis diagonalizing $N$ inside its weight spaces. The row moment commutes with $K$. A Hermitian stabilizing direction $H$ in this torus has core eigenvalues $z+u,z-u$ with $u\ge0$ after interchange and row eigenvalues $y_i$. Put
$$
                 x_i=y_i+z,\qquad w(B)=hz+\sum_{i\in B}x_i .
$$
On any allowed subset $B$ the eigenvalues are $w(B)+ju$ with $j$ running in steps of two from $-(|B|-d)$ to $|B|-d$. In particular all the supported $h$-subsets $\mathcal A$ of $v$ have $w=0$, as characters as well as on $H$. Every index occurs sometimes and is absent sometimes, by the diagonal entries of $N$.

Use the [transverse criterion](../moment-padding/Padding.md#2-a-criterion-at-a-vector-with-symmetries). Write $n(H)$ for the number of negative roots of $K$, and $L$ for the orthogonal complement of the complex infinitesimal orbit. We need $\dim L_{H<0}>n(H)$ at each nonzero $H$.

* The sizes $h-2,h+2$ are entirely transverse. Their values are respectively $w$ and $w+ju$ for $j=-4,-2,0,2,4$.
* In size $h$ the two core directions $X^2,Y^2$ have values $w\pm2u$. Only the lines on $v$ itself must be discarded there, since row derivatives stay on $XY$ and core derivatives keep $v$. Thus one negative dimension is lost if $u>0$ and none if $u=0$.

Let $D,Z$ count the $h$-sets with $w<0,w=0$ respectively. We obtain at least $2D$ from the middle size if $u=0$ and at least $D+Z-1$ if $u>0$.

## 2. Roots and identical memberships

Until Section 5 suppose $3\le h\le k-3$. Partition the positions into classes by equality of membership in every member of $\mathcal A$. Let $E_C$ count pairs in class $C$ with unequal $x$ values and put $E_*=\sum_C E_C$. Then
$$
                              n(H)\le D+E_* .                                 \tag{3}
$$
Indeed every root space maps trivially to the diagonal core algebra, and embeds into the row algebra. For a negative root let $B$ be the row operator. Every nonzero entry has the root's full torus character. If one such elementary matrix acts nontrivially on $v$, a nonzero coordinate of its action on the padded vector lies on $XY$ with that same character. Distinct roots use distinct negative $h$-sets.

Otherwise every contributing entry $E_{ij}$ kills $v$, so membership of $j$ forces that of $i$ in every support, by injectivity of the replacement on sets containing $j$ but missing $i$. Hence $N_{ii}\ge N_{jj}$. As both $B,B^*$ kill the vector, the expectation of their commutator gives
$$
                        \sum_{ij}|B_{ij}|^2(N_{ii}-N_{jj})=0.
$$
Thus membership is identical for each contributing pair. Assign the root to one such pair, necessarily with unequal values. Its direction and full character are fixed by that unordered pair, proving (3). This is the [elementary root argument](../two-sided-window/Roots.md#1-replacement-and-membership-classes) with the core torus retained.

**Observation on a class of two.** Let $|C|=2$. There are $P,Q\in\mathcal A$ containing and omitting $C$ respectively with $|P\setminus Q|\ge3$. Otherwise $P\setminus Q=C$ for every such choice and $P\setminus C\subseteq Q$. At least two distinct $P$ occur since $h>2$ and no index is constant, and at least two distinct $Q$ since $k-h>2$. Thus
$$
        \bigcup_{P\supset C}(P\setminus C)
          \ \subseteq\ \bigcap_{Q\cap C=\varnothing} Q
$$
has left side of size at least $h-1$ and right side of size at most $h-1$, both over supported sets. Write $A$ for this common $(h-1)$-set. The $Q$ are $A$ with a single extra element outside $A\cup C$, and no $P$ uses such elements. For two different extra elements the corresponding off-diagonal moment entry is a single signed product of nonzero coefficients, impossible in the diagonal basis.

## 3. Scalar core direction

Let $u=0$ and let $A_*$ be the number of negative subsets in sizes $h-2,h+2$ combined. We show
$$
                                 D+A_*>E_* .
$$
If $E_*=0$ and there is no negative set in the three sizes, every supported subset minimizes $w$ among all $h$-sets. For any two values $x_i<x_j$ a minimizing set cannot contain $j$ while missing $i$. In fact, if the $x_i$ are nonconstant, every minimizing set must contain all indices below the $h$-th smallest value and omit all indices above it, contradicting variation. Thus all values equal a common $x$. The adjacent sizes have weights $\pm2x$ since the middle value is zero, so $x=0$, then $z=0$, impossible.

For each class $C$ with $E_C>0$, let $m=|C|$, let $M$ be the largest multiplicity of a single value there, and choose $P,Q$ as in Section 2, using the observation if $m=2$. For each $i\in C$ and $s\in Q\setminus P$ with different values, exchange $i$ for $s$ in $P$ if $x_i>x_s$ and $s$ for $i$ in $Q$ otherwise. These are negative $h$-sets. For one class the outputs are distinct. In fact a single replacement determines the removed and added indices for a fixed starting set, and $|P\setminus Q|\ge3$ prevents the two constructions meeting. Each output splits $C$ and at most one other class, so is used for at most two classes.

For $m\ge3$ we have at least $m(m-M)$ outputs, since $|Q\setminus P|\ge m$. This strictly exceeds $E_C$, which is at most $M(m-M)+\binom{m-M}2$. For $m=2$ at least three outputs occur and $E_C=1$. Consequently
$$
                 2D>\sum_{|C|\ge3}E_C+2\sum_{|C|=2}E_C
$$
when any $E_C>0$.

For $m\ge3$ also delete any positive-sum pair of $C$ from $P$ or add any negative-sum pair to $Q$. All these outputs are distinct, since they split just $C$ and deletions and additions have different sizes. At least $E_C/2$ pairs have nonzero sum by the [pair count](../consecutive-window/Geometry.md#2-a-sharper-charge-at-the-smallest-size). Briefly, pairs across different absolute values have nonzero sum. Within a nonzero group of size at least three with sign counts $p,q$, we have $pq\le2(\binom p2+\binom q2)$. Each opposite pair forming a group of size two has at least two incident cross-group pairs, and each of those can serve at most two such groups. The spare unit in twice the cross-group count suffices. This proves $2A_*\ge\sum_{|C|\ge3} E_C$, giving the claimed strict bound. By (3) the available $2D+A_*$ directions suffice.

## 4. Opposite rotations

Now $u>0$. The negative middle directions account for $D$ in (3), with $Z-1$ more available. Let $B_*$ be the negative dimension from sizes $h-2,h+2$. For any pair in a class, choose a support containing the class and one omitting it. If the sum of the pair is positive, deletion from the first support gives a negative size-$(h-2)$ direction. Otherwise addition to the other support gives a negative size-$(h+2)$ direction by taking the core value $-4u$ relative to $w$. This works even for a zero pair sum.

For each class of size at least three use this rule for its $E_C$ unequal pairs, with the supports fixed within the class. The resulting subsets are all distinct and split just their own class. For each class of size two with unequal values the output instead is a union of whole classes. Several such classes could give the same subset. Write $m_2$ for the number of these two-element classes and $\mathcal B$ for their set of distinct outputs.

Here is a way to count the coincidences. For each one of the $m_2$ classes its incidence vector is, up to sign, the difference of a vector in $\mathcal B$ and a supported incidence vector. The $m_2$ vectors are independent by disjointness. Therefore
$$
       m_2\le \dim\operatorname{aff}(\mathcal B\cup\mathcal A)
                \le|\mathcal B|+|\mathcal A|-1\le|\mathcal B|+Z-1 .
$$
We identify subsets with incidence vectors in this display. It follows that $B_*+Z-1\ge E_*$. In case of equality the direction space of that affine hull is spanned by the $m_2$ class vectors. Every position varies among the supports, so **all positions must belong to those two-element classes**. This also rules out equality when $m_2=0$.

Pick one such class and choose $P,Q$ by the observation in Section 2. Since $|P\setminus Q|\ge3$, it contains positions of two different classes. Take one from each. The same deletion or addition rule gives a further negative direction, splitting both classes. It was absent from $\mathcal B$. This contradicts equality. Hence $D+Z-1+B_*>D+E_*$, proving the transverse criterion.

## 5. Alternating two-forms

Suppose $h=2$ or $h=k-2$ and $k=2n$, $n\ge3$. Up to volume duality the row vector is a nonsingular skew form. The row action of the stabilizer preserves its line. Write $x_i=m+\xi_i$ where $m$ is the mean. Subtracting the scalar part, the projection of the stabilizer algebra to traceless row matrices lies in the symplectic algebra of the form. Indeed a traceless change preserving the line acts trivially on it by taking the top exterior power, and the determinant factor has trivial derivative there. Consequently
$$
               (\xi_i)=(s_1,-s_1,\ldots,s_n,-s_n),\qquad s_i\ge0 ,
                  \qquad hz+hm=0 .
$$
The paired values follow by the nondegenerate pairing of opposite weight spaces. The last identity follows from the zero supported weights. Write $p_+$ for the number of strictly positive $s_i$. The size-$h$ values are pair sums of the $\xi_i$, or their negatives by complementation, with the same symmetric multiset in either case.

Each root space embeds into the symplectic algebra, since the core action and scalar row changes have no roots. By the [symmetric-square count](../upper-two/Geometry.md#2-the-transverse-count), including the diagonal entries,
$$
            n(H)\le D+p_+,\qquad
            D\ge\binom{p_+}2+2p_+(n-p_+),\qquad Z\ge n .
$$
For $u=0$, $2D$ suffices whenever $D>p_+$. If $p_+=0$, the adjacent sizes have weights $\pm2m$, and $m\ne0$ in a nonzero direction. Otherwise equality $D=p_+$ requires $n=p_+=3$ and all $s_i=s>0$ equal. Two unequal positive values would give an additional negative pair of opposite signs. For $h=2$ the minima at sizes zero and four are $-2m,2m-2s$. For $h=4$ the minima at sizes two and six are $-2m-2s,2m$. Either way there is a further negative direction.

For $u>0$ the middle bound $D+Z-1$ suffices if $p_+\le n-2$, or if two positive values coincide, giving $Z\ge n+2$. Otherwise $p_+\ge n-1\ge2$ with distinct positive values. For each pair of these values the middle spectrum contains the opposite pairs of magnitudes $s_i+s_j,|s_i-s_j|$. For any opposite pair of magnitude different from $2u$ the two shifts by $\pm2u$ give two negative entries between them, improving the bound by one. At least one of the two magnitudes differs from $2u$. The pairs of indices used for distinct $i<j$ here are disjoint as exterior coordinates, also after taking complements. Thus we gain at least $\binom{p_+}2$, sufficient for $p_+=n-1$ and at least three for $p_+=n$. This proves strictness also at the skew endpoints.

## 6. Finite-order avoidance

Consider a finite-order pair and let $J$ count unordered pairs of row eigenletters of different eigenvalues. Its row conjugacy class has dimension $2J$. Write $L_i$ for the codimension of a largest eigenspace on the $i$-th exterior power. The [exchange graph count](../two-sided-window/Moments.md#3-avoiding-finite-symmetries) gives
$$
                  L_i\ge J\binom ki/(k(k-1))\ge J/2
                       \qquad(2\le i\le k-2).
$$
Indeed each exchange of unequal letters forces one endpoint outside the eigenspace. Count edges and divide by the maximum degree $i(k-i)$. If $J=\binom k2$ and $i=2$ or $k-2$, we have strict inequality $L_i>J/2$: with distinct eigenvalues at most $k/2$ pairs have a fixed product.

For a scalar core and a nonscalar row the middle sector loses at least $3L_h$. If $h\le k-4$, the quartic adds $5L_{h+2}$, enough. At $h=k-3$ or $k-2$ with $h\ge4$, add $L_{h-2}$ and a strictly positive loss at $h+2$ if $h=k-3$. At $h=k-2$ this gives at least $2J$. To check strictness there, $L_{k-4}>J/2$ when $k>6$. For $k=6$ we have $L_{k-4}=L_h=L_2$. Equality in the graph bound at size two would require every missed pair to have all $2(k-2)$ exchanges across different values, with all neighbors in the retained eigenspace. In fact equality in the edge count means each edge has exactly one missed endpoint, and each missed vertex reaches the maximum degree. For a missed pair $i,j$ the products at $\{i,s\}$ and $\{j,s\}$ for all other $s$ must then agree. Hence $i,j$ have a common value and all other positions have another common value. Every pair among the other positions also misses the chosen product, but can exchange with a further letter of its own value. This contradicts equality. Finally $k=6,h=3$ gives $3L_h\ge2J$ and the first exterior power adds a positive loss.

For a nonscalar core the class dimension increases by two. In the quadratic sector two consecutive monomials have distinct eigenvalues, so at least $\binom kh$ coordinates are lost, and the third monomial loses at least $L_h$. The quartic loses at least $2\binom k{h+2}$ by two disjoint consecutive pairs. If $h\ge4$, add $L_{h-2}$ to obtain at least
$$
                         \binom k2+J+2\ge2J+2 .
$$
Equality would require $J=\binom k2$ and $\binom kh=\binom k2$, hence $h=k-2$ and $L_h>J/2$. If $h=2$, the quartic alone loses $2\binom k4\ge2\binom k2$, and the quadratic supplies more than two. If $h=3$ the sum $\binom k3+2\binom k5$ exceeds $2\binom k2+2$ for $k\ge7$ (use $\binom k5\ge\binom k2$). At $k=6$ the sum is $32$, and equality against $2J+2$ would require distinct row eigenvalues so $L_h>0$.

For scalar pairs require all sectors nonzero. This leaves precisely the kernel in [the comparison](Proof.md#3-at-least-six-positions). For each other finite-order class the strict codimension proved here excludes a proper closed subset after taking the closure of all translates of its fixed space. There are countably many such classes and the same losses hold on the dual. This gives the required [avoidance at a regular moment](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials). $\square$
