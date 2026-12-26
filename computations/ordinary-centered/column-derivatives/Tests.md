# Testing the marked columns

Use [the notation and inequalities (2)](Proof.md#2-parameters-and-spaces). Let $U=(\ker X)^*$ have dimension $N$ at a general ordinary $r$ by $K$ matrix $X$, with coordinate forms $\ell_i$ and $D=\prod_{i=1}^K\ell_i$. The $d$ extra coordinates are independent. Use $t<d$ of them as marked coordinates. We write $f(Y,Z)$ for the leading coefficient from Section 3 of the main proof, with the $w_e$ treated as parameters. It is highest of type $(b-\delta,\gamma)$, of degree one in each marked positive column and independent of all the other extra positive columns. Suppose
$$
                \operatorname{pr}_{(b,b-\delta,\gamma)}
                      \left(\prod_e A_e\,D(A)\,f(Y,Z)\right)=0.          \tag{1}
$$

## 1. Binary input

For $K\ge12$ even, $N\ge5$, on the general ordinary fiber the kernel of projection of $D(A)H(Y)$ to type $(K,K-\delta)$ is zero for $\delta=1$ and the span of the powers $\ell_i^K$ for $\delta=0$. Here $H$ is homogeneous of degree $K-\delta$. For $N\ge K/2$ this is the [even product theorem](../one-deficit/Comparison.md#3-a-projection-for-a-product-of-linear-forms). For smaller $N$ it follows from the [three-group proof](../three-groups/Proof.md#2-a-projection-in-dimension-five-and-higher) with the following size observation.

The cutoff $24$ there ensures the adjusted balanced list of [first exponents](../three-groups/Three.md#2-the-first-exponent-list) has maximum $M\le K/4$ at $N\ge5$. Here $N\ge6$ gives
$$
                    M\le K/N+1+1/N\le K/6+7/6\le K/4
$$
already at $K\ge14$. Its spread is at most two and the gcd after any deletion is one by the same construction. The coalesced proof uses these properties, and its nontrivial case needs at least four positions. The first variation uses $4M\le K$, $M\ge3$ and at least five positions. The lower-degree argument uses $N\ge5$. This handles $N\ge6$.

For $N=5$ and $K=12,14,16,18,20,22$ the adjusted lists in order are
$$
 (2,2,2,3,3),\ (2,2,3,3,4),\ (2,3,3,4,4),\,
 (3,3,4,4,4),\ (3,4,4,4,5),\ (4,4,4,5,5).
$$
Only the second list violates $4M\le K$. Here any two first exponents sum to at most $K/2$, which suffices. In the [coalesced criterion](../three-groups/Three.md#3-the-projection-criterion) the sum after any one deletion exceeds $K/2$, enough to bound the common ratio by two strictly. The three largest first exponents sum to at most $3K/4$ by the pair bounds. In the case $n_2+n_3>K$ in that proof we have $d_2+d_3\le K/2$ and $h_1>K/2-d_1\ge d_s$ for the chosen $s>3$. This proves the same strict inequalities on the order of contraction. In the first variation at center $j$ the tested entry is at least $K-d_j+1$. Any different center $l$ gives at most $d_j+2d_l-1<K-d_j+1$. There is no product term since $K$ is even. All separation tests then use just the spread bound and $N\ge5$ as before. This proves the binary input.

## 2. Reading the marked columns

Use $d$ minors on the initial rows of $Y,Z$ of heights $h_j=1+\gamma'_j$, including one singleton if $d=s+1$. Let $\mathcal I=(I_1,\ldots,I_d)$ be their ordered column sets. Restrict to choices in which every marked position occurs exactly once among these sets, with all other entries ordinary. Define
$$
          H_{\mathcal I}(Y)=
             \left(\prod_{j=1}^d\det(\partial_{(Y,Z)_{[h_j],I_j}})\right)
                            f(Y,Z) .
$$
This has degree $K-\delta$ in ordinary $Y$ and uses no other variables except the parameters.

**Sufficiency of these coordinates.** The products of the prescribed minors times $K-\delta$ further singleton factors in $Y$ span the highest space by matrix Cauchy, after selecting the prescribed extra degrees. If some mark occurs in a further singleton, choose a prescribed minor that contains no marks. This is possible since $t<d$. Exchange the marked singleton with each column in the chosen minor in turn, summing with determinant signs. The identity is expansion in the columns of the minor, cleared of denominators. It expresses the product as a sum with the mark now in that minor and only ordinary letters in the exchanged singleton. Iteration proves the spanning claim with all marks in the prescribed sets. Hence the displayed differential coordinates determine $f$ by the factorial pairing.

**The order of the tests.** We need to enlarge each prescribed minor by a first row $A$ and one extra coordinate. Order the minors containing marks first. Initially the $d-t$ unmarked extra positions are available. For each minor take an available position as its new column, remove it from the supply and add all marks in that minor to the supply. While visiting minors with marks, the supply never decreases. Afterwards there is exactly one available position per remaining minor. A new column never duplicates a position in its own minor.

Complete this product by any ordinary binary highest test of type $(K,K-\delta)$. The full product is highest of type $(b,b-\delta,\gamma)$. In the pairing with (1) every unmarked extra position has to supply $A$. Inductively in the stated order a mark in a minor whose new column has been forced to supply $A$ must occur there in a $Y,Z$ entry. When that mark is later used as a new column it must therefore supply $A$, since the prescribed total in $Y,Z$ there is one. This determines all $d$ first-row choices. Expanding leaves just the chosen minors, up to a common sign. Thus
$$
                   \operatorname{pr}_{(K,K-\delta)}
                                \left(D(A)H_{\mathcal I}(Y)\right)=0 .    \tag{2}
$$
Section 1 now gives $f=0$ for $\delta=1$. For $\delta=0$ we have
$$
                      H_{\mathcal I}=\sum_{i=1}^K \ell_i^K c_{i,\mathcal I}.
                                                                         \tag{3}
$$
The tensors in (3) transform naturally under changes of ordinary coordinates. Indeed differentiating and recording the alternating slots is the natural polarization and alternation map. The ordinary powers are independent, and the marked degrees are fixed under changes of ordinary coordinates.

## 3. The value and the loss

Suppose $t=0$ and $\delta=0$. In this case all slots are ordinary. Apply [the alternating derivative argument](../free-columns/Proof.md#3-the-free-sites-and-the-binary-projection), equation (9), to (3). For clarity, taking one more $Y$ derivative and alternating into slot $j$ gives zero by the duplicate row. The $K$ powers of degree $K-1$ are independent, so $\ell_i\wedge_j c_i=0$ in every slot, including a possible singleton slot. Thus in coordinates beginning with $\ell_i$ each slot contains that letter. Multiplying the determinants back into the powers reconstructs $f$ up to a nonzero scalar, by the adjoint and irreducibility argument in [the earlier reconstruction](../free-columns/Proof.md#4-the-remaining-powers-on-symmetric-sites). Each of the $d$ slots contributes one more $\ell_i(Y)$ on subtracting $Z_{\cdot i}Y/\ell_i(Y)$ from $Z$. This gives (8) in the main proof, since $K+d=b$.

Here are the details needed to count the parameters. Whenever every two-column deletion preserves rank $r$ the coordinate forms are pairwise nonproportional and nonzero. Their $K$th powers remain independent by interpolation. Solve (3) by a nonvanishing minor on this set and reconstruct the $i$th term separately. Set $Y_i=1$ and $Z_{\cdot i}=0$ in it to obtain $\eta_i$ regularly on that open set. The formulas there follow from the general fiber by density.

On the deleted incidence variety $X_{\widehat i}Z_{\widehat i}^{\mathsf T}=0$ with $X_i$ free, the rank drop $j\ge1$ of $X_{\widehat i}$ has codimension $j(N-1+j-p)\ge N-p\ge2$. The two-column deletion exceptions over full rank have codimension at least $N-1$. The variety is a reduced complete intersection, smooth on the full-rank bundle, and this bundle is dense by varying the excess rows in the kernel of the fixed positive matrix. Thus it is normal and the coefficients extend to polynomials, as in [the deleted calculation](../square-increment/Kernel.md#1-coefficients-supported-at-a-site).

The extraction is equivariant for the excess group, the site torus and site permutations. The $i$th coefficient has degree $b$ in the free column and is balanced and invariant in the other sites. It is highest of type $\gamma$ in $Z$ by the minor formula. The whole list is determined by the first coefficient, and reconstruction recovers the value. The balanced character on $K-1\ge g$ sites is the symmetric algebra on simultaneous powers of degrees at least two, in degree $g$, by [linear-site cancellation](../free-columns/Proof.md#2-when-the-number-of-sites-no-longer-matters). This proves the upper bound by (4) of the main proof.

## 4. The marked coefficients

Now let $1\le t<d$ and $\delta=0$. Assume the vanishing (10) of the main proof when any ordinary $X_j$ is zero and the others span. This hypothesis uses the lower-order coefficients.

Multiply each $c_{i,\mathcal I}$ in (3) by the corresponding product of minors of $Y,Z$ and sum over $\mathcal I$, with increasing orders within the sets. Call the result $Q_i$. If every $Q_i=0$, then $f=0$. Indeed the sum of $\ell_i(Y)^K Q_i$ over $i$ is the product map applied to its adjoint on the tested coordinates. Pairing with $f$ gives the sum of the squared factorial norms of the $H_{\mathcal I}$. These determine $f$. The argument works at each fixed value of the parameters. It requires no wedge identity in a slot containing a mark.

**Polynomial extension.** The $Q_i$ are regular on the bundle over ordinary $X$ retaining rank after every two-column deletion. This follows by solving (3) in local coordinates as in Section 3. The product with the minors is intrinsic by naturality in the ordinary arguments. Unlike the value calculation we use the entire ordinary incidence variety
$$
                         BX^{\mathsf T}=0
$$
on $K$ sites with the $p+1$ rows of $B=(Y,Z)$. The extra positive entries and the vectors $w_e$ are free parameters. The rank drop $j\ge1$ of $X$ now has codimension $j(N+j-p-1)\ge N-p\ge2$. On the full-rank bundle the two-column deletion exceptions again have codimension at least $N-1$. The same reduced complete intersection and normality argument extends $Q_i$ to a polynomial class. No condition is imposed on $Y_i,Z_{\cdot i}$.

The ordinary excess degree of $Q_i$ is $m-t$. Under $X_l\mapsto z_l X_l$ and $B_l\mapsto z_l^{-1} B_l$ on ordinary sites, it transforms by $z_i^K$. Indeed the input is balanced and the distinguished power $\ell_i^K$ in the natural decomposition contributes the inverse character. Thus a representative of these degrees has $X_i$ degree at least $K$ on every monomial. One may take these homogeneous parts of any polynomial representative since the equations are homogeneous for the actions. This step uses the full incidence ring, so $X_i$ need not be an independent variable there.

**The degree contradiction.** Each $Q_i$ vanishes if $X_j=0$ at any ordinary position $j$ and the other columns are general. Indeed $f$ vanishes there by hypothesis, and (3) is still solved uniquely. The matrix with a zero column generically retains rank after any two deletions since $K-r=N\ge5$.

Hold a general ordinary $B$ fixed. Solve for $p+1$ pivot columns of $X$, avoiding $i$. Among the $K-p-1$ free columns, the degree at $i$ stays at least $K$ since it is not replaced. Each other free column must occur in every monomial by the vanishing just proved. To justify specialization with $B$ fixed, at $X_j=0$ the remaining $K-1$ columns form the incidence variety with the $j$th positive column free. Its full-rank part in $X$ is dense by the same dimension condition, and the deletion-open part is dense there. Thus vanishing holds throughout that restriction. We conclude
$$
                  m-t\ \ge\ K+(K-p-2)=2K-p-2
$$
if $Q_i$ is nonzero. Yet $m<2(K-p)$, $t\ge1$ and $p\ge1$ give $m-t\le2K-2p-2<2K-p-2$. Hence $Q_i=0$ for every $i$. This proves the required vanishing of every leading marked coefficient. $\square$
