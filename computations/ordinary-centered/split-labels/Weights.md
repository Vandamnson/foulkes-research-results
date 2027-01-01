# Comparing scalar weights before and after a split

Assume the low-growth conditions of [Budget, Section 2](Budget.md#2-the-remaining-case), including (1)–(3) there. Thus the input profile $\rho$ has one or two long rows, the ambient first row has length $N-e$, and the total size of the other profile rows is $O(h)$. Put
$$
                        t=\lfloor h/L\rfloor .
$$
We change $O(t)$ boxes to obtain an output profile $\omega$ of support $e'$, with $a(\omega)>0$ at the same lower partition $\nu$. In each changed profile group the shape either increases or decreases by inclusion. In particular $e'=e+O(t)$, so $E-e'$ exceeds $0.2hL$ for large $K$. The same inequality holds at $e$.

## 1. Choosing a radius using the output

Use the hook products $D_{\rho,N}$ and $D_{\omega,N}$ of [Budget](Budget.md). For some choice of
$$
                    1/2\le\gamma\le\beta+o(1),\qquad
                                 z=\exp(-\gamma/h)
$$
we have
$$
 \begin{aligned}
     D_{\rho,N}[K-1]&\le z^{1-K}D_{\rho,N}(z),\\
     D_{\omega,N}[K-1]&\ge
             \exp(-o(t))\,z^{1-K}D_{\omega,N}(z).
 \end{aligned}                                                       \tag{1}
$$

Indeed under the probability distribution proportional to the weights of monomials in a hook product, the degree is the initial exponent plus a sum of independent geometric counts times the hook lengths. At $\gamma=\beta$ the new mean is at most $K+o(h^2)$. To see this, the old mean has this bound and a single box change costs $O(h)$ in mean. The shift of the initial exponent is bounded by the height, which is $O(h)$ since the old heights are below $2h$ and $t=o(h)$. In a row or column, incrementing hook lengths by one changes the sum of $d/(\exp(\beta d/h)-1)$ by at most $h/\beta$ by monotonicity and distinctness. The hook of the added box has the same bound. Apply this observation also to changes in the ambient first row, performing additions before deletions if necessary.

At $\gamma=1/2$, the ambient first row alone gives mean greater than $K$ for large $K$, since it has all hook lengths through $E-e'$ in its terminal segment. At $1/2\le\gamma\le3$ the variance of the output degree is of order $h^3$. Indeed the ambient row contributes at most
$$
               \sum_{d\ge1}d^2 e^{-\gamma d/h}/(1-e^{-\gamma d/h})^2
                         =O(h^3)
$$
by a Riemann sum, and at least a positive multiple of $h^3$ from lengths between $h$ and $2h$. The same upper bound applies to each other long row. The remaining $O(h)$ hooks contribute $O(h^2)$ each. These statements persist after changing $O(t)$ boxes. Since the derivative of the mean in $\gamma$ is minus the variance divided by $h$, we may choose $\gamma$ in the indicated range with mean $K-1-h^{7/4}$.

Chebyshev puts probability $1-o(1)$ in the interval $[K-1-2h^{7/4},K-1]$. The coefficients are nondecreasing by the factor for a hook of size one. Bounding the interval sum by its length times the last coefficient times the largest power weight gives the second estimate in (1), since $h^{3/4}+\log h=o(t)$. The first just uses positivity.

At these radii we may omit the ambient first row in a ratio at a cost $\exp(o(t))$. More precisely, with $P(z)=\prod_{d\ge1}(1-z^d)^{-1}$,
$$
                D_{\rho,N}(z)=\exp(o(t))P(z)\prod_{j\ge1}S_{\rho_j}(z)
                                                                         \tag{2}
$$
and the same holds for $\omega$. The hooks of the first row are distinct and include all lengths through $E-e\ge0.2hL$. The missing factors have total logarithm at most $O(h\exp(-0.1L))=o(t)$ by the geometric series. The extra shift in the initial exponent of the first group is its size $n_1\le e$, costing $O(L)$ in the logarithm. This proves (2).

## 2. The cost of adding boxes

For $f^\lambda$ the number of standard tableaux and $n(\lambda)=\sum_i(i-1)\lambda_i$, the hook formula reads
$$
    S_\lambda(z)=z^{n(\lambda)}\frac{f^\lambda}{|\lambda|!}
                    \prod_{d\text{ hook of }\lambda} \frac{d}{1-z^d}. \tag{3}
$$
This follows from the two formulas in [Growth, equation (1)](../sharp-increment/Growth.md#1-the-recurrence) by taking the limit at one to compute $f^\lambda$. For real $d>0$, the function $d/(1-z^d)$ is increasing from $h/\gamma$. Consequently adding $v\ge1$ boxes to a partition $\alpha$ of size $w$ to make $\lambda$ gives
$$
        \frac{S_\lambda(z)}{S_\alpha(z)}
          \ge\frac{f^\lambda}{f^\alpha}
             \left(\frac{h}{\gamma(w+v)}
                     \exp(-\gamma(w+v)/h)\right)^v .                 \tag{4}
$$
All old hooks weakly increase. The extra initial exponent is at most $(w+v)v$ and the ratio of factorials is at least $(w+v)^{-v}$. Here and below empty groups have both $S$ and $f$ equal to one.

For later use, suppose the two receiving groups in [Budget, equation (9)](Budget.md#3-finding-two-small-groups) each receive $t$ boxes. After removing the factors $f^\lambda/f^\alpha$ in (4), the product of the gains is at least $\exp(0.5t)$ for large $K$. Indeed with $x_1,x_2$ equal to $\gamma(w+v)/h$ in the two groups,
$$
       x_1+x_2\le0.9+o(1),\qquad
             x_1x_2\exp(x_1+x_2)\le (0.9^2/4)\exp(0.9)+o(1)<0.51.
$$
If the groups coincide, use $v=2t$ in a single group, with $x_1=x_2$ the same new normalized size. The same argument works.

## 3. The cost of removing boxes

First shorten a long row by $t$ boxes, where the next row has length $O(h)$ or is absent. Then
$$
              S_{\lambda^-}(z)\ge\exp(-o(t))S_\lambda(z).           \tag{5}
$$
Indeed the shift in the initial exponent and the shortening of hooks in higher rows can only help. In the row being shortened, let $l$ be its excess length over the next row. Its terminal product changes by the factor $\prod_{d=l-t+1}^l(1-z^d)$ with logarithm $-o(t)$ since $l/h\to\infty$. Its other hooks only decrease.

For a shape $\lambda$ of size $w\le Ah$ with $A$ fixed, remove any $v$ boxes to get $\alpha\subseteq\lambda$. There is a fixed $c_A>0$ such that
$$
           \frac{S_\alpha(z)}{S_\lambda(z)}
                  \ge\frac{f^\alpha}{f^\lambda}(c_A w/h)^v .         \tag{6}
$$
The initial exponent can only improve. The factorial ratio is at least $(w/\mathrm e)^v$ by averaging $\log j$ over the largest $v$ terms, or by $\log(w!)\ge w\log w-w$. Each deleted hook factor in (3) is at most $C_A h$. For the remaining hooks the log derivative of $d/(1-z^d)$ lies between zero and $\gamma/h$, since
$$
          0\le 1/d-\frac{\gamma/h}{\exp(\gamma d/h)-1}\le\gamma/h .
$$
Deleting $v$ corners successively decreases the sum of the retained hook lengths by at most $wv$. Thus the change of their product costs at worst $\exp(-3Av)$. This proves (6). $\square$
