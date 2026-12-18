# Keeping the full class sums in the critical values

Local research draft, 15 December 2026. Take [the separated upper scales](../intermediate-rows/Contour.md) with $1\le h<r$ as in [Extension](../volume-gain/Extension.md). The new assumptions are
\[
            \beta_1=O(n),\quad P=o(\sqrt n),\qquad B/n\to\infty.    \tag{1}
\]
In particular $r$ is fixed, $n\asymp d$, $\ell(\beta)\le N=n-r$, $m=|\beta|$, $\mu=m/n$, $D=d-\mu\asymp n$, $A_i$ are the intermediate scales, $B=D^{h-1}\prod_{i>h} A_i/(h-1)!$, $P=\max_{i>h} n/A_i$, $\omega=n^2/B=o(n)$. Write $w_*$ for the real finite critical point from Contour and $X_i=e^{w_i/d_i}$ where $d_i=D$ or $A_i$. All local analytic bounds below hold on a fixed complex neighborhood of the limiting real tilt in the gauge $E$. For comparisons the same class sum bounds hold along any fixed compact real region of that gauge satisfying $w_i<0$ on intermediate coordinates, on shrinking its complex neighborhood. Constants may depend on that region. Write $H,H_l$ for the upper contour integrals at $X,X^l$.

## 1. Central logarithms

Let $u_1=1$ and $|u_l|\le C^l B^{1-l}$ for $l\ge2$. Use
\[
                 Y_I=\sum_{\pi\in S_I}\pi\prod_c u_{|c|}
\]
on an index set $I$ of size $j\le n$. By the ratio proof of [Trace, Section 1](../signed-integral/Trace.md) the central logarithm obeys
\[
       \|\log Y_I\|_1\le C' j^2/B,\qquad
       \|\log Y_I-\log Y_{I\setminus i}\|_1\le C' j/B.            \tag{2}
\]
Here the norm is the sum of absolute group algebra coefficients, dominating every unitary operator norm. For precision, take the sum of log ratios along a chain, with each ratio within $O(j/B)=o(1)$ of the identity. This is independent of the chain. Indeed scale all nontrivial cycle weights simultaneously by a complex scalar of modulus at most two. Near zero each sum is the analytic logarithm of the same central element near one, since the subgroups are nested and their central elements commute. Continue analytically to scalar one. This also proves centrality, holomorphic dependence, and self-adjointness at real parameters. Taking a chain ending at $i$ gives the difference in (2). No truncation of the logarithm to its transposition term is made.

If a parameter varies continuously and the derivatives of $u_l$ are bounded by $C^l B^{1-l}L$, then the derivative of $\log Y_I$ has norm at most $C' j^2 L/B$. Indeed vary the weights linearly in their derivative direction on a complex disk of radius $1/L$ and apply Cauchy to (2) with enlarged constants. This also applies to a Lipschitz path by integration, or to a difference of two weight lists by linear interpolation.

## 2. A bounded extension to all weights

On $V=\mathbf S_\beta(\mathbb C^N)$ let $V_K$ be the weight space at content $K$. Its stabilizer is the product of the symmetric groups on $I_k=\{i:K_i=k\}$. Use $a_0=L(y)$ and the centered factors from [Integral, (3)](../signed-integral/Integral.md). For $|k-\mu|\le 2\epsilon_0 n$ define
\[
       p_k=H^{-1}e^{-a_0(k-\mu)} h_{d-k}(X),\qquad
       u_l(k)=\chi(|k-\mu|/n)\frac{h_{d-k}(X^l)}{h_{d-k}(X)^l}
                                                          \quad(l\ge2). \tag{3}
\]
Here $\chi$ is one on $[0,\epsilon_0]$, zero on $[2\epsilon_0,\infty)$ and linearly interpolated between. Put $u_l(k)=0$ outside the displayed range. Choose the fixed $\epsilon_0$ small enough that $k<d$ in this range and $|p_k-1|\le C |k-\mu|^2/n^2\le1/8$ by centering and the absolute contour moment [Contour, (5)](../intermediate-rows/Contour.md). This can also be done uniformly on the compact real regions above. These weights satisfy the estimates of Section 1. Indeed $h_{d-k}(X)$ has modulus at least $c B$ and the numerators are bounded by $C^l B$ by summing over the intermediate letters geometrically. On $|k-\mu|\le\epsilon_0 n$ the weights are exactly $g_l(k)/p_k^l$ since the exponential factors cancel.

Use the group algebra logarithm of Section 1 on each group $I_k$ with these weights. Put
\[
                    L_K(w)=\sum_k\log Y_{I_k}(w).
\]
This is a central analytic element of norm $O(\omega)$, real self-adjoint on real parameters. The cutoff simply extends the definition to weights that will contribute negligibly. Decompose $V_K$ into isotypic components for the finite stabilizer. Use $\rho$ to index those present, $d_{K,\rho}$ for their dimensions and $\ell_{K,\rho}(w)$ for the scalar eigenvalues of $L_K(w)$ there. The components are independent of $w$. Each $\ell$ and all its fixed-order derivatives are $O(\omega)$ on smaller complex neighborhoods, by holomorphy and (2). These functions are symmetric in the upper letters within each scale group.

## 3. A separate critical point for each component

Set $b_i=\alpha_i+r-i-\mu$ and put
\[
      f(w)=n\log H(w)-\sum_i b_i w_i/d_i,\qquad
      F_{K,\rho}(w)= f(w)+\ell_{K,\rho}(w).
\]
Choose a small fixed closed ball $\mathcal D$ in the real gauge about the limiting critical point, with the complex neighborhoods above somewhat larger. On this ball $f''/n$ is bounded above and below by positive constants by Contour. Since $\omega=o(n)$, the perturbed Hessians have the same property and all the minima on $\mathcal D$ occur in its interior. Indeed $w_*$ tends to its center and $f$ on the boundary exceeds its minimum by $c n$. The unique minimizer $w_{K,\rho}$ differs from $w_*$ by $O(\omega/n)=o(1)$ uniformly, by the gradient bound and strict convexity.

Define a positive operator and its total trace by
\[
       W|_{V_{K,\rho}}=\exp\big(\min_{\mathcal D} F_{K,\rho}\big) I,
                  \qquad \mathcal Z=\operatorname{Tr}_V W .        \tag{4}
\]
Here $V_{K,\rho}$ denotes the isotypic component. The weight law of $W$ is permutation invariant since all groups of letters and the associated operators are transported under relabeling. Also
\[
            e^{-C\omega}\le W e^{-f(w_*)}\le e^{C\omega}
\]
in operator order with scalar multiples of the identity understood.

**Removal of two letters.** For each $i\ne j$ in the lower alphabet replace every $I_k$ by $I_k\setminus\{i,j\}$ in $L_K$, leaving all scale parameters and the dimension of $V$ fixed. The reduced $L^{ij}(w)$ commutes with $E_{ij},E_{ji}$ on the sum of the weight spaces. All permutations remaining avoid these letters, and their membership in a group and each associated weight depend only on contents outside the pair. The reduced operators for different real $w$ commute with one another on every block by centrality in the reduced group algebra. They commute also with the original $L_K$ by centrality of the latter. Their difference from $L_K(w)$ has norm $\le C n/B$ uniformly by (2).

Define $W^{ij}$ by (4) on the simultaneous reduced eigenspaces, using the reduced eigenvalue functions. A transfer intertwining the reduced family for all real $w$ also intertwines these scalar minima, since it preserves each joint eigenvalue function. Thus $W^{ij}$ commutes with both transfers. On common eigenvectors of the full and reduced families the logarithms of the two weights differ by at most $C n/B$, since the same bound holds before taking minima. This is condition (1) of [Transfer](Transfer.md) with $\epsilon=o(1)$. Consequently the product and probability estimates there hold for $W$.

## 4. Size of the alternant

At each $w_{K,\rho}$ the alternant $\Delta(e^{w_i/d_i})$ has positive ratio bounded above and below to its value at $w_*$. For two coordinates within a group interchange them in the critical equation
\[
        \nabla_E(\log H+\ell_{K,\rho}/n)
                                =\operatorname{proj}_E(b_i/(n d_i)) .
\]
The left side has the same permutation symmetry as in Contour (7). The Hessian bounds on the segment to the transposed point still hold. For ties of the limiting parameters the segment is in the small neighborhood. For unequal limiting parameters the difference is already separated. This gives $w_i-w_j\asymp(b_i-b_j)/(n d_i)$ within each group at the new point, with the same positive sign as at $w_*$. Between groups the earlier positive limits of $(X_i-X_j)d_j$ persist by $w_{K,\rho}-w_*=o(1)$. This proves the assertion.
