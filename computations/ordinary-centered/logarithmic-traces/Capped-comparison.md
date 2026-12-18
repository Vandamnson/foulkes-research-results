# Comparing the ordered and ordinary capped multiplicities

Local research draft for review. Use $\lambda=(L,\rho)\vdash ab$, $\ell(\lambda)\le a<b$, and $r=b-1$. Put $G=a-|\rho|/r$ and let $D,x,F,w,p,\Lambda=bp$ be as in [Poisson](Poisson.md). We write $K$ for the ordered multiplicity of $\lambda$ in $(\operatorname{Sym}^a)^{\otimes b}$, $T=[s_\lambda]h_b[h_a]$ and $S=[s_\lambda]h_a[h_b]$. These estimates use the variance of the tail $\rho$ and allow the full normalized variance to stay bounded.

**Theorem.** There are absolute constants $c,C>0$ with the following property. Along sequences with
\[
                        w/\log b\to\infty,\qquad bp\le c w,        \tag{1}
\]
we have, for sufficiently large $b$,
\[
 \begin{split}
          K/D&\ge e^{-C(1+bp)},\\
          T&=(1+O(e^{-c' w}))\,K/b!,\\
          T&\ge b^{100(b-a)} S,\qquad T>0 .
 \end{split}                                                       \tag{2}
\]
In particular a sufficient condition on the first-row gap is
\[
                       G\ge C_2\sqrt{x\log(e b/w)}                 \tag{3}
\]
with $C_2$ an absolute constant, under the same growth condition on $w$. In (3) one may replace $w$ by $\min(w,b)$ inside the logarithm.

## 1. A sum of errors

For $p_j=\Pr(X_1>a,\ldots,X_j>a)$ in the tail dimension law, let $c_j$ denote the unsigned invariant correction of [Cap-complex](Cap-complex.md), including the term $c_0$. For $0\le j\le b/4$ write
\[
                      E_j=\frac{b!}{D} c_j-\binom bj p_j .
\]
We claim, without the bound on $bp$,
\[
                     \sum_{j\le b/4}|E_j|\le e^{\Lambda-c_1 w}     \tag{4}
\]
for some absolute $c_1>0$ when $w/\log b\to\infty$.

As in Section 1 of Poisson the identity term gives exactly $\binom bj p_j$. For a pair of permutations in $S_j\times S_{b-j}$ moving $s\ge2$ sites altogether, let $t\le s$ of the moved sites be marked. First branch away the $j-t$ **fixed marked** coordinates, imposing their degree conditions before taking any absolute Fourier bounds. This is legitimate on the rank-$r$ model $\mathbb C^j\oplus H_{b-j}$ of Cap-complex. Each fixed marked coordinate is a one-dimensional trivial block for the chosen permutation. The dimension weights of all retained paths sum to $p_{j-t}\le p^{j-t}$ by the last paragraph of [Marked](Marked.md).

The exceptional paths where the residual variance falls below $x/2$ have unconditional probability at most $2e^{-c r w}$ by (2) of [Upper](Upper.md). They contribute at most this much even with the degree projections, since the operator on the residual representation is a product of a unitary and a projection. On all other paths, interlacing gives normalized width at most $C F$ because the residual rank $l=r-j+t$ is at least $r/2$. For the $t$ moved marked coordinates, the Fourier kernels cost at most $b^{2t}$. In each character value the underlying unitary is a phased permutation without fixed points on the moved marked block and the unmarked permutation on $H_{b-j}$. Its trace equals $l-s$, so its dispersion is $s(2-s/l)\ge s/2$ for large $b$, since $s\le l+1$. Thus [Relative, (1)](../balanced-flags/Relative.md) bounds the normalized trace on the residual representation by $e^{-c s w}$ before paying the Fourier cost. No mean constraint on that representation is needed.

For fixed $s$ the number of pairs is at most $b^s$. For each $t\le s$ we can bound the sum over $j$ by
\[
                 \sum_{j=t}^{\lfloor b/4\rfloor}\binom bj p^{j-t}
                         \le b^t(1+p)^b\le b^t e^\Lambda .
\]
This uses $\binom bj\le\binom bt\binom{b-t}{j-t}$. Sum the good bounds over $s,t$ using $w/\log b\to\infty$. The exceptional paths contribute at most $2^{b+1} b! e^{-c r w}$ even with a crude count. This proves (4).

## 2. Truncation before the ranks become small

On forgetting the site invariants, the unsigned correction in the same complex has dimension $D\binom bj p_j$ on the multiplicity space of type $\rho$. The degree-zero homology has dimension $K$ by the last paragraph of Section 2 of Cap-complex with no site averaging. Thus the alternating inequalities there hold for $K/D$ with terms $\binom bj p_j$, and for $b!T/D$ with terms $\binom bj p_j+E_j$.

Choose consecutive even and odd truncations at $J=2\lfloor b/10\rfloor$ and $J+1$. The first pair of bounds has difference at most
\[
                    \binom b{J+1} p_{J+1}
                         \le (e\Lambda/(J+1))^{J+1}.
\]
Since $w\le C_* b$, under (1) this is at most $e^{-c_2 b}$ for an absolute $c_2>0$ by taking the constant in (1) small. Taking it also smaller than $c_1/2$ in (4) and comparing the two pairs of bounds gives
\[
                      \left|\frac{b! T-K}{D}\right|\le e^{-c_3 w} \tag{5}
\]
for an absolute $c_3>0$. We did not take absolute values of all the alternating **identity** terms.

## 3. Converting to a relative estimate

When $\Lambda\le1$, the relative part of Poisson gives $b!T/D\ge e^{-1}/2$ eventually, so (5) suffices. When $\Lambda>1$ we have $G\le4\sqrt{x\log b}$ for large $b$ by [Levels, (4)](Levels.md). We may assume $G\ge C_0\sqrt x$ with the absolute $C_0$ of [Repair](Repair.md), by reducing $c$ in (1). Indeed at the fixed cutoff $C_0$ the coordinate tail tends to the strictly positive Gaussian tail by (1) of Levels and the variance bound. For $G<C_0\sqrt x$ this would contradict $p\le c w/b\le c C_*$. Repair now gives $K/D\ge e^{-C\Lambda}$. Make $c$ still smaller so $C\Lambda\le c_3 w/2$. This proves the first two estimates of (2).

By Section 3 of [Window](Window.md), the gain in log dimension is at least a constant times $(b-a)w$ when the source bound includes its factorial, and at least a constant times $b w$ when it does not. The additional loss $C(1+\Lambda)$ can be absorbed by a final reduction in $c$. The remaining gain dominates the factorial cost and $100(b-a)\log b$ since $w/\log b\to\infty$. This proves the ordinary comparison.

Finally $w\le (r^3+2r\binom r2)/(r^2-1)<2r$ for $r\ge3$ from the bounds $|\rho_i-\xi|\le rF$ and $\rho_i-\rho_j\le2rF$. Thus $\log(e b/w)$ is bounded away from zero. Apply [Chain, (2)](../balanced-flags/Chain.md) at the right side of (3). The resulting tail is at most $\exp(-c_4 C_2^2\log(e b/w))$ since $\log(e b/w)=o(w)$. Choose $C_2$ large to give (1).

## 4. Consequences

* For $w\asymp b$, the comparison holds from a sufficiently large fixed multiple of $\sqrt x$ above the mean. The multiple may depend on the lower bound on $w/b$.
* If $w=b^{\gamma+o(1)}$ for fixed $0<\gamma<1$, a more precise sufficient gap is
\[
                    G\ge(\sqrt{2(1-\gamma)}+\epsilon)\sqrt{x\log b}
\]
for any fixed $\epsilon>0$. Indeed (4) of Levels implies $\Lambda=o(w)$. This enters the range where the fraction of surviving invariants tends to zero.
* In the adjacent example of Section 4 of Window, $w\sim 4m_0$ with $m_0=\lfloor\sqrt a\rfloor$. Thus $t\ge(2+\epsilon)\sqrt{m_0\log a}$ and $t=o(m_0)$ suffice, whereas the fixed-margin transition for the normalized multiplicity is at $\sqrt{8m_0\log a}$. In this range both multiplicities are positive with $\log(T/S)=(\log4+o(1))a$. Indeed for either orientation $w\sim4m_0$, the gaps are $t$ and $(at-1)/(a-1)$ and the tail variance parameters differ by $O(1)$. Both give $\Lambda=o(w)$ by Levels. The first two lines of (2) apply equally in the source orientation with rank $a-1$ since the size and Fourier degree bounds still hold there. Consequently the logarithmic losses from the caps are $o(a)$ and the dimension ratio is as in Window.

These conclusions do not settle the smaller positive gaps in general.

