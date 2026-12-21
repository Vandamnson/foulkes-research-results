# The limiting shape of a Foulkes counterexample

Research draft of 20 December 2026. Independent review and formal verification are pending.

We propose a necessary condition on every sequence of failures of the ordinary Foulkes comparison. Keep the first two rows of the partition. Up to a vanishing fraction of the boxes, the remaining rows must form a rectangle, including the zeros used to pad the partition. The main step bounds the lengths of the large rows by a decreasing exponential in the row index. It applies even when the largest row has vanishing share of the area.

## 1. A shape theorem

Work over $\mathbb C$. Let $1\le a<b$, $\lambda\vdash ab$, and set
$$
            S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
As $S=0$ for $\ell(\lambda)>a$ by Pieri, consider only $\ell(\lambda)\le a$ and pad by zeros through position $b$.

**Theorem 1.** Along every sequence with $b\to\infty$ and $T<S$ there are integers $0\le c\le 2a$ such that
$$
          \boxed{\qquad \sum_{i=3}^b|\lambda_i-c|=o(ab).\qquad}     \tag{1}
$$
Consequently $(\lambda_1+\lambda_2)/(ab)+c/a\to1$. If $b/a$ stays bounded away from one, the first two rows together have area $(1-o(1))ab$. If $\lambda_1=o(ab)$, then $b/a\to1$, $c/a\to1$ and $b-a=O(\log b)$.

The comparison is already known in the range $b\ge a^2$ by [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex). The new input below concerns all positive gaps in the remaining range, including $b=a+1$.

**Theorem 2.** For every fixed $0<\epsilon<1$ there are constants $\gamma>0$ and $P$ such that for sufficiently large $b$ with $a<b<a^2$, if some $p$ satisfies
$$
           p\ge P,\qquad
           \lambda_p\ge \max\{b a^\epsilon,\,ab e^{-\gamma p}\},
                                                                    \tag{2}
$$
then $T\ge b^{b-a}S$ and $T>0$. The onset and constants are implicit.

For instance let $b=a+1$, let $p$ tend to infinity arbitrarily slowly with $p\le\log a$, and split half the area equally up to rounding among the first $p$ rows. Place the other half equally up to rounding among the remaining $a-p$ rows. Then (2) holds eventually. The first row occupies a vanishing share. The sum in (1) is of order $ab$ even for the best choice of $c$.

## 2. From large rows to a rectangle

Assume Theorem 2 and consider a sequence as in Theorem 1. We first use two earlier comparisons. By [the three-row comparison](../three-long-rows/Three.md#1-the-third-row), $\lambda_3=o(ab)$. By [the clipping estimate](../clipped-variance/Clipping.md#1-a-test-at-every-gap), if $t$ rows exceed $b(\log b)^{40}$, then
$$
        t=O((\log b)^4),\qquad
        \sum_{i>t}|\lambda_i-c|\le C b(\log b)^{84}
$$
for some integer $c$ in the stated interval, with the sum through rank $b$. We have $a>\sqrt b$ by quadratic stabilization. In particular both $tc$ and the right hand side are $o(ab)$.

Fix $0<\epsilon<1$. For any $r\ge P$, failure of (2) at every position gives
$$
          \sum_{i>r}|\lambda_i-c|
           \le C_\epsilon ab e^{-\gamma r}
                +O_\epsilon\big(b a^\epsilon(\log b)^4+b(\log b)^{84}\big).
                                                                    \tag{3}
$$
Indeed sum $ab e^{-\gamma i}+b a^\epsilon+c$ over $r<i\le t$ and use clipping for the rest. For fixed $r$, positions $3,\ldots,r$ contribute at most $r(\lambda_3+c)=o(ab)$. Divide by $ab$, take the upper limit and then let $r$ tend to infinity. This proves (1). Merely knowing $\lambda_3=o(ab)$ would allow the example in Section 1.

Summing the parts proves the assertion about $c/a$. The padded zeros contribute at least $(b-a)c$ to (1) for large $a$, proving the statement when $b/a$ stays away from one. If $\lambda_1=o(ab)$ then $c/a\to1$, so $b/a\to1$. The area $N=\sum_i\min(\lambda_i,b)$ satisfies $N\ge(b-2)\min(c,b)-o(ab)\sim ab$. The [area comparison](../shifted-layers/Layers.md#1-the-area-bound) then forces $b-a=O(\log b)$.

One may take the rectangle to have height $a-2$ below the first two rows, with $b-a$ additional zero rows, since this only decreases the error. If necessary lower $c$ to $\lambda_2$ to obtain a partition. Each corresponding absolute deviation decreases or stays unchanged.

## 3. The trace estimate to be proved

For a label $\omega\vdash nd$ with at most $n$ parts, let $D_n(\omega)$ denote the dimension of $\mathbf S_\omega\mathbb C^n$, $K_n(\omega)$ the dimension at weight $(d^n)$, and $\chi_\omega(\pi)$ the trace on this weight of the coordinate permutation $\pi$. Then
$$
  [s_\omega]h_n[h_d]=\frac{1}{n!}\sum_\pi\chi_\omega(\pi),\qquad
        1\le D_n(\omega)/K_n(\omega)\le(Cd)^{n-1}.                 \tag{4}
$$
Use matrix Cauchy and permutation invariants for the identity. The balanced weight has largest multiplicity by two-coordinate strings, so the number of weak compositions bounds the ratio.

**Proposition 3.** Suppose $d\to\infty$, $d/2\le n\le d^2$, and along the sequence there is an index $p\to\infty$ with
$$
           \omega_p\ge n d^\epsilon,\qquad
           L=\log(nd/\omega_p)=o(p).
                                                                    \tag{5}
$$
For every fixed $D>0$, eventually every permutation moving $k\ge2$ sites satisfies
$$
                    |\chi_\omega(\pi)|/K_n(\omega)\le d^{-Dk}.      \tag{6}
$$
There is no lower bound on $\omega_1/(nd)$ independent of the sequence.

Write $H=\log d$. Replace $p$ by $\min(p,\lceil H^2\rceil)$, recomputing $L$. This preserves (5) since $0\le L\le H$. Put $q=p-1$. We will use $q\to\infty$ and $q\le H^2+1$. To prove uniformity take any sequence of alleged violations with its own $k$. Pass to a subsequence on which either $p/\log H\to\infty$ or $p=O(\log H)$. All sufficiently small or large constants below can depend on $\epsilon$ and $D$.

We recall two restriction laws. An ordinary step from rank $j$ chooses an interlacing child $\beta$ of $\alpha$ with probability $D_{j-1}(\beta)/D_j(\alpha)$. A balanced step requires size $(j-1)d$ and uses $K_{j-1}(\beta)/K_j(\alpha)$. While deleting only fixed points, the normalized trace is a bounded martingale under balanced steps, by branching. Its absolute value is at most one. Thus we may prove a trace bound at a smaller rank, adding the probability of exceptional paths.

## 4. Spread under ordinary restriction

For a label $\alpha$ of rank $j$ write $a_i=\alpha_i+j-i$ and, with a fixed sufficiently large $F$, define
$$
  U_j(\alpha)=\frac1q\sum_{i,l\le q}
       \log^+\frac{a_i-a_{j+1-l}+1+2j}{Fj},
          \qquad \log^+ x=\max(0,\log x).
$$
We record precisely the uniformity needed from [the interlacing estimates](../three-long-rows/Three.md#5-a-logarithmic-measure-of-spread). Their single-step Lemma 5, with no asymptotic hypothesis on $q$, gives for integers $g>0$ with $2g\le j-1-2q$
$$
 \log\mathbb E\exp(g(U_j-U_{j-1}))
     \le gq\left(\frac1{j-2q-2g}-\frac1j+\frac1{F(j-1)}\right).
                                                                    \tag{7}
$$
The expectation is conditional on the parent in an ordinary step. We give the summations with varying $q$.

* Fix $\eta=\epsilon/100$, and choose $F$ large enough in terms of $\eta$. For $N/3\le l<N$ with $q/N=o(1)$, the probability of losing more than $\eta q$ from $U_N$ to $U_l$ is at most $\exp(-c_\eta qN)$. Take $g=\lfloor c_0\eta N\rfloor$. The sum of the brackets in (7) is at most $C(q+g)/N+C/F\le\eta/2$ for small $c_0$.
* More generally let $l\ge 20q$, $l<N$ and take $g=\lfloor l/8\rfloor$. The sum of the brackets is at most $C(1+\log(N/l))$. Thus for $z\ge C'(1+\log(N/l))$ with sufficiently large $C'$, the probability of losing more than $qz$ is at most $\exp(-c qlz)$. This also covers a single restriction over many ranks.

In both statements iterate the conditional bounds and use the exponential inequality. We shall also pass from a tail $\tau$ of rank $j-1$ to the full label $\alpha=(\alpha_1,\tau)$. The corresponding shifted tail entries agree with $a_2,\ldots,a_j$. Replacing the upper entries by their predecessors only increases the numerators in $U$, so
$$
                     U_j(\alpha)\ge U_{j-1}(\tau)-q/(j-1).         \tag{8}
$$

**Consequence for gaps.** Suppose a label $\rho$ of rank $r$ has size at most $(r+1)d$, $r\ge20q$ and $U_r(\rho)\ge0.7\epsilon qH$. For $w=\lfloor\epsilon q/100\rfloor$ we have
$$
                      \rho_w-\rho_{r+1-w}\ge r d^{\epsilon/2}.     \tag{9}
$$
For pairs with one index below $w$ the contribution is at most $2(w-1)(H+O(1))$ by total size. If the bound failed, all other pairs together would contribute at most $q(\epsilon H/2+O(1))$, a contradiction.

## 5. Restricting from the original rank

At a full balanced label $\alpha=(\alpha_1,\tau)$ of rank $j$ with $\alpha_1\ge\delta jd$, $0<\delta\le1$, one has
$$
                \frac{D_{j-1}(\tau)}{K_j(\alpha)}
                      \le \exp\big(C j\log(2/\delta)+CH/\delta\big).
                                                                    \tag{10}
$$
Indeed in the Weyl dimension quotient $D_j(\alpha)/D_{j-1}(\tau)$ all except at most $2/\delta$ factors are at least $\delta d/2$ by total size. Use (4), or just (4) if $\delta d<2$. The balanced probability of any event on tail paths is at most its ordinary tail probability times (10). Each full path determines its tail path, and sizes force a unique lift whenever it exists. Both laws are uniform on their complete paths. This is the [one-row change of measure](../four-long-rows/Four.md#4-one-change-of-measure).

Set
$$
      \delta=e^{-2L}/4,\qquad M=\min(n,\lceil p^2\delta^{-2} kH\rceil).
$$
We claim that with total exception at most $d^{-(D+3)k}$ the balanced label $\alpha=(\alpha_1,\tau)$ at rank $M$ satisfies
$$
                    \alpha_1\ge\delta Md,\qquad
                    U_{M-1}(\tau)\ge 0.9\epsilon qH.               \tag{11}
$$

**The first part.** If $n=M$, the initial first part suffices. Otherwise at balanced ranks $j$ use the [second principal minor martingale](../four-long-rows/Four.md#3-moving-the-first-few-rows)
$$
 Z_j=\frac{\sum_{i<l}(\alpha_i+1)\alpha_l}{d^2\binom j2}
            =1-\sum_i(\alpha_i/(jd))^2+O(1/j+1/d).
$$
The identity follows by expansion. The martingale property follows by taking the trace of the sum of two-coordinate principal Capelli minors on the balanced space. All pairs have equal trace and restriction preserves the average over the retained pairs. Its increments are $O(1/j)$ uniformly since interlacing removes a total of $d$ boxes, and the denominator changes by a relative $O(1/j)$.

The initial squared sum is at least $e^{-2L}=4\delta$. At any rank where the first share is below $\delta$, the squared sum is below $\delta$ by total size. When $n>M$, we have $\delta d\to\infty$ since $p^2\delta^{-2}kH\le n\le d^2$, and $\delta M\to\infty$. The errors are therefore $o(\delta)$. The bounded-increment martingale inequality gives failure probability at most $2\exp(-c\delta^2 j)$ at each prescribed $j\ge M$.

**The other rows.** If needed, halve full ranks by taking ceilings down to $M$, stopping exactly at $M$ on the last step. The tail rank ratios are at least $1/3$. There are at most $4H$ steps. At the initial rank the top $q$ tail parts are at least $n d^\epsilon$ and the bottom $q$ at most $2d$. Thus $U_{n-1}\ge q(\epsilon H-O(1))$.

On every split with successful parent of full rank $j$, the cost (10) is $\exp(o(qj))$, since $\log(2/\delta)=o(q)$ and $j\ge p^2\delta^{-2} kH$. Also $q/M\to0$. Apply the first estimate of Section 4 on the tail. The probability of losing more than $\eta q$ in this split is at most $\exp(-c_\eta qj/2)$ for large $d$, decreasing $c_\eta$ if necessary. The total allowed decrement is at most $4H\eta q$. The first-part failures and these losses, summed over the prescribed ranks, have the asserted bound because $\delta^2M\ge p^2 kH$ when splitting. This proves (11).

## 6. A trace bound at small rank

We need a bound that can use only a few separated pairs among many rows. Let a full balanced label $\mu$ of rank $m$ satisfy (9) with $r=m$, where $w\to\infty$, $2w\le m$ and $m$ is bounded by a fixed power of $H$. Suppose
$$
                         m\log H=o(w H).                           \tag{12}
$$
Then for $k\ge2$ moved sites,
$$
                       |\chi_\mu(\pi)|/K_m(\mu)
                           \le \exp(-c_\epsilon w k H).             \tag{13}
$$

We detail the two estimates in the proof, since the fraction $w/m$ is allowed to vanish. Write $a_i=\mu_i+m-i$, $h=m d^{\epsilon/2}$ and $L_0=1+\mu_1-\mu_m$. Integrate the character on a diagonally phased permutation against the inverse balanced monomial. This extracts the balanced trace by the torus weights. As in [the tree integral](../clipped-variance/Clipping.md#9-integrating-a-character-by-trees), vary the radii on the cycles, multiplying the diagonal phases on cycle number $v$ by the positive real number $\exp(v/d^5)$ for $1\le v\le\#\text{cycles}$. The constant coefficient is unchanged, and the inverse monomial has modulus at most one.

**Splitting the eigenvalues.** On the moved sites the unperturbed roots have sum zero. Choose the real or imaginary axis on which the sum of squared projections is larger, breaking a tie arbitrarily. That sum is at least $k/2$. On that axis the sum of the positive projections and the negative of the sum of the negative projections are both at least $k/4$. Thus at least $k/8$ projections are at least $1/8$, and as many are at most $-1/8$. They stay beyond $1/10$ in the corresponding direction after the perturbation. Find an empty open subinterval of length at least $1/(5(m+1))$ between $-1/10$ and $1/10$ among all projections. This splits the eigenvalues into groups of sizes $u,s=m-u$ with $k/8\le u\le m/2$ and all cross distances at least $c/m$.

Expand the Weyl numerator along the smaller group. For a term with row sets $I,J$ of sizes $u,s$, let $\nu$ be obtained by subtracting the rank $s$ staircase from the decreasing list of exponents on $J$, and put $L_1=1+\nu_1-\nu_s$. Cancelling internal Vandermondes as in [the alternant bound](../clipped-variance/Clipping.md#10-few-moved-coordinates), the normalized term is at most
$$
        2(Cm^2)^{us}\left(\prod_{i\in I,\,j\in J}|a_i-a_j|\right)^{-1}
                                      |\phi_\nu(z_J)|,             \tag{14}
$$
where $\phi_\nu$ is the Schur polynomial divided by its dimension, and $z_J$ denotes the larger group of eigenvalues. Here the discarded normalized character is bounded by two by positivity and the size bound $md+m^2$. For the retained one the tree integral gives
$$
       \int|\phi_\nu(z_J)|\,d\theta
               \le e^{CkH+Cs}(H s^2/L_1)^{s-1}.                  \tag{15}
$$
For clarity, split its exponents at the largest gap, at least $L_1/s$. If the two sizes are $v,s-v$, raise the expanded bound to $(s-1)/(v(s-v))\le1$ using the absolute bound two and subadditivity. The exponent is the fraction of spanning trees containing any given edge, by symmetry and counting the edges per tree. The row factors cost at most $(s^2/L_1)^{s-1}$. On the columns the powered product of reciprocal cross distances is the geometric mean of the tree products in the complete bipartite graph. Bound by their arithmetic mean. In a rooted tree bound edges entering moved vertices by $d^5$ each, using radial separation or root spacing. The remaining fixed phases can be integrated from the leaves at cost $CH$ per edge by the chord formula. There are at most $2^s$ terms. This proves (15) in our range of ranks. Although the split depends on the angles, sum over all possible column and row sets, at most $4^m$ choices, using (14) where separation holds and integrating (15) over the whole torus.

**Splitting the exponents.** We claim
$$
       \prod_{i\in I,\,j\in J}|a_i-a_j|
            \ge (h/4)^{uw/8}\left(\frac{L_0}{16mL_1}\right)^s.      \tag{16}
$$
There are $w$ disjoint pairs of exponents each separated by at least $h$ by (9). From any given exponent at least $w$ exponents are at distance at least $h/2$. Thus there are at least $mw$ ordered pairs at that distance. Let $B$ count cross pairs in $I\times J$ at distance at least $h/4$. For each ordered pair in $I$ separated by $h/2$, every element of $J$ is far by $h/4$ from at least one endpoint. Hence at most $2uB/s$ such ordered pairs are internal to $I$. The corresponding bound inside $J$ is $2sB/u$. Including cross pairs gives $mw\le 2(1+u/s+s/u)B$, so $B\ge uw/6$.

If $L_0\le16mL_1$ this suffices, since distinct exponents differ by at least one. Otherwise the range on $J$ is $L_1+s-2\le mL_1$. One extreme exponent belongs to $I$ and is at distance at least $L_0/4$ from every member of $J$. Remove the factor $L_0/(16mL_1)$ from each distance in this row. The resulting distances there are at least $4mL_1$. If $mL_1\ge h/16$ all counted pairs still work. Otherwise every one of the $w$ disjoint pairs has an endpoint in $I$ at distance at least $h/4$ from all of $J$, by the range on $J$. Even discarding the reserved row leaves $(w-1)s\ge uw/8$ such cross pairs. This proves (16).

Finally $D_m/K_m\le L_0^m$ by counting weights. Combining (14) through (16), after division by $K_m$ the remaining width factors are $L_0^u L_1$. Their logarithm is $O((u+1)H)$. Including the number of terms, the log bound is at most
$$
             C(k+u)H+C um\log H-c\epsilon u w H.
$$
Use (12), $w\to\infty$ and $u\ge k/8$. This proves (13).

## 7. Two bounds for unrestricted ranks

We also use two direct variants of the [flag and degree-cap estimates](../three-long-rows/Three.md#7-a-character-estimate-using-several-gaps). We state the changes needed for $\epsilon$ and growing $w$. In rank $m\to\infty$, $m\le d^2$, let a balanced label $\mu=(\mu_1,\rho)$ have a permutation moving $k\ge2$ sites. There is a fixed $c_0>0$ such that, for $w\to\infty$ and $w/m\le c_0$,
$$
 \begin{aligned}
  \mu_w-\mu_{m+1-w}\ge m d^{\epsilon/2}
       &\quad\Longrightarrow\quad
       |\chi_\mu|/D_m(\mu)\le d^{-c_\epsilon wk},\\
  \rho_w-\rho_{m-w}\ge(m-1)d^{\epsilon/2},\quad k\ge4
       &\quad\Longrightarrow\quad
       |\chi_\mu|/D_{m-1}(\rho)\le (CH)^m d^{-c_\epsilon wk}.
 \end{aligned}                                                     \tag{17}
$$
We can decrease $w$ by any fixed factor when applying these bounds.

**Uniform flag estimate.** In rank $R=m$ or $m-1$, suppose two sets of eigenvalues of a unitary have sizes at least $c k,c R$, with all cross distances at least a fixed positive constant. For a label with the indicated gap $h\ge R d^{\epsilon/2}$, the absolute normalized character is at most $d^{-c_\epsilon wk}$. Indeed in the flag product keep determinant ranks between $w$ and $R-w$ and apply Hölder with weights given by the successive part differences divided by the total gap. For each such rank the absolute determinant to power $h$ is at most $\exp(-ch\|P_{I,J}\|_{\mathrm{HS}}^2)$, where $P$ is a uniform projection and $I,J$ are the separated sets. This follows from the squared commutator norm. Complement $P$ if necessary to give rank $s\in[w,R/2]$.

For detail on uniformity, keep $u=\max(1,\lfloor c_2 k\rfloor)$ indices of $I$. For $s\le c_3R$ use $l=s$, $N=\lfloor cR/2\rfloor$ rows from $J$ and the column Gram matrix of the restricted frame. Otherwise keep $l=w$ rows from $J$ and use their row Gram matrix with $N=s$. In both cases $G$ has the law of the column Gram matrix of $N$ rows of a uniform $l$-frame in rank $R$. Conditional on this block, the squared norm has the form $\operatorname{tr}(XG(1-G)X^\ast)$ for $u$ rows of a uniform $l$-frame in the complement of the retained rows, by the frame calculation in the linked proof. The density of $X$ is at most $(CR)^{ul}$ in complex coordinates. Choose $c_3$, then $c_2,c_0$ small enough that $l+2u<\min(N,R-N)/2$. Gaussian integration and the inverse Gram moments give
$$
    (CR/h)^{ul}\mathbb E\det(G(1-G))^{-u}
         \le (C'R/h)^{ul}.
$$
Indeed the $2u$ inverse moment of $\det G$ is a product of $2ul$ factors $(R-i+1-z)/(N-i+1-z)$ for $1\le i\le l$, $1\le z\le2u$, all bounded. Use $R-N$ for the complement and Cauchy–Schwarz. Since $l\ge w$ and $u\ge c_2k/2$, the estimate is uniform.

**Spectra.** On the full phased permutation the moved cycles give rotated roots of unity. A fixed cover by arcs of radius $1/100$ gives an arc with at least $c m$ eigenvalues. Outside its concentric arc of radius $1/4$ are at least $k/2$ by root spacing, so the first assertion follows by integration. In the [signed degree-cap formula](../three-long-rows/Three.md#8-the-degree-cap-at-the-last-rank), expand
$$
    \chi_\mu=[s_\rho(Y)]\left(\sum_{j\ge0} h_j(Y)\right)^{-1}
                   \prod_C\left(\sum_{j=0}^d h_j(Y^{|C|})\right)
$$
over cycles $C$ by writing each truncation as its full series minus its upper tail. At least one cycle is unmarked, by degree. On the unmarked sites one eigenvalue $1$ is removed and marked sites receive phases with projection kernels of $L^1$ norm at most $CH$ each. The remaining spectrum loses at most one of the outside eigenvalues, leaving at least $k/4$ for $k\ge4$. Apply the uniform flag estimate on the tail and sum over at most $2^m$ choices. This proves (17).

## 8. When the index exceeds the logarithm of the logarithm

First take a subsequence with $p/\log H\to\infty$. Starting at (11), put
$$
                       m=\min(n,\lceil A\max(q,k)\rceil),
$$
where $A\ge40$ is sufficiently large in terms of $\epsilon$ and $c_0$ from (17). Then $m\le M$ for large $d$. By (8) the full label at $M$ satisfies $U_M\ge0.89\epsilon qH$. Halve full ranks with ceilings down to $m$, ending exactly there. The number $J$ of splits satisfies
$$
        J\le C(1+\log p+L+\log H)=o(q),
$$
by the choice of $M$ and (5). In particular $J=o(H)$ is not needed.

On each split starting at rank $j$, the balanced law on full paths costs at most $D_j/K_j\le\exp(2jH)$ relative to the ordinary law, by (4). In (7) take $g=\lfloor c_4\eta j\rfloor$ as in the first estimate of Section 4. The sum of the brackets on a split is at most $\eta/2$ by choosing $A$ large enough to make $q/j$ sufficiently small, then $c_4$ small and $F$ large. Allow a decrement of $\eta q+C_1H$ in this split. By the exponential inequality the conditional failure probability after the change of measure is at most $\exp(2jH-g C_1H)\le\exp(-(D+6)jH)$ on increasing $C_1$. The total allowed loss is at most
$$
                    J\eta q+C_1JH\le 4H\eta q+o(qH)
$$
since $J\le4H$ and $J=o(q)$. Thus (9) holds at rank $m$ except on the stated exceptional paths.

For $k\ge q$, (17) and (4) cost at most $\exp(2mH-c_\epsilon wkH)$. This is at most $d^{-(D+3)k}$ eventually because $m\le 2Ak$ and $w\to\infty$. For $k<q$ we have $m=O(q)$ and (12) holds, so (13) suffices. Summing all exceptional probabilities and using the trace martingale proves (6) on this subsequence.

## 9. When the index grows slowly

It remains to consider $p=O(\log H)$. Now $L=o(\log H)$ and $\delta^{-1}=H^{o(1)}$. In particular $M\le kH^{1+o(1)}$. Starting at a label satisfying (11), the cost of changing to ordinary tail paths in (10) has logarithm at most
$$
                             k H^{1+o(1)}.                         \tag{18}
$$
We will pay this cost to exclude bad paths. We estimate the normalized trace anew at the endpoint.

**Small supports.** If $k\le H^{1/4}$ take $m=\lfloor H^{3/4}\rfloor$. This is between $k$ and $M$ eventually. On the ordinary tail path down to rank $m-1$, the probability of losing more than $\epsilon qH/10$ is at most $\exp(-c_\epsilon q mH)$ by Section 4, since $\log(M/m)=O(\log H)$. This remains at most $d^{-(D+4)k}$ after (18), since $mH$ has order $H^{7/4}$ and $k H^{1+o(1)}\le H^{5/4+o(1)}$. On successful balanced paths (8) gives the required full spread at $m$ for (9). Now (12) holds and (13) proves the required bound.

**Larger supports.** Suppose $k>H^{1/4}$. Take
$$
                  m=\min(n,\lfloor kH/(\log H)^2\rfloor).
$$
Again $k\le m\le M$. When $m<M$ the same ordinary tail estimate applies because $\log(M/m)=O(\log H)$, and $qmH$ dominates both (18) and $kH$. If $m=M$ there is no loss. Thus we have (9) for the tail at rank $m-1$, with failure probability at most $d^{-(D+4)k}$ under balanced restriction.

To use (17) we need a bound on the ratio in (10) at the endpoint. Write
$$
                    \theta=H^{-1/10},\qquad \kappa=\delta\theta/64.
$$
We claim the endpoint first part is at least $\kappa md$, with further balanced failure probability at most $d^{-(D+4)k}$. When $m=M$ this follows from (11). Otherwise work under the ordinary law on the parent tail $\tau$ of rank $M-1$.

Delete the $t$ rows of $\tau$ exceeding $\theta Md$ and append zeros to restore rank $M-1$, giving $\sigma$. Then $t\le1/\theta$. Each deletion is a horizontal strip since the new list interlaces the old one. By the [horizontal strip coupling](../clipped-variance/Clipping.md#3-coupling-the-two-restrictions), the two ordinary labels $\rho,\beta$ at rank $m-1$ can be coupled with $\beta$ obtained from $\rho$ by $t$ horizontal strips, some possibly empty. In particular
$$
                         |\beta|\ge|\rho|-t\rho_1.                 \tag{19}
$$
If the projected full label $(md-|\rho|,\rho)$ is a partition with first part below $\kappa md$, then $\rho_1\le\kappa md$ and $|\rho|>(1-\kappa)md$. Hence $|\beta|\ge(1-\delta/16)md$.

On the other hand $\bar d=|\sigma|/(M-1)\le(1-\delta/2)d$ by (11) and $M\delta\to\infty$. The upper width of $\sigma$ divided by $M-1$ is at most $2\theta d$. Its variance parameter
$$
     v=\frac{\sum_i(\sigma_i-\bar d)^2+\sum_{i<j}(\sigma_i-\sigma_j)}
                  {(M-1)^2-1}
$$
is at most $C\theta d^2$, using $\sum_i\sigma_i^2\le\sigma_1|\sigma|$ and $\theta d\to\infty$. By [the joint exponential estimate](../clipped-variance/Clipping.md#4-a-halving-estimate-for-ordinary-restriction), for $0\le z\le c/(\theta d)$,
$$
       \log\mathbb E e^{z(|\beta|-(m-1)\bar d)}
                   \le C m z^2\theta d^2 .
$$
Indeed $|\beta|$ is the sum of $m-1$ coordinate degrees in the ordinary module of $\sigma$. Each has the [one-coordinate moment bound](../balanced-flags/Chain.md#1-exponential-moments-for-one-coordinate). The joint moment is bounded by their product by positive association on an interlacing step, since the first exponential decreases in the child and the conditional remaining moment increases by the box coupling. This argument allows any number of tested coordinates.

Use $z=c'\delta/(\theta d)$ with $c'$ small. The probability of the required upward deviation is at most
$$
           \exp(-c\delta^2 m/\theta)
                    =\exp(-k H^{11/10+o(1)}).
$$
Here $m<M$ gives $m=\lfloor kH/(\log H)^2\rfloor$. This absorbs (18) and leaves the claimed probability. We needed the ordinary estimate only on endpoints admitting a balanced lift. The coupling was performed before changing the law.

Finally (10) at rank $m$ with share $\kappa$ has logarithmic cost
$$
          O(m\log H+H/\kappa)=o(kH),
$$
since $\kappa^{-1}=H^{1/10+o(1)}$ and $k>H^{1/4}$. Also $m\log(CH)=o(kH)$. Use the second part of (17) and $w\to\infty$ to obtain $|\chi|/K_m\le d^{-(D+3)k}$ on the successful endpoints. Adding the exceptions from this section and (11), and averaging the normalized traces, proves (6). This finishes Proposition 3.

## 10. Comparing the two multiplicities

Suppose Theorem 2 fails for a fixed $\epsilon$. Taking successively $\gamma=1/j$ and $P=j$ yields failures with $b\to\infty$, $p\to\infty$, $\lambda_p\ge b a^\epsilon$ and $\log(ab/\lambda_p)=o(p)$. We have $a\to\infty$. Proposition 3 with $n=b,d=a,D=5$ gives
$$
                         T=(1+o(1))K_b(\lambda)/b!>0
$$
by summing over at most $b^k\le a^{2k}$ permutations of each support size. If $a<2b/3$, each rank added in Weyl dimension contributes at least $(1+a^\epsilon)^p$. Thus
$$
       \log(T/D_a(\lambda))\ge
          (b-a)p\epsilon\log a-b\log(Ca)-b\log b-O(1).
$$
Since $p\to\infty$ and $b<a^2$, this exceeds $(b-a)\log b$ eventually. Use $S\le D_a(\lambda)$.

Otherwise $2b/3\le a<b$. Apply Proposition 3 also at $n=a,d=b$, using $b a^\epsilon\ge a b^\epsilon$. Thus $S=(1+o(1))K_a(\lambda)/a!>0$. At each rank $a\le j<b$ let $K_j^\ast$ be the maximum weight multiplicity and $d_j=ab/j$. The variance parameter of $\lambda$ at rank $j$ satisfies
$$
        v_j\ge(\lambda_1-d_j)^2/(j^2-1)\ge c b^{2\epsilon}.
$$
For $v_j\le\delta_0 d_j^2$, where $\delta_0$ is a sufficiently small fixed constant, [the ordered enlargement estimate](../logarithmic-traces/Changing-rank.md#1-a-fixed-size-subset) gives $K_{j+1}^\ast/K_j^\ast\ge b^{10}$, since $v_j\gg(\log b)^{11/2}$. For $v_j\ge\delta_0 d_j^2$ use [the ordered minor estimate](../logarithmic-traces/Minors.md) with a fixed $l$ such that $(l-1)\epsilon>4$. Each of the $l-1$ tail averages in that bound is at least $\lambda_p/b\ge a^\epsilon$ for large $p$. Thus in both ranges the ratio is at least $b^3$ eventually. These estimates allow nonintegral means. Multiplying and using $a!/b!\ge b^{-(b-a)}$ contradicts failure of Theorem 2.

**Why the total error matters.** A vanishing third share bounds the largest remaining row. It places no bound of order $o(ab)$ on their combined deviation from a common length. The summable exponential in (3) supplies exactly this extra uniformity. For example, if $b=a+1$ and the first two rows together have limiting share $1/2$, then (1) requires the other rows to occupy half the area up to lower order, with total absolute deviation from length $a/2$ of order $o(a^2)$.

The shape theorem gives a necessary condition in normalized area. It leaves open the comparison for general diagrams near two rows above a rectangle, including diagrams for which the deviations in (1) diverge in absolute size. No finite cutoff for the full conjecture follows.
