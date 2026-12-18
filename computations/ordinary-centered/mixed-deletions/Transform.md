# Local formula for a rational Poisson transform

We work on sequences $a\to\infty$. Suppose $0<\epsilon<1/10$ is fixed. Put $\theta=\epsilon/1000$, $U\ge a^\epsilon$, $s\le U a^{-\epsilon}$ and $d+1=a^{o(1)}$. Let $|c_i|\ge U a^{-o(1)}$ for $i\le d$. We will have $U$ and all $|c_i|$ bounded by fixed powers of $a$.

For a complex variable $t$ extend the falling powers to negative indices by
\[
        (t)_{\downarrow -j}=\prod_{i=1}^j(t+i)^{-1},\qquad j\ge1 .
\]
Define $\Phi_c (t)_{\downarrow n}=c^n$, linearly on rational functions with at most simple poles at $-1,\ldots,-s$ and polynomial part of degree at most $d$. These powers for $-s\le n\le d$ form a basis, by triangularity at infinity. For several variables apply the transforms independently. Finite-dimensional operator-valued functions are allowed with operator norm. The estimates do not involve the dimension.

## 1. Statement

Let $F$ be of this class in each of $d$ variables. Let $L$ bound its norm on the product of closed discs
\[
                |t_i-c_i|\le a^{-4\theta}|c_i|.
\]
Let $B$ bound its norm on the product of circles $|t_i|=(1-a^{-\theta})|c_i|$. Then
\[
        \|\Phi_c F\|\le 2L+B\exp(-a^{2\theta}).                     \tag{1}
\]
The notation on the left means the tensor product of the transforms at all the $c_i$. A bound in (1) by a constant times the global norm alone would lose the relative control needed for [mixed differences](Content.md).

## 2. One variable

Use $J=\lceil a^{10\theta}\rceil$, $K=\lceil a^{3\theta}\rceil$, $\rho=a^{-\theta}$, $R=(1-\rho)|c|$. Write $F(t)=\sum_{m\le d} f_m t^m$ at infinity. Let $P_0(m)=1$ and define the polynomials $P_l$ for $l\ge1$ by
\[
     P_l(0)=0,\qquad
      P_l(m)-P_l(m-1)=(m-l)P_{l-1}(m-1).
\]
Indefinite summation of polynomials gives degree at most $2l$. The Stirling recurrence and the elementary symmetric polynomial recursion give
\[
 P_l(m)=\left\{\begin{matrix}m\\m-l\end{matrix}\right\}
          \quad(m\ge0),\qquad
 P_l(-n)=e_l(1,\ldots,n+l-1)\quad(n\ge1).
\]
Out-of-range Stirling numbers are zero. For example the backward difference from $-n+1$ to $-n$ adds $(n+l-1) e_{l-1}(1,\ldots,n+l-2)$. The sum of absolute coefficients of $P_l$ is at most $(C l)^{4l}$ for $l\ge1$. Indeed interpolate at $0,\ldots,2l$ in the binomial basis using forward differences. The largest value there is at most $(2l)^{2l}$ by counting set partitions, and the coefficient norm of $\binom{m}{j}$ is at most one.

For $E=c\partial_c$ in one variable and $B$ on its circle we have
\[
    \|\Phi_c F-\mathcal T_c F\|\le B\exp(-a^{5\theta/2}),\qquad
    \mathcal T_c F=\sum_{l=0}^K c^{-l}P_l(E)F(c).                   \tag{2}
\]
The polynomial part is exact since $K>d$ and the Stirling numbers change ordinary to falling powers. For the remaining part the coefficient of $(t)_{\downarrow -j}$ is
\[
          \frac1{2\pi i}\int_{|t|=R} F(t)\prod_{i=1}^{j-1}(t+i)\,dt .
\]
Indeed on a basis term this integral is one for index $-j$ and zero otherwise, by the coefficient at infinity. This also vanishes for $j>s$.

After multiplication by $c^{-j}$ the bound for this integral is $B(R/|c|)((R+s)/|c|)^{j-1}$ for $j\le s$. Thus one may sum through $J$ instead of $s$ with error $\le B\exp(-a^{8\theta})$, inserting zeros if $J>s$. In the products for $j\le J$ retain the terms $e_l(1,\ldots,j-1)t^{j-1-l}$ for $l\le K$. On the circle the sum of omitted terms divided by $R^{j-1}$ is bounded by $\sum_{l>K}(J^2/R)^l$. Since $J^2/R\le a^{-900\theta}$ eventually, this is negligible even after the $J$ summands.

The retained expression is
\[
            \sum_{\substack{n\ge1,\ l\le K\\ n+l\le J}}
             c^{-n-l} f_{-n} P_l(-n).
\]
Extend each sum in $n$ to infinity. Its added terms have norms at most $B(1-\rho)^n |c|^{-l}(n+l)^{2l}$. For $n>J-K$ and $0\le l\le K$, $2l\log(n+l)=o(n\rho)$ uniformly. The omitted sum is bounded by $B\exp(-a^{8\theta})$. The resulting expression is precisely the negative-power part of (2), proving the error bound.

## 3. Combining the variables

For the global circle norm $\|\mathcal T_c\|$ as a linear evaluation is bounded by a fixed power of $a$. Indeed $|f_m|\le B R^{-m}$ and the preceding sums, including the $j\le J$ integral bounds with $s$ replaced by $\max(s,J)$, have this bound. Also $(|c|/R)^d=1+o(1)$ for the polynomial part. The same holds for $\Phi_c$. Thus replacing all the transforms by (2) costs at most $B\exp(-a^{5\theta/2}+a^{o(1)})$, by telescoping on the product of circles.

For simultaneous local derivatives use log coordinates $t_i=c_i e^{w_i}$. Cauchy's bound at zero gives a cost $j!(2a^{4\theta})^j$ per $j$ derivatives relative to $L$. For $1\le l\le K$ the resulting factor from a term of order $l$ in (2) is at most
\[
      |c_i|^{-l}(C l)^{4l}(2l)!(2a^{4\theta})^{2l}
                         \le a^{-900\theta l}.
\]
Sum over all $d$ coordinates. The leading term costs $L$ and the rest $o(L)$. This proves (1).

