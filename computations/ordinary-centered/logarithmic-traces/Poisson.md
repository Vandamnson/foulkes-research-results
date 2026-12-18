# The degree cap in the transition window

Research draft for review. Work over $\mathbb C$. For $a<b$ and $\lambda=(L,\rho)\vdash ab$ of length at most $a$, put
\[
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 r=b-1,\quad \xi=|\rho|/r,\quad G=a-\xi=(L-a)/r.
\]
In the tail $\rho$ padded to rank $r$, use
\[
 x=\frac{\sum_i(\rho_i-\xi)^2+\sum_{i<j}(\rho_i-\rho_j)}{r^2-1},
 \qquad F=\max(1,\max_i|\rho_i-\xi|/r),\quad
 w=x/F^2,\quad h=\sqrt{w/\log b}.
\]
Let $D=\dim\mathbf S_\rho\mathbb C^r$. Let $p$ be the probability that a single coordinate exceeds $a$ in a weight sampled with multiplicity divided by $D$. Equivalently
\[
         p=\frac1D\sum_{\mu\prec\rho,\ |\rho|-|\mu|>a}
                                    \dim\mathbf S_\mu\mathbb C^{r-1}.
\]
Write $\Lambda=bp$. All asymptotics are along sequences with $b\to\infty$.

**Theorem 1.** Suppose $h\to\infty$. Then
\[
                         \frac{b!\,T}{D}=e^{-\Lambda}+o(1).          \tag{1}
\]
For each fixed $0<\epsilon<1/2$ the following relative version holds:
\[
       \Lambda\le(1/2-\epsilon)\log h
         \quad\Longrightarrow\quad
      \frac{b!\,T}{D}=(1+o(1))e^{-\Lambda},\qquad
                         T\ge b^{100(b-a)} S,\quad T>0             \tag{2}
\]
eventually. If $\Lambda$ grows rapidly, (1) alone gives no comparison with $S$.

**Theorem 2.** Suppose $w/(\log b)^3\to\infty$, fix $y\in\mathbb R$, and put
\[
 z_b(y)=\sqrt{2\log b}
       +\frac{y-\tfrac12(\log\log b+\log(4\pi))}{\sqrt{2\log b}} .
\]
If $G/\sqrt x=z_b(y)+o(1/\sqrt{\log b})$, then
\[
               \boxed{\displaystyle \frac{b!\,T}{D}
                     \longrightarrow \exp(-e^{-y}).}              \tag{3}
\]
In particular the ordinary comparison in (2) holds. The normalization is the unrestricted centered multiplicity up to relative $1+o(1)$ by [Window](Window.md). The limit in (3) is the Gumbel distribution function evaluated at $y$.

## 1. A trace estimate for a correction term

Use $c_j$ from [the cap complex](Cap-complex.md) with $n=b$, $d=a$. Put $p_j=\Pr(X_1>a,\ldots,X_j>a)$ for the joint weights on $j$ distinct coordinate directions of the tail module. For $j=0$ put $p_0=1$. We claim
\[
              \frac{b!c_j}{D}=\binom bj p_j+O(e^{-c w})
                              \quad(0\le j\le 30\log h+6).          \tag{4}
\]
The signed average giving $c_j$ uses $S_j\times S_{b-j}$ on $\mathbf S_\rho(\mathbb C^j\oplus H_{b-j})$, restricted to degrees above $a$ in all $j$ marked coordinates. Here $H_{b-j}$ is the sum-zero representation. We may use the usual unitary inner product in this splitting, because the isomorphism of Section 3 of Cap-complex preserves the relevant representation and degree decomposition. The identity term in the sum is $D p_j$.

For a nonidentity term insert the degree projection using the $j$ independent diagonal circles. Their Fourier kernels, summing the degrees from $a+1$ to $\rho_1$, cost at most $b^{2j}$ in absolute value. The resulting unitary $U$ on the rank $r$ alphabet is a phased permutation on $j$ coordinates and the sum-zero action on the rest. If the permutation moves $s$ sites then $|\operatorname{tr}U|\le b-s-1$ when some unmarked site is fixed. Otherwise $|\operatorname{tr}U|\le j+1=o(b)$. Hence $r-|\operatorname{tr}U|^2/r\ge c s$ in either case. By [Relative, (1)](../balanced-flags/Relative.md), the normalized character is bounded in absolute value by $e^{-c' s w}$. Sum over at most $b^s$ permutations of support $s\ge2$ and multiply by $b!/(j!(b-j)!)\le b^j$. The bound (4) follows because $(1+j)\log b=o(w)$ in this range. The signs of the marked permutations do not affect the estimate.

## 2. The alternating bounds

First suppose $0\le G\le D_0\sqrt{x\log b}$ for fixed $D_0$. In the range of (4), [Marked, (1)](Marked.md) and $h^2\le C b/\log b$ give
\[
              \binom bj p_j=\frac{\Lambda^j}{j!}
                     \left(1+O_{D_0}(j^2/h)\right).                \tag{5}
\]
Take successive even and odd truncations in (2) of Cap-complex, the even one at $J=2\lceil10\log h\rceil$. These bracket the normalized multiplicity after multiplying by $b!/D$. For $\Lambda\le(1/2-\epsilon)\log h$, each differs from $e^{-\Lambda}$ by at most
\[
 C_{D_0}h^{-1}(\Lambda+\Lambda^2)e^\Lambda
                   +O((J+2)e^{-c w})+O(h^{-10}).                  \tag{6}
\]
Indeed sum the absolute errors using $\sum j^2\Lambda^j/j!=(\Lambda+\Lambda^2)e^\Lambda$. The alternating exponential series remainder is bounded by the first omitted absolute term, at most $h^{-10}$ by $k!\ge(k/e)^k$ at these truncations. All terms of (6) are $o(e^{-\Lambda})$. This proves the relative assertion in this range. If $G>D_0\sqrt{x\log b}$ with $D_0$ large, the moment bound of [Chain, (2)](../balanced-flags/Chain.md) gives $\Lambda=o(1)$ and the first two terms of (4) suffice.

For the ordinary comparison, (2) gives a target lower bound $D/(2 b!\sqrt h)$ for large $b$. Use [Window, Section 3](Window.md). Its logarithmic dimension gains are at least $c(b-a)w$ in the case paying only $b!/a!$ and at least $c b w$ in the cases paying $b!$. The additional logarithmic loss $\log(2\sqrt h)=O(\log b)$ is absorbed since $w/\log b\to\infty$. This proves (2) without using the absolute assertion.

To conclude (1), consider the complementary indices where $\Lambda>(1/2-\epsilon)\log h$. Here $\Lambda\to\infty$, $p\ge1/b$ eventually, and $G=O(\sqrt{x\log b})$ by the same moment bound. Apply Sections 2–5 of [Transition](Transition.md). Its moment argument uses only these three facts in this range. In detail, the error in the invariant moments is smaller than every inverse power of $b$. In the rotated two-site estimate (5) there, the tail at $a-h'+1$ is at most $3^{h'}p$ for all $h'\ge1$ by the same consecutive-ratio argument, since $3^{\log b}p\ge1$. The rotation error is $o(1)$ relative to $p^2$. Thus the variance of the positive count operator on the site invariants is $o((bp)^2)$, implying $b!T/D=o(1)$. This proves (1).

## 3. Evaluating the limit

Under the stronger condition of Theorem 2, (1) of [Levels](Levels.md) is a relative $1+o(1)$ local Gaussian estimate for deviations up to $D_0\sqrt{x\log b}$, because $\sqrt{\log b/w}\log b=o(1)$. The remaining upper tail is $o(b^{-2})$ by Chain for sufficiently large fixed $D_0$. In summing over the lattice above the cap, the endpoint error for the Gaussian is at most its density at the starting point times the mesh $1/\sqrt x$ in standard deviation units. This is a relative $O(\sqrt{\log b/x})=o(1)$ error since
\[
           \int_z^\infty e^{-t^2/2}\,dt
                      =z^{-1}e^{-z^2/2}(1+O(z^{-2}))
\]
by integration by parts. With $z=G/\sqrt x$ we get $bp\to e^{-y}$ from the displayed definition of $z_b(y)$. Substitution in (2) proves (3).

## 4. An adjacent example inside the transition

Take $b=a+1$, $m_0=\lfloor\sqrt a\rfloor$ and choose the integer $t$ nearest $2\sqrt{m_0}\,z_b(y)$. Set
\[
             \lambda=\left(a(t+1),(2a)^{m_0},a^{a-2m_0-t}\right).
\]
By Section 4 of Window, $G=t$ and $x=4m_0(1+O(t/m_0+m_0/a))$, so the relative variance error times $\log b$ tends to zero. Rounding $t$ changes the standardized gap by $O(1/\sqrt{m_0})$. The hypotheses of Theorem 2 hold. In the source orientation there are $a$ sites and cap $b$. The same proof of (3) applies since the tail has size at most $(a-1)^2$ for $t\ge2$, the gap equals $(at-1)/(a-1)$, and its variance is $x+O(1)$, with bounded width. No inequality between site count and cap was used for the normalized limit except to ensure the tail size bound and a polynomial number of Fourier terms. Both normalized multiplicities therefore tend to the same strictly positive value. In fact
\[
               \frac{T}{S}=(1+o(1))
                   \frac{D_a(\rho)}{(a+1)D_{a-1}(\rho)}
                             =4^{a+o(a)}
\]
by Weyl dimension as in Window. Here the normalized variance of the **full** partition stays bounded, so the squared-logarithm comparison alone does not apply.

