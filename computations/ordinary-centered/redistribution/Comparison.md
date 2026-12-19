# Redistributing degrees in the ordinary Foulkes comparison

Research draft in characteristic zero, awaiting independent review. Write $h_i$ for the complete symmetric functions and $s_\lambda$ for the Schur functions. For integers $b\ge a\ge2$ and a partition $\lambda$ of $ab$, set
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 \mu=(\lambda_2,\lambda_3,\ldots),\qquad d=|\mu|=ab-\lambda_1 .
$$
Use natural logarithms and pad partitions with zero parts.

## 1. The proposed bound

**Theorem.** At every height, including for $b=a+1$,
$$
             \boxed{\qquad d\le\left(\frac{a}{10^7\log a}\right)^2
                     \quad\Longrightarrow\quad S\le T .\qquad}       \tag{1}
$$
In particular for each fixed $C$ this includes all $d\le Ca$ for sufficiently large $a$, with no condition on how gradually the successive rows decrease.

The more general criterion depends on the individual row lengths. Set
$$
 H=\lfloor a/512\rfloor,\qquad M=\lfloor H/8\rfloor,\qquad
 L=\lfloor M/(128\log a)\rfloor,\qquad x_+=\max(x,0).
$$
We prove the implication
$$
          \boxed{\quad \sum_i(2\mu_i-L)_+\le L^2/128
                          \quad\Longrightarrow\quad S\le T .\quad}  \tag{2}
$$
Thus short rows can be left out of the test altogether. This argument uses the [increment estimate](../sparse-increments/Blocks.md#5-one-double-at-arbitrary-height) and the [estimate for an extra summand](../sparse-increments/Surplus.md) from the earlier work here. For the case $\mu_2\le4H+4$ it uses the separate [third-row bound](../distributed-shear/Comparison.md#1-the-result). We give all parameter checks below. The unrestricted conjecture remains open in this work.

Here is the idea for $\mu_2>4H+4$. A possible loss is bounded by multiplicities in products of symmetric powers indexed by site degrees. Two earlier inequalities let us use either a sum over short lists of small degrees or a space of polynomials on $a+1$ centered sites vanishing when one site is zero. We turn every remaining list into many choices of degrees for one of these spaces. If a list is nearly full we can still redistribute its large degrees among **existing sites**. Two equal top degrees make the resulting polynomials independent after centering. The number of ways to reverse the redistribution is small enough that this bounds the sum of all the losses.

### 1.1. Initial reductions

The diagonal is equality. If $\ell(\lambda)>a$ the source is zero by Pieri. For $\mu_1\le a$ the degree caps below are automatic by Pieri, and restriction between centered configurations gives $S\le T$ as recalled in Section 2. Thus take $b>a$, $\ell(\mu)\le a-1$ and $\mu_1>a$.

For (1) in this case $a>10^{14}$ since $d>a$ and $a\ge3$. Hence $L\ge a/(600000\log a)$, using $M=\lfloor a/4096\rfloor$ and the two roundings. Then $d\le L^2/256$ suffices for (2).

Assume (2). Since $L<a<\mu_1$, we have $L^2\ge128\mu_1>128a$. In particular $a>10^6$ by $L\le a/(524288\log a)$, and $L>1000$. Also
$$
       d\le aL/2+L^2/256,\qquad \mu_1\le L^2/128,
                  \qquad d+\mu_1\le a^2 .
$$
If $\mu_2\le4H+4$, the condition
$\mu_2+64\lceil80\sqrt{\mu_1}\log a\rceil+1\le a$
of the third-row bound holds. Indeed its left side is at most $4H+69+5120 L\log a/\sqrt{128}$. From now on $\mu_2>4H+4$.

We use the following consequence of (2) throughout. Whenever $s_\mu$ occurs in a product of one-row characters with degrees $u_j$,
$$
                   \sum_{j:\,u_j\ge L}u_j\le L^2/128 .             \tag{3}
$$
For any $k$ the $k$ largest degrees have sum at most $\sum_{i\le k}\mu_i$, by applying Pieri to those factors first. Maximizing twice these sums minus $kL$ gives $\sum_j(2u_j-L)_+\le\sum_i(2\mu_i-L)_+$. Each $u_j\ge L$ contributes at least $u_j$. The same test applies when some equal factors are symmetrized, by inclusion in the full tensor product.

## 2. Two bounds on the same difference

Use a letter space $V$ of dimension at least $\ell(\mu)$, and write $V_t=\operatorname{Sym}^t V$. A site is an argument in $V^*$. Let $I_j(\xi)$ be the multiplicity of type $\xi$ in polynomials symmetric on $j$ sites with their vector sum zero. Equivalently take their translation-invariant extensions to independent sites by subtracting the mean. Define
$$
 M_{j,c}=[s_{(jc-d,\mu)}]h_j[h_c],\qquad n=a+1,\qquad
 D=I_n(\mu)-I_a(\mu).
$$
We only use legal first rows. By dehomogenizing in an additional first letter, $M_{j,c}$ counts the same type $\mu$ with degree at most $c$ at each independent site in the translation-invariant extension. Indeed raising into the first letter gives simultaneous differentiation, and homogenizing back recovers the joint kernel. No site can have degree above $\mu_1$, by horizontal Pieri.

Restriction by setting a site to zero is onto on centered symmetric polynomials. To see this, write an extension on the smaller configuration in sums of monomials over single sites. These generate by expanding products and subtracting terms with coincidences. The same expressions in positive-degree sums lift to the larger configuration. This proves the assertion used for $\mu_1\le a$ by repeated restriction. Also $D$ is the multiplicity in the restriction kernel on $n$ centered sites.

Set
$$
 Z_r=\sum_{\substack{\mu/\chi\ \mathrm{horizontal}\\|\mu|-|\chi|=r}}
                       I_a(\chi),\qquad Z=\sum_{r\ge n} Z_r .
$$
As in [the centered comparison, Section 2](../separated-coordinate/Projection.md#2-retaining-the-shape-of-the-loss),
$$
                              T-S\ge D-Z.                          \tag{4}
$$
In fact $T\ge M_{n,a}$ by multiplication by the pure first-letter generator and $S\le I_a(\mu)$. In the centered space on $n$ sites, take independent coordinates given by the first $a$ sites centered among themselves and the last site minus their mean. The degree in this last vector is the degree in the last independent site of the extension. By symmetry we need test only that site. The image in degrees $r\ge n$ is bounded by $Z$ by Pieri and invariance on the first $a$ sites.

For $r\ge n$ let
$$
 K_r=M_{r,a}-M_{r-1,a},\qquad C_r=M_{a,r}-M_{a,r-1}.
$$
Then
$$
                T-S=\sum_{r=n}^b(K_r-C_r),\qquad C_r\le Z_r.        \tag{5}
$$
In the cap increment take the term of degree $r$ in the last site. Its kernel is the preceding cap space. Its coefficients are translation invariant on the other $a-1$ sites, by comparing the highest site degree under translation. Pieri and $I_{a-1}(\chi)\le I_a(\chi)$ give the inequality.

### 2.1. Profiles of degrees

For a multiset $\alpha$ of $l$ integers at least two, with $m_j$ entries equal to $j$, write
$$
       B_\alpha=\bigotimes_{j\ge2}\operatorname{Sym}^{m_j}(V_j),
       \qquad w(r,\alpha)=[s_\mu]\,h_r\,\operatorname{ch} B_\alpha .
$$
Use only $r\ge n$, $r+|\alpha|=d$. The distinguished factor $V_r$ is separate from all symmetries of $\alpha$. We have
$$
           Z_r\le \sum_{l\le a-1}\ \sum_{\ell(\alpha)=l} w(r,\alpha)
                          +\sum_{\ell(\alpha)=a-1}w(r,\alpha).       \tag{6}
$$
Indeed centered invariants on $a$ sites are spanned by symmetrized monomials with each occupied degree at least two. In a sum over distinct labels with a degree-one site, sum that linear factor over labels outside the others. By centering this is minus its sum over the occupied labels, reducing the number of sites. The spans with $l<a$ are images of their independent profile spaces. In the span with all $a$ sites occupied substitute the last as minus the sum of the others. This is injective on functions on the centered locus. Each of the other $a-1$ sites still has degree at least two in every monomial, and the result is symmetric on them. This gives the extra term in (6). No independence of the two spans is required.

### 2.2. The contribution of short lists

Let $G_r$ sum $w(r,\alpha)$ for
$$
            n\le r\le n+H,\qquad l\le H,\qquad \max\alpha\le H ,
$$
with the empty maximum zero. Use $G_r=0$ outside this interval and $G=\sum_{r\ge n}G_r$. Define
$$
 J=[s_\mu]\sum_{j=0}^H
          s_{(n-j-1,2)}\, h_j\left[\sum_{i=3}^{5H+4}h_i\right].
$$
The two inputs from the earlier proofs give
$$
             K_r\ge G_r+\mathbf1_{\{r=n\}}J,\qquad G\le a^{20}J .  \tag{7}
$$
For the first use [Blocks, Section 5, equation (6)](../sparse-increments/Blocks.md#5-one-double-at-arbitrary-height) with its cutoff $5H+4\le a/100$. We have $a>10^6$ and $d+\mu_1\le a^2$. Its one-row term contains $G_r$ by transferring a letter from the distinguished degree $r$ into each occupied site. Its separate two-row term includes $J$ at $r=n$. For the second use [Surplus, Sections 1–5](../sparse-increments/Surplus.md) with cutoff $H$. The proof there uses $\mu_2>4H+4$ and yields only ordinary site degrees through $5H+4$ by its Section 4. Thus its bound holds with precisely the above restriction on $J$.

For each $r$ define two remaining sums, always with $l\le a-1$.

* $U_r$ counts $w(r,\alpha)$ with $l\le H/2$ and either $r>n+H$ or $\max\alpha>H$.
* $W_r$ counts $w(r,\alpha)$ with $l>H/2$.

Put $U=\sum_{r\ge n}U_r$, $W=\sum_{r\ge n}W_r$. Formula (6) gives $Z_r\le G_r+U_r+2W_r$. Some terms may be counted more than once, which is harmless for this upper bound. Equations (4), (5) and (7) give
$$
             T-S\ge D-G-U-2W,\qquad T-S\ge J-U-2W.                 \tag{8}
$$
For the second bound the sums $U,W$ may extend past $b$, while the extra term $J$ occurs already at the first increment. The rest of the proof establishes
$$
                         U\le a^{-40}G,\qquad W\le a^{-40}D.        \tag{9}
$$

## 3. Two equal largest degrees

The following estimate uses the uncapped restriction kernel. For even $B>0$ and $0\le l\le n-2$ put $e=n-2-l$. Use all multisets $\beta$ of $l$ degrees from $2$ to $B/2-1$, requiring $B+e+|\beta|=d$. Then
$$
               D\ge\sum_{B,l,\beta}
                          [s_\mu]\,h_B h_e\,\operatorname{ch} B_\beta .
                                                                    \tag{10}
$$
Here require $B\ge4$ so that the singleton degree is also strictly below $B/2$. This is the leading coefficient argument of [Reserve, Section 1](../triple-degree/Reserve.md#1-constructing-a-lower-bound) without a further quotient.

Indeed, polarize $V_B$ equally on two sites, polarize $V_e$ on $e$ singleton sites and place $B_\beta$ on the others. Average over site permutations and restrict to the centered locus. This gives elements of the restriction kernel because every site occurs with positive degree. To check a relation, take the largest $B$ present and substitute
$$
                   u,\quad -u-\sum_{i=1}^{n-2} z_i,\quad
                               z_1,\ldots,z_{n-2} .
$$
Degree $B$ in $u$ requires that the first two positions are exactly the distinguished pair. It recovers the homogeneous form evaluated at $u$, times the independent symmetric polynomial on the $z_i$, up to a common nonzero scalar with sign $(-1)^{B/2}$. This recovers tensors by linearity. The singleton count and the multiset $\beta$ are read from the remaining degrees. Thus the largest $B$ part vanishes separately, which proves joint injectivity. This construction also works for $e=0$.

## 4. Redistributing a list

We record two elementary facts used for both estimates in (9). Call a list ordered if its entries retain their assigned positions.

**Degree transfers.** A product $\bigotimes_i V_{u_i}$ with ordered factors embeds into $\bigotimes_i V_{v_i}$ when the decreasing rearrangement of $u$ dominates that of $v$ and their sums agree, padding by zeros as necessary. In fact we can move one unit from a larger entry to a smaller one injectively. For degrees $p>q$ the transfer $E$ from the first to the second satisfies
$\|Ef\|^2=\|E^*f\|^2+(p-q)\|f\|^2$
in the factorial monomial norm, by the two-position commutator. For the sequence of moves take the first surplus over the desired decreasing list and the first subsequent deficit. All intervening prefix sums have at least one spare unit. The two selected degrees differ by at least two. Resorting preserves dominance, and the sum of squares strictly decreases until the desired list is reached. All maps respect the letter group.

For selected factors in a symmetric power we may first include them as ordered positions, retaining symmetry on the rest. We will arrange that their new degrees are mutually distinct and absent from the untouched factors. Hence each resulting ordered factor is identifiable in the output multiset. No transfer through a symmetrization with an untouched factor is assumed injective.

**Choice of distinct entries.** Let $K\ge2$, $L>1000$, $K\le L/256$, and let $N$ be an integer with
$$
                              2L\le N/K\le 13L/4.
$$
Given at most $L/128$ forbidden values, there are at least
$$
                            (L/8)^{K-1}                              \tag{11}
$$
ordered lists of $K$ distinct integers in $[L,4L]$ of sum $N$ avoiding those values.

Write $x=N/K$. Choose the first $K-2$ entries one by one keeping the deviation from the corresponding multiple of $x$ within $L/4$. For nonnegative deviation choose in $[x-L/4,x]$ and for negative deviation in $[x,x+L/4]$. After excluding forbidden and used values there are at least $L/8$ choices at every step. Choose the penultimate entry in $[x-L/4,x+L/4]$ and force the last by the sum. The last entry lies in $[x-L/2,x+L/2]$. Exclude the forbidden and used values for either of these last two entries, and the one possible equality. At least $L/8$ choices remain.

## 5. Short lists with a large degree

Fix a term of $U$ with $w(r,\alpha)>0$. Remove all $h$ degrees of $\alpha$ above $H$. If $r>n+H$, replace $r$ by $r'=n$ and include $r-n$ among the removed degrees. Otherwise put $r'=r$. Let $T_0$ be the sum of all removed degrees including this possible extra one. By (3),
$$
              M\le T_0\le L^2/128,\qquad
              K=\lfloor T_0/(2L)\rfloor,\qquad
              60\log a\le K\le L/256.                              \tag{12}
$$
In fact $M\ge128 L\log a$, and $T_0>H$. We will also use
$$
                         h\le T_0/M\le K/(60\log a),               \tag{13}
$$
since $T_0<2L(K+1)$ and $K\ge15$.

Use (11) with $N=T_0$. The mean is at most $2L(1+1/K)\le 9L/4$. Forbid the degrees of the untouched sites in $[L,4L]$, at most $L/128$ by (3). Each choice supplies a profile in $G_{r'}$ after adjoining the $K$ new degrees. Indeed $4L<H$, and $l-h+K\le H/2+L/256\le H$.

The output multiplicity is at least $w(r,\alpha)$. If necessary first polarize $V_r$ into $V_n\otimes V_{r-n}$. Regard the removed factors as ordered. Their degrees all exceed $4L$, so their list dominates the new list, by comparison of prefixes through the old length and by total size thereafter. Apply the degree transfers of Section 4. The new degrees have no other occurrences. This proves the claim for each choice individually.

## 6. Long lists without extra positions

Fix a term of $W$ with $w(r,\alpha)>0$. Put
$$
           e=n-2-l,\qquad R=r-e\ge l+2>4M,\qquad
           z\in\{M,M+1\},\quad B=R-z\ \text{even}.
$$
In particular $e\ge0$ and $B>2M$. Polarize $V_r$ into $V_e\otimes V_R$. We will keep $V_e$ for the singletons of (10).

Take the $h$ entries of $\alpha$ above $M$, and let $T_0$ be their sum **plus $z$**. As $z\le r$, (3) gives (12) and (13) again with $K=\lfloor T_0/(2L)\rfloor$.

Select $K-h$ further sites of degrees strictly below $L$, in batches of identical degree, each of size $p=\lfloor128\log a\rfloor$ except possibly the last. Use the smallest degree with at least $p$ remaining occurrences each time. This is possible even at the last step. At most $L/128$ original sites have degree at least $L$ by (3). After fewer than $K$ selections there remain at least
$$
                      l-L/128-K>4M-L/128-K>pL
$$
small sites, spread over fewer than $L$ possible degrees.

Write $t_1,\ldots,t_{K-h}$ for the selected small degrees. Apply (11) with $N=T_0+\sum t_i$, forbidding the untouched degrees in $[L,4L]$. The mean is at least $2L$ and at most $2L(1+1/K)+L\le13L/4$. Keep all untouched sites, replacing the $K$ selected entries of $\alpha$, both large and small, by the new list $v_1,\ldots,v_K$. The resulting multiset $\beta$ has exactly $l$ entries, all in $[2,M]$. This produces a term of (10) for each choice, even if $l=a-1$.

The key comparison of ordered degrees is
$$
     \big(R,\ (\alpha_i\mid\alpha_i>M),\ t_1,\ldots,t_{K-h}\big)
                   \ \unrhd\ \big(B,\ v_1,\ldots,v_K\big) .         \tag{14}
$$
Here $\unrhd$ means dominance after sorting. The totals agree since $R-B=z$. The first input entry after sorting is at least $R>B$. For prefix lengths through $h+1$, the additional input entries exceed $M$ and the corresponding output entries are at most $4L<M$. For longer prefixes compare the complementary suffixes. Every remaining input degree is below $L$ while every output degree is at least $L$. This proves (14). In particular the entire degree $R$ participates in the transfers. Splitting $z$ off as an extra tensor factor before balancing would introduce an extra position.

Section 4 now embeds the input in $V_B\otimes V_e\otimes B_\beta$. The symmetries on the untouched positions were preserved, and the new entries are distinct and avoid every untouched degree. Thus the multiplicity on this output is at least the input multiplicity.

**Example of (14).** To illustrate the transfer alone at small degrees, start with $(70,26,2,2,2,2)$. Redistribute to $(54,12,11,10,9,8)$. Both lists have sum $104$, and every proper prefix of the first has larger sum. In (10) the $54$ then gives two equal degrees $27$, strictly above all the remaining degrees. The example illustrates the local operations without the large counting hypotheses.

## 7. Summing over the choices

We give the counting argument because several orders of a list may give the very same output. Work separately for Sections 5 and 6, and fix $K$. Count every ordered choice realized by an input of positive multiplicity. At each input there are at least $(L/8)^{K-1}$ choices. For each choice its input multiplicity is bounded by its output multiplicity. We need an upper bound on the number of choices ending at a fixed output, including all their possible inputs.

There are at most $(L/128)^K$ ways to specify the ordered list from that output. Indeed at most $L/128$ ordinary entries are at least $L$ by (3), applied now to the nonzero output with all its one-row factors. Removing the specified entries leaves exactly the untouched multiset. The following information recovers an input.

* Give $r$ and $h$, and the original list of $h$ high degrees in decreasing order.
* In Section 6 give the degree for each successive batch. Their sizes are fixed by $K-h$ and $p$.

These data and the ordered list specify at most one choice. The roles of equal input degrees are fixed by symmetry. In Section 5 whether $r$ changes is determined by $r$ itself. Each recorded integer has at most $a^2$ possibilities since $d<a^2$. By (13) and $p\ge120\log a$, the number of records is at most
$$
                a^{2(2+h+\lceil K/p\rceil)}
                  \le a^{8+K/(8\log a)} .                          \tag{15}
$$
Here we bound the number of choices of $r,h$ first, then use the largest allowed length of the other lists.

Consequently the ratio bounding the sum of the input multiplicities at this $K$ by the sum on all outputs is at most
$$
         \frac{(L/128)^K\,a^{8+K/(8\log a)}}{(L/8)^{K-1}}
               \ \le\ a^9\left(\frac{\exp(1/8)}{16}\right)^K
               \ \le\ a^{-100}.
$$
The last inequality uses $K\ge60\log a$. We used the same output sum for each $K$, and there are fewer than $a$ choices for $K$. The output sums are at most $G$ and $D$ respectively by Sections 5 and 3. This proves (9).

## 8. Conclusion

Take (8) with weights $a^{-30}$ and $1-a^{-30}$ respectively. Using (7) and (9) gives
$$
 T-S\ge (a^{-30}-2a^{-40})D+
           \big(1-a^{-30}-a^{20}(a^{-30}+a^{-40})\big)J\ \ge 0.
$$
This proves (2) and (1). The two lower bounds in (8) are never added as independent families inside a single space.

The proof allows the second row and the number of rows to grow simultaneously. For instance take $b=a+1$ and $\mu_i=\lfloor2a/i^2\rfloor$ while positive. The sum is at most $4a$ by the integral bound, so (1) applies eventually even though there need be no abrupt drop among the long rows. This was the [example in the earlier proof, Section 5.1](../sparse-increments/Comparison.md#51-where-height-would-have-failed).

There is still a scale restriction. In (11) the interval for the new degrees must have many unoccupied integers. In (15) the available choices must outweigh the data needed to recover the input. The proof gives no comparison for arbitrary shapes with $d$ a fixed positive fraction of $a^2$. It asserts an inequality of ordinary multiplicities and makes no rank assertion about the canonical Foulkes–Howe map.

### 8.1. Strict comparison with a growing number of long rows

In the range of (2) with $\ell(\mu)\le a-1$, $b>a$, $\mu_1>a$ and $\mu_2>4H+4$, the conclusion is strict if $Z>0$. Indeed the two coefficients of $D,J$ in Section 8 are positive. If $D=J=0$, equations (6), (7) and (9) imply $Z=0$.

If every $\mu_i$ is even then $Z>0$ here. Deleting a horizontal strip of length $\mu_1$ leaves $\chi=(\mu_2,\mu_3,\ldots)$. On the centered locus of $a$ sites form the matrix whose columns are the letters evaluated at the sites. For each pair of equal columns of the diagram of $\chi$, of height $j$, take the Gram determinant of the first $j$ letter columns, using the ordinary bilinear dot product. Their product is invariant under site permutations, highest of weight $\chi$, and nonzero on a generic real matrix since $j\le a-1$. Hence $Z_{\mu_1}>0$.

The source is positive as well. Pair up the columns of height at least two in $\lambda$ in equal pairs. For each pair of height $j$ take the square of a determinant in the first $j$ letters on $j$ distinct sites. Assign sites consecutively in a cyclic list across all pairs. This uses $(d+\mu_1)/2$ assignments, hence degree at most $2\lceil(d+\mu_1)/(2a)\rceil$ per site. This is at most $b$ since $d+\mu_1\le a^2$ and $b>a$. Fill out to degree $b$ on each site with the initial letter. Averaging the product over site permutations gives a highest vector of shape $\lambda$, nonzero on generic real inputs with positive initial coordinates.

For instance, take even $a\ge10^{20}$, $b=a+1$, $v=2\lfloor L/4\rfloor$ and
$$
                \mu_i=v+2\lfloor2a/i^2\rfloor
                              \qquad(1\le i\le a/2).
$$
The rest of the area goes to the first row. The left side of (2) is at most $8a\sum_{i\ge1}i^{-2}\le16a$. This is at most $L^2/128$ by the lower estimate on $L$ in Section 1.1 and the increase of $a/(\log a)^2$ on this interval. The estimates there give $d+\mu_1\le a^2$, so the label is legal. Here $\mu_2=v+a$, the height is $1+a/2$, and $d$ has order $a^2/\log a$. Thus (2) gives $T>S>0$ even beyond (1).
