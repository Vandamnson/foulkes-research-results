# A binary projection with a fixed number of positions

Companion to [the comparison](Proof.md). Suppose $192\le N<a/2$, $L=\lceil a/N\rceil\ge3$. Start with positive first exponents $d_i\in\{L-1,L\}$ of sum $a$. If $L\ge N-2$, take four entries at a most frequent value $m$ and replace them by $m-1,m-1,m+1,m+1$. In this case at least two copies each of $m-1$ and $m$ remain, so the greatest common divisor after any one deletion is one. Let $M=\max d_i$. In either case $M\ge3$ and
$$
                  2M/3\le d_i\le M,\qquad a\ge128M .
$$
Indeed the adjustment occurs only for $L\ge190$, when $L-2\ge2(L+1)/3$. Take nonnegative integers $h_i$ of sum $a$ and set $n_i=d_i+h_i$.

**Monomial theorem.** The projection of $\bigotimes_i u^{d_i}v^{h_i}$ to binary invariants is nonzero precisely when
$$
               \max_i n_i\le a,\qquad
                       a\text{ even or } h\ne d .
$$

## 1. Columns and projections

The columns $(d_i,h_i)$ represent monomials in $\operatorname{Sym}^{n_i}\mathbb C^2$. In the polynomial algebra on two rows, matrix Cauchy identifies the invariant projection on these columns with the two-row Pieri projection of $x^d\otimes x^h$ at fixed column multidegree. More explicitly, the subspace of row degrees $(a,a)$ is $\operatorname{Sym}^a U\otimes\operatorname{Sym}^a U$. Taking the binary determinant type $\det^a$ gives its $\mathbb S_{(a,a)}U$ summand, and the column multidegree selects the weight inside this summand. Thus equivariant scalar tests on the column tensor product can also distinguish projected vectors of the same multidegree.

The stated conditions are necessary by the [determinant matching formula](../split-quadratic/Projection.md). We prove sufficiency. Use the [binary operations](../split-quadratic/Monomials.md#1-operations). An order-$j$ transvectant between $(d,h),(e,g)$ gives the column $(d+e-j,h+g-j)$ with scalar
$$
       \sum_{i=0}^j(-1)^i
         \binom d{j-i}\binom h i\binom e i\binom g{j-i}i!(j-i)! .
$$
In particular order zero multiplies, order one works on any nonproportional pair, and order two works on proportional columns with all entries positive.

## 2. Adjacent orders

For two nonzero columns as above, set
$$
              K=\min(d+h,e+g,d+e,h+g).
$$
Among orders $0,\ldots,K$ there are **no two consecutive zero scalars** for that input pair.

To prove this, put $n=d+h$, $m=e+g$. In the binary tensor product of degrees $n,m$ restrict to the fixed weight with $u$ exponent $d+e$. The Clebsch–Gordan decomposition gives one line at this weight for each order $0\le j\le K$, in the representation of highest weight $n+m-2j$. The order-$j$ transvectant is a nonzero intertwiner on that summand, so the scalar vanishes exactly when the coefficient on that line vanishes.

Use the standard unitary structure for $\mathrm{SU}_2$. Write $E=u\partial_v$, $F=v\partial_u$ acting diagonally, and $H_1=u_1\partial_{u_1}-v_1\partial_{v_1}$ on the first factor. The operators $H_1$ and $FE$ on the weight space have no common nontrivial invariant subspace. Indeed $H_1$ is diagonal with simple eigenvalues in the monomial basis, and $FE$ connects both ways between every consecutive pair of admissible first exponents via its two cross terms.

In the coupled basis $FE$ is diagonal. The operator $H_1$ is tridiagonal, since the three first-factor Lie algebra operators transform under the diagonal action as the adjoint representation of highest weight two. Their action on a summand of highest weight $l$ factors through the tensor product with that representation, so can only reach highest weights $l-2,l,l+2$. Every adjacent off-diagonal entry is nonzero, since $H_1$ is self-adjoint and a break would give a common invariant initial segment. The given monomial is an eigenvector of this tridiagonal matrix. Two consecutive zero coordinates would propagate in both directions by the eigenvector equation, a contradiction.

For two diagonal columns $(d,d),(e,e)$, all odd orders vanish. Indeed interchanging $u,v$ preserves the input and the output monomial, changing the transvectant by $(-1)^j$. Hence every admissible even order is nonzero.

## 3. Finding a set of columns

If a subset of degrees sums to $a$, multiply within each group and couple the two complementary monomials by order $a$. Assume from now on that no subset does so.

We will choose $I$ with
$$
             |I|\ge15,\qquad \sum_{i\in I}n_i=a+c,
                              \qquad 1\le c\le 4M+1.                    \tag{1}
$$
The complement is nonempty. In the case $h=d$, select columns until first passing $a$. The excess is even and less than $2M$ and there are more than $a/(2M)$ selected columns. In this case we proceed directly to Section 4.

Suppose $h\ne d$. Call positions with $n_i>4M$ large. Every large position has $h_i/d_i>3$, and at least one small position has ratio below one. For $q$ large positions let $W$ be their total degree. Then
$$
                  W\le4a/3,\qquad W-a\le qM .
$$

If there are at least two large positions, select a nonempty collection of them of total $B$ satisfying
$$
                        W-a\le B\le a/2+6M .                            \tag{2}
$$
If $W\le a$, take the smallest. Otherwise take large degrees in increasing order up to the first partial sum reaching $W-a$. The preceding sum $P<W-a$ uses $p<q/4$ positions because $P<qM$. Of the remaining $m=q-p$ large positions the smallest has degree at most $(W-P)/m$. Thus
$$
                    B\le P+(W-P)/m\le W-a+a/m .
$$
For $q\le6$, use $m\ge2$ and $W-a\le6M$. For $q\ge7$, use $m\ge6$ and $W-a\le a/3$.

Take the selected large positions, then a small position of ratio below one and keep adding small positions until passing $a$. This is possible by the lower bound in (2) and the exclusion of exact sums. It gives nonproportional columns and $c<4M$. The number of small positions used is greater than
$$
               \frac{a-B}{4M}\ge \frac{a}{8M}-\frac32
                \ge 16-\frac32=14.5 ,
$$
since $a\ge128M$. This construction also applies to one large position if its degree is at most $a/2+6M$, taking that position for $B$.

In the remaining cases use only the small positions. Their sum exceeds $a$, since any one large degree is below $a$. If there are two different ratios among small positions, start with such a pair and then fill as before. Otherwise there is exactly one large position, and the common small ratio is below one and positive, by the equal totals and $n_{\rm large}<a$. When $L\ge N-2$ this is impossible, since the ratio in lowest terms would have denominator dividing every remaining first exponent, whose greatest common divisor is one. For $L<N-2$ the small $h$ entries sum to at least $N-1$, so the small degrees total at least $a+N-1-M\ge a+2$. Fill until first passing $a$, adding one further small column if the excess is one. The extra column is available by this last estimate. Thus in the proportional case we have $2\le c\le4M+1$. All selections using only small positions take more than $a/(4M)\ge32$ positions.

This explains the adjustment at the start. If a single large degree equals $a-1$, then the other columns have to supply the projection of order one. When those columns are proportional the order-one differences vanish. The unadjusted list need not work.

## 4. Realizing the order

The choice above has the following possibilities.

* The columns in $I$ are not proportional, and $1\le c<4M$.
* They are proportional, with positive unequal entries in each, and $2\le c\le4M+1$.
* All columns are diagonal, $c<2M$ is even.

Write $H=\sum_{i\in I}h_i$. Since the complement is nonempty,
$$
                H-c=\sum_{i\notin I} d_i\ge2M/3,\qquad
                         H/(H-c)\le 15/2 .                             \tag{3}
$$
Our goal is to decrease each exponent sum on $I$ by exactly $c$ through binary operations. After that, multiplication within the two groups $I,I^c$ gives complementary columns of degree $a-c$, so the final full contraction works.

In the diagonal case take two groups in $I$ of at least six columns each, multiply within groups and use order $c$. All four bounds in Section 2 are at least $c$ since each group has first exponent at least $4M$. The even-order conclusion applies.

In the other cases $c=1$ is immediate from a nonproportional pair. Take $c\ge2$. We will leave at least twelve columns free, and make one of two consecutive orders on a reserved set of at most three columns.

**Zero second exponents.** If at least seven columns in $I$ have second exponent zero, multiply those together. The resulting pure first column has degree at least $14M/3\ge c$. Multiply the other columns in $I$ together and use order $c$ directly against the pure column since $H\ge c$. If there are between one and six zeros, reserve a zero and a column with the least positive second exponent. The reserved pair is nonproportional and costs at most $H/9\le H-c$ in second exponents by (3) and $|I|\ge15$. It admits orders zero and one.

**All second exponents positive.** Consider three columns with the smallest second exponents. Their total second exponent is at most $H-c$. Indeed for $|I|\ge23$ use $3H/23$ and (3). Otherwise there are at least $192-22=170$ columns outside, so $H-c\ge170(2M/3)>c$ and $3H/|I|\le H/5<H-c$.

If these three include a nonproportional pair, reserve that pair for orders zero and one. If all three are diagonal, every second exponent in $I$ is at least $2M/3$. Reserve any nonproportional pair, which exists since we are outside the diagonal and positive proportional alternatives in this case. The remaining second sum is at least $13(2M/3)>c$.

Otherwise the three columns are positive and proportional off the diagonal. Reserve all three. On two use order two, giving a nonzero column off their common line since subtraction of $(2,2)$ changes the ratio. Multiplying by the third column gives total order two, and using order one against it gives total order three. If $c=2$, use just order two and finish by multiplication.

**Finishing with the free columns.** Let $e$ be the lower reserved order, zero or two. We need order $c-e$ or $c-e-1$ on the free columns. In the remaining cases $1\le c-e<4M$, since the only possible excess at least $4M$ came from positive proportional columns and then $e=2$. Multiply the free columns in two groups of at least six each. Both first sums are at least $4M$, and the total second sum is at least $c$ by the choice of the reserve. Both desired orders are therefore admissible. By Section 2 at least one works. Choose the complementary order on the reserved columns, giving the required total $c$. This proves the monomial theorem. $\square$

## 5. Why an unadjusted first list can fail

For $N\ge6$ let $m=N-2$, $a=Nm$ and $d=(m^N)$. Put $h=(1^{N-1},a-m-1)$. The final degree is $a-1$, and all the other columns equal $(m,1)$. Their tensor belongs to
$$
                 \operatorname{Sym}^{N-1}(\operatorname{Sym}^{m+1}\mathbb C^2),
$$
of total degree $a+1$. The weight spaces at weights $a+1,a-1$ each have dimension one, because the latter uses a single second letter. They are accounted for by the highest summand alone, so the representation of highest weight $a-1$ is absent. Hence the small columns cannot couple with the last one to a scalar. This example meets the concentration inequalities, yet the projection vanishes. Adjusting the first four entries as at the start makes the first $N-1$ columns nonproportional, so order one there and a full final pairing give a nonzero result.
