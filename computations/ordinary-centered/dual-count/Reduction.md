# How close to a rectangle must a counterexample be?

Local ordinary Foulkes research draft. Characteristic zero. Independent review pending. No numerical threshold in $a$ is claimed.

**Theorem 5.** Let $a$ be sufficiently large. Suppose there is a counterexample with second row $W=a+k$ where $1\le k\le a^{1/67}$. Keep the tail $\rho$ after deleting the first row. Replace $b$ by $\min(b,W)$ and adjust the first row $L$ to preserve the total size $ab$ at the new parameters. This gives a counterexample with
\[
 \begin{gathered}
           a<b\le W,\qquad L=O(ka\log a),\\
     \sum_{i=2}^a(W-\lambda_i)=O(ka\log a),\qquad
     a-\ell(\lambda)=O(k\log a),\qquad
     \#\{i\ge2:\lambda_i>a\}\ge a/(4k).                           \tag{14}
 \end{gathered}
\]
Parts through row $a$ are padded with zeros. In particular at any **fixed** positive excess $k$, one need only consider reduced shapes within $O_k(a\log a)$ moved boxes of the $a$ by $b$ rectangle, with only $O_k(\log a)$ missing rows. All statements about the first row use the reduced parameter. This does not prove the comparison for the shapes left by (14).

## 1. A lower-tail estimate with the complementary degrees

Here is a refinement of the site bound in [Random flags and the ordinary Foulkes comparison](../centered-flags/main.tex). We use $r=b-1$, $W=\rho_1=a+k$,
\[
       G=(L-a)/r,\qquad
       \mathcal W=\text{sum of the largest $r$ values of }
                   \min(c_i,r-c_i),\quad c_i=\rho'_i
\]
with zero padding as needed. We allow arbitrary $a<b$ and $k\ge1$ in this section and suppose $\ell(\lambda)\le a$. Then $G\ge0$. Put $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$.

**Lemma.** If
\[
           \mathcal W\ge1000r\log b,\qquad
           (G+1)^2\ge 16(1+W/r)(k+G)\log b,                     \tag{15}
\]
then $T>b^{100(b-a)}S$.

To see this, use the probability law of the exponent $X$ of one letter in $s_\rho(1^r)$, counting monomials with multiplicity. Its complement $Y=W-X$ has the same law as an exponent in the Schur polynomial of $\mu=(W-\rho_r,\ldots,W-\rho_1)$, by the dual determinant identity. In particular
\[
                    m=\mathbb EY=W-|\rho|/r=k+G .
\]
For $t\ge0$ set $z=1-e^{-t}$. The flag integral of Section 4 of the cited draft, at a rank-one change from the identity to $\operatorname{diag}(1,\ldots,1,e^{-t})$, gives
\[
 \mathbb E e^{-tY}
    = \mathbb E\prod_j\left(1-z\sum_{i\le\mu'_j}P_i\right)
    \le\mathbb E\exp\left(-z\sum_i\mu_i P_i\right)
    \le\prod_i(1+z\mu_i/r)^{-1}.
\]
Here the $P_i$ are the squared moduli of the entries of a uniform complex unit vector. For the last bound write them as the proportions of independent mean-one exponentials. Their total is independent of the proportions, has mean $r$, and can replace $r$ in the numerator of the exponent $-z\sum_i\mu_i P_i r/r$ by conditional Jensen. The exponential integrals give the product. This works for every $t\ge0$.

Since $\log(1+x)\ge x-x^2/2$ for $x\ge0$ and $t-t^2/2\le z\le t$,
\[
          \log\mathbb E e^{-tY}\le -tm+t^2m(1+W/r)/2 .
\]
The failure event $X>a$ is $Y\le k-1$. Using $t=(G+1)/(m(1+W/r))$ proves
\[
                 \Pr(X>a)\le
                  \exp\left(-\frac{(G+1)^2}{2m(1+W/r)}\right).   \tag{16}
\]
Under (15) the right side is at most $b^{-8}$.

For clarity, the rest of the comparison uses Sections 5, 6, 8 and 9 of the cited draft. The trace argument there uses [Meckes, Theorem 5.16](https://case.edu/artsci/math/mwmeckes/elizabeth/Haar_book.pdf#page=159) for $\mathrm{SU}(r)$. Its capped estimate and (16) give $T\ge \dim\mathbf S_\rho(\mathbb C^r)/(2b!)$. The Weyl dimension comparison in Section 9 then gives the stated ratio, including the case when too few columns are away from the extreme heights at the *source* rank. The comparison needs only this lower bound on $T$ and the first inequality of (15).

## 2. The reduction

A counterexample must have $\ell(\lambda)\le a$ by Pieri. If $b>W$, at $b_0=W$ the first part after adjustment is at least $W$ because $|\rho|\le(a-1)W$. For $b\ge W$ the source is constant in $b$ at fixed tail. Indeed the site bound on $a$ centered sites is automatic by horizontal Pieri, as in Section 1 of [Height.md](Height.md). The target does not decrease with $b$, by multiplication by the generator of highest weight $(a)$ in the polynomial algebra on $\operatorname{Sym}^a$. Thus the reduced parameters still give a counterexample. From now on $a<b\le W$.

Write $\rho=(W,\tau)$, $Z=\tau_1$ or zero, $H=\ell(\rho)$. For large $a$ we have $W\le3a/2$. By the exact cancellation in [Growing-tails.md, Section 2](../binary-asymptotics/Growing-tails.md), $HZ\ge|\tau|>a/4$. In particular if $H<(a/4)^{1/33}$, then $Z>(a/4)^{32/33}$, $H<Z^{1/32}$ and $k\le Z^{1/4}$ for large $a$. This contradicts [Theorem 4](Growing-rank.md). Hence
\[
            H\ge(a/4)^{1/33},\qquad
        h_*=c_{a+1}\ \ge\ \frac{H-k+2}{k(k+1)}-1
                      \ \gg\ \log b
\]
with the last ratio tending to infinity uniformly, since $1/33-2/67>0$. The middle bound is (6) of [Height.md](Height.md).

If $\mathcal W\ge1000r\log b$, (15) must fail at its second condition. As $W/r\le2$, this forces
\[
                   G=O(\log b+\sqrt{k\log b}).
\]
In particular $L=O(ka\log a)$. In this case the total column deficit
\[
                \sum_{i=1}^W(r-c_i)=rW-|\rho|=rk+L-a             \tag{17}
\]
is $O(a(k+\log a))$. Consequently at most $O(k+\log a)=o(a)$ columns have height below $r/2$.

If $\mathcal W<1000r\log b$, the sum of $\min(c_i,r-c_i)$ over **all** $W$ columns is at most $(W/r)\mathcal W=O(a\log b)$ by the average of the largest $r$ values. Every column through $a+1$ has height at least $h_*$, so at most $O(a\log b/h_*)=o(a)$ of those columns can have height below $r/2$. There are only $k-1=o(a)$ additional columns. Again all but $o(a)$ columns have height at least $r/2$.

In both cases put $B=\sum_{i=a+1}^{a+k}(1+c_i)$. If $B\le a/3$, we have $c_B\ge r/2>B$, contrary to Section 6 of Height. Thus $k(1+h_*)\ge B>a/3$, which gives $h_*\ge a/(4k)$ eventually. In the second case the count of columns of height below $r/2$ therefore improves to $O(k\log b)$ including the last $k-1$. These columns contribute $O(ka\log b)$ to (17), and the others contribute $O(a\log b)$ by the minimum sum. This proves the same asserted bound on $L$ in both cases.

Finally the tail deficit relative to $a-1$ rows of length $W$ is $(a-1)W-|\rho|\le rW-|\rho|$. Every missing row costs $W$. This proves (14). The number of boxes moved relative to the rectangle of width $b$ is the sum of positive deficits below $b$, bounded by the same tail deficit.

