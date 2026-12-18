# A real tilt for several intermediate rows

Local research draft, 14 December 2026. Take comparable $n,d\to\infty$. Separate an upper list $\alpha=(\alpha_1,\ldots,\alpha_r)$ of fixed length and a lower partition $\beta$ with $\ell(\beta)\le n-r$, where $|\alpha|+|\beta|=nd$. Put
\[
   m=|\beta|,\quad\mu=m/n,\quad D=d-\mu,\quad N=n-r,\qquad
                           J=s_\beta(1^N).
\]
Work along sequences satisfying all of the following conditions.

* The first $h$ parts have $\alpha_i/(nd)$ tending to strictly positive limits, with $3\le h<r$. In particular $D\asymp n$.
* For $h<i\le r$ one has $\alpha_i/n^{3/2}\to\infty$ and $\alpha_i/(nd)\to0$. Pass to subsequences with all pairwise ratios converging in $[0,\infty]$. Form groups of finite positive limiting ratio. Within a group let $A_i$ be the first part of that group divided by $n$, common to all members. Thus $\sqrt n\ll A_i\ll n$ with both scale ratios diverging, and $\alpha_i/(n A_i)\to m_i>0$.
* The remaining square sum satisfies $\sum\beta_i^2=O(n^3)$.

Constants in the asymptotics may depend on the subsequential limits. Define $d_i=D$ on the first block and $d_i=A_i$ elsewhere. Use
\[
 \begin{split}
       E&=\{w\in\mathbb R^r:\sum_{i\le h}w_i=0\},\qquad
                     X_i=e^{w_i/d_i},\\
       B&=\frac{D^{h-1}}{(h-1)!}\prod_{i>h} A_i,\quad
                 P=\max_{i>h} n/A_i=o(\sqrt n).
 \end{split}                                                       \tag{1}
\]
We take compact real sets on $E$ with $w_i<0$ for $i>h$, and small complex neighborhoods in the complexification. The role of $P$ is to bound the largest log in units of $1/n$.

## 1. Contours

Let $\Gamma$ be a disjoint union of circles enclosing all upper letters, each near one and avoiding zero. Put
\[
    \mathcal D(f)=\frac{1}{2\pi i}\int_\Gamma
       \frac{u^{D+r-1} f(-\log u)}{\prod_i(u-X_i)}\,du,\qquad
    H=\mathcal D(1),\qquad L=\mathcal D/H .                         \tag{2}
\]
Use the analytic logarithm near one. For a degree $k$ on a fixed lower letter the extended rule is $\mathcal D(e^{(k-\mu)y})$ in log coordinate $y=-\log u$. It agrees with $h_{d-k}(X)$ for $k\le d$ by residues. We do not assume $D$ is an integer.

Take a circle $|u-1|=C/D$ enclosing the first block. For each intermediate group of scale $A$ choose a circle in the variable $A(u-1)$ that encloses the possible group logarithms and stays in $\operatorname{Re} z<-c$ a fixed distance from zero and from the group nodes. This is possible since the real parameters lie in a bounded negative interval away from zero, and $A(X_i-1)=w_i+o(1)$ on that group. The disjointness follows from the scale ratios after shrinking the complex neighborhood.

The first circle gives, after division by $B$, the limit
\[
    g(w)=\mathbb E\exp\big(\textstyle\sum_{i\le h}w_i U_i\big)
                         \prod_{i>h}(-w_i)^{-1},                   \tag{3}
\]
where $U$ is uniform on the simplex of $h$ parts. Indeed set $z=D(u-1)$ as in [the single-scale contour calculation](../linear-tails/Cycles.md). Each extra denominator has inverse $A_i(-w_i)^{-1}(1+o(1))$. The normalized total variation on this circle is bounded and $|y|=O(1/n)$. For an intermediate circle the corresponding total variation after division by $B$ is at most
\[
    C e^{-c n/A}(A/D)^{h-1}
                  \prod_{\substack{i>h\\A_i>A}}(A/A_i)
                  \le C e^{-c n/A}.                                \tag{4}
\]
Indeed each earlier pole is at distance comparable to $1/A$, each later pole at distance comparable to $1/A_i$, and the arc length costs $O(1/A)$. The exponent follows from $\operatorname{Re}(A(u-1))<-c$ and $D\asymp n$. Here $|y|=O(1/A)$. Thus $H/B\to g$ locally with all fixed derivatives by holomorphy. On a small enough complex neighborhood $H$ is nonzero, positive on the real locus for large $n$. In particular
\[
      \int e^{c n |y|}\,d|L|(y)\le C,\qquad
               |y|\le C P/n\quad\text{on the contours}.            \tag{5}
\]
The same variation estimates without division by $H$ hold after division by $B$ on any fixed compact complex set satisfying the real sign conditions, with bounded imaginary parts. For a large such set the intermediate circles can be replaced by rectangles with real right edge strictly negative. All bounds are then unchanged. This version will be used off the real tilt.

## 2. The finite tilt

It is important to keep the **exact** $H$ in the exponential. The convergence in (3) has no prescribed rate. Set $b_i=\alpha_i+r-i-\mu$ and minimize locally on $E$ the function
\[
             \Phi(w)=\log(H/B)-\sum_i b_i w_i/(n d_i).              \tag{6}
\]
The shift $-\mu$ accounts for the factor $\prod X_i^\mu$ in [the lower extraction](Lower.md). Under the first-block gauge it is needed on the intermediate letters.

The limiting function is the logarithm of (3) minus the linear form with coefficients $x_i=\lim \alpha_i/(nD)$ in the first block and $m_i$ on the other groups. Here $\sum_{i\le h}x_i=1$ by fixed length and submacroscopic intermediate rows. The first block has the unique simplex tilt of [Saddle, Section 1](../tilted-rows/Saddle.md), and the other solutions are $w_i=-1/m_i$. The limiting Hessian is the positive simplex covariance on the first hyperplane and $\operatorname{diag}(1/w_i^2)$ elsewhere. By local convergence with derivatives, there is a real critical point tending to this solution. For example the map subtracting the gradient times the inverse limiting Hessian at the solution is a contraction on a sufficiently small fixed closed ball for all large $n$. On any fixed convex compact region of the real domain the Hessian of (6) is uniformly positive for large $n$. We only compare values inside such regions.

For rows in the same group at this tilt,
\[
                    w_i-w_j\asymp (b_i-b_j)/(n d_i)>0
                                  \qquad(i<j).                     \tag{7}
\]
Integrate the Hessian of $\log H$ on the segment to the transposed tilt and use the two gradient components. At a tie of the original parts $b_i-b_j=j-i$ is still strictly positive. Across different groups $(X_i-X_j)d_j$ has a positive limit for $i<j$, since $d_j/d_i\to0$ and $w_j<0$ has a negative limit. Within one group this scaled difference is $(w_i-w_j)$ times a nonvanishing analytic factor tending to one. In particular $\Delta(X)\ge n^{-C}$, and $\Delta(X)\prod_{i<j}d_j$ is uniformly bounded analytically near the tilt.

