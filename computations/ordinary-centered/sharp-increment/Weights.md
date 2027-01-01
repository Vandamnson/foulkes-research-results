# Moving a bounded multiple of the scalar scale to larger support

Set $\sigma=\pi/\sqrt6$, $h=\sqrt K/\sigma$, $p=|\nu|$, $q=\nu_1$, $E=N-q$. Assume $h,E/h,p/h\to\infty$ and $\ell(\nu)\le N-1$. Use the transverse support filtration $A_e(m)$ and scalar module $P_j(m)$ of [the first-row test](../missing-site/Row.md).

**Proposition.** For every fixed real $M\ge1$ there are integers $f=4Mh+O_M(1)$ such that
$$
 \sum_{1\le e\le Mh}
       \langle P_K(N+1), A_e(N+1)\rangle_{N+1}
          \le \exp(-h)\langle P_{K-1}(N),A_f(N)\rangle_N            \tag{1}
$$
eventually. The factor $\exp(-h)$ can be replaced by $\exp(-Dh)$ for any fixed $D>0$. In particular (1) bounds the full cost of the corresponding $C_e$ since each is a submodule of $\bigoplus_{t=0}^K R_t(N+1)=P_K(N+1)$.

**Proof.** Let $M_j$ be the sum of the weight spaces of $S_\nu\mathbb C^j$ having positive weights on all $j$ coordinates. The symmetric group acts by permutation of the coordinates. The support-$j$ quotient $A_j(m)$ is a quotient of
$$
        \operatorname{Ind}_{\mathfrak S_j\times\mathfrak S_{m-j}}^{\mathfrak S_m}
                      (M_j\boxtimes\mathbf1).
$$
When $j+q\le m$ and $2j\le m$, its multiplicities at tails exactly $j$ are
$$
       [(m-j,\kappa):A_j(m)]=[\kappa:M_j],\qquad \kappa\vdash j .    \tag{2}
$$
Indeed before centering this is Pieri in the indicated induced module. The [support presentation](../simultaneous-powers/Charge.md#2-stability-of-the-transverse-coefficients) shows that the centering relations involve at most $j-1$ freely chosen labels, so have no constituents at these tails. The numerical conditions hold here for $j=O_M(h)$.

For the upper bound, restrict scalar monomials to the first $e$ and the remaining labels. Each orbit is specified by two exponent partitions, and the dimension it can contribute is at most $\dim M_e$ by reciprocity. Consequently
$$
   \langle P_K(N+1), A_e(N+1)\rangle_{N+1}
            \le\dim M_e\,[z^K]\prod_{j\ge1}(1-z^j)^{-2}
            \le\exp(O(h))\dim M_e .                               \tag{3}
$$
For the last step take $z=\exp(-1/h)$ and bound the logarithm of the product by $2\sum_{m\ge1}h/m^2$ using the geometric series.

### Balanced weights at rank $f$

Choose a fixed even integer $r\ge100 M^2$ and put $f=r\lceil4Mh/r\rceil$. Set $x=p/f$, so $x\to\infty$. Fix $1\le e\le Mh$ and assume $M_e\ne0$. Some weight $\mu$ in $M_e$ has multiplicity at least
$$
                   \dim M_e\big/\binom{p-1}{e-1}.
$$
Append $f-e$ zeros to $\mu$. This preserves multiplicity in $S_\nu\mathbb C^f$ by the semistandard tableau basis.

Every nonnegative integer weight of size $p$ on $f$ labels whose largest entry is at most $2x$ has multiplicity at least that of $\mu$. Indeed after decreasing rearrangement $\mu$ dominates every such weight $\lambda$. For $j\le e$, the first $j$ entries of $\mu$ sum to at least $jp/e\ge 2jx$. For $j>e$ the sum is $p$.

To check multiplicity monotonicity directly, given a dominating weight different from $\lambda$, take the first index $j$ where its entry is below $\lambda_j$, and an earlier $i$ with an excess. Transfer one unit from $i$ to $j$. The old difference at those two coordinates was at least two. The matrix unit $E_{ji}$ is injective on the old weight space by the ordinary $\mathfrak{sl}_2$ strings on coordinates $i,j$, since on a positive weight the lowering operator is injective. The new weight still dominates $\lambda$ even before reordering since every affected partial sum had an excess. Sort again, which preserves multiplicity, and repeat. The sum of squares strictly decreases at each transfer, proving the assertion.

Group the $f$ labels into $f/r$ consecutive blocks of size $r$. There are at least
$$
                              (x/8)^{f/2}                            \tag{4}
$$
weights as above with all entries positive and pairwise distinct within each block. To see this, group the labels within each block into consecutive pairs. Fix their pair sums to be $\lfloor2x\rfloor$ or $\lceil2x\rceil$ so that the overall total is $p$. In each pair choose the first entry in $[x/2,3x/4]$ and let the second be the remainder. The first and second entries lie in disjoint intervals and all are at most $2x$ for large $x$. At each step at most $2r$ values are forbidden by earlier choices in that block, leaving at least $x/8$. Here $r$ is fixed.

Let $G=(\mathfrak S_r)^{f/r}$ permute the labels within these blocks. Each weight in (4) has trivial stabilizer. Summing the translates of one weight vector over $G$ is injective on its weight space, since projection onto the original weight recovers the vector. Distinct orbits have disjoint weight supports. Thus
$$
                 \dim M_f^G
          \ \ge\ \frac{(x/8)^{f/2}}{(r!)^{f/r}\binom{p-1}{e-1}}\dim M_e .
                                                                         \tag{5}
$$

### Using the invariant dimension in the scalar count

By successive horizontal Pieri, $\dim[\kappa]^G$ equals the number of semistandard tableaux of shape $\kappa$ with exactly $r$ copies of each entry $1,\ldots,f/r$. Their weight is
$$
              t=\frac f2\left(\frac fr+1\right)<K-1
$$
for all large $K$, by $r\ge100M^2$ and $K=\sigma^2 h^2$. Each yields a tableau of shape $(N-f,\kappa)$ and weight $K-1$ by using zeros in the first row except for $K-1-t$ at its far right. Indeed $N>2f$ so every box of $\kappa$ has a zero above its column in the first row. By (2) and the scalar tableau formula this proves
$$
          \langle P_{K-1}(N),A_f(N)\rangle_N\ge\dim M_f^G.             \tag{6}
$$

Finally, uniformly for $1\le e\le Mh\le f/4$,
$$
 \log\binom{p-1}{e-1}
       \le e\log(\mathrm e p/e)
       \le \tfrac f4\log(4\mathrm e x).
$$
The logarithm of the factor multiplying $\dim M_e$ in (5) is therefore at least $(f/4)\log x-O_M(f)$. Since $x\to\infty$, this dominates the cost in (3) and any fixed multiple of $h$, also after summing over the $O_M(h)$ possible supports. This proves (1). $\square$
