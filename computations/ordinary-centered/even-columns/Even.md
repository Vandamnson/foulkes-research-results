/Users/vandanpokal/.zprofile:14: unmatched "
# Long columns and the ordinary Foulkes comparison

Research draft of 23 December 2026 in characteristic zero. This argument and its dependencies await independent mathematical review.

## 1. Statements

Write
$$
  \lambda=(ab-B-p,B,\nu)\vdash ab,\qquad p=|\nu|,\qquad h=\ell(\nu),\qquad
        S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Use zero padding and natural logarithms. Thus $p$ and $h$ are the area and height strictly below the first two rows.

Let $v_j=\sum_{i=1}^j\nu'_i$ count the boxes in the first $j$ columns below row two. The relevant quantity will be $v_j$ for a slowly growing $j$.

**Theorem 1.** Fix $C\ge2$, $0<\epsilon<1/4$ and a positive integer $k$. Set $L=\lceil128(1+\log\log a)\rceil$. For all sufficiently large $a$ and all $b\ge a$,
$$
 \boxed{\begin{gathered}
      p\le Ca,\qquad v_L\le(2-\epsilon)a,\\
      h\le(1/2-\epsilon)a\quad\text{or}\quad 2h+\epsilon a\le v_k
       \end{gathered}\quad\Longrightarrow\quad S\le T .}                    \tag{1}
$$
The second line gives two alternatives under the common first line. The threshold is unevaluated. The alternative involving $k$ permits heights arbitrarily close to $a$ as a fraction of $a$. The total area $p$ may exceed $2a$ by any fixed multiple of $a$.

In particular, $p\le Ca$ and $h\le a/(128(1+\log\log a))$ suffice, by taking $\epsilon=1/8$ and using $v_L\le Lh$. The [previous estimate](../repeated-sites/Repeated.md#1-results) used $a/(\log\log a)^{K(C)}$ for the height with a large exponent. An [earlier area bound](../slot-complex/Slots.md#10-setting-aside-a-fixed-number-of-rows) allows one to drop a fixed number of leading rows before testing an area bound of $(2-\epsilon)a$. The example in Section 9 exceeds that bound after any fixed number of deletions.

**Proposition 2.** Set $\delta=\epsilon/64$. Suppose $a\to\infty$, $b>a$ and
$$
 \begin{gathered}
       R=a^2/B\to\infty,\qquad R\le(\log a)^4,\qquad M=\log R,\qquad l=\lceil32M\rceil,\\
       a/2\le p\le Ca,\qquad v_l\le(2-\epsilon)a,\qquad
       h\le(1/2-\epsilon)a\quad\text{or}\quad 2h+\epsilon a\le v_l .
 \end{gathered}                                                             \tag{2}
$$
The last disjunction is only between the two height conditions. Then the [relative estimate (13) of Two boxes per factor](../slot-complex/Slots.md#8-the-relative-formula) holds with $J=\lfloor(1-\delta)a\rfloor$. In particular $T\ge S$ eventually. Section 9 gives a sufficient condition for eventual strictness.

Theorem 1 follows by contradiction. On a sequence of failures with $a\to\infty$ we have $b>a$. The [earlier two-box comparison](../slot-complex/Slots.md#1-main-result) gives $p\ge a/2$ eventually. The [second-row estimate](../quadratic-second/Second.md#1-result-and-outline) gives $B=o(a^2)$, and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) gives $B+p>a^2/(10^7\log a)^2$. Thus $R\le(\log a)^4$ eventually and $k\le l\le L$. By monotonicity of $v_j$ we have (2), contradicting Proposition 2.

### 1.1. Main idea

The comparison reduces to bounding contributions with many occupied factors. Remove some initial rows and transpose what remains. A generator then has a monomial in the initial rows, a subset of the long columns and a degree in the remaining letters. When many copies use only long columns outside the initial rows, their degree in those columns is typically even.

We isolate such factors by equivariant maps. Their total representation has small width. A product of symmetric powers of an exterior power has a component of high multiplicity. We complete its weight to the required column lengths by the PRV theorem. The factor count for this completion is governed by the larger of the tallest column and half the mass in the first $l$ columns, up to $o(a)$.

When few factors can use the long columns, a second map isolates factors missing those columns. Its target is controlled by a skew diagram with the first columns deleted. This lets us estimate the remaining multiplicities even when the height is proportional to $a$.

## 2. Counting formulation

We use [Repeated factors](../repeated-sites/Repeated.md), denoted by F, and its notation for the count. Put
$$
      \delta=\epsilon/64,\qquad J=\lfloor(1-\delta)a\rfloor,\qquad
                   R_*=\sqrt B/(\log\sqrt R)^{3/4}.
$$
Work in sufficiently large dimension on a space $X$. Write $V_i=\operatorname{Sym}^i X$ and $[F]_\mu$ for the multiplicity of $\mathbf S_\mu X$ in a representation $F$ when there is no risk of confusion with the reference to the paper. We recall the following subcount of the nonnegative reference sum $\mathcal B$ of [F Section 2](../repeated-sites/Repeated.md#2-the-counting-estimate-needed). Use a marked $V_2$ and unmarked pairs $(i,v)$ contributing $\operatorname{Sym}^{n_{iv}} V_i$, one symmetric power per pair of size and scalar level. Use
$$
     1\le i\le J,\quad v\ge\mathbf1_{i=1},\quad
     1+\sum n_{iv}\le J,\qquad X'_0=B-a-\sum v n_{iv}\ge2 .                     \tag{3}
$$
Count the multiplicity of $\nu$ times the partition number $\mathsf p(X'_0)$. This is included in $\mathcal B$ by principal specialization.

**Lemma 3.** Under (2) the conclusion of [F Lemma 3](../repeated-sites/Repeated.md#2-the-counting-estimate-needed) holds with our choice of the fixed margin $\delta$. More explicitly, each input is a tensor product consisting of the following factors of total degree $p$.

* Retained pairs $(i,v)$ give $\operatorname{Sym}^{n_{iv}} V_i$, $2\le i\le J$, $v\ge0$.
* A singleton level $v\ge0$ used $t_v$ times gives one $V_{t_v}$.
* There are $o(R_*)$ further rows giving a tensor product of symmetric powers.

Set $n=\sum n_{iv}$, and let $Q$ be the total size of the singleton and further rows. For some fixed $C_0$, assume
$$
      X_0+\sum v t_v+\sum v n_{iv}\le B+C_0a,\qquad X_0\ge0,\qquad
                         n+Q>J\quad\text{or}\quad Q\ge\delta a/2 ,              \tag{4}
$$
where the scalar conditions apply in both alternatives. At fixed retained and singleton data the cost of labels, further rows and numerical weights is at most $\exp(o(R_*))$, apart from the weight $\mathsf p(X_0)$. The sum of the weighted multiplicities of $\nu$ is at most $\exp(-cR_*)\mathcal B$ for some $c>0$.

We give two preliminary observations. All implicit constants may depend on the fixed parameters in (2) and (4).

**Positive lower bound for a small diagram.** Set $P=\lfloor a/R^4\rfloor$. For every fixed $c_0>0$ and every diagram $\gamma$ of size $c_0a\le t\le Ca$ with both sides $o(a/M)$, there exists a product of unmarked pairs on levels $1,\ldots,P$, of count at most $\delta a$ and sizes at most $J$, with $\gamma$ multiplicity at least
$$
                      f^\gamma\exp(-t\log M-O_{c_0}(a)),                      \tag{5}
$$
where $f^\gamma$ counts standard tableaux. We can also require a single mark $V_2$ within this count.

Use the proof of [F Lemma 4](../repeated-sites/Repeated.md#4-a-positive-sum-with-few-factors) before restoring any initial rows, with $N=a/M$, $P$ as here and $z=1/R$. The cycle estimates there require just that both sides are $o(N)$. In the summand with Poisson index $j=\lceil N\rceil$ the Poisson weight is at least $e^{-6a}$ eventually since $\log(N/(Pz))=5M-\log M+o(1)$. To discard $j<c_1N$ take $\log c_1<-24/c_0$, allowing a two-box deletion that leaves at least $c_0a/2$ boxes. The terms of occupied count above $\delta a/2$ cost at most $f^\gamma\exp(O_C(a)-\delta a M/2)$ by the profile bound in F. Of the at most $2^{2t+P}$ profiles left, take one giving at least the average contribution and drop its weight $z^m\le1$. Nonzero multiplicity implies that no size exceeds the diagram width. For the marked version remove a horizontal strip of two boxes first, possible since the width is at least two. Restore the strip with the mark by Pieri. The loss in standard tableaux is at most $t(t-1)$ by inducing twice along the deletion path. This proves (5).

**Cost of inputs.** When a bound allows a loss $\exp(o(a/R^{1/16}))$ we can sum over every original input. Indeed put $u=R^{-1/3}$, $z=R^{2/3}/a$. The total count of pair and singleton profiles is at most
$$
   \exp(Cau+(B+C_0a)z)\prod_{i\ge1,v\ge0}(1-e^{-ui-zv})^{-1}
                  =\exp(O_C(a/R^{1/3})).
$$
To bound the log product use $\sum_{i\ge1} e^{-kui}\le1/(ku)$, $\sum_{v\ge0} e^{-kzv}\le1+1/(kz)$ and sum with weight $1/k$. The partition weight and possible indices cost $\exp(O(\sqrt B+\log a))$, and the remaining labels obey (4).

## 3. Rows, columns and the residual diagram

Set $d_0=j_0=\lceil64C/\delta\rceil$. Choose $Y=M^{2^j d_0}$ for some $0\le j<j_0$. Remove the $r$ rows of $\nu$ longer than $a/Y$, leaving $\tau$. In $\tau$ remove the $s$ columns of heights $b_i=\tau'_i>a/Y$, leaving $\beta$ of size $D$. Set $V=\sum_{i\le s}b_i$. We may choose the scale so that
$$
            \sum_{i\le r}\nu_i\log(4Ca/\nu_i)
                  +\sum_{i\le s} b_i\log(4Ca/b_i)\le\tfrac{\delta}8 a\log Y.  \tag{6}
$$
Indeed for each positive row length $v$ sum $\log(4Ca/v)/\log Y$ over the scales at which $v>a/Y$. The sum is at most $2+o(1)$ by the geometric progression. For columns replace $b_i$ by $\nu'_i$ in the cost and test $\nu'_i>a/Y$, increasing the upper bound since $x\log(4Ca/x)$ is increasing up to $Ca$. Summing over all rows and columns and averaging gives (6).

In particular
$$
        r,s\le CY,\qquad Y=R^{o(1)},\qquad
        \max(\beta_1,\ell(\beta))\le a/Y,\qquad \tau_1\le a/Y,
$$
with zero for a missing side. Also $V\ge v_l-l(r+a/Y)=v_l-o(a)$. We use the following observation when $V$ is large.
$$
 V\ge(1-4\delta)a\quad\Longrightarrow\quad V-2h\ge\epsilon a/2
                        \quad\text{eventually}.                              \tag{7}
$$
For the first height alternative in (2), $V-2h\ge(2\epsilon-4\delta)a$. For the other use $V\ge v_l-o(a)$. In both alternatives $h\le(1-\epsilon)a$.

## 4. Projections to monomial subspaces

If $n\le(1-2\delta)a$, (4) implies $Q\ge\delta a/2$ eventually. The unchanged case of [F Sections 6 and 7](../repeated-sites/Repeated.md#6-counting-the-polarization-profiles) gives the required estimate. Those sections use no height assumption. Their argument works verbatim for the fixed $\delta$ here, with constants allowed to depend on $\delta$, as in [the original redistribution with variable margin](../slot-complex/Slots.md#11-the-count-after-polarization). Thus take $n>(1-2\delta)a$.

### 4.1. Transposing after the first rows

Separate off a space $U$ of the first $r$ ordinary coordinates and write $X=U\oplus W$. Every highest vector of weight $\nu$ is of prefix weight $(\nu_1,\ldots,\nu_r)$ and highest of type $\tau$ for $W$. At this prefix weight transpose the homogeneous polynomial representation in $W$, changing the label $\tau$ to $\tau'$. In the transposed representation use the first $s$ coordinates with weights $(b_1,\ldots,b_s)$ and let $Z$ be the space of remaining coordinates. We get an injection of the original highest space into the vectors with those weights which are highest of weight $\beta'$ for $Z$.

Here is a description making the choices of maps precise. We take dimensions large enough for every degree considered. In degree $l$ use the realization of a polynomial functor by its multilinear representation of $S_l$, via Schur–Weyl duality. Tensor the latter with sign. The multiplicity space of any Specht representation identifies naturally, up to the fixed choice of an isomorphism on that Specht representation, with that for the conjugate partition after twisting. Identifying highest spaces with multiplicity spaces by fixed highest lines gives isomorphisms natural for every intertwiner in $W$. Tensor products are taken to tensor products by restriction of sign to Young subgroups. Interchanging two blocks of $e$ positions incurs $(-1)^{e^2}$, so $\operatorname{Sym}^m(V_e(W))$ becomes
$$
           \begin{cases}
             \operatorname{Sym}^m(\bigwedge^e W),& e\ \text{even},\\
             \bigwedge^m(\bigwedge^e W),& e\ \text{odd}.
           \end{cases}                                                        \tag{8}
$$
Here and below $V_e(W)=\operatorname{Sym}^e W$. For the first restriction to prefix weight the degree in $W$ is fixed. On taking the smaller highest spaces at either end we are using inclusions of vector spaces. We do not need a full group action on either projected image.

In a retained pair decompose a generator into a monomial $x^\alpha$ of $U$ and $V_e(W)$, $e=i-|\alpha|$. After (8) split the exterior power in $W$ into its subset $A\subseteq\{1,\ldots,s\}$ on the first $s$ coordinates and $\bigwedge^k Z$, where $k=e-|A|$. Thus for each $(i,v,\alpha,A)$ the multiplicity $m$ gives a symmetric or exterior power of $\bigwedge^k Z$ according to (8). If $k=0$ and $e$ is odd, then $m\le1$. A singleton row or further row gives just one exterior power on $Z$ after its prefix and subset are chosen.

### 4.2. Counting the generators

Put $I=\lceil4 C/\delta\rceil$. Among the retained generators of size at most $I$ let $n_0$ count those with $e=0$, and $n_2$ those with $k=0$ and $e\ge2$ even. Write $n'=n-n_0$. Use monomial projections in the transposed realization onto the following disjoint sets.
$$
\begin{array}{ll}
 {\rm (i)} & n'\le(1-2\delta)a,\\
 {\rm (ii)} & n'>(1-2\delta)a,\quad V\ge(1-4\delta)a,\quad n'-n_2\le4\delta a,\\
 {\rm (iii)} & n'>(1-2\delta)a,\quad V\ge(1-4\delta)a,\quad n'-n_2>4\delta a,\\
 {\rm (iv)} & n'>(1-2\delta)a,\quad V<(1-4\delta)a .
\end{array}                                                                  \tag{9}
$$
The projections commute with the action on $Z$. The sum of their ranks on the image bounds the original multiplicity.

For (i) use the pure polarization of [F Section 5.1](../repeated-sites/Repeated.md#51-few-generators-left). The count $n_0$ is unchanged by transposition in $W$. After removing these generators, the remaining count is at most $(1-2\delta)a$. The individual rows, including the shared powers of the polarization, have size at least $Q+2n_0\ge\delta a/2$ eventually by (4). The number of types is $O_C(1+Y^I)=R^{o(1)}$, with $r$ shared powers. Thus the profile count and redistribution in F Sections 6 and 7 apply with the same bounds. In particular the slight change in the cutoff for removing generators is permissible because the remaining count and the individual size are the two inputs to that redistribution.

### 4.3. Repetitions in the small diagram

Consider (iii). At most $\delta a/4$ generators have size above $I$. The number at sizes through $I$ with $k=0$ and $e$ odd is $O_C((1+Y)^{2I}\sqrt B)=o(a)$ by the distinct-level bound from (4) and $m\le1$. Among groups with $k\ge1$, $i\le I$, the groups of multiplicity $m<Y$ account for $O_C((1+Y)^{2I+1}\sqrt B)=o(a)$ generators as well. Hence at least $3\delta a$ generators occur in groups with $k\ge1$ and $m\ge Y$, and $D\ge3\delta a$.

For each fixed profile the multiplicity of $\beta'$ is bounded by
$$
                      f^\beta\exp\{-3\delta a\log Y+O(a)\}.                    \tag{10}
$$

Indeed use [F Lemma 5](../repeated-sites/Repeated.md#52-many-generators-left) with the signs in the expansions of the exterior powers bounded in absolute value. Each factor with inner size $k\ge1$ gives a distribution in absolute majorant by choosing an outer permutation of $m$ and an inner permutation of $k$ independently for each outer cycle. The total size minus number of cycles is at least $m$ minus the number of outer cycles. By [the character estimate](../third-row/Cycles.md#1-two-estimates-for-symmetric-group-characters) the normalized absolute character is bounded by $C_1^D(1/(\delta Y))^{D-\ell(\rho)}$ at type $\rho$. Each kept group therefore costs at most
$$
           \frac1{m!}\prod_{j=0}^{m-1}(1+j/(\delta Y))\le(2\mathrm e/(\delta Y))^m .
$$
The remaining groups cost at most one in this expectation. Also $f^{\beta'}=f^\beta$.

The assignment count is bounded by ordering the generators first and choosing the numbers of their positions for each of the three alphabets, in at most $3^p$ ways. Fill the first two sets of positions by their prescribed weights, overcounting subsets by words. By the multinomial theorem and (6) this costs at most $\exp(\delta a\log Y/8)$. Include the input count of Section 2. The resulting bound is $f^\beta\exp(-2\delta a\log Y)$ eventually. We compare with a positive contribution in Section 6.3.

## 5. Two equivariant projections

We now treat (ii) and (iv) by one construction. Within retained pairs of size at most $I$, select the following generators.

* In (ii) select the $n_0$ and $n_2$ generators. Thus the subset uses all $e$ letters outside the prefix, and $e$ is even. There are at most $4\delta a$ surviving generators. We have $n_2>(1-6\delta)a$.
* In (iv) select all generators with $A=\varnothing$, including those with $e=0$. At most $V+\delta a/4<(1-15\delta/4)a$ survive, since each small survivor uses at least one of the $V$ column letters. More than $7\delta a/4$ selected generators have $e\ge1$, by the lower bound on $n'$.

Use a profile $m_{iv\alpha}$ counting selected generators, before specifying individual subsets or letters of $Z$. Put
$$
       c_j=\sum m_{iv\alpha}\alpha_j,\qquad
       E=\bigotimes_{iv\alpha:\ e>0}\operatorname{Sym}^{m_{iv\alpha}}(V_e),
       \qquad t=\sum m_{iv\alpha} e.
$$
Here $E$ is in the original alphabet $X$. Write $F_0$ for the original factors with the selected multiplicities removed, keeping all singleton and further rows.

**Lemma 4.** In either case the rank is at most the sum, over the indicated profiles and $\theta\vdash t$ subject to the restrictions below, of
$$
                  [E]_\theta
        \left[F_0\otimes\bigotimes_{j=1}^r V_{c_j}
                            \otimes\mathbf S_\theta X\right]_\nu .             \tag{11}
$$

In (ii) keep $\theta_1\le s$. In (iv) keep $\theta\subseteq\beta$.

**Proof.** For each pair of size $i\le I$ apply to a generator the identity plus the sum of $z_{iv\alpha}\Delta_{\alpha,e}$ over the allowed choices of $\alpha$, requiring even $e$ in (ii) only. This is the symmetric coproduct into $r$ shared symmetric algebras of degrees $\alpha_j$ and one private $V_e$ for the triple $(i,v,\alpha)$, using scalars when $e=0$. Multiply in these algebras and in the algebra of the original generators, keeping the coefficient specified by the profile. This is a $\operatorname{GL}(X)$ map to $F_0\otimes\bigotimes_j V_{c_j}\otimes E$. Follow it by the sum of the isotypic projections on $E$ to the specified list.

To see that the resulting maps detect the indicated projection, evaluate the shared powers at the respective prefix coordinate covectors and project all private copies to the alphabet $W$. Before restricting the types of $E$, the operation on a single generator in the component $x^\alpha V_e(W)$ gives the original generator and, for an allowed type, its marked private copy times a nonzero scalar. This holds because no prefix letter may land in $W$ and no other letter can go into the evaluated powers. The restriction of $E$ to the alphabet $W$ commutes with its Schur projections by functoriality.

Transpose on the $W$ part as in Section 4.1, keeping the original prefix weight fixed. In (ii) project all private factors onto the first $s$ coordinates. This kills every private total type $\theta'$ of length greater than $s$, so the earlier restriction on $E$ has no effect on this test.

In (iv) project all private factors onto $Z$. We justify the sharper restriction on $\theta$ in this case. Before transposition, after evaluation and projection into $W$, work in type $\tau$ for $W$. Indeed the operations are equivariant there and the input is highest for $W$. After transposition this is type $\tau'$. Separate the surviving $W$ factors into types $\zeta'$. For a nonzero component we need $c^{\tau'}_{\zeta',\theta'}>0$, in particular $\zeta'\subseteq\tau'$. The projection of the private factors onto $Z$ forces the entire weight $b_1,\ldots,b_s$ onto the surviving factors. By dominance,
$$
        \sum_{j\le s}\tau'_j=\sum_{j\le s}b_j
                         \le\sum_{j\le s}\zeta'_j\le\sum_{j\le s}\tau'_j .
$$
Thus the first $s$ rows of $\zeta'$ and $\tau'$ agree. Their skew diagram, after translation, is $\beta'/(\zeta'_{s+1},\ldots)$. The Littlewood–Richardson rule now gives $\theta'\subseteq\beta'$. Consequently all the deleted private types give zero after this test. This argument takes place before any further projection on the surviving factors.

In the surviving original pairs of sizes through $I$, discard every generator that meets the selection rule in the case at hand. Exactly the selected generators must have gone into the private factors. This follows directly from the coproduct on each prefix summand after (8). With even $e$ it is the ordinary symmetric splitting, while with odd $e$ the splitting is exterior. For the latter the monomial is a wedge of distinct basis elements. The required subset of them is unique, giving a nonzero coefficient up to sign. Moving factors between the ordered blocks also gives only the signs from the twist. With even $e$ identical terms add with a positive multiplicity. Pure prefix factors are recorded by the profile.

The profile and private monomials, together with the surviving original monomials, recover the input monomial. Consequently a vector killed by all the projected equivariant maps has zero component in the case being tested. The specialization was used only to check this kernel inclusion. The ranks before specializing are bounded by (11) by complete reducibility. $\square$

**Costs in (11).** We may assume $\ell(\theta)\le h$, by inclusion of diagrams in tensor products. The number of profiles at fixed original data has log $O_C(k_0\log a+\sqrt{k_0 B})$ for $k_0=O_C(1+Y^I)$ types. Indeed record each type by a partition of its scalar cost and its count at zero as in [F (13)](../repeated-sites/Repeated.md#6-counting-the-polarization-profiles). The number of possible $\theta$ costs $\exp(O_C(\sqrt a))$ by the partition bound. In (ii) we have
$$
                           [E]_\theta\le\exp(o(a/R^{1/16})).                  \tag{12}
$$
To verify this, transpose $E$ and evaluate on $s$ variables. Each factor becomes $\operatorname{Sym}^m(\bigwedge^e\mathbb C^s)$, of dimension at most $(p+1)^{\binom{s}{e}}$. A bound charging $\log a$ per level can be too large. Instead count all monomials in the transposed product by recording the multiplicities of individual subsets at each level. This refines the profiles to at most $O_C((1+Y)^{2I})$ types. The same partition bound applies since their total scalar cost remains at most $B+C_0a$. The log bound is $R^{o(1)}(\sqrt B+\log a)=o(a/R^{1/16})$, proving (12).

For (iv) the sharper condition on $\theta$ gives
$$
                     [E]_\theta\le f^\theta\exp(-\delta a\log Y+O(a)).        \tag{12a}
$$
Indeed $\theta\subseteq\beta$ has both sides at most $a/Y$ and $t\ge7\delta a/4$. Among the $e>0$ generators the groups of multiplicity below $Y$ account for $O_C(Y(1+Y)^I\sqrt B)=o(a)$ factors. Apply the character argument of (10) to $E$ with at least $\delta a$ generators in the large groups. Here the factors use ordinary symmetric powers. There is no need to count the assignments in Section 4.3 for this bound.

## 6. Realizing a diagram of small width many times

Write $N_0=\lfloor a/R^{1/16}\rfloor$ and recall $P=\lfloor a/R^4\rfloor$. An unmarked product at $P$ levels uses the pairs in (3) at positive integer levels through $P$, with each pair used as one group.

**Lemma 5.** Suppose $\rho\subseteq\nu$ has even size and width $w\le R^{10}$. Assume its first $\lfloor R^{1/32}\rfloor$ columns contain at least $(2-16\delta)a$ boxes, with zero padding. Then there exists an unmarked product at $P$ levels, of count at most $(1-32\delta)a+o(a)$ and sizes at most $J$, containing $\mathbf S_\rho X$ with multiplicity at least $\exp(N_0M)$.

**Proof.** Work with $\rho'$ on $w$ letters. We use the PRV theorem of Kumar and Mathieu, in the form recalled by [Montagard, Pasquier and Ressayre, Section 1.1](https://math.univ-lyon1.fr/~ressayre/PDFs/prv_MPR.pdf#page=2). For a tensor product of polynomial irreducibles we may permute the coordinates of their highest weights independently, add and sort to obtain a constituent. The multifactor statement follows by applying the two-factor theorem successively and undoing any intermediate sorting in the next permutation. Every construction below uses *even* sizes $i$. Thus (8) permits us to transpose the resulting product back to the prescribed symmetric powers.

### 6.1. A component of large multiplicity

There are at least $l$ coordinates of $\rho'$ of size at least $N_0$ eventually. Otherwise the number of boxes in the indicated initial columns is at most $v_l+R^{1/32}N_0\le (2-64\delta)a+o(a)$, contrary to the hypothesis.

Choose $d$ even nearest to $l/2$, breaking ties arbitrarily. Use the first $\lfloor P/2\rfloor$ levels and distribute $N_0$ factors of size $d$ as evenly as possible among them. Every count $m$ is at most $R^5$ eventually. On $l$ letters,
$$
            \binom ld\ge R^{16},\qquad
           \dim\operatorname{Sym}^m(\bigwedge^d\mathbb C^l)
                    \ge \left(\binom ld\right)^m/m!\ge R^{11m}.
$$
The binomial bound follows by the central binomial estimate and $32\log 2>16$. The number of constituent shapes is at most $(dN_0+1)^l$, and each dimension is at most $(dN_0+l)^{l^2}$ by Weyl's formula. Their logarithmic costs are $o(N_0M)$ by (2). Thus some shape $\sigma$ occurs with multiplicity at least $\exp(N_0M)$. Its width is at most $N_0$, since the product is contained in the product of $N_0$ exterior powers and each adds a vertical strip. This shape has the same multiplicity on $w$ letters. Place its coordinates on $l$ positions of size at least $N_0$ in $\rho'$.

### 6.2. Filling the remaining coordinates

Subtract the placed weight. The remaining list $b$ is nonnegative and has even sum at least $(2-16\delta)a-o(a)$ since $dN_0=o(a)$. Its maximum is at most $h\le(1-64\delta)a$, hence at most half its sum.

Here is the filling estimate we use. For any nonnegative integral list of length $w$ with even sum and maximum at most half the sum, separate an initial block of length $\min(l,w)$ and the remaining block. Denote their sums by $U,W$ and their maxima by $H,T_0$, using zero for empty blocks. There is a decomposition
$$
 \begin{gathered}
          b=\sum_j m_j\mathbf1_{A_j},\qquad |A_j|\ \text{positive even},
     \qquad \sum_j m_j\le\max(H,U/2)+3T_0+1,\\
                              \#\{j\}\le2w^2+1 .                              \tag{13}
 \end{gathered}
$$

To prove this, regard the entries as degrees of vertices. Take
$$
                      q=\max(U\bmod 2,\,2H-U,\,2T_0-W).
$$
Any loopless multigraph with these degrees has at least $q$ edges between the blocks, by parity and the demands of the largest vertices. Also $q\le\min(U,W)$ by the maximum assumption, and $U,W,q$ have the same parity.

In the first block keep degrees of total $U-q=2x$ with each at most $x$, pairing them within the block. This choice is possible since truncating each degree at $x$ leaves at least $2x$ in all. If two degrees reach $x$ this is immediate. If only the maximum reaches it, use $U-H\ge x$. The case where none reaches it needs no truncation. Trim further as needed to reach $2x$. To pair the kept degrees, list the names of the vertices with these multiplicities in consecutive blocks and match positions $x$ apart. No name is paired with itself. Do the same in the second block, and pair the $q$ leftover ends in each block across the cut.

For the edges meeting the first block take one two-element set per distinct vertex pair, with multiplicity the number of such edges. These cost $(U+q)/2$ factors. In the second block color the internal edges with $2T_0$ colors so that each color class is a matching. Process all parallel edges between two vertices as a group of size $m$. At each end at most $T_0-m$ colors have been used, so at least $m$ are free at both ends. Choose the first $m$ common free colors in a fixed order.

In that order, the list of matchings initially consists of a single constant interval if nonempty. At each step every old interval has constant availability and at most one interval splits. Hence at most $1+w^2$ intervals suffice. Ignore empty matchings and take $A_j$ to be the vertices of a matching and $m_j$ its interval length. The total cost is at most $(U+q)/2+2T_0\le\max(H,U/2)+3T_0+1$, proving (13).

In our application $U\le v_l\le(2-64\delta)a$, $H\le h$ and $T_0\le Ca/l=o(a)$ because subtraction only decreases the entries. Use one fresh level for each term in (13). The factor $\operatorname{Sym}^{m_j}(\bigwedge^{|A_j|}\mathbb C^w)$ has the rectangle $(m_j^{|A_j|})$ as its highest constituent by taking a power of the highest vector. Place its weight on $A_j$. The remaining levels suffice since $w^2$ is polylogarithmic in $a$. By PRV the original $\rho'$ occurs with at least the multiplicity of $\sigma$. The count including $N_0=o(a)$ is at most $(1-32\delta)a+o(a)$, and all sizes fit. Transpose back. $\square$

### 6.3. Finishing projection (iii)

When $V\ge(1-4\delta)a$ and $D\ge c_0a$ for a fixed $c_0>0$, we have
$$
                \mathcal B\ge f^\beta\exp(-Ca\log M-O_{c_0}(a)).              \tag{13a}
$$
Indeed the left block with column heights $b_1,\ldots,b_s$ has area $V$. If needed delete a corner to make its size even. By (7) its maximum column height is less than half its remaining area. Apply (13) directly to its column list and use the rectangle construction, without the component of Section 6.1. The same bounds $U\le v_l$, $H\le h$, $T_0\le Ca/l$ hold with zero padding. Thus the required count is at most $(1-32\delta)a+o(a)$ at levels through $P$. Restore the possible corner with one separate $V_1$.

Use (5) for $\beta$ with a mark and at most $\delta a$ factors, shifting the unmarked levels by $P$. The left block and $\beta$ give $\tau$ by the highest weight product, since their rowwise sum is $\tau$. Restore the initial $r$ rows from bottom to top by Pieri, splitting any row larger than $J$ into pieces of size at most $J$ via the symmetric coproduct. Use fresh levels above $2P$ for all extra factors including the possible corner, of count $O_C(r+1)=o(a)$. Then (3) holds since the scalar cost is $O_C(a(P+r+1))=o(B)$. This proves (13a). For (iii) apply it with $c_0=3\delta$. Since $C\log M\le\delta\log Y/64$, Section 4.3 gives an overall upper bound of $\exp(-\delta a\log Y)\mathcal B$ for (iii).

## 7. Incorporating displaced rows

The count may have used up the available scalar degree even though many factors have been removed. We will displace some additional factors to obtain room. The next lemma incorporates the resulting rows without assuming anything about their lengths other than a bound on their sum.

**Lemma 6.** Let $\theta$ be as in a contributing term of (11) in case (ii), so $(2-12\delta)a\le|\theta|\le Ca$, $\theta\subseteq\nu$ and $\theta_1\le s\le CY$. Take a tensor product $D_0$ of rows of total size $t_0\le K a/R^{1/8}$ with $K$ fixed. For any constituent $\phi$ of $\mathbf S_\theta X\otimes D_0$ with $\phi\subseteq\nu$, put $m_\phi=[\mathbf S_\theta X\otimes D_0]_\phi$. There is a product using one marked $V_2$ and unmarked levels $1$ through $3P$, of total count at most $(1-32\delta)a+o(a)$ and sizes at most $J$, with $\phi$ multiplicity at least
$$
                           m_\phi\exp(N_0M/2).                                  \tag{14}
$$

**Proof.** Set $D_1=a/R^8$. Remove the $r_1$ initial rows of $\phi$ longer than $D_1$, leaving $\pi$. Then $r_1\le C R^8$. Take
$$
         s_1=\max\big(s,\#\{j:\pi'_j>D_1\}\big),\qquad
      \rho_i^0=\min(\pi_i,s_1),\qquad \gamma_i=(\pi_i-s_1)_+ .
$$
We have $s_1\le R^{10}$ eventually. The bottom right diagram $\gamma$ has both sides at most $D_1$, and lies entirely outside $\theta$. Write $u=|\gamma|\le t_0$. The first $s$ columns of $\rho^0$ contain at least $|\theta|-r_1s$ boxes, since $\theta\subseteq\phi$. In particular they contain at least $(2-12\delta)a-o(a)$ boxes, and $s\le R^{1/32}$ eventually.

By embedding each row in the full tensor power, $m_\phi\le f^{\phi/\theta}$. To count paths from $\theta$ to $\phi$, record the positions of the $u$ moves in $\gamma$, then a standard tableau of $\gamma$. For the other moves record either the row in the initial $r_1$ or the column in the following left block. At each step the address determines the next cell if valid. A prescribed column used below the first $r_1$ rows can only be extended at its bottom. Hence
$$
          m_\phi\le\binom{t_0}u(r_1+s_1)^{t_0-u} f^\gamma
                    \le f^\gamma\exp(O_{C,K}(t_0 M)).                         \tag{15}
$$

If $|\rho^0|$ is odd remove one corner and reserve a $V_1$. Then remove a horizontal strip of two boxes and reserve the mark $V_2$. This is possible since even after the first deletion the height is at most $h<a$ and the area exceeds $a$. For example decrease the last two positive column heights by one. The result satisfies $\rho\subseteq\rho^0\subseteq\phi\subseteq\nu$. The lower bound for its first $s$ columns is still at least $(2-16\delta)a$, so it meets Lemma 5. That lemma gives multiplicity $\exp(N_0M)$ or more on levels through $P$.

**The small remaining diagram.** There is a product on levels $P+1,\ldots,2P$ with at most $u$ factors of positive size at most $J$, having multiplicity at $\gamma$ at least
$$
                           f^\gamma\exp(-O_C(uM)).                             \tag{16}
$$
For $u\le P$ use $u$ copies of $V_1$ at distinct levels, allowing the empty product. For $u>P$ use [F Section 4](../repeated-sites/Repeated.md#4-a-positive-sum-with-few-factors), up to the step of restoring initial rows, with size parameter $u$, $N'=u/M$, $P'=\lfloor u/R^6\rfloor$ distinct levels and $z=R^{-1}$. Here $P'\le P$, $P'\to\infty$, $D_1/N'\le (1+o(1))M/R^4\to0$, and $M=O(\log\log N')$. For clarity the Poisson expansion is
$$
 \begin{aligned}
   [s_\gamma]\exp\left(\sum_{j\ge1}P'z^j(H^{(j)}-1)/j\right)
    =e^{-P'z}\sum_{l\ge0}\frac{(P'z)^l}{l!}[s_\gamma]H^l
                    \exp\left(\sum_{j\ge2}P'z^j(H^{(j)}-1)/j\right),
 \end{aligned}
$$
where $H=\sum_{i\ge0}h_i$ and $H^{(j)}=\sum_{i\ge0}h_i[p_j]$. The longer cycles have array cost $O((P'/N')z^2\exp(\epsilon(1+M)))=o(1)$ with small fixed $\epsilon$, using the [complete series estimate](../third-row/Cycles.md#3-consequences-for-complete-series). As in F (10), for $l\ge e^{-24}N'$ the individual Schur coefficient on the right is positive and equals $(f^\gamma/u!)l^u\exp(o(u))$. For smaller $l$ its absolute value is at most $2(f^\gamma/u!)(e^{-24}N')^u\exp(o(u))$ by marking all powers except the first. The Poisson weight at $\lceil N'\rceil$ is at least $e^{-9u}$ eventually since $\log(N'/(P'z))=7M-\log M+o(1)$. That term dominates the small $l$ error. We obtain a lower bound $f^\gamma\exp(-u\log M-O(u))$.

The left side is a nonnegative sum over products with $P'$ distinct available levels, with weights $z^k\le1$ for $k$ occupied factors. There are at most $2^{2u+P'}$ profiles by writing their sizes in level order and recording the counts at each level. Some single profile therefore satisfies (16). A nonzero profile uses sizes at most $\gamma_1$ by Pieri. This proves (16).

Allocate the possible $V_1$ and each removed initial row to its own level above $2P$. These levels fit, and $\phi_1\le s+t_0=o(a)$. Restore the strips by Pieri. The tensor product for $\rho^0$ and $\gamma$ contains their rowwise sum $\pi$ by the highest weight product. Restore the initial rows by Pieri from bottom to top. These operations preserve the stated lower multiplicities. Combining (15) and (16) gives (14) since $t_0=o(N_0)$ and $M\to\infty$. The extra count above Lemma 5 is $O(r_1+u+1)=o(a)$ as claimed. $\square$

## 8. The scalar degree and the last comparison

We bound (11) by a small multiple of $\mathcal B$. Fix its profile and $\theta$. Let $G$ be the product of the surviving retained pairs, and $D_2$ the individual rows comprising the singletons, further rows and shared prefix powers. The latter list has at most $K_1\sqrt B$ nonempty rows for some fixed $K_1$, by the distinct-level bound, (4) and $r\le CY$. Its total size $Q_2$ is at most $Ca$. The multiplicity yet to bound, apart from the factor estimated in (12) or (12a), is
$$
                              [G\otimes D_2\otimes\mathbf S_\theta X]_\nu .      \tag{17}
$$
We will use a single profile in (3) to bound (17). Its partition weight need only be at least one.

### 8.1. Reserving scalar degree

Put $Z_0=B/R^{1/6}$. We have $Z_0/a\to\infty$. The surviving pairs have scalar cost $S_0\le B+C_0a$. If $S_0>B-2Z_0$, remove factors in order of decreasing $v/i$ until their scalar cost is at least $3Z_0$. Here all copies of a pair are counted separately. There are enough factors since $Z_0=o(B)$. The removed factors before the last one have combined size at most
$$
                    3Z_0\,Ca/S_0=O_C(a/R^{1/6}),
$$
because every such prefix has scalar cost per box at least $S_0/(Ca)$. Keep the last removed factor, of size at most $J$, for an individual level. In the other case no removal is needed. The remaining scalar cost is at most $B-2Z_0$ eventually. These changes use the inclusions $\operatorname{Sym}^n V_i\hookrightarrow\operatorname{Sym}^{n-1} V_i\otimes V_i$ for the removed copies.

Shift the remaining pairs up by $4P$ levels. Restore the last removed factor, if present, at level $3P+1$. Reserve levels through $3P$ for the replacement in Section 8.3. Together the shifts and the contributions using the reserved levels cost $O_C(aP)=o(Z_0)$, since the total degree is bounded by $Ca$.

### 8.2. Handling the list $D_2$

If $Q_2\le a/R^{1/8}$, put all of $D_2$ in the individual list for the replacement in Section 8.3. Otherwise we realize $D_2$ in a tensor product on fresh pairs above level $4P$. To see this let
$$
      N_2=\lceil 20(K_1+1)\sqrt B\rceil,\qquad
      D_3=Q_2/N_2,\qquad U_2=\lceil K_2 a/R^{3/4}\rceil .
$$
Then $D_3\gtrsim R^{3/8}$, $2D_3<J$ eventually. Choose $N_2$ integral sizes in $[D_3/2,2D_3]$ of total $Q_2$, at levels $4P+1,\ldots,4P+U_2$, avoiding the shifted pairs and each other. At most $2Ca/D_3+N_2=O_{C,K_1}(a/R^{3/8})$ pairs in that interval are forbidden. Meanwhile $D_3 U_2\gtrsim K_2 a/R^{3/8}$ with implied constant independent of $K_2$. As in [F Section 7](../repeated-sites/Repeated.md#7-redistributing-the-individual-rows), choose each of the first $N_2-2$ sizes within $D_3/8$ of the mean on the side reducing the accumulated deviation. For the final two use a common level, choosing one size in the same way and forcing the other by the sum. Every forbidden pair excludes at most two choices then, and equality excludes at most $U_2$ more. Thus a fixed sufficiently large $K_2$ works.

The original row sizes dominate the new ones, since their nonempty prefix averages in decreasing order are at least $20D_3$. Hence the inclusion of $D_2$ into the tensor product follows from successive unit transfers and Pieri. The pairs are distinct so no additional symmetrization occurs. Their scalar cost is
$$
                   N_2(4P+U_2)=O_{C,K_1,K_2}(B/R^{1/4})=o(Z_0).
$$
Their count $N_2$ is $o(a)$.

### 8.3. Comparing the multiplicities

Take $D_0$ to consist of the rows removed before the last one in Section 8.1 and, in the small case, the list in Section 8.2. Its size is $O_C(a/R^{1/8})$. Let $G'$ be the product of the shifted pairs, the possible last removed factor, and the new pairs of Section 8.2 in the large case. Then (17) is bounded above by
$$
              \sum_{\phi}m_\phi[G'\otimes\mathbf S_\phi X]_\nu,
                    \qquad m_\phi=[\mathbf S_\theta X\otimes D_0]_\phi .
$$
Only $\phi\subseteq\nu$ need be considered by the Littlewood–Richardson rule. In both cases below the final scalar cost is at most $B-2Z_0+o(Z_0)\le B-a-2$. This argument requires no initial slack in (4).

**Case (ii).** Apply Lemma 6 to each summand on the levels kept separate in Section 8.1. This gives a product in (3) because the original surviving count was at most $4\delta a$, the replacement costs at most $(1-32\delta)a+o(a)$ and the other additions cost $o(a)$. Each summand in the upper bound on (17) is therefore at most $\exp(-N_0M/2)\mathcal B$. The number of possible $\phi$ costs $\exp(O_C(\sqrt a))$ by the partition bound. Together with (12), the profile bounds and the cost of inputs in Section 2, the entire case (ii) costs at most $\exp(-N_0M/3)\mathcal B$ eventually.

**Case (iv).** We have $|\phi|\ge t\ge7\delta a/4$ and both sides of $\phi$ are at most $a/Y+t_0=o(a/M)$ since $\theta\subseteq\beta$. Use the marked version of (5) on the reserved levels. The original surviving count was at most $(1-15\delta/4)a$, so including at most $\delta a$ new factors and the $o(a)$ other additions gives a product in (3). Consequently
$$
            f^\phi [G'\otimes\mathbf S_\phi X]_\nu
                         \le \exp(Ca\log M+O(a))\mathcal B .
$$
On the other hand $m_\phi\le f^{\phi/\theta}$ as in (15), and $f^\theta f^{\phi/\theta}\le f^\phi$ by counting paths through $\theta$. Thus (12a) including the full factor $[E]_\theta$ bounds the contribution of this summand by
$$
                  \exp(-\delta a\log Y+Ca\log M+O(a))\mathcal B .
$$
Summing as in (ii) gives at most $\exp(-\delta a\log Y/2)\mathcal B$ eventually. As $R_*=o(N_0)$, combining all four projections proves Lemma 3. $\square$

## 9. Application and scope

Substitute Lemma 3 for F Lemma 3 in [F Section 8](../repeated-sites/Repeated.md#8-returning-to-ordinary-multiplicities). Use our fixed $\delta=\epsilon/64$ throughout that substitution, including in $J$ and the reference sum. The [underlying reduction](../slot-complex/Slots.md#12-proof-of-the-extension) permits this variable choice of fixed positive margin. The form of the inputs, cutoff and exponential saving in $R_*$ is unchanged. As detailed there the three uses are the omitted cochains, the change of tag and the terms with a large total in individual rows. Those reductions and the remaining strip and coefficient estimates use $p\le Ca$ at the scalar scale (2). The stronger height restriction in F was used inside its counting argument. Hence the relative formula is
$$
      T-S=(1+o(1))\mathcal M,\qquad \mathcal M\ge e^{-o(R_*)}\mathcal B\ge0
$$
with $\mathcal M$ as in [the two-box draft](../slot-complex/Slots.md#8-the-relative-formula), including its zero case. This proves Proposition 2 and Theorem 1. Moreover if $V\ge(1-4\delta)a$ and $D\ge c_0a$ eventually in the construction of Section 3 for some fixed $c_0>0$, (13a) gives $\mathcal B>0$ and hence $T>S$ eventually. For this strictness criterion one may use any scale in Section 3 satisfying (6). $\square$

### 9.1. An example with height close to the smaller degree

Fix $0<\xi<1/8$ and a constant $A>2$. Take
$$
 \begin{gathered}
 b=a+1,\qquad B=\lfloor a^2/(\log a)^2\rfloor,\qquad
 H=\lfloor (1-2\xi)a\rfloor,\qquad H_3=\lfloor\xi a\rfloor,\\
             w=\lfloor\sqrt a\rfloor,\qquad m=\lfloor Aa/w\rfloor,\qquad
        \nu=(a,w^m,3^{H_3-m},2^{H-H_3}).
 \end{gathered}
$$
Set the first part by the total. Then $p/a\to 3-3\xi+A$, $M\sim2\log\log a$, $h=H+1$ and $v_3/a,v_L/a\to2-3\xi$. Thus (1) and (2) hold with $\epsilon=\xi/2$, $k=3$ and $C=A+4$. At every scale in Section 3 the first row is removed and $s=3$ eventually. Then $V/a\to2-3\xi$ and $D/a\to A$. The comparison is eventually strict. The height can exceed any prescribed fixed fraction less than one, while deleting any fixed number of initial rows still leaves more than $2a$ boxes eventually.

### 9.2. Boundary of the result

The estimate on $v_l$ is used for the factor count in (13) and to guarantee enough coordinates in Section 6.1. The height alternatives ensure that when $V$ is large, a column never needs more partners than the other columns can supply. For example, a column list starting with heights $0.8a,0.3a$ and no other long columns has total $1.1a$ but fails this pairing condition. Nor does this argument treat arbitrarily large $p/a$. The unrestricted ordinary comparison remains open in this work.
