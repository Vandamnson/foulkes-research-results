# Extracting the upper coefficient with a varying trace

Assume [Integral, (2)](Integral.md). Keep the notation of [the separated-scale Fourier formula](../intermediate-rows/Fourier.md), now allowing $h=1,2$ as in [Extension](../volume-gain/Extension.md). The finite real saddle $w_*$, exponents $b_i=\alpha_i+r-i-\mu$, scales $d_i$ and Hessian $\mathcal B$ are those of [Contour](../intermediate-rows/Contour.md). Put $z_*=H_2(w_*)/H(w_*)^2$. With $X_i=e^{w_{*,i}/d_i}$, the result we need is
\[
   [s_{(\alpha,\beta)}]h_n[h_d]\asymp
        \frac{Z_N(z_*)}{n!}\,
           H(w_*)^n\prod_i X_i^{-b_i}\,
             D^{-(h-1)}\prod_{i>h}A_i^{-1}\,
                        n^{-(r-1)/2}\Delta(X)>0 .                 \tag{1}
\]
Here $N=n-r$ and $Z_N$ is the unnormalized weight-space trace in [Trace](Trace.md). The constants may depend on the parameters and the subsequential limits. We give the extra argument required when the ratios between the ordinary dimension $J$ and $Z_N$ need not be bounded.

## 1. Exterior estimates

Use $y$ for the projected scaled angles of Fourier. On $\|y\|\le c_1$ with sufficiently small fixed $c_1$, (2) of Trace bounds the modulus of the integrand, relative to the extracted real factor with $Z_N(z_*)$ in (1) and before the alternant, by
\[
                      C e^{-c n\|y\|^2+C\omega\|y\|}.
\]
This uses the uniform positivity of the real log Hessian of $H$ and the fact that the phases of the centering powers have modulus one. In particular the region $n^{-1/2+1/16}\le\|y\|\le c_1$ remains superpolynomially small because $\omega=O(\sqrt n)$.

On the other two regions of [Fourier, Section 2](../intermediate-rows/Fourier.md), the bound relative to $J$ still decays exponentially in $n$. On the compact exterior normalize by $(1-\eta)H(w_*)$ and take $a_0=0$, as there. The uncentered estimate of [Lower, Section 2](../intermediate-rows/Lower.md) costs at most $e^{\epsilon n+C_\epsilon S}$ in addition to its centered moment bound, with arbitrarily small fixed $\epsilon>0$ chosen after $\eta$. Its high-degree estimate applies with the same variation and support bounds. The profile total now costs $e^{O(1+\omega)}$ and the $f\ge n/4$ part is still $e^{-c n\log n}$ as proved in Integral. All cap violations in the low-degree sum remain negligible by the estimate in Integral, Section 4, with the same extra $e^{\epsilon n}$ allowed. For larger angles use the same separated-pair bound as in Fourier, including the single first letter case described in Extension. Fixed large angle cutoff and the same profile total give exponential decay. The cost $J/Z_N(z_*)\le e^{C\omega}$ is harmless there.

## 2. Integration one eigenvalue at a time

Use (9) of Trace on the local region. The integrated contribution of the remainder is negligible after normalization by $Z_N(z_*)$. Indeed $Z_N(z_*)\ge J e^{-C\omega}$, and the measure and alternant cost at most fixed powers of $n$ by [Contour, (7)](../intermediate-rows/Contour.md). Take the arbitrary constant $L$ of Trace (9) sufficiently large.

Put $p=r-1$ and $Q(w)=\Delta(e^{w_i/d_i})\prod_{i<j}d_j$. Use $F=\log H$ on the local neighborhood. After extracting the real exponential, powers and measure as in [Fourier, Section 3](../intermediate-rows/Fourier.md), take out the factor $d_{K,\xi} e^{z_*\xi}$ for a summand in (9). Its remaining normalized local integral at $w=w_*$ is
\[
 \int_{\|u\|\le n^{1/16}}
      e^{n(F(w+i y)-F(w)-i\langle\nabla_E F(w),y\rangle)
                            +\xi(z(w+i y)-z(w))}
                       A_{K,\xi}(w+i y)Q(w+i y)\,du ,
                       \qquad y=u/\sqrt n .
\]
Continue precisely this expression in $w$ on a fixed small complex neighborhood in the gauge. In particular the subtraction $z(w)$ varies with $w$. Both $F$ after subtracting its constant log scale and $B z$ are analytic and bounded on a fixed larger neighborhood by the upper contour estimates. Since $|\xi|\le n^2/2$, put
\[
             v_\xi(w)=\xi\nabla_E z(w)/\sqrt n,\qquad
                     \|v_\xi(w)\|\le C\omega/\sqrt n=O(1).
\]
The exponent is
\[
     -\tfrac12 \mathcal B(w)[u,u]+i\langle v_\xi(w),u\rangle
                        +O(n^{-1/2}(\|u\|^3+\|u\|^2)).
\]
Here $\mathcal B(w)=F''(w)|_E$ has positive real part on real directions. The remainder is $o(1)$ on this domain. Integrate using a Gaussian majorant times $e^{C\|u\|}$ and use the uniform derivative bounds on the analytic amplitudes on smaller neighborhoods. The result is
\[
    \frac{(2\pi)^{p/2} Q(w) A_{K,\xi}(w)}
            {\sqrt{\det\mathcal B(w)}}
        \exp\left(-\tfrac12\langle v_\xi(w),
                          \mathcal B(w)^{-1}v_\xi(w)\rangle\right)
                                      +O(n^{-1/2}).                \tag{2}
\]
The bilinear pairing extends analytically, and the square root is positive at real tilts. The linear phase can have a nonzero limiting coefficient at $\omega$ of order $\sqrt n$. Its Gaussian factor is bounded below by a positive constant on the real ball.

As in [the analytic division step](../row-scales/Integration.md), the error in (2) alternates under exchanges of coordinates in a common scale group with equal limiting parameter values. All the new amplitudes are symmetric there with uniform bounds independent of $K,\xi$. Divide by the product of those parameter differences on an invariant complex neighborhood. The maximum principle on a complex line separating these coordinates gives a uniform bound $O(n^{-1/2})$ for the quotient on a smaller neighborhood. Since the other scaled differences stay away from zero at $w_*$, the error is $O(n^{-1/2}Q(w_*))$ there. This holds even for tied parts of the label.

At the real tilt the leading coefficient after removing $Q(w_*)$ is positive and bounded above and below uniformly in the summand. The extracted $d_{K,\xi}e^{z_*\xi}$ are positive and their sum is $(1+o(1))Z_N(z_*)$ by Section 4 of Trace. Restore the measure and alternant scales, and use Section 1 to obtain (1).

