# The range with $B/\log N\to\infty$

We apply the horizontal strip method of [Peng, Section 6](https://hexagonmath.org/pdf/2612.01518v1#page=14) using the [dimension-explicit finite bounds](Theorem.md) and the [exact smaller-label calculation](Integral.md). Here $H/\log N\to\infty$ as well. We prove $K_{a+1}>\sum_{j>a} T_j$.

## 1. Upper bounds without enumerating smaller labels

Use $Q=Q_{2,a}$. Let $x$ be ordered real spatial radii at the scales of Integral, with $\alpha_i=-\log x_i$ nondecreasing. An admissible main strip takes $r_i$ boxes in row $i$, with $0\le r_i\le\mu_i-\mu_{i+1}$, using $\mu_{d+1}=\sigma_1$ or zero if absent. Let $C_j(x)$ be the minimum of $\sum_i\alpha_i r_i+k\alpha_d$ with these constraints and $k=j-\sum r_i\ge0$. We allow any nonnegative $k$ in this minimum, including values beyond the smaller partition's capacity. For $a<j\le\mu_1$ we have
\[
 \begin{aligned}
 T_j&\le N^C D_\sigma\, x^{-\mu} e^{-C_j(x)} Q(1,x),\\
 T_j&\le N^C D_\sigma\, x^{-\mu} e^{-C_j(x)} z^{-(a-1)} Q(z,x)
            \qquad(z=e^{-\xi},\ \xi_0\le\xi\le C_0),              \tag{1}\\
 \xi_0&=(\log N)^{1/4}/R .
 \end{aligned}
\]
Indeed apply Pieri to (3) of Theorem and its alternative. For fixed main removals $r$ write $\theta=\mu-r$. Every remaining shape $(\theta,\sigma')$ occurs at most once, and $\sigma/\sigma'$ is a horizontal strip of size $k$. In the split alphabet $X,Z$, a copy of this shape contributes at least $x^\theta$ to the coefficient of $s_{\sigma'}(Z)$ at $X=x$ by the top-row branching choice. Thus the sum for these main removals is at most
\[
         x^{-\theta}[s_\sigma(Z)]\, h_k(Z) E(x,Z)
\]
or the expression with the alternative character. This uses positivity and Pieri in the smaller alphabet. Sum the generating series of $h_k(Z)$ at the bounded parameter $v=e^{\alpha_d}$, paying $v^{-k}$. The product $\prod_i(1-vZ_i)^{-1}$ changes the marked log by $O(p/N)$ by Integral. The combined cost from the removed boxes is at most $e^{-C_j(x)}$. There are only polynomially many main removal lists, independent of the number of smaller parts. In the second upper bound sum the character on $a-1$ sites at radius $z$ by positivity in the same manner. The empty and pure singleton modes cost at most $N^C$, since $1-z\gtrsim 1/R$. The remaining changes from $Q$ are uncapping, omitting the signed small prefactors and possibly including singleton small letters. Section 1 of Integral bounds all of them. In particular the full scalar $e^J$ of Integral, (2), is kept on both sides of the comparison.

## 2. Choosing a strip and a count

Put $n=a+1$. For $0\le v\le n$ remove $n-v$ boxes from $\mu$ greedily in row order subject to the main capacities in Section 1. Call the removal vector $r(v)$, and put $\rho(v)=\mu-r(v)$. This is continuous and piecewise linear for real $v$. For integral $v$ it removes a horizontal strip from $(\mu,\sigma)$ leaving $(\rho(v),\sigma)$. Since $\liminf\mu_1/a>1$ and $\sigma_1=o(N)=o(\mu_1)$, the strip fits. Each affected row has $\mu_i\ge\mu_1-n\gtrsim\mu_1$ by telescoping the preceding capacities. The spatial estimates in Integral therefore apply, since each affected row after removal is at least $\mu_1-n$ by the same telescoping, hence remains comparable to the first original row. Solve the spatial equations for $Q$ at $z_0=e^{-\xi_0}$ and slopes $\rho(v)$. Let $g(v)$ be the resulting count mean, including the marked log derivative. It is continuous in $v$ and $\gtrsim N$ throughout by Integral.

If $g(n)\le n$, solve $g(v)=v$ by continuity. Round to a neighboring integer in $[0,n]$, still denoted by $v$, and solve the spatial equations again at $x$ for these slopes. The count error is $o(D)$. Indeed the slope change in the scaled spatial equations is $O(1/R_i)$, so the parameter change is $O(1/(N R_i))$ and the mixed derivative is $O(D\sqrt N)$ by the Hessian bounds. Thus (4) of Theorem and (5) of Integral give
\[
        K_n\ge N^{-C} D_\sigma\, Q(z_0,x) z_0^{-v} x^{-\rho(v)}.    \tag{2}
\]
The rank condition holds since $v\gtrsim N$.

At these same spatial radii put $L(t)=\log Q(e^{-t},x)$. By (4) of Integral and the marked derivative bound,
\[
 \begin{aligned}
   L(0)-L(\xi_0)-v\xi_0
       &=\int_0^{\xi_0}t L''(t)\,dt+o(D\xi_0)\\
       &\le C(N\xi_0^2\log N+R\xi_0)+o(D\xi_0)=o(B).
 \end{aligned}
\]
Here $N\xi_0^2\log N=B(\log N)^{3/2}/R=o(B)$, $R\xi_0=(\log N)^{1/4}$ and $D^2\xi_0^2=O(N\xi_0^2\log N+R\xi_0)$. 
## 3. Keeping the full strip cost

Since the remaining slopes are decreasing, the resulting prices are nondecreasing by Integral. The greedy removal minimizes cost at fixed size by filling cheapest capacities first. All further removals, including the relaxed ones at price $\alpha_d$, have cost at least $\alpha_1\asymp1/R$ per box. Therefore for every $j\ge n$,
\[
 C_j(x)-\sum_i\alpha_i r_i(v)\ge (j-n+v)\alpha_1\gtrsim N/R=B.      \tag{3}
\]
This does not pay a relative error on the common strip, which may be much longer than $N$.

The common factors in the first upper bound of (1) and the lower bound (2) cancel, leaving $T_j/K_n\le N^C\exp(-cB+o(B))$. There are at most $\mu_1=O(NR)$ steps and $B/\log N\to\infty$, as required.

Finally if $g(n)>n$ keep $\rho=\mu$ and increase $\xi$ until the count equals $n$. Section 3 of Integral gives the required decrease and an upper endpoint $C_0$ independent of $N$. The analogue of (2) at this $z$ and $v=n$ holds again. With the second upper bound in (1) it gives $T_j/K_n\le N^C z^{n-a+1} e^{-C_j(x)}\le N^C e^{-cH}$. This suffices for the same summation.

