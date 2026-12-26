# The positive character of the square increment

Use the notation of [the main draft](Proof.md) and write $\alpha=(b+j-k,\kappa)$, $|\kappa|=k$, $\beta=(b-\delta,\gamma)$, $|\gamma|=g$, $j=g-\delta\ge0$. We work at even $b$. The calculations here only require $b\ge 2g+3j$ when the labels and site lengths are valid, and $b\ge g$ for the kernel calculation at $j=g$.

## 1. Finite support

Let $X,Y$ be alphabets and $W_l=h_l(X)h_l(Y)$. The [mixed formula](../mixed-center/Mixed.md#1-rational-cauchy-identity) with site degree zero gives
$$
         C-S=[s_\alpha(X)s_\beta(Y)]\,
                        \prod_{x\in X,y\in Y}(1-xy)\,
                         h_b\left[\sum_{l\ge1}W_l\right].             \tag{1}
$$
Indeed $W_0=1$ and subtraction removes the terms with at least one such site.

Each of the $b$ sites in (1) costs at least one unit in both alphabets. If $d$ sites have degree at least two, then $d\le j$. The remaining sites give $h_{b-d}[XY]=\sum_{\mu\vdash b-d}s_\mu(X)s_\mu(Y)$. Any contributing $\mu$ is contained in both labels by the Littlewood–Richardson rule. The tail of $\mu$ has size at most $g$, so $\alpha_1\ge b-d-g$. Hence $k\le g+2j$. This bound holds before any stabilization of the formula.

## 2. Extracting the two tails

For new alphabets $V,W$ define a positively graded character $\mathcal A$ as the symmetric algebra on these generators:
$$
\begin{array}{c|l}
\text{degree in }q & \text{character}\\ \hline
0 & h_1(V)h_1(W)\\
1 & h_u(V)h_v(W),\quad 0\le u,v\le2,\quad\max(u,v)=2\\
m\ge2 & h_u(V)h_v(W),\quad 0\le u,v\le m+1 .
\end{array}                                                         \tag{2}
$$
Here $h_0=1$. The total grading adding the two alphabet degrees to the degree in $q$ is strictly positive on every generator.

**Formula.** For $b\ge j+k+g$ we have
$$
                   C-S=[q^j s_\kappa(V)s_\gamma(W)]\,\mathcal A .       \tag{3}
$$
This includes the entire possible support in Section 1 when $b\ge 2g+3j$.

To extract the tail label $\nu$ from a homogeneous symmetric function, evaluate on $1+V$, multiply by $\prod_{v\in V}(1-v)$ and take $[s_\nu(V)]$. This gives the coefficient with first row equal to the total degree minus $|\nu|$, provided this forms a partition. Indeed in the Weyl numerator that first row gives the largest shifted exponent, so only the first position of a contributing alternant can supply it. Homogeneity restores the power of the first letter after setting it to one. Use this operation on both alphabets in (1).

Write $z$ for the number of sites and use $q$ for the amount above one per site. The transformed right side is the coefficient of $z^b q^j s_\kappa(V)s_\gamma(W)$ in
$$
 \prod_{v\in V}(1-v)\prod_{w\in W}(1-w)
 \prod_{x\in 1+V,y\in 1+W}(1-qxy)
 \ \operatorname{Sym}\left[
         z\sum_{m\ge0}q^m\sum_{0\le u,v\le m+1}h_u(V)h_v(W)\right].
                                                                    \tag{4}
$$
The ground term $m=u=v=0$ supplies $1/(1-z)$. Every other site uses at least one unit of the combined grading. At this coefficient at most $j+k+g$ such sites are possible, so deleting the ground term and setting $z=1$ gives exactly the same answer. Now the first two products remove the two linear terms at $m=0$. The last product removes all four terms at $m=1$ with $u,v\le1$. This leaves (2), proving (3).

## 3. The kernel inside the increment

Take $\delta=0$, so $j=g$. By Pieri a contributing type in the definition of $L_{\alpha,\gamma}$ must have $\alpha_1\ge b$, hence $k\le g$. For $b\ge g$ and valid $\alpha$,
$$
 L_{\alpha,\gamma}=[q^g s_\kappa(V)s_\gamma(W)]\,
      \mathcal B,\qquad
 \mathcal B=\operatorname{Sym}\left[
       \sum_{m\ge2}q^m\sum_{0\le u\le m} h_u(V)h_m(W)\right].          \tag{5}
$$
To see this apply the same first-row extraction on the excess side only. The factor $h_b(1+V)=\sum_{v=0}^b h_v(V)$ cancels $\prod(1-v)$ through degree $k\le g\le b$. Each remaining symmetric power on that side contributes $\sum_{u\le m}h_u(V)$. At $k>g$ both sides of (5) vanish by degree.

The generators in (5) are a subset of those in (2). Their symmetric algebra includes equivariantly as a direct summand by taking degree zero in every other generator. Thus $C-S\ge L_{\alpha,\gamma}$ throughout the required range. When $\delta=1$ positivity is immediate from (2) and the support bound.

For strictness take $\delta=0$, $g\ge2$, $\kappa=\gamma$. Use the scalar generator of degree $g$ and degree $g$ in the symmetric algebra on $h_1(V)h_1(W)$, the latter at $q$ degree zero. This contributes one by ordinary Cauchy and is disjoint from (5) by its generator degrees. This proves the strictness assertion in the main draft. $\square$
