# Singular count with the suffix included in the mean

Work in [the homogeneous setting](Homogeneous.md) under the restrictions of [Reduction](Reduction.md). For legal labels along the paths write
\[
   M_{n,f}=[s_{(nf-m-|\beta|-p,m,\beta,\nu)}]h_n[h_f],
  \quad \ell(\beta)=d-1,\quad k=\beta_1,\quad p=|\nu| .
\]
Take the retained saddle $(z,1,u,v)$ of $Q_f$ at $(n,f)$, with $a\le n,f\le b$, and assume $1-z\le a^{-\eta}$, $0<\eta\le1/10$ fixed. Write $w=-a\log u$, $\pi=w/a$ and
\[
       C_0(v)=\prod_i(1-v_i)^{-1},\qquad
             C_+(v)=\prod_{\gamma\ne0}(1-v^\gamma)^{-1}.
\]
Then
\[
        M_{n,f}\ge z^{-n}u^{-m}v^{-\beta} Q_f(z,1,u,v)
                              \exp(-a^{o(1)}) .                    \tag{1}
\]
If $w\ge c\log a$ with fixed $c>0$, there is $\gamma_0>0$ fixed such that
\[
 \begin{aligned}
 \frac{M_{n+1,f}-M_{n,f}}{M_{n,f}}
        &=u^{n+1} C_+(v)(1+O(a^{-\gamma_0})),\\
 \frac{M_{n,f+1}-M_{n,f}}{M_{n,f}}
        &=u^{f+1} C_0(v)(1+O(a^{-\gamma_0})).
 \end{aligned}                                                       \tag{2}
\]
The proof below specifies all changes to [the preceding pole argument](../short-suffix/Pole.md) and [conditional integration](../polynomial-height/Conditional.md). In this note use $U$ for the axis variable, $X$ for retained secondary variables, $Y$ for the suffix, and $W^*=(1,U,X)$.

## 1. Count and axis

Write $P_f=D_f H_f$ as in [Axis](../polynomial-height/Axis.md) with $D_f=\prod_{i=0}^f(1-Z U^i)^{-1}$ the pure binary product and $H_f$ the product on the retained letters using at least one of $X$. Put
\[
          H_*=H_f K_{\nu,f},\qquad g=n+C/f,\quad
        J=\partial_{\log z}\log H_*(z,u,v),\quad L=g-J .
\]
Here $C=\binom{d+1}2$. The exact decomposition, with $\ell_i=\beta_i+d-1-i$, is
\[
  M_{n,f}=[U^m X^\ell]\Delta(X)
       \sum_{j=0}^n G_f(n-j;U)[Z^j]\{H_*\,\mathcal A\},             \tag{3}
\]
where
\[
 \begin{aligned}
 G_f(l;U)&=[Z^l]D_f,\qquad F=(1-U)\prod_i(1-X_i)(1-X_i/U),\\
 \mathcal A&=F
 \frac{[s_\nu(Y)]\prod_{i,j}(1-Y_i/W^*_j)\mathcal K_f}
       {K_{\nu,f}} .
 \end{aligned}
\]
Interpret $H_*\,\mathcal A$ before division outside the local chart. This is the same exact split as (3) of the preceding pole argument. The count $j$ includes all sites involving a suffix letter. For the site increment use the pure multiplier
\[
         U^{n-j+1}(1-U^f)/(1-U^{n-j+1})
\]
and include the $j=n+1$ term without a pure factor. For the degree increment insert $R_{f+1}-1$ inside the suffix extraction as in Section 4 of [Stability](Stability.md).

We have $L=\partial_{\log z}\log D_f$, $J,L=a^{1+o(1)}$ and
\[
             w=a^{o(1)},\quad v_1\ge a^{-o(1)},\quad
                C_0(v)=a^{o(1)},\qquad a^{-1-o(1)}\le1-z.
\]
For the spatial scales use (2) of Homogeneous and $M=a^{1+o(1)}$. The upper bound on $w$ follows from $y_1=a^{1+o(1)}$ in that notation. For its lower bound, $g\ge(f+1)zu^f/(1-zu^f)$ and $1-z\le a^{-\eta}$ imply $1-u^f\ge a^{-o(1)}$. The empty mode bounds $1-z$ below. The proof for $C_0$ is as in [Reduction, Section 3](Reduction.md). The axis terms and the terms containing just one occurrence of the first retained secondary letter give the lower bounds on $L,J$, respectively. Since $g=n+o(1)$ and $L$ is exactly the pure mean, all pure estimates (3)–(7) of Axis hold with $\pi$ here as the price there.

For $w\ge c\log a$, (8) of Axis applies to $\partial_{\log z}\log H_f$. The additional count derivative lies in $[0,p]$, so
\[
            \pi J=\log C_+(v)+O(a^{-\min(\eta,c,2\epsilon)+o(1)})   \tag{4}
\]
by $p\le a^{1-2\epsilon}$. In particular although the change in $J$ may exceed $\sqrt a$, its contribution to this exponent tends to zero with a power saving.

## 2. Local estimates and tails

Use $\tau=\min(\eta,c,\epsilon)/100$, omitting $c$ for (1) alone, and $e=\tau/1000$. The scales in the count, axis and retained secondary log directions are $\sqrt a,a^{3/2},\sqrt{a v_i}$. They agree up to subpower factors with the scales of [Sites](Sites.md), since $v_i/(1-v_i)\le a^{o(1)}$ and $y_1=a^{1+o(1)}$. The retained secondary slopes exceed $a^\tau$. On the chart of [Secondary](../polynomial-height/Secondary.md), Section 2, of scaled radius $a^{\tau/8}$, the scaled log Hessian of $H_*$ at the center has eigenvalues between $a^{-o(1)}$ and $a^{o(1)}$, and the scaled third derivatives on the chart have modulus at most $a^{-\tau/2+o(1)}$. These follow from Secondary for $H_f$ and (4) of Sites for the added log. No analytic log of $D_f$ on this count neighborhood is used.

The separation of the real cross centers was proved in Homogeneous. Their relative changes are at most $a^{-3\tau/8+o(1)}$ in the chart by the first moments of $h_{f-1}$ and the spatial scales. For $F$ the same conclusion uses $1-u=a^{-1+o(1)}$ and $1-v_1/u\ge a^{-o(1)}$. Thus by (5) of Sites
\[
  \mathcal A=\mathcal A_0(1+O(a^{-\tau/5})),\qquad
    \mathcal A_0=F(u,v)\,r_\nu(B(1,u,v))>0,\qquad
                 |\log\mathcal A_0|\le a^{o(1)}
\]
with $B=z h_{f-1}(1,u,v)$ multiplying the displayed list. For the cap increment the amplitude gains $u^{f+1} C_0(v)(1+O(a^{-\tau/5}))$ by [Stability, (3)](Stability.md) and [Factorization, (8)](Factorization.md).

For the window $|j-J|\le a^{1/2+e}$ the left endpoint is positive and the right endpoint is less than $n$ eventually. The center here is the **total** $J$. At real log count tilts $h=\pm a^{-1/2+e/2}$, the sum of the absolute count coefficients at these weights of the series $H_*\mathcal A$ on the spatial torus is bounded by
\[
               H_*(z,u,v)\exp(Jh+O(a^{e+o(1)})).
\]
Indeed apply the graded bound (6) of Sites at the tilted radii, with the pure retained secondary product at its real tilted value. The tilted first-power mass changes only by the tilt factor, so the separation and size hypotheses persist. Taylor's theorem on the real tilt uses $\partial_{\log z}^2\log H_*\le a^{1+o(1)}$ by Secondary and Sites. For the cap increment include $u^{f+1}$ by Stability. Outside the window the resulting saving is at least $a^{3e/2}/2$ in log, including for $j=n+1$. All pure factors and the site multiplier, after removal of the predicted power and real normalization, cost at most $\exp(a^{o(1)})$ by (5)–(6) of Axis and $n\pi=a^{o(1)}$ as in [Conditional, Section 2](../polynomial-height/Conditional.md).

On the window, outside the box of scaled radius $R=a^{\tau/24}$ defined using retained secondary clusters in Conditional, use (6) of Sites on the original torus. The pure $H_f$ factor provides the loss at least $R^2 a^{-o(1)}$ in log from (1) of Secondary. Here we use a pointwise angular bound on the extracted factor times $H_f$ itself, reserving the real upper bound on $H_f$ only for the count tails. The cap estimate keeps $u^{f+1}$ on the complement as well.

## 3. Central integral

Apply Section 3 of Conditional with $\log H_*$ in place of $\log H_f$, all secondary variables retained. The precision matrix is
\[
          (\log H_*)''+(D^2\log G_f(h_0;u)) e_U e_U^T,\qquad
                  h_0=\operatorname{round}(L),\quad D=\partial_{\log u}.
\]
The scaled bounds of that proof hold by Section 2 here. The residual phase is exactly
\[
    i(J-j)\phi+i(D\log G_f(n-j;u)-D\log D_f(z,u)+d-1)\psi
\]
for the count and axis angles. Indeed the spatial slopes of $\log(D_f H_*)$ are $m+d-1,\ell$, including the derivatives of the suffix. Use the moving gradient of $\log H_*$ for the alternating division on the retained secondary variables. It is symmetric and holomorphic, as is the amplitude ratio before multiplication by the Vandermonde. The pure derivative errors are unchanged from (7) of Axis. The site multiplier in the central box equals $u^{n+1}C_+(v)(1+O(a^{-10\tau}))$ by (4) here and the pure bounds, since $\pi|j-J|\le a^{-1/2+e+o(1)}$.

It follows that (6) of Conditional holds with this matrix and $\mathcal A_0$, with the same additive error $O(a^{-\tau/50})$ in the Gaussian factor at each index. The real count normalization is (5) of Axis, since $n-j$ is within $a^{1/2+e}+2$ of $h_0$. As in Section 4 of Conditional, summing the additive error costs only $a^{e+o(1)}$ in relative units before the power saving. All terms use the same real factor $H_*(z,u,v)$, so (6) of Axis gives (1), and the two additional multipliers give (2).

