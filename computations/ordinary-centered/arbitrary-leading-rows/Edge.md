# When the second row is just above the degree

Use the [theorem notation](Theorem.md). In this note $m=\lambda_2>a$, $m/a\to1$, $\lambda_3\gtrsim a$ and $\sum_{i>r}\lambda_i=o(\sqrt a)$ for fixed $r\ge3$. We prove eventual strict comparison, with no hypothesis on $b>a$. We use the [exact increments](../singleton-count/Theorem.md), including [Peng's finite strip lemma](https://hexagonmath.org/pdf/2612.01518v1#page=5). Here a horizontal strip can change the scales of the diagram. We compute the scales on what remains.

## 1. Moving the cut

Put $\omega=(\lambda_2,\lambda_3,\ldots)$ with trailing zeros understood, $n=a+1$, $D=m-n\ge0$. At real $0\le v\le n$ set
\[
           \rho_i(v)=\max\big(\omega_{i+1},\,\min(\omega_i,D+v)\big).
\]
This removes $n-v$ boxes greedily from the top rows in order, with capacities $\omega_i-\omega_{i+1}$. The formula follows by counting each column once above the cut $D+v$. For integral $v$ this gives a horizontal strip. The largest remaining part at $v=0$ is $\omega_2\asymp a$ eventually since $D=o(a)$.

Use the unique positive solution
\[
         N=\prod_{i=1}^{r-1}\max(1,\rho_i(0)/N).
\]
Thus $N\gtrsim\sqrt a$ and $N=O(a^{(r-1)/r})=o(a)$ by bounding the product above in terms of the largest part. Take subsequences with limits of all scales used below. Let $d$ count the positive extended limits of $\omega_i/N$ for $1\le i\le r-1$. There are at least two. Then $\sigma=(\omega_{d+1},\ldots)$ has $p=|\sigma|=o(N)$. Set
\[
 R_i=\max(1,\rho_i(0)/N)\quad(1\le i\le d),\qquad R=R_1,\quad B=N/R .
\]
We have $\prod_{i=1}^d R_i=N$, $R\asymp a/N\to\infty$, $B\ge1$ and $H=a/R\asymp N$. All formulas for $v=VN$ below are for $V$ in a fixed compact subinterval of $(0,\infty)$. The endpoints of that interval will be chosen in Section 2.

* The suffix $\sigma$ is unchanged, and $\rho_1(v)=\omega_2$.
* Each $\rho_i(v)/(N R_i)$ for $i\le d$ stays bounded above and away from zero. Indeed the increase is at most $v$ and $\rho_i(v)\ge\min(\omega_i,v)$. At $R_i\to\infty$ its limit is one.
* For $R_i$ bounded, let $t_i(V)=\lim\rho_i(VN)/(N R_i)$. These functions are continuous on the open positive half-line by the cut formula. All but at most one stay bounded as $V\to\infty$, since $\omega_{i+1}\le\rho_i(0)$. The possible exception is $O(1+V)$. For diverging $R_i$ put $t_i(V)=1$.

Use $Q=Q_{2,a}$ from [Integral](../singleton-count/Integral.md) with the suffix $\sigma$ and $d$ principal variables. The proofs there apply at scales $R_i$ with prescribed slopes $\rho_i(v)$, $i\le d$. Indeed the input is the product of the scales, compact positive normalized slopes, $R\to\infty$, $a/R\to\infty$, $p=o(N)$ and a polynomial bound for $a$ in $N$. The equations determine a continuous branch of real spatial tilts on each compact $V$ interval. Denote the full count mean at this point and count log $-\xi$ by $g(V,\xi)$.

## 2. Choosing the count parameter

Let $k\ge1$ be the number of diverging $R_i$. For fixed $V>0$ use the limiting pressure
\[
  \Psi=\int -\log(1-e^{-\xi-w\cdot y})\,d\nu(y),\qquad
       -\partial_{w_i}\Psi=t_i(V).
\]
The measure is Lebesgue on the $k$ continuous axes and $h_i$ times counting measure on $h_i\mathbb N$ on the others, $h_i=\lim 1/R_i$. Parameters in this paragraph are limiting parameters. Write $G=-\partial_\xi\Psi$. Explicitly, with
\[
  J_l=e^{-l\xi}\prod_{i\le k}(l w_i)^{-1}
       \prod_{i>k}\frac{h_i}{1-e^{-l h_i w_i}},
\]
we have $\Psi=\sum_{l\ge1}J_l/l$ and $G=\sum_{l\ge1} J_l$. At $\xi=0$ use $G$ only for $k\ge2$. All constants in the following bounds can be taken independent of $V>0$ and $0\le\xi\le1$ in their indicated domains.

Since $w_i=\Psi$ for $i\le k$ by the mean equations, $J_1\ge c\Psi^{-k}$. And $J_l\le J_1 l^{-k}e^{-(l-1)\xi}$, so $\Psi\asymp J_1\gtrsim1$. Testing the minimized objective $\Psi+w\cdot t$ gives
\[
      \Psi\le C\sqrt{1+V},\qquad
      c\le G\le C\sqrt{1+V}
       \begin{cases}
          1 & k\ge2,\\
          1+\log(1/\xi) & k=1,\quad \xi>0 .
       \end{cases}                                                 \tag{1}
\]
For the test take $w_1=\sqrt{1+V}$, the possible exceptional discrete price $(1+V)^{-1/2}$ and all others one. The pressure stays bounded at this test point by the series above. For any discrete direction the $l=1$ term of the mean gives $t_i(V)\ge J_1 h_i/(e^{h_i w_i}-1)$. Thus in particular when $k=1$,
\[
                        h_2 w_2\ge c/(1+V).                        \tag{2}
\]

We now specify the finite count log.
* If $k\ge2$ then $B\to\infty$. Use
\[
  \xi=
   \begin{cases}
     (\log N)^{1/4}/R & B/\log N\to\infty,\\
     e^{-\sqrt B} & B=O(\log N)
   \end{cases}
\]
on the corresponding subsequences. Then $\xi\to0$, $\xi R\to\infty$ and $g(V,\xi)/N\to G(V,0)$ on compact $V$ intervals. For the last assertion the non-axis contributions at small costs are uniformly integrable by the $O(Nh^2)$ bound of Integral. The first axis costs $O(R(1+\log(1/\xi)))=o(N)$, using $\log R=O(\log N)=o(B)$ in the first case and $\sqrt B=o(B)$ in the second. The marked term costs $O(p)=o(N)$.
* If $k=1$ then $B$ stays bounded. Use a sufficiently small fixed $\xi>0$ and $g(V,\xi)/N\to G(V,\xi)$ by ordinary exponential summation. The size of this fixed $\xi$ will be specified by the strict inequality in Section 3.

By (1), a sufficiently small fixed $V_0>0$ and a sufficiently large $V_1$ give opposite signs of $g(V,\xi)/N-V$ at the endpoints for all large $a$. For $k\ge2$ choose $V_1$ fixed, and for $k=1$ one may use $V_1=C_1(1+\log(1/\xi))^2$ with fixed $C_1$ large. Fix $\xi$ in the latter case before taking the finite limit. By continuity solve $g(V,\xi)=V N$, then round $v=VN$ to a neighboring integer and retune the spatial variables. The count error is $o(D_{\rm var})$ with $D_{\rm var}$ the standard deviation scale $D$ of Integral. Indeed each prescribed normalized spatial slope moves by $O(1/N)$, giving a scaled parameter change $O(1/N)$ and a count error $O(D_{\rm var}/\sqrt N)$ by the Hessian estimates. Integer cuts do not affect the suffix.


## 3. Comparing the exponent

Write $\alpha_i=w_i/R_i$ for the finite ordered prices and $L(t)=\log Q(e^{-t},x)$ at the chosen fixed spatial radii $x_i=e^{-\alpha_i}$. In applying [Strip, (1)](../singleton-count/Strip.md) use the capacities of the original $\omega$. The upper bound needed is the first one there, with principal exponents $\omega_1,\ldots,\omega_d$. Its proof uses $H\gg\log N$ with diverging ratio and a polynomial number of main strip lists. In particular it permits $\omega_i$ much larger than $\rho_i(v)$ on an individual axis. The greedy strip comparison gives
\[
       C_j(x)-\sum_{i=1}^d\alpha_i(\omega_i-\rho_i(v))
                              \ge v\alpha_2\qquad (j\ge n).         \tag{3}
\]
Indeed the first row's capacity has already been exhausted when leaving $\rho_1(v)=\omega_2$. The additional removals cost at least $\alpha_2$ each, even allowing extra boxes at the last price.

The finite rank bound (4) of [the preceding theorem](../singleton-count/Theorem.md) applies with $v\gtrsim N$, $\ell(\omega)=o(N)$ and $|\omega|+m=O(a)$. Thus [Integral, (5)](../singleton-count/Integral.md) gives the lower bound for $K_n$ as in [Strip, (2)](../singleton-count/Strip.md). After canceling $D_\sigma$ and the common spatial weight, we have
\[
            T_j/K_n\le N^{C}\exp\{L(0)-L(\xi)-v\xi-v\alpha_2\}.    \tag{4}
\]
The positive lower bound on $K_n$ is part of the local formula.

**At $k\ge2$** the tilted log cost $L(0)-L(\xi)-v\xi$ is at most
\[
      C\{N\xi^2(1+\log(1/\xi))+R\xi\}
                                  +o(\xi D_{\rm var}).             \tag{5}
\]
To see this integrate $tL''(t)$ from zero to $\xi$ and include the count rounding error. In the proof of Integral, (4), the non-axis estimate may be taken as $C N(1+\log(1/t))$ for $0<t\le1$. Sum the dyadic intervals above $t$ and use the total $O(Nt^2)$ modes below it. The axis estimate and the $O(p)$ marked bound are unchanged. The square of $\xi D_{\rm var}$ is bounded by a constant times the expression in braces.

If $B/\log N\to\infty$, (5) is $o(B)$ by $R\gtrsim N^{1/d}$, since $N(\log N)^{3/2}/R^2=o(B)$ and $(\log N)^{1/4}=o(B)$. Now $v\alpha_2\ge v\alpha_1\gtrsim N/R=B$ suffices.

If $B=O(\log N)$ and $B\to\infty$, we have $R_2\le B$, so $v\alpha_2\gtrsim N/B$. Here (5) is $o(N/B)$ using $\xi=e^{-\sqrt B}$ eventually. In both cases the difference dominates $\log N$.

**At $k=1$** take limiting parameters, with fixed $\xi$ and $V$ in the chosen interval. The gain $v\alpha_2/N$ is bounded below in the limit by a positive constant independent of small $\xi$, by (2) and $V\ge V_0$. At fixed spatial parameters the limiting cost divided by $N$ is at most
\[
 \Psi(0,w)-\Psi(\xi,w)
   \le e^\xi J_1\sum_{l\ge1}\frac{1-e^{-l\xi}}{l^2}
   \le C\sqrt{1+V_1}\,\xi(1+\log(1/\xi)).
\]
The pressure convergence at zero concerns values, so the singular count derivative does not enter. The marked variation is $o(N)$ by (2) of Integral. The displayed upper bound tends to zero with $\xi$, since $V_1=C_1(1+\log(1/\xi))^2$. Choose $\xi$ sufficiently small that it is less than half the uniform lower bound for the gain. This fixes the interval and all finite parameters used above.

There are at most $m=O(a)$ nonzero cap increments. Thus (4) proves $K_{a+1}>\sum_{j>a} T_j$ and hence $T>S$.

