# Upper extraction at the effective degree

Use [Cycles](Cycles.md) with $L=nd-m=nD$. For $\alpha\vdash L$, $\ell(\alpha)=r$, $\alpha_r\ge\delta' L$, set
\[
  E=\{\textstyle\sum h_i=0\},\quad
  \rho_i=(r+1-2i)/2,\quad x=(\alpha+\rho)/L,\quad
  K=\log g,\qquad \nabla K(h)=x,\quad h\in E .
\]
Use $U=K''(h)|_E$, $l=r-1$ and $j=r(r-1)/2$. The simplex minimization of [Saddle, Section 1](../tilted-rows/Saddle.md) gives this unique $h$ in a fixed real ball. On that ball the Hessian restricted to $E$ is uniformly positive definite. Moreover $\Delta(h)\gg L^{-j}$ including at ties of $\alpha$, because of the shift $\rho$.

**Proposition.** With $B=D^{r-1}/(r-1)!$,
\[
  [s_\alpha] R=
       \frac{(B g(h))^n J}{n!}\,e^{-n\langle x,h\rangle}
       \frac{\sqrt r\,\Delta(h)\mathcal H_n(h)}
                 {(2\pi n)^{l/2}D^{l+j}\sqrt{\det U}}
                     (1+O(n^{-1/2})).                              \tag{1}
\]
Here $\mathcal H_n$ is the exact analytic factor of (1) of Cycles. It can be replaced with the expression from (10) there multiplied by $(H/(Bg))^n$ with relative error $o(1)$. The coefficient refers to Weyl extraction on the upper letters. $R$ may be Laurent.

## 1. Exterior estimate

Write the letters as $e^{h_i/D+i\theta_i}$ with principal angles and $\theta_r=0$. This is permitted since $R$ is homogeneous of degree $L$. Let $y$ be $D$ times the orthogonal projection of $\theta$ on $E$, and let $\delta_0$ be the greatest circular distance of any pair of angles. Then $D\delta_0\ge\|y\|/\sqrt r$ by $\theta_r=0$. The quantity to bound is $|n!R|/((B g(h))^n J)$.

For $n^{-1/2+1/16}\le\|y\|\le c_0$ with fixed small $c_0$ the bound is $C e^{-c n\|y\|^2}$ by (1) of Cycles and the uniform positive Hessian of $K$ on $E$. A common rotation has modulus one.

Take $\|y\|\ge c_0$ and $D\delta_0\le R_0$, where $R_0$ is a fixed large number chosen below. Work with $w=h+i y$ using the common rotation. Then $|g(w)|\le (1-2\eta)g(h)$ for some fixed $\eta>0$ by compactness, since equality in the integral triangle inequality requires all imaginary coordinates equal. Normalize the fixed-point contour by $H_*=B g(h)(1-\eta)$ instead of $H$. By (3) of Cycles the mass of the resulting functional has modulus at most one. Its total variation is bounded and its support has size $O(1/n)$ as before, now with constants depending on $R_0$. In (5) of Cycles take $a_0=0$, retaining the twist by $\mu$. The high-degree estimate, the bound on many error letters and the cycle summation in Sections 3–4 are unchanged since they require only these support and variation estimates and $H_*\asymp B$. For the low terms use the uncentered version of [Translation](Translation.md). This costs at most $e^{C\sqrt n}$ on top of (6) of Cycles, so the result is at most $(1-\eta)^n e^{C'\sqrt n}$.

For $D\delta_0>R_0$ bound the ordinary fixed-point rule directly. Sum the two most separated letters at a specified combined degree by the geometric sum formula. There are $O(n^{r-2})$ choices of the other exponents at any degree up to $d$. Consequently $|h_{d-k}(X)|\le CB/(D\delta_0)$ for every $k\ge0$ including the cap convention. Use $C^{l'} B$ for each moved cycle of length $l'$, and drop the signs in the full two-alphabet expansion as in (8) of Cycles. The cost of all lower dimensions is at most $e^{C n}J$. Thus the normalized sum is bounded by the sum of (9) of Cycles times $e^{C_1 n}(C_2/R_0)^{n-f}$, where $f$ counts moved points and the constants are independent of $R_0$. The large-support estimate there pays for $f\ge n/2$. For the rest choose $R_0$ sufficiently large as a function of $C_1,C_2$ and use the bounded total of (9).

These estimates make the exterior negligible relative to every fixed inverse polynomial. A loss bounded by a fixed power of $n$ for the measure and alternant is harmless.

## 2. Local integral

The measure after fixing the last angle and projecting has factor $\sqrt r/((2\pi)^l D^l)$ as in [Saddle, Section 2](../tilted-rows/Saddle.md). Use the alternant with the shifted label and put $y=u/\sqrt n$. The normalized integral over $\|u\|\le n^{1/16}$ has integrand
\[
    e^{n(K(h+i y)-K(h)-i\langle x,y\rangle)}
                 \mathcal H_n(h+i y) D^j\Delta(e^{(h+i y)/D}).
\]
Here the exact identity $L/D=n$ removes any further linear term. The fact that $D$ may be nonintegral affects only a real change of scale, since the original coefficient is taken on the ordinary integral lattice.

For the analytic argument replace $x$ by $\nabla K(h)$ on a sufficiently small complex neighborhood of the real ball. By (1) of Cycles the amplitudes are uniformly bounded with uniformly bounded first derivatives on smaller neighborhoods. The exponent is $-U[u,u]/2+O(\|u\|^3/\sqrt n)$, with the real part of $U$ uniformly positive on real vectors. The integral is therefore
\[
      (2\pi)^{l/2}\Delta(h)\mathcal H_n(h)/\sqrt{\det U}
                                                   +O(n^{-1/2})
\]
uniformly on that neighborhood. The error is analytic and alternating under simultaneous permutation of the integration coordinates and the tilt. As in [Saddle, Section 3](../tilted-rows/Saddle.md), division by $\Delta(h)$ gives an analytic quotient of order $O(n^{-1/2})$ on the real ball by the maximum principle, using a circle in a fixed direction separating every pair of coordinates. Restoring the positive measure, real exponential and powers of $n,D$ proves (1), since $\mathcal H_n(h)$ is bounded away from zero on the real ball.

