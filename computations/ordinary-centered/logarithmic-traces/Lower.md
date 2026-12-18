# A lower bound that survives conditioning

Local research draft, 14 December 2026. This argument uses a rank-one Fourier estimate and an exact conditional identity. The restriction conditioned to delete a coordinate of weight equal to the mean need not preserve the variance.

For a partition $\lambda$ padded to $n$ parts, use
\[
 d=|\lambda|/n,\quad L=\sum(\lambda_i-d)^2,\quad
 R=\sum_{i<j}(\lambda_i-\lambda_j),\quad
 v=\frac{L+R}{n^2-1},\quad
 B=\max(1,\max_i|\lambda_i-d|/n),\qquad u=v/B^2 .
\]
Write $W=1+(\lambda_1-\lambda_n)/n$, so $B\le W\le3B$ and $u\le Cn$. Let $D_n$ be the dimension of $\mathbf S_\lambda\mathbb C^n$. For integral mean, write $K_n$ for the dimension of the weight space at $(d^n)$ and $p_n=K_n/D_n$.

**Proposition.** If $d$ is integral and $u$ is larger than an absolute constant, then
\[
                \log p_n\ge-\frac n2\log(2\pi v)-C n/\sqrt u.       \tag{1}
\]
There is no logarithm of the width in the error.

## 1. A conditional Casimir identity

In dimension $j\ge3$ let the current label have mean $d$ and variance parameter $x$. Under unconditioned restriction to $j-1$, give each interlacing label $\mu$ probability $D_{j-1}(\mu)/D_j$. Set $X=jd-|\mu|-d$, $p=\mathbb P(X=0)$ and write $x'$ for the variance parameter of $\mu$. Then
\[
         j(j-2)\mathbb E(x'\mid X=0)
                  =(j^2-1)x-\frac{j\mathbb E|X|}{p}.               \tag{2}
\]
The conditioning event has positive probability because the balanced weight has maximum multiplicity by the two-coordinate strings.

To prove (2) let $p_t=\mathbb P(X=t)$. This is the dimension fraction of the eigenspace $V_t$ of $E_{jj}$ for $d+t$. For $i<j$ put $A=E_{ij}$ and $a_t=\operatorname{tr}_{V_t}(A^* A)/D_j$, using a unitary form. The operator $A$ lowers $t$ by one. Trace cyclicity and $[A,A^*]=E_{ii}-E_{jj}$ give
\[
                a_{t+1}-a_t=-\frac{j}{j-1}t p_t ,
\]
since the first $j-1$ coordinates have equal expected weights on $V_t$. Summing from $1$ to infinity and using $\mathbb E X=0$ gives $a_0=a_1=j\mathbb E|X|/(2(j-1))$. Thus the sum of the cross terms $A^*A+AA^*$ over $i<j$ has normalized trace $j\mathbb E|X|/p$ on $V_0$. In the quadratic Casimir $\sum_{i,l}E_{il}E_{li}$ the terms left over are the smaller Casimir and $E_{jj}^2$. Its scalar in dimension $j$ is $(j^2-1)x+jd^2$, by commuting the raising operators to the right on a highest vector. At $X=0$ the scalar parts involving $d^2$ cancel. This proves (2).

## 2. A lower estimate for the absolute deviation

Let $B_j$ refer to the current row, $u_j=x/B_j^2$, and $\sigma^2=x(1-1/j)$, the variance of $X$ by the traceless trace pairing in [Branching](../balanced-flags/Branching.md). We claim for $u_j$ large that
\[
               \mathbb E|X|\ge \sqrt{2/\pi}\,\sigma(1-C/u_j).       \tag{3}
\]
Let $\psi(t)$ be its characteristic function. It is the normalized character on the exponential of $i$ times the diagonal with entries $-t/j$ except for the last entry $t(1-1/j)$. By [the even estimate](Even.md), for $|t|\le c_0/B_j$,
\[
          |\psi(t)|\le \exp(-\sigma^2t^2/2+C\sigma^2 B_j^2 t^4)
                     \le \exp(-\sigma^2 t^2/4).
\]
For $c_0/B_j\le |t|\le\pi$, [Diameter](../balanced-flags/Diameter.md) gives $|\psi(t)|\le\exp(-c u_j)$. Indeed the distance to a scalar is at most $\min(|t|,2)$ and $E\ge c t^2$ in its notation.

Use $\mathbb E|X|=(2/\pi)\int_0^\infty(1-\operatorname{Re}\psi(t))\,dt/t^2$, from the elementary cosine integral, and compare with a centered Gaussian of variance $\sigma^2$. Up to $c_0/B_j$ the positive part of the excess of $\operatorname{Re}\psi$ over the Gaussian transform costs at most
\[
             C \sigma^2 B_j^2\int_0^\infty t^2 e^{-\sigma^2t^2/4}\,dt
                             \le C B_j^2/\sigma .
\]
Up to $\pi$ the remaining cost is at most $C B_j e^{-c u_j}$. On the intervals of length $2\pi$ centered at $2\pi l$ for $l\ge1$, periodicity bounds the sum of costs by $C(\sigma^{-1}+e^{-c u_j})\sum_{l\ge1} l^{-2}$. All three bounds are $O(\sigma/u_j)$, proving (3).

## 3. An entropy estimate for the end of the recursion

For any rank $j$ and label of variance parameter $x$, the maximum weight probability is at least
\[
                        (2\pi e(x+1/12))^{-j/2}.                   \tag{4}
\]
This also holds at a most balanced weight when the mean is nonintegral. The coordinate variance is $x(1-1/j)$. Add independent uniform noise on $[-1/2,1/2]$ in each coordinate. The resulting differential entropy equals the original discrete entropy by disjoint unit cubes. It is at most the sum of the coordinate entropies, each bounded by Gaussian entropy at the same variance. Finally the negative logarithm of the largest atom is at most the discrete entropy. For the two entropy inequalities one can equivalently take relative entropy against the product of the corresponding Gaussian densities.

## 4. Induction with a concave function

Fix the original $v,B,u,n$. Define $f$ on nonnegative reals by
\[
 f(x)=
 \begin{cases}
  \log x & x\ge v,\\
  \log x+\tfrac1{16}\log^2(v/x) & e^{-5}v\le x\le v ,
 \end{cases}
\]
extended linearly below $e^{-5}v$ by the tangent there. It is increasing, continuously differentiable and concave. For $x\ge e^{-5}v$ write $\alpha=xf'(x)$. We have $3/8\le\alpha\le1$ and
\[
             \tfrac12(f(x)-\log x)+\log\alpha+1-\alpha\ge0.         \tag{5}
\]
Indeed for $x\le v$ in this range, $z=1-\alpha=\log(v/x)/8$. Use $-\log(1-z)-z\le z^2/(2(1-z))\le2z^2$. For $0\le x\le e^{-5}v$, $f(x)\ge 1+\log(x+1/12)$ once $v$ is sufficiently large. This holds at the junction by the surplus $25/16$, and the logarithm has larger derivative below it.

Put $j_0=\lceil A n/\sqrt u\rceil$ for a sufficiently large absolute $A$. Assume $u$ large enough that $3\le j_0<n$. For each rank $j\ge j_0$ reached by successive deletions with $X=0$, the mean remains $d$ and $B_j\le nB/j$ by interlacing. We prove simultaneously at each rank that
\[
       \log p_j\ge -\tfrac j2(\log(2\pi)+ f(x))-E_j,\qquad
 E_j=C_0j_0+C_1\sum_{h=j_0+1}^j\left(\frac1h+\frac{n^2}{u h^2}\right).   \tag{6}
\]
At $j=j_0$, (4) suffices, since $1+\log(x+1/12)-f(x)$ is bounded above uniformly. At any rank with $x\le e^{-5}v$, (4) already suffices without the error.

Otherwise $u_j\ge e^{-5}u(j/n)^2$, large by the choice of $A$. Branch at the last coordinate,
$p_j=p\,\mathbb E(p_{j-1}\mid X=0)$. Apply induction, Jensen's inequality and $f(x')\le f(x)+f'(x)(x'-x)$. By (2),
\[
 \begin{split}
 \log p_j+\tfrac j2(\log(2\pi)+f(x))+E_{j-1}
 &\ge \log p+\tfrac12(\log(2\pi)+f(x))\\
 &\quad-\frac{(j-1)f'(x)}{2j(j-2)}
              \left((2j-1)x-\frac{j\mathbb E|X|}{p}\right).
 \end{split}
\]
Put $y=p\sqrt{2\pi x}$. By (3) the last bound is at least
\[
 \tfrac12(f(x)-\log x)+\log y+
             \frac{\alpha(1-C/u_j-C/j)}{y}-\alpha-O(1/j).
\]
The numerator of the fraction is positive. For $h>0$, $\log y+h/y\ge1+\log h$ for every $y>0$. Thus (5) bounds the entire expression below by $-C'(1/u_j+1/j)$, absorbed by $E_j-E_{j-1}$. This proves (6). At the initial row $f(v)=\log v$ and $E_n=O(n/\sqrt u)$ since $u\le C n$. This proves (1).

The minimization over $y$ is important. No local limit estimate for the point mass $p$ was needed, even when $\log B$ is very large.

