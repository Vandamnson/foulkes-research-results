# The count when the first spatial direction is much longer

Assume [the theorem hypotheses](Theorem.md) with $B=O(\log N)$, still $B\to\infty$. Use $Q=Q_{1,a}$, $\rho=\mu$ in [Integral](Integral.md). Then $R=N/B$, $R_i=O(B)$ for $i>1$. Write $g(\xi)$ for the full count mean at the spatial solution with $z=e^{-\xi}$. The marked factor is included. The first direction is separated, with price $u/R$, $u\asymp1$. Let $g_0=g(0)$.

## 1. A contribution away from the first axis

For every fixed $C_0$ there is $c>0$ such that for $0\le\xi\le C_0$ at any spatial parameters in the compact price ranges used in Integral,
\[
     \partial_{\log z}\log Q(z,x)
         \ \ge\ \frac R u\log\frac1{\xi+1/R}+ cN .                 \tag{1}
\]
Indeed the axis modes of index one through $\lfloor R\rfloor$ already give the logarithmic term with an error $O(R)$. Use $1/(e^v-1)=1/v+O(1)$ on bounded positive intervals and integral comparison. There are order $N$ other modes in the box used in Integral since $N/R\to\infty$. Their mean contribution is bounded below per mode. The marked derivative is $O(p)=o(N)$, and $R=o(N)$.

Also $g_0=O(N+R\log R)$ by the non-axis small-cost estimate of Integral, (4), applied to the mean and by summing the axis separately. In the present range $g_0=O(R\log N)$.

## 2. An active count

First take a subsequence with $(g_0-a)/R\to+\infty$. Let $q=b-a$, choose a small fixed $\delta>0$, and use
\[
       h=\min(q,\lfloor\delta N\rfloor,\lfloor(g_0-a)/2\rfloor),
                                    \qquad n=a+h .
\]
For large $N$ we have $h\ge\min(q,\lfloor R\rfloor)$ and $g_0-n\gg R$ with diverging ratio. Monotonicity in the site number gives $T\ge M_{n,a}$.

Solve $g(\xi)=n$ using Integral, Section 3. An endpoint $C_0$ can be fixed first since $a/N$ is bounded below. The solution has $\xi R\to\infty$. Otherwise integration of the upper derivative bound there up to $O(1/R)$ gives a count drop $O((N\log N+R^2)/R)=O(R)$. By (1), choosing $\delta<c/2$,
\[
                 \xi \ \ge\ c_1 e^{-uH+c_2 B},
                     \qquad B e^{-uH}=o(\xi).                     \tag{2}
\]
Indeed $n\le a+\delta N$ and $\xi+1/R\sim\xi$. This is where the gain from all non-axis sites enters.

## 3. Taking the difference before inversion

Use the averaged target radii in Integral, (5). The first radius is unchanged. Write $Z_0=e^{-\xi+i\phi}$ for the count variable and $X$ for the spatial variables on the tori. By (2) of Theorem the coefficient for $M_{n,a}-M_{a,b}$ has the common integrand for (1) of Integral at exponent $n$ with extra factor
\[
     \frac{1-Z_0^h\,Q_{1,b}(Z_0,X)/Q_{1,a}(Z_0,X)}{1-Z_0}.          \tag{3}
\]
Use this quotient only on the fixed near chart where $M_{1,a}$ does not vanish. On its complement take the difference as two products.

The ratio in the numerator has a log of modulus at most $C\min(q,R) B e^{-uH}=o(h\xi)$ on the chart. Use (3) and the marked cap estimate of Integral. Put $z=e^{-\xi}$. Divide (3) by its positive comparison factor $(1-z^h)/(1-z)$. The result is $1+o(1)$ on compact scaled angular sets, with a polynomial bound in the scaled count angle $y=D\phi$ throughout the chart. To check this, $|1-Z_0|\ge1-z$ and $\phi/\xi\to0$ on compact sets by $D\xi\to\infty$. If $h\xi$ diverges the second term of the numerator is uniformly negligible. If $h\xi$ stays bounded, use $|1-e^{ih\phi}|\le h|\phi|$ and $1-z^h\gtrsim h\xi$. The error in the normalized numerator is $o(1)+O(|y|/(D\xi))$. These estimates include the case $h=1$.

Off the chart the normalized pure product has exponential decay $e^{-c_3 N}$ by the box estimate. The extra layers cost at most $\exp(o(h\xi))$ and the real-normalizer bounds for the marked products cost $e^{o(N)}$ including the real cap change. Also $(1-z)^{-1}=O(R)$. These losses are harmless even after alternating normalization. The polynomial bound on the chart is sufficient by the moment bounds in Integral. Thus
\[
 M_{n,a}-M_{a,b}\ \sim\
  D_\sigma Q_{1,a}(z,x_*) z^{-n} x_*^{-\mu}
                 \frac{\mathcal A}{D}\frac{1-z^h}{1-z}>0 .
\]
Here $x_*$ denotes the averaged spatial radii. This proves the comparison whenever the excess of $g_0$ over $a$ divided by $R$ tends to infinity. For all other sequences it suffices by passage to subsequences to take $g_0-a\le C R$ and use [the first singleton](Pole.md).

