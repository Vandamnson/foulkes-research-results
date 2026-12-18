# Upper Fourier integral on separated scales

Apply [Contour](Contour.md) and [Lower](Lower.md) with their hypotheses. Let $w$ be the real critical point of Contour (6), $\mathcal B=(\log H)''|_E$ there, $X_i=e^{w_i/d_i}$, $b_i=\alpha_i+r-i-\mu$. Define
\[
       \mathcal L=H(w)^n \prod_i X_i^{-b_i},\qquad
       \mathcal V=D^{-(h-1)}\prod_{i>h}A_i^{-1}\,n^{-(r-1)/2}.
\]
Then
\[
        [s_{(\alpha,\beta)}]h_n[h_d]
          =\frac{J}{n!}\mathcal L\,\mathcal V\,\Delta(X)
                \frac{\sqrt h\,\mathcal A(w)}
                  {(2\pi)^{(r-1)/2}\sqrt{\det\mathcal B}}(1+o(1)).
                                                                    \tag{1}
\]
In particular the coefficient is positive eventually. The error holds along the specified subsequences, without any rate of scale separation. The coefficient is $[s_\alpha]R$ by [the two-alphabet Weyl extraction](../virtual-tails/Comparison.md).

## 1. Removing the common phase

The original upper Laurent character $R$ is homogeneous of degree $|\alpha|$. Extract $X^{\alpha+(r-1,\ldots,0)}$ after multiplication by $\Delta(X)$ and fix angle $\theta_h=0$ by that homogeneity. With $\bar\theta$ the mean of the first $h$ principal angles, set $y_i=d_i(\theta_i-\bar\theta)$, taking principal representatives of the differences for $i>h$ before scaling. The resulting measure is
\[
       \frac{\sqrt h}{(2\pi)^{r-1}}D^{-(h-1)}
                      \prod_{i>h} A_i^{-1}\,dy
\]
by projection of the first block and translation on each remaining circle, as in [Integration](../row-scales/Integration.md). Here $dy$ is Euclidean volume on $E$. On bounded $y$ use the locally chosen branches in (1) of Lower after the common rotation. This gives the effective exponents $b_i$ with no new periodicity assumption.

## 2. Exterior angles

Measure the modulus of $n!R$ relative to $H(w)^n J\prod X_i^\mu$ at the positive radii. For $n^{-1/2+1/16}\le\|y\|\le c_0$ with $c_0$ small, (1) of Lower and the real Hessian bound give $C e^{-c n\|y\|^2}$. The modulus of the fractional power is unchanged.

Let $\delta_H$ be the maximum circular distance in the first block and use principal $\theta_i$ with $\theta_h=0$ elsewhere. Take
\[
        U=\max\left(D\delta_H,\ \max_{i>h} A_i|\theta_i|\right).
\]
For $\|y\|\ge c_0$ and $U\le R_0$ with $R_0$ fixed, $y$ belongs to a bounded set. By (3) of Contour the limiting ratio $|g(w+i y)|/g(w)$ is strictly below one uniformly. Indeed the first-block simplex law and the independent exponential laws have positive densities on a set with interior in the affine support, and the only constant phase is $y=0$ on the gauge. Thus $|H(w+i y)|\le(1-2\eta)H(w)$ for some fixed $\eta>0$ and large $n$.

Repeat Lower with fixed-point normalizer $(1-\eta)H(w)$ and $a_0=0$. This gives mass of modulus at most one. The variation and support estimates (5) of Contour hold with fixed constants on this compact set. The bound (6) of Lower for the low terms now incurs an extra $e^{C\sum v_i}$ due to the possible first moment. Use
\[
                      C\sum v_i\le C(\sqrt{n S}+S)
                                          \le \epsilon n+C_\epsilon S
\]
for any fixed $\epsilon>0$. The proof of Lower (8) absorbs the $S$ term by its arbitrary fixed moments. The estimates for high terms and large supports are unchanged. The resulting ratio is bounded by $C_\epsilon(1-\eta)^n e^{\epsilon n}$, exponentially small with an appropriate $\epsilon$.

For $U>R_0$ use only the actual rules. For each fixed point at the given phases one has
\[
                    |h_{d-k}(X e^{i\theta})|\le C B/U .            \tag{2}
\]
If $D\delta_H$ is maximal, sum two most separated first-block letters at fixed combined degree using the geometric sum formula. This costs $O(1/\delta_H)$ since all first-block powers through degree $d$ are bounded. The remaining first-block choices cost $O(D^{h-2})$, and the other geometric sums cost $O(\prod A_i)$. If $A_i|\theta_i|$ is maximal, pair the $i$-th letter with letter $h$. The geometric sum costs $O(1/|\theta_i|)$ and the remaining free choices cost at most $C D^{h-1}\prod_{j>h,j\ne i} A_j$. This proves (2), also for the zero rule above the cap.

Dropping the lower signs costs at most $e^{C n}J$ by dual Pieri as in [the high-degree estimate](../square-sum/Cycles.md). Subtracted letters cost at most $e^{C P}$ since there are at most $rn$ removed boxes and the log moduli have size $O(P/n)$. The inverse centering factor also costs at most $e^{C P}$. Use (9) of Lower times $e^{C_2 n}(C_3/R_0)^{n-f}$ with constants independent of $R_0$. For $f\ge n/2$ the large-support tail pays this cost, and otherwise take $R_0$ sufficiently large before the compact-region estimate. These exterior bounds pay for all polynomial losses.

## 3. Division at ties

Use $y=u/\sqrt n$ on $\|u\|\le n^{1/16}$. Extract $\mathcal L$, $J/n!$, the displayed measure including $n^{-(r-1)/2}$, and $A=\prod_{i<k}d_k^{-1}$ from the alternant. Set $Q(w)=\Delta(e^{w_i/d_i})/A$ and $F(w)=\log H(w)$. The remaining integrand is
\[
       e^{n(F(w+i y)-F(w)-i\langle\nabla_E F(w),y\rangle)}
                                  \mathcal A(w+i y) Q(w+i y).
\]
The gradient here replaces the coefficient powers by the critical equation. Vary $w$ in a small complex neighborhood of the real limiting point in this expression. All derivatives required for Taylor expansion are uniformly bounded on smaller neighborhoods by Contour and (1) of Lower. The real part of the Hessian is uniformly positive on real vectors. Gaussian integration gives
\[
       \frac{(2\pi)^{(r-1)/2}\mathcal A(w)Q(w)}
                               {\sqrt{\det\mathcal B(w)}}+O(n^{-1/2})
\]
there, with $\mathcal B(w)=F''(w)|_E$. The error changes sign under exchanges within each group having the same limiting parameter value. Use the [analytic division argument](../row-scales/Integration.md), restricting to a neighborhood invariant under these exchanges. Divide by the product of the parameter differences in those subgroups and apply the maximum principle on a fixed separating complex line. The quotient is $O(n^{-1/2})$ on a smaller neighborhood. All other scaled differences are bounded away from zero at the real tilt by Section 2 of Contour. Thus the error there is $O(n^{-1/2} Q(w))$. The Hessian determinant and real analytic amplitude are positive and uniformly bounded away from zero. Restoring the extracted factors proves (1).

