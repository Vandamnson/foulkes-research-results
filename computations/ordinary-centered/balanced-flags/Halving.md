# Shrinking the number of slots

Local research draft, 14 December 2026. This note gives a wider pointwise estimate than [Balanced.md](Balanced.md). We use the same $K_n,D_n,\chi_n$ and the centered parameters $B,v$ of [Chain.md](Chain.md). The number of slots is $n$ and $d=|\lambda|/n$ is an integer. All constants below are absolute.

**Theorem.** For sufficiently large $H$, suppose
\[
       H\ge(\log n)^4,\qquad B\le H,\qquad v\ge 2 H^{200}.            \tag{1}
\]
Then
\[
 \left|\log(K_n/D_n)+\frac n2\log(2\pi v)\right|\le C n/H^6,
 \qquad
          |\chi_n(\pi)|/K_n\le \exp(-c k v/H^2)                     \tag{2}
\]
for each nonidentity permutation moving $k$ positions. In particular
\[
          [s_\lambda]h_n[h_d]=\frac{K_n}{n!}
                          \left(1+O(e^{-c' v/H^2})\right).
\]
The issue for traces at small support is that a loss of order $n/H^6$ in the logarithm need not be small compared with $v$. We remove that loss by repeatedly restricting to a subspace of about half the dimension that still contains the moved slots.

## 1. The first estimate on the full space

In this section and the next, allow $B\le 4H$ and $v\ge H^{200}$ with $H\ge\log n$. Since $v\le C n B^2$, $n\ge c H^{198}$. We first prove
\[
 \begin{split}
     K_n/D_n&\ge (2\pi v)^{-n/2}\exp(-C n/H^6),\\
     |\chi_n(\pi)|/D_n&\le (2\pi v)^{-n/2}
                       \exp(C n/H^6-c k v/H^2),                  \tag{3}
 \end{split}
\]
including $k=0$ in the second line.

Use the branching chain of [Chain.md](Chain.md). Down to $j_0=\lceil n/H^8\rceil$, the probability that some row fails $|v_j-v|\le v/H^8$ is at most $2n\exp(-c n v/H^{52})$. We refer to this event as an exit. The bound holds for the unconditioned chain. Every row above the cutoff has $W_j\le C H^9$, where $W_j=1+\text{spread}/j$.

On any such row with mean $d$ and without an exit, the probability that the next coordinate has value $d$ is
\[
                     (2\pi v)^{-1/2}(1+O(H^{-8})).                 \tag{4}
\]
Indeed as in Section 1 of [Branching.md](Branching.md) use the traceless matrix with entries $t(1-1/j),-t/j,\ldots,-t/j$ in Fourier inversion over $[-\pi,\pi]$. For $|t|\le H^{16}/\sqrt{v_j}$ use (2) of [Relative.md](Relative.md), whose absolute error is $O(H^{9+16+32}/\sqrt{v_j})=O(H^{-43})$. The cost relative to the Gaussian integral is at most $O(H^{-27})$. Outside, (1) of Relative bounds the absolute integrand by $\exp(-c v_j t^2/H^{18})$. Integrating after the change of variable $\sqrt{v_j}\,t$ shows that the relative tail is at most $C H^9 e^{-cH^{14}}$. This proves (4), since $1/j=O(H^{-198})$.

The probability of choosing the required coordinates down to $j_0$ without exit is at least
\[
         \left((2\pi v)^{-1/2}(1-C H^{-8})\right)^{n-j_0}
                    -2n\exp(-c n v/H^{52}).
\]
To see this, at each step multiply the good mass by the lower bound in (4), then subtract the unconditional probability of first exit at that step. The sum of those probabilities is controlled by (6) of Chain. This subtraction is negligible, since $v=O(n H^2)$ and $H\ge\log n$. Finally each surviving smaller label has balanced weight probability at least $(1+8nH)^{-j_0}$. Indeed the balanced multiplicity is maximal by two-coordinate strings and every weight coordinate is in the interval spanned by the parts. Thus the lower bound of (3) follows from $j_0\log(1+8nH)=O(n/H^7)$.

## 2. Exceptional angles and interlacing

Use the torus projection (5) of Balanced. If $E(ZP_\pi)\ge n H^{10}/v$, (1) of Relative bounds the integrand in absolute value by
$\exp(-c n H^8-c k v/H^2)$, using $E(ZP_\pi)\ge k$. This gives the required saving even after accounting for the factor $(2\pi v)^{-n/2}$.

In the remaining region discard fixed phases outside distance $\delta=H^{-12}$ from the argument of the trace as in Section 2 of Balanced. Then
\[
             k\le n H^{10}/v,\qquad r\le C n H^{34}/v,
             \qquad m=n-r,\quad p=m-k,                             \tag{5}
\]
where $r$ counts discarded phases. Branch over the $r$ exceptional positions. The contribution of paths with an exit is at most $2n\exp(-c n v/H^{52})$ pointwise, since each normalized character has modulus at most one. It is negligible in (3), using (5).

For every other label in dimension $m$ we have $W_m\le C H$ and $|v_m-v|\le v/H^8$. The remaining short arc can be centered as in Balanced, so we have a traceless Hermitian matrix $\Theta$ of norm at most $2\delta$, vanishing on the moved $k$-space. The residual unitary on the moved coordinates has zero trace. Estimate (3) of Relative gives
\[
           \exp\left\{-h\operatorname{tr}\Theta^2/2-c k v/H^2\right\},
                 \qquad h=v(1-C/H^8).
\]
This bound is independent of the branching path. Integration of the $p$ remaining phases as in Section 3 of Balanced costs $\sqrt p(2\pi h)^{-(p-1)/2}$. The number of choices of discarded sets is at most $\exp(C(1+nH^{34}/v)\log n)$. All losses relative to $(2\pi v)^{-n/2}$ other than the displayed exponential saving have logarithm bounded by
\[
              C n/H^8+C(1+n H^{34}/v)\log(n H)=O(n/H^6).
\]
This proves the upper bound of (3).

## 3. One halving on the balanced space

Return to a label satisfying $B\le 2H$ and $v\ge H^{200}$. We use the following halving estimate when
\[
                       n>v k H^2,\qquad k\ge 2.                     \tag{6}
\]
Divide the coordinates into two groups of dimensions $m=\lfloor n/2\rfloor$ and $l=n-m$, with the whole support of $\pi$ in the first. By restriction to $\mathrm{GL}_m\times\mathrm{GL}_l$, a pair of labels $\mu,\nu$ occurs with some nonnegative multiplicity $c^\lambda_{\mu\nu}$. Use two probability measures on these pairs. The dimension measure has masses $c^\lambda_{\mu\nu}D_m(\mu)D_l(\nu)/D_n(\lambda)$, while the balanced measure has masses
\[
                  c^\lambda_{\mu\nu}K_m(\mu)K_l(\nu)/K_n(\lambda),
\]
where the two $K$ values are zero unless the means are both $d$. Under the dimension measure each marginal is the unconditioned restriction chain at the indicated dimension. Under the balanced measure $\chi_n(\pi)/K_n(\lambda)$ is the expectation of $\chi_m(\pi)/K_m(\mu)$, since the other group is fixed pointwise.

Except for balanced probability at most $\exp(-c n/H)$, the first label satisfies
\[
             |v_m-v|\le v/H^8,\qquad B_m\le(1+H^{-1/2})B.          \tag{7}
\]
Here are the details, retaining a margin in the variance hypothesis. For the variance window in either group use (6) of Chain under the dimension measure. Changing to the balanced measure costs at most $D_n/K_n$, so the exceptional mass from this step is at most $\exp(-c_1 n v/H^{52})$ for large $H$. When both variances are in their windows, the ratio of the balanced mass to the dimension mass is at most $\exp(C n/H^6)$. Indeed use (3) on the original label for the denominator and on each smaller label for the numerator. For the smaller labels, (3) has the same proof for $B\le 10 H$ and $v\ge H^{200}/2$, since these changes only affect absolute constants in (4), (5) and (6) of Chain. Both smaller labels with mean $d$ have $B_j\le (n/j) B\le 6H$ by interlacing. The Gaussian terms in the ratio cost $\exp(O(n/H^8))$. Finally use (3) of Chain on the first label with $\eta=H^{-1/2}$. By (6) here, $v\sqrt H<n/H^{3/2}$. Thus the width exception including the cost of changing measure is at most
$\exp(-c_2 n/H+C n/H^{3/2}+C n/H^6)$.
This proves (7).

## 4. Iteration

Start with (1) and iterate the balanced restriction while (6) holds. On good paths each current variance is between $v/2$ and $2v$ for the original $v$, since there are at most $1+\log_2 n$ halvings and the fractional change is at most $H^{-8}$. Likewise $B$ stays at most $2H$ since $(1+H^{-1/2})^{1+\log_2 n}=1+o(1)$ under (1). The support fits at every halving by (6). At every nonterminal step the exceptional mass is bounded by $\exp(-c k v H)$ for the original $v$. On any exceptional path use the bound one for the absolute normalized trace.

At the first terminal step of dimension $j$, the current value $v_j$ satisfies $j\le v_j k H^2$. Dividing the two estimates of (3) gives a normalized trace at most
\[
              \exp(C j/H^6-c k v_j/H^2)
                            \le \exp(-c_3 k v/H^2).
\]
The sum of the exceptional masses is smaller than this bound after changing constants. Taking the successive expectations proves (2) for nonidentity permutations. The logarithmic assertion at identity is already (3), and summing the estimates over at most $n^k$ permutations of each support size proves the last assertion of the theorem.

