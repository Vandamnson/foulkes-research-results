# Extraction at two different sizes

Use the notation of [the reduction](Proof.md) and [the real calculation](Radii.md). The two signs label the partitions $\nu_+=\gamma$, $\nu_-=\xi$. We use the same notation when a corner or a whole first row of $\xi$ has been removed, with the new sizes denoted by $D_i$ in that case. Keep $\mathcal B,\mathcal S$ fixed. A first-power-sum variable $p_i$ occurs only on $\mathcal B$, and is read as zero on $\mathcal S$.

## 1. Exact identity

Write $d_0=F$ or $F+e$. Use power sums $q_{i,l}$ in independent alphabets of signs $i=+,-$ and write
$$
       h_r[q_i^{(k)}]=\sum_{\tau\vdash r}
                   \frac{\prod_{j\in\tau}q_{i,kj}}{\mathfrak z_\tau},
        \qquad \mathfrak z_\tau=\prod_j j^{m_j(\tau)}m_j(\tau)! .
$$
Let $H_l^{(k)}$ be $H_l$ with scalar letters raised to the $k$-th power. Form the log
$$
 \begin{aligned}
 B_{d_0}={}&\sum_I\sum_{k\ge1}\sum_{r+s'>0}
   \frac{\epsilon_I^{k-1}}k z_I^k
          H_{d_0-|I|+s'-r}^{(k)}
              h_r[q_+^{(k)}] h_{s'}[q_-^{(k)}]\\
 &+\sum_{l\ge1}\frac{C_{+,l}q_{+,l}+C_{-,l}q_{-,l}-q_{+,l}q_{-,l}}l ,\\
 C_{+,l}={}&-\sum_{v\in\mathcal T}v^{-l}+(-1)^l\sum_j y_j^{-l},\qquad
 C_{-,l}=-\sum_{v\in\mathcal T}v^l+(-1)^l\sum_j y_j^l .
 \end{aligned}                                                               \tag{1}
$$
Both indices in the innermost sum are nonnegative. For a large sign substitute
$$
                 q_{i,1}=p_i,\qquad q_{i,l}=p_i^l P_{i,l}\quad(l\ge2).
$$
With this substitution in force, define
$$
 \begin{aligned}
   Q_{d_0}(\nu)&=
         \left(\prod_{i\in\mathcal S}\frac{D_i!}{f^{\nu_i}}[s_{\nu_i}]\right)
                     \mathcal X\left(\exp(B_{d_0}-A_{d_0})\right),\\
    C_\nu&=\prod_{i\in\mathcal B} f^{\nu_i}
                     \prod_{i\in\mathcal S} f^{\nu_i}/D_i! .
 \end{aligned}
$$
Use the [normalized characters](Characters.md) on the large signs. In (1) we can truncate the formal degrees in the $P_{i,l}$ and the remaining $q_{i,l}$ through the respective original sizes, independently of corner removals. Do **not** truncate powers of the numerical $p_i$. The pure first-power-sum part of the site log is exactly $A_{d_0}$ including all the factorials. What remains at each formal degree converges locally absolutely in the $p_i$ by those factorials.

Set $M_i=\lambda_i-c$ for $2\le i\le t$ and put
$$
    \Delta=\prod_{1\le i<j\le t}(1-x_j/x_i),\qquad
                   C(y)=\prod_{j=1}^m\prod_{v\in\mathcal T}(1+y_j/v)^{-1},
$$
where $x_1=1$. The new multiplicity is
$$
      C_\nu [x^M z^n s_h(y)p^{D_{\mathcal B}}]\,
                      \Delta C(y)P_F e^{A_F}Q_F(\nu).                         \tag{2}
$$
For the old multiplicity use $n-1,F+e,\nu^-$, where $\nu^-$ lacks the first row of $\xi$ if $c>0$. This includes the corresponding change of the power of $p_-$ when present.

Indeed [the column extraction (10)](../power-interval/Interval.md#31-products) gives (1) by taking the logs of its marked products. The Frobenius formula on each large sign now gives (2), since coefficient extraction supplies exactly $D_i-l_i$ singleton letters for a nonsingleton type of size $l_i$. The character identity uses only that the lengths of the two deviation diagrams **before** stripping the $m$ columns sum to at most $n-t$ (or $n-1-t$), which holds by their definitions. The change of circles across $y_j=-v$ is legitimate at the full coefficient, by [the residue proof of Lemma 3](../ternary-interval/Interval.md#3-the-exact-coefficient). With homogeneous scalar variables restored, all occurrences of the crossed letter in the site products and auxiliary roots cancel in the residue. Its exponent is at most $-h_j+O(t+m)$ after the column power, too small for the prescribed leading exponent. This argument precedes any breakup into separate terms of the contour integral.

## 2. Uniform estimates

On complex log balls of radius $3a^{-d}$ about $P_0$ each $Q_{d_0}$ has an analytic log real at real points. Uniformly there,
$$
 \begin{aligned}
      |\log Q_{d_0}(\nu)|&\le a^{1-5000d},\\
      |\log Q_{F+e}(\nu)-\log Q_F(\nu)|
               &\le e\, a^{-4000d}\exp(-\alpha'(F-m)),\\
   \left|\frac{C_{\nu^-}Q_{d_0}(\nu^-)}{C_\nu Q_{d_0}(\nu)}
                      \prod_{i\in\mathcal B}p_i^{D_i-D_i^-}\right|
               &\le (e^{-W}a^{-\sigma/2})^c .                                 \tag{3}
 \end{aligned}
$$
In the second line $e$ before the power of $a$ is the integer cap change. The first two estimates hold also with any of the intermediate shapes. On the smaller balls of radius $2a^{-d}$ the log derivatives through order three in operator norm are bounded by $a^{1-4900d}$ by Cauchy estimates. On arbitrary angular tori at these real parts the modulus is at most the positive real value times $\exp(a^{1-5000d})$.

### 2.1. Coefficients before the characters

Define the first-weight sums for a small sign by
$$
 L_{i,d_0}=\sum_I z_I\sum_{r,s'\ge0} H_{d_0-|I|+s'-r+\delta_i}
                      \frac{p_+^r p_-^{s'}}{r!\,s'!},
                \qquad \delta_+=-1,\quad\delta_-=1.
$$
They give the coefficients of $q_{i,1}$ from sites with no formal large variables. Retain them by extending the truncation to degree one if necessary. On the balls they are $(1+o(1))L_\infty$ by [the shifted estimate](Radii.md#31-perturbations-and-diagonals).

In $B_{d_0}-A_{d_0}$, for formal degrees $h_i$ on the large signs, $h=\sum h_i$, and total small degree $b'$ with $h+b'>0$, the sum of absolute coefficients is at most
$$
            a^{1+5\eta(h+b')} e^{W b'}
                          \prod_{i\in\mathcal B}(D_i/a)^{h_i}.               \tag{4}
$$
Here the $h_i$ are local degrees, unrelated to column heights. This holds also at all phases. For $k=1$ sum the arbitrarily many large singletons by $\exp(\sum |p_i|)$. For $k\ge2$ there are no large singletons and $k\le h+b'$. Removing $k-1$ powers of each site monomial costs at most $\exp((k-1)(W+o(1)))$. The remaining first-weight sum costs $O(a e^W)$, and each large letter costs at most $a^\eta e^{-W}D_i/a$ by (7) in the real calculation. Thus the residual exponential costs at most $e^{Wb'}$. The complete-function sums at fixed sizes have absolute power sum norm one, and the choices of sizes and $k$ cost at most an absolute constant to the power $h+b'$. The roots fit by $|v_j|,\beta_i\le W+2\eta\Lambda$ and $m+t\le 2N$. Their purely numerical log has size at most $a^{5\eta}$.

For the change of cap in (4) replace the leading $a$ by
$e\exp(-\alpha'(F-m))$, increasing $5\eta$ to $6\eta$. Determine the second exponent on each new diagonal, bound the extra scalar power due to a positive letter by $\exp(\alpha')$ per letter and use (9) in the real calculation. This also holds for arbitrarily many large singletons because that estimate includes the shifted exponential. In particular we may interpolate the two **residual logs** $B_{d_0}-A_{d_0}$ and their $L_{i,d_0}$ linearly on
$$
                 |\zeta|\le a^{1-d}\exp(\alpha'(F-m))/e .                    \tag{5}
$$
Use the new cap at parameter zero and the old cap at one. The bounds (4) with $7\eta$ persist and the first-weight sums still equal $(1+o(1))L_\infty$ on the complex balls. Indeed their relative change is $O(a^{-d+8\eta})$. Below, suppress the cap or interpolation index.

### 2.2. Applying the large characters first

On the polydisk
$$
          |q_{i,l}|\le (e^{-W}a^{-1000d})^l\quad(i\in\mathcal S)
$$
sum (4) over the small degrees with these weights. The part involving $P_{i,l}$ satisfies [the character bound (1)](Characters.md#1-statement) since $7\eta<\sigma/10^6$. The log $J$ of its exponential after applying $\mathcal X$ has modulus at most $a^{1-\sigma/10}$. For a large corner removal the difference of the continued logs is bounded by one for large $a$, uniformly, since [the quotient tends to one](Characters.md#31-a-corner-change) and one can scale the formal large array from zero. The array is identical on both sides, including terms that vanish upon extraction. The estimates hold for all phases without interpolation, and on the balls including (5).

Write the log after the large characters as
$$
                         R(0)+\sum_{i\in\mathcal S}L_i q_{i,1}
                                   +R(q)-R(0).
$$
Here $R(0)$ comprises $J(0)$ and numerical roots, so its absolute value is at most $a^{1-\sigma/10}+a^{5\eta}$. The rest of $R$ consists of the variation of $J$, linear roots and higher small terms without formal large variables. By (4) its supremum on the polydisk is bounded by $a^{1+\eta}$.

Normalize $R(q)-R(0)$ by replacing each $q_{i,l}$ by $q_{i,l}/L_i^l$, and call the result $G$. The sums $c_b$ of absolute coefficients at small degree $b$ obey
$$
        c_1\le a^{-9000d},\qquad
                   c_b\le a^{1-b+1100db}\quad(b\ge2).                         \tag{6}
$$
For degree one use only the roots and Cauchy for $J$, with the latter costing at most $2a^{1-\sigma/10} e^W a^{1000d}$ before division. For the others use the whole bound for $R$ and at most $4^b$ types. Here $|L_i|\ge e^Wa^{1-\eta}$ eventually. Under a large corner removal the change of the degree $b$ array is at most
$(a^{-1+1100d})^b$ in this norm by the bound for the change of $J$. At arbitrary phases one normalizes instead by the positive real $L_i$, so (6) still holds and the separate leading linear coefficients have modulus at most one.

### 2.3. The small characters and dependence on a large corner

On the balls, including (5), we have
$$
 \begin{aligned}
        Q&=e^{R(0)}\prod_{i\in\mathcal S}L_i^{D_i}\ Z(G),\\
        Z(G)&=\left(\prod_{i\in\mathcal S}\frac{D_i!}{f^{\nu_i}}[s_{\nu_i}]\right)
                            \exp\left(\sum_{i\in\mathcal S}q_{i,1}+G\right).
 \end{aligned}
$$
Put $D_s=\sum_{i\in\mathcal S}D_i\le2a^{1-10^5d}$. As in [the single small diagram calculation](../middle-area/Small.md#2-normalization-at-the-first-power-sum), on the labels of the small colors sum disjoint blocks in the group algebra, allowing fixed points within blocks. At a prescribed set with $b_i$ labels of each color and $b=\sum b_i$, each block has norm at most $\prod b_i!$ times the corresponding coefficient sum, by the class-average representation. The unused labels give the identity. Assuming single-deletion inverse ratios of norm at most two for smaller sets, the change from identity on adjoining a label, after division by the old element, has norm at most
$$
           \sum_{b\ge1} b(2D_s)^{b-1} c_b\le a^{-8000d}.
$$
This follows by choosing $b-1$ other labels and using $\prod b_i!\le b!$. It closes the induction from the empty set and gives $|\log Z|\le D_s a^{-7000d}$ along every branching path. A small corner deletion thus costs at most two in either ratio for $Z$.

For a **large** corner, $G$ changes while the small diagrams stay fixed. Interpolate the normalized arrays along their line segment. Differentiating the block sum inserts a distinguished block from the difference. The remaining element divided by the full one has norm at most $2^b$ by the same deletion induction at each parameter. Thus
$$
            |\Delta\log Z|\le\sum_{b\ge1}(2D_s a^{-1+1100d})^b=o(1).
$$
At arbitrary phases use $|\chi^{\nu_i}|\le f^{\nu_i}$ in the expansion. The normalized modulus after removing $e^{R(0)}$ and the real singleton powers is bounded by $\exp(\sum_{b\ge1}D_s^b c_b)$, since the leading linear terms cost at most one. This proves the asserted global estimate. The local log bound follows from the formula for $Q$, with $\log L_i=O(W+\Lambda)$ and the branches real on real inputs. The same bound on the disk (5) gives the second line of (3) by Cauchy.

### 2.4. A row of missing boxes

The hook formula gives
$$
       \frac{f^{\xi^-}/(D_--c)!}{f^\xi/D_-!}
        =\prod_{j=1}^c(\xi'_j+c-j)\le(2a^{1-\sigma})^c,
$$
since the surviving hooks do not change. Delete along any chain of corners to the subdiagram $\xi^-$, regarding the sorted rows as top aligned. The ratios from $R(0),Z$ together cost at most four per corner. For a small negative diagram the extra factor per box is $|L_-|^{-1}$. For a large one there is an additional falling factorial in the denominator and the missing moment power in (3), giving a cost at most $|p_-|/(D_--c+1)$ per box. Both are at most $e^{-W}a^{-1+2\eta}$ by (7) of the real bounds. This proves (3), including the empty deletion. $\square$
