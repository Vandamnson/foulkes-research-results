# An alternating local integral with a growing number of variables

Use the real center of [Choice](Choice.md), with [the split into main and short rows](Short.md). Write $\ell=(\ell_1,\ldots,\ell_d)$ for the main shifted exponents here, and $\beta$ for the other shifted exponents. Let $H_*$ be the principal submatrix of $F''$ on the count and main letters, evaluated with the short radii $r$ fixed. The coefficient we need satisfies
\[
 \begin{aligned}
 [z^v s_\rho]\,W P_a
     &=(1+o(1))\,z^{-v}x^{-\ell}P(z,x,r)
             \Delta(x)\mathcal A(z,x)\,\mathcal G,\\
 \mathcal G&=(2\pi)^{-(d+1)/2}(\det H_*)^{-1/2}.                    \tag{1}
 \end{aligned}
\]
Here $\mathcal A$ already contains the short coefficient, including its inverse monomial. We prove (1) directly for $t=a^{o(1)}$.

## 1. Scales and neighborhoods

By [Prices, (4)](Prices.md), $H_*$ after division by the scales $V,\sigma_i$ on both sides has eigenvalues between $a^{-o(1)}$ and $a^{o(1)}$. The individual scales and their reciprocals are bounded by fixed powers of $a$. Thus $|\log\mathcal G|\le a^{o(1)}$. At the real center the strictly decreasing radii satisfy
\[
                  \Delta(x)\ge \exp(-a^{o(1)}).                    \tag{2}
\]
Indeed the shifted slopes are distinct integers. Two log radii within $a^{-20}$ could be interchanged inside the chart in Prices and the change in either slope would be $o(1)$ by its Hessian bound. For explicit slack $M\le a^3$, $Y_{\max}\le a^3$ imply $\max_i\sigma_i\le 2a^{9/2}$ there at the center, and the Hessian bound in scaled coordinates remains $a^{o(1)}$ on that segment. Each $x_i\ge a^{-5}$ by the spatial equations, so each actual difference is at least an inverse power of $a$.

Put $w_i^0=\log x_i$ and set
\[
                     L=a^{\tau/12},\qquad R=a^{\tau/24}.
\]
Join two centers if their distance is at most $10 L\max(1/\sigma_i,1/\sigma_j)$. Take the connected components $I$. Within each component the $\sigma_i$ agree up to relative $o(1)$. In fact at the smaller scale $(1+y_i)/\sigma_i\le a^{-\tau/2+o(1)}$. Across that distance $1+y_i$ and $y_i$ change by relative $O(L a^{-\tau/2+o(1)})$, by differentiating their logs. There are at most $t$ steps. Set $h_I=L\max_{i\in I}(1/\sigma_i)$. Allow each complex $w_i$ in a disc union of radii up to $h_I$ about all centers of $I$. The total displacement from its own center, multiplied by $\sigma_i$, is at most $O(tL)$, within the chart of Prices. Denote $X_i=e^{w_i}$.

For angles $(\phi,\psi)$ use the fixed box $\mathcal B$ with
\[
         |\phi|\le R/V,\qquad
            |\psi_i|\le R/\max_{j\in I}\sigma_j\quad(i\in I).
\]
It is invariant under all permutations in each component. Its complement in the torus has some scaled coordinate of size at least $R/2$ for large $a$.

## 2. The local quotient

Let $f(w_0,w)=\log P(e^{w_0},e^w,r)$ with the analytic logarithm from the series, putting $w_0=\log z$ at the base of each angular integral. Write $h=(\phi,\psi)$ and $w'=(w_0,w)$. Form
\[
 \begin{aligned}
 J(w)=\frac1{(2\pi)^{d+1}}\int_{\mathcal B}
 &\exp\{f(w'+ih)-f(w')-i\nabla f(w')\cdot h+i(g-v)\phi\}\\
 &\cdot\Delta(Xe^{i\psi})\mathcal A(ze^{i\phi},Xe^{i\psi})\,dh .
 \end{aligned}                                                       \tag{3}
\]
The real scalar $g-v$ is fixed at the original center. At $w=w^0$ the phase subtracts exactly the integral exponents $v,\ell$ by (4) of Choice. For general complex $w$ the subtracted gradient follows the moving point. No interpretation as a coefficient at nonintegral exponents is required.

This is a holomorphic function of $w$ on a neighborhood of the product of disc unions. Under each permutation within a component the change of angular variables in (3) leaves the box invariant. The gradient transforms equivariantly. Thus $J$ is alternating there. The quotient by $\Delta(X)$ is holomorphic, including at all internal coincidences. For example, locally divide by one difference at a time. After each division vanishing remains on the dense open subset of each other coincidence hyperplane where the previous factors are nonzero, hence on the entire hyperplane. The exponential change of coordinates is locally regular, and separate components stay disjoint. All component domains can be taken the same for all variables in that component before restricting to the smaller nested domains.

Apply the disc argument of [Short, Section 2](Short.md) separately to each component, with $h_I$ and $|I|$ in place of $h$ and $s$. On the product of boundaries,
\[
              |w_i-w_j|\ge c(L/t)\max(1/\sigma_i,1/\sigma_j)
                  \qquad(i\ne j).
\]
This follows from the nested distances for pairs inside a component. For pairs in different components the centers of the two selected discs were never joined, and within each component the scales have relative error $o(1)$. On these boundaries, uniformly throughout the integration box,
\[
                    \Delta(Xe^{i\psi})/\Delta(X)=1+o(1).            \tag{4}
\]
In fact $|X_i-X_j|/\max(|X_i|,|X_j|)\gtrsim\min(1,|w_i-w_j|)$ since the imaginary parts are small. Each relative error is at most $O(tR/L+R/\min_i\sigma_i)$, which still tends to zero after multiplication by $t^2$.

By Prices, (5), uniformly also at these complex points,
\[
       f(w'+ih)-f(w')-i\nabla f(w')\cdot h
                     =-\tfrac12 h^T H_* h+o(1).
\]
Indeed the scaled third derivatives are $O(a^{-\tau/2+o(1)})$, the scaled displacement is $O(tL)$ and the scaled angles are bounded by $R$. The summed errors are at most $a^{-\tau/2+o(1)}(LR^2+R^3)$. Also $|(g-v)\phi|=o(1)$ by (4) of Choice. By (3) of Short the entire amplitude other than the Vandermonde is $(1+o(1))\mathcal A(z,x)$. Integrating the resulting relative error against the **real** Gaussian is legitimate. Its integral over the box is $(1+o(1))\mathcal G$ with the displayed normalization, by the scaled covariance bound and a union bound on $d+1$ coordinates. We have proved on the product of boundaries
\[
         \left|\frac{J(w)}{\Delta(X)\mathcal A(z,x)\mathcal G}
                         -1\right|=o(1).
\]
The maximum principle for this quotient proves the same at $w^0$. This is where close rows, even exact ties in $\rho$, are dealt with. The absolute error before dividing would be inadequate.

## 3. The real complement of the box

Weyl extraction with the polynomial Vandermonde gives the coefficient on the left of (1) as
\[
 [z^v X^\ell Y^\beta]\,\Delta(X,Y)W(X,Y)P_a(z,X,Y).
\]
On the count and main torus, after extracting $Y^\beta$ as in (1) of Short, the box term is exactly $z^{-v}x^{-\ell} P(z,x,r)J(w^0)$. We now bound the remainder at the real center. For short letters use the original radii $r_j$ in the extraction. The modulus of the Vandermonde and $W$ together is at most $2^{O(t^2)}$. Every mode involving a short letter is bounded by its real factor. Deleting degrees above $a$ in the pure main product changes its log by $o(1)$ uniformly by the cap bound of Short. Hence after the common factor $z^{-v}x^{-\ell} r^{-\beta}P(z,x,r)$ the integrand is bounded by
\[
  \exp\{O((1+t)^2)-\mathcal D\},\qquad
   \mathcal D=\log P(z,x)-\log|P(ze^{i\phi},xe^{i\psi})|.
\]

We show that $\mathcal D\ge R^2 a^{-o(1)}$ outside the box. All angles are principal representatives. Put $U_\psi=\sum_{i\le d}\sigma_i^2\psi_i^2$. By the first power in the logarithmic series, adding back the empty and singleton modes for this bound only,
\[
 \mathcal D\ge c\min(M,U_\psi)-O(1+t).                              \tag{5}
\]
Indeed the real first-power mass on the main letters is $(1+o(1))M$, and the modulus of its normalized spatial transform is
\[
        \prod_{i\le d}(1+4y_i(1+y_i)\sin^2(\psi_i/2))^{-1/2}.
\]
This proves (5) irrespective of the count angle.

For the count alone let $V_X^2$ be the count variance of the uncapped pure main product. Then $V_X^2=(1+o(1))V^2$. To see this, the missing part is
$\sum_l l z^l A_{X,l}(\prod_j(1-r_j^l)^{-1}-1-\sum_j r_j^l/A_{X,l})$
where $A_{X,l}$ is the product of the main geometric sums. It is at most $C M\sum_l l\sum_j r_j^l=O(tU)$ with $U=a^\tau$, since $r_j=O(U/M)$, whereas $V^2\gtrsim M$.

Each geometric mode with variance $b_\alpha$ contributes $\tfrac12\log(1+4 b_\alpha\sin^2(\phi/2))$ to the loss at $(\phi,0)$. Since $b_\alpha\le C/\min(1,\xi)^2$, summation gives
\[
 \mathcal D(\phi,0)\gtrsim V^2\min(\phi^2,1,\xi^2),\qquad
        \mathcal D(\phi,0)\le 2\mathcal D(\phi,\psi)+a^{o(1)}U_\psi .
\]
The second inequality follows from the triangle inequality for $1-e^{iu}$ termwise in the positive logarithmic series, squared, and the spatial Hessian upper bound. If a spatial angle is outside, (5) suffices. Otherwise $U_\psi\le t R^2=o(M)$ and the count angle is outside. By (3) of Choice the lower bound at $(\phi,0)$ is then at least $cR^2$. Use (5) to absorb $U_\psi$ with the stated subpower loss. This proves the claim about $\mathcal D$.

The complement contribution is negligible relative to the box by (2), (3) of Short and the bound on $\log\mathcal G$. This completes (1). Finally $x^{-\ell}r^{-\beta}$ differs from the unshifted monomial $(x,r)^{-\rho}$ by a factor with absolute log $O(t^2\log a)$, as the real radii are inverse-polynomially bounded below. This proves (4) of [Theorem](Theorem.md).

