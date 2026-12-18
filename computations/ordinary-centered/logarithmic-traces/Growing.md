# Allowing the number of deleted rows to grow

Local research draft. This checks the dependence on the number of leading parts in [Several](Several.md). All claims are asymptotic. Use $H=\log b$ and $S,T,w_t$ as there.

**Theorem.** There is an absolute $\kappa>0$ such that for all sufficiently large $b$ the existence of an integer $t$ with
\[
                0\le t\le\kappa\log\log b,\qquad
                          w_t\ge\exp(\sqrt{\log b})                 \tag{1}
\]
implies $T>0$ and $T\ge b^{b-a}S$.

There is also a longer range when a separation is specified. For each fixed $\epsilon>0$, suppose along a sequence that
\[
   2\le t=o(\log b/\log\log b),\qquad w_t\ge b^\epsilon,\qquad
        \frac{\lambda_t-\xi}{b\sqrt x}\ge b^{-o(1)}.                 \tag{2}
\]
Here the last inequality means its left side is at least $b^{-\gamma_b}$ for some nonnegative $\gamma_b\to0$. As before $\xi,x$ refer to the remaining tail. Then the same conclusion holds eventually. No additional gaps among the first $t$ parts are required.

## 1. Uniformity of the allocation estimate

We give the quantitative details, since the fixed-$t$ statements by themselves would not imply (1). Allow $Q\ge H^2$ to vary, assume $Q\le b$ and
\[
                         t\log(2t)=o(\log Q).                       \tag{3}
\]
In the following estimates a constant bounded by $\exp(C t\log(2t))$ for an absolute $C$ is $Q^{o(1)}$. Any fixed number of products of such bounds has this property. We check the estimates in the order they are used. There will be no iterative multiplication of a factor $Q^{o(1)}$ for each halving.

In [Allocation](Allocation.md) the box used for the lower bound in (3) there gives at least
\[
          e^{-C t}(4t)^{1-t}\min(1,z)\prod_{i\ge2}L_i .
\]
Indeed $\beta z\le t$, the sum of $h_i u_i$ on the box is at most one and the Gaussian is bounded below on the interval in question. The upper bound for the trial parameter integrates at most a polynomial of degree $t-1$ in $c/z$ against $e^{1-c/z}$ at $z\le1$, and a power $(1+|c-z|)^{t-1}$ against a Gaussian otherwise. Both costs are bounded by $\exp(C t\log(2t))$ after taking out the factors in (3) of Allocation. The lower variance and mean bounds divide only by this upper bound and use the box with half its $c$ interval. The second moment estimates have absolute constants. Thus the derivative estimates, including reciprocal variance, have constants $Q^{o(1)}$. In particular
\[
 e^{f(z)}\ \ge\ \exp(-C t\log(2t))\min(1,z)\prod_{i=2}^t m_i(z)
                        \qquad(z\ge Q^{-2}),                      \tag{4}
\]
since $m_i(z)\le L_i$ by the conditional exponential and the total mean. This step uses the box estimate once.

In [Allocation-step](Allocation-step.md), the variance and atom estimates are independent of $t$. We spell out uniform bounds for the integration errors.

* On the central mesh the normalized density envelope after summing the independent coordinates costs at most $\exp(Ct\log(2t))$. In detail, put $l_+=\min(1,z_+)$ as there. Each coordinate sum costs at most $C L_i^+(1+|y|/l_+)$ when half its exponential decay is retained. A single extra linear factor costs at most an additional $C(1+|y|/l_+)$. For the joint exponential in (5) there use an absolute small constant in front of $Q^{-2}$. Coordinates with $L_i^+=1/h_i$ use part of their own exponential. The sum of all the other $u_i/L_i^+$ is bounded by $(z-y)/z_+$, using the simplex restriction. This adds at most $e^{C(1+Q^{-2}|y|/l_+)}$. The remaining polynomial in $1+|y|/l_+$ has degree at most $t+2$. When $z_+<1$, $\beta z_+$ is bounded below by the absolute single-cutoff constant from that note. Integration on the negative side thus uses exponential moments of a polynomial of degree at most $t+2$ after scaling by $l_+$. When $z_+\ge1$ use Gaussian moments. On the positive side $e^{\beta y}\le e^t$. The same estimates for mesh sums follow by grouping the scaled variable in intervals of length one and bounding the polynomial by its maximum there. The resulting sums are at most $\exp(Ct\log(2t))$.
* On $|Y|>Q$ the box estimate before averaging is at most $\exp(Ct\log(2t))Q^{C t}(1+|Y|)^{t+2}e^{C|Y|}$, with absolute $C$. Use $(1+|Y|)^{t+2}\le e^{(t+2)|Y|}$ and $t=o(Q)$ in the exponential tail estimate at parameter $cQ$. The cost is still $e^{-c'Q^2}$ since $t\log Q=o(Q^2)$. This also handles the Gaussian tails and boundary strips at $Q$.
* Cube variation of log density and the linear factors is at most $C t^2 Q^2/\sigma$. In the simplex boundary estimate the additional interval length costs a factor $O(t)$ relative to one mesh step. The product bounds just given apply on the enlarged simplex as $t/\sigma\ll Q^{-2}$. Thus relative normalization and the moment errors in (4) of Allocation-step cost at most $Q^{-350+o(1)}$. The moment bound (5) there is $Q^{o(1)}$ with an absolute positive exponential parameter multiplying $Q^{-2}$.

## 2. Paths and repeated restriction

In [Allocation-path](Allocation-path.md), all dimension and counting costs in the exit estimate are at most $\exp(C t r H)$. The bounds on $\beta$ and its Lipschitz constant have the factors recorded above. The change in potential at the initial segment of length $p$ is at most $C t^2 p H$ and the terminal bound in absolute value on successful paths is at most $C t^2 j_0 H$ up to an absolute enlargement of $C$. Indeed $|f|\le C t\log(2+bQ)$ on these paths and $h_i m_i\le t$. For the lower endpoint bound on arbitrary paths use also $C t^2 rQ/\sqrt w$. All these errors and the accumulated moment errors are $o(r/Q^{30})$ since $p=\lceil r/Q^{60}\rceil$, $j_0=\lceil r/Q^{40}\rceil$, $H\le Q$ and $w\ge Q^{4000}$.

In the prefix construction the minimum gap in (5) there can be taken to be $p m_i/(10t)$ in $\sigma$ units. Rounding errors cost at most $t/\sigma$, each strip size is at most $2\sigma z_0$, and $t=o(p)$. The mean drift of the continuation is $Q^{-350+o(1)}$ for $Y$ and at most $Q^{-138+o(1)}$ relative to $m_i$ for $U_i$. The second moment bounds are $Q^{4+o(1)}$, with exponential tails at parameters $Q^{-2-o(1)}$ after dividing $U_i$ by $m_i$. The first-exit and maximal-inequality estimates in Section 3 there absorb a union over $t=Q^{o(1)}$ rows and the error $rQ^{-110}m_i$ is $o(p m_i/t)$. Thus (1) and (7) of that note hold with error in the logarithms at most $r/Q^{29}$, including for events on prefixes. This argument uses the initial small factor in the total cost when controlling the exit event and pays it only once.

The centered log moment coefficients in Section 1 of [Several-traces](Several-traces.md) are now $Q^{4+o(1)}$ on the parameter interval of radius $Q^{-2-o(1)}$. For displacements $Q^{-7}$ in the mean and $nQ^{-4}$ in the sums of allocations in units of $m_i$, use respectively moment parameters $n Q^{-12}$ and $Q^{-7}$. The linear terms have orders $n/Q^{19}$ and $n/Q^{11}$, and the quadratic terms are smaller. The tilted drift in the allocation means is at most $Q^{-6+o(1)}$ there. Consequently the failure probability in (2) of Several-traces can be taken at most $\exp(-n/Q^{20})$. In the width bound the terms $-c n\eta^2+C w/\eta$ have **absolute** constants, coming from [Chain](../balanced-flags/Chain.md). All further logarithmic costs are $O(n/Q^{29})$ or smaller. Hence the required lower bound $n\eta^3\ge C w$ has an absolute $C$.

Use $M=Q^{4100}$ and the artificial starting width, stopping rank and $\eta$ of Section 3 of Several-traces. We can choose the multiplier in $\eta$, then $\theta$, then $\delta$ as absolute constants, because the width condition has absolute constants and the sum of the $\eta$ is bounded absolutely. The relative leader, variance and mean windows are unchanged. Thus the retained prefixes still have $w\ge\delta M$ and $m_t\ge1/Q$ from a start with $w\ge Q^{4101}$ and $m_t\ge2/Q$. The discarded mass sum with exponent $n/Q^{20}$ is negligible compared with $e^{-2kH^2}$.

## 3. The exponent at the terminal rank

We need a **uniform** constant in the cost of passing from the single-row tail dimension to the full balanced multiplicity. Each Weyl product joining a leader to the tail in Section 2 of Several-traces is at most $(C\sigma m_i)^r$ with absolute $C$ since $n/r\le2$. The factors between leaders have log cost $O(t^2 H)$. Now use (4), $z_0\ge Q^{-1}$, and $\sum h_i m_i\ge0$ in the path estimate. We obtain
\[
        \log(D_{n-1}(\rho)/K)
           \le C t^2 H+C r t\log(2t)+ r\log Q+r/Q^{29}
           \le C' n\log Q                                         \tag{5}
\]
with absolute $C'$. The last inequality uses $n\ge c M$ and (3). The large support estimate after removing powers from the flag integrand is uniform. In the small support estimate, the fraction of separated pairs is bounded below absolutely because the spread constant now depends only on the absolute $\delta,\theta$ and discarding $2t$ tail indices loses a vanishing fraction. The scalar exception is excluded by $t=o(n)$ and $m_1\ge1/Q$. Hence the alternant argument absorbs (5) for one absolute exponent $A>4200$ in $x\ge Q^A$. This proves the conclusion of Several-traces uniformly under (3), $w\ge Q^{4101}$, $x\ge Q^A$ and $m_t\ge2/Q$.

In particular, if $w_t\ge Q^{A+3}$ and $m_t\ge8/Q$ at the target, the full comparison of Sections 2–3 of Several follows. In the cases with large dimension gain, the logarithmic costs are $O(t b H)$, absorbed by $c b w_t$. In the other cases $t=o(H)$, $l=a-t\asymp b$ and $a\sqrt{x_l}\le(1+o(1))b\sigma$ still hold. The remaining mass bound after $\lceil H\rceil$ rows and [Minors](Minors.md) are unchanged. This proves the assertion under (2) by taking $Q=b^{\epsilon/(2(A+3))}$, reducing $\epsilon$ if needed.

## 4. Removing the separation condition

Set $D=A+4$, $Q_0=\exp((\log H)^2)$ and $Q_j=Q_0^{D^j}$. Choose $\kappa>0$ so that $\kappa\log D<1/4$. For every $j\le t\le\kappa\log H$ one has $j\log(2j)=o(\log Q_j)$ and
\[
             (A+3)\log Q_j\le (A+3)H^{1/4}(\log H)^2<\sqrt H
\]
eventually. Start at the depth $t$ in (1), so $w_t\ge Q_t^{A+3}$. At depth $j\ge2$ either $m_j\ge8/Q_j$, giving the comparison from Section 3, or the reinsertion estimate of [Several, Section 1](Several.md) gives
\[
                 w_{j-1}\ge c\min(w_j,Q_j^2)\ge Q_{j-1}^{A+3}
\]
with absolute $c>0$. Here $m_j$ is computed anew at that depth. At depth one the resulting bound suffices for [Tail](Tail.md) and at depth zero for [Comparison](Comparison.md). This descent only uses deterministic bounds. If (1) were false along a sequence, at the first successful separation the resulting sequence of depths would satisfy every uniform hypothesis above, or one of the fixed base cases would apply along a subsequence. This proves (1).

The estimates do not reach arbitrary depth. In particular the powers in the descending thresholds increase rapidly. A sequence of small $w_j$ throughout the range in (1) is compatible with the hypotheses on a partition of $ab$.

