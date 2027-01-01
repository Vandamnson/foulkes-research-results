# Detecting both possible residual types with a family of projections

Work with $m=d-1\ge5$, using the notation of [the forbidden-extension lemma](Forbidden.md). Thus
$$
   b=m+1+P,\quad c=m-P,\quad 3\le P\le m-2,\quad
   \beta=(b,b,c,c),\quad \gamma_i=(b+m-1-i,b,c+i,c,0),\quad 0\le i\le P.
$$
All types in this note use ordinary polynomial degrees. The $m$ slots $I$ each have degree $m-1$. The four slots $C$ have type $\beta$.

**Proposition.** Suppose $F$ has total letter type of length at most $m$. On the slots $I$ suppose it is supported on
$$
           R=(m^{m-1}),\qquad L=(N,N),\qquad N=m(m-1)/2 .
$$
If all projections to $\gamma_i$ on $C+z$ vanish for a fixed $z\in I$, then $F=0$.

By branching, the types on $I-z$ are respectively
$$
             (m^{m-2},1),\qquad (N,N-m+1).
$$
Each is the only interlacing row of its size. The two residual projections commute with the test on $C+z$, so cancellation between the cases is impossible. Matrix Cauchy identifies the letter multiplicity spaces with the corresponding slot modules. In particular restriction to a fixed degree in $z$ selects a horizontal strip by Pieri. Operations on $C$ and $I-z$ commute with the test. We may work on the letter tensor products of the fixed types on those blocks, suppressing the slot multiplicity factors.

## 1. Two horizontal strips in disjoint rows

Suppose a chain of partitions $\tau\subseteq\beta\subseteq\gamma$ has successive horizontal strips of sizes $m,m-1$, and the two strips use disjoint sets of rows. The same statement below applies to rational highest weights made polynomial by a common determinant twist.

For a letter space $V$ large enough for these weights, consider the composition of nonzero Pieri projections
$$
   \mathbf S_\tau V\otimes S^m V\otimes S^{m-1}V
     \longrightarrow \mathbf S_\beta V\otimes S^{m-1}V
     \longrightarrow \mathbf S_\gamma V .
$$
Its restriction to $\mathbf S_\tau V\otimes\mathbf S_{(m,m-1)}V$ is **nonzero**.

To prove this, realize the multiplicity space by matrix Cauchy on a block of $l=\dim V$ slots and two last slots. Fix the block type $\tau$, any pattern below it, and total type $\gamma$, padding by zeros. At the indicated last weights, the intermediate Gelfand–Tsetlin row $\beta$ represents the path of projections or, dually, their adjoint embedding. Indeed each restriction by one slot is multiplicity-free, and the pattern spaces for different rows are orthogonal for the compact invariant metric. Coupling the last two slots first instead gives the two-slot action on this same multiplicity space. The desired summand is its highest space at weight $(m,m-1)$.

Let $E$ raise the last slot into the penultimate one and $F_0$ be the opposite operator. The orthogonal projection to the kernel of $E$ at this weight is
$$
             \Pi=\sum_{j\ge0}\frac{(-1)^j}{j!(3)_j}F_0^j E^j .
$$
Indeed the commutator coefficient in $EF_0^j E^j$ at weight difference one is $j(j+2)$. Consecutive terms therefore cancel after applying $E$, and the operator is self-adjoint and fixes the kernel.

Allow the intermediate row to vary, dropping the row sum requirement for a moment. Its entries lie in independent intervals $[a_i,b_i]$ obtained by interlacing both endpoints. Where the first strip adds boxes, $\beta_i=\gamma_i=b_i$. Where the second adds boxes, $\beta_i=\tau_i=a_i$. The other entries are fixed. Only the second set can move upwards, and only the first can move downwards.

Let $J=\sum_i(b_i-\beta_i)$. The downward capacity is $J+1$, since the largest and smallest possible penultimate weights in this block are exchanged by the last transposition and sum to $2m-1$. Choose another row of the original sum by increasing all the entries that can increase to their maxima and decreasing the others by $J$ units altogether. In the matrix element of $\Pi$ from $\beta$ to this row, the summands $j<J$ cannot make the required increases. Those with $j>J$ are zero. At $j=J$ there is the unique intermediate row $(b_i)$, and both divided powers have nonzero coefficients by [the product formulas](../three-donors/Swaps.md#1-divided-powers). This proves the assertion, including $J=0$.

## 2. The residual rectangle

Take $\gamma=\gamma_0$. It suffices to use a letter space $V$ of dimension $m$, by taking a highest vector in the kernel of the test if necessary. In this dimension
$$
   \mathbf S_R V=\det^m V\otimes(S^m V)^*,\qquad
   \mathbf S_{(m^{m-2},1)}V=\det^m V\otimes
                               (\mathbf S_{(m,m-1)}V)^* .
$$
Remove the common determinant character. At the letter level the test is the composite
$$
 \begin{aligned}
 \mathbf S_\beta V\otimes(S^m V)^*
 &\longrightarrow \mathbf S_\beta V\otimes S^{m-1}V
                               \otimes(\mathbf S_{(m,m-1)}V)^*\\
 &\longrightarrow \mathbf S_\gamma V\otimes
                                      (\mathbf S_{(m,m-1)}V)^* .
 \end{aligned}
$$
The first arrow is the branching embedding at $z$, the second the projection at $C+z$. Both Pieri maps are unique up to nonzero scalar. In particular the first arrow on the last factor corresponds by duality to the inclusion of $\mathbf S_{(m,m-1)}V$ in $S^m V\otimes S^{m-1} V$.

An irreducible in the source has highest weight $\tau$ with $\beta/\tau$ a horizontal $m$-strip, and occurs once. This is Pieri after moving the dual power across. Testing this copy by the composite, and moving the dual factors across again, gives exactly Section 1. In fact only rows $2,4,m$ may be diminished in passing from $\beta$ to $\tau$, by interlacing. The strip $\gamma/\beta$ is horizontal and uses only row one. The two sets are disjoint for every $m\ge5$. If the last part of $\tau$ is negative, a common determinant twist of the three letter types before applying Section 1 changes neither strip. Thus the test is injective in this case.

## 3. The binary rectangle

Realize the low letter factor $\mathbf S_L V$ by polynomials in two slots $X,Y$ transforming by $\det^N$ in those slots. Replace the first by $X'+t z$ and take the coefficient of $t^{m-1}$. This realizes the same branching embedding as the original $z$ test. Indeed it is injective by setting $X'=z=X$. It has type $(N,N-m+1)$ in $Y,X'$ since the degrees are $N,N-m+1$ and the raise from $X'$ to $Y$ vanishes by the determinant character. Pieri gives uniqueness.

Fix a type $\theta$ on $C+X$ before splitting $X$, or equivalently on $C+X'+z$ afterwards. The projection to this type commutes with the test. We have a horizontal $N$-strip $\theta/\beta$. Interlacing gives
$$
       \theta=(b+a,b,c+h,c,r),\qquad a+h+r=N,\quad 0\le r\le c.
$$
We have $a\ge N-b\ge m-1-P$ since $m\ge5$ implies $N\ge2m$. Also $a+h=N-r\ge m-1$. Thus $i=\max(0,m-1-a)$ satisfies $0\le i\le\min(P,h)$, and
$$
                        \beta\subset\gamma_i\subset\theta .
$$
Both sub-strips are horizontal.

In the order $C,z,X'$, start with all $N$ letters in $X'$, so the intermediate row is $\beta$ padded by a zero. Splitting as above applies $E_{zX'}^{m-1}/(m-1)!$. Its coefficient at $\gamma_i$ is nonzero by the [divided raising formula](../three-donors/Swaps.md#1-divided-powers). This works separately for every earlier pattern on $C$, and the one horizontal strip gives just one copy for the two endpoints. Thus no $\theta$ survives. This proves the proposition. $\square$
