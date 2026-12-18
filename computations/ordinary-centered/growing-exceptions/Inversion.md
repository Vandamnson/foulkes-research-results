# Joint inversion with arbitrarily slow growth of individual means

Use the notation of [Moments](Moments.md). In this note $\phi_0$ is the count phase, $\phi_i$ the main phases and $\psi_j$ the small active phases. Use real variables $t=(s,y_0,y_2,\ldots,y_d,z_1,\ldots,z_e)=(t_0,z)$ for integration. The letter $z$ here is a vector of real variables unrelated to the formal site variable.

## 1. Full phase domain

Extend the [previous angular transformation](../exterior-boundary/Phases.md) by
\[
 \begin{gathered}
 \phi_1=w_1s/\sqrt N,\quad
 \phi_i=(w_i s+y_i/R_i)/\sqrt N\ (i>1),\quad
 \phi_0=(-\tau s+y_0)/\sqrt N,\\
 \psi_j=v_j s/\sqrt N+z_j/\sqrt{N_j}.
 \end{gathered}                                                     \tag{1}
\]
Use $|w_1s|,|y_0|,|y_i|/R_i\le\pi\sqrt N$ and $|z_j|\le\pi\sqrt{N_j}$. This is a lifted fundamental domain by integrating first in $\phi_1$, with absolute Jacobian
\[
                    J=w_1N^{-(d+1)/2}
                         \prod_{i>1}R_i^{-1}\prod_j N_j^{-1/2}.
\]
Write $C_{ul}\cdot t=\phi_0+u\cdot\phi+l\cdot\psi$. This time the scales are included in $C_{ul}$. Its norm is bounded by a constant times $Q_{ul}$ in Moments. Use the centered characteristic function $\Phi$ of the independent Bernoulli variables with parameters $\pi_{ul}$ and these phases, and the matrix
\[
                        \Sigma=\sum r_{ul} C_{ul} C_{ul}^{\mathsf T}.
\]
On compact $t$ sets,
\[
                       \Phi(t)=e^{-t^{\mathsf T}\Sigma t/2}+o(1)
\]
by (4) of Moments and the centered third-moment Taylor argument of the preceding angular calculation. For each finite $a$ the series of probabilities and of all fixed moments converge, so products and derivatives follow by truncation.

We have, on the full domain and for some $\kappa>0$,
\[
   |\Phi(t)|\le \exp[-\kappa(\min(N,\|t_0\|^2)+\|z\|^2)],
                 \qquad \kappa I\le\Sigma\le C I.                  \tag{2}
\]
Indeed the $l=0$ factors give the first term by the block argument in [Phases, Section 2](../exterior-boundary/Phases.md). Its hypotheses here are the main estimates (1), (3) of Prices, $R/L\to\infty$ and $\prod R_i\asymp a$. In particular the first-coordinate blocks of length comparable to $R/L$ remain inside the cap.

The negative log modulus is at least a constant times $\sum r_{ul}|1-e^{i C_{ul}\cdot t}|^2$. For $l=e_j$ restrict to the set at the end of Section 1 of Moments. The phase there differs from $z_j/\sqrt{N_j}$ by at most $C(1+(-B_j)_+)\|t_0\|/\sqrt N$. Using the triangle inequality and $|z_j|/\sqrt{N_j}\le\pi$, the contribution is bounded below by
\[
                c_0 z_j^2-C N_j(1+(-B_j)_+)^2\|t_0\|^2/N .
\]
When $\|t_0\|\le\sqrt N$ absorb the last term by (3) of Moments. Otherwise $\|z\|^2\le\pi^2\sum N_j=o(N)$, so the pure factors suffice. This proves the first assertion of (2). The second follows by expansion at zero and (4) of Moments. These estimates hold under the perturbations described there.

Integrating against any fixed polynomial bound in $\|t\|$ now costs $O(1)$ and has uniformly negligible tails. In the $t_0$ domain beyond $\sqrt N$ use polynomial volume and $N\gtrsim\sqrt a$. For each small direction use the actual Gaussian bound throughout its interval. There is no comparison of $\exp(-\kappa N_j)$ with powers of $a$.

## 2. Averaging within each alphabet

Index all active coordinates by $i$ and for this section write $P_i$ for their prices, $a_i$ for their prescribed exponents, and $\ell_i$ for $R_i\sqrt N$ on main coordinates and $\sqrt{N_j}$ on small coordinate $j$. In each alphabet separately, group indices when
\[
                       \min(\ell_i,\ell_k)|P_i-P_k|=O(1)
\]
after taking limits in $[0,\infty]$. No group can mix main and small indices, by Prices. Within main groups the scales are comparable by (1) of Prices. Within small groups they are comparable by the formulas for $D_j,K_j,N_j$, since the prices differ by $o(1)$. This proves transitivity and, with monotone prices, consecutiveness of the groups. Take $\ell_g=\max_{i\in g}\ell_i$ in each group.

Average the prices to $\bar P_i$ and exponents to $\bar a_i$ in their groups. Write $\bar w,\bar v$ for the resulting prices, $\bar\pi$ for the new occupations, and use these prices throughout (1) and in $C_{ul}$. Keep $N,N_j,R_i$ fixed. Then
\[
 |a_i-\bar a_i|=O(\ell_g),\qquad
       \sum\bar\pi_{ul}\, C_{ul}\cdot t
                      - n\phi_0-\sum_i\bar a_i\theta_i=o(1)          \tag{3}
\]
on compact sets, with $\theta$ the combined list of $\phi,\psi$.

Here is a direct Taylor estimate. Put $b_{ul}=(u,l)$ and let $M_{ul}$ be any of the observables
\[
          1/\sqrt N,\qquad b_{ul,i}/\ell_g\quad(i\in g),\qquad
          (\bar P\cdot b_{ul}-\tau)/\sqrt N .
\]
All are $O(Q_{ul})$ with the convention of Moments. Along the segment from the averaged to the critical point the change of log odds is $O(Q_{ul})$. Therefore the sum of the observable times the probabilities has first derivative $O(1)$ and second derivative $o(1)$ by (4) of Moments. At the averaged point equal prices imply equal expected exponents in each group by permutation symmetry. The first estimate follows by the first derivative bound and the critical equations.

For the invariant observables, including the **sum** of the coordinate observables in a group, the first derivative vanishes at the averaged point because the price change has zero sum in every group. The critical equations thus give errors $o(1)$ for all these invariant normalized means. At the averaged point this also gives the individual expected exponents to within $o(\ell_g)$ of their group averages. Use $\bar P\cdot a=\bar P\cdot\bar a$ and expand the phases in (1) to obtain the second assertion of (3). This reasoning does not require that $v_j/\sqrt N$ be small.

## 3. The alternating integral

For a group $g$ of size $h$ use local indices starting at one and put
\[
 \rho_i=(h+1-2i)/2,\quad
 x_i=(a_i+\rho_i-\bar a_i)/\ell_g,\quad
 Y_i=\ell_g(\theta_i-\operatorname{avg}_g\theta),\quad H_g=h(h-1)/2.
\]
Write $\Delta(x)=\prod_{i<j}(x_i-x_j)$. By (3) the $x_i$ are bounded, strictly decreasing in each nonsingleton group, and have gaps at least $1/\ell_g$. The $Y_i$ are bounded linear functions of $t$, because $\bar P$ is constant on groups. Under the Gaussian law of precision $\Sigma$, each $Y$ has covariance $V_g I$ on the sum-zero space with $V_g\asymp1$, independently across nonsingleton groups. Indeed the exact phase quadratic form is symmetric under permutations within each group in the original angles, including the small angles. The projection to $Y$ has a bounded right inverse in (1) by comparability of the scales within groups. This is the argument preceding (1) of [the earlier extraction](../exterior-boundary/Extraction.md).

The symmetrization and Gaussian integration in Sections 2–3 there apply verbatim with $\ell_g$ replacing $r_g\sqrt N$. In particular the internal Weyl factors, after symmetrization of the coefficient exponential, contribute
\[
                  \prod_{g:h\ge2}
                    \frac{\Delta(x)}{\ell_g^{H_g}}
                         V_g^{H_g} e^{-V_g\|x\|^2/2}                \tag{4}
\]
to the normalized Gaussian integral with constant amplitude. For clarity, the internal factor divided by $\Delta(x)/\ell_g^{H_g}$ after the group mean exponential is removed equals, up to $o(1)$ on compact sets,
\[
        \frac{i^{H_g}\Delta(Y)}{h!}
                         \frac{\det[e^{-iY_j x_k}]}{\Delta(x)} .
\]
Division along diagonals bounds it by a fixed polynomial on the whole domain. Gaussian differentiation gives (4), with all remaining factors uniformly positive. These statements also give an absolute bound by a constant times (4) after integration of any amplitude with a uniform polynomial bound, by (2). In that absolute bound any additional exponential of a real phase has modulus one, including a bounded integral change in the count slope with $|\phi_0|$ large.
