# Uniform upper-row extraction

Keep the notation and assumptions of [Concentration](Concentration.md) and [Cycles](Cycles.md), with $G\le c_0\log n$. The constant $c_0$ may be decreased. Put $L=nD=nd-m$ and let $\alpha\vdash L$ have $r$ parts with $\alpha_r\ge\delta L$ for fixed $\delta>0$. As in [the preceding Fourier calculation](../linear-tails/Fourier.md), use
\[
 \begin{gathered}
  \rho_i=(r+1-2i)/2,\quad x=(\alpha+\rho)/L,\quad E=\{\textstyle\sum h_i=0\},\\
   K=\log g,\qquad h\in E,\quad \nabla K(h)=x,\qquad U=K''(h)|_E,\\
           l=r-1,\qquad j=r(r-1)/2,\qquad B=D^{r-1}/(r-1)! .
 \end{gathered}
\]
The unique $h$ stays in a fixed real ball, $U$ is uniformly positive definite there, and $\Delta(h)=\prod_{i<k}(h_i-h_k)\gg L^{-j}$ by [the simplex tilt](../tilted-rows/Saddle.md). Then
\[
 [s_\alpha] R=
       \frac{(B g(h))^n J}{n!}e^{-n\langle x,h\rangle}
       \frac{\sqrt r\,\Delta(h)\mathcal H_n(h)}
                 {(2\pi n)^{l/2}D^{l+j}\sqrt{\det U}}
                       (1+O(n^{-1/2}e^{C G})).                     \tag{1}
\]
After choosing $c_0$ small enough the error tends uniformly to zero. The coefficient is positive for all sufficiently large $n$. Formula (7) of Cycles gives the expansion of the exact factor $\mathcal H_n$ after multiplication by $(H/(B g))^n$.

Here are the changes required to [the preceding Fourier proof](../linear-tails/Fourier.md). Use principal angles $\theta$ with $\theta_r=0$, $y=D\operatorname{proj}_E\theta$, and $\delta_0$ the greatest pairwise circular distance, so $D\delta_0\ge\|y\|/\sqrt r$. Work relative to $(B g(h))^n J/n!$.

* At $n^{-1/2+1/16}\le\|y\|\le c_1$ with $c_1$ sufficiently small the bound is $\exp(C G-c n\|y\|^2)$ by Cycles (1) and the simplex Hessian. Common rotations preserve the modulus.
* At $\|y\|\ge c_1$, $D\delta_0\le R_0$ with $R_0$ fixed, use the compact tilt $w=h+i y$, and normalize the fixed-point contour by $B g(h)(1-\eta)$ for fixed $\eta>0$ small enough. The mass then has modulus at most one by $|g(h+i y)|\le (1-2\eta)g(h)$ and (3) of [the contour calculation](../linear-tails/Cycles.md). The simplex measure gives strict inequality off scalar phases. Take $a_0=0$ in the centering identity. The high-degree and large-support estimates of Cycles are unchanged since the contour still has variation $O(1)$ and support $O(1/D)$. In the low-degree estimate the uncentered variant of Moments costs $e^{C\sum u_i}$. For any fixed $\varepsilon>0$,
\[
              C\sum_i u_i\le C(\sqrt{n S}+S)
                                  \le\varepsilon n+C_\varepsilon S .
\]
  By (3) of Concentration and the same Cauchy–Schwarz argument for the error letters, the resulting bound is $(1-\eta)^n e^{\varepsilon n+C_\varepsilon G}$. Choose $\varepsilon$ small compared with $\eta$.
* At $D\delta_0>R_0$, sum two separated letters geometrically at any combined degree up to $d$. Then $|h_{d-k}(X)|\le C B/(D\delta_0)$ for all fixed-point monomials since $d=O(D)$. Use $C^{l'}B$ for moved cycles of length $l'$ and the unsigned lower dimension bound of Section 3 of Cycles. This gives (6) of Cycles times $e^{C_2 n}(C_3/R_0)^{n-f}$ with constants independent of $R_0$. For $f\ge n/2$ use the $e^{-c n\log n}$ tail estimate there, and otherwise take $R_0$ sufficiently large before fixing the middle-region constants.

These bounds pay every fixed power of $n$ and $e^{C G}$. In the local integral the measure, shift and Jacobian are unchanged because $L/D=n$ exactly. On a fixed complex neighborhood use the upper bound $e^{C G}$ on $\mathcal H_n$ and its first derivatives on a smaller neighborhood. Taylor expansion with $y=u/\sqrt n$, $\|u\|\le n^{1/16}$ gives an absolute error $O(n^{-1/2}e^{C G})$ in the normalized Gaussian integral, also accounting for the alternant perturbation $O(1/D)$ since $1/D\le\sqrt G/n$. The analytic remainder is alternating under permutation of the tilt with the integration coordinates, extending $x$ by $\nabla K(h)$ only in this integral. As in [Saddle, Section 3](../tilted-rows/Saddle.md), the maximum principle on a complex line separating the coordinates gives the same absolute error after division by $\Delta(h)$ on the real ball. Finally use $\mathcal H_n(h)\ge e^{-C G}$ to obtain the relative error in (1). This handles ties in $\alpha$ and proves (1).

