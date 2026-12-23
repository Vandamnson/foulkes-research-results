# Repeated parts in the ordinary Foulkes comparison near a rectangle

Research draft of 23 December 2026. Work in characteristic zero. The arguments here and the earlier project results they use await independent review.

## 1. A linear increment at fixed gap

Let $1\le a\le b$ and $\lambda\vdash ab$. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
We may assume $\ell(\lambda)\le a$ by Pieri. Pad with zeros to length $a$. The number of boxes moved from the rectangle $(b^a)$ is
$$
 M=\sum_{i=1}^a(\lambda_i-b)_+=\sum_{i=1}^a(b-\lambda_i)_+ .
$$
An empty last row costs $b$. The question here is how much more can move with no restriction on the distribution of the excesses or deficits.

**Theorem 1.** Let $q=b-a\ge1$, $d=q+1$, $m=2\lceil d/2\rceil$ and $K\ge0$ be integral. Suppose $M\le b+K$. Then $S\le T$ provided
$$
 \begin{aligned}
 b&\ge 13q+(21m+2)(m+6K+72q+3) && (b\text{ even}),\\
 b&\ge \min(2d+2,38)d(6K+43q+4)+d(d-1) && (b\text{ odd}).
 \end{aligned}                                                       \tag{1}
$$
For $q=1$ it suffices that $b\ge749+264K$ at either parity.

**Corollary 2.** At each fixed positive gap $q$, a positive fraction of a second row can move for all sufficiently large $b$ of either parity. Uniformly for $1\le a\le b$ and sufficiently large $b$,
$$
              M\le b+\frac{e^{-290}b}{\log b}
                       \quad\Longrightarrow\quad S\le T .           \tag{2}
$$
The logarithm is natural. The constant in (2) only records the dependence on an earlier large-gap bound. We give no practical onset for (2).

**Comparison with earlier work in this project.** For odd $b$, a linear increment at fixed gap is already in [Moving a row and more, Section 12](../rectangle-window/Comparison.md#12-a-linear-allowance-at-fixed-gap-for-odd-width). For even $b$, the earlier [Theorem 1](../rectangle-window/Comparison.md#1-how-far-the-boxes-move) took $\sqrt b\ge10^6(K+(q+1)^2)$. Its splitting step used distinct part sizes. Here we split off many copies of **two**. This needs an estimate for averaging equal factors, and a way to retain polynomials with few occupied sites when the number of positive rows is large. A change of pivot columns supplies the latter. For growing gaps, a smaller initial determinant at even width and a bound on first rows in an exterior power at odd width save a factor of order $q$ in the coefficient of $K$. The result concerns ordinary multiplicities. We make no assertion about maximal rank of a prescribed canonical map at $(a,b)$.

## 2. The range requiring a proof

For odd $b$, the cited Section 12 gives the comparison under
$$
 b\ge 2(q+1)(q+2)(6K+43q+4)+q(q+1).
$$
At $q=1$ this asks for $b\ge72K+566$. We prove the other odd-width bound in Sections 8 and 9.

Take $b$ even from now through Section 7. Let $e=\lambda_a$. The [disjoint transfer bound, Theorem 2](../disjoint-transfer/Surplus.md) treats $e\ge13q$, and for $q=1$ the [two-column argument](../four-slot-transfer/Four.md#1-statements) treats $e\ge2$. Otherwise let $\alpha$ list the positive excesses $\lambda_i-b$ and $\beta$ the positive deficits $b-\lambda_i$, both in decreasing order. Each has size $M$. Put
$$
 \begin{aligned}
 &\beta_1=b-e,\qquad u=M-b+e,\qquad l=\ell(\beta),\qquad p=q+l,\qquad r=q+1,\\
 &L=m+2u+K+3p+4q .
 \end{aligned}                                                       \tag{3}
$$
We have $u\le K+13q$, $l\le u+1$, and $L\le m+6K+72q+3$. Consequently
$$
             M\ge b-13q\ge(21m+2)L,\qquad b\ge M-K\ge(21m+1)L .       \tag{4}
$$
With the improved adjacent hypothesis use $e\le1$, $L\le6K+17$, and $M\ge b-1\ge44L$ instead. We will use $L\ge12$, $m\ge r$, $M\le2(b-p)$ and $M/2\le a$, all immediate from these bounds.

**Polynomial model.** We recall [the mixed model and source restriction](../rectangle-window/Comparison.md#2-matrix-and-polynomial-models). Write $Y,X$ for matrices with $l,\ell(\alpha)$ rows. Columns will be called sites. Use the convention in which the first rows are highest. For the source take $a$ sites, joint highest type $(\beta,\alpha)$ in $Y,X$, and equal degrees in $Y_i,X_i$ at each site $i$. Impose $YX^{\mathsf T}=0$ by quotienting by the entries. For the target use $b$ sites, prepend $q$ rows $A$ to $Y$, write $C=\begin{pmatrix}A\\Y\end{pmatrix}$, and use
$$
       ((b^q,\beta),\alpha),\qquad \deg C_i-\deg X_i=q,\qquad
                         CX^{\mathsf T}=0.                          \tag{5}
$$
In both cases take simultaneous site invariants. These spaces have dimensions $S,T$. Indeed, dualizing the site representation and twisting by $\det^b$ gives these positive and negative labels by rational Cauchy. The permutation character of the twist is trivial for even $b$. The sum of the two row counts is at most the number of sites in each model.

A **profile** $\rho$ is a partition of $M$ with all parts at least two. Write $t=\ell(\rho)$ and $k=\rho_1$. Let $H(\rho)$ count joint highest vectors of types $\beta,\alpha$ before imposing relations, with degree $\rho_i$ in each of $Y_i,X_i$ on $t$ sites, invariant under simultaneous permutations of sites of equal degree. Then
$$
                         S\le \sum_\rho H(\rho).                    \tag{6}
$$
Here is the restriction giving (6). Under the inner product on polynomials with orthogonal monomials of squared norm the product of exponent factorials, take representatives in the joint kernel of the adjoints $\sum_i\partial_{Y_{vi}}\partial_{X_{wi}}$ of the source relations. Symmetric columns form the degree-$a$ piece of the polynomial algebra with one generator $[P]$ for each balanced one-site monomial $P$. Each adjoint acts as a derivation on these generators by differentiating inside the brackets. Set $[1]=1$, which loses no information by homogeneity in the number of sites. The adjoints commute and exponentiate to translate the $[Y_vX_w]$ coordinates freely on this slice. Each orbit meets the locus where all these coordinates vanish, so restriction there is injective on their joint kernel. The restrictions respect both row groups. Group the remaining monomials by the degrees of the occupied sites to obtain (6).

## 3. Choosing the pivot columns after restricting

We strengthen the [earlier restriction lemma](../rectangle-window/Comparison.md#3-a-restriction-lemma). A bound on the number of occupied sites alone will no longer suffice. We need to know where most of the degree is.

**Lemma 3.** Suppose $1\le r\le p$, $b\ge 2p$, $M\le2(b-p)$, and $C$ is a $p$ by $b$ matrix of indeterminates. Let $F(C,X)$ be a nonzero polynomial of total $X$ degree $M$ and total degree $u$ in the last $p-r$ rows of $C$. Every monomial has site differences $\deg C_i-\deg X_i=q$ and no site of $X$ degree one. If $F$ vanishes on $CX^{\mathsf T}=0$ for generic $C$, some monomial of $F$ has sorted $X$ degrees $\rho$ satisfying **both**
$$
 \ell(\rho)\le p+B,\qquad
 \sum_{i>r}\rho_i\le 2B+u+2(p-r),\qquad B=M-b+2p-2 .                \tag{7}
$$

**Proof.** Work over the rational function field in $C$. Write $U$ for the linear space of $X$ satisfying the relations. Let $j\ge1$ be the least order for which some $X$ derivative restricts nontrivially to $U$. It exists by taking full degree derivatives. On $U$ the $j$th differential annihilates any argument tangent to $U$, since the derivatives of order $j-1$ vanish identically there. In particular, for *any* $p$ pivot sites $P$ the coordinate directions at $P$ suffice to test this differential. In each row of $X$ the quotient by the tangent space is identified with the column space of $C$ via $x\mapsto Cx^{\mathsf T}$, and $C_P$ is invertible.

Choose one nonzero restricted derivative $g$ with all differentiations at $P$. Eliminate the pivot variables by
$$
                 X_P^{\mathsf T}=-C_P^{-1}C_{P^c}X_{P^c}^{\mathsf T}.
$$
Over the field in $C_P$, the resulting polynomial in the free $C,X$ columns is homogeneous of total free $C$ degree
$$
                           M-j+q(b-p).
$$
Indeed, each free $X$ degree originally carried one matching $C$ degree besides the $q$ per site. Each surviving pivot $X$ letter supplies one free $C$ letter in the substitution.

Fix a nonzero monomial in those free variables. Choose $p-r$ free sites $J$ of smallest $C$ degrees in it. Their combined degree is at most $(q+2)(p-r)$ by averaging. Scale just the top $r$ entries of each $C$ column in $J$ by an indeterminate $z$. Write $v$ for the order at $z=0$ of $g$ as a polynomial in the free $X$ variables, taking the minimum among its coefficients. Then
$$
                            v\le(q+2)(p-r).                          \tag{8}
$$
The chosen monomial survives since the unscaled indeterminates still distinguish all monomials and the denominators involve only $C_P$.

**Change of pivots.** Let $P'$ consist of $J$ and any $r$ of the old pivots. Both pivot matrices are invertible at $z=0$. For $P'$ this follows from the invertible diagonal blocks of sizes $r,p-r$, with the top entries of the $J$ columns zero. Thus the two free coordinate systems on the relation space are related by linear substitutions regular at zero in both directions. The order $v$ is unchanged in the new coordinates. Modulo the tangent space, each old pivot direction is a linear combination of new ones with coefficients from $C_{P'}^{-1}C_P$, also regular at zero. Multilinearity now gives a derivative $g'$ of order $j$, entirely at $P'$, whose restriction has order at most $v$. These assertions use the differential over the field with $z$ indeterminate. They require no assertion about the rank of the specialized differential at zero.

**Support in the free sites.** Hold $j-1$ of these pivot differentiations fixed. On $U$ the gradient in the remaining row of $X$ lies in the row span of $C$. Whenever $p$ free $X$ columns vanish, its entries there vanish because $F$ has no degree-one sites and those columns were never differentiated before the gradient. Over the field with $z$ indeterminate any $p$ columns of $C$ are independent, so the gradient vanishes. Hence each monomial of the restricted $g'$ uses at least $b-2p+1$ free sites. This follows by setting each possible set of $p$ sites to zero in the free coordinates. It also holds for every coefficient in the expansion in $z$.

Choose a surviving free $X$ monomial at the lowest order of $g'$ and trace one contribution back to a monomial of $F$. Let $t_0,D$ be its number of occupied free sites and total free $X$ degree *before* elimination, relative to $P'$. Then
$$
 D\ge2t_0,\qquad b-2p+1\le t_0+M-j-D .
$$
Thus $D-t_0\le B$, $t_0\le B$, and $D\le2B$. This proves the first inequality in (7). Since the new inverse matrix is regular at zero, no substitution can lower the order already supplied by the top entries of $C_J$ in this original monomial. By (8) their degree is at most $(q+2)(p-r)$. The bottom rows supply at most $u$ more. Subtracting the prescribed difference $q(p-r)$ bounds the original $X$ degree at $J$ by $u+2(p-r)$. Outside the $r$ retained pivots we therefore have at most $2B+u+2(p-r)$ letters, proving (7). $\square$

With (3) and (4), call a profile **retained** if
$$
                       t\ge L\quad\text{or}\quad k<21L .             \tag{9}
$$
For a polynomial as in Lemma 3 with only retained profiles, restriction is injective. Indeed $p+B\le K+3p-2<L$ and $2B+u+2(p-r)\le2K+6p+u\le2L$. In a monomial supplied by (7), the largest $r$ degrees would sum to at least $M-2L\ge21mL$, forcing $k\ge21L$ since $r\le m$. This rules out a relation even between different retained profiles.

## 4. Several copies of the same profile

If $\rho$ has at least $L$ parts equal to two, let $\mathcal P(\rho)$ consist of the even integers $s=4,6,\ldots,6L+2$ for which $s,s+1$ each occur exactly once. Otherwise set $\mathcal P(\rho)=\varnothing$. All the pairs in a profile are disjoint. We claim
$$
              T\ge\sum_{\rho\ \mathrm{retained}}
                            (1+|\mathcal P(\rho)|)H(\rho).          \tag{10}
$$
We use the determinant polynomials of [the earlier construction](../rectangle-window/Comparison.md#5-two-target-polynomials) with a first block of fixed size $m$ independent of $K$, and test all the marked pairs at once.

**Block polynomials.** Let $h$ be the smallest even integer strictly greater than $q$, so $h=m\le2q$. Use an initial block of $m$ sites, followed by blocks of size $h$, adding the even remainder to the final block. These sizes leave many ordinary blocks of size $h$ by (4).

On the initial block take a symmetric polynomial $D^+(A,Y_1)$ of degree $q+1$ per column and row character $\det^m$ in $q+1$ letters, with
$$
                    D_0(A)=\left[\prod_{i\text{ initial}}Y_{1i}\right]D^+(A,Y_1)
                    \ne0.                                          \tag{11}
$$
Here brackets select a coefficient. The coefficient $D_0$ has column degree $q$ and character $\det^m$ in $A$. Only the last row needs to be squarefree in (11). This lets us use the following small blocks.

* If $d=q+1$ is even, take the $m$th power of the determinant on $m=d$ sites. Expansion on the last row gives $m!$ times a product of signed maximal minors of $A$ in (11).
* If $d$ is odd, take $m=d+1$. For the $d$ by $m$ matrix with rows $A,Y_1$ let $p_i$ be the signed maximal minor omitting site $i$. Take $D^+=\prod_i p_i$. Each column occurs $m-1=d$ times, and site permutation just permutes the $p_i$ up to a common sign, which disappears since $m$ is even.

For the second case, specialize $A$ so that its kernel is spanned by the indicator vectors $v,w$ of the two equal halves of the sites. The cofactor vector $p$ is a nonzero linear function of the last row, lies in this kernel and is killed by $Y_1$. Thus it is a nonzero constant multiple of $(Y_1 w)v-(Y_1 v)w$. Indeed $Y_1v,Y_1w$ are relatively prime linear forms. The product of entries consequently gives a nonzero multiple of $(Y_1v)^{m/2}(Y_1w)^{m/2}$, proving (11).

On each subsequent block of size $m_j$ take a nonzero symmetric polynomial $D_j(A)$ of degree $q$ per site and character $\det^{m_j}$ by the [ground invariant lemma](../unequal-rows/Ground.md). Take identical choices for equal sizes. Let $D_*=D_0\prod_{j\ge1}D_j$, and $D$ its full site average. This average is nonzero by multiplication in the polynomial ring on $S^q\mathbb C^q$.

For $s\in\mathcal P(\rho)$ write $i,j$ for the positions of $s,s+1$. Put both in an ordinary block of size $h$. Let
$$
 E_{ji}=\sum_{v=1}^q A_{vj}\partial_{A_{vi}},\qquad
 D_{*,s}=E_{ji}D_*,\qquad D_s=\operatorname{Av}_{\mathrm{fix}(i,j)}D_{*,s}.
$$
The last average fixes both sites individually. The action on the block is nonzero. If it vanished, symmetry would give zero for every off-diagonal column operator, making its polynomial invariant under $SL_h$. Since $h>q$, this group is transitive on full row rank matrices, contradicting positive degree. Averaging on all remaining sites multiplies nonzero polynomials in the symmetric algebra with the two distinguished columns as coefficients. This is still a domain. Thus $D_s\ne0$. Both $D$ and each $D_s$ are independent of the assignment of sites to blocks, subject to the stated placement for that pair.

**Images.** Pad $\rho$ with zeros to length $b$ and take independent inputs $f_0,f_s$ from its space of dimension $H(\rho)$. Form
$$
                 D f_0(Y,X)+\sum_{s\in\mathcal P(\rho)}
                               D_s f_s((i\,j)Y,X) ,                 \tag{12}
$$
where $i,j$ depend on $s$. Each interchange on $Y$ alone cancels the change of site degrees made by $E_{ji}$. Average over simultaneous site permutations, then project orthogonally onto the subspace invariant under all shears $Y\mapsto Y+PA$. This projection commutes with the separate row groups by unitary equivariance and complexification. It preserves the site degrees in $C$ and separately in $X$ and commutes with site permutations. Shear invariance gives precisely the additional raising equations between $A$ and $Y$. The image has the required joint highest type in (5).

At the chosen ordered $X$ degrees only the stabilizer of those degrees contributes to the average. It fixes every summand, since marked positions occur uniquely. The result there, before shear projection, is (12) times a common nonzero scalar. Distinct profiles occupy different lists of $X$ degrees up to ordering.

## 5. Testing all the summands after projection

Take one $X$ monomial coefficient of (12). It is a sum of products $Dg_0(Y)$ and $D_s g_s(Y)$ with $Y$ degrees $\rho$ or one of the indicated interchanges. Fix a nonzero summand. Its $Y$ polynomial is a linear combination of products $G$ of $\beta_1$ initial-row minors of $Y$, with the prescribed column degrees. Indeed the product with column heights given by the diagram of $\beta$ and using first columns at each height generates the highest space under column substitutions by matrix Cauchy. Expand by Cauchy–Binet and retain the specified degrees.

Fix one such $G$. Call a factor of height one a singleton. At most $2u$ column occurrences in $G$ are in factors of height at least two, since $u$ counts the boxes below the first row. We will order the sites so that

* all marked pairs stay together in ordinary blocks after the initial block,
* we can remove one singleton at each initial site, and
* every remaining $Y$ minor can be paired with a distinct $A$ determinant in a block strictly later than every site of the minor.

For the last condition, expand each subsequent block polynomial, including the possible modification by $E_{ji}$ for the chosen term, in products of maximal $A$ minors, retaining its column degrees. The expansion follows by the same Cauchy argument. Each block supplies as many determinants as it has sites. It suffices to check demand from the latest block backwards. If $z$ sites precede a block of size $h'$ we must bound the number of remaining $Y$ minors meeting this block or a later one by $b-z-h'$. Indeed the permissible sets of determinants are nested. At the initial block the count is $\beta_1-m\le b-m$. We always put the occupied sites before the empty ones. By (4), a subsequent block starting among occupied sites has size $h$ and $b-t-h\ge4u$.

**When there are no marks.** Order first the sites with at least two singletons. At an occupied site with fewer, at least one occurrence belongs to a taller minor, so the total degree of all such sites is at most $4u$ and their number at most $2u$. There are at least $m$ sites in the first group. This follows from $t\ge L$ if that holds. Otherwise $k<21L$, and fewer than $m$ such sites would give $M\le21L(m-1)+4u<(21m+2)L$.

For a subsequent block with all $z$ earlier sites in the first group, at least $2z$ original singletons are earlier. Hence demand is at most $\beta_1-2z\le b-z-h$ since $z\ge m\ge h$. Once a site of the second group precedes the block, the total degree left is at most $4u$, which suffices.

**When there are marks.** We have at least $L-2u$ degree-two sites carrying only singletons. Use these for a prefix of whole blocks of length at least $\max(m,K+h)$, stopping at the first such boundary. This uses at most $m+K+2h\le L-2u$ sites. Next place all the marked pairs consecutively starting at this boundary. Since $h$ is even, no pair is split. Complete the ordering with the other occupied sites followed by the empty sites. This works also for an interchanged term since its pair is kept together. Before the prefix ends, use the preceding singleton count. Thereafter $z\ge K+h$, and demand is bounded by
$$
                      M-2z\le b+K-2z\le b-z-h .
$$
Here the earlier $z$ occupied sites each have degree at least two. A block starting after all occupied sites has zero demand.

**The pairing.** The block assignment may depend on $G$, because the averaged polynomials in (12) stay fixed. For the chosen term use the corresponding unaveraged block product. Replace the initial $D_0$ and the removed singletons by $D^+$. Replace each assigned pair by the stacked minor
$$
 \det(A_I)\det(Y_{[v],J})
 \quad\longmapsto\quad
 \det\begin{pmatrix} A_I & A_J\\ Y_{[v],I}&Y_{[v],J}\end{pmatrix}.
$$
The assigned columns $I$ are strictly later than $J$. Every factor is now shear invariant. The original product in this last display has coefficient one. Every other term strictly increases the sum of $Y$ degrees weighted by block number. Terms in $D^+$ keep all their $Y$ letters in block zero. All summands in the $X$ coefficient of (12) have the same block totals, since each marked pair lies in one block. Hence the higher weighted degrees are orthogonal to every summand.

For the surviving terms, the individual $Y$ degrees outside the initial block agree with those of $G$. They distinguish the chosen summand from all others, because the marked pairs are disjoint with unequal entries. The required degrees in the initial block now force exactly the coefficient (11). Thus pairing the invariant test with the coefficient of (12) gives the pairing of $G$ with the chosen $g$ times
$$
        \langle D_*,D\rangle=\|D\|^2
          \qquad\text{or}\qquad
        \langle D_{*,s},D_s\rangle=\|D_s\|^2 .
$$
These are orthogonal averages. Taking the linear combination representing $g$ gives its squared norm times the nonzero factor. This proves joint injectivity after shear projection. All $X$ profiles remain retained, the site differences are $q$, and the bottom $p-r$ rows still have degree $u$. Lemma 3 and (9) preserve the entire sum on passing to (5), proving (10).

## 6. Splitting off a repeated part

Let $W_k=S^k U\otimes S^k V$ for two finite dimensional complex spaces. Realize symmetric powers as symmetric tensors with the induced tensor metric.

**Lemma 4.** Suppose $k\ge s\ge1$, $c\ge0$, and $k>cs$. The map
$$
        W_k\otimes S^c(W_s)\longrightarrow
                    W_{k-s}\otimes S^{c+1}(W_s)                     \tag{13}
$$
obtained by splitting off $s$ letters in each alphabet and averaging the new pair with the other $c$ pairs is injective. With the isometric splitting, the squared norm of the image of $v$ is at least
$$
                         \frac{1-cs/k}{c+1}\|v\|^2 .
$$

**Proof.** Write $w$ for the split tensor. It is invariant on the old $c$ pairs. If $P$ averages all $c+1$ pairs and $\tau_i$ exchanges the new pair with old pair $i$, then
$$
             \|Pw\|^2=\langle w,Pw\rangle
              =\frac{\|w\|^2+\sum_{i=1}^c\langle w,\tau_i w\rangle}{c+1} .
$$
To bound a summand, first use just one alphabet. On $S^k U\otimes S^s U$ the compression of the exchange of the split $s$ positions with an old block of size $s$ has eigenvalues
$$
                 (-1)^i\binom{s}{i}\big/\binom{k}{i},
                 \qquad 0\le i\le s ,                               \tag{14}
$$
omitting absent summands. Indeed, Pieri is multiplicity free with labels $(k+s-i,i)$. On polynomials in two columns $x,z$ the compression is
$$
                       F\longmapsto
               [t^s]F(x+tz,x)\big/\binom{k}{s} .
$$
This averages the choices of the $s$ exchanged positions among $k$. On the highest vector $x_1^{k-i}z_1^{s-i}(x_1z_2-x_2z_1)^i$ the multiplier is $(-1)^i\binom{k-i}{s-i}/\binom{k}{s}$, as asserted. In two alphabets the compressed exchange is the tensor product of these two operators. A negative eigenvalue uses at least one positive index, whose factor has absolute value at most $s/k$. Each summand is therefore at least $-(s/k)\|w\|^2$. This proves (13) and the norm estimate. $\square$

## 7. Paying for every omitted profile

An omitted profile has $t<L$ and $k\ge21L$. Distinguish one largest part by forgetting its permutation symmetry with equal parts. This is an inclusion. Using (13) successively, split off $L$ parts equal to two from it. Before the last step the donor has degree at least $19L+2$ and there are fewer than $2L$ old twos, so all steps are injective. The donor is kept distinguished during this process.

From the remaining donor split off $s,s+1$ with $s$ even, $4\le s\le6L+2$. The residue is
$$
                    k'=k-2L-2s-1\ge7L-5>6L+3 .
$$
Discard a choice if any of $s,s+1,k'$ occurs among the original $t-1$ other parts. Each of those parts excludes at most two choices, since the pairs are disjoint and the residues distinct. Of the $3L$ choices, more than $L$ remain. These last splittings are injective by ordinary polarization and have no new symmetry to impose. Everything is equivariant for the two row groups, so for every resulting profile $\sigma$ with distinguished mark $s$ we have
$$
                            H(\rho)\le H(\sigma).
$$

Count edges from $\rho$ to $(\sigma,s)$. For a given output remove its marked pair and $L$ twos. There are now $t$ parts, since $t=\ell(\sigma)-L-2$. Selecting which one was the residue recovers the original profile by adding back $2L+2s+1$ to it. Thus each output has fewer than $L$ possible inputs. The twos cannot create extra choices because profiles are unordered. Summing along edges gives
$$
 L\sum_{\rho\ \mathrm{omitted}}H(\rho)
       \le \sum_{\mathrm{edges}}H(\rho)
       \le \sum_{\mathrm{edges}}H(\sigma)
       \le L\sum_{\sigma\ \mathrm{retained}}|\mathcal P(\sigma)|H(\sigma).
$$
Together with (6) and (10) this proves the even case of Theorem 1. $\square$

## 8. A first-row estimate in exterior powers

We now improve the odd-width estimate when $q$ grows. In the argument of [Moving a row and more, Sections 8–11](../rectangle-window/Comparison.md#8-odd-width-and-a-change-of-reference), the cost of the final projection was bounded by total degree. We will instead bound the first rows of the representations that need to be projected.

For $H=\mathbb C^d$ call $\lambda_1$ the width of a polynomial $GL(H)$ type $\lambda$. Widths are subadditive in tensor products, since the largest possible degree in the first basis letter is the first row. Take the unitary inner products in which monomials of symmetric powers are orthogonal with squared norms the products of exponent factorials.

**Lemma 5.** Let $v$ be the wedge of $d$ distinct degree-$n$ monomials in $H$, each with exponents at most two. The projection of $v$ onto the sum of types of width at most $18d$ is nonzero.

**Proof.** Normalize each monomial to unit length. Write $N$ for the degree operator in the first letter and let $g$ be unitary. For one normalized monomial $f=x^\alpha/\sqrt{\alpha!}$ and any $j\ge0$, differentiation in the first coordinate after rotation gives, for a unit vector $z$,
$$
 \begin{aligned}
 \left\langle gf,\binom Nj gf\right\rangle
   &=\frac{\|(\sum z_i\partial_i)^j f\|^2}{j!}\\
   &=j!\sum_{|\eta|=j}\prod_i
               \frac{|z_i|^{2\eta_i}}{\eta_i!}\binom{\alpha_i}{\eta_i}
     \le 2^j .
 \end{aligned}                                                       \tag{15}
$$
The derivative monomials for different $\eta$ are orthogonal. For $t=7/5$, expansion of $t^N$ gives $\langle gf,t^N gf\rangle\le5$. On the wedge use the total $N$. The corresponding inner product for $gv$ is the determinant of the Gram matrix of the $d$ vectors $t^{N/2}gf$. Thus it is at most $5^d$ by Hadamard's inequality.

Average over $U(d)$. On a type $\lambda$ of width $D$, the average acts by the trace of $t^N$ divided by the dimension. The subspace of first-letter degree $D$ has dimension $\dim\mathbf S_{(\lambda_2,\ldots,\lambda_d)}(\mathbb C^{d-1})$ by branching. By the Weyl dimension formula its fraction of the whole is
$$
 \prod_{i=2}^d\frac{i-1}{D-\lambda_i+i-1}
       \ \ge\ \binom{D+d-1}{d-1}^{-1}.
$$
The average on this type is at least
$$
            \frac{t^D}{\binom{D+d-1}{d-1}}
           \ \ge\ \left(\frac{t^{D/d}}{e(1+D/d)}\right)^d .
$$
Here $e$ in the exponential estimate denotes Euler's number. The expression inside parentheses is increasing for $D/d\ge18$ and exceeds $5$ there since $(7/5)^{18}>5\cdot3\cdot19$. If every component had width greater than $18d$, the upper bound on the unit wedge would fail. $\square$

**Two choices of determinants.** Put $x_*=x_1\cdots x_d$, let $F$ extract its coefficient in $S^dH$, and let $G$ be a variable functional on $S^dH$. Define two lists of $d$ functionals by
$$
  L_i^-(p)=G(x_i p),\quad p\in S^{d-1}H,\qquad
  L_i^+(p)=G(\partial_i p),\quad p\in S^{d+1}H .
$$
Choose $v_-,v_+$ to be the projections from Lemma 5 of $\bigwedge_i(x_*/x_i)$ and $\bigwedge_i(x_*x_i)$, respectively. Put
$$
       P(G)=(\bigwedge_i L_i^-)(v_-),\qquad
       Q(G)=(\bigwedge_i L_i^+)(v_+),\qquad R(G)=G(x_*).
$$
At $G=F$ the two wedges of functionals extract the original wedges of monomials up to nonzero constants. By orthogonality their values on the projections are nonzero. The two maps into ground polynomials are equivariant with factors $\det H$ and $\det H^*$ respectively, since the list of multipliers is a basis of $H$ and the list of derivatives a basis of $H^*$. Thus the widths in $P,Q$ are bounded by $18d+1,18d-1$. Normalize the product
$$
              \Delta=PQR/(PQR)(F).
$$
It has ground degree $2d+1$ and width at most $37d$.

A projected wedge need not be decomposable. For a functional $T$ in the same space as one list $L_i$, let $D_i(T)$ replace $L_i$ by $T$ in the wedge evaluation, and $D$ denote its original value. Alternation alone gives
$$
              D_i(T+\sum_j c_j L_j)=D_i(T)+c_iD .                  \tag{16}
$$
This will take the place of solving a square system with fixed coordinate rows.

## 9. Applying the width estimate for odd b

Let $b$ be odd and $d=q+1$. Put $c=b+1$, $e=\lambda_a$. Delete the last row and take the deficits and excesses of the other rows from $c$,
$$
 \sigma=(c-\lambda_{a-1},\ldots,c-\lambda_1)_+,\qquad
 \theta=(\lambda_1-c,\ldots,\lambda_{a-1}-c)_+,\qquad
 h=|\sigma|,\quad v=|\theta|,\quad w=h+v .
$$
The size identity is $e+v-h=d$. We claim
$$
                  b\ge38dw+d(d-1)\quad\Longrightarrow\quad S\le T . \tag{17}
$$
To deduce (1), take $e<13q$ by the disjoint transfer bound and $S>0$. As in [the old exterior count](../rectangle-window/Comparison.md#8-odd-width-and-a-change-of-reference), at reference $b$ there is at most one empty mode in an alternating monomial. There are at least $2a-2-M$ degree-one modes, and at most $u=M-b+e$ of them use a deficit letter other than the first. The rest require distinct excess letters. Thus $\ell(\alpha)\ge2a-2-M-u$ and
$$
          v=M-\ell(\alpha)\le3K+15q+2,\qquad
          w=2v+e-d\le6K+43q+4 .
$$
Here $e<b$ in the range of (1). Together with the older odd bound, (17) gives the assertion.

**Slice and injection.** We detail the changes from [the normalization and lifting construction](../rectangle-window/Comparison.md#9-normalization-with-a-degree-bound). At the even reference $c$ both models are symmetric. Use core letters $x$ of dimension $D=1$ in the source and $D=d$ in the target, and letters $Z,X$ of types $\sigma,\theta$. A mode of bidegree $(s,t)$ is a bracket
$$
                [p(x)Z^\eta X^\nu],\qquad
      |\eta|=s,\quad|\nu|=t,\quad \deg p=D+t-s .
$$
The ground modes are $(0,0)$. We use the polynomial algebra on the modes, truncating the list of generators at $s\le\max(h,1)$, $t\le\max(v,1)$. The equations besides the separate highest conditions are kernels of derivations induced inside the brackets by
$$
       A_{ij}=x_i\partial_{Z_j},\qquad
       B_{ik}=\partial_{x_i}\partial_{X_k},\qquad
       C_{jk}=\partial_{Z_j}\partial_{X_k}.                          \tag{18}
$$
These are the raising and contraction equations of the mixed model. In the target tensor also with an auxiliary $S^e H$, untouched by (18), and seek combined core type $\det^c$. This exactly selects $(c^{d-1},c-e)$ before tensoring, by duality. The corresponding source core weight is $c-e$ in one letter.

In the source, restrict to ground value one and set all modes in the three bidegrees
$$
                           (1,0),\ (0,1),\ (1,1)                      \tag{19}
$$
to zero. Restriction on the joint kernel in fixed site degree is injective. With one core letter the first two sets can be translated independently by $A,B$ at nonzero ground, then the third by $C$. Homogeneity restores the ground coordinate. Each remaining monomial consists of $k\le w$ nonground modes.

Pass to the target by multiplying the core monomial inside each remaining bracket by $x_2\cdots x_d$. Tensor with $x_1^e$ and apply the product of the $d-1$ operators $x_i\partial_{x_1}$ for $2\le i\le d$ in the combined action, then average over core permutations. The combined weight changes from $(k+d,k,\ldots,k)$ to $((k+1)^d)$. This is the injective map of [Section 10 of the earlier draft](../rectangle-window/Comparison.md#10-putting-the-source-on-the-target-slice). Indeed the coefficients are nonnegative on monomials and some coefficient is positive. Forgetting all core powers recovers the multiset of source $Z,X$ monomials, hence the entire source monomial. The construction is equivariant in $Z,X$ and uses none of (19). Call its output $f_k$.

**Lifting from the slice.** In the target, (19) may contain many more coordinates than we can translate. We will only need to recover the input where *all* of (19) are zero. For a dual point with ground $G$ and $\Delta(G)\ne0$, the first set for each $Z_j$ is a functional on $S^{d-1}H$ translated by the list $L_i^-$. The second set for each $X_k$ is a functional on $S^{d+1}H$ translated by $L_i^+$. Act by the first two families of exponentials to set their respective $D_i(T)$ in (16) to zero. The parameters are unique with denominators $P,Q$. These actions leave each other's selected coordinates alone. Now use the third family to kill $[x_* Z_jX_k]$, whose translation coefficient is $R$. The only nonzero commutators up to order are $[B_{ik},A_{i'j}]=\delta_{ii'} C_{jk}$. Hence ordered exponentials parametrize the orbits, and each orbit meets the selected conditions in just one point. This normalization is invariant along orbits, respects the $Z,X$ groups and is the identity wherever all of (19) vanish.

The third parameters have denominator dividing $PQR$, since before this last translation a term of bidegree $(1,1)$ can use at most one parameter of each preceding family. All parameters have site degree zero. A normalized mode of bidegree $(s,t)$ uses at most $s+t$ parameters per term. Pull back $f_k$ by normalization and multiply by $\Delta^w R^{w-k}$. This clears all denominators and gives a polynomial of site degree
$$
                           b_0=(2d+2)w
$$
in the kernel of (18). The combined core degree is $d(b_0+1)$ by the weight identity. On setting (19) to zero, keeping $G$ variable, it restricts to
$$
                         \Delta^w R^{w-k} f_k .                     \tag{20}
$$

**Truncating the lift.** The restriction setting (19) to zero is core equivariant because it sets entire bidegrees to zero. In (20) the width is at most
$$
               37dw+d(w-k)+d(k+1)=(38w+1)d\le c
$$
by Section 8 and (17). Project the lift to its core isotypic components of width at most $c$. This preserves the joint kernel since (18) is stable as a system under the core group. It also preserves (20) by equivariance of the restriction. This argument bounds only the width needed to recover the input. The full rational normalization need not satisfy the width bound. Sum the truncated lifts over $k$ to get $P_0$.

**The final projection.** Put $m_0=b_0+1$, $n=b-b_0$, so $n+m_0=c$ is even and $n\ge d(d-1)$ by (17). Consider the matrix coefficients $f(g)$ of the combined action on $P_0$, allowing arbitrary linear functionals. For $g\in SU(d)$ let $F\cdot g$ act by $p\mapsto F(gp)$. Write $\mathcal L$ for the monomial matrices in $SU(d)$, $\chi$ for the sign of their permutations, and use Haar probability measures.

There is a single ground polynomial $Q_0\in S^n(S^d H)$ giving, for all these coefficients,
$$
     \int_{SU(d)} Q_0(F\cdot g) f(g)\,dg
                    =\int_{\mathcal L} \chi(l)^n f(l)\,dl .         \tag{21}
$$
Indeed, as in [the earlier exact projection](../rectangle-window/Comparison.md#11-an-exact-projection-using-products-of-forms), let $f_{\mathcal L}(g)$ be the average of $\chi(l)^n f(lg)$ over $\mathcal L$. The key change is that the conjugate of $f_{\mathcal L}$ on $SU(d)$ is represented by a homogeneous polynomial of degree $dn$ in the entries of $g$. Each type $\gamma$ occurring has size $dm_0$ and width at most $c$, so the dual twisted by $\det^c$ is polynomial of degree $dc-dm_0=dn$, with label $(c-\gamma_d,\ldots,c-\gamma_1)$. Its matrix coefficients give the conjugates by unitarity.

Average this polynomial on the left by the determinant-one diagonal unitary group to retain degree $n$ in each row without changing the values on $SU(d)$. Permuting rows by $\pi$ can be corrected into $SU(d)$ by a diagonal unitary of determinant $\operatorname{sgn}\pi$. The correcting factor contributes $(\operatorname{sgn}\pi)^n$ by the row degrees, exactly the character of the corrected permutation. We may therefore symmetrize the polynomial in its rows. By [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex), $S^n(S^d H)\to S^d(S^n H)$ is surjective. Thus the conjugate has the form $Q(F\cdot g)$, since on a pure power $z^d$ the functional $F\cdot g$ takes the value $d!\prod_i(gz)_i$.

If a coefficient function in the span under consideration pairs to zero with every such multiplier, it pairs to zero with $\overline{f_{\mathcal L}}$. This gives $\|f_{\mathcal L}\|^2=0$, since the character average is an orthogonal projection. The right side of (21) is $f_{\mathcal L}(1)$ and therefore vanishes on the common kernel. Finite-dimensional duality proves (21) with one $Q_0$.

Multiply $P_0$ by $Q_0$ and average over $SU(d)$. Ground multiplication preserves (18), and the average selects the determinant character of exponent $c$ by total degree. Evaluate at ground $F$ with (19) zero. For each coefficient evaluated there, write $l=\zeta k'$ with $\zeta^d=\chi(l)$, so $k'$ is a permutation times a determinant-one diagonal matrix. It fixes $F$ and preserves the vanishing of (19). At this ground value (20) equals $f_k$, invariant under $k'$ by weight and averaging. Thus $f(l)=\chi(l)^{m_0} f(1)$. Since $n+m_0$ is even, (21) recovers exactly $f(1)$. This recovers the entire injection on the source slice, proving (17) and completing the odd case. $\square$

## 10. Varying the gap

Since $m\le q+2$ and $d=q+1$, both coefficients of $K$ in (1) are at most $456q$. At fixed $q$ take, for example, $K=\lfloor b/(1000q)\rfloor$. This proves the first assertion of Corollary 2.

For (2) set $y=\log b$, $C=e^{280}$, $c=e^{-290}$ and $K=\lfloor cb/y\rfloor$. Equality holds for $a=b$ or $a=1$. For $2\le a\le\sqrt b$ apply quadratic stabilization. Suppose $a>\sqrt b$ and $q\ge1$. Use [Orders of minors, Theorem 1](../orbit-orders/Orders.md#1-two-bounds) with
$$
             N=ab-M,\qquad W=\min(b,\lambda_{\lfloor b/2\rfloor+1}).
$$
It suffices that $qN\ge C b^2y^2$ or $qW\ge Cby$. Here $M\le2b$ for large $b$. If $q\ge b/4$, then $qN/b^2\ge(a-2)/4$ suffices eventually. If $q<b/4$, there are at least $b/4$ rows from index $\lfloor b/2\rfloor+1$ through $a$, each with deficit at least $b-W$. Hence $W\ge b-8$, and $q\ge2Cy$ suffices eventually.

For $q<2Cy$, the part of either sufficient threshold in (1) involving $K$ is at most
$$
                      456qK\le912 C c b < b/2 .
$$
All other terms are $O(y^2)$ with absolute constants. This finishes Corollary 2. $\square$

## 11. An example and the remaining gap

In the [even family from the earlier draft](../rectangle-window/Comparison.md#13-two-families-with-positive-source) take $s\ge1$, $b=1600s$, $a=b-1$, $d_*=b/2+s$ and
$$
             \lambda=((b+2)^{d_*},b^{a-d_*-s-1},(b-2)^s,0).
$$
The excess and deficit partitions are $(2^{d_*})$ and $(b,2^s)$. Here $M=b+2s$ and $b\ge749+264(2s)$, so Theorem 1 applies with linearly many short rows. The square-root hypothesis of the earlier Theorem 1 fails. This is a comparison of two sufficient conditions, with no assertion that other arguments miss the example.

The source is positive. Square the $X$ determinant on the first $d_*$ sites, multiply by the square of the $Y$ determinant on the first $s+1$ sites and by $Y_{1i}^2$ for $s+2\le i\le d_*$, and average over sites. Choose real $Y$ with every $s+1$ columns independent and first row nowhere zero. On the first $d_*$ sites take $X$ to be the identity and use the remaining $a-d_*\ge s+1$ sites to solve $YX^{\mathsf T}=0$. One summand is positive and every other summand is nonnegative, so this highest vector survives the quotient.

The range in (1) still excludes two empty rows, which cost $2b$. In particular the argument does not resolve the unrestricted ordinary Foulkes conjecture.
