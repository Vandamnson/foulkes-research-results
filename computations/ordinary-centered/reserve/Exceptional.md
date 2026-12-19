# A growing number of arbitrary exceptional rows

Ordinary Foulkes research draft, 14 December 2026. Characteristic zero. Independent review pending.

**Theorem C.** For all sufficiently large $b$, let $a\le b$ and $\lambda\vdash ab$ have at most $a$ rows. Pad to $a$ parts. Then
\[
             \#\{i\le a:\lambda_i\ne b\}\le\frac{\log b}{\log\log b}
     \quad\Longrightarrow\quad
              [s_\lambda] h_a[h_b]\le[s_\lambda]h_b[h_a].        \tag{16}
\]
More generally, put $l=\log b$ and $H_b=\sqrt b/l^2$. The same conclusion holds whenever one can choose a set $I$ of at most $l/\log l$ indices with
\[
                        \sum_{i\notin I}|\lambda_i-b|\le H_b .    \tag{16a}
\]
There is no restriction on the sizes of the exceptional parts, including zero parts, or the parameter gap. The threshold is not numerical. The result leaves the unrestricted comparison open.

The main work is for small gaps. Let $\rho,\delta$ be the nonzero deficits and excesses relative to $b$, each in descending order. Write $r=\ell(\rho)$, $s=\ell(\delta)$, $P_0=r+s$, $c=|\rho|=|\delta|$, $d=b-a$. Keep the largest $\lfloor l/\log l\rfloor$ nonzero absolute deviations, or all if fewer, then remove from this list any below $b^{1/4}$. Break ties so the retained entries of $\rho,\delta$ are prefixes. Denote the total number retained by $R$. Under (16a) the total size of the discarded entries is at most $H_b+(l/\log l)b^{1/4}\le 2H_b$ eventually. In particular $P_0\le R+2H_b$. Denote the ordinary source and target coefficients by $S,T$. Assuming (16a), in the range
\[
       1\le d\le b^{1/4},\quad R\le l/\log l,\quad
                          b/3\le c\le R b,                       \tag{17}
\]
we prove that $S=0$ for odd $b$, and
\[
                            T-S\ge\exp(b^{2/5})                   \tag{18}
\]
for even $b$. The small-gap assertion uses [Reserve.md](Reserve.md), the restriction lemma there and the present count. It does not need [Compression.md](Compression.md).

## 1. Reduction and idea

We can assume $a\ge2$ and $a<b$. The case $b\ge a(a-1)$ follows from the [OpenAI quadratic stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex). Otherwise $a>\sqrt b$. At least $a-P_0$ rows equal $b$, so the area $N_b$ in the first $b$ columns satisfies $N_b\ge(a-P_0)b$. For $d>b^{1/4}$ we use [the earlier local interpolation draft, Theorem A](../slot-interpolation/main.tex). Its sufficient condition is $d N_b\ge b^2\exp(C\sqrt l)$ for an absolute constant $C$ and sufficiently large $b$. If $a\ge b/2$, $dN_b/b^2\ge d/3$ eventually. If $a<b/2$, it is at least $\sqrt b/3$ eventually. Both estimates suffice. This is the only use of that draft.

In the remaining small-gap range, $c<b/3$ is covered by the corollary of Reserve, since $2c\le b-2d$ eventually. For $c\ge b/3$, both retained lists must be nonempty since $2H_b=o(b)$. At most $R-1$ deficits are retained, each at most $b$, so $c\le R b$. This leaves (17). Here $a=(1-o(1))b$. If $b$ is odd, the exterior source model of Reserve requires $a$ distinct monomials in $X,Y$ of equal degrees in each alphabet. At least half have degrees at most $4R$ in each, since their degree sum in one alphabet is $c\le Rb$. To contribute to the prescribed weight at most $2H_b=o(b)$ sites in the whole product can use discarded letters. But on the $R$ retained letters there are at most $\binom{9R}{R}\le 2^{9R}=b^{o(1)}$ such monomials. Thus $S=0$.

Assume $b$ even. The source upper bound (4) of Reserve uses the symmetric algebra on the diagonal bidegrees $(j,j)$, $j\ge2$. For the target lower bound we use simultaneous pairs of degrees
\[
                   (j,j)\quad\text{and}\quad (j+g,j),
                          \qquad j\ge j_0=6.                 \tag{19}
\]
The two entries are degrees in $X$ and $Y$. Take $g=1$ for odd $d$ and $g=2$ for even $d$. Thus $d\pm g$ are nonnegative and even. This gives symmetric products of determinant powers on the shifted sites and their compensating sites in Section 5. The shift stays bounded regardless of the parameter gap. We will supply a compensating low-degree site for each of them. For typical products the added cost is small. We will lift to a slightly smaller shape before adding the final sites. This will leave enough space for the reserve determinants even if $\rho_1=b$.

## 2. Parameters for the two kinds of sites

Use only the retained prefixes of $\rho,\delta$ in the count. In each list add the discarded total to the first row, obtaining lists $p,q$ of sum $c$ each. Each first adjusted part is at least $c/R$. Each adjustment is at most $2H_b$, and no adjusted part other than the first was changed. Define
\[
     \epsilon=\frac{1}{(R+1)\sqrt{\log l}},\qquad
     \mathcal G(X,Y)=
       \mathcal S\left[\sum_{j\ge j_0}
             \left(h_j(X)+h_{j+g}(X)\right)h_j(Y)\right],
                                                                    \tag{20}
\]
where $\mathcal S$ denotes the symmetric algebra. Use variables $x_i,y_i$ for the retained parts. Give each multiset of generator monomials probability proportional to its evaluation at positive arguments below one. Thus the count of each monomial is independent geometric with ratio equal to that monomial's evaluation.

Choose arguments of the form
\[
   x_1=y_1=v=e^{-t},\quad x_i=v e^{-u_i}\ (i>1),\quad
                    y_i=v e^{-w_i}\ (i>1).
\]
Minimize over $t>0$, $u_i,w_i\ge0$ the expression
\[
 \log\mathcal G(x,y)+(1-\epsilon)
           (2ct+\sum_{i>1}p_i u_i+\sum_{i>1}q_i w_i).            \tag{21}
\]
All the linear coefficients are positive, and $t\downarrow0$ forces divergence by using the first two letters alone. Hence a minimum exists. The series and its first two derivatives converge locally in the open unit polydisk, by geometric decay at each fixed rank. Rearrangement orders the variables within each alphabet decreasingly.

Write $M_i$ and $N_i$ for the means of the exponents of $x_i$ and $y_i$, and $m_+$ for the number of shifted sites. Differentiating in $t$ gives the sum of all means $2(1-\epsilon)c$. Since the difference of the two total exponents is $g m_+$, we have
\[
 \sum_i M_i=(1-\epsilon)c+g\mathbb E m_+/2,\qquad
 \sum_i N_i=(1-\epsilon)c-g\mathbb E m_+/2.                      \tag{22}
\]
Off the first positions, differentiation gives $M_i\le(1-\epsilon)p_i$, with equality when $x_i<v$, and similarly for $N_i$. A tied argument has the same mean as the first letter of its alphabet by symmetry. No $x_i$ can tie the first for $i>1$, since that would give $M_1\le(1-\epsilon)p_1$, contradicting (22). For $Y$, if there is a tie then $N_1\le(1-\epsilon)q_1$, so the sum of all shortfalls from the prescribed means is exactly $g\mathbb E m_+/2$. If there is no tie this also holds, with only the first shortfall possible. Thus errors are confined to first or tied arguments.

## 3. Uniform estimates for the generating function

Use $T_v=(1-v)^{-1}$. Denote all nonfirst arguments together by $z_i$, and put
\[
        K=(1-v^2)^{-1}\prod_i(1-z_i)^{-1},\qquad
                      P_i=z_i/(1-z_i).
\]
In the estimates below $A=\exp(C(R+1))$ with an absolute constant $C$ that may be increased finitely many times. In particular $A=b^{o(1)}$. We establish
\[
 \begin{split}
  &T_v\ge c_0 b^{1/R},\qquad
       A^{-1} K T_v\le c\le A K T_v,\qquad
        b^{0.49}\le K,\qquad T_v\le b^{0.51},\\
  &\mathbb E m\le C K\log b,\\
  &A^{-1} K P_i\le\mathbb E\beta_i\le A K P_i,\qquad
                \operatorname{Var}\beta_i\le A K P_i(1+P_i),\\
  &A^{-1} K T_v\le \mathbb E\beta_*\le A K T_v,\qquad
                \operatorname{Var}\beta_*\le A K T_v^2.          \tag{23}
 \end{split}
\]
Here $m$ counts all sites, $\beta_i$ refers to a nonfirst exponent and $\beta_*$ to either first exponent. Constants denoted $c_0$ are positive absolute constants.

The number of monomial types at $j$ is at most $2(2j+1)^R$ since $j\ge j_0$. Their evaluations are at most $v^{2j}$, and the mean count of one is at most $T_v v^{2j}$. This already forces $T_v\to\infty$. Indeed if $T_v$ were bounded on a subsequence then both the sum of all evaluations and its degree-weighted version would be $\exp(O(R+1))=b^{o(1)}$, by dropping the degree conditions and summing over all monomials with arguments bounded away from one. That contradicts (22).

For a generator of the kind indexed by $h=0,g$ in (19), prescribe nonfirst exponents $I$ in $X$ and $J$ in $Y$. Then
\[
         j=\max(j_0,|I|-h,|J|)+n,\qquad n\ge0.
\]
Its evaluation $w$ is between
\[
      v^{2j_0+h} v^{|I|+|J|}\,v^{2n} z^{(I,J)}
       \quad\text{and}\quad v^{2n} z^{(I,J)} .                   \tag{24}
\]
Indeed at $n=0$ the sum of first exponents is between zero and $2j_0+h+|I|+|J|$. Each first exponent is at least $n$ and at most $n+2j_0+|I|+|J|$. In the lower product the factors for $z_i$ have been changed to $v z_i$. Since $z_i\le v$, their geometric sums decrease by at most a factor two each, and their means by at most a factor $2/v$. Also $v^{2j_0+h}\to1$. The first-power sum of evaluations for **each** kind is therefore at least $K/A$. Weighting the sum by the exponents gives the lower bounds on means in (23), since geometric expected counts dominate evaluations.

For the upper bounds let
\[
    K_h'=(1-v^{2h})^{-1}\prod_i(1-z_i^h)^{-1},\qquad h\ge1.
\]
Here $h$ denotes a real power of an evaluation, unrelated to the two kinds above. We have
\[
             K_h'/K\le 1-v^2+1/h,\quad
   \frac{z_i^h}{1-z_i^h}\le P_i\,z_i^{(h-1)/2}/h.
\]
The first follows from $e^{h u}-1\ge h(e^u-1)$ for $u\ge0$, the second from $\sinh(hu)\ge h\sinh(u)$. The latter also applies to $v^2$.

For any integer $m'\ge2$ use $w^{m'}\le v^{m'} w^{m'/2}$, by $j\ge1$, and then the upper product of (24) with power $h=m'/2$. At $m'=1$ just use (24). Summing over all monomials and powers gives $\mathbb E m\le C K(1+\log T_v)$, since $\sum_{m'\ge2}v^{m'}(T_v^{-1}+1/m')=O(1+\log T_v)$. Weighting terms by a nonfirst exponent brings a factor given by the mean of a geometric variable, at most $P_i/h$, giving total $O(KP_i)$. For variance, the terms are weighted by $m'$ times the squared exponent, from the geometric count variance. The geometric second moment is at most $P_i/h+2P_i^2/h^2$. For the linear part of the second moment use the extra factor $z_i^{(h-1)/2}$ in the preceding inequality. This bounds the sum for that part by
\[
       C K P_i(1+\log(1+P_i))\le C K P_i(1+P_i).
\]
Indeed the $1/T_v$ component sums against $v^{m'}$ to a bounded value, and the $1/m'$ component against $z_i^{(m'-2)/4}$ costs at most $C(1+\log(1+P_i))$. The square part costs $O(KP_i^2)$.

For a first exponent use the upper bound $n+2j_0+|I|+|J|$. The mean of the geometric variable $n$ at power one is $O(T_v)$ and every $P_i\le T_v$. The same calculation as for a nonfirst exponent applies to $n$ with parameter $v^2$. For the constant $2j_0$ the contributions to the mean and variance bounds cost respectively $O(Kj_0(1+\log T_v))$ and $O(K j_0^2 T_v)$, using the sum with extra weight $m'$ for the latter. To bound the square of the total use Cauchy–Schwarz with $R$ terms. This proves the displayed upper moment estimates, with the factor $A$ more than sufficient.

Now (22) gives $c\asymp K T_v$ up to factors $A$. As $K\le T_v^{R-1}$ and $c\ge b/3$, this yields $T_v\ge c_0 b^{1/R}$. Further $K\ge T_v/2$ and (17) give $K\ge b^{0.49}$ and $T_v\le b^{0.51}$ for large $b$. This also proves the count bound with $\log b$ and completes (23).

All variance upper bounds used here persist, up to increasing $C$ in $A$, if the log argument of a single letter is increased by at most $1/(8(1+P_i))$ for a nonfirst letter, or $1/(8T_v)$ for either first letter. For a nonfirst letter its geometric sum changes by a bounded factor and its mean remains $O(P_i)$, as $e^u-1\le2u$ in this range. In (24) use the changed $z_i$, which may now exceed $v$ but still has $P_i'=O(T_v)$. For the estimate on $w^{m'}$ one may replace $v$ in the decay factor by the largest new argument, whose distance to one is comparable with $T_v^{-1}$. For a first letter, majorize both first arguments by their new maximum and use its value in (24). Its geometric sum is comparable to the original. No lower moment estimate at tilted arguments is required.


### Controlling the cost of the shift

Bounds with factors $A$ suffice for concentration but would be too wasteful for the cost of the missing boxes. Put
\[
             F=\sum_w w,\qquad K/A\le F\le 2K,
\]
where $w$ runs over all generator evaluations, counted with multiplicity. The shifted types alone contribute at least $F/3$ eventually. Multiplication by $x_1^g$ sends the neutral monomials injectively to shifted monomials, decreasing their evaluations by a factor tending to one.

We will prove the bounds below with absolute implicit constants.
\[
 \begin{split}
     c &\gg F\max\{T_v,R b^{1/R}\},\\
     \mathbb E m &= o(\epsilon c/R),\\
     \sum_w\frac{w}{1-w}|\log w|&=O(RF).
 \end{split}                                                       \tag{24a}
\]
For the first, use the distribution on generators with probabilities $w/F$. The slack $n$ in (24) has mean $v^2/(1-v^2)$, so the expected sum of the first exponents is at least a constant times $T_v$. Conditional on all the other nonfirst exponents, on the kind, and on $n$, consecutive weights in one nonfirst exponent have ratio at least $v z_i$. Indeed the maximum in the formula for $j$ either stays constant or increases by one. The conditional probability of an exponent at least $k$ is therefore at least $(v z_i)^k$ by shifting every term up by $k$. Its expectation is at least $v z_i/(1-v z_i)\ge P_i/3$ eventually. By (22) and $w/(1-w)\ge w$,
\[
                 c\gg F(T_v+\sum_i P_i).
\]
Use the arithmetic-geometric mean on the list $T_v,T_v,1+P_i$, padded with ones to length $R$. Its product is at least $K T_v\ge c/A$ and its sum is at most $2T_v+\sum P_i+R$. Since $(c/A)^{1/R}\gg b^{1/R}\ge l$, the additive $R$ can be absorbed. This proves the first estimate.

For the count, summing in $n$ first shows that
\[
       \sum_w w^k\le F\,v^{2j_0(k-1)}
                               \frac{1-v^2}{1-v^{2k}} .
\]
In particular $\mathbb E m=O(F(1+\log T_v))$. When $T_v\ge l^2$, this gives the second estimate since
\[
      \frac{R(1+\log T_v)}{\epsilon T_v}
                      =O(1/\sqrt{\log l}).
\]

If $T_v<l^2$, we claim $\mathbb E m=O(F)$. The part with $w\le1/2$ costs at most $2F$. There are at least $l/(3\log l)$ indices $i$ with $(1-z_i)^{-1}\ge1000$. Indeed $\log K\ge l-o(l)$ by (23), each log factor costs at most $2\log l$, and the smaller factors contribute only $O(R)=o(l)$ in total. On each such index $(1-z_i)/(1-z_i^{256})\le 1/100$ by summing the first 256 powers. Consequently, by (24),
\[
     \sum_w w^{256}\le 2K'_{256}
        \le 2K\,100^{-l/(3\log l)},\qquad F\ge 2^{-R-2}K .
\]
The explicit last lower bound follows by summing the lower product in (24). Thus the count contribution from $w>1/2$ is at most $T_v\,2^{256}\sum_w w^{256}=o(F)$. The first bound in (24a) now gives $\mathbb E m/(\epsilon c/R)=O(1/(\epsilon b^{1/R}))=o(1)$.

Finally, $\sum_w\sqrt w\le 2^{R+1}K$ from the upper product of (24) at power $1/2$. Jensen's inequality for the logarithm with probabilities $w/F$ gives
\[
         \frac{1}{F}\sum_w w|\log w|
                    \le 2\log\left(\frac{\sum_w\sqrt{w}}{F}\right)
                    =O(R).
\]
Since $|\log w|/(1-w)\le1+|\log w|$, this proves the last bound of (24a).

Two useful sharper consequences are
\[
                      T_v\ll\sqrt b,\qquad F\gg \sqrt b/R .        \tag{24b}
\]
Indeed $M_1=(1-\epsilon)p_1+g\mathbb E m_+/2\le b+2H_b+o(\epsilon c/R)=O(b)$ by (22) and (24a). The monomials $x_1^j y_1^j$ alone contribute at least $\sum_{j\ge6}jv^{2j}\gg T_v^2$. Further the last sum of (24a) is at least $2(1-\epsilon)c|\log v|\ge 2(1-\epsilon)c/T_v$ by (22), proving the other bound.

## 4. From multisets to multiplicities

Write $X_*=\prod_i x_i^{\rho_i}\prod_j y_j^{\delta_j}$ over the retained indices, using the original parts. We first show
\[
                  S\le X_*^{-1}\mathcal G(x,y)
                                   \exp(-F/4).                 \tag{25}
\]
In the source upper bound (4) of Reserve drop the count cutoff and bound the Schur multiplicity by the corresponding weight multiplicity. Evaluate the symmetric algebra on all diagonal degrees $j\ge2$ at $(x,y)$ extended by $\theta=b^{-2}$ for each inactive letter. The logarithm of the reciprocal weight in the inactive letters costs $O(H_b l)=o(F)$ by (24b) and $R/l\to0$. The active terms with $j<j_0$ in the log product cost at most $(2j_0+1)^{R+1}O(l)=b^{o(1)}$, because every monomial evaluation is at most $v$ and (23) bounds $T_v$. For all diagonal degrees $j\ge2$ the log contribution of monomials involving at least one inactive letter is at most $C K P_0\theta$. Indeed apply the upper sum in (24) with lower cutoff two in place of six at integer powers $h\ge1$, with extra factor $(1-\theta^h)^{-P_0}-1\le C P_0\theta^h$, and divide by $h$. On the other hand the added shifted types on active letters alone increase the logarithm by at least $F/3$ from the shifted first-power sum. The latter two costs are $o(F)$ by (23). This proves (25).

The target count uses just the active variables. For each retained part $p_i^0=\rho_i$ or $p_i^0=\delta_i$ the respective exponent mean is between $(1-5\epsilon/4)p_i^0$ and $(1-3\epsilon/4)p_i^0$ for large $b$. Indeed the only possible discrepancies in (22) from the adjusted means involve the first or tied variables. The first adjusted parts are at least $c/R$, and $2H_b=o(\epsilon c/R)$. Also $g\mathbb E m=o(\epsilon c/R)$ by (24a). In a tie each affected part is at least the tied mean, which for $Y$ is at least $(1-\epsilon)q_1-g\mathbb E m/2$. The assertion follows.

Put
\[
            J_0=8(d+P_0+1),\quad
            D_0=\left\lfloor\frac{\epsilon b}{1000 J_0}\right\rfloor,
                    \qquad M_0=\sqrt{(\mathbb E m)\epsilon c/R} .
\]
With probability $1-o(1)$ the multiset from (20) has $m\le M_0$, uses only degrees $j\le D_0$ in (19), and at every retained index the weight satisfies
\[
               (1-2\epsilon)p_i^0\le \beta_i
                              \le (1-\epsilon/2)p_i^0 .           \tag{26}
\]
For the count use Markov and (24a), which give $\mathbb E m=o(M_0)$ and $M_0=o(\epsilon c/R)$. For the degree cutoff, the probability of using any generator with $j>D_0$ is at most
\[
               v^{D_0}\sum_w\sqrt w\le e^{-D_0/T_v}2^{R+1}K=o(1)
\]
since $w\le v^{2j}$ and $D_0/T_v\gg\epsilon l^2$ by (24b), with $\epsilon l\to\infty$ and $\log K=O(l)$. For the weight use Chebyshev, since the variance bound divided by the square of the mean is at most $A^3(1/p_i^0+1/K)$ up to an absolute factor, and $p_i^0\ge b^{1/4}$.

Consider the finite sum of profile representations with $m\le M_0$ and all $j\le D_0$. Discard every irreducible copy whose highest weight violates an upper bound in (26). This removes negligible evaluation. Here are details since the probability statement on arbitrary weights is insufficient by itself. With $P=P_i$ for a nonfirst argument or $P=T_v$ for a first one, increase its log argument by
\[
                    h=\frac{\epsilon}{100 A^3(1+P)}.
\]
The log moment generating function minus its linear term is at most $C h^2 A K P(1+P)$ by (23) and the tilted bound. The threshold exceeds the mean by at least $\epsilon K P/(8A)$, increasing $A$ to absorb any absolute constants. Exponential Markov therefore gives a tail bound
\[
                  \exp\left(-\frac{c_1\epsilon^2 K P}
                                           {A^4(1+P)}\right)
                                   \le\exp(-b^{1/5})
\]
eventually, because $K P/(1+P)\ge c_2\min(K,p_i^0/A)$. The union bound costs only $R$. Each rejected copy contributes its own highest monomial to this failure estimate. At sorted arguments every weight evaluates to at most that highest monomial. In the finite sum the degree is polynomial in $b$ by (23), so the Weyl dimension formula costs only $\exp(O(R^2 l))$. Thus the discarded evaluation is $o(\mathcal G(x,y))$.

Each weight satisfying (26) evaluates to at most
\[
   X_* \exp\left(2\epsilon\sum_i p_i^0|\log z_i'|\right)
            \le X_* \exp(O(\epsilon R F)),
\]
where $z_i'$ here denotes the corresponding argument, including first arguments. For the bound, each $p_i^0$ is at most twice the corresponding mean, and the sum of the means times absolute log arguments equals the last sum of (24a). The error $O(\epsilon R F)$ is $o(F)$. There are at most $\exp(O(R l))$ choices for the two highest labels and the two site counts $m_0,m_+$ of the neutral and shifted kinds. After dividing by this number and by the dimension bound, a fixed pair of counts and a fixed pair of highest labels $\alpha,\beta$ occur in at least
\[
                      X_*^{-1}\mathcal G(x,y)
                                  \exp(-o(F))                  \tag{27}
\]
copies over all the retained profiles. They satisfy
\[
   \alpha_i\le(1-\epsilon/2)\rho_i,\qquad
   \beta_i\le(1-\epsilon/2)\delta_i,\qquad
                 |\alpha|-|\beta|=g m_+ .
\]
Labels are padded by zeros on inactive indices. Their multiplicities are unchanged in $r,s$ letters by Schur specialization. Here and below a profile records the multiplicity of every ordered pair of degrees. No division by the number of profiles is needed.

## 5. Placing the shifted sites

We now construct highest vectors in the mixed model of Reserve. Use (27) first in the indicated $X,Y$ variables. Increase $m_+$ to its next multiple $m'$ of $d$, allowing no change if already divisible. Use $m'-m_+$ further sites of degrees $(g+2,2)$ and $m'$ sites of degrees $(2,g+2)$. At each new group use the top row in both alphabets, that is, a power of the product of the two initial monomials. By the Cartan summand in a tensor product this gives labels $\alpha',\beta'$ obtained from $\alpha,\beta$ by additions in their first rows. They now have the same size. The added sites are disjoint in degree from those in (19). We have
\[
          (g+2)(2M_0+2d)=o(\epsilon c/R)=o(\epsilon b),
\]
by (17) and the choice of $M_0$ below (25). Thus
\[
 \alpha'\subseteq\rho,\quad\beta'\subseteq\delta,\quad
       E=c-|\alpha'|=c-|\beta'|\ge\epsilon c/3,\qquad
                   \alpha'_1\le (1-\epsilon/3)b .               \tag{28}
\]
For the last inequality use $\rho_1\le b$ and the bound on first-row additions. A group with count zero is simply omitted.

For the moment use $B_0=b-J_0$ sites. The marked sites are the $m_0$ neutral sites and the $2m'$ shifted and compensating sites. Before the shear correction the initial $U$ degrees are determined by the site weights.
\[
\begin{array}{c|c}
        \text{pair of degrees in } X,Y&\text{degree in }U\\ \hline
        (j,j)&d\\
        (j+g,j)&d-g\\
        (2,g+2)&d+g\\
        (0,0)&d .
\end{array}
\]
On each group of $m'$ sites of degree $d\pm g$ choose a nonzero symmetric determinant polynomial of degree $d\pm g$ at each, of character $\det^{(d\pm g)m'/d}$. Use the $(d\pm g)$-th power of a maximal minor on each block of $d$ sites and average over permutations of the group. It is nonzero because all terms are nonnegative on real inputs and some are positive. For exponent zero take the constant one. The remaining $B_0-2m'$ sites are even in number and carry degree $d$ each.

In these remaining sites choose an even block of size $p$ between $\max(d,m_0)$ and $\max(d,m_0)+2$ containing the neutral sites. The other $B_0-2m'-p$ are the reserve. It is even, has size at least $d$, and exceeds $\alpha'_1$ eventually by (28) since $J_0+2m'+p=o(\epsilon b)$. Choose nonzero rectangular polynomials on the two blocks as in Section 2 of Reserve. All determinant factors together have character $\det^{B_0}$.

Use the shear correction (7) of Reserve pairing each initial $X$ minor with a reserve determinant, and symmetrize over the $B_0$ sites. We verify recovery since the marked sites can now have two different $X$ degrees for one $Y$ degree. Project first to the assigned $Y$ degrees. Set $X_0$ equal to zero on the sites of $Y$ degree zero. This restores all paired determinants to the original products and commutes with permutations fixing the $Y$ list. Then project to the prescribed $X$ degrees. Only the permutations preserving both lists remain, and orbit sums from different profiles separate. Their stabilizer preserves the groups of shifted, compensating and neutral sites. On the shifted and compensating groups the pure $U$ factors are already invariant. On the other sites the average of the two rectangular polynomials over this stabilizer is nonzero since its further average over those $B_0-2m'$ sites is multiplication of nonzero elements in a polynomial ring. Thus recovery yields the original input times a nonzero polynomial in $U$, times a positive constant. As in Reserve, the linear choices in expanding the $X$ minors are made on the $X$ factor alone before averaging.

This gives at least (27) copies of the label pair
\[
                     ((B_0^d,\alpha'),\ \beta')
\]
for the full positive group on $U\oplus X$ and the negative group on $Y$. We have not yet imposed the incidence equations. Across all $B_0$ sites, every positive $Y$ degree is at least two and at most $D_0$, and the number of those sites is at most $m_0+2m'$.


## 6. Adding the last sites

We need $J_0$ new sites with distinct $Y$ degrees $t_j>D_0$ of sum $E$ and positive degrees $t_j+d$. They can be chosen within $O(J_0)$ of $E/J_0$. For example take $\lfloor E/J_0\rfloor+2j-(J_0+1)$ for $1\le j\le J_0$ and add one to the last $E\bmod J_0$ entries. These exceed $D_0$ by (28) and $c\ge b/3$. Also
\[
                 \max t_j\le E/s,\qquad
                 \max(t_j+d)\le (E+J_0d)/(d+r)
\]
since $J_0=8(d+P_0+1)$ and $J_0^2=o(E)$.

The positive label $(B_0^d,\alpha')$ is contained in $(b^d,\rho)$, and $\beta'$ in $\delta$. Their respective skew shapes have sizes $E+J_0d$ and $E$. The products of the new single rows in the two alphabets add these skew shapes by Pieri and Kostka dominance. Indeed for a skew shape with at most $k$ rows choose any Schur constituent on $k$ letters, which exists by filling rows with their indices. Every such constituent dominates a list of its total size with each entry at most the size divided by $k$. Apply this with $k=d+r$ and $k=s$ using the displayed bounds.

For clarity, adjoining the sites preserves multiplicities before the incidence quotient. In the space symmetric in all $b$ sites, a fixed multiset of $Y$ degrees gives the tensor product over the degrees of the corresponding symmetric powers of the one-site spaces. This follows by projecting to a fixed ordered list of those degrees and using its stabilizer. The new degrees are distinct and bigger than all the old ones, so multiplying in these $J_0$ factors is exactly tensoring with the two independent lists of single rows. Hence we obtain the claimed highest label pairs with all the multiplicities from (27). This argument does not require that the recovery specialization of Section 5 commute with a change of positive letters.

Finally the $Y$ support is at most $m_0+2m'+J_0=o(b)$, with all occupied degrees at least two. The number $d+r$ of positive letters is also $o(b)$. Lemma 1 of [Restriction.md](Restriction.md), applied at generic positive inputs exactly as in Section 4 of Reserve, preserves the entire lower bound in the incidence quotient. We have proved that (27) bounds $T$ from below. The upper bound (25) is smaller by a factor tending to zero. Since $X_*^{-1}\ge1$, $\log\mathcal G\ge F$ and $F\ge K/A\ge b^{0.48}$ eventually, this proves (18) and finishes the proof of Theorem C.
