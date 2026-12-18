# Changing a large site degree by a fixed integer

Local research draft, 15 December 2026. This note supplies the order-one term in a comparison of two log products. The site variable and all letter radii are held fixed in this difference.

Take $d\sim a$, $a\to\infty$, fixed $k\ge1$, and a fixed number of secondary positive letters. The first $k$ letters have radii $X_i=e^{v_i/d}$. Use $e^{w_j/U_j}$ on secondary main letters with $1\le U_j=o(d)$ and $U_j^{-1}\to h_j<1$. Use ordinary variables $Z$ in a small polydisc about zero for any remaining positive letters. Put
\[
          H=\binom{d+k-1}{k-1}\prod_j U_j,\qquad
            s_a=a/H\to s\in[0,\infty).
\]
For $\epsilon=\pm1$ write $L_\epsilon(t)=-\epsilon\log(1-\epsilon t)$. Use the full positive alphabet $V=(X,e^{w/U},Z)$, with exponents in $\mathbb N$ including zero. Define
\[
                  G_f=\sum_{|m|=f} L_\epsilon(s_a V^m).
\]
Use $w_j<0$, and require $s e^{\max v_i}<1$ in the symmetric case. On the simplex of length $k$ use probability measure and for secondary indices put $\mu=\bigotimes_j\mu_{h_j}$ where $\mu_h=h\sum_{n\ge0}\delta_{nh}$ if $h>0$, or Lebesgue measure if $h=0$. At a zero-dimensional list of secondary indices the measure has mass one. Put
\[
         \Psi=\int\!\int_{\Delta_k} s^{-1}L_\epsilon
                               (s e^{v\cdot u+w\cdot t})\,du\,d\mu(t)
\]
using the exponential at $s=0$. When $k\ge2$ let $\Psi_{\rm face}$ use the same expression on the simplex of the last $k-1$ letters, again with probability measure. At $k=1$ set $\Psi_{\rm face}=0$.

**Lemma.** For fixed $q\ge1$, $G_{d+q}-G_d$ is locally bounded with derivatives on a fixed complex neighborhood of each interior point with $Z=0$. As $(v_a,w_a,Z_a)\to(v,w,0)$ there,
\[
     G_{d+q}-G_d\longrightarrow
       q\left(v_1\sum_{i=1}^k\partial_{v_i}\Psi
                                     +(k-1)\Psi_{\rm face}\right). \tag{1}
\]

To prove this, compare $f$ and $f+1$ for $d\le f<d+q$. Pair each monomial of degree $f$ with the one obtained by multiplying by $X_1$. At $Z=0$ the paired difference tends to $v_1\sum_i\partial_{v_i}\Psi$. In fact the linear term is $v_1/d$ times the sum of logarithmic derivatives $tL_\epsilon'(t)$ at the site monomials. Dividing this sum by $a$ gives the displayed limiting derivative by the Riemann computation of [Many, Section 1](../unequal-rows/Many.md), with no main deficits. The sum of second derivative bounds is $O(a)$ on the small complex neighborhood by the same exponential domination. Hence the paired remainder is $O(a/d^2)=o(1)$.

The unmatched monomials have first exponent zero. At $k\ge2$ the count normalization on this face relative to the original one is
\[
                 \binom{d+k-2}{k-2}\bigg/\binom{d+k-1}{k-1}
                                  =\frac{k-1}{d+k-1}.
\]
Thus the same Riemann calculation gives $(k-1)\Psi_{\rm face}$ for the unmatched sum at $Z=0$, and uniform boundedness with small extra variables.

For $k=1$, all the degree $f+1$ of an unmatched monomial must fall on the remaining letters. Write $V_i'=U_i$ on secondary letters and $V_i'=1$ on the $Z$ letters. If there are no remaining letters this sum is zero. Otherwise at least one exponent is at least $c_0 d$ for a fixed $c_0>0$. Classify by such an index $i$. It is determined by all the other exponents, so geometric summation bounds the contribution by
\[
                   C s_a \exp(-c_1 d/V_i')\prod_{j\ne i} V_j'
                      \ \le\ C'\frac{a}{V_i'}\exp(-c_1 d/V_i')=o(1).
\]
Here $V_i'=o(d)$. The bound holds uniformly on the chosen complex neighborhood. For the exterior logarithm one may take local analytic branches at the positive main monomials and use the Taylor series at zero for sufficiently small arguments, as in [Extraction](../harmonic-products/Extraction.md). Cauchy estimates on a smaller neighborhood now give the required derivative bounds, and continuity with a uniform bound on derivatives allows $Z_a\to0$ at any rate. Summing the fixed number of differences gives (1).
