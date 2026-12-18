# Fourier estimate with a growing lower partition

Use the notation and hypotheses of [Cycles](Cycles.md). Put $L=nd+\tau m$, let $\alpha$ have $r$ parts of total $L$ and suppose $\alpha_r\ge\delta L$ for fixed $\delta>0$. If $R$ has negative powers, $[s_\alpha]$ means the coefficient in the Laurent character expansion in $r$ letters, equivalently ordinary alternant extraction. Put
\[
 \begin{gathered}
   \rho_i=(r+1-2i)/2,\quad x=(\alpha+\rho)/L,\quad
   E=\{\textstyle\sum h_i=0\},\qquad j=r(r-1)/2,\quad l=r-1,\\
   K(w)=\log g(w),\qquad \nabla K(h)=x,\quad h\in E,\qquad
                  B=K''(h)|_E .
 \end{gathered}
\]
The gradient here is in the full space. The minimization in [Saddle, Section 1](../tilted-rows/Saddle.md) gives $h$ in a fixed ball with $B$ uniformly positive definite and $\Delta(h)=\prod_{i<k}(h_i-h_k)\gg L^{-j}$.

Define functions of $w$ using $X=e^{w/d}$ by
\[
 \mathcal H(w)=\frac{n!R(X)}{(Dg(w))^n t(w)^m J},\qquad
 v(w)=\frac m{\sqrt n}\left(\nabla_E\log t(w)
                              -\frac{\tau}{d}\nabla_E K(w)\right).
\]
Both are uniformly bounded and analytic near the real ball by Cycles, since $H/(Dg)=1+O(1/d)$ and $t=1+O(1/d)$ there. Also $\mathcal H(h)$ is uniformly positive on that ball.

**Proposition.** With Euclidean measure on $E$,
\[
 \begin{split}
   [s_\alpha]R={}&
       \frac{(Dg(h))^n t(h)^m J}{n!}
            e^{-L\langle x,h\rangle/d}
       \frac{\sqrt r\,\Delta(h)\mathcal H(h)}
                  {(2\pi n)^{l/2}d^{l+j}\sqrt{\det B}}\\
        &\hspace{13mm}\cdot
          \exp\left(-\tfrac12\langle v(h),B^{-1}v(h)\rangle\right)
                                    (1+O(n^{-1/2})).              \tag{1}
 \end{split}
\]
The error here retains the exact $\mathcal H$ at the real point. Replacing the bracket of Cycles (2) by its leading term gives relative error $o(1)$. The exponential involving $v$ need not tend to one at $m$ of order $n^{3/2}$.

## 1. The exterior of the saddle

Give the letters radii $e^{h_i/d}$ and principal angles $\theta_i$, with $\theta_r=0$ by homogeneity. Project $\theta$ orthogonally onto $E$ and multiply by $d$ to obtain $y$. Let $\delta_0$ be the maximum circular distance between angles. Then $d\delta_0\ge\|y\|/\sqrt r$ since one angle is zero. We show that the absolute value of $n! R$ relative to $(Dg(h))^n t(h)^m J$ is superpolynomially small for $\|y\|\ge n^{-1/2+1/16}$.

For $n^{-1/2+1/16}\le\|y\|\le c_0$ with small fixed $c_0$, use the analytic bound on $\mathcal H(h+i y)$. The loss from $g$ is at most $e^{-c n\|y\|^2}$ by positive definiteness of the real Hessian. The factor from $t^m$ is at most $e^{C\sqrt n\|y\|^2}$ since the real linear term vanishes in log modulus and $\log t=O(1/d)$ analytically. Common rotations have modulus one.

Next fix $R_0>1$ and consider $\|y\|\ge c_0$, $d\delta_0\le R_0$. Then $w=h+i d\theta$ belongs to a fixed compact set. The modulus of $g(w)$ is at most $(1-2\eta)g(h)$ for some $\eta>0$, since equality in the triangle inequality for the simplex integral forces the imaginary parts to coincide. The same bound with $\eta$ holds for $|H|/D$ for large $n$. Repeat the estimates in [Cycles, Sections 1–2](Cycles.md) with $D g(h)(1-\eta)$ in place of $H$ for normalization and with $t$ replaced by one. The functional on a fixed point has $|L(1)|\le1$ and $|L((z-1)^k)|\le(C/d)^k$ from (3) there, using a circle constant depending on $R_0$. Centering is unnecessary. The uncentered bound after (6) of [Translation](Translation.md) gives $e^{C m/d}\le e^{C'\sqrt n}$ in place of the constant for the low degrees. High degrees and errors are controlled by the same estimates as in Cycles. After summation the relative bound is $(1-\eta)^n e^{C''\sqrt n}$, also allowing for $t(h)^{-m}$.

Finally, for $d\delta_0>R_0$ use each fixed point directly. The two letters at distance $\delta_0$ contribute to $h_b(X)$ at a specified combined degree $u$ a geometric sum of modulus at most $C e^{C u/d}/\delta_0$, by the difference of powers formula. There are at most $(b+1)^{r-2}$ choices for the other exponents. Thus
\[
              |h_{d+\tau k}(X)|
                    \le \frac{C D}{d\delta_0}e^{C k/d} .
\]
The negative-degree convention is understood. Use (5) of Cycles for moved cycles and the unsigned bound (7) of Translation. Relative to the stated normalization the cost for each cycle type with $f$ moved points is at most
\[
            e^{C_1 n}(C_2/R_0)^{n-f}
                      \prod_{l'\ge2}\frac{1}{c_{l'}!}
                       \left(\frac{C_3^{l'}n^{l'}}{l'D^{l'-1}}\right)^{c_{l'}} ,
\]
where all three constants are independent of $R_0$. When $f\ge n/2$ the sum is negligible by the last estimate of Cycles, Section 2. Otherwise choose $R_0$ sufficiently large once and then use the middle-region estimate for that fixed value. This proves the claimed exterior bound.

## 2. Integration

Use the alternant and the projected angles of [Saddle, Section 2](../tilted-rows/Saddle.md). Their Jacobian is $\sqrt r/((2\pi)^l d^l)$. After setting $y=u/\sqrt n$ take out the positive factors in the first line of (1) except for the local value $\Delta(h)\mathcal H(h)$ and Gaussian integration. The remaining local integrand, before Gaussian normalization, is
\[
 \begin{split}
   &d^j\Delta(e^{(h+i y)/d})\mathcal H(h+i y)\\
   &\quad\cdot\exp\left(
        n(K(h+i y)-K(h)-i\langle x,y\rangle)
          +m(\log t(h+i y)-\log t(h)-i\tau\langle x,y\rangle/d)
                                                   \right).
 \end{split}
\]
In a fixed small complex neighborhood of the real tilt set $x=\nabla K(h)$ for this local expression only. The exponential's argument on $\|u\|\le n^{1/16}$ is
\[
        -B[u,u]/2+i\langle v(h),u\rangle
                +O\big(n^{-1/2}(\|u\|^3+\|u\|^2)\big).
\]
The last term uses $m/(nd)=O(n^{-1/2})$. The bounded complex linear tilt costs at most $e^{C\|u\|}$ against the Gaussian majorant. The analytic amplitudes vary by $O(\|u\|/\sqrt n)$ and $d^j\Delta(e^{h/d})=\Delta(h)+O(1/d)$. Gaussian integration gives
\[
     \frac{(2\pi)^{l/2}\Delta(h)\mathcal H(h)}{\sqrt{\det B}}
        e^{-\langle v(h),B^{-1}v(h)\rangle/2}+O(n^{-1/2})
\]
uniformly on that complex neighborhood, using the bilinear pairing. The error is alternating by permuting $h$ and $u$ simultaneously. By [Saddle, Section 3](../tilted-rows/Saddle.md) it is holomorphically divisible by $\Delta(h)$, and the quotient is $O(n^{-1/2})$ on the real ball by the maximum principle on a circle in a direction separating every pair. All other factors of the leading term are positive and bounded away from zero on that ball. The exterior is negligible even after division by $\Delta(h)$ and the powers of $d,n$. This proves (1), including at exactly equal parts of $\alpha$.

