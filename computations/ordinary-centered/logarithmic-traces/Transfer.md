# Restricting one coordinate with Gaussian weights

Local research draft. Consider a label in rank $j$ of integral mean $d$ with variance parameter $x$, normalized width $F=B_j$ and $w=x/F^2$ as in [Lower](Lower.md). Give its interlacing children their dimension probabilities. Write $X$ for the removed weight minus $d$, $p=\mathbb P(X=0)$ and $x'$ for the child variance parameter. Put
\[
                           G_j(x)=(2\pi x)^{-j/2}.
\]

**Proposition.** For $w\ge C_0\log(2+j+F)$ with a sufficiently large absolute constant, as $w$ tends to infinity,
\[
       \mathbb E\left[\mathbf1_{X=0,\ |x'-x|\le x/2}
                  \frac{G_{j-1}(x')}{G_j(x)}\right]=1+O(1/w).       \tag{1}
\]
Only evaluate the ratio on the indicated set. We need relative precision $1/w$, so it matters that conditioning on $X=0$ can change the law of $x'$.

## 1. Two one-dimensional estimates

For $\sigma^2=x(1-1/j)$,
\[
        p=(2\pi x)^{-1/2}(1+O(1/w)),\quad
        \mathbb E|X|=\sqrt{2/\pi}\,\sigma(1+O(1/w)).                \tag{2}
\]
Here are details of the two-sided approximation. For the characteristic function $\psi(t)$ use the deformation in [Even](Even.md) with no moved coordinates and the traceless matrix of [Lower, Section 2](Lower.md). For $|t|\le c/F$ the exponent at a flag is $-Q+R+iI$, where
\[
        |R|\le C F^2t^2 Q,\quad |I|\le C F |t|Q,\quad
                 \mathbb E Q=\sigma^2 t^2/2.
\]
This uses both the complex remainder and its improved real part. By [Relative, (4)](../balanced-flags/Relative.md) with parameter $O(F^2 t^2)$, writing $z=\sigma^2t^2/2$, we have
\[
 e^{-z}\le\mathbb E e^{-Q}\le e^{-z+C F^2t^2 z},\qquad
                       \mathbb E e^{-Q/4}\le e^{-c_1 z}.
\]
Using $|1-\cos I|\le I^2/2$ and $(Q+Q^2)e^{-Q/2}\le C e^{-Q/4}$ therefore yields
\[
     |\operatorname{Re}\psi(t)-e^{-z}|\le C F^2 t^2(1+z)e^{-c_2 z}.
\]
On $c/F\le|t|\le\pi$ the absolute transform is at most $e^{-c_3 w}$ by Diameter. Since $\log x=O(\log(2+j+F))$ and $1/j=O(1/w)$, Fourier inversion gives the first formula of (2) after choosing $C_0$ large. For the second, integrate the absolute difference divided by $t^2$ as in Lower, accounting for all periods. The small interval costs $O(F^2/\sigma)$, the next one $O(F e^{-c_3w})$, and all further periods together $O(\sigma^{-1}+e^{-c_3 w})$ plus the Gaussian tail. This proves (2).

## 2. Concentration after conditioning

Define $Y=j(x'-x)/x$. Without conditioning the martingale and [Chain, (5)](../balanced-flags/Chain.md), with the single-step Lipschitz bound $C F/j$ for $x'$, give
\[
                 \mathbb P(|Y|>r)\le2e^{-c w\min(r^2,r)}.           \tag{3}
\]
We claim that for each fixed $D>0$ (increasing $C_0$ if needed),
\[
                \mathbb E(Y^2e^{D|Y|}\mid X=0)\le C_D/w.           \tag{4}
\]
For $r\ge1/4$ the cost $1/p\le C\sqrt x$ in conditioning (3) is absorbed by reducing $c$ for sufficiently large $C_0$. The challenge is at smaller $r$.

Use the eigenspaces $V_t$ of $E_{jj}$ at $d+t$ and the cross term
\[
              C_{\rm cross}=\sum_{i<j}(E_{ij}E_{ji}+E_{ji}E_{ij}).
\]
On a child label in $V_t$ its scalar is
\[
         C_t=(j^2-1)x-j(j-2)x'-\frac{j}{j-1}t^2                   \tag{5}
\]
by subtracting the two Casimirs and $E_{jj}^2$. The outgoing maps $E_{ji}:V_t\to V_{t+1}$ have sum of adjoint squares $(C_t-jt)/2$ and the incoming maps from $V_{t-1}$ have sum of squares times adjoints $(C_t+jt)/2$, by the commutators. In these formulas $t$ is the signed deviation, and we will use only $t\ge0$.

Fix $r$ with $K/\sqrt w\le r\le1/4$ for a large absolute $K$. Start at the set of labels in $V_0$ with $r<|Y|\le1/4$. At level $t+1$ include every label receiving a nonzero component of one of the outgoing maps from the chosen set at level $t$. Each such label loses one box from the previous interlacing label. Indeed the span of the $E_{ji}$ is the dual defining module for $\mathrm{GL}_{j-1}$ under conjugation, so this follows from dual Pieri. Thus at each step $|Y|$ changes by at most $C F/x$ in the sense of an absolute difference, by the same Lipschitz bound as above.

Follow these sets for $0\le t\le \lfloor\sqrt x\rfloor$. The total change of $Y$ along a path is at most $C/\sqrt w$. Increasing $K$ if necessary, all chosen labels satisfy $|Y|>r/2$ and $|Y|\le1/2$. By (5), $j x\le C_t\le 3 j x$ there for large $w$. Let $I_t,O_t$ be the incoming and outgoing sums of squared Hilbert–Schmidt norms on the chosen subspace at level $t$, including all sources for incoming maps and all destinations for outgoing maps. Then
\[
             I_{t+1}\ge O_t,\qquad
             O_t\ge(1-2t/x)I_t .
\]
The first inequality holds because the receiving subspace contains the images of all the selected sources. The second is the scalar comparison $(C_t-jt)/(C_t+jt)\ge 1-2t/x$. The product of these factors through $\lfloor\sqrt x\rfloor$ is bounded below by a positive absolute constant. Since $I_t$ is comparable to $jx$ times the selected dimension, every level up to this point has selected dimension at least a fixed multiple of the starting dimension. The levels are disjoint. Dividing their dimension sum by the full dimension and using (3) gives
\[
   \mathbb P(r<|Y|\le1/4\mid X=0)
            \le \frac{C}{p\sqrt x}\mathbb P(|Y|>r/2)
            \le C' e^{-c' w r^2}.
\]
Together with the large-deviation estimate and the trivial bound below $K/\sqrt w$, integration proves (4). The comparison of dimensions across adjacent levels removes the factor $\sqrt x$ at the scale of typical fluctuations.

## 3. Normalization

By the exact conditional identity (2) of Lower and (2) here,
\[
    \mathbb E(Y\mid X=0)
      =\frac{2j-1-j\mathbb E|X|/(p x)}{j-2}=O(1/w).                \tag{6}
\]
For $|Y|\le j/2$ expand
\[
            (1+Y/j)^{-(j-1)/2}
           =1-\frac{j-1}{2j}Y+O(Y^2 e^{D|Y|})
\]
with an absolute $D$, by bounding the second derivative on this interval. The discarded probability and first moment outside it are also $O(1/w)$ by (4). Multiply the resulting conditional estimate by $p\sqrt{2\pi x}$ and use (2). This proves (1).

