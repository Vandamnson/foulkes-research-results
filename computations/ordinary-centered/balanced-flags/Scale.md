# The variance divided by the square of the largest normalized deviation

Local research draft, 14 December 2026. The estimates in this note remove the power bound on the width from the trace argument. Keep $B,W,v$ from [Chain.md](Chain.md) and write
\[
                           u=v/B^2.
\]
Thus $u=O(n)$, irrespective of the sizes of the parts. We use the notation for balanced traces in [Balanced.md](Balanced.md).

**Theorem.** Suppose $d=|\lambda|/n$ is integral. For sufficiently large $H$, if
\[
               H\ge (\log(2+n+B))^4,\qquad u\ge 16 H^{200},
\]
then
\[
 \left|\log(K_n/D_n)+\frac n2\log(2\pi v)\right|\le C n/H^6,\qquad
             |\chi_n(\pi)|/K_n\le \exp(-c k u)
                    \quad (k=|\operatorname{supp}\pi|\ge 2).       \tag{1}
\]
Consequently $[s_\lambda]h_n[h_d]=(K_n/n!)(1+O(e^{-c'u}))$.

We prove the scaled estimates directly, spelling out the changes to [Halving.md](Halving.md).

## 1. Scaling the chain

For the initial estimates allow $u\ge H^{200}/100$ and $\log(2+n+B)\le 2H$. Then $n\ge c H^{200}$. Use $n_0=\lceil n/H^8\rceil$. Throughout restriction to $j\ge n_0$, the spread is at most $2nB$ and $B_j\le C B H^8$. The variance estimate in Section 4 of Chain becomes
\[
 \mathbb P\{\exists j\ge n_0:\ |v_j-v|>v H^{-8}\}
                         \le 2n\exp(-c n u/H^{52}).                \tag{2}
\]
Indeed each step difference for the smaller variance as a function on the removal box has Lipschitz bound $C n B/j^2$. Until exit, apply (5) of Chain. The coefficient sum in the conditional moment bounds is at most $C v B^2 H^{24}/n$, valid for $|t|\le c n/(B^2 H^{24})$. At $|t|=c_0 n/(B^2 H^{32})$ the exit estimate has exponent at most $-c n u/H^{40}$ by the stopped argument, giving (2).

For $n/3\le m\le 2n/3$ we also have
\[
 \mathbb P\left\{|\mu|=md,\ B_m\ge(1+\eta)B\right\}
                      \le C\exp(-c\eta^2 n+C u/\eta)               \tag{3}
\]
for $0<\eta\le1/4$. In (3) of Chain simply retain the factor $t^2\le 1/B^2$ from (2) there. The lower estimate on the conditional character is unchanged.

## 2. Weight probability

We prove
\[
 \begin{split}
         K_n/D_n &\ge (2\pi v)^{-n/2}\exp(-C n/H^6),\\
         |\chi_n(\pi)|/D_n &\le (2\pi v)^{-n/2}
                                      \exp(C n/H^6-c k u),        \tag{4}
 \end{split}
\]
including the identity in the second line. First consider the lower bound. Along any path with no exit and current mean $d$, the one-coordinate probability (4) of Halving still holds. For its Fourier integral use the same cutoff $|t|\le H^{16}/\sqrt{v_j}$. Now $W_j\le C B H^8$, so the additive error by (2) of [Relative.md](Relative.md) is at most $C H^{56}/\sqrt u=O(H^{-44})$. This uses $W_j |t|=O(H^{24}/\sqrt u)$.
For the complementary range $|t|\le\pi$ above the cutoff use [Diameter.md](Diameter.md) in dimension $j$ with $l\le\min(|t|,2)$ after a scalar rotation. The absolute integrand is bounded by
\[
           \exp(-c\min(v_j t^2,v_j/W_j^2)).
\]
This is at most $\exp(-c H^{32})$ there. The error stays negligible compared with $1/\sqrt v$ since $\log(2+n+B)\le2H$ and $v\le C n B^2$. Thus the one-coordinate probability at $d$ is $(2\pi v)^{-1/2}(1+O(H^{-8}))$.

Iterate on nonexiting paths down to $n_0$, subtracting the unconditioned first exit probabilities as in Halving. By (2) their total is negligible compared with $\exp(-C n H)$ for any fixed $C$. The final balanced probability is at least $(1+2nB)^{-n_0}$ by the spread and the two-coordinate strings. Its logarithmic cost is $O(n/H^7)$. This proves the first line of (4).

## 3. Concentration of the torus angles

In the Fourier projection of (5) of Balanced let $g=ZP_\pi$, let $k$ be the support of $\pi$, and let
\[
                 \delta=H^{-12}/B,\qquad r_0=n/H^{10}.
\]
If $k>r_0$, estimate (1) of Relative bounds $|\phi(g)|$ by $\exp(-c k u)$, since $E(g)\ge k$. Half that saving absorbs the factor $(2\pi v)^{n/2}$. Assume now $k\le r_0$.

First suppose that no arc of angular radius $\delta$ contains $n-r_0$ of the eigenvalues of $g$. For $0<l\le\pi$ write $q(l)$ for the maximum number in an arc of radius $l$, using closed arcs. There exists $l\ge\delta$ such that
\[
              q(\min(2l,\pi))\ge n/2,\qquad
              q(\min(2l,\pi))-q(l)\ge c n/H^{11}.                  \tag{5}
\]
Indeed double the radius up to $\pi$ in $O(H)$ steps. The increments whose upper count is at least $n/2$ have total at least $r_0$.

Keep the $m=q(\min(2l,\pi))$ eigenvalues in a maximizing arc, branching away the other positions after diagonalizing $g$. This gives an absolute bound by a convex combination of normalized characters as in Balanced. Paths with an exit contribute at most (2). On the others the variance is at least $v/2$ and the normalized width $W_m$ is at most $C B$. The retained unitary $g'$ has operator norm distance at most $\min(2l,2)$ from a scalar unitary. Moreover
\[
                          E_m(g')\ge c (n/H^{11}) l^2 .
\]
For each scalar phase at least $m-q(l)$ eigenvalues are at angular distance at least $l$ from it. The minimum sum of squared distances to a unit scalar is $2m-2|\operatorname{tr} g'|$, which is at most $2 E_m(g')$. Apply (1) of Diameter to bound the contribution of the nonexiting paths by
\[
        \exp\left(-c\frac{n}{H^{11}}\frac{v l^2}{1+B^2 l^2}\right)
                                 \le \exp(-c n u/H^{35}).
\]
Combining with (2) gives a bound $\exp(-c n u/H^{52})$ after changing constants. We also have the unconditional bound $\exp(-c k u)$ from Relative. Their geometric mean suffices for the second inequality of (4) on this region since $u\ge H^{200}/100$.

It remains to consider an arc of radius $\delta$ containing at least $n-r_0$ eigenvalues. Each fixed phase is an eigenvalue. Discard at most $r_0$ fixed phases so all remaining fixed phases are in the arc, and keep every moved coordinate. As in Halving one can bound each choice separately. Under branching over those $r\le r_0$ discarded coordinates an exit contributes at most (2) pointwise. To retain the full $k$ saving even when $k$ is larger than $n/H^{52}$, separate the path sum into good and bad parts as follows. On every smaller label with $v_m\ge v/2$ in dimension $m=n-r$, $W_m\le C B$ and (1) of Relative gives the bound $\exp(-c k u)$. For other labels we need a sharper exit estimate at this short range.

For precision, the same martingale proof as (2) in dimensions $n-r_0\le j\le n$ gives
\[
                  \mathbb P\{\exists j\ge n-r_0:
                                |v_j-v|>v/2\}\le 2n e^{-c n u}.     \tag{6}
\]
Here $B_j\le C B$, the step Lipschitz bound is $C B/n$, and we sum over at most $n$ steps until the first such deviation. Use $|t|=c_1 n/B^2$ in the resulting exponential moment estimate, whose quadratic coefficient is at most $C v B^2/n$. Thus paths with an exit in (2) contribute at most the sum of (6) and $2n\exp(-c n u/H^{52}-c k u)$. Both are negligible in (4).

For nonexiting paths the remaining fixed phases, centered at their arithmetic mean, yield $\|\Theta\|\le 2\delta$. We have $k\le m/2$, so (1) of [Fixed.md](Fixed.md) bounds each integrand by
\[
                 \exp\{-v(1-C H^{-8})\operatorname{tr}\Theta^2/2-c k u\}.
\]
The same Gaussian integration as in Section 3 of Balanced with $p=n-r-k$ has cost
$\sqrt p(2\pi v(1-C H^{-8}))^{-(p-1)/2}$. The number of choices of discarded positions is at most $\exp(C(1+r_0)\log n)$. Since $\log(2+n+B)\le2H$ these costs together are at most $(2\pi v)^{-n/2}\exp(C n/H^6)$. This proves (4).

## 4. Shrinking with the scaled parameter

Assume the hypotheses of the theorem. Follow the two-group balanced branching of Section 3 of Halving, with fixed $H$ throughout. At a current label in dimension $j$ write $v_j,B_j,u_j$ for its parameters. Continue halving while
\[
                              j> k u_j H^2 .                        \tag{7}
\]
On the good paths below we have $v/2\le v_j\le2v$ and $B_j\le 2B$. In particular $u_j\ge u/8$, and $H\ge\log(2+j+B_j)/2$. At every step all moved coordinates fit in the first group.

Under the unconditioned dimension measure for the two labels, the probability that either variance leaves the relative window $H^{-8}$ around $v_j$ is at most $4j\exp(-c j u_j/H^{52})$ by (2). Under the balanced measure this remains at most $\exp(-c'j u_j/H^{52})$ by (4). On pairs in the window with both means equal to $d$, the ratio of the balanced probability to the dimension probability is at most $\exp(C j/H^6)$, again by (4) in all three dimensions. Indeed the mean constraint and interlacing imply $B_{\rm child}\le 3 B_j$, so the variance-divided-by-square parameter on each child is at least $(1-H^{-8})u_j/9\ge H^{200}/100$. Formula (3) with $\eta=H^{-1/2}$ therefore bounds the remaining probability that $B_{\rm first}>(1+\eta)B_j$ by
\[
        C\exp(-c j/H+C u_j\sqrt H+C j/H^6)
                                   \le \exp(-c' j/H)
\]
by (7). These two choices of window justify the bounds on $v_j,B_j$ along good paths, since there are at most $1+\log_2 n$ steps, $H\ge(\log(2+n+B))^4$, and $u\ge16H^{200}$.

On meeting the stopping condition, (4) gives the normalized trace bound $\exp(C j/H^6-c k u_j)\le\exp(-c'k u)$. The sum of the discarded masses along all earlier steps is at most $(1+\log_2 n)\exp(-c''k u H)$ by (7). This proves (1) by the successive expectation identity of Halving. The final character average follows by summing over support sizes.

