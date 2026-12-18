# A discrete estimate for the allocation of degrees

Use the notation of [Allocation](Allocation.md). The number $t\ge2$ is fixed. Throughout the next arguments $H=\log b$, $Q=H^B$ for a fixed $B\ge1$, and $n\le b$ is the number of sites of common degree $a\le b$. All limits are for sufficiently large $b$ with $t,B$ fixed. Let
\[
        \lambda=(\alpha_1,\ldots,\alpha_t,\tau)\vdash na,
         \quad r=n-t,\quad \xi=|\tau|/r,\quad
         x=v_r(\tau),\quad \sigma=\sqrt{x},\quad F\ge B_r(\tau),
         \quad w=x/F^2\ge Q^{4000}.
\]
Use $r$ tail parts including trailing zeros. Assume $\ell(\lambda)\le n$. We allow a width upper bound and use the true variance in all formulas. In particular $r\ge c w$ by the elementary spread estimate, $\sigma\ge Q^{2000}$ and $\sigma\le C b^2$. Put $j_0=\lceil r/Q^{40}\rceil$.

## 1. The underlying chain

In the ordinary dimension chain of the tail let $\tau^{(j)}$ be the current row at rank $j$, with mean $\xi_j$ and variance parameter $x_j$. Let the variance window be
\[
                        |x_j-x|\le Q^{-500}x .
\]
Up to rank $j_0$, the ordinary probability of any exit is at most
\[
                       2b\exp(-c r w/Q^{1120}).                     \tag{1}
\]
Indeed the proof of [Tilt, (3)](Tilt.md) uses here a width bound $C rF/j$, a Lipschitz constant $C r F/j^2$ for the variance after one step and a sum of stopped quadratic moment coefficients at most $C x F^2 Q^{120}/r$ by summing $j^{-4}$. The permitted moment parameter has modulus up to $c r/(F^2 Q^{120})$. Use $c_0r/(F^2Q^{620})$ with both signs.

At a current row inside the window, let $d$ be the next removal degree and set
\[
                     Y=(d-\xi_j)/\sigma,\qquad z=(a-\xi_j)/\sigma.
\]
We also allow $d$ to be sampled from any one interlacing child of the row, still centering at $\xi_j$. In either case at $|Y|\le Q$ every lattice probability equals
\[
                   \sigma^{-1}\varphi(Y)(1+O(Q^{-450})).           \tag{2}
\]
For $|Y|>Q$ the tail expectation of $e^{C_t|Y|}(1+|Y|)^{C_t}$ is at most $e^{-cQ^2}$ for any fixed $C_t$ and sufficiently large $b$, by [Chain, (2)](../balanced-flags/Chain.md) applied in standardized units at a small constant times $Q$.

Here are details of (2). The rank of each test row is at least $c Q^{3960}$ and its true variance divided by squared width is at least $c Q^{3920}$. A child shifts the mean in $\sigma$ units by $O(Q^{-1960})$ and variance in $x$ units by $O(Q^{-3920})$ by interlacing and [Window, Section 2](Window.md). In the recurrence of [Levels, Section 1](Levels.md) take the exceptional threshold $Q^{-600}$ for the normalized variance increment. By [Transfer, (3)](Transfer.md) this has probability at most $2e^{-c Q^{2720}}$. On deviations up to $2Q$ in the test row's standard deviation units the normalized cross term is $1+O(Q^{-600})$ off the exception. On it the bound by the rank suffices. The same iteration and normalization as in [Tilt, Section 2](Tilt.md) give logarithmic error $O(Q^{-600}(1+Q^2)+Q^3/\sqrt{x})$ plus a mesh error $O(1/\sigma)$, with additive errors negligible even divided by a central Gaussian atom at $2Q$. Switching to $\xi_j,\sigma$ costs $O(Q^2 Q^{-500}+Q Q^{-1960})$. These calculations use the variance and width, with no upper bound on the mean relative to the current rank.

## 2. The one-step sum

Let $z\ge0$ and $0=h_1\le\cdots\le h_t\le tQ$. Sum over all nonnegative integral allocations $p_i$ with $\sum_i p_i=a-d$, writing $U_i=p_i/\sigma$. Use the positive measure
\[
 \mathcal L(\psi)=
  \mathbb E_d\,\sigma^{-(t-1)}
     \sum_{p} \psi(Y,U)
      \exp\{\beta(z)Y-\sum_i h_i U_i-f(z)\}.                        \tag{3}
\]
An empty sum is zero. Use the extension (4) of Allocation and the scales $L_i^+$ there. Uniformly, including the child tests in Section 1,
\[
 \begin{array}{ll}
     \mathcal L(1)\le1+C_t Q^{-350} & (z\ge0),\\
     |\mathcal L(1)-1|+|\mathcal L(Y)|+
        \displaystyle\sum_{i=1}^t
           |\mathcal L(U_i)-m_i(z)|/L_i^+\le C_t Q^{-350}
                  & (z\ge Q^{-2}).
 \end{array}                                                       \tag{4}
\]
Here $m_i(z)$ denotes the continuous tilted mean with the fixed $h$. In the second range one also has
\[
         \mathcal L\left(\exp\{c_t Q^{-2}(|Y|+\sum_i U_i/L_i^+)\}\right)
                               \le C_t .                           \tag{5}
\]

To justify (4), set $\Delta=1/\sigma$ and $L_i=L_i^+$. The sum is a rectangular lattice in $y,u_2,\ldots,u_t$ restricted by $u_i\ge0$ and $u_1=z-y-\sum_{i\ge2}u_i\ge0$. The $y$ lattice may be translated. In the integral the density after (2) is
\[
             \varphi(y)\exp\{\beta y-\sum h_i u_i-f(z)\}.
\]
First restrict to $|y|\le Q$. Each independent coordinate lies in $[0,z+Q]$. For $L_i=z_+$ this has length at most $C Q^3 L_i$, but we will use the more precise polynomial envelope below to avoid a loss growing with $t$.

For $z\ge Q^{-2}$ and $z<1$, we have $\beta z\ge c_t>0$. Indeed at fixed $\beta$ the increasing factor $J(z-y)$ shifts the mean of $y$ downward relative to a tilted normal conditioned on $y\le z$, by the covariance inequality for oppositely monotone functions of a scalar variable. Thus $\beta\ge\beta_1(z)$ for the single cutoff of [Small-gap](Small-gap.md). For completeness, the density of $c$ in that one-cutoff law is proportional to $e^{-(\beta_1-z)c-c^2/2}$ with mean $z$. If $z$ tends to zero then $\beta_1-z$ tends to infinity and scaling $c$ by $\beta_1-z$ gives mean tending to one by dominated convergence. Continuity gives the claim on the rest of $(0,1]$. The extension uses the same bound at $z_*$.

Write $l_+=\min(1,z_+)$. For $y\le z$ the integral or mesh sum in each independent coordinate of $e^{-h_i u_i/2}$ on the indicated simplex, bounded by its containing box, is at most
\[
                     C L_i(1+|y|/l_+).
\]
This follows by the geometric sum if $L_i=1/h_i$ and by interval length otherwise, using $\Delta\ll Q^{-2}$. Factors $u_i/L_i$, or any fixed powers of them, are handled by taking another half of the exponential if $L_i=1/h_i$, and otherwise by $1+|y|/l_+$. The same polynomial bound works for $u_1/L_1$. After normalization by (4) of Allocation the remaining $y$ integral or mesh sum is bounded by integrating or summing a fixed polynomial in $1+|y|/l_+$ against $C_t l_+^{-1}\varphi(y)e^{\beta y}\mathbf1_{y\le z}$. This is uniformly bounded by the preceding lower bound on $\beta z_+$ when $z_+<1$, and by Gaussian decay otherwise. A small exponential in (5) is allowed by the same argument, using $Q^{-2}/l_+\le1$. On the exceptional region $|Y|>Q$, even the cruder bound by a fixed power of $Q$ times $e^{C_t|Y|}(1+|Y|)^{C_t}$ suffices by Section 1. This proves (5) and bounds the error from replacing the mesh probabilities by (2).

To compare the central mesh and integral, attach a half-open cube of side $\Delta$ in the positive coordinate directions to each mesh point. In cubes within $|y|\le Q+1$ the log density changes by at most $C_t Q^2\Delta$, and each linear test $Y,U_i/L_i$ changes by at most that much. The nonnegative orthant boundaries for $i\ge2$ are aligned. The two end strips at $|y|=Q$ are negligible. The remaining discrepancy is within $|z-y-\sum_{i\ge2}u_i|\le t\Delta$. At fixed $y,u_3,\ldots,u_t$ integrate or sum in $u_2$ over length at most $2t\Delta$ plus one mesh step. The preceding box bound for this coordinate can then be replaced by $C_t\Delta$ (including any fixed power of $u_2/L_2$ at cost of a polynomial in $1+|y|/l_+$). The resulting loss relative to the envelope is $O_t(\Delta/L_2)=O_t(Q^2\Delta)$. These bounds also hold on the enlarged simplex with that boundary strip included. This gives (4) by (1) and (4) of Allocation and the prescribed continuous mean identities.

