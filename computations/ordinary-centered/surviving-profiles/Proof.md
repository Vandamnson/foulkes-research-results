# Degree profiles of surviving products of determinants

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Three profile results

Fix $r\ge1$. In the polynomial ring $R$ on countably many columns of height $r$ let $I$ be any ideal invariant under finite permutations of the columns. Call a product of maximal minors surviving if it is outside $I$. At order $k$, the number of minors, write $d_i$ for column degrees. Set
$$
              N_j=\#\{i:d_i\ge j\},\qquad \sum_{j\ge1}N_j=rk .
$$
In particular one may take the ideal of [eventual vanishing of complementary determinant differentials](../simultaneous-splitting/Proof.md#6-omission-products). No invariance of $I$ under mixing columns is assumed. All maxima are at fixed order among surviving products, taking only orders where these exist.

**Theorem 1.** For each $t$ the entire set of attainable
$$
                             (k,N_1,\ldots,N_t)
$$
is semilinear. That is, it is a finite union of translates of finitely generated additive monoids of nonnegative integer vectors. In particular every finite list of integral linear objectives on the profile, maximized lexicographically, has eventually affine optimal values on residue classes of $k$. One can also restrict the profiles by finitely many linear inequalities and use finitely many affine pieces for the objectives, on regions specified by such inequalities. Coefficients may be rational.

Fix any such initial list of objectives and restrictions depending on counts through a fixed $t_0\ge1$. By increasing $t_0$ we can omit any unwanted initial thresholds. For example we may maximize the sum $H_c$ of the largest $k-c$ degrees, for a fixed nonnegative integer $c$ and $k$ sufficiently large. Pad by zeros. For $k\ge(r+1)c$,
$$
      N_{r+1}\le k-c,\qquad H_c=rk-\sum_{j=1}^r(N_j-k+c)_+ .           \tag{1}
$$
Here $x_+=\max(x,0)$. The identity follows by counting the entries outside the selected positions one layer at a time.

**Theorem 2.** After optimizing the initial list, either of the following additional rules can ensure that every maximizer has at most $P$ labels of degree at least $D$, for fixed integers $D>t_0,P$ independent of $k$.

1. Maximize $N_{t_0+1},\ldots,N_D$ in that order, comparing the smaller threshold first.
2. Maximize a **single** sum $\sum_{j=t_0+1}^D w_j N_j$ for suitable fixed positive rational weights. The weights can be taken to have arbitrarily small sum, and each successive weight can be required to be less than any prescribed positive fraction of its predecessor.

The cutoffs need not be the same for the two assertions. Further tie rules are allowed. The second assertion requires a choice of weights. It does not assert that one scalar sum always implements an entire lexicographic order.

The reason to want a single sum is simple. Eliminating a label of degree tending to infinity and increasing arbitrarily many degrees below $D$ by one can lose at most a fixed amount from one label. Gains from the other labels can outweigh that loss, even at later thresholds. This is useful in [receiver calculations](../ternary-bound/Proof.md#4-the-receiver-counts) in which a large degree is replaced by a bounded degree.

**Proposition 3.** For each $r\ge3$ there is a permutation-invariant ideal such that maximizing $H_1$ and then directly minimizing $W=\sum_i d_i^2$ has a different behavior. In every such minimizer the number of degrees above any fixed sufficiently large bound is $\Theta(k^{2/3})$. Also, for every fixed integer $T\ge3$,
$$
             \lim_{k\to\infty}\frac1k
               \min_{H_1\ {\rm maximal}}\sum_i(d_i-T)_+
                          = r-3+\frac1{T-1}.                           \tag{2}
$$
These examples concern abstract ideals. We have no realization of them by ordinary Foulkes failures.

## 2. Redirecting occurrences of a column

Use the fixed-row Noetherianity theorem, for example [Draisma, Theorem 2.3](https://arxiv.org/pdf/1310.1705#page=10), also in the version with finitely many fixed variables from [the splitting argument](../simultaneous-splitting/Proof.md#2-two-finiteness-facts). We give the local argument underlying both the semilinear description and the selection rule.

Fix $s\le r$ pivot labels $B$ and a minor $\Delta$ on them in $s$ rows, allowing $\Delta=1$ for $s=0$. Choose an additional label $i$. In $M=(R/I)[1/\Delta]$ solve in the pivot rows to write
$$
                           x_i=\sum_{b\in B}c_b x_b+v_i ,
$$
where each coordinate of $v_i$ is zero or a signed bordered minor divided by $\Delta$. Put $J=(\text{coordinates of }v_i)$ and $T=\{f\in M:J^a f=0\text{ for some }a\}$.

There is a uniform integer $L\ge1$ such that
$$
                              T\cap J^L=0 .                            \tag{3}
$$
Indeed $M$ is equivariantly Noetherian under permutations fixing $B$ and $i$. Localization is a quotient after adding one fixed variable for the inverse. Thus $T$ is generated by finitely many orbits and is killed by one power $J^a$. Also $M[Ju]\subset M[u]$ is equivariantly Noetherian by adding a fixed variable per generator of $J$. Its stable homogeneous ideal $\bigoplus_{n\ge0}(T\cap J^n)u^n$ has finitely many homogeneous generators up to relabeling. Above their maximum degree plus $a$, its homogeneous components vanish. There are only finitely many pivot choices up to relabeling and row choice, so take a common $L$.

Suppose a bracket product $G$ remains nonzero in $M$ but becomes zero after inverting any one of the bordered minors adjoining $i$ and another row. For $s=r$ the additional condition is vacuous. Then $G\in T$ since each of the finitely many residual coordinates kills it to some power. Suppose $d_i\ge l+L$ for a nonnegative integer $l$. Leave $l$ occurrences of label $i$ intact and substitute the displayed expression in all others.

Terms with at least $L$ residual entries belong to $J^L$. In the other terms substitute back $v_i=x_i-\sum c_b x_b$. If all resulting bracket products were zero in $M$, we would have $G\in T\cap J^L$, a contradiction. Thus some product survives the redirection of one or more occurrences of $i$ to pivot labels and has degree between $l$ and $l+L-1$ at $i$. Its order stays the same and only the pivot degrees can increase. For the empty pivot this means the assumptions were impossible. The use of scalar coefficients in this argument only takes place in the localization. The selected bracket product itself survives in $R/I$.

## 3. Finite descriptions

### 3.1. Bounded degrees outside fixed positions

Fix $t\ge1$. Every attainable profile through $N_t$ has a representative with at most $r$ degrees at least $t+L$. Otherwise, among the labels with degrees at least $t+L$, choose a largest pivot minor for which localization preserves $G\ne0$. The empty choice is available. There is an additional such label $i$. Maximality gives the bordered-minor condition of Section 2. Redirect with $l=t$. This preserves all counts through $t$ and decreases the number of labels at or above $t+L$. Iterate.

Use $r$ fixed labels for the exceptional positions, allowing unused ones. Call them centers. The remaining positions are ordinary, of degrees bounded by $t+L$. We now replace these representatives by products from a finite list, preserving **every individual degree** of the representative.

Keep the center columns as vector arguments. Extend separately from the powers of the ordinary columns of degree $d$ to multilinear inputs in $\operatorname{Sym}^d\mathbb C^r$. This is the elementary identification of the dual of a symmetric power with homogeneous forms. The extension is invariant under $\mathrm{SL}_r$.

As in [the short-list argument](../ternary-bound/Proof.md#21-splitting-the-columns), use finite multihomogeneous generators of the special linear invariant ring on the centers and lists of ordinary tensors of length their respective dimensions. Linear mixing within each ordinary type gives generators on lists of arbitrary length. To recall why, use the factorial polynomial metric at fixed center degrees and type degrees. If an invariant is perpendicular to the translates of the short-list subspace, its restriction to the short lists is zero. Indeed setting the other inputs to zero and ignoring them thereafter is orthogonal projection, and it preserves invariants. This holds after every unitary mixing of each list. Every list can be brought to a short list by such mixing, so the invariant is zero. Lists can be padded by zeros.

In an expression in the mixed generators take the components of degree one at each ordinary argument. The ordinary arguments of the individual factors are then disjoint. Return to column powers and use the invariant theorem for vectors to expand each factor in brackets. The generators have bounded total weighted degree, giving a fixed bound on the order of each factor. Some term survives since the starting product does. The only mixing here was in polynomial identities before reducing modulo $I$.

A **template** is one of the resulting bounded products of brackets, with its center labels specified and its other labels taken up to renaming. There are finitely many possibilities. Copies share the centers and use mutually disjoint sets of ordinary labels. Include positive-order templates only.

### 3.2. Multiplicities of templates

The surviving multiplicity vectors of a finite list of templates form a downward closed set in $\mathbb N^n$, since we can drop factors. By Dickson's lemma its complement is a union of finitely many translated positive orthants. Thus the set itself is a finite union of boxes whose coordinates have finite or infinite upper bounds. This follows by taking intersections of the unions of coordinate bounds given by negating membership in the respective orthants.

Subdivide each box, fixing each finitely bounded coordinate exactly and splitting every unbounded coordinate into exact values below $t$ and the range at least $t$. On a resulting piece any center occurring in a template of variable multiplicity has degree at least $t$, so it contributes constantly to the truncated counts. The other center contributions are fixed too. Order and ordinary counts are additive in the multiplicities. Thus each piece gives a translate of a finitely generated additive monoid. Conversely all these products are allowed. This proves the first assertion of Theorem 1.

### 3.3. Optimization

Imposing a finite system of rational linear inequalities on a semilinear set preserves this description. On each translate use generator multiplicities and nonnegative slack variables after clearing denominators. For the resulting integer system the nonnegative solutions are translates of the nonnegative homogeneous solution monoid by the finitely many coordinatewise minimal solutions. The homogeneous monoid is generated by its finitely many minimal nonzero elements, by subtraction and Dickson's lemma. Projection gives the assertion. Congruence restrictions work as well by splitting generator multiplicities into residue classes. We can carry along any fixed profile coordinates and append rational piecewise affine objectives, scaled to integer coordinates. For signed objectives add a sufficiently large multiple of $k+1$ to keep these coordinates nonnegative, which does not affect their fixed-order comparisons.

In one translated monoid discard the zero generators. Every remaining generator has positive order since the fibers are finite. Among them choose one of order $a$ with lexicographically greatest ratio of objective vector to order. In a maximizing representation any generator of strictly smaller ratio occurs fewer than $a$ times. Otherwise replace $a$ copies of it, of order $b$ each, by $b$ copies of the chosen generator to improve the objective.

There are finitely many possible multiplicities of the inferior generators. For each such choice the remaining generators have a common ratio. Their orders form an eventually periodic set, since adding the chosen order $a$ is always possible and the least attainable order in each residue starts a full progression. On each such progression the objective is affine in $k$. Comparing the finitely many affine candidates on a common period gives the eventual assertion of Theorem 1. Singleton translates contribute only at finitely many orders. Moreover the profiles attaining all the prescribed optima are again semilinear by imposing the resulting affine equations on each progression. $\square$

## 4. A uniform number of degree intervals

Let
$$
                         b_0=t_0+L+1 .
$$
After the initial choices, suppose we optimize either the whole ascending list of counts starting at $N_{t_0+1}$, or a finite prefix through $D$ by the lexicographic rule or a strictly decreasing list of positive weights. The whole list comparison makes sense since $N_j=0$ for $j>k$.

**Lemma 4.** There cannot be $r+1$ attained degrees
$$
                b_0\le d_1<\cdots<d_{r+1},
                \qquad d_{j+1}-d_j\ge L+1,                            \tag{4}
$$
where in the finite case we require $d_r+1\le D$.

**Proof.** Attempt to build a pivot minor leaving the product nonzero on localization, one column at a time in the order (4). The empty pivot works. The first column admits a pivot since otherwise Section 2 applies with no pivots and $l=0$, an impossibility.

Given a working pivot on the first $j$ columns, suppose no bordered extension to the next column works, including the case $j=r$. Section 2 with $l=d_j+1$ yields a surviving product redirecting some $R'>0$ occurrences from the next column to those pivots. The changed degrees all stay above $t_0$, so the initial objectives and restrictions are preserved.

The $R'$ increases in cumulative counts occur at thresholds which, in ascending order, are at most $d_j+1,\ldots,d_j+R'$. This follows by adding the units one at a time to degrees initially at most $d_j$. The $R'$ losses occur at consecutive thresholds starting strictly above $d_j+1$, since the source retains at least $d_j+1$ occurrences. This improves the lexicographic order. It also strictly improves the weighted sum, extending the weights by zero beyond $D$. Indeed pair the changes in ascending order. Every paired gain has at least the weight of its loss and the first pair gives a strict gain. The contradiction would force a working minor of size $r+1$. $\square$

### 4.1. The lexicographic rule

In a maximizer for the whole list, all degrees at least $b_0$ are covered by at most $r$ intervals of width $L$. Start with the smallest such degree, cover through that degree plus $L$, and repeat on uncovered degrees. More than $r$ starts would contradict Lemma 4.

If no uniform cutoff and count existed, we could choose full maximizers with more than $n$ degrees exceeding $n$ for arbitrarily large $n$. Pass to a subsequence with a fixed number of intervals and each starting point either fixed or tending to infinity. Choose a fixed $D$ above every fixed interval and the initial bounded range. Then $N_D$ is unbounded, but all degrees it counts tend uniformly to infinity. As the total degree is $rk$, we have $N_D=o(k)$. Every full maximizer optimizes the finite prefix through $D$. By Theorem 1 its $N_D$ is eventually affine on residue classes, contradicting unbounded sublinear growth.

Thus some fixed cutoff and count suffice. At each order every maximizer of the prefix through that cutoff shares its last count with a full maximizer. This proves the first rule in Theorem 2.

### 4.2. Limiting profiles on progressions

One cannot simply replace all lexicographic comparisons on unbounded integer vectors by fixed scalar weights. For the second rule we first take limiting profiles **after** imposing the exact initial objectives and restrictions.

At any fixed $t>t_0$ consider all
$$
                  k^{-1}(N_{t_0+1},\ldots,N_t)
$$
at each allowed positive order. On each of finitely many arithmetic progressions these finite sets converge in Hausdorff distance to a finite union of rational polytopes, ignoring empty progressions and finitely many orders.

Indeed use Section 3.3 and a period divisible by the positive orders of every generator in every translated monoid. On a fixed residue a translate with at least one such point and at least one generator contributes at every sufficiently large order, since adding that period is possible. The limit for this translate is the convex hull of the ratios of its generators. For the upper inclusion the translation contributes only $O(1/k)$. For the lower one start at one fixed point in the residue, and fill the remaining order in blocks of the period. Each block can use only copies of any one of the generators. Allocate the blocks in the desired convex proportions, rounding counts with bounded errors. This gives the whole convex hull to within $O(1/k)$, uniformly in the proportions.

The limits are compatible with projection to an earlier prefix after refining the periods. Indeed the exact finite sets project onto the earlier sets at every order, so their limits project onto the earlier limits too. Consequently the lexicographically greatest point of a longer limiting set projects to the lexicographically greatest point of each earlier one. This compares **limiting** sets. The limit of exact lexicographic maximizers need not give the lexicographic maximum of a limiting set.

For every fixed $t$ there is therefore a $\delta_t>0$ such that if the last coordinate of this lexicographically greatest point is positive, it is at least $\delta_t$, uniformly over all the progressions and any later refinements. Take the smallest positive value, or one if none occur.

### 4.3. One weighted sum

Choose $\ell_1=b_0$ and successively choose $r+1$ more fixed thresholds so that
$$
               \ell_{i+1}-L-1>\max(\ell_i,2r/\delta_{\ell_i})
                  \quad (1\le i\le r+1).
$$
Put $D=\ell_{r+2}$. On all progressions for this last threshold choose a **common** strictly decreasing positive rational weight vector making the lexicographically greatest limiting point the unique scalar maximizer in each limiting set. This is possible by comparing finitely many vertices, using successive powers of a sufficiently small positive rational number. The lexicographic maximum is one of the vertices, and a strict advantage over every other vertex suffices on the entire union. A common scaling is harmless.

Every sequence of exact weighted maximizers on one progression converges after normalization to that unique point. This follows immediately from the convergence of the feasible sets and compactness. If $N_D$ were unbounded among the maximizers, then on some progression the limiting last coordinate would be positive. Indeed the profile set of exact maximizers is semilinear by Section 3.3, and the largest $N_D$ on it is eventually affine on residue classes after a further refinement. An unbounded such value has positive slope.

On this progression each earlier limiting coordinate at $\ell_i$ is positive since the counts decrease with the threshold. It is at least $\delta_{\ell_i}$ by projection. Thus for large orders every maximizing profile on the progression has a degree in each of the $r+1$ intervals
$$
                            [\ell_i,\ell_{i+1}-L-2] .
$$
Otherwise its count at $\ell_i$ is at most $rk/(\ell_{i+1}-L-1)$ by the total degree, less than $\delta_{\ell_i}k/2$. These intervals give forbidden degrees in Lemma 4 and the first $r$ are strictly below $D$. This proves the second rule in Theorem 2. $\square$

### 4.4. A consequence for replacing one large degree

Suppose the initial objectives are followed by maximization of a specified rational sum $\sum_{j=1}^{t_0}a_j N_j$ with all $a_j>0$. One may extend that sum, as a **single** objective after the other initial choices, by tiny strictly positive rational weights through some $D$ so that $N_D$ stays bounded on its maximizers.

Here is the slight modification required by the word “single”. In Sections 4.2–4.3 take the limiting sets **before** imposing the specified sum and keep the first $t_0$ counts in them. Compare points first by that sum, then lexicographically by the later counts. The vector consisting of the sum and those later coordinates has a unique maximal value in each limiting set, whether or not the lower counts giving it are unique. Use exactly the same projections and $\delta_t$ for these comparison coordinates. For the final finite lists of vertices a sufficiently small perturbation by the decreasing weights exposes that maximal value. All scalar maximizing limits therefore have the specified later coordinates. Lemma 4 still applies since its redirections never change the first $t_0$ counts. This proves the stated consequence, without requiring preservation of the exact unperturbed sum at each order.

Consider maximizers at increasing orders, passing to a subsequence where the bounded list of degrees at least $D$ each stay fixed or diverge. In fact the number of degrees at least $D$ can be assumed constant. If some fixed ones remain, the last weighted layer need not see increases of these particular degrees. The useful implication is the following. A replacement preserving the earlier choices cannot remove or decrease only a bounded number of labels while increasing arbitrarily many **different** other degrees by one. Each decrease costs at most the sum of the weights, and among the increases all but boundedly many start below $D$ and earn at least the smallest weight.

In particular this rules out such a redistribution from one unbounded degree whenever the primary comparison ties. The clauses about the earlier choices and distinct recipients are needed.

## 5. Why direct square minimization can fail

We prove Proposition 3. Write $h=r-3$, $g=h+1$. Use row coordinates $x,y,z$ and $w_1,\ldots,w_h$. For each choice of distinct special column labels $C_1,\ldots,C_h,E$, take the monomial ideal specified by the following rules for monomials outside it.

* Column $C_j$ uses only $w_j$, with arbitrary exponent.
* Column $E$ uses only $y$, with arbitrary exponent.
* Every other column uses only $x,y,z$. Its exponents at $x,y$ are at most one, and $y$ and $z$ never occur together.

The rules are closed under divisors and include exponent zero. Intersect these ideals over all choices of special labels. This is a column-permutation-invariant ideal. A bracket monomial survives exactly when its expansion has a term with nonzero coefficient obeying the rules for some choice. Each row has total exponent $k$. In such a term $C_j$ therefore occurs in every bracket, with degree $k$. Remove those $h$ labels from the counting problem. For sufficiently large $k$ the remaining three rows must supply the top $k-g$ positions there, as the original objective used $k-1$ positions and we may include every $C_j$.

The $k$ letters $x$ occur at distinct ordinary labels. If $E$ is selected among the $k-g$ positions, at least $g+1$ of those letters are outside. If $E$ is not selected, at least $g$ letters of each of $x$ and $y$ are outside. For $g=1$ equality with two outside letters in the latter case would put $xy$ at each selected column, leaving no place for the $z$ letters. Thus
$$
                           H_1\le rk-(g+1).
$$
Equality requires inclusion of $E$ and exactly $g+1$ outside $x$ singletons. Each selected ordinary position then carries one $x$. Let $a,b,l$ count those of type $xy,xz^{t_i},x$ respectively, with $t_i\ge1$. Then
$$
          a+b+l=k-g-1,\qquad \sum_{i=1}^b t_i=k,\qquad
                       \deg E=k-a=b+l+g+1.                            \tag{5}
$$

### 5.1. Attaining the bound

Take any even $b$ with $2\le b\le k-g-1$, any positive $t_i$ with sum $k$, $l=0$, and $a=k-g-1-b$. Use labels $B_i$ for the $xz^{t_i}$, $A_j$ for the $xy$ and $S_j$ for the $g+1$ outside singletons. Append the $h$ labels $C_j$ in a fixed order to every triple below.

1. Pair the $B$ labels. Use $[E B_i B_{i'}]^2$ for each pair.
2. Pair as many $A$ labels as possible. Use $[A_j A_{j'} B]$ twice for each pair, allowing a different $B$ on each occurrence.
3. With an unpaired $A_a$ use $[E A_a B][A_a S_1 B]$.
4. Use $[E S_j B]$ for every remaining singleton.

For the unspecified $B$ entries distribute $t_i-1$ copies of each $B_i$ in any order. The number needed is $k-b$, as required.

In the indicated monomial, $E$ always supplies $y$. The first step must therefore use one $x$ per bracket, accounting for all $b$ of the $x$ letters at the $B$ labels. Each squared pair has two choices with the same overall sign. Thereafter every $B$ supplies $z$. Each $A$ pair has two choices, with both signs reversed on interchanging them. All remaining choices are forced. The absolute coefficient is $2^{b/2+\lfloor a/2\rfloor}$, proving survival and equality for all large $k$.

### 5.2. The two asymptotic calculations

On all maximizers (5) gives
$$
                           W-hk^2\ge b^2+\sum_i t_i^2
                                      \ge b^2+k^2/b .
$$
Conversely take an even $b$ of order $k^{2/3}$ and balance the $t_i$ in Section 5.1. Then $W-hk^2=O(k^{4/3})$. Hence every square minimizer has $b=\Theta(k^{2/3})$.

For fixed $T\ge3$ the $B$ labels of degree at most $T$ account for at most $(T-1)b=o(k)$ of the $z$ letters. The others must carry $k-o(k)$ of them. Since $\sum_i t_i^2=O(k^{4/3})$, Cauchy–Schwarz requires $\Omega(k^{2/3})$ of these other labels. The matching upper bound follows from the bound on $b$ and the fixed number of special positions.

Finally the $C_j$ contribute $h(k-T)$ to the excess for $k\ge T$. By (5) the remainder is at least
$$
        b+g+1-T+\max(0,k-(T-1)b)\ \ge\ k/(T-1)+g+1-T .
$$
For fixed $T$ and large $k$ choose the least even $b\ge k/(T-1)$ and distribute the $t_i$ evenly. They are all at most $T-1$. Thus the bound is attained to within a constant independent of $k$, giving (2). $\square$

The results concern selection and structure of surviving products. A separate argument is needed to exclude such products for the ordinary comparison. No resolution of the unrestricted conjecture is claimed here.
