# Homogeneous saddle with the suffix included

Consider a failure sequence $S>T$ as in [Theorem](Theorem.md), with $r=a^{o(1)}$ and $0<\delta\le1/10$. We may assume $a<b<a^2$ by [Peng, Theorem 1.2](https://hexagonmath.org/pdf/2612.00293v2#page=1). By [Strip](Strip.md) and [Shift](Shift.md) we have $m\ge a^{2-o(1)}$. Also $k\ge a^{1-o(1)}$, since otherwise on a subsequence the total below the second row is $o(\min(a,\sqrt m))$ by the suffix bound, contrary to [the binary comparison](../binary-asymptotics/Connected.md).

Split the full label $\lambda=(\alpha,\nu)$ at a gap as in (1) of Strip, now with
\[
     U=a^{1-\delta/2},\quad \epsilon=\delta/6,\qquad
     d+1=\ell(\alpha)=a^{o(1)},\quad s=\ell(\nu)\le Ua^{-2\epsilon},
              \quad p=|\nu|\le U a^{o(1)} .
\]
The first three rows are retained, $\alpha_{d+1}\ge U$ and $\alpha_{d+1}-\nu_1\ge U a^{-o(1)}$. Use $X=(X_0,\ldots,X_d)$ and the suffix letters $Y$. For the moment assume $b=a^{1+o(1)}$. We allow the first part of $\alpha$ to change to keep area $nf$ with $a\le n,f\le b$ when the label is legal. Thus $m=a^{2+o(1)}$. Denote the homogeneous product of [Sites](Sites.md) on the retained alphabet by $P_f$ and write $Q_f=P_f K_{\nu,f}$.

## 1. The real point

Use the shifted exponents $l_i=\alpha_{i+1}+d-i$, $0\le i\le d$, and $C=\binom{d+1}{2}$. The desired saddle for $\log Q_f$ has these spatial slopes and first letter normalized to one. The count and scale there satisfy
\[
          g=n+C/f,\qquad M=z h_f(x)=a^{1+o(1)},\qquad x_0=1.         \tag{1}
\]
Indeed $K_{\nu,f}(Zt^{-f},tX)=t^{-p}K_{\nu,f}(Z,X)$ by homogeneity before suffix extraction. Thus $\sum_i l_i=nf+C-p$ implies the stated count. In particular the pure count $g_P$ can differ from $n$ by order $p$.

For existence begin with $\log P_f$ and add $t\log K_{\nu,f}$ with $0\le t\le1$ at fixed slopes. Use $Z=1$ before rescaling. The pure solution exists by [Homogeneous, Section 1](../quadratic-scale/Homogeneous.md). The suffix coefficient is strictly positive at positive radii, for example by taking only suffix degree one with all retained companion monomials of degree $f-1$. The Cauchy identity gives a Schur polynomial on at least $f$ such monomials and $s<f$. The interpolated spatial Hessian is positive definite by the pure modes and positivity of the site series. Symmetry and strict convexity strictly order the radii. Rescale by their maximum to $(z,1,x_1,\ldots,x_d)$ as in Homogeneous. The current count is $n+(C-(1-t)p)/f$, with
\[
        g_P=n+O(1+p),\qquad
        (\partial_{\log x_1}\log P_f)\ge m-p f\ge a^{2-o(1)} .
\]
These follow since a suffix monomial contains at most $p$ sites of degree $f$. By the conditional geometric upper bound in Homogeneous, $y_1=\min(f,x_1/(1-x_1))\ge a^{1-o(1)}$. If $z\ge1/2$, summing the first axis alone then gives $M\ge a^{1-o(1)}$. If $z<1/2$, use $g_P\le M/(1-z)$. In either case $M\le g_P\le a^{1+o(1)}$ uniformly.

Consequently [Sites, (4)](Sites.md) applies along the path. For $i>0$, using the lower and upper slope bounds of Homogeneous and the nonnegative new slopes,
\[
 l_i=a^{1+o(1)}y_i,\qquad
   l_i=B x_i+O(M x_i^2+p a^{o(1)} x_i)\quad(x_i\le1/2),\qquad
                       B=z h_{f-1}(x).                             \tag{2}
\]
The sparse estimate is (7) of Homogeneous plus the derivative of $t\log K_{\nu,f}$. The count bound keeps $z$ away from one for each input by the pure unit mode, and $z\ge M/h_f(1,\ldots,1)$ keeps it away from zero. The radii are bounded below by inverse powers by (2). These bounds permit continuation to one by compactness for each input. This proves (1).

Every suffix cross center $B x_i$ is separated from $\nu_1$ as in [Dual, (3)](../short-suffix/Dual.md). For $x_i\le a^{-\epsilon}$ use (2), $p/M\le a^{-2\epsilon}$ eventually, and the split. Otherwise $B x_i\gg U$ by a power. Also
\[
                         K_{\nu,f}(z,x)\ge1                         \tag{3}
\]
eventually. For $p>0$ use (2) of Sites, $D_\nu\ge1/p!$, $B\sim M$ and $M/p\ge a^{2\epsilon}$. For $p=0$ use the empty coefficient.

## 2. Regular coefficient estimates

Take the target $(n,f)=(b,a)$. Suppose $(1-z)^{-1}=a^{o(1)}$ and fix $0<\tau\le\min(1/500,\epsilon/100)$. Put $q=b-a$. We claim
\[
 \begin{aligned}
 T &\ge z^{-b}x^{-\alpha} Q_a(z,x)\exp(-a^{o(1)}),\\
 S/T &= (1+O(a^{-\tau/100}))z^q P_b(z,x)/P_a(z,x)
                         &&(q\le a^{\tau/8}).                      \tag{4}
 \end{aligned}
\]
All products on the right use retained radii. Here $x^{-\alpha}=\prod_{i=0}^d x_i^{-\alpha_{i+1}}$.

Indeed the split extraction [Extraction, (8)](../short-suffix/Extraction.md) uses powers $Z^n X^l$ and numerator
\[
   \Delta(X) Q_f(Z,X)\,
     \frac{[s_\nu(Y)]\prod_{i,j}(1-Y_j/X_i)\mathcal K_f}{K_{\nu,f}(Z,X)} .
\]
We use this quotient locally, interpreting the expression globally before division. By (5) of Sites the quotient is
\[
               (1+O(a^{-\tau/5})) r_\nu(B x)                        \tag{5}
\]
on the chart from Section 4 of [Homogeneous](../quadratic-scale/Homogeneous.md). All retained slopes exceed $a^\tau$, the change in each spatial letter is relatively $O(a^{-3\tau/8+o(1)})$, and the same bound for $B$ follows from its first moments as in [the previous regular estimate](../short-suffix/Regular.md). For the nearby source the real $B$ changes by $O(qd/a)$ relatively. The step estimate [Stability, (2)](Stability.md) gives
\[
               \log(K_{\nu,b}/K_{\nu,a})=O(q p a^{-1+o(1)})
\]
on that same chart, which is $O(a^{-\tau})$ for these $q$. In particular the potentially large variation of $K_{\nu,a}$ itself is in the exponent.

Use Sections 2–4 of [the homogeneous coefficient proof](../quadratic-scale/Coefficient.md) with the following specifications. The angle section is for the retained letters with no fixed smaller variables. The numerator is exactly of the required homogeneity since $Q_f$ transforms with $t^{-p}$ and the quotient in (5) has weight zero. The target exponent is $\log Q_a$ everywhere in the local integral, including its moving gradient. Thus the count residual is $b+C/a-n$. Its Hessian has the same null direction as that of $\log P_a$ and obeys the same bounds on the section by (4) of Sites. The upper bound for its scaled third derivatives is $a^{-\tau/2+o(1)}$ by Sites and (6) of Homogeneous. For the nearby source insert the pure log ratio of (7) in the coefficient proof and the additional log ratio just bounded. The retained amplitude (5) is holomorphic and symmetric, including at coalescing zeroth and first letters. Thus the cluster division there gives the common Gaussian factor and a relative error $O(a^{-\tau/100})$ on the local integral. The unperturbed Vandermonde is at least $\exp(-a^{o(1)})$ by distinct slopes and the derivative bounds, as in that proof. On the complement, (6) of Sites leaves just a log cost $a^{o(1)}$ after taking out the real site factor. The pure loss (5) of Homogeneous is at least $a^{\tau/12-o(1)}$ there. This proves (4).

## 3. Source upper bound

At any target satisfying (1), including near the pole, for $0<z_S<1$ we have
\[
  S\le z_S^{-a} x^{-\alpha} P_b(z_S,x) K_{\nu,a}(z,x)
       \exp\{p\log^+(z_S/z)+q p a^{-1+o(1)}\}.                      \tag{6}
\]
Indeed by the branching term retaining the top rows, $z_S^a x^\alpha S\le Q_b(z_S,x)$. Use positivity and the count degree of $K_{\nu,b}$ to change to $z$, then (2) of Stability over the $q$ steps. Here $\log^+ t=\max(0,\log t)$. This uses no estimate of the absolute change in the site log relative to the linear model.

