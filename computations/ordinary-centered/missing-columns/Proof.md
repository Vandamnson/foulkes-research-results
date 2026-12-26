# Moving a fifth of a second row in the ordinary Foulkes comparison

Research draft of 26 December 2026, developed with OpenAI Codex. We work over $\mathbb C$ for ordinary characteristic-zero multiplicities. This argument and its earlier project inputs await independent mathematical review and formal verification.

## 1. Statements

For $1\le a<b$ and $\lambda\vdash ab$ put
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad q=b-a .
$$
By Pieri we may assume $\ell(\lambda)\le a$. Pad by zeros and set
$$
 M=\sum_{i=1}^a(\lambda_i-b)_+,\quad e=\lambda_a,\quad
 g=\sum_{i<a}(b-\lambda_i)_+,\qquad M=b-e+g .
$$
Thus $M$ is the number of boxes moved from $(b^a)$, and emptying the last row costs $b$.

**Theorem 1.** For each $\epsilon>0$, for all sufficiently large $b$ of either parity, uniformly in $a$,
$$
                \boxed{\quad M\le(6/5-\epsilon)b
                           \quad\Longrightarrow\quad S\le T .\quad}              \tag{1}
$$
Here are two finite sufficient conditions, the first retaining the gap and the second eliminating it.
$$
                    5(M-b)+204q b^{2/3}\le b .                                \tag{2}
$$
$$
                    M\le \tfrac65 b-\exp(285)b^{2/3}\log b .                    \tag{3}
$$
Either (2) or (3) implies $S\le T$. The logarithm is natural. The constant in (3) comes from a large-gap estimate and makes the numerical range impractically large.

**Theorem 2.** Suppose $b$ is even. Write
$$
              m=2\left\lceil (q+1)/2\right\rceil,\qquad
              U=\lceil 8M^{2/3}\rceil .
$$
A sufficient condition for $S\le T$ is
$$
                     \boxed{\quad b\ge5g+3mU+13q .\quad}                       \tag{4}
$$
At gap one use also the [sharper adjacent estimate](../column-derivatives/Proof.md). There is a [separate odd-width construction](../staged-lift/Proof.md) with threshold $5g+8(q+1)+1$.

Two steps in the even-width proof are useful separately. A lowest nonzero derivative on a matrix incidence space is constrained by every column missing from one of its monomials. We count the resulting degree in the bottom rows before we change pivots. We then split the largest part of each excluded profile in many ways. A single counting inequality bounds their total contribution even when a split leads to another excluded profile. The unrestricted comparison remains open in this work.

### Deducing Theorem 1

By [disjoint transfer](../disjoint-transfer/Surplus.md) we may take $e<13q$. If (2) holds, $M<2b$, $U\le14 b^{2/3}$ and $m\le3q$. Thus
$$
       5g+3mU+13q \le 5(M-b)+78q+126q b^{2/3}\le b .
$$
This gives the even case by Theorem 2. At odd $b$, $5g+8(q+1)+1\le5(M-b)+82q$ suffices as well.

Now assume (3). Write $y=\log b$. Since $b\ge2$ and $M\ge0$, we must have $y>800$, as $b^{1/3}\ge(5/6)\exp(285)y$. When $q<2\exp(280)y$, (2) follows since $408<5\exp(5)$. At larger gaps take $a>\sqrt b$ by equality at $a=1$ and [quadratic stabilization as used in the rectangle draft](../rectangle-window/Comparison.md#1-how-far-the-boxes-move). Apply the [two order bounds](../orbit-orders/Orders.md#1-two-bounds). If $q\ge b/4$, then
$$
                  q(ab-M)\ge b^2(\sqrt b-2)/4\ge \exp(280)b^2 y^2 .
$$
The last inequality holds at $y=800$ and the ratio increases thereafter. Otherwise $a>3b/4$, so at least $b/4$ rows have length at most $\lambda_{\lfloor b/2\rfloor+1}$. Since the deficits sum to $M\le2b$, this gives
$$
               q\min(b,\lambda_{\lfloor b/2\rfloor+1})\ge q(b-8)
                        \ge\exp(280)b y .
$$
Both alternatives give $S\le T$. Equation (3) implies (1) since $b^{-1/3}\log b\to0$.

## 2. The profiles at even width

Assume (4) and $e<13q$, using the same disjoint transfer result. Let $\alpha$ list the excesses above $b$ and $\beta$ the deficits below $b$, with positive entries only and sorted decreasingly. Write
$$
       \beta=(b-e,\gamma),\quad |\gamma|=g,\quad
       l=\ell(\gamma),\quad r=q+1,\quad p=r+l .
$$
In particular $l\le g$. We have
$$
                    M>6g+3mU,\qquad M\le b+g,\qquad b\ge5g+13q .               \tag{5}
$$

Recall the [profile reduction](../repeated-parts/Window.md#2-the-range-requiring-a-proof). Use a positive array $Y$ with $1+l$ rows and a negative array $X$ with $\ell(\alpha)$ rows. A site is a column. A profile is a partition $\rho$ of $M$ into parts at least two. On $\ell(\rho)$ sites let $H(\rho)$ count the joint highest space of types $\beta,\alpha$ for $Y,X$, of degree $\rho_i$ in each array at site $i$ and invariant under simultaneous permutations of equal parts. Then
$$
                              S\le\sum_\rho H(\rho).                            \tag{6}
$$
Indeed at $a$ sites the source uses equal degrees at each site, symmetric columns, and the quotient by $YX^{\mathsf T}=0$. In the harmonic realization on symmetric products of one-site generators, set the constant generator to one and the bidegree $(1,1)$ generators to zero. Joint invariants are determined there by homogeneity in the site count and translation by the contraction operators. The remaining products have exactly the profiles in (6).

At the target prepend $q$ positive rows $A$ and put $C=\binom{A}{Y}$, a stack of $p$ rows. Take $b$ sites with simultaneous permutation invariance, degrees $\deg C_i-\deg X_i=q$, highest types $(b^q,\beta),\alpha$, and the quotient by $CX^{\mathsf T}=0$. These conditions give $T$ by the [mixed model](../rectangle-window/Comparison.md#2-matrix-and-polynomial-models). In particular $p+\ell(\alpha)\le b$. We shall construct vectors before the quotient and prove that their restrictions to the equations are independent.

Call a profile small if its largest part is less than $U$. Call a small profile marked if two consecutive integers occur exactly once each as parts. Fix just one such pair for each marked profile. Our estimate will be
$$
                     T\ \ge\sum_{\rho\ \mathrm{small}} H(\rho)
                                  +\sum_{\rho\ \mathrm{marked}} H(\rho).        \tag{7}
$$

## 3. What a missing column costs

Here is the improvement to the [change of pivots](../repeated-parts/Window.md#3-choosing-the-pivot-columns-after-restricting).

**Lemma 3.** Under (5) let $F(C,X)$ be nonzero, with total negative degree $M$, degree $g$ in the bottom $l$ rows of $C$ in every term, and differences $q$ at every site. Suppose no monomial of $F$ has $X$ degree one in any column. If $F$ vanishes on $CX^{\mathsf T}=0$ for generic $C$, some monomial has sorted negative degrees $\rho$ satisfying
$$
                         \sum_{i>r}\rho_i\le 6g-2e+5r-4 .                        \tag{8}
$$
In particular restriction is injective on sums supported on small profiles. Otherwise (8) would give
$M\le r(U-1)+6g+5r-4$, contradicting (5) since $m\ge r$ and $U\ge8$.

**Choice of derivative.** Work over the field of rational functions in $C$ and write $V$ for the space $CX^{\mathsf T}=0$. Choose the least $j\ge1$ such that an order-$j$ partial derivative in $X$ has nonzero restriction. On $V$ the $j$th differential vanishes whenever any argument is tangent to $V$. This follows by differentiating the identically zero restrictions of order $j-1$. Thus for any choice $P$ of $p$ pivot columns there is such a derivative entirely in $P$, since these directions span the normal quotient. Use the free coordinates outside $P$, eliminating
$$
                       X_P^{\mathsf T}=-C_P^{-1}C_{P^c}X_{P^c}^{\mathsf T}.
$$
Among **all** pivot choices, derivatives of this kind, and free $X$ monomials with nonzero coefficient in their restrictions, maximize the number $z$ of unused free columns. Fix a choice attaining the maximum and denote the derivative after restriction by $f$.

Keep the first $j-1$ differentiations and take the gradient in the row of the last differentiation. Its restriction is in the row span of $C$, since the derivative of order $j-1$ vanishes identically on $V$. In a free column $i$ the corresponding gradient entry vanishes when $X_i=0$, because only pivot columns had been differentiated and the input has no singletons. For the chosen monomial write its gradient coefficient vector as $C^{\mathsf T}R$. It is nonzero since one pivot entry gives the chosen coefficient of $f$. Each unused free column has $C_i^{\mathsf T}R=0$. Therefore $z\le p-1$.

**Degree in the bottom rows.** Put $h=\min(z,l)$ and choose $h$ unused columns $J_0$. Every monomial of the chosen coefficient of $f$ has degree at least $(h-r)_+$ in the bottom entries of $C_{J_0}$. To see this, regard $R$ as polynomial in those entries over the field of the other entries. Indeed it is recovered from the pivot gradient coefficients by $(C_P^{\mathsf T})^{-1}$ and only pivot denominators occur.

When $h>r$, use invertible column operations depending only on the top $r$ rows of $C_{J_0}$ to give these rows the form $(I_r,0)$. The bottom entries after these operations are still independent variables, with total bottom degree preserved. The last $l$ entries of $R$ now annihilate $h-r$ independent variable columns. They have no component of degree zero in any one of those columns. In the dot product with that column, such a component would give the entire degree-one part, and independence of its coordinates would force the component to be zero. Hence their total degree in the indicated bottom variables is at least $h-r$ in every term. The first $r$ equations express the top entries of $R$ in terms of the bottom ones without lowering this degree. Multiplying by a pivot column proves the assertion for the coefficient of $f$. The bound at $h\le r$ is automatic.

**Change of pivots.** There are at least $l$ free columns of degree at most one in the chosen monomial. Indeed the number of free columns of degree at least two is at most
$$
                 M-j-(b-p-z)\le g-e+2p-2 ,
$$
as the monomial has degree $M-j$ and support $b-p-z$. Now $b-p-(g-e+2p-2)\ge l$ by $p=q+1+l$, $l\le g$ and (5). Enlarge $J_0$ to a set $J$ of $l$ columns using only such low degrees, meaning zero or one.

For each free column its $C$ degree in the chosen coefficient is $q$ plus its free $X$ degree. The equality holds column by column since every eliminated letter supplies a matching $C$ and $X$ entry in the same free column. Scale the top $r$ entries of $C_J$ by a parameter $t$. The order at zero of $f$, taken over the free $X$ coefficients, is at most
$$
            v_0=ql+(l-h)-(h-r)_+\le ql+l-2h+r .                               \tag{9}
$$
Indeed the chosen coefficient has total $C_J$ degree at most $ql+l-h$, with the indicated lower bound on its bottom degree. Scaling retains the original variables, so distinct monomials do not cancel.

Use $P'=J\cup P_0$, where $P_0$ consists of any $r$ members of $P$. Both pivot matrices are invertible at $t=0$, the new one by its invertible diagonal blocks in the order $P_0,J$. Coordinate changes on $V$ are regular in both directions there. The old pivot directions modulo tangents are combinations of the new pivot directions with coefficients regular at zero, given by $C_{P'}^{-1}C_P$. By multilinearity some derivative of order $j$ entirely in $P'$ thus has a restricted free monomial with coefficient of order at most $v_0$. Otherwise the old derivative would have order greater than $v_0$. This uses the differential over the rational function field before setting $t=0$.

**Tracing a contribution.** In the new free coordinates the monomial just found still has at most $z$ missing columns, by the global choice of $z$. Indeed a nonzero scaled coefficient arises from a nonzero generic coefficient. Trace a nonzero contribution to its lowest order back to one monomial of $F$. The top $C_J$ degree of that original monomial is at most $v_0$ since the substitutions are regular and the derivatives act only in $X$. Its original negative degree at $J$ is at most
$$
                              v_0+g-ql\le g+l-2h+r .                            \tag{10}
$$
Write $D$ for its original negative degree on the new free columns, and $w$ for the number of these columns originally occupied. We have
$$
        2w\le D,\qquad b-p-z\le w+M-j-D,\qquad
        D\le 2(g-e-1+p+z).
$$
The support bound counts at most one further site per substituted letter. Adding (10) bounds the negative degree outside the $r$ sites $P_0$ by
$$
           3g-2e-2+3l+3r+2(z-h)\le6g-2e+5r-4 ,
$$
since $z-h\le r-1$. Deleting the $r$ largest entries can only decrease this sum. This proves (8). $\square$

## 4. Two copies when there is a consecutive pair

We prove (7). We give the projection details to specify where the changed numerical conditions apply. Use the [block polynomials and pairing](../repeated-parts/Window.md#4-several-copies-of-the-same-profile) with at most one pair per profile.

Partition the $b$ sites in order into blocks of size $m$, adding the final even remainder to the last block. We may choose the ordering later. The first block uses a symmetric polynomial $D^+(A,Y_1)$ of degree $q+1$ per column and character $\det^m$ on these $r$ rows, such that
$$
              D_0(A)=\left[\prod_{i\ \mathrm{in\ first\ block}}Y_{1i}\right]
                                           D^+(A,Y_1)\ne0 .                    \tag{11}
$$
Here brackets take a coefficient. At $r$ even take the $r$th power of the determinant. At $r$ odd take the product of the $m=r+1$ signed maximal minors, each omitting one column. For the latter case choose $A$ with kernel spanned by the indicators of two equal halves of the columns. The cofactor vector is then a nonzero multiple of the first indicator times the $Y_1$ sum on the second half minus the second indicator times the sum on the first. The product has nonzero squarefree coefficient, as required. Symmetry follows since permuting columns acts on the cofactor vector by permutation and a common sign, with $m$ even.

On each subsequent block of size $m_i$ use a nonzero symmetric polynomial $D_i(A)$ of degree $q$ per column and character $\det^{m_i}$ by the [ground lemma](../unequal-rows/Ground.md). Use the same choice for equal sizes. Write $D_*=\prod_{i\ge0}D_i$ and let $D$ be its full average on the sites. This is nonzero by multiplication in the symmetric algebra on degree-$q$ forms.

For a marked profile write $i,j$ for its two fixed positions of degrees $s,s+1$. Place them in the third block, of size $m>q$. Put
$$
             E_{ji}=\sum_v A_{vj}\partial_{A_{vi}},\qquad
             D'_* = E_{ji} D_*,\qquad D'=\operatorname{Av}_{\mathrm{fix}(i,j)}D'_* .
$$
The operator gives a nonzero result. Vanishing on that block would by symmetry give all off-diagonal column operators zero, hence invariance under $SL_m$. Transitivity on full-row-rank arrays contradicts positive homogeneity. The average on the remaining sites is nonzero by the same multiplication argument, now with two distinguished columns as coefficients. The averages are independent of the order chosen subject to these placements.

For each small profile, pad with zeros to $b$ sites. Use independent inputs from the space counted by $H(\rho)$ to form
$$
                        D f(Y,X)+D'f'((i\,j)Y,X),                              \tag{12}
$$
omitting the second summand if unmarked. Exchanging just the two $Y$ columns compensates the change of $A$ degrees. Average over simultaneous site permutations, then project orthogonally onto invariance under $Y\mapsto Y+LA$ for all $L$. Use the factorial inner product on monomials. This projection preserves the separate row types by unitary equivariance, and the positive and negative column degrees by its action on the positive letters alone and column torus equivariance. It gives the required joint highest type. At a fixed ordered list of negative degrees the average gives (12) before projection up to a common positive factor, since the stabilizer fixes each summand. Distinct profiles remain separate.

### Ordering the blocks

For a fixed $X$ monomial take a nonzero summand of its coefficient in (12), say $Dg_0$ or $D'g_1$. Its $Y$ polynomial is a linear combination of products $G$ of $\beta_1$ initial-row minors of $Y$ of the prescribed column degrees. This follows by matrix Cauchy, expanding column substitutions of a highest product and retaining the given degrees. Fix one such product for a test.

Call a column rich in this product if it has at least two factors which are minors of height one. The minors of height at least two use at most $2g$ entries since they have $g$ entries below the first row. Each occupied column that is not rich occurs at least once in the taller minors and has total degree at most twice its number of occurrences there. Thus all nonrich columns together have degree at most $4g$. There are at least $2m$ rich columns outside the marked pair. Otherwise
$$
                        M\le (2m+1)(U-1)+4g
$$
contrary to (5).

Fill the first two blocks with rich columns outside the pair. Put the marked pair, if present, at the start of the third block. Then put all remaining rich columns, the other occupied columns and finally the empty columns. This may depend on $G$. We have $\ell(\rho)\le M/2\le (b+g)/2$, so by (5) every block touching an occupied column has size $m$ and there are at least three full blocks before the last one.

Remove one height-one factor at each site of the first block. In every subsequent block expand its $A$ polynomial, modified by $E_{ji}$ if appropriate, in products of maximal minors with prescribed column degrees. This again follows by matrix Cauchy. Each term supplies as many determinants as the block size. We claim that each remaining $Y$ minor can be paired with a different $A$ determinant in a block strictly later than every column of that minor.

It suffices to check demand for each block and all later ones, as the eligible sets are nested. The first demand is $\beta_1-m\le b-m$. For a later block touching an occupied site let $z$ be the number of preceding sites. The capacity strictly later is $b-z-m$.

* At $z=m,2m$, at least $2z$ original height-one factors are earlier, so demand is at most $\beta_1-2z\le b-z-m$.
* At $z\ge3m$, if all preceding sites except possibly the marked pair are rich, demand is at most $\beta_1-2(z-2)\le b-z-m$, using $m\ge2$.
* Otherwise all rich sites are earlier. If $z<g+m$, demand is at most $4g\le b-z-m$ since $b\ge5g+2m$. If $z\ge g+m$, use $M-2z\le b-z-m$, since all preceding sites were occupied and have degree at least two.

Blocks beyond the occupied sites have zero demand. This proves the claim.

### The test after projection

Use $D^+$ instead of $D_0$ and the removed height-one factors. In each assigned pair replace
$$
          \det(A_I)\det(Y_{[v],J})
           \quad\longmapsto\quad
           \det\begin{pmatrix}A_I&A_J\\Y_{[v],I}&Y_{[v],J}\end{pmatrix}.
$$
The two sets of sites are disjoint and the result is shear invariant. The original product of the two minors occurs with coefficient one. Every correction moves some $Y$ degree to a later block and strictly increases the sum of its degrees weighted by block number. Both input summands have identical $Y$ totals on every block since the pair stays together. Hence all corrections are orthogonal to (12).

Outside the first block the surviving individual $Y$ degrees select the chosen summand since the marked degrees differ. Inside that block the required degrees force exactly the coefficient (11). We obtain the pairing of $G$ with the chosen $Y$ coefficient times $\langle D_*,D\rangle=\|D\|^2$ or $\langle D'_*,D'\rangle=\|D'\|^2$ as appropriate. The factor is independent of the ordering for each test. Combining these invariant tests with the coefficients of the chosen polynomial yields a positive multiple of its squared norm. This proves injectivity after projection. Lemma 3 preserves the full sum upon restriction to the incidence equations since the negative profiles are unchanged. This proves (7).

## 5. Counting all splits at once

Call the remaining profiles large, so their largest part $k$ satisfies $k\ge U$. We prove
$$
                   \sum_{\rho\ \mathrm{large}}H(\rho)
                              \le\sum_{\sigma\ \mathrm{marked}}H(\sigma).       \tag{13}
$$
If there are no large profiles this is immediate. Otherwise $8M^{2/3}\le U\le M$, so $M\ge512$.

From each large profile draw an edge for each integer $s$ in
$$
                           k/4\le s\le k/3-1
$$
for which none of the three new parts
$$
                            s,\quad s+1,\quad k-2s-1                            \tag{14}
$$
occurs among the other original parts. Replace one largest part by (14), keeping the other parts. The three integers are distinct, since the last is at least $k/3+1$. Each destination is either large or marked. At any edge $\rho\to\sigma$ we have
$$
                                  H(\rho)\le H(\sigma).
$$
Indeed distinguish one largest factor by forgetting the symmetry between it and the other largest factors. Polarize its letters independently in the two alphabets into the specified degrees. Multiplication back recovers the input. All symmetries required at the destination are preserved since none of the new parts repeats. The map intertwines both letter groups and preserves the highest spaces.

There are at least $k/12-2$ candidate integers. At most $4M/k$ old parts could collide with each of the first two entries of (14), and at most $3M/k$ with the last. A given old part excludes at most one choice for each position. Hence the outdegree is at least
$$
        k/12-2-11M/k
        \ \ge\ (1/12-13/512)k
        \ \ge\ 24M^2/U^2 .                                                      \tag{15}
$$
Here $k^3\ge U^3\ge512M^2$ and $k\le M$, so $1\le M/k\le k/512$.

At any destination, a possible value $s$ must be a part at least $U/4$ and the last entry in (14) must be a part at least $U/3$. There are at most $4M/U$ and $3M/U$ choices respectively. Those two values determine the incoming edge by merging the three entries. We count no choice of a distinguished occurrence among equal largest parts of the predecessor. Thus the indegree is at most
$$
                                   D=12M^2/U^2 .
$$
Writing $L_0$ for the sum over large profiles in (13) and $L_1$ for the marked sum gives
$$
       2D L_0\le \sum_{\rho\to\sigma}H(\rho)
                   \le \sum_{\rho\to\sigma}H(\sigma)\le D(L_0+L_1).
$$
This proves (13), even though some destinations still need to split. Combining (6), (7) and (13) proves Theorem 2. $\square$

## 6. An example with nonzero source

For even integers $t\ge1000$ take
$$
       b=6t^3,\qquad q=2,\qquad a=b-2,\qquad g=t^3,\qquad
       \lambda=(2b+g,\ b^{a-3},\ b-g,\ 0).
$$
Here $M=7t^3$, $U\le30t^2$, $m=4$. Consequently $5g+3mU+13q\le5t^3+360t^2+26\le b$. Thus $T\ge S$ throughout this family, at moved mass $7b/6$.

In fact $S\ge P_{\ge2}(b-g)$ where $P_{\ge2}(n)$ counts partitions without parts one. In the source model there is just one negative letter. The balanced quotient is the polynomial ring on centered two-component vectors $z_i=Y_i X_i$ with $\sum z_i=0$. The highest type is $(b,g)$. The determinant of $\sum_i z_i z_i^{\mathsf T}$ is nonzero on spanning centered real tuples and transforms by the determinant squared. Raise it to $g/2$ and multiply by arbitrary symmetric polynomials of degree $b-g$ in the first entries of the centered vectors. These give independent highest vectors for independent choices of the latter polynomials, by the domain property. The symmetric ring on these entries is freely generated in degrees $2,\dots,a$ and $b-g\le a$, proving the lower bound for even $t$.

The same construction at $b=5t^3+400t^2$ gives $M/b\to6/5$ from below with unbounded source multiplicity. Indeed $M\le7t^3$ still gives $U\le30t^2$, so $5g+3mU+13q\le5t^3+360t^2+26\le b$. The two-component determinant argument is unchanged.
