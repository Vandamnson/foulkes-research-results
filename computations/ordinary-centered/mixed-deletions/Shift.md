# The two-box term with a large suffix

Keep the assumptions of [Strip](Strip.md). If $a<m\le3a/2$, its opening reduction left only $k\ge a^{1-o(1)}$, already treated. At $m>3a/2$ take subsequences on which $\log(k/A)/\log a$ converges. A positive limit is treated by Strip with a sufficiently small fixed $\sigma$. It remains to treat
\[
        3a/2<m\le a^{2-\omega},\quad
                        2\le k\le A a^{o(1)},\qquad A=\sqrt m.
\]
Use the [earlier shifted singleton calculation](../short-suffix/Shift.md), with $U=A a^{-\delta/2}$ and $(\alpha,\nu)$ now the split of the rows below the second. The list $\alpha$ may be empty. In its notation $p=|\nu|$, $|\alpha|+p=o(a)$, and the positive difference $L$ of the replacements satisfies
\[
                  L\ge [s_{(m-a,\alpha',\nu')}]P(1)
\]
after deleting two boxes in a horizontal strip of $(\alpha,\nu)$. All identities through (1) there hold as written.

## 1. Lower estimate

Use the spatial saddle for $P(z_*)K_{\nu'}(z_*)$ with retained exponents $(m-a,\alpha')$ shifted for their own Vandermonde, where $z_*=\exp(-a^{-3})$ is fixed. This exists by the continuation in [Strip, Section 1](Strip.md) since $m-a\gtrsim m$ and the smallest retained slope is at least $U-2$. Write $x$ for the long radius, $y$ for the other radii and $c=-\log x$. We have
\[
 M=A a^{o(1)},\quad c=A^{-1}a^{o(1)},\quad
       \prod_i(1-y_i)^{-1}=a^{o(1)},\quad ac\ge a^{\omega/2-o(1)}.    \tag{1}
\]
Indeed $M\gtrsim A$ by (2) of Strip. If $M/A$ grew by a fixed positive power on a subsequence, the sum of the retained secondary geometric means would be $o(1)$ by that formula and the bound on $k$. The first mean is $O(m/M)$, contradicting the definition of $M$. This gives the first two estimates and hence the last two.

Use the spatial version of (5) in Strip without the factors $W$, the count angle or the degree cap. In detail, [Prices](../growing-height/Prices.md) with fixed count gives the spatial derivative bounds as in [Singleton, Section 2](../growing-height/Singleton.md). The estimates for the added term $\log K_{\nu'}$ are precisely [Sites, (4)](Sites.md). The gap survives deletion of two boxes. At the split index the sparse expansion in (2) of Strip applies when its radius is $\le a^{-\epsilon}$, otherwise the center exceeds $U$ by a fixed power. Thus (5)–(6) of Sites give the local amplitude and complement bound as in Strip, now at the retained letters $(x,y)$. The spatial damping (5) of [Alternation](../growing-height/Alternation.md) suffices. We may take $\tau\le \min(\delta,\omega)/5000$ in those estimates.

As in the earlier Shift, count positivity gives the lower bound at one. Replacing the real factors at $z_*$ by those at one costs a ratio $1+o(1)$ by the count degree of $K_{\nu'}$ and the pure integral bound in Singleton. By (2)–(3) of Sites,
\[
   \frac{K_{\nu'}(1,x,y)}{K_\nu(1,x,y)}
     =\frac{D_{\nu'}}{D_\nu} B^{|\nu'|-p}\exp(O(p/M)),
         \qquad B=(1-x)^{-1}\prod_i(1-y_i)^{-1}-1 .
\]
The dimension ratio is at least one by one-box induction, and at most two boxes changed. Restoring $\alpha$ in the monomial also costs at most a polynomial by the slope equations. We obtain
\[
    L\ge \mathcal E\exp(-a^{o(1)}),\qquad
    \mathcal E=K_\nu(1,x,y)P(1,x,y)x^{a-m}y^{-\alpha}.               \tag{2}
\]

## 2. Upper estimates for both errors

We justify using Section 2 of the earlier Shift with $K_\nu(1,x,y)$ replacing $D_\nu B_0^p$. Its positive-degree site product $Q_\infty$ differs from $P$ by singleton factors. In the suffix series their total change in log coefficient is $O(p a^{o(1)}/M)$ by [Stability, Section 1](Stability.md). Removing the pure long singleton has no effect on the suffix series. Moving the count log radius up to $3c/2$ costs at most $3pc/2=o(1)$ since $p/M\le a^{-\epsilon}$ and (1) holds. The suffix series is a polynomial in count, and (1) of Stability or the weighted coefficient bounds in Sites hold also on this real extension above one. In particular in positive-degree modes the power $l$ incurs at most $e^{3cl/2}$, absorbed into the constant to the power $kl$. Restricting the upper degree can only decrease the unsigned coefficient majorants by Schur positivity. For the pure product use exactly the estimates of [Singleton, Section 3](../growing-height/Singleton.md). Thus (6) of Sites bounds the unsigned base on each indicated torus including the cross terms by
\[
              K_\nu(1,x,y) Q_\infty(1,x,y)\exp(a^{o(1)}).           \tag{3}
\]

For extra layers and their remainders in [the earlier Shift, Section 2](../short-suffix/Shift.md) use the last multiplier estimate in Sites. In those norm bounds replace $p/B_0$ by $4p/B$ to dominate $2p$ divided by the linear coefficient at all the real tilts. The latter is comparable to $B$ with ratio tending to one also after caps $\ge a$, by the reserved degree estimate in Stability. Since $p/B\le a^{-\epsilon+o(1)}$, the geometric bounds there still cost $O(1)$ for this additional letter. In particular the omitted layers cost $\exp(-ac/3)$, the nonlinear term on layer $j$ costs at most $x^{2j}a^{o(1)}$, and extension of the linear term costs at most $x^j e^{-jc}a^{o(1)}$. For the count tails the tilt saves $e^{-jc/2}$ in the shifted singleton term and $e^{-ac/2}$ in the degree term, with $x^j$ outside in both cases. This uses the absolute graded majorant in (6) of Sites before extracting the signed coefficient.

Consequently both errors are bounded by (3) times $x^j e^{-ac/4}$. Summation as in that calculation gives $|T-S-L|\le \mathcal E e^{-ac/5}=o(L)$ by (1)–(2). This proves strict comparison and completes the subquadratic range.

