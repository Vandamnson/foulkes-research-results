# Repeated factors and a linear area below the second row

Research draft of 23 December 2026. Work in characteristic zero. This proof and earlier arguments it uses await independent mathematical review.

## 1. Results

Write $\lambda=(ab-B-p,B,\nu)\vdash ab$ with zero padding and put
$$
        p=|\nu|,\qquad h=\ell(\nu),\qquad
        S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Thus $h$ counts the rows strictly below row two. All logarithms are natural.

**Theorem 1.** For every fixed $C\ge2$ there is a constant $K=K(C)$ such that for all sufficiently large $a$ and every $b\ge a$,
$$
          \boxed{\qquad p\le Ca,\qquad h\le a/(\log\log a)^K
                                  \quad\Longrightarrow\quad T\ge S .\qquad}      \tag{1}
$$
There is no further restriction on the widths, the two leading rows or the gap. In particular every fixed power bound $h\le a^{1-\eta}$, $\eta>0$, suffices here for every fixed $C$. The exponent in the proof is large and the threshold is unspecified.

The [earlier area comparison](../slot-complex/Slots.md#10-setting-aside-a-fixed-number-of-rows) permits arbitrary height when deleting a fixed number of rows of $\nu$ leaves at most $(2-\epsilon)a$ boxes. The [third-row bound](../third-row/Third.md#1-results) imposes no area condition when $\nu_1$ is small enough. Here, even after deleting any fixed number of rows, the remaining area may be an arbitrarily large multiple of $a$, and the third row may itself be proportional to $a$.

**Proposition 2.** Suppose $b>a$, $a\to\infty$ and
$$
       R=a^2/B\longrightarrow\infty,\qquad R\le(\log a)^4,\qquad
       M=\log R,\qquad a/2\le p\le Ca,\qquad h\le a/M^{K_0(C)} .                 \tag{2}
$$
Then the [relative estimate (13)](../slot-complex/Slots.md#8-the-relative-formula) holds with cutoff $J=\lfloor15a/16\rfloor$. In particular $T\ge S$ eventually. If
$$
                      \sum_{i:\,\nu_i\le a/M^{K_0(C)}}\nu_i\ge a/2,             \tag{3}
$$
then eventually $T>S$.

To deduce Theorem 1 let $K=K_0+1$ and suppose there are failures along a sequence with $a\to\infty$. Discard the diagonal. By the [two-box result](../slot-complex/Slots.md#1-main-result) we can take $p\ge a/2$. The [quadratic second-row estimate](../quadratic-second/Second.md#1-result-and-outline) gives $B=o(a^2)$. By [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) we have $B+p>a^2/(10^7\log a)^2$, so eventually $B>0$ and $R\le(\log a)^4$. Since $M\le4\log\log a$, (1) implies the height condition in (2) eventually. Proposition 2 gives a contradiction.

### 1.1. Strategy

When many factors are occupied we divide the calculation according to which letters occur in them. Factors using only the first few coordinates can be combined by polarization. If many factors contain other letters, repetitions at each scalar level impose many symmetries. A character bound then makes the corresponding multiplicity small, even after we count all possible assignments of the first coordinates.

The upper bound must be compared with an actual positive term or sum in the ordinary comparison. We construct such a sum with few occupied factors. Its coefficient can be bounded from below by expanding in the number of fixed points and controlling all longer cycles. Both estimates use the same standard tableau dimension, so the ratio can be estimated without a lower bound on that dimension.

## 2. The counting estimate needed

We use [Two boxes per factor](../slot-complex/Slots.md), abbreviated below to Slt, and [Counting occupied factors](../generator-count/Count.md), abbreviated to G. Use the parameters
$$
        \delta=1/16,\qquad L=\sqrt R,\qquad
        R_*=\sqrt B/(\log L)^{3/4},\qquad J=\lfloor(1-\delta)a\rfloor .
$$
Here $R_*$ is the quantity denoted by $R$ in those two arguments. In particular $B/a=o(R_*)$, $R_*=o(a)$ and $a^{1-\eta}=o(R_*)$ for every fixed $\eta>0$.

Write $V_i=\operatorname{Sym}^i X$ on a space of sufficiently large dimension. We use the positive reference sum $\mathcal B$ of [G (3) and (4)](../generator-count/Count.md#2-a-positive-reference-count). Recall a subcount of it. Use $m\ge1$ marked factors giving
$\operatorname{Sym}^m(\bigoplus_{i=2}^J V_i)$
and unmarked pairs $(i,v)$ with multiplicities $n_{iv}$, $1\le i\le J$, $v\ge\mathbf1_{i=1}$, giving $\bigotimes_{i,v}\operatorname{Sym}^{n_{iv}}V_i$. Count the multiplicity of $\nu$ times the number $\mathsf p(X_0)$ of ordinary partitions of $X_0$, under
$$
               m+\sum n_{iv}\le J,\qquad
               X_0+\sum v n_{iv}=B-a-1+m,\qquad X_0\ge2.                      \tag{4}
$$
This is included by principal specialization as explained after G (5). The restriction on $X_0$ is sufficient for inclusion.

**Lemma 3.** Assume (2). Take the inputs to [Slt Lemma 9](../slot-complex/Slots.md#11-the-count-after-polarization). They consist of

* retained pairs $(i,v)$ with $2\le i\le J$, $v\ge0$, contributing $\operatorname{Sym}^{n_{iv}}V_i$,
* singletons at levels $v\ge0$, contributing $V_{t_v}$ at each level of positive multiplicity $t_v$,
* a list of $o(R_*)$ further rows, contributing their tensor product of symmetric powers.

The total degree is $p$. At fixed retained and singleton data the choices of further rows and other labels, including numerical weights, cost at most $\exp(o(R_*))$. Use the weight $\mathsf p(X_0)$ for $X_0\ge0$ with
$$
              X_0+\sum_v v t_v+\sum_{i,v}v n_{iv}\le B+C_0a
$$
for fixed $C_0$. Write $n=\sum n_{iv}$ and let $Q$ be the combined size of the singleton and further rows. Suppose
$$
                        n+Q>J\quad\text{or}\quad Q\ge\delta a/2 .              \tag{5}
$$
Then the sum of the weighted multiplicities of $\nu$ is at most $\exp(-cR_*)\mathcal B$ for some $c>0$.

Only this lemma needs to replace an estimate in the previous argument. We detail the substitution in Section 8.

## 3. Choosing the initial rows

We give explicit, unoptimized exponents. Put
$$
     d_0=\lceil 8 C\rceil,\qquad s=\lceil24 C\rceil,\qquad
     d_j=2^j d_0\ (0\le j<s),\qquad K_0=d_{s-1}.
$$
For some $Y=M^{d_j}$ the rows strictly longer than $a/Y$, of number $r$, satisfy
$$
          \sum_{i\le r}\nu_i\log(Ca/\nu_i)\le \tfrac18 a\log Y.                \tag{6}
$$
Indeed for each row of positive length $v$, sum $\log(Ca/v)/\log Y$ over all scales at which $v>a/Y$. Starting with the first such scale $Y_0$, the sum is at most $2(1+\log C/\log Y_0)$. Thus the mean of the left side divided by $\log Y$ is at most $(2+o(1))Ca/s$. This gives (6) eventually.

Use this $Y$ and split the row list after $r$. Put $\beta=(\nu_{r+1},\ldots)$ and $D=|\beta|$. We have
$$
       r\le CY,\qquad \max(\beta_1,\ell(\beta))\le a/Y,\qquad
       M^{d_0}\le Y\le M^{K_0}=R^{o(1)} .                                    \tag{7}
$$
Use zero for a missing first part. Estimates below hold for any such choice satisfying (6).

## 4. A positive sum with few factors

Let $f^\beta$ count standard tableaux of shape $\beta$. We first show that the reference count is large enough whenever $D\ge a/2$.

**Lemma 4.** In (2) and (7), for $D\ge a/2$,
$$
                       \mathcal B\ \ge\
             f^\beta\exp\{-D\log M-O_C(a)\} .                                 \tag{8}
$$

**Proof.** Work first with a partition $\gamma$ of size $a/3\le t\le Ca$ whose largest row and column are at most $a/Y$. Write $F_\gamma=f^\gamma/t!$, $N=a/M$, $H=\sum_{i\ge0}h_i$ and take $P=\lfloor a/R^2\rfloor$ distinct scalar levels. Put $z=R^{-1}$ and consider
$$
   A_\gamma(z)=[s_\gamma]\exp\left(
         \sum_{j\ge1}\frac{P z^j}{j}(H^{(j)}-1)\right),
        \qquad H^{(j)}=\sum_{i\ge0}h_i[p_j].
$$
Each coefficient of $z^k$ is a nonnegative integer. It counts $k$ factors of positive size, symmetric within each size and level, with no scalar weight recorded. The symbol $z$ may first be read as a formal variable and then evaluated at $R^{-1}$. Split off $j=1$ and let $E$ be the sum in the exponent for $j\ge2$. Then
$$
              A_\gamma(z)= e^{-Pz}
                   \sum_{l\ge0}\frac{(Pz)^l}{l!}[s_\gamma]H^l e^E .           \tag{9}
$$
We use the [cycle estimates](../third-row/Cycles.md#2-the-estimate-with-an-analytic-array) with scale $N$, $u=1+CM$. Here $t\le u N$, $u$ is at most polylogarithmic in $N$, and $a/Y=o(N)$. Fix a small constant $c_1>0$.

For $l\ge c_1N$ divide all alphabet letters by $l$. The first power sum now has coefficient one. The remaining terms of $l\log H$ give single cycles with array coefficients at most $c_1^{1-j}$ in absolute value in degree $j\ge2$. In $E$ the multiplier of $h_i[p_j]$ in the array, before expanding this complete function, is
$$
                          \frac{P}{jN}z^j(N/l)^{ij},\qquad i\ge1 .
$$
By [the complete series bound (11)](../third-row/Cycles.md#3-consequences-for-complete-series) the cost $W$ of $E$ is $O((P/N)z^2 e^{\epsilon u})=o(1)$ for any sufficiently small fixed $\epsilon>0$, choosing the cycle parameter sufficiently small. The single-cycle cost can be made as small as desired by the same choice. These conclusions are uniform in $l$. By Lemma 3 there the normalized coefficient is nonzero and real along the real segment from the zero array. Its log has absolute value at most $2t W$ for the combined array. Letting the fixed upper bound on $W$ tend to zero gives
$$
                   [s_\gamma]H^l e^E=F_\gamma l^t\exp(o(t))>0
                                  \qquad(l\ge c_1N).                          \tag{10}
$$

For $l<c_1N$ divide instead by $c_1N$. Take the first power sum temporarily with coefficient one and mark the homogeneous degrees of all other log terms by a variable $y$. On $|y|=2$ the same proof works, with fixed enlarged exponential constants and the single-cycle coefficients bounded using $l\le c_1N$. It gives an absolute bound $F_\gamma\exp(o(t))$ at this scale. For marked degree $i$ restore the first power sum by multiplying by $(l/(c_1N))^{t-i}$, with the zeroth power equal to one. Summing Cauchy's bounds costs at most two. Undoing the scaling gives the absolute bound $2F_\gamma(c_1N)^t\exp(o(t))$.

At $l=\lceil N\rceil$ the Poisson weight in (9) is at least $\exp(-4a)$ eventually by $Pz\sim a/R^3$ and $\log(N/(Pz))=3M-\log M+o(1)$. All the terms with $l<c_1N$ together are negligible against this one by $t\ge a/3$ if $c_1=e^{-24}$, using that the weights sum to one. Thus
$$
                     A_\gamma(z)\ge f^\gamma\exp(-t\log M-O_C(a)),
$$
by $t!\le(Ca)^t$.

We can keep only $k\le\lfloor a/4\rfloor$ in the nonnegative count. To see this, fix the size and level multiplicities and embed every symmetric power in the corresponding tensor power. The resulting multiplicity is at most $f^\gamma$ by Pieri or by the inclusion in the full tensor power. There are at most $2^t$ choices of the size list written in level order and at most $2^{P+t}$ choices of the numbers at the levels. Hence the discarded part is at most $f^\gamma\exp(O_C(a)-aM/4)$, negligible. After truncating, replace $z$ by one for a lower bound on the unweighted count. No contributing factor has size above $\gamma_1$, by the row inclusion and Pieri.

**Putting back the initial rows.** If $r>0$ use $\gamma=\beta$. Include one marked $V_2$ from the first row and split each remaining initial row length into parts of size $J$ and one remainder less than $J$, dropping zeros. Each split is permitted by the inclusion of a symmetric power into the tensor product of the smaller powers. The product of the original initial rows with $\mathbf S_\beta X$ contains $\mathbf S_\nu X$ by Pieri, adding those rows as successive top rows from the bottom up. If $r=0$, remove a horizontal strip of two from $\beta=\nu$ and call the result $\gamma$. Such a strip exists since $D\ge a/2$ and $h=o(a)$. For any such two successive corner deletions one has $f^\beta\le D(D-1) f^\gamma$ by induction of symmetric group representations along that path. Use just the marked $V_2$ to restore this strip.

Assign all extra unmarked factors to distinct levels immediately above $P$, and the count above to levels $1$ through $P$. The number of extra factors is $O_C(r+1)=o(a)$, and all sizes are at most $J$. The total number fits (4), and the total scalar degree is $O_C(a(P+r+1))=o(B)$. Fill the remaining $X_0$ with any one partition, since $X_0\ge2$. The original size and level data are recovered by restricting to levels through $P$, and the representation inclusion holds separately for each such choice. This proves (8). $\square$

## 5. Two bounds on parts of a highest weight space

For an input to Lemma 3 decompose $X=U\oplus W$ with the first $r$ coordinates in $U$. A monomial in $V_i$ has a prefix monomial $x^\alpha$ in $U$ and remaining degree $e=i-|\alpha|$ in $W$. Call the generator pure if $e=0$. Put $I=\lceil16 C\rceil$. In the retained pairs only, remove all pure generators with $i\le I$ and let $n'$ be the number of retained generators left, including those of size $i>I$.

Separate the monomial subspaces according to
$$
                 n'\le (1-3\delta)a\qquad\text{or}\qquad n'>(1-3\delta)a.       \tag{11}
$$
Each projection commutes with the action of $\operatorname{GL}(W)$ and with the diagonal torus of $\operatorname{GL}(U)$. Let $\mathcal V$ be the full highest weight space of weight $\nu$. Its dimension is at most the sum of the dimensions of its two projected images. We bound the images separately.

### 5.1. Few generators left

Use the [polarization in Slt (17)](../slot-complex/Slots.md#10-setting-aside-a-fixed-number-of-rows) with only the pure types. Namely replace a generator of size $i\le I$ at level $v$ by itself plus
$$
                   \sum_{|\alpha|=i}z_{iv\alpha}\Delta_\alpha
$$
applied to the generator, using the multidegree $\alpha$ of the symmetric coproduct into $r$ shared copies of the symmetric algebra. The coefficient maps for the profiles $(m_{iv\alpha})$ of the $z$ variables are equivariant for the full general linear group before evaluation. They replace $m_{iv\alpha}$ generators of the pair by their contributions to $r$ shared symmetric powers, of final sizes $\sum_{iv\alpha}\alpha_j m_{iv\alpha}$ for $1\le j\le r$.

Evaluate the $j$th shared copy at the $j$th coordinate covector and project the old generators of size at most $I$ onto the span of the nonpure monomials. This makes every pure monomial of size at most $I$ a nonzero scalar times its own $z_{iv\alpha}$. It preserves the others. The monomial images are distinct up to nonzero factors. Keeping only the profiles with $n-\sum m_{iv\alpha}\le(1-3\delta)a$ therefore detects exactly the first projection. Its rank on $\mathcal V$ is bounded by the sum of the $\nu$ multiplicities before evaluation in the indicated targets. This argument does not require the projection itself to preserve full highest weights.

If $n\le(1-2\delta)a$ we may instead keep the entire original input, since (5) gives $Q\ge\delta a/2$ eventually. Otherwise each polarized target removes at least $\delta a$ generators. In both cases we have at most $(1-2\delta)a$ retained factors left, and the combined size of the singleton and further rows, including the shared powers, is at least $\delta a/2$.

### 5.2. Many generators left

For the second projection count vectors of prefix weight $(\nu_1,\ldots,\nu_r)$ that are highest of weight $\beta$ for $\operatorname{GL}(W)$. Full highest vectors satisfy these conditions before projection. For each retained pair decompose
$$
          V_i=\bigoplus_{|\alpha|\le i} x^\alpha\operatorname{Sym}^{i-|\alpha|}W .
$$
The symmetric algebra on the direct sum is the tensor product of the symmetric algebras. In particular $m$ identical prefix choices in that pair give a single factor of character $h_m[h_e]$ in the remaining alphabet. A singleton row or further row gives just one symmetric power after choosing its prefix.

There are at most $p/(I+1)\le a/16$ generators of size above $I$. The second projection therefore has more than $3a/4$ generators in retained pairs with $2\le i\le I$ and $e\ge1$. In particular $D\ge a/2$, so Lemma 4 applies. There are $O_C(Y^I)$ choices of $(i,\alpha)$ for these generators. The number of distinct levels present is $O(\sqrt B)$ by the scalar budget, counting zero separately. Consequently all groups $(i,v,\alpha)$ among them with $m<Y$ together have
$$
                         O_C(Y^{I+1}\sqrt B)=o(a)
$$
generators. Keep the symmetry in the groups with $m\ge Y$, totaling at least $2a/3$ generators eventually, and bound all other factors by ordered tensor products of rows.

**Lemma 5.** For each fixed input and assignment of prefix monomials in this second projection the multiplicity of $\beta$ is at most
$$
                          f^\beta\exp\{-\tfrac23 a\log Y+O_C(a)\}.              \tag{12}
$$

**Proof.** The power-sum expansion of each row is a probability distribution on cycle types since $h_e=\sum_{\rho\vdash e}p_\rho/z_\rho$, where $z_\rho$ is the centralizer order. The same is true of $h_m[h_e]$. For this factor first choose a uniform permutation on $m$ letters. For each of its cycles of length $j$, choose independently the type of a uniform permutation on $e$ letters and multiply its cycle lengths by $j$. If the outer permutation has $k$ cycles, the resulting contribution to total size minus number of cycles is at least $e(m-k)\ge m-k$.

By [the character bound, Lemma 1](../third-row/Cycles.md#1-two-estimates-for-symmetric-group-characters), for any resulting type $\rho$ on $D$ letters,
$$
        |\chi^\beta(\rho)|\le f^\beta C_1^D (2/Y)^{D-\ell(\rho)}
$$
by (7) and $D\ge a/2$. The expected cost for each kept group is at most
$$
     \frac1{m!}\sum_{\pi\in S_m}(2/Y)^{m-\#\mathrm{cycles}(\pi)}
       =\frac{\prod_{j=0}^{m-1}(1+2j/Y)}{m!}
       \le\left(\frac{3\mathrm e}{Y}\right)^m .
$$
The product identity follows by inserting the last letter or making it a singleton. The inequality uses $m\ge Y$. The groups are independent, and taking the Schur coefficient averages the character. This proves (12). $\square$

**Counting all assignments.** For each input order its factors in any fixed way, repeating the copies within a symmetric power. We may overcount the choices of prefix profiles by using ordered copies. Specify the prefix size in each factor in at most $2^p$ ways, using $i+1\le2^i$. Fill the resulting places with the prescribed total prefix weight. The multinomial count is at most
$$
                  \prod_{i\le r}(Ca/\nu_i)^{\nu_i}\le\exp(\tfrac18a\log Y)
$$
by (6) and the multinomial theorem. This is also valid for the empty prefix.

The remaining count of inputs and numerical weights is $\exp(O_C(a))$. Here are details to avoid charging each scalar level individually. For retained pairs the number with degree at most $Ca$ and total scalar cost at most $B+C_0a$ is bounded above by
$$
       \exp(Ca+(B+C_0a)/a)
                 \prod_{i\ge2,\ v\ge0}(1-e^{-i-v/a})^{-1} .
$$
The log of the product is $O(a)$ by summing geometric series. For singletons include $i=1$ in the same product. The partition weight and its possible indices cost $\exp(O(\sqrt B+\log a))$ by the ordinary partition bound. The remaining costs are allowed in Lemma 3.

Thus the total from this projection is at most
$$
            f^\beta\exp\{-(2/3-1/8)a\log Y+O_C(a)\}.
$$
If $D<a/2$ the projection is empty. Otherwise divide by (8), using $D\log M\le Ca\log M\le\tfrac18 a\log Y$. The result is at most $\exp(-a\log Y/3)\mathcal B$ eventually, more than the saving required in Lemma 3.

## 6. Counting the polarization profiles

We finish the estimate of Section 5.1. Write $T_0$ for the scalar cost of the original singleton factors plus that of the removed pure generators. In the unchanged case include only the singletons. With $S_0$ the remaining retained scalar cost we have
$$
                        X_0+T_0+S_0\le B+C_0a .
$$
Count the singleton type as well as all removed types $(i,\alpha)$, and denote their total number by $k$. We have $1\le k=O_C(1+Y^I)=R^{o(1)}$. At fixed $T_0$ the profiles are recorded by $k$ partitions of total size $T_0$ together with $k$ counts at zero. They recover the original retained and singleton data given the surviving pairs. The log cost including other labels is bounded by
$$
                    O(k\log a+\sqrt{k T_0})+o(R_*)=O(\sqrt{k T_0})+o(R_*) .   \tag{13}
$$
Indeed the list of partition sizes costs $O(k\log a)$ in the log, and one applies the partition bound and Cauchy–Schwarz to the individual sizes. Here $k$ is at most polylogarithmic in $a$, by (2). There are at most $r$ shared rows in addition to the original further rows and at most $1+\sqrt{2T_0}$ nonempty singleton levels.

Choose constants $C_2$ sufficiently large after $C_1$, and set
$$
       N_1=\lceil C_1\max(R_*,\sqrt{kT_0})\rceil,\qquad
       U_1=\lceil C_2N_1^2/a\rceil,\qquad P_1=N_1U_1 .
$$
Take $C_1$ large enough that all individual rows above number at most $N_1/20$. The change from the bounded number of types in Slt is absorbed by taking $\sqrt{k T_0}$ in this definition. In fact
$$
 \begin{gathered}
     N_1=O(\sqrt{k B})=o(a),\qquad
     P_1/a\to\infty,\qquad P_1/B=O(k^{3/2}/\sqrt R)=o(1),\\
       \sqrt{kT_0}\ge R_*\quad\Longrightarrow\quad
          P_1/T_0=O(kN_1/a)=o(1).
 \end{gathered}                                                                \tag{14}
$$
For the second estimate, $P_1/a\gtrsim R_*^3/a^2=a/(R^{3/2}(\log L)^{9/4})\to\infty$ by $R\le(\log a)^4$. This is needed when the scalar budget loses the extra $a$ in (4). In particular if $T_0<3P_1$ then $N_1=\lceil C_1R_*\rceil$ eventually.

## 7. Redistributing the individual rows

We verify the remaining details of the [redistribution in G](../generator-count/Count.md#3-a-counting-lemma) for these parameters. We need $P_1$ of scalar room for new pairs.

* If $T_0\ge3P_1$, leave all retained pairs unchanged.
* If $T_0<3P_1$ and $X_0\ge B/4$, allow the partition size to decrease by up to $2P_1$.
* Otherwise if $S_0\le B/2$, there is room already. For $S_0>B/2$ remove up to $m_0=\lceil24aP_1/B\rceil$ retained factors of largest scalar level, with a fixed rule for ties. They release at least $3P_1$, since there are fewer than $a$ retained factors, including multiplicities, and $B/2>3P_1$. If fewer than $m_0$ are present take them all. The removed factors become individual rows by the tensor inclusion for a symmetric power.

In the removal case $N_1=\lceil C_1R_*\rceil$, so $m_0=O(\sqrt B/(\log L)^{9/4})=o(R_*)$. The log cost of reconstructing this extra multiset is $o(R_*)$. Indeed for $1\le m_1\le m_0$ removed factors the log count at sizes at most $Ca$ and scalar sum at most $2B$ is
$$
              O_C\left(m_1(1+\log(aB/m_1^3))\right)=o(R_*).
$$
This follows as in G by weighting each pair $(i,v)$ by $(m_1^3/(aB))e^{-m_1 i/a-m_1 v/B}$, summing the multiset product and using the upper bound on $m_0$. The right side before the last estimate increases up to that bound and there the logarithm is $O(\log L)$.

There are now at most $N_1/10$ individual rows, with total size $Q'\in[\delta a/2,Ca]$. Replace them by one mark $V_2$ and $N_1$ rows of sum $Q'-2$ and sizes in $[D_1/2,2D_1]$, where $D_1=(Q'-2)/N_1$. We have $D_1\to\infty$, $2D_1<J$. The old row sizes dominate the new list including the mark, since their nonempty prefix averages in decreasing order are at least $10Q'/N_1$. After padding, each unit transfer from a larger row to a smaller row that reduces the disparity preserves an inclusion of representations by Pieri. Thus all the required old multiplicities are present for each such new list in tensor product.

Choose levels $1$ through $U_1$ so all new pairs are distinct and avoid the retained pairs. There are at least
$$
                        \frac{(U_1D_1/32)^{N_1-1}}{N_1!}                     \tag{15}
$$
unordered choices of pairs, allowing the degrees to vary. As in G (8), choose the first $N_1-2$ sizes within $D_1/8$ of the mean on the side correcting the accumulated deviation, which thus stays within $D_1/8$. For the last two choose one such size and a common level, forcing the other size within $D_1/4$ of the mean. The number of forbidden pairs in the interval is at most $2Ca/D_1+N_1=O_C(N_1)$. Each forbids at most two choices in the last step, and equality of the final two pairs costs at most $U_1$ choices. Now $U_1D_1\ge c_\delta C_2 N_1$, giving (15). Distinct pairs realize the indicated tensor products.

The new count is at most $(1-2\delta)a+N_1+1\le J$. Set $X'_0$ by (4) with $m=1$. By (14) and the scalar margins, $X'_0\ge2$ and $X'_0\ge X_0$ except possibly when $X_0\ge B/4$, in which case $X'_0\ge X_0-2P_1$. In that case $P_1/\sqrt B=o(N_1)$ by $N_1^2/(a\sqrt B)=O(k/\sqrt R)=o(1)$. Thus the [partition ratio in G (9)](../generator-count/Count.md#3-a-counting-lemma) costs $\exp(o(N_1))$.

At fixed $N_1,T_0,Q'$ recover the new pairs from a subset of $O_C(N_1)$ pairs in this interval. This costs $\exp(O_C(N_1))$ choices with constant independent of $C_2$. Use (13) and the extra multiset bound to recover the remaining data. All linear costs in the log are independent of $C_2$. The logarithm of (15) is at least $N_1\log(c'_\delta C_2)-O_C(\log a)$. Taking $C_2$ sufficiently large gives a saving $\exp(-N_1)$ after all preimage costs. The other grouping indices have polynomially many choices, and $N_1\ge R_*$. Together with Section 5.2 this proves Lemma 3. $\square$

## 8. Returning to ordinary multiplicities

Apply the proof of [Slt Section 12](../slot-complex/Slots.md#12-proof-of-the-extension) with (2) and Lemma 3 in place of the bound in Slt Lemma 9. We spell out where this replacement is made. The number $r$ of initial rows used in Sections 3 to 7 occurs only inside the new counting estimate. In the following list $j$ denotes the order of a correction in the earlier proof.

1. For the [omitted cochains](../slot-complex/Slots.md#6-bounding-the-omitted-euler-characteristics), a positive size above $J$ goes into the further list and gives $Q>J$. Otherwise $n+Q$ is the tag, above $J$. The bounded cohomological degree and the bound $O(B/a+1)=o(R_*)$ on the number of upper factors use the scalar scale in (2), $B>p$ eventually, and the fixed cutoff margin. The allowed log cost for the upper multisets is $O_C((B/a)\log L)=o(R_*)$.
2. In the [change of tag](../slot-complex/Slots.md#7-returning-to-occupied-factors) the nonlinear positive factors are retained, the other contributions go into $Q$ and the **old** tag equals $n+Q>J$. The new tag gives the scalar budget after translation, at most $B+p+J-j(a-J)$. The number of shifted or negative factors is $O_C(B/a+1)$. Recording them uses the same multiset estimate and the row bound of Slt.
3. When the individual rows in the shifted terms have total size greater than $j(a-J)/2$ with $j\ge1$, we have $Q>\delta a/2$. The order is then bounded in terms of $C$. This uses the second alternative of (5).

These are all the uses of the counting estimate. For the other terms Slt Section 12 uses $p\le Ca$, the fixed positive margin $a-J\ge\delta a$ and the scalar scale. In particular the exponent after assigning the strips and individual rows has delay at least $j(a-J)/3$, with the corner loss $O(j\sqrt B)=o(ja)$. The [inversion of Slt Section 8](../slot-complex/Slots.md#8-the-relative-formula) still has at most $J$ hooks and moments in the respective products. It gives
$$
                 T-S=(1+o(1))\mathcal M,\qquad
                 \mathcal M\ge e^{-o(R_*)}\mathcal B\ge0,
$$
with the zero case as there. Under (3) the chosen $\beta$ has $D\ge a/2$, so (8) gives strictness. This proves Proposition 2 and hence Theorem 1. $\square$

## 9. An example and the restriction on height

Fix $b=a+1$, $B=\lfloor a^2/(\log a)^2\rfloor$ and take
$$
            w=\lfloor\sqrt a\rfloor,\qquad k=\lceil3a/w\rceil,\qquad
                 \nu=(a,w^k)
$$
with the first part adjusted to the total. Then $p\sim4a$, and deleting any fixed positive number of rows of $\nu$ leaves $(3+o(1))a$ boxes. Also $\nu_1=a$, and (2) and (3) hold eventually with $C=5$. Thus Proposition 2 gives eventual strictness. The same argument works if $w=\lfloor a^{\eta}\rfloor$ for any fixed $0<\eta<1$. In particular the height can approach any fixed power below one. These examples fail the hypotheses of the two earlier comparisons in Section 1.

The proof uses the height bound twice. It makes the largest column of $\beta$ small compared with $a/\log R$ in Lemma 4 and small enough for the loss per repeated generator in Lemma 5. The initial rows alone do not ensure either column bound. For instance, at the same $B$ and $b$, a tail consisting of one row of length $a$ followed by $\lfloor3a/4\rfloor$ rows of length three does not meet (1). The unrestricted conjecture remains open in this work.
