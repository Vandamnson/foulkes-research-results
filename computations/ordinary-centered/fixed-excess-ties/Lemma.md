# Weight multiplicities after balancing at fixed rank

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Statement

For a partition $\lambda$ of length at most $n$ write $V_\lambda=\mathbf S_\lambda\mathbb C^n$ and $d_n(\lambda)=\dim V_\lambda$. For an ordered list $\alpha$ of $n$ nonnegative integers let $K_{\lambda,\alpha}=\dim V_\lambda[\alpha]$ denote its torus weight multiplicity. Write $\alpha^\downarrow$ for its decreasing rearrangement. A subgroup $G$ of the permutation matrices preserving a list $\beta$ acts on $V_\lambda[\beta]$. For a linear character $\chi$ of $G$ let $K^\chi_{\lambda,\beta}$ be the dimension on which $G$ acts by $\chi$.

For $G$ the full stabilizer, the ordinary multiplicity at $\lambda$ in $\prod_i h_{\alpha_i}$ is $K_{\lambda,\alpha}$ before imposing any symmetries. At the list $\beta$, imposing symmetry or alternation on every group of equal degrees gives $K^\chi_{\lambda,\beta}$ for $\chi=1$ or $\chi=\operatorname{sgn}$, respectively. This follows from matrix Cauchy, taking the weight of the columns and then its stabilizer character. The result also applies with separate choices of character on the groups.

**Lemma (proposed).** Fix integers $n=m+r\ge5$, $m,r\ge2$, $s\ge0$, and fix $\delta>0$. Suppose the largest entry of $\alpha$ is $v$, and at least $m$ entries are at most $s$. Take any $\lambda$ with $K_{\lambda,\alpha}>0$ and $\lambda_2\ge v^{1/5}$. Let $\beta$ have the same total as $\alpha$, and suppose
$$
       \sum_{i=1}^k(\lambda_i-\beta^\downarrow_i)\ge\delta v
                          \quad(1\le k<n).                            \tag{1}
$$
For all sufficiently large $v$, uniformly over the lists, label, subgroup and linear character above, one has
$$
                K^\chi_{\lambda,\beta}
                      \ \ge\ c(n,s,\delta)\,v^{m/5}K_{\lambda,\alpha},
                   \qquad c(n,s,\delta)>0 .                         \tag{2}
$$
One may use any fixed $\epsilon>0$ instead of $1/5$ in the hypothesis on $\lambda_2$, with exponent $\min(\epsilon m,(r-1)(m-1))$ in (2). The onset may then depend on $\epsilon$. We do not claim uniformity as $n$ grows.

There are two issues in this estimate. Averaging over equal output degrees can kill vectors. Section 3 uses rectangular polynomials to control that loss. The change in the underlying ordered weight multiplicity comes from the dimension factors contributed by the last $m$ coordinates, as shown in §§4–5.

## 2. Elementary weight estimates

We use the polynomial realization of $V_\lambda$ in the symmetric algebra on an $n$ by $n$ matrix of generators, by taking row highest vectors of type $\lambda$. The column group acts on this copy by the Schur representation, by the matrix Cauchy identity. Products of row highest vectors are row highest of the summed type, and multiplication by a fixed nonzero polynomial is injective. In particular
$$
              K_{\rho+\theta,\alpha+\gamma}\ge K_{\rho,\alpha}
                      \quad\text{if}\quad K_{\theta,\gamma}>0 .       \tag{3}
$$

We recall that $\alpha$ of the right total is a weight if and only if $\rho$ dominates $\alpha^\downarrow$, with $\rho$ the highest weight. Necessity follows from the positive roots and permutation invariance. For sufficiency, a transfer of one unit from a larger entry to a smaller entry cannot lower the weight multiplicity, by the two-coordinate $\mathfrak{sl}_2$ strings. Starting at $\rho$, move from the first surplus coordinate to the next deficit relative to $\alpha^\downarrow$. The surplus entry exceeds the deficit entry by at least two. The prefix sums stay above those of $\alpha^\downarrow$, and the sum of the absolute discrepancies drops by two. Iterating proves sufficiency. In particular the weights as nearly equal as possible have maximum multiplicity.

Write
$$
          d_h(\mu)=\prod_{1\le i<j\le h}
                  \frac{\mu_i-\mu_j+j-i}{j-i}                         \tag{4}
$$
by Weyl's dimension formula. If $\theta_i=\lfloor u\mu_i\rfloor$ with $0<u\le1$, then $d_h(\theta)\ge (u/2)^{\binom h2}d_h(\mu)$. Indeed $\theta_i-\theta_j+j-i$ is at least $j-i$ and also at least $u(\mu_i-\mu_j)$.

We will also use an upper bound at fixed rank $h\ge2$. Suppose $\mu_1-\mu_h\ge v/2$. For **every** weight $\zeta$,
$$
                 K_{\mu,\zeta}\le C_h\,v^{-(h-1)}d_h(\mu).           \tag{5}
$$
Choose $j<h$ with $\mu_j-\mu_{j+1}\ge v/(2h)$. The rectangle $(v^j)$ has at least $c_h v^{h-1}$ distinct weights. For example all integer lists of total $jv$ with entries in $[0,v]$ are weights by dominance. Choose the first $h-1$ entries within $v/(3h^2)$ of $jv/h$ and use the required sum to fix the last one. Adding these different weights to $\zeta$ and applying (3) gives
$$
            c_hv^{h-1}K_{\mu,\zeta}\le d_h(\mu+(v^j))
                        \le(1+2h)^{j(h-j)}d_h(\mu).
$$
The last inequality follows directly from the chosen gap in (4). This proves (5).

## 3. Preserving a permutation character

Fix $2\le p\le n-2$. There are constants $D,w$ with $pD=nw$ depending only on $n,p$ such that, if $\lambda_p-\lambda_{p+1}\ge D$ and every $\beta_i\ge w$, then
$$
           K^\chi_{\lambda,\beta}\ \ge\ \frac1{|G|}
                    K_{\lambda-(D^p),\,\beta-w\mathbf1}.             \tag{6}
$$

Use the first $p$ rows of the matrix of generators. For a $p$-set $I$ of columns denote the minor in increasing order by $\Delta_I$. For a set $T$ of $p-2$ columns and four distinct columns $i,j,k,l$ outside it form the ratio
$$
       R_{T;i,j,k,l}=
          \frac{\Delta_{Tij}\Delta_{Tkl}}
               {\Delta_{Tik}\Delta_{Tjl}} ,
$$
using unions in the subscripts. All these ratios have column weight zero. Their joint pointwise stabilizer in $S_n$ is trivial. Indeed, for any nonidentity permutation choose a four-set containing a moved column and excluding its image, possible since $n\ge5$. Choose $T$ in its complement. The four determinants in the ratio are distinct nonassociate irreducibles in the polynomial ring. Each determinant has irreducible zero locus by factorization of matrices of rank at most $p-1$ through dimension $p-1$, and is squarefree by multilinearity. The support of the factorization of the ratio recovers the four-set as the union of the four index sets minus their intersection. Thus this ratio changes under the permutation, regardless of reordering signs.

A complex linear combination $R$ of these ratios has trivial stabilizer for a suitable choice of coefficients, by avoidance of finitely many proper linear subspaces. Write
$$
       B=\prod_{|I|=p}\Delta_I,\qquad b_0=n!-1,\qquad
       D=b_0\binom np,\qquad w=b_0\binom{n-1}{p-1}.
$$
The polynomials $C_j=B^{b_0}R^j$ for $0\le j\le b_0$ have row highest type $(D^p)$ and equal column weights $w$. In fact $BR$ is polynomial and every term after cancellation is a product of the same number of minors, of the same column weight as $B$.

For a polynomial $f$ in the weight space on the right of (6), take the $|G|$ polynomials
$$
          \frac1{|G|}\sum_{\pi\in G}\chi(\pi)^{-1}\pi(C_j f),
                        \qquad 0\le j<|G| .
$$
All belong to the space on the left of (6). If all vanish, over the rational function field the equations have coefficient matrix $((\pi R)^j)_{j,\pi}$ on the unknowns $\chi(\pi)^{-1}(\pi B)^{b_0}\pi f$. This Vandermonde matrix is invertible, so $f=0$. The joint injection proves (6).

## 4. Lower bound at the output

Put $S_0=ms$ and $N=|\lambda|\le nv$. Dominance at the input gives $\lambda_1\ge v$ and $\sum_{i>r}\lambda_i\le S_0$. Therefore for some $2\le p\le r\le n-2$ we have
$$
          \lambda_p-\lambda_{p+1}
                \ge(\lambda_2-S_0)/(r-1)\to\infty.
$$
Take $D,w$ from §3. The gap eventually exceeds $2D$, and $\min_i\beta_i\ge\lambda_n+\delta v$ by (1). Write $\lambda'=\lambda-(D^p)$ and $\beta'=\beta-w\mathbf1$. Then (4) gives $d_n(\lambda')\ge 2^{-p(n-p)}d_n(\lambda)$, and (1) gives a margin of at least $\delta v/2$ for every proper prefix of $\lambda'$ over the sorted $\beta'$.

Let $u=\min(1/2,\delta/(4n))$, $\theta_i=\lfloor u\lambda'_i\rfloor$ and $\omega=\lambda'-\theta$. Both $\theta$ and $\omega$ are partitions. Take a balanced integer list $\gamma$ of total $|\theta|$. We have $|\theta|\le \delta v/4$. The list $\beta'-\gamma$ is nonnegative and is a weight of $\omega$. Indeed, at each proper prefix the decrease on the partition side is at most $|\theta|$, whereas the sum of the largest $k$ entries on the weight side can only decrease. Thus dominance holds after subtraction.

It follows by (3), (4) and the maximality of the balanced multiplicity that
$$
     K_{\lambda',\beta'}\ge K_{\theta,\gamma}
         \ge\frac{d_n(\theta)}{(N+1)^{n-1}}
         \ge c(n,\delta)\frac{d_n(\lambda)}{v^{n-1}} .
$$
Here the first $n-1$ coordinates determine a weight of given total. With (6) and $|G|\le n!$ this proves the same lower bound, after adjusting the constant, for $K^\chi_{\lambda,\beta}$.

## 5. Upper bound at the input

Order the input to put $m$ of its entries of size at most $s$ last. Branch off these coordinates one at a time. The one-coordinate branching rule removes a horizontal strip of the indicated size, each possible result once. This gives at most $(s+1)^{nm}$ chains to labels $\mu$ of length at most $r$. If $\xi=(\lambda_1,\ldots,\lambda_r)$, then $0\le\xi_i-\mu_i\le S_0$ for every such label. Thus $d_r(\mu)\le(1+S_0)^{\binom r2}d_r(\xi)$ by (4).

If $\lambda_r\le v/2$, each contributing $\mu$ has $\mu_1\ge v$ by the retained entry of size $v$, so (5) gives
$$
          K_{\lambda,\alpha}\le C(n,s)\,d_r(\xi)v^{-(r-1)} .
$$
In (4) the cross factors from either of the first two rows to each of the last $m$ rows give
$$
            d_n(\lambda)\ \ge\ c(n)\, (v\lambda_2)^m d_r(\xi)
$$
for sufficiently large $v$, since $\lambda_{r+1}\le S_0$. All remaining factors outside $d_r(\xi)$ are at least one. Combining with §4, the output to input ratio is at least a positive constant times $\lambda_2^m$.

If $\lambda_r>v/2$, the trivial bound $K_{\lambda,\alpha}\le C(n,s)d_r(\xi)$ suffices. All $rm$ cross factors from the first $r$ rows to the last $m$ now contribute at least $c(n)v$ each. Thus the output to input ratio is at least a positive constant times
$$
                          v^{rm-(n-1)}=v^{(r-1)(m-1)} .
$$
Since $(r-1)(m-1)\ge m/5$ for $r,m\ge2$, these bounds prove (2) and its stated variant. $\square$

## 6. A sufficient condition for the margin

One may use (1) without choosing the new degrees to be close to the mean of **all** $n$ degrees. Suppose $T$ entries of the input are replaced by $T$ new entries of the same sum. Among the replaced entries are $v$ and a value at most $s$. Suppose each new entry differs from their common mean by at most $v/(10T)$. Suppose also that every unchanged entry is in $[s+\delta_0v,(1-\delta_0)v]$ for some fixed $\delta_0>0$. Then (1) holds eventually with $\delta=\min(\delta_0,1/(2T))$.

In fact for $0<u<T$ the sum of the largest $u$ replaced entries exceeds $u$ times their mean by at least $\min(u,T-u)(v-s)/T$. To see this, write the decreasing list of replaced entries as $x$. The surplus times $T$ is $\sum_{i\le u<j}(x_i-x_j)$. The terms involving $i=1$ or $j=T$ alone contribute at least $(T-u)(x_1-x_u)+u(x_u-x_T)$, by separating each difference at $x_u$. For the new entries the same surplus is at most $\min(u,T-u)v/(10T)$ by the mean bound and the total sum.

Now fix a proper nonempty prefix of the decreasing output list. If it uses $0<u<T$ new entries, replace those by the largest $u$ old ones. The sum increases by at least $v/(2T)$ eventually. If it uses none, replace one selected unchanged entry by $v$. If it uses all $T$, restore the old list, then exchange its smallest entry for an omitted unchanged entry. In each endpoint case the increase is at least $\delta_0v$. This proves the claimed prefix bound for $\alpha^\downarrow$ over $\beta^\downarrow$, hence for $\lambda$ by input dominance.

## 7. Finite checks

Run in this directory with Python 3.10 or later and assertions enabled. Both checks use only the standard library.

```sh
set -eo pipefail
for name in orbit weights
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
```

* [Orbit check](orbit.py) evaluates the ratios in §3 on matrices over the prime field of order $2147483647$. For each $5\le n\le8$ and $2\le p\le n-2$ it verifies that one combination takes $n!$ distinct values, and all denominators are invertible. The [transcript](orbit.txt) covers 224160 evaluations on the successful trials. The computation certifies a nonzero Vandermonde determinant over $\mathbb C$ for those integral representatives.
* [Weight check](weights.py) tests the averaging injection for a single transposition in rank five with a smaller tailored rectangle, on 2804 weights. It also checks 582 examples of symmetric and alternating output multiplicities in rank six. At two rows it takes the difference of consecutive binary weights. It computes those weights once from permutation cycles and once by enumerating exponent lists through Gaussian binomials. The [transcript](weights.txt) includes a family with $\lambda_2$ of order $v^{1/5}$ and a family with the first two rows equal. Some finite examples have output smaller than the ordered input. The comparison in (2) has an unspecified positive constant and an asymptotic onset.
