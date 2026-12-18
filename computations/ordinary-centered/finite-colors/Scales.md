# Comparing two finite mode products at a dominant row

Local research draft, 15 December 2026. The methods here adapt the separation of one long coordinate and the treatment of a varying number of parts in [Xuyang Peng, Section 7](https://hexagonmath.org/pdf/2612.01518v1#page=16). There are two alphabets with opposite signs in the degree bound. We need a relative estimate for adding deficit letters. We do not use a sign estimate for a difference of two nearly equal positive-alphabet coefficients.

## 1. Labels and claims

Use $a\to\infty$, fixed $r\ge1,l\ge0,q\ge1$, $b=a+q$, $0<c=o(a)$ even, $d=a-c$ and
\[
       \lambda=(c+\alpha_1,\ldots,c+\alpha_r,c^{a-r-l},
                                     c-\beta_l,\ldots,c-\beta_1)
                        \vdash ab .
\]
The two lists are weakly decreasing and nonnegative, $\beta_1\le c$ when present. Put $\mu=(\alpha_2,\ldots,\alpha_r)$, $\gamma=(c^q,\beta)$,
\[
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
             B=\prod_i(1+\mu_i/a).
\]
Use $p=(\mu,\gamma)$ and $N=\prod_i R_i$ where $R_i=1+p_i/N$, as in [the free product comparison](../free-deficits/Comparison.md). Suppose
\[
        N=O(a),\qquad  m=\mu_1=o(a^2),\qquad
        A=1+m/N,\quad H=a/A\to\infty,\quad H=O(\log a).               \tag{1}
\]
Here $\mu$ is nonempty. Then $A,N=a^{1+o(1)}$, $D=N/A=O(H)$ and all scales outside the first are $O(H)$. In this note we require $c=o(N)$, so all deficits are small.

**Claim.** Under (1), $T$ is eventually positive and $S/T\to0$. At bounded $c$, along subsequences with limiting data as specified below, both are positive and
\[
          \frac{T}{S}\sim z_*^{-q}(N C_*)^{qc}
                  \frac{f^\gamma/|\gamma|!}{f^\beta/|\beta|!} .     \tag{2}
\]
Here $f^\eta$ counts standard tableaux including $f^\varnothing=1$. In particular $z_*=1$ if $B=o(a)$.

### Consequence for all $B=o(a)$

At positive even $c$, $B=o(a)$ is equivalent to $N=o(a)$. In particular $m=o(a^2)$, and $A\le N=o(a)$. At bounded $N$ use [the stable slice comparison](../free-deficits/Slice.md). Otherwise take $N\to\infty$ and pass to limits of $c/N$. For positive or infinite limit use [the reserved sites argument, Section 3](../free-deficits/Comparison.md). For zero limit the largest scale is either $A$ or $1+o(1)$, taking $A=1$ if $\mu$ is empty. If $H/\log a\to\infty$, use [the two cutoff bounds, Sections 1–2](../free-deficits/Comparison.md). On remaining subsequences one can assume (1). This gives $S\le T$ eventually at **every** $B=o(a)$, and $S/T\to0$ with $T>0$ if $N\to\infty$. The odd case has eventual vanishing of $S$ by the distinct-mode argument there. The $c=0$ fixed-height case follows separately from [Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1).

## 2. Products and scales

By [the slice formula](../free-deficits/Slice.md) use site number $n$ and cap $f$ respectively equal to $(b,d)$ for the target and $(a,d+q)$ for the source. The prescribed spatial exponents are $(\mu,\eta)$ with $\eta=\gamma$ or $\beta$, on variables $V=(U,Y)$ in the two alphabets. The first positive letter of the unsliced problem has already been set to one. Write $x=U_1$ for the letter of exponent $m$. Including the empty mode, use the product
\[
          \mathcal G_f(z,V)=
           \prod_{\substack{u,v\ge0\\ |u|-|v|\le f}}
                      (1-z U^uY^v)^{-1}.
\]
Extract $[z^n V^{(\mu,\eta)}]$ after multiplication by
\[
       \mathcal D=\prod_i(1-U_i)\prod_j(1-Y_j)
                \prod_{i,j}(1-U_iY_j)
                \prod_{i<i'}(1-U_{i'}/U_i)
                \prod_{j<j'}(1-Y_{j'}/Y_j).                         \tag{3}
\]
All products are of ordinary geometric factors. For $z=1$ remove the empty mode before evaluating an infinite product. We extract the complete target, and use the same radii on shared letters for the source.

Take subsequences with all $h_i=\lim 1/R_i$, ratios of scales, ratios of parts, $\rho=\lim N/a$ and $H/\log a$ convergent in extended ranges. Require $H\asymp\log a$ or $H=o(\log a)$. A main index has $h_i<1$. Set $V_i=e^{w_i/R_i}$, $w_i<0$ there, and $w_1=-u_0$ with $u_0>0$. When referring to finite tilts below, $u_0$ varies in a compact positive interval. All main indices are positive letters. With the measures of [Free, Section 1](../free-deficits/Free.md) put
\[
   \Psi_z(w)=\int -\log(1-z e^{w\cdot t})\,d\nu(t),\quad
             \zeta_i=1-h_i\quad(i\ {\rm main}).
\]
For $0<z\le1$ let $w(z)$ be the unique solution to $\nabla_w\Psi_z=\zeta$. For $z<1$ set $v(z)=\partial_{\log z}\Psi_z(w(z))$, taking the partial derivative before inserting $w(z)$. Use $v(1)=\lim_{z\uparrow1}v(z)$, possibly infinite.

The convexity and existence arguments in Free apply at each $z$. The spatial solutions converge to $w(1)$ as $z\uparrow1$ by the logarithmic domination there and nonsingularity. The joint Hessian in $\log z,w$ at $z<1$ is positive definite by affine spanning. Thus $v$ is strictly increasing by the Schur complement. It tends to zero as $z\downarrow0$. Indeed in the continuous first direction integration by parts gives $\Psi_z=-w_1\partial_{w_1}\Psi_z=-w_1$ at the solution. The minimum of $\Psi_z-w\cdot\zeta$ tends to zero by first testing fixed negative $w$ near zero and then sending $z$ to zero. Since $\partial_{\log z}\Psi_z\le\Psi_z/(1-z)$ the assertion follows. At one continuous index with all others discrete, $v(1)=\infty$ by the slice with the others zero. With at least two continuous indices it is finite, by integrability of $1/\sum t_i$ at zero on the continuous axes. These statements also give the one-sided limit using domination or restriction to bounded sets.

If $\rho>0$ and $\rho v(1)>1$, choose $z_*\in(0,1)$ by $\rho v(z_*)=1$. In all other cases set $z_*=1$. Define
\[
                 C_*= z_*\int e^{w(z_*)\cdot t}\,d\nu(t)>0.         \tag{4}
\]

## 3. Active and small variables

Pass to limits of $\log(1+p_i)/\log a$. Outside the main indices, keep indices of strictly positive limiting log order as active small letters. For each such index $p_i$ tends to infinity at least as fast as a fixed positive power of $a$ and $p_i=o(N)$. Group by comparable $p_i$ within each alphabet with group maximum $B_g$. Use $V_i=(B_g/N)e^{t_i}$ in these groups. Call all main and active small letters active. The final group in each alphabet has total size $a^{o(1)}$, with the convention that it may be zero. Denote these two final partitions by $\omega_U,\omega_Y$ and the variables by $W$. Set $W=0$ when solving the critical equations. Their extraction is detailed in [Inversion](Inversion.md).

Use the centered shifts $\rho_i^{(g)}=(|g|+1-2i)/2$ with local indices in each active group. Main groups use common scales $R$ for comparable $R_i$, equal to one if bounded and otherwise to the largest in the group. Adjust the tilt by $R/R_i$. Across different groups keep the unshifted Weyl factors. In a main equation the linear term is $(p_i+\rho_i^{(g)})/R$, in an active small equation it is $p_i+\rho_i^{(g)}$. Use the original $R_i$ when writing limiting equations, undoing this bounded change of variables. Define $L_i=N$ on main letters and $L_i=B_g$ on active small letters. In every occurrence of the phrase spatial solution, gradient rows are divided by $L_i$.

For the raw log product without the empty mode, derivatives in spatial main parameters after division by $N$ converge on a small fixed complex neighborhood at any $z\to z'\in(0,1]$ real to the derivatives of $\Psi_{z'}$. This holds also with ordinary small variables in a fixed polydisc, with first derivative $z'\int e^{w\cdot t}\,d\nu$ at zero. Indeed the cap on a mode discards only terms of scaled length $\gtrsim H$, so exponential tails suffice, and the singularity at the origin is controlled as in Free. A derivative in an active small log variable supplies its radius. Thus at fixed $z$ the limiting normalized gradient system is triangular with main equations above and extra equations $C(z)e^{t_i}=\lim p_i/B_g$, where $C(z)$ is (4) at $z$ and $w(z)$. All diagonal blocks are invertible. These facts give finite spatial solutions near the limiting points uniformly for real $z$ in compact subintervals of $(0,1]$. They also give strict positive bounds above and below for the spatial Hessian in displacements scaled by $L_i^{-1/2}$, since off-diagonal entries involving a small index vanish after scaling.

Two elementary bounds will be used repeatedly.

1. A mode using a letter other than $x$ is called colored. The derivative in $\xi=\log z$ of the colored log product is $O(N)$ even up to $z=1$. At $z\to1$ it divided by $N$ converges to the integral for $v(1)$ with the all-zero color slice deleted, evaluated at the limiting tilts. To justify this let $R'$ be the largest scale after $A$, bounded by $O(\log a)$. For $0<t\le1$, the number of colored modes of scaled length at most $t$ is at most $C(tR'+t^2N)$ by partitioning by positive indices. Such lengths are at least $1/R'$. Dyadic summation gives a contribution $O(R'\log(2R')+\delta N)$ at lengths below $\delta$. Away from zero use Riemann summation, subtracting the zero color, whose measure is zero if another continuous index occurs. Active small letters give $o(N)$. The argument extends to local complex spatial tilts by the same bounds on moduli and yields derivative convergence there. Further fixed $\xi$ derivatives cost at most powers of $\log a$ after normalization, also for $|\xi|\le c_0/\log a$ for small $c_0$. If no letter besides $x$ is active the colored sum at $W=0$ is zero.
2. Adding $q$ to $f$ changes the log product by $o(1)$ uniformly on the spatial neighborhoods, including small ordinary variables and $|z|\le1$. For each specified difference $|u|-|v|$ the first exponent is determined by the other coordinates. The scaled length is at least a constant times $H$. Reserve half the exponential decay and sum over the other indices to bound the change by $C q D e^{-c_1H}=o(1)$. The same estimate applies to the colored product, with fixed derivatives on smaller domains. At $H\asymp\log a$ it saves a fixed power of $a$.

The two cases of the count constraint are proved in [Sites](Sites.md) and [Inversion](Inversion.md). [Conclusion](Conclusion.md) deduces (2) and the general comparison.

