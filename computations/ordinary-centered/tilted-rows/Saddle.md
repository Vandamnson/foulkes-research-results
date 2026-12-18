# Uniform division at the tilted saddle

Research draft. Keep the fixed ranks $r\ge3$, $s\ge0$ and hypotheses of [Factor](Factor.md). Let $\alpha\vdash m=nd+|\beta|$ have $r$ parts. For fixed $0<\delta<1/r$ suppose $\alpha_r\ge\delta m$. Put
\[
 \rho_i=(r+1-2i)/2,\quad x=(\alpha+\rho)/m,\quad
 E=\{\textstyle\sum_i h_i=0\},\quad l=r-1,\quad j=r(r-1)/2,\quad
 K(h)=\log g(h).
\]
For real $h$ use the real logarithm. Denote by $h$ the unique element of $E$ for which $\nabla K(h)=x$, with gradient in the full space. Let $B(h)=K''(h)|_E$ as a quadratic form with Euclidean volume on $E$, and $\Delta(h)=\prod_{i<k}(h_i-h_k)$.

**Proposition.** The coefficient of the upper Schur function is
\[
 \begin{split}
 [s_\alpha]R={}&
 \frac{D^n J}{n!}\,g(h)^n e^{-m\langle x,h\rangle/d}
 \frac{\sqrt r\,\Delta(h) H_n(h)}
 {(2\pi n)^{l/2}d^{l+j}\sqrt{\det B(h)}}
                          (1+O(n^{-1/2})).                       \tag{1}
 \end{split}
\]
The estimate is uniform over the indicated labels. No lower bound on a gap $\alpha_i-\alpha_{i+1}$ is imposed. In particular it gives a positive coefficient for sufficiently large $n$.

## 1. Real tilts

The Hessian of $K$ is a covariance on the simplex tilted by the exponential. It is positive definite on $E$. To find $h$, minimize $K(u)-\langle x,u\rangle$ on $E$. For $n$ sufficiently large each $x_i\ge\delta/2$ and $\sum x_i=1$. We have
\[
 K(u)\ge\max_i u_i-C_r\log(2+\|u\|),\qquad
 \max_i u_i-\langle x,u\rangle\ge(\delta/2)(\max u_i-\min u_i).
\]
The first inequality integrates on a subsimplex scaled by $(1+\|u\|)^{-1}$ about a maximizing vertex. These bounds give coercivity and a uniformly bounded minimizer. The gradient equation on $E$ extends to the full equation since the gradient sums to one. Strict convexity proves uniqueness. On a fixed larger ball the eigenvalues of $B$ lie between positive constants by compactness. Comparing $h$ with its transposition in any pair of positions and integrating the Hessian on the joining segment gives
\[
           c(h_i-h_k)\le x_i-x_k\le C(h_i-h_k)
                              \qquad (i<k).
\]
Indeed the gradient difference is $x$ minus its transposition by symmetry, and its inner product with the displacement is positive for any nonzero displacement, giving the same order of the two lists. They are strictly ordered because the staircase in $x$ is strict. In particular $\Delta(h)\ge c' m^{-j}$.

## 2. Coefficient integral

The alternant formula for Schur extraction gives
$[s_\alpha] R=[X^{\alpha+(r-1,\ldots,0)}]\Delta(X)R(X)$.
Use the radii $X_i=e^{h_i/d}$ and angles modulo common rotation, which is legitimate because the extracted total equals the homogeneous degree of the product. Set the last angle to zero, project orthogonally onto $E$, and write the projected angle as $v/d$. The volume factor is $\sqrt r/((2\pi)^l d^l)$, as in [the centered calculation](../rectangular-labels/Local.md). The scalar difference between the ordinary and centered staircases vanishes on $E$. The coefficient monomial thus contributes
$e^{-m\langle x,h+i v\rangle/d}$. Define the entire alternating function
\[
       \Delta_d(w)=d^j\Delta(e^{w/d}).
\]
On bounded complex sets it is $\Delta(w)+O(1/d)$ by expansion of each factor. The formula does not require a spacing assumption on $w$.

Take the local ball $\|v\|\le n^{-1/2+1/16}$, contained in the projected box. Outside it, $\delta(t)\ge \|v\|/(d\sqrt r)$ for the original angle list $t$ since its last member is zero and the others have principal arguments. Bound $\Delta(e^{h/d+it})$ by a constant. By [Factor, (2)](Factor.md) the outer integral, divided by $D^n J g(h)^n e^{-m\langle x,h\rangle/d}/n!$, is $O(n^C e^{-c n^{1/8}})$ uniformly. This is negligible even after dividing by $d^{-l-j}n^{-l/2}\Delta(h)$ by Section 1.

On the local ball put $v=u/\sqrt n$. After extracting the same global factor and $\sqrt r/((2\pi)^l d^{l+j} n^{l/2})$, the integral is
\[
 \begin{split}
 I_n(h)={}&\int_{u\in E,\ \|u\|\le n^{1/16}}
       \exp\left(n\left[K(h+i u/\sqrt n)-K(h)
             -i\langle x,u\rangle/\sqrt n\right]
                -\frac{i|\beta|\langle x,u\rangle}{d\sqrt n}\right)\\
         &\hspace{35mm}\cdot H_n(h+i u/\sqrt n)
                        \Delta_d(h+i u/\sqrt n)\,du .              \tag{2}
 \end{split}
\]
Here $m/d=n+|\beta|/d$. This last correction stays bounded in coefficient since $|\beta|/d=O(1)$.

## 3. A uniform alternating remainder

In (2) allow $h$ to vary over a fixed small complex neighborhood in $E_{\mathbb C}$ of the real ball of Section 1, now setting $x=\nabla K(h)$ everywhere. This is an analytic continuation of the **local expression** as a function of its tilt. We do not need to extend integer coefficient extraction away from the lattice. Take permutation-invariant neighborhoods with enough margin in Factor (1). We can use the logarithm with positive real part of its argument $g$ on this neighborhood and ensure
$\operatorname{Re} B(h)[u,u]\ge c\|u\|^2$ for real $u\in E$. The determinant square root is the branch positive on the real ball, available by decreasing the neighborhood.

We claim uniformly there that
\[
       I_n(h)=
        \frac{(2\pi)^{l/2}H_n(h)}{\sqrt{\det B(h)}}\Delta(h)
                               +O(n^{-1/2}).                      \tag{3}
\]
The exponent in (2) is
$-B(h)[u,u]/2+O((\|u\|^3+\|u\|)/\sqrt n)$ by Taylor expansion and the gradient equation, with the linear part of the error from $|\beta|/d$. On the indicated ball the error is uniformly $o(1)$. Integrating the error against $e^{-c\|u\|^2}$ gives $O(n^{-1/2})$. The change in $H_n$ is $O(\|u\|/\sqrt n)$ by Cauchy estimates in (1) of Factor, and the change from $\Delta_d(h+i u/\sqrt n)$ to $\Delta(h)$ is $O(\|u\|/\sqrt n+1/d)$. The Gaussian may be integrated on the whole hyperplane with exponentially small error. Its complex integral is the indicated determinant by analytic continuation from real positive definite forms. This proves (3).

Both terms of (3) before the error change by the sign under permutation of $h$. In (2) this follows by permuting $u$ in the invariant ball, using equivariance of the gradient. Thus the analytic error vanishes on every complex hyperplane $h_i=h_k$. It is holomorphically divisible by $\Delta(h)$ on the neighborhood. Indeed divide successively by the individual linear factors using Taylor expansion in a transverse coordinate. Each remaining vanishing holds on the dense subset of its hyperplane where previous factors are nonzero, hence on the full hyperplane.

Here is a uniform norm estimate after division. Fix $e\in E$ with all coordinates distinct. For $h$ in the original real ball the disk $h+z e$, $|z|\le 2\gamma$, stays in the neighborhood for a fixed small $\gamma>0$. Choose a radius in $[\gamma,2\gamma]$ separated from the moduli of all $j$ roots of $z\mapsto\Delta(h+ze)$ by at least $\gamma/(4j+4)$. This is possible by total interval length. On that circle $|\Delta(h+ze)|$ is bounded below by a fixed positive constant. The maximum principle on the disk bounds the quotient of the error in (3) by $\Delta$ at $h$ by $O(n^{-1/2})$ uniformly. This proves (3) with error $O(n^{-1/2}|\Delta(h)|)$ on the real ball. The factor $H_n(h)/\sqrt{\det B(h)}$ is bounded above and below by positive constants. Restoring the prefactors and the negligible exterior contribution proves (1).

