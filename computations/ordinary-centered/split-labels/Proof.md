# An all-height bound for ordinary Foulkes by splitting labels

Work in characteristic zero. For integers $b\ge a\ge4$ write
$$
 \begin{gathered}
       \lambda_b=(ab-B-p,B,\nu),\qquad p=|\nu|,\qquad q=\nu_1,\\
       S_b=[s_{\lambda_b}]h_a[h_b],\qquad
       T_b=[s_{\lambda_b}]h_b[h_a].
 \end{gathered}
$$
Missing parts are zero. Use zero for multiplicities at an illegal label, and keep $a,B,\nu$ fixed as $b$ varies. Put
$$
         N=a-1,\quad K=B-a-1,\quad E=N-q,\qquad
         \sigma=\pi/\sqrt6,\quad h=\sqrt K/\sigma,\quad L=\log h ,
$$
with natural logarithms. Our limits are as $K\to\infty$.

**Proposed theorem.** For every fixed $\epsilon>0$, for all sufficiently large $K$, uniformly in the height and gap,
$$
              \boxed{\qquad E\ge(1+\epsilon)h\log h
                              \quad\Longrightarrow\quad S_b\le T_b.\qquad}       \tag{1}
$$
In particular any coefficient above $\sqrt6/(2\pi)$ on $\sqrt K\log K$ is sufficient, or equivalently any fixed coefficient below $\pi^2/6$ on $E^2/(\log E)^2$ as an upper bound for $K$ when $E,K\to\infty$.

This removes the extra size hypothesis of the previous [large-area comparison](../sharp-increment/Dense.md). The proof uses the [decomposition by label multiplicities](../sharp-increment/Singleton.md#4-labels-of-each-transverse-degree). A profile with slow scalar growth must have very few long rows. We split labels in such a profile to obtain much larger contributions at the same transverse partition. When the transverse size is smaller, a comparison of the exact cap losses takes the place of splitting.

The result gives no explicit onset. We do not assert an optimal constant for the ordinary conjecture, which remains open here.

## 1. The adjacent statement

Let $V_m$ be the sum-zero representation of the permutation group $\mathfrak S_m$. Write
$$
       I_N(K,\nu)=\dim\left(\operatorname{Sym}^K V_N^*
                              \otimes S_\nu V_N^*\right)^{\mathfrak S_N}.
$$
We first prove that if
$$
   E\ge(1+\epsilon)hL,\qquad K-E\ge2,\qquad
       q\ge2,\qquad \ell(\nu)\le N-1,\qquad p/h\to\infty ,           \tag{2}
$$
then eventually
$$
                       T_{a+1}-S_a\ge I_N(K,\nu).                   \tag{3}
$$
Here $p/h\to\infty$ is essential to this proof of (3). For instance the [two-box obstruction](../sharp-increment/Proof.md#3-proof-of-the-sharp-threshold) prevents extending (3) to all bounded $p$ in the range of (1). We prove the ordinary conclusion for those partitions in Section 5. For growing $p/h$, [two full columns](Tall.md) show that the leading constant one is sharp for (3), and give a limit law for the ratio of the two sides.

We may decrease $\epsilon$ so that $0<\epsilon<1/4$. We use [the large-partition argument](../sharp-increment/Large.md), called Large below. Keep
$$
        r=\lceil2K/E\rceil+2,\qquad C=E-r,\qquad F=E-2r+2 .
$$
The numerical checks in Large, Section 1, hold unchanged since $E^2/K\to\infty$. In particular $a^2-2B-p>0$ eventually.

Use $P_j(m)$ for the $j$th symmetric power of the permutation module, $R_j(m)$ for the corresponding centered power, $J_d(j,m)$ for the ideal of $d$th powers of the centered coordinates in degree $j$, and $\langle X,Y\rangle_m=\dim(X\otimes Y)^{\mathfrak S_m}$. Filter $W_m=S_\nu V_m^*$ by the number of coordinate labels used, with quotients $A_e(m)$. Define
$$
 \begin{aligned}
    D_e(m)&=\langle P_{K-1}(m),A_e(m)\rangle_m,\qquad
    D_{\rm all}=\sum_{e\ge1}D_e(N),\\
    C_e&=\bigoplus_{v=0}^K
                  \begin{cases}
                  R_{K-v}(N+1),&v+e<r,\\
                  J_{v+e+1}(K-v,N+1),&v+e\ge r ,
                  \end{cases}\\
    Z_e&=\langle C_e,A_e(N+1)\rangle_{N+1}\quad(1\le e\le C).
 \end{aligned}
$$
Take $Z_e=0$ above $C$ and write $B_e=\langle\mathcal B,A_e(N)\rangle_N$ with the two scalar costs $\mathcal B$ of [Large, Section 1](../sharp-increment/Large.md#1-estimating-the-two-losses). We have two sufficient criteria for (3).

* In general it suffices that $\sum_e (Z_e+B_e)\le D_{\rm all}$ by Large, equation (2).
* If $p\le C$, it suffices that $\sum_e Z_e\le D_{\rm all}$ by [the exact marked-loss comparison](Exact.md). The new point in that comparison is to take the whole preimage of each leading dual class under the marked-site quotient. Multiplication by the constant bracket then compares the discarded dimensions at the two ranks.

## 2. The cost of changing rank

We first show that for a fixed $c_0>0$ and a sufficiently large fixed $M$,
$$
 \begin{aligned}
    \sum_{e<Mh} Z_e &\le \exp(-h)D_{\rm all},\\
    Z_e &\le (1-c_0/h)D_e(N) && (Mh\le e\le0.71hL),\\
    Z_e+B_e&\le o(1)D_e(N) && (e>0.71hL),\\
    B_e &\le o(1)D_e(N) &&\text{at every support}.
 \end{aligned}                                                       \tag{4}
$$
The first inequality follows from [the balanced weight comparison](../sharp-increment/Weights.md), using $p/h\to\infty$ and $C_e\subseteq P_K(N+1)$. The last two follow from [the estimates for large supports](../sharp-increment/Dense.md#1-the-charges-at-large-supports), whose Section 1 uses only $E\ge(1+\epsilon)hL$. In particular, for $\beta_1<1$ with $\beta_1(1+\epsilon/2)>1$, the scalar cost in the last line is $O(hL\exp(-\beta_1(1+\epsilon)L))$ times the supply. At $0.71hL<e\le(1+\epsilon/2)hL$ one may use rate $1.41$ in estimating $Z_e$, since $1.41\cdot0.71>1$. Above that range the rate $\beta_1$ suffices.

For the second line of (4) we will use an estimate on each profile separately. A profile $\rho$ at support $e$ consists of partitions $\rho_j$ of sizes $n_j$, with $\sum n_j=e$ and $\sum jn_j=p$. By the [degree decomposition](../sharp-increment/Singleton.md#4-labels-of-each-transverse-degree), for $e\le C$ the two ranks contain the corresponding induced modules with the same multiplicity
$$
                a(\rho)=[s_\nu]\prod_{j\ge1}s_{\rho_j}[h_j].
$$
We consider only positive multiplicities. The scalar series for one copy is
$$
             D_{\rho,m}=S_{(m-e,\rho_1)}\prod_{j\ge2}S_{\rho_j},
            \quad S_\alpha(z)=s_\alpha(1,z,z^2,\ldots).
$$
Write $D_\rho=D_{\rho,N}[K-1]$ using $[k]$ for coefficient extraction in degree $k$. Denote the costs on a single copy at ranks $N+1,N$ by $Z_\rho,B_\rho$, so $Z_e=\sum a(\rho)Z_\rho$ and similarly for $B_e,D_e(N)$.

The [gain at the actual support](FastGain.md) at $\beta=1$ gives
$$
                Z_\rho\le(1-c\min(1,h^{-1}\exp(e/h)))
                                                 D_{\rho,N+1}[K-1].
$$
Indeed, in the support range on the second line of (4), $e>r$ so the power ideals have no omissions. The [change of rank](../sharp-increment/Growth.md#4-comparing-the-two-ranks) from $D_\rho$ costs a relative error at most $O(\exp(-\beta_1(E-e)/h))$, which is $o(h^{-1}\exp(e/h))$ because $\beta_1(1+\epsilon)>1$. This proves the second line of (4), also for each profile. In particular if $D_\rho=0$ both costs vanish.

The bounds (4) already give (3) when $p\le C$, using the second criterion in Section 1. Indeed the saving away from the smallest supports, together with their own supply, covers the first line of (4). Also if $p\ge10^5hL^3$, use the previous [joint orbit estimate](../sharp-increment/Dense.md). We may therefore suppose
$$
                        C<p<10^5hL^3 .                              \tag{5}
$$

## 3. Selecting a possible failure

Continue to use the hypotheses (2) and (5). Suppose the first criterion in Section 1 fails along an infinite sequence. For profiles in $Mh\le e\le0.71hL$ call a profile exceptional if $D_\rho>0$ and
$$
                            2B_\rho>D_\rho-Z_\rho .                \tag{6}
$$
Every other such profile saves at least $c_0D_\rho/(2h)$ after both costs. By (4) and its proof each exceptional profile costs at most $2D_\rho$, including both terms. The full supply $D_{\rm all}$ is positive in a failure, by (4). The total supply on exceptional profiles, counting multiplicity, must be at least $c_1 D_{\rm all}/h$ for a fixed $c_1>0$ and large $K$. Indeed all other supports or profiles together save at least a fixed positive multiple of their supply divided by $h$, apart from the single error $\exp(-h)D_{\rm all}$.

Put $t=\lfloor h/L\rfloor$. There are only $\exp(o(t))$ profiles by [the counting estimate](Splitting.md#4-number-of-choices-and-conclusion), which uses (5). Hence we can select an exceptional profile at each member of the sequence with
$$
                     a(\rho) D_\rho\ge\exp(-o(t))D_{\rm all}.        \tag{7}
$$
Necessarily $e/h\to\infty$. Otherwise restrict to a subsequence with $e\le M'h$ for a fixed $M'$. The [balanced weight comparison](../sharp-increment/Weights.md) at this fixed cutoff bounds $D_e(N)$ by $\exp(-h)D_{\rm all}$. To use its stated left side, note $D_e(N)\le D_e(N+1)$ by inserting a zero at the beginning of the first row in the scalar tableau count of the factor $S_{(N-e,\rho_1)}$ and using the common profile multiplicities. Increasing the scalar degree from $K-1$ to $K$ can only help by multiplication with the invariant linear form. This contradicts (7).

## 4. Growth or splitting

Pass to a subsequence with $e/(hL)\to u\in[0,0.71]$. We have $p\ge(1-o(1))hL$ since $p>C=E-O(h/L)$. Apply [the logarithmic derivative test](Budget.md) at
$$
                     \beta=\frac{2}{1+u+\epsilon/2}\in(1,2).
$$
It gives two alternatives after taking a further subsequence.

**Fast growth.** Suppose (4) of [Budget](Budget.md#1-testing-the-logarithmic-derivative) holds. The [marked estimate](../sharp-increment/Growth.md#3-one-marked-label) holds on the induced module at this rate by summing the slide estimate before using growth. As in Large, equation (4), it gives
$$
                  B_\rho\le O(hL\exp(-\beta(1+\epsilon)L)) D_\rho .
$$
The [gain estimate](FastGain.md#4-application-to-both-scalar-charges), using the same growth rate at both ranks, gives
$$
         D_\rho-Z_\rho\ \ge\
             c\min(1,h^{-1}\exp(\beta e/h))D_\rho .
$$
The first bound is little-oh of the second, because $\beta(1+\epsilon)>1$ and $\beta(1+\epsilon+u)>2$. This contradicts (6).

**Low growth.** Otherwise there are one or two long rows among the profile shapes and $O(h)$ other boxes, with the mean bound in [Budget, Section 2](Budget.md#2-the-remaining-case). The [splitting argument](Splitting.md) then gives $a(\rho)D_\rho\le\exp(-0.3t)D_{\rm all}$, contradicting (7). The use of the same support in a comparison is unnecessary here. Indeed in the split profiles the number of labels increases while the partition $\nu$ stays fixed.

This excludes an infinite sequence of failures and proves (3).

## 5. From adjacent estimates to ordinary multiplicities

Take $b>a$, since equality holds on the diagonal. The source vanishes if $\ell(\nu)>a-2$, and $q\le1$ is covered by the [binary and column comparisons](../polarized-quotient/Comparison.md#5-endpoints). We may thus assume $q\ge2$ and $\ell(\nu)\le N-1$. If $p\le a/64$, apply the [linear-area comparison, Theorem 2](../linear-area/Area.md#1-results). Indeed $a\ge E\ge(1+\epsilon)hL$ implies $B=o(a^2)$ and $a\to\infty$. Otherwise $p/h\to\infty$. The first-row gap on the diagonal is nonnegative since
$$
       a^2-2B-p\ge a(E-1)+2q-2K-2>0
$$
eventually.

Apply the [positive-site propagation argument](../sharp-increment/Proof.md#2-proof-of-the-ordinary-comparison). At each step $i=a+1+j\le B$ the shifted parameters are $B'=B-j$ and $K'=B-i$. If $K'-E\le1$ the [first-difference comparison](../last-power/Proof.md) applies. Otherwise $K'\ge E+2\to\infty$, $h'=\sqrt{K'}/\sigma\le h$, and (2) holds with $K',h'$ at the same $E,p,q$. A sequence of failing shifted steps would contradict (3) at these parameters. Multiplication by the $j$th power of the first linear bracket therefore gives
$$
                   T_i-T_{i-1}\ge I_N(K',\nu)\ge S_i-S_{i-1}
$$
in this latter range, by [propagation](../growing-row-sum/Proof.md#4-propagating-the-difference) and the [marked-site theorem](../marked-restriction/Proof.md#1-the-restriction-theorem). Beyond $i=B$ the source is constant and the target is nondecreasing. Summing from the diagonal proves (1). $\square$
