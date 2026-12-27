# Every fixed positive height fraction at every gap

Research draft, 27 December 2026. Characteristic zero, extending scalars to the complex numbers. Byline left blank. Independent review and formal verification are pending.

## 1. The comparison

Let $b\ge a\ge2$, $\lambda\vdash ab$, and write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 h=\ell(\lambda),\qquad \mu=(\lambda_2,\lambda_3,\ldots),\qquad
 d=|\mu|,\qquad m=\mu_1 .
$$
Pad with zeros when necessary.

**Theorem.** For each fixed $\rho>0$ there is a constant $\varepsilon(\rho)>0$ such that, uniformly in $b\ge a$,
$$
                   \boxed{\qquad h\ge\rho a,\quad d\le\varepsilon(\rho)a^2
                                 \quad\Longrightarrow\quad S\le T .\qquad}   \tag{1}
$$
For example one may take
$$
     N=\max\{4096,\lceil200/\rho\rceil\},\qquad
                   \varepsilon(\rho)=N^{-50}.                         \tag{2}
$$
All bounds are finite. The very small constant gives no practical cutoff for a finite search. Section 10 gives a family with positive source attaining the lower height in (3).

We prove a prefix version. Take any integer $N\ge4096$, put $\delta=1/N$, and set
$$
              c=\lfloor a/N^{10}\rfloor,\qquad
 P=\max\{t\ge0:t(c+1)\le\mu_1+\cdots+\mu_t\}.
$$
It suffices that
$$
                       h\ge200\delta a,\qquad N^{40}P\le a .                 \tag{3}
$$
Indeed $P\le d/(c+1)$. One consequence for a possible failure, using $N$ from (2) at $\rho=h/a$, is
$$
                   \frac ha <4096\left(\frac{d}{a^2}\right)^{1/50}.
$$
Here $h\le a$ on a failure and $N\le4096a/h$. In particular for any sequence of failures with $d=o(a^2)$ we must have $h=o(a)$. This is a necessary condition only. The unrestricted conjecture remains open in this work.

### 1.1. What has to be paid for

We build on [A fixed proportion of the heights at every gap](../gap-bands/Proof.md), called **A**. There are two losses when transferring an input to an output. First we have to lower a degree cap, which can obscure the old degrees. Second we have to increase the number of occupied sites to a prescribed value, which can obscure the old number of occupied sites. A large gain from counting insertions can offset both losses when the height is close to $a$.

Here the height can be any fixed fraction of $a$. We need nearly the full gain available for each loss.

* A new three-site operation permits every sufficiently large degree as an insertion. It lets one donor supply the inserted degree and a different donor supply the linear sites.
* When deleting levels to lower the cap, we use intervals of relative width about $\delta$. One interval of deletion costs is paired with one interval of low degrees. The total allowance needed for recoveries is just a little more than the sum of the local losses of height.
* The same intervals are used a second time to encode the old count of sites. The sum of their logarithmic widths gives an exponent strictly greater than one in the summation over that count. We keep enough precision to use the **same** interval for both purposes when needed.
* We include the unoccupied space above the highest old degree in the deletion rule. This removes a further factor equal to the gap in the reverse count.

## 2. Two increments and the available letters

We use [A, Section 2](../gap-bands/Proof.md#2-the-multiplicity-spaces) and the [increment formulas](../degree-shift/Comparison.md#31-keeping-the-large-degrees-separate). As there we can assume $b>a$ and $h\le a<m$. Then $P\ge1$ and $a\ge N^{40}$. All estimates below concern this range. At the new value of $c$ the same first failed prefix gives
$$
            d+m\le2m+(a-2)\left(c+1-\frac{m-c-1}{P}\right)\le ac.             \tag{4}
$$
Here the average of the last $a-2$ parts of $\mu$, with padding, is at most that of its next $P$ parts after $m$. For the final inequality use $(a-2)/P\ge8$ and $m>a$.

Fix $\mu$ and put $f(n,t)=[s_{(nt-d,\mu)}]h_n[h_t]$, using zero for an invalid label. Set
$$
        K_i=f(i,a)-f(i-1,a),\qquad C_i=f(a,i)-f(a,i-1).
$$
Both are nonnegative, $C_i=0$ for $i>m$ and $T-S=\sum_{a<i\le b}(K_i-C_i)$. We prove $C_i\le K_i/2$ for $a<i\le m$. In particular this implies $T-S\ge S-f(a,a)$.

On a space $V$ of letters of dimension at least $\ell(\mu)$ put $V_t=\operatorname{Sym}^t V$. For a multiset $\alpha$ with counts $n_v(\alpha)$, length $\ell(\alpha)$ and sum $|\alpha|$, write $W_\alpha=\bigotimes_v\operatorname{Sym}^{n_v(\alpha)}V_v$. Juxtaposition denotes tensor product. Let
$$
 Q_{q,c}=\operatorname{Sym}^q\left(\bigoplus_{v=1}^c V_v\right),\qquad
 L_{q,c}=H^0(Q_{q,c}),
$$
where $H^0$ is the joint kernel of simultaneous differentiation inside brackets $[f]$, by the product rule with $[1]=0$. The leading grade $L_{q,c}(\omega)\subseteq W_\omega$ uses lexicographic order on counts from $c$ down to one. In these terms $C_i$ is bounded above by the sum of type $\mu$ multiplicities in the inputs
$$
       V_i W_\alpha L_{q,c}(\omega),\qquad
       c<v\le i\ (v\in\alpha),\quad r=\ell(\alpha),\quad j=1+r+q\le a,         \tag{5}
$$
and $K_i$ equals the sum of those multiplicities in the outputs
$$
                    W_\beta L_{i-\ell(\beta),c}(\omega'),\qquad
                          c<v\le a\ (v\in\beta).                             \tag{6}
$$
The upper bound extracts degree $i$ in a specified site and filters the other sites by occupied support and high degree. Equality in (6) uses first-letter alternation and lifting at the residual type after removing $\beta$. Its hypothesis holds by (4). In particular all the spaces counted on the right of (6) are available simultaneously.

Fix $i$ and write
$$
             g=i-a,\quad z=i-j,\quad k=n_1(\omega),\quad n=j-k .
$$
On a nonzero contribution we have
$$
   r+1,\ \ell(\beta)\le P,\quad h\le j\le a,\quad h-2\le n\le a,\quad
                          |\alpha|<(P+1)(c+1).                              \tag{7}
$$
Indeed Pieri bounds the high degrees by the prefixes of $\mu$. Also $q\ge h-1-P\ge2$ by counting factors, so $L_{q,c}$ has length at most $q-1$, proving $h\le j$. Treating the $k$ linear brackets as one symmetric power gives $n\ge h-2$.

For disjoint bands of nonlinear degrees, split their factors of $W_\omega$ into types. At a given simultaneous component let each loss be the number of brackets in its band minus the length of the corresponding type. On a component contributing to $\mu$ these nonnegative losses have sum at most
$$
                                n-h+2 .                                     \tag{8}
$$
This follows by the same row count, keeping the linear brackets together. The appearance of $n$ on the right is important. The budget for the insertions encoding the support will be close to $n$, even if $k$ is large.

## 3. Separating peaks from linear brackets

**Lemma.** For $5\le v\le c$ there is an equivariant map
$$
                        V_v V_2\longrightarrow L_{3,c}
$$
with leading profile $(v,1,1)$ and leading map $f\otimes xy\mapsto[f][x][y]$ for $x,y\in V$. All other terms have maximum degree strictly below $v$.

**Proof.** In $Q_{3,v}/Q_{3,v-1}$ this bracket product is killed by all the derivatives. The possible types $\eta$ have size $D=v+2$ and second part at most two. By [the two cohomology bounds, equation (5)](../three-row-sum/Proof.md#21-lifting-through-a-quotient), the first cohomology of $Q_{3,v-1}$ vanishes on these types, for $v\ge6$, since
$$
       D+\eta_1\le 2v+4\le 3(v-1)+1,\qquad
       D+\eta_2\le v+4\le 2(v-1)+2 .
$$
The invariant therefore lifts, and we can choose a linear equivariant lift by complete reducibility. Include it at cap $c$.

When $v=5$ the same inequalities hold except at $(7)$. On that summand take the product of one linear bracket and the pair operation of [A, Section 3.1](../gap-bands/Proof.md#31-leading-terms) at peak five, applied on a pure power of the same letter and normalized to leading coefficient one. This gives the required leading vector and its equivariant polarization. $\square$

Call $v$ the peak. For each new peak apply this operation after polarizing its $v$ letters from a chosen donor and the two other letters from a single designated donor. The designated donor may also supply peaks. Any additional linear brackets use this donor as well. Multiply the lifted polynomials and an original low invariant. On leading grades the operation is, up to a nonzero scalar, just the product of the insertion operators
$$
              Z_v=\frac1v\sum_{|\alpha|=v}\frac{v!}{\alpha!}
                                  [X^\alpha]\partial_u^\alpha
$$
on the respective donor variables $u$, including $Z_1$ for the linear brackets. This follows by composing the polarizations. The leading profile order is compatible with addition.

Consequently we may operate first with **only** peak insertions on other donors in the ambient grades. On the designated donor, operated on last, insert its own peaks and all the linear brackets. The intermediate spaces need not be kernels. Each final image of an original leading grade lies in the actual leading grade of the kernel, because the full product just constructed lifts it, and lower terms in any factor have strictly smaller profile. This remains true on taking spans of the images.

### 3.1. The rank bound we will use

Here is the precise consequence of [A, Sections 3 and 4](../gap-bands/Proof.md#3-transferring-from-one-symmetric-power). At a step split a donor of known degree into two new distinct high degrees $x,y$ and the new brackets as above. Require $x,y>c$, absent from the ordinary high multiset at that step. The degree $x$ is retained by the donor in the leading insertion and $y$ is separated by polarization. Assume the number of old active brackets is at most $c$. The active degrees are the bands used at that step and, when inserting linear brackets, degree one. If there are $M_0$ choices of the two marks for every peak list and at most $P$ possibilities for $x$ in a reversal, count a gain $M_0/P$.

For each band of size $M$ impose on the input a projection to length at least its original count minus $p_0$. The projection can be vacuous. Suppose $s$ peaks are inserted from this band, with all its choices of multisets allowed. Use either a single step with any number of other bands finished at that step, or successive uses of the band alone, each with at least one peak. In the latter rule other steps leaving the band alone as a spectator may intervene. The additional gain in the logarithm of rank is at least
$$
                \frac{M-1}{3}\log\left(1+\frac{3s}{p_0+M+2}\right).           \tag{9}
$$
Count rank after projection in the input and use dimensions of spans on the output. When the final mark $x$ is retained as part of the output index, its step uses $M_0$ instead of $M_0/P$, and the factor $P$ is charged when forgetting that index.

We recall why these rules apply to the present insertions. On an active profile $\theta$ and one symmetric donor the Veronese coordinates of A are labeled by $\gamma\subseteq\theta$. Insertions by $Z$ act identically on those coordinates. Polarizing off $V_y$ is triangular by subprofile, with an injective diagonal because the retained degree is strictly larger than the initial active count. The diagonal also preserves leading length on the donor and active brackets together, by the alternation test in A, Section 3.2. If the old scalar factors of a band in $\theta-\gamma$ have counts $m_v$ and we add $t_v$ peaks there, the weight
$$
     \prod_v\binom{m_v+t_v}{t_v}\ \bigg/\ \binom{\sum_v(m_v+t_v)}{\sum_v t_v}
$$
sums to at most one at each fixed output coordinate in the reverse direction. The forward sum is $\prod_{j=1}^{M-1}(1+\sum_v t_v/(\sum_v m_v+j))$. For a multiple-band step the leading coordinates meeting the length thresholds have $\sum_v m_v\le p_0+1$ per band. For a single-band step one may use $p_0+2$ and retain the length threshold lowered by two. This counts both the retained donor and a possible group of linear brackets. It works unchanged when degree one is omitted from the active profile. After $u$ earlier peaks in the same band the loss bound is then at most $p_0+3u$, giving (9) by telescoping.

The only numerical feature of a peak list used for the marks is that $x$ and the list determine $y$ by total degree. This holds whether or not that donor supplies any linear brackets. Thus at a fixed output $x$ and the list give at most one preceding grade. One takes spans between steps. Projection on a band left as a spectator commutes with these operations. All numbers of insertions, including the linear count, must be fixed for this use of the rank bound. We verify this in Section 8.

## 4. Intervals of degrees

Set
$$
              u=\lfloor\delta a\rfloor,\quad T_0=4u,\quad
                \Lambda=N^{26},\quad K=N^{12},\quad F_0=N^5 .
$$
Here $K$ without a subscript is a number of subdivisions. Use the sequence starting at $F_0$ and replacing each $F$ by $F+R_F$, where $R_F=\lceil\delta F\rceil$. Stop before the first interval with $\Lambda(F+R_F)>c$. The sequence may be empty. In particular $R_F/F\in[\delta,2\delta]$. Every $k'$ between $F_0$ and $P$ lies in one of the integer intervals $[F,F+R_F)$ by (3).

Associate to this interval the degrees
$$
                    [\Lambda F,\Lambda(F+R_F)).
$$
Subdivide them into $K$ consecutive bands, each of exact size $M_F=\Lambda R_F/K$. Every one of these degrees lies between $6$ and $c$. For now fix a simultaneous Schur component as in (8), using **all** these bands. Let $p_F$ be the sum of losses in the $K$ bands of this interval and $n_F$ their total number of brackets. Within it choose the first band with
$$
   \text{count}\le n_F/(\delta K),\qquad
                       \text{loss}\le(1+2\delta)p_F/K .                      \tag{10}
$$
Such a band exists since the fractions excluded are at most $\delta$ and $1/(1+2\delta)$, with sum less than one. This includes the case of zero total loss. The selected bands have combined count at most $a/(\delta K)$.

Define
$$
                      A_F=p_F+20\Lambda F+\frac{20K a}{\Lambda F}.
$$
We will use
$$
                         \sum_F A_F\le n-198\delta a .                       \tag{11}
$$
Indeed $\sum F\le(N+1)c/\Lambda$ and $\sum 1/F\le(N+1)/N^5$ by geometric summation. Thus the two additional terms together cost at most $\delta a$ and (8) gives (11).

Write $Z=\min(z,a)$. For $Z\ge N^{50}$ we use one additional band choice, called the support choice. Consider intervals with $\Lambda F\ge Na/Z$. The sum of their $R_F/F$ is at least $W=\log Z-44\log N$. To see this, the first such left endpoint in degrees is at most $(1+2\delta)\max(\Lambda F_0,Na/Z)$, and the last right endpoint exceeds $c/(1+2\delta)$. The logarithm of the ratio is at least $\log Z-44\log N$, since $a\ge Z$, $c\ge a/(2N^{10})$ and $\Lambda F_0=N^{31}$. In particular this range is nonempty and $W\ge6\log N$. Use $R_F/F\ge\log(1+R_F/F)$ and telescope. The number of these intervals is at most $2N\log Z$ by the lower bound on their length in logarithmic coordinates.

Choose the first such interval with
$$
                       A_F\le
          \frac{(n-198\delta a)R_F}{F W}.                        \tag{12}
$$
Existence follows by (11) since $\sum R_F/(F W)\ge1$ on the eligible intervals. For this $F$ put
$$
                   s_F=\left\lfloor
                      \frac{n-8\delta a}{\Lambda(F+R_F)}
                               \right\rfloor .                              \tag{13}
$$
For every other $F$ put $s_F=0$. For $Z<N^{50}$ use zero throughout. The total $s=\sum s_F$ is at most $\delta Z$, and the chosen peaks have total excess $\sum(v-1)\le n-8\delta a$. The amount $n-8\delta a$ is positive by (3), (7).

## 5. Lowering the upper list

We give the main construction for $z\ge100$. The short case is in Section 9.

Use all the empty levels in $(T_0,i]$ for the multiset $\alpha$ of (5). Their total number is at least $a+g-T_0-P$. At a level let $k'$ count the entries strictly above it, including multiplicities. The gaps of empty levels have distinct counts $k'$, one for each boundary of the successive occupied groups, including the gap above the maximum with $k'=0$. This also makes sense when no entries are above $T_0$. Record a gap at the same boundary even if its width becomes zero. A deletion shortens the list of levels in order, without changing equality groups. It frees exactly $k'$ letters.

Group the gaps by the $[F,F+R_F)$ of Section 4. Use a separate group, denoted by $*$, for $1\le k'<F_0$. Treat $k'=0$ separately, with width $d_0$. The width of a group is the total number of empty levels in it.

### 5.1. Removing exactly g levels

Keep a remainder $r'$ initially equal to $g$. If $d_0\ge r'$, delete $r'$ levels there and stop, using a single fixed choice. Otherwise call an ordinary group available if its current width $b_F$ satisfies
$$
                       b_F\ge(1+80\delta)A_F .
$$
The small group is available if its width $b_*$ is at least $\delta a$. If an available group allows deletion of $\lceil\delta b_F\rceil$ levels, or $\lceil\delta b_*\rceil$ in the small group, without exceeding $r'$, make that deletion at the first such group in a fixed order, reduce the remainder and repeat from the test on $d_0$. Call this a full step.

If no such full step exists, use every available group as a possible final choice. Delete the remaining $r'$ levels there. Weight this partial step by $b_F/(\delta a)$, or the same expression with $b_*$. The weights sum to at least one. Indeed when $d_0<r'$ the total non-top width exceeds $a-T_0-P$. The unavailable widths sum to at most
$$
             (1+80\delta)(n-198\delta a)+\delta a
                            \le a-117\delta a
$$
by (11). A stop at the top, including with zero remainder, has weight one. A positive deletion is made at each full step, so the process terminates.

Denote by $D_F$ the ending width and by $u_F$ the number deleted in group $F$, with the analogous notation for $*$. For each group other than the top choose any subset of the $u_F$ removed levels from the starting $D_F+u_F$ levels, distributing its outgoing weight uniformly. The subset can be deleted in the prescribed quantities by any fixed order. The decisions on widths do not depend on the subset. The shifted list $\alpha'$ has maximum at most $a$. Write $\Delta=|\alpha|-|\alpha'|$. We have
$$
  u_*+\sum_F F u_F\le \Delta\le gP,\qquad
                \Delta<(P+1)(c+1).                                          \tag{14}
$$
For all groups used, the final operation leaves
$$
            D_F\ge(1+76\delta)A_F,\qquad D_*\ge\delta a/2                    \tag{15}
$$
respectively. These follow from $\lfloor(1-\delta)b_F\rfloor$ and the availability thresholds, allowing for one unit of rounding. A partial step removes at most the corresponding full amount.

### 5.2. The inverse record

Fix the output above $T_0$ after setting aside the designated mark specified in Section 7. This gives all final widths, including the top width through level $a$. For each non-top group record its number $t_F$ of full steps and at most one bit per step. These bits specify an inverse of $b\mapsto\lfloor(1-\delta)b\rfloor$, which has at most two preimages. Record also whether we finish at the top or in a particular partial group.

**The final size is determined.** For a tentative final size $v$, add $v$ to the corresponding ending width before reversing the recorded full steps. The initial total width must exceed the final total by exactly $g$. There is at most one possible $v$. Indeed the distinct fibers of the nondecreasing full-step map are strictly ordered, so the recovered width in this group is strictly increasing with $v$ wherever the prescribed inverses exist. At the top this assertion is immediate. Thus the counts $u_F,u_*$ and the change at the top are fixed by the record. The order of full steps among groups does not have to be encoded. The outgoing choices for an input were made only once for each such record and subset.

As in [A, equation (20)](../gap-bands/Proof.md#54-counting-the-reverse-choices), for $l'$ gaps in a used group, summing over inverse subsets with the forward denominator gives the factor
$$
     \frac{\binom{D_F+u_F+l'-1}{u_F}}{\binom{D_F+u_F}{u_F}}
                   \le (1+u_F/D_F)^{l'-1}.
$$
The number of gaps is at most $R_F$ in the ordinary group and at most $N^5$ in the small group. Write
$$
              \mathcal R=\sum_{F:\,u_F>0}R_F\log(1+u_F/D_F).
$$
The combined factor is at most
$$
               \exp(\mathcal R+2N^6\Delta/a)                                 \tag{16}
$$
by (14), (15). The top contributes no ambiguity. The partial weight is at most $2D_F/(\delta a)$ or $2D_*/(\delta a)$, since the width before this step is at most twice the ending width. Over all final choices, including the top, this costs at most $1+2N$. Finally
$$
     \mathcal R\ge \delta\sum_F R_F t_F,\qquad
                         t_*\le N^2\Delta/a .                                \tag{17}
$$
Each full step leaves at most $1-\delta$ of its starting width. A full step in the small group removes at least $\delta^2 a$ levels of cost at least one each.

## 6. Recovering both losses from the same bands

### 6.1. How many peaks to use

Call an ordinary group used when $u_F>0$. Let $F_*$ be the largest such $F$ with $u_F\ge D_F$, using zero if none exists. For each used group set
$$
 w_F=\begin{cases}
    \min\{u_F,D_F+N^{10}a F/F_*\},& F_*>0,\ F\le F_*,\\
    u_F,&\text{otherwise},
 \end{cases}\qquad
                 t_F'=\left\lfloor\frac{(1-10\delta)w_F}{\Lambda}\right\rfloor .
$$
Set $w_F=t_F'=0$ for unused ordinary groups. In addition to the support peaks of (13), insert $t_F'$ peaks from the band selected in (10). No peaks are prescribed for the small group or the top. Put $t=\sum_F t_F'$. The bounds
$$
 \sum_F w_F\le\min\{g,3N^{11}a\},\qquad
 t\le\min\{g/\Lambda,3a/N^{15}\},\qquad
 \sum_F\Lambda(F+R_F)t_F'\le(1-8\delta)\Delta                                \tag{18}
$$
follow from $\sum D_F\le a$, $\sum_{F\le F_*}F\le(N+1)F_*$ and (14).

Put $\mathcal L=\sum_{F:\,u_F>0}R_F\log(1+w_F/D_F)$. Then
$$
            \mathcal R\le(1+\delta^8)\mathcal L+2\delta\Delta/a .              \tag{19}
$$
Indeed where truncation occurs the difference of the two logarithms is at most
$$
                      u_F/a+\max(0,\log(F_* /(N^{10}F))).
$$
The sum of the first terms weighted by $R_F$ is at most $2\delta\Delta/a$. For the second let $X=F_*/N^{10}$. The sum of $R_F\log(X/F)$ over $F<X$ is at most $2X$. To see it, write the logarithm as $\int_F^X dr/r$. For each $r$ the sum of $R_F$ over $F\le r$ telescopes to at most $(1+2\delta)r$. Finally $w_{F_*}\ge D_{F_*}$ and hence $\mathcal L\ge\delta F_*\log2$ whenever $F_*>0$. This proves (19), with no truncation to check when $F_*=0$.

### 6.2. Rank at one interval

The starting projection for each chosen band uses the following upper bound $B_F$ on $A_F$. For a used ordinary group take $D_F/(1+76\delta)$. For the support choice take the right side of (12). When both apply use the smaller bound. On that band require loss at most
$$
                p_0=\left\lfloor
             \frac{(1+2\delta)(B_F-20\Lambda F-20K a/(\Lambda F))}{K}
                         \right\rfloor .
$$
This bound is nonnegative and includes the simultaneous component in question by (10), (12), (15). With $M=M_F$ we have
$$
                     p_0+M+2+3s_F\le (1+2\delta)B_F/K,                        \tag{20}
$$
since $KM=\Lambda R_F$ and $s_F\le a/(\Lambda F)$.

For this band apply (9) with $s_F+t_F'$ peaks. Write its logarithm as the sum of the logarithm for $s_F$ and the logarithm for $t_F'$ with denominator increased by $3s_F$. This purely numerical split need not be the order of the operations. When $s_F>0$ the first part is at least
$$
 \begin{aligned}
 \frac{(M-1)s_F}{p_0+M+2+3s_F}
     &\ge (1-6\delta)\frac{R_F(n-9\delta a)}{F B_F}\\
     &\ge(1+150\delta)W.                                               \tag{21}
 \end{aligned}
$$
Indeed $\log(1+x)\ge x/(1+x)$, $M-1\ge(1-\delta)M$, and rounding (13) costs at most $\Lambda(F+R_F)\le c\le\delta a$. Use (20) and $R_F/F\le2\delta$ for the first line. For the second, (12) applies to the bound $B_F$ and $(n-9\delta a)/(n-198\delta a)\ge1+189\delta$ since $n\le a$.

For the other part in a used ordinary group we obtain the lower bound
$$
                    (1+50\delta)R_F\log(1+w_F/D_F)-1 .                       \tag{22}
$$
Rounding $t_F'$ down costs at most one in (9) by the derivative bound $(M-1)/(p_0+M+2+3s_F)\le1$. Before rounding the increment inside the logarithm is at least
$$
        \frac{3K}{\Lambda}
           \frac{(1-10\delta)(1+76\delta)}{1+2\delta}\,\frac{w_F}{D_F}.
$$
The multiplier of $w_F/D_F$ lies between zero and one. Apply $\log(1+\alpha x)\ge\alpha\log(1+x)$ for that multiplier $\alpha$. Multiplying by $(M-1)/3$ gives (22) since
$$
              (1-\delta)\frac{(1-10\delta)(1+76\delta)}{1+2\delta}
                           \ge1+50\delta .
$$
This includes the case $t_F'=0$.

Consequently with $q_*$ the number of used ordinary groups, the total gain apart from the marks is at least
$$
            A_0(Z)\exp\big((1+40\delta)\mathcal R-3\delta\Delta/a-q_*\big),
 \qquad
 A_0(Z)=
 \begin{cases}
 (Z/N^{44})^{1+150\delta},& Z\ge N^{50},\\
 1,& Z<N^{50}.
 \end{cases}                                                                \tag{23}
$$
Sum (21) and (22) and use (19). Thus paying for the support has not required reserving a second set of intervals.

## 7. Supplying the letters

### 7.1. Small donors for the regular bands

Continue with $z\ge100$. Put $U=\lfloor a/N^7\rfloor$. We will have one designated donor and
$$
                         l=10+\lceil8\Delta/U\rceil                          \tag{24}
$$
other ordered donors. Call the latter the small donors. Reserve $2u$ letters from the distinguished $V_i$ for their preparation. The designated donor will be $V_{i-2u}$.

For each band assign the $t_F'$ peaks to the small donors using upper costs $\Lambda(F+R_F)$ each. All support peaks will be handled separately by the designated donor. Pack the upper costs to capacity $U$. Give any band with total cost bigger than $U$ consecutive donors of its own, filling each until the next peak would exceed capacity. This uses at most three times that band's cost divided by $U$ since every individual cost is at most $c<U/2$. Also give the support band, if it has any $t_F'$ peaks and is not already handled, one separate small donor. Pack all remaining bands as whole units in order, closing a donor when the next band does not fit. Each two successive loads here total more than $U$. This uses at most twice their total cost divided by $U$, plus one. Thus $l$ donors suffice by (18). Use a fixed order and allow empty donors. This allocation depends on the support interval, when present, but not on $k$ or the value of its $s_F$.

Let $A_j'$ be the resulting upper cost on a small donor (with $j$ a local donor index). Assign that donor a degree $D_j$ with
$$
       A_j'+\lceil8\delta^9a\rceil\le D_j\le 2u,\qquad
                         \sum_{j=1}^l D_j=2u+\Delta .                        \tag{25}
$$
The sum of the lower bounds is at most $(1-8\delta)\Delta+9\delta^9 a(11+8\Delta/U)\le2u+\Delta$. For the last inequality use $u\ge\delta a/2$, $U\ge\delta^7 a/2$ and $N\ge4096$. Each lower bound fits the individual upper bound, and the total upper capacity is sufficient. Fix a deterministic filling of the slack.

First polarize the distinguished factor into $V_{i-2u}V_{2u}$. Then embed
$$
                         V_{2u} W_\alpha\longrightarrow
                               W_{\alpha'}\prod_{j=1}^l V_{D_j}.             \tag{26}
$$
Use the [intact blocks of A, Section 7.2](../gap-bands/Proof.md#72-moving-the-high-degrees). Begin with $2u$ single letters. For each unit decrease of an equal group append one block containing a letter from every entry of the group. Pack in order to capacity $T_0=4u$. Every closed receiver before the last has degree greater than $4u-P\ge2u$. Consequently at most $l$ receivers are needed and their degrees padded with zeros dominate those in (25). Polarize the singles and apply the one-letter transfers within the blocks. Affected old degrees remain strictly above $T_0$, so the two-position $\mathfrak{sl}_2$ strings give injectivity. The commuting transfers in each block preserve the corresponding symmetry. Balance the ordered receivers to their desired degrees by dominance, again using injective transfers.

### 7.2. Marking and inserting

Each small donor supplies just its peaks. For any such list let $B'$ be their total degree. Take distinct marks
$$
                     \delta^9a\le x\le 2\delta^9a,\qquad
                                y=D_j-B'-x .
$$
Both lie in $(c,T_0]$ by (25), since $y\ge6\delta^9a$. Avoid all ordinary high degrees present at this step. Their number is at most $P$ on a positive contribution, by the prefix test applied to the current factors. This leaves at least $\delta^9a/2$ choices. Here and in the designated step, the mark factor per reversal will be at least
$$
                               B=\frac{\delta^9 a}{2P}.                     \tag{27}
$$

There will be $2(l+1)$ marks altogether. The required number of new low brackets is $z-2l-1$, of which $t+s$ are peaks. We have
$$
                   z-2l-1\ge 3(t+s).
$$
Indeed $2l+1\le23+16gP/U\le23+\delta z$ by (14), $t\le g/\Lambda$, $s\le\delta z$ and $z\ge100$. Put $e=z-2l-1-t-s$. The designated donor will supply $e$ linear brackets, including the two per peak from Section 3. It also supplies the $s$ support peaks.

For each support list let $E$ be its total excess $\sum(v-1)$, zero if the list is empty. The two final marks satisfy
$$
                   x_0+y_0=i-2u-e-s-E
                             =j+2l+1-2u+t-E .                               \tag{28}
$$
Take $\delta a\le y_0\le 2\delta a$, so $c<y_0\le T_0$. Then
$$
                            k+4\delta a\le x_0<a .                           \tag{29}
$$
For the first inequality use $E\le n-8\delta a$ and $n=j-k$. For the second use $2l+1+t\le\delta a$. This follows from (14), $c\le\delta^{10}a$, (3), (18), and $2l+1\le23+16\Delta/U$. Thus again at least $\delta^9a/2$ choices avoid coincidences between these marks and with every existing high degree. Keep $x_0$ identified until the upper list has been recognized. It is the only added degree which might exceed $T_0$.

At every small donor, the active count is at most
$$
                           a/(\delta K)+t\le c
$$
by (10), (18). At the designated donor, the active count is at most $k+a/(\delta K)+t$, which may exceed $c$ but is strictly smaller than $x_0$. In Section 3.1 the coordinate cutoff can here be taken to be the actual number of active brackets, instead of $c$. To explain the uniformity of this use, the proof of A (9) needs only a bound on the lengths of the input subprofiles and a strictly larger retained degree. The integer used for that purpose is independent of the largest degree of a bracket. At the last reversal the active count prior to the insertion is determined by the output and the fixed numbers of new peaks and linear brackets. Thus the same cutoff works for all peak lists compared there. For the length estimate with a single band all linear brackets still constitute at most one row.

The low count is $q+z-2l-1=i-r-2(l+1)$ at the end. Keep the small donors ordered until their individual uses, with every newly marked pair entering the ordinary high multiset. The rule for the support band in Section 7.1 ensures that whenever a band is used more than once it has no companion band on any of its donors. Steps on other bands leave it as a spectator. The rank calculation (9) and the lifting of Section 3 therefore apply, giving the stated gains in actual output grades (6).

## 8. The dimension calculation

### 8.1. Which data are needed

At each input (5) we made choices on simultaneous components of the ambient band decomposition. Retain the distinct records consisting of the full counts with inverse bits, the partial group or top, the support interval when present, and the selected band index among the $K$ possibilities for every used ordinary group and the support interval. Distribute the assigned weights over deletion subsets as in Section 5. For fixed input, different components yielding the same record do not duplicate it. The partial weight is determined by the widths, and those widths depend only on the counts for each group. There is no need to retain the order of the full steps.

For each record use the simultaneous projection with the loss bounds of Section 6.2. Require the raw count test from (10) on the actual profile. These projections include all the components that gave the record. Their ranks with the outgoing weights sum to at least the actual input dimension. Indeed choose independent scalar coordinates on the input in the simultaneous decomposition. A projection has rank at least the number of those coordinates it retains, and each is retained with total weight at least one. This is [the projection argument of A, Section 8](../gap-bands/Proof.md#8-using-the-projections-on-actual-inputs). The maps themselves operate on the actual input before any of these projections. Unused projections can always be dropped from a rank lower bound.

For the inverse fix $i,j$, the output with $x_0$ identified, and the above numerical record, including the inverse locations of the deleted levels. Subtracting $x_0$ identifies the shifted upper list above $T_0$. The record then determines all widths, $\Delta$, $l$, the small-donor assignments, $t_F'$ and $t$. All of these are independent of $k$. The remaining equation for the original linear count is
$$
                  n_1(\omega')=k+z-2l-1-t-s .
$$
At the fixed support interval the right side is strictly increasing with $k$ since (13) is nonincreasing in $k$. This holds also with zero support peaks. Therefore at most one $k$ is possible. This recovers $s$, the number of new linear brackets and all thresholds. No factor for choosing $k$ is incurred.

More precisely group the calculation first at fixed shifted upper list, $j$, inverse record and $k$. For the final step the output index includes $x_0$. At this fixed data (26) maps each old profile into a different initial pair of ordinary high and low profiles, since the starting upper list is known from its inverse. At identical profiles during the calculation take actual spans. Before each reversal the old total count in a band follows from the current profile and the numbers of peaks previously added. The insertion list and first mark then determine the other mark and one predecessor grade. This verifies the hypotheses for (9). Output indices for different shifted upper lists at these data are disjoint after retaining $x_0$. At a fixed record, $k$ separates by the displayed equation. Finally forgetting $x_0$ costs at most $P$ on each output, as already allowed in (27). Thus (23), (27) bound the use of the output dimension, before deletion weights, by
$$
                    B^{-(l+1)}A_0(Z)^{-1}
         \exp\big(-(1+40\delta)\mathcal R+3\delta\Delta/a+q_*\big).            \tag{30}
$$
The factor for forgetting the last mark is understood after summing the bounds with that mark fixed, using the uniform estimates below.

### 8.2. Summing inverse records

The parameter $\Delta$ can depend on the exact inverse locations within a group. Use first the uniform bound
$$
 B^{-(l+1)}\exp\big((2N^6+3\delta)\Delta/a\big)
                               \le N^{-300}\exp(-3t_*) .                          \tag{31}
$$
Indeed $B\ge N^{30}$ by (3), $l+1\ge11+8N^7\Delta/a$ and $t_*\le N^2\Delta/a$. Keep the factor $\exp(-2N^6\Delta/a)$ on the right when applying (31) to (30). To make explicit its use with (16), on the small group use $\Delta\ge u_*$, so that this factor is at most $\exp(-2N^6 u_*/a)$, independent of the locations. The proof of (16) actually gives $\exp(\mathcal R+2N^6 u_*/a)$ for the inverse subsets. Thus after the subset sum and before the other record choices we pay at most
$$
           N^{-300}\exp(-3t_*)\,A_0(Z)^{-1}
                                  \exp(-40\delta\mathcal R+q_*) .             \tag{32}
$$

For the small group, including its bits, the sum of $(2\exp(-3))^{t_*}$ is less than two. For the ordinary groups use $q_*\le1+\sum_F t_F$, allowing for one partial group. There are at most $K^{q_*}$ choices of the corresponding band indices. Including the inverse bits, the sum of their factors with $\exp(-40\delta\mathcal R+q_*)$ is bounded by
$$
                eK\prod_F\big(1-2eK\exp(-40\delta^2 R_F)\big)^{-1}<2eK         \tag{33}
$$
by (17), where $e$ in this formula is the base of the natural logarithm. Indeed $R_F\ge F/N$ and $F\ge N^5$. Summing even over all integers $F\ge N^5$ gives $\sum_F\exp(-40F/N^3)\le(1+N^3)\exp(-40N^2)$. This proves (33) by $-\log(1-x)\le2x$ for $0\le x\le1/2$. The final partial or top choice costs at most $1+2N$ as in Section 5.2.

When $Z\ge N^{50}$, there are at most $2KN\log Z$ additional choices of support interval and band. This is an upper bound even if that band has already been specified. At smaller $Z$ there is one choice. Including all these factors, (32) bounds the total use at a single $j$ by
$$
                         N^{-260}\frac{1+\log Z}{A_0(Z)} .              \tag{34}
$$
All the estimates were uniform for each final output with its designated mark, and the at most $P$ choices of that mark were charged in (30).

For $z\le a$ we have $Z=z$. At most $N^{50}$ of these have $Z<N^{50}$. Their sum without the prefactor $N^{-260}$ is at most $N^{50}(1+50\log N)$. For the others $N^{44(1+150\delta)}\le N^{46}$, so after extracting this further factor the sum is at most
$$
        \sum_{z\ge1}(1+\log z)z^{-1-150\delta}
                    \le 1+(150\delta)^{-1}+(150\delta)^{-2}
$$
by an integral comparison. For $z>a$ use $Z=a$ and at most $a$ choices of $j$. If $a<N^{50}$ this gives at most $N^{50}(1+50\log N)$ before the prefactor. Otherwise use $N^{46}(1+\log a)a^{-150\delta}\le N^{46}(1+N)$ by maximizing $x\exp(-150\delta x)$ for $x\ge0$. Together the sum in (34) is less than $1/4$.

## 9. Small support changes and conclusion

If $z<100$, then $g<100$. Choose any $g$ unoccupied levels in $(T_0,i]$ and delete them. As in A, Section 5.1 the ratio of the number of possible inverse sets to the minimum number of forward choices is at most
$$
                  \binom{i-T_0}{g}\bigg/\binom{i-T_0-P}{g}\le2 .
$$
Here $\Delta\le gP$. Take $\delta a\le y\le2\delta a$ and $x=j+1+\Delta-y$. Since $j\ge a-99$ and $k\le j-h+2$, we have $k<x<a$ and $x>c$. There are at least $\delta a/2$ choices avoiding coincidences, with $y\le T_0$. Polarize $V_i$ to degrees $x+z-1$ and $y-\Delta$. Add $z-1$ linear brackets from the first factor and transfer the $\Delta$ freed letters to the second. These are injections by the linear transfer with $x>k$ and the block argument in (26). In reverse choose $x$ first, in at most $P$ ways. Then all entries still above $T_0$ belong to the shifted upper list. The deletion set recovers $\Delta$ and determines $y$. Thus the combined use of each output dimension for this range is at most $99\cdot4P/(\delta a)<1/4$.

Summing both ranges in (6) proves $C_i\le K_i/2$ and therefore the theorem. $\square$

The comparison permits an arbitrarily small **fixed** positive fraction for the height. Its area constant deteriorates with that fraction. In particular the proof gives no uniform quadratic area allowance for heights $o(a)$. The use of height in (8) provides the slack in both (11) and (21). The proof concerns ordinary multiplicities and makes no assertion of injectivity for the canonical map.

## 10. A strict family at the stated height boundary

For any integer $N\ge4096$ and $l\ge1$ put
$$
       a=8N^{50}l,\qquad b=2a,\qquad h=200a/N,\qquad v=2l,
       \qquad m=v+v(b-v).
$$
Use $\mu=(m,v^{h-2})$ and $\lambda=(ab-d,\mu)$. We have $2v<h$, $m>b$, $d=v(h-1+b-v)\le 6la$, $N^{50}d\le a^2$ and $ab-d\ge m$. For a fixed $N$ the second row grows quadratically and the height is exactly $200a/N$. The comparison here is strict, with $T>S>0$.

Indeed use the [determinant and differences of A, Section 10](../gap-bands/Proof.md#10-an-example-and-the-remaining-restrictions). Take $h$ sites, raise their determinant with the initial constant row and the first $h-1$ letters to power $v$, and use the $(b-v)$th powers of first-letter differences on $v$ disjoint pairs among them. Average over all $a$ sites. This gives a translation invariant highest polynomial of type $\mu$, with individual cap $b$. Selecting one endpoint of each pair gives a nonzero simultaneous component of degree $b$ on the selected sites before averaging, since one can use an unselected site for the constant row. Every permuted term is a square with half the cap before squaring, so the simultaneous component is nonnegative on real inputs and survives averaging. This proves $C_b>0$ and the assertion follows from $T-S\ge S-f(a,a)$. The example verifies that the comparison applies to nonzero ordinary multiplicities even for very small fixed height fractions.
