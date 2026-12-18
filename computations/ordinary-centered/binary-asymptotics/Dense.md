# Two-column tails with fixed gap and fixed number of missing rows

Local research draft, 13 December 2026. Independent mathematical review pending. We use the notation and identities of [Two-columns.md](Two-columns.md), abbreviated TC. The proof is about ordinary multiplicities in characteristic zero.

**Theorem.** Fix $d\ge1$ and $x\ge1$. For sufficiently large $a$ depending on $x,d$, put $b=a+d$ and $m=a-x-1$. For every $1\le n\le m$ and every partition $(A,B,2^n,1^{m-n})$ of $ab$, the ordinary comparison holds.

Here $x-1$ counts the missing rows relative to length $a$. There is no restriction on the ratio $n/a$. Take $d\ge2$ by [Adjacent.md](../super-characters/Adjacent.md) and set $y=x+d$ as in TC. By [Height.md](Height.md) it suffices to treat sequences with
\[
              a\to\infty,\qquad n\ge c a^{2/3}
\]
for a fixed $c>0$. All constants below may depend on $x,d,c$. Put $s=A-B$. Invert the whole symmetric polynomial in TC so its terms are $z^{-C}R(z)$.

## 1. A second Vandermonde identity

For $k\ge2$ regroup TC (3) by $0\le j<d$, $0\le h\le x+j$. Within each group $k$ varies from $k_0=\max(2+h,j+1)$ to $n$. All these groups exist along the sequence eventually. Fix $j,h$ and put
\[
 \begin{gathered}
   r=b-j,\quad T=m+2+h,\quad e=y-j-1-h,\quad J=n+e,\quad
   u=x+j-h,\quad T+J=r+n,\\
   p=a-k+j+1,\qquad v=k+e.
 \end{gathered}
\]
Use the ordinary Gaussian $g(i,j)$ from [Hooks.md](Hooks.md), and ordinary binomial notation $\binom ij_q=g(j,i-j)$, zero outside the natural range. For $q=z^{-2}$ let $E$ be the highest exponent at infinity of the inverted term at $k=n$, i.e. $D-C$ in TC (4) at that index. Define
\[
             P_{jh}(q)=z^{-E}\sum_{k=k_0}^n z^{-C}R(z).
\]
For $1\le k\le n$ with $k\ge k_0$ the exponent relative to the top in powers of $q$ is
\[
               (E-D+C)/2=(n-k)(T-k).                              \tag{1}
\]
Indeed direct substitution gives $D-C=-2k^2+2k(T+n)$ plus a constant independent of $k$. The group contributes $[q^K](1-q)P_{jh}(q)$ at $K=(E-s)/2$.

Consider $n$ distinct positions chosen from $0,\ldots,T+J-1$ with probability proportional to $q^{\text{sum of positions}}$, initially $0<q\le1$. Write $k$ for the number chosen in the first $T$ positions. Its probabilities are
\[
 \pi_k(q)=\frac{q^{(n-k)(T-k)}\binom{T}{k}_q\binom{J}{n-k}_q}
                          {g(n,r)} .                              \tag{2}
\]
This follows by summing over each block of positions, removing the common power $q^{\binom n2}$. The identity extends rationally, and is regular for $0<|q|<1$.

Write $[i]_q=(1-q^i)/(1-q)$ and define
\[
\begin{split}
 W_k(q)={}&[r-p]_q
      \prod_{i=2}^{h+1}[k-i]_q
      \prod_{i=1}^{x+j}[m-k+1+i]_q
      \prod_{i=1}^{u}[r-n-1+k+i]_q\quad(k\ge k_0),\\
 W_k(q)={}&0\quad(k<k_0),\\
 F(q)={}&
 \frac{[m-n+1]_q}
 {[h]_q!\,[u]_q!\,\prod_{i=m+1}^{T}[i]_q\,
                             \prod_{i=1}^{u}[T-1-n+i]_q},\\
 V(q)={}&g(n,r)\,g(J,T-1-n).
\end{split}
\]
Then the exact identity is
\[
                  P_{jh}(q)= V(q) F(q)\sum_k\pi_k(q) W_k(q).      \tag{3}
\]
To check it, express the five ordinary Gaussians of TC (3) by factorials. After removing the binomials $\binom T k_q\binom J{n-k}_q$, the quotient of all remaining factors by $W_k$ is
\[
       \frac{[m-n+1]_q [r-1]_q! [m]_q!}
        {[h]_q! [u]_q! [a+j-n]_q! [T]_q! [J]_q!}
                =g(J,T-1-n)F(q),
\]
since $r-1=J+T-1-n$ and $a+j-n=T-1-n+u$. In this cancellation $[k-2]_q!/[k-2-h]_q!$ produces the first product of $W_k$. Together with (1)–(2) this proves (3). In particular
\[
                          E=\deg V+O(a)                            \tag{4}
\]
by substitution. Indeed at $k=n$ the degree of the two binomials is $n(T-n)$ and $-C=n^2+O(a)$ by TC (3). Hence $D-C=nT+J(T-1-n)+O(a)$, and $nT-nr=-ne=O(a)$. This is an estimate on the top exponent of the shifted term, not on its degree before shifting.

## 2. How the positions concentrate

Set $\rho=e^{-t}$ with $t=o(1)$ nonnegative, $L=\min(n,1/t)$ and $M=\min(a,1/t)$ with infinite reciprocals at zero. Then
\[
                  L\to\infty,\qquad L\le M\le C L^{3/2}.           \tag{5}
\]
Uniformly in this range, the probability $\pi_k(\rho)$ outside a window $|k-\kappa_t|\le L^{2/3}$ is $O(\exp(-c_1L^{1/3}))$ for a choice of center satisfying
\[
                         \kappa_t\gtrsim n,\qquad
                         T-\kappa_t\gtrsim M.                      \tag{6}
\]

To prove this take independent Bernoulli trials at positions $i=0,\ldots,T+J-1=n+r-1$ with odds
\[
            \rho^{i+1-n}\frac{1-\rho^n}{1-\rho^{r+1}} .
\]
Use the limit at one. Conditioning on $n$ successes gives precisely (2), and $n$ is a mode, as checked for Gaussian polynomials in [Growing-tails.md, Section 5](Growing-tails.md). The total variance is $O(L)$ and the conditioning probability is $\gtrsim (1+\sqrt L)^{-1}$ by the mode argument in [Hooks.md, Section 2](Hooks.md). Take $\kappa_t$ to be the unconditioned mean number of successes among the first $T$ trials. For their sum $X$, $\log\mathbb E\exp(v(X-\kappa_t))\le C L v^2$ when $|v|\le1$, by the exponential Taylor bound for each bounded centered trial and independence. Taking $v=\pm c_2 L^{-1/3}$ for small $c_2$ gives the claimed tails even after conditioning.

If $nt\le1$, odds on the first $\lfloor M/4\rfloor$ positions are comparable to $n/M$, giving the first bound of (6). For $nt>1$, all the first $n$ trials have odds bounded below. For the second bound of (6), if $T-n\ge M/4$ use the first $\lfloor M/4\rfloor$ positions after the first $n$ trials, whose odds are bounded above. Otherwise $n\ge T-M/4$ and the last $\lfloor M/4\rfloor$ positions among the first $n$ have bounded odds as well. This proves (6).

Inside the window, $k\gtrsim n$ and $T-k\gtrsim M$. Each argument in $W_k$ is therefore at least a positive constant times $L$ and is $O(a)$. For the last product use $r-n-1+k\ge k-O(1)$. At $\rho$ the factors are between $c_3 L$ and $C_3 M$. Choose an integer $\bar k$ nearest to $\kappa_t$. On this window
\[
 W_k(\rho)=(1+O(L^{-1/3}))W_{\bar k}(\rho).
\]
Indeed changing a geometric length by $O(L^{2/3})$ changes its value by at most that amount, and the number of factors is fixed. Outside the window $W_k(\rho)$ is at most a fixed polynomial in $M$, so the same probability tail, up to adjusting the constant in the exponent, holds after weighting by $W_k(\rho)$ and renormalizing.

## 3. Uniform integral estimates

Let $\mu_t,\sigma_t^2$ be the exponent mean and variance for $V$ at $\rho$. The first Gaussian in $V$ has sides $n,r$ with $r\sim a$, while the second has smaller side at most $n+O(1)$ and larger side $O(a)$. Hence $\sigma_t^2\asymp LM^2$, and TC (5) holds for $V$. Use $t>0$ with $t\sigma_t\gtrsim1$.

For bounded $\sigma_t\theta$, with $q=\rho e^{i\theta}$, we claim
\[
       P_{jh}(q)/P_{jh}(\rho)=
                 \exp(i\mu_t\theta-\sigma_t^2\theta^2/2)(1+o(1)).
                                                                    \tag{7}
\]
Indeed by the Gaussian Taylor expansion at bounded scaled angles, $|g(n,r)(q)|\gtrsim g(n,r)(\rho)$, with a constant depending on the scaled interval. Formula (2) gives $|\pi_k(q)|\le C\pi_k(\rho)$ and $\sum\pi_k(q)=1$. All geometric sums of length $O(a)$ have relative variation $O(M|\theta|)=o(1)$. Thus $F(q)/F(\rho)=1+o(1)$ and on the window $W_k(q)=(1+o(1))W_{\bar k}(\rho)$. Outside the window the weighted sum is negligible by Section 2. Substitution in (3) proves (7).

For every fixed $p\ge0$ the absolute integrals on this scale with weight $(1+\sigma_t|\theta|)^p$ have uniformly vanishing tails as the cutoff on $|\sigma_t\theta|$ increases. To see this go back to the individual terms of TC (3). Their shares in $P_{jh}(\rho)$ are exactly the probabilities in (2) weighted by $W_k(\rho)$ and renormalized. At all angles each term has modulus relative to its value at $\rho$ at most $(1+C\sigma_t|\theta|)^2$, by TC (6). Hence the exceptional window complement is negligible on the full circle by (5). On the window use the decay of $g(m-k+1+h,v)$. Its sides are at least constant multiples of $M,n$ respectively, and their sum is $r-1\sim a$. After taking the minimum with $1/t$ the smaller side is comparable to $L$ and the larger to $M$. Indeed $v=k+e\le n+O(1)$. Thus (14)–(15) of Growing-tails with the improved mode prefactor in Hooks bound the normalized Gaussian by $\exp(-c_4 LM^2\theta^2)$ on the small arc and $C(L+1)\exp(-c_5 L)$ beyond. These suffice by (5). Notice that the angular bound uses the original rectangle product, avoiding division by a Gaussian near its zeros.

## 4. Far from equal top rows

Set $S_*=a\sqrt n$. First suppose $s/S_*\to\infty$. For $k=1$, TC (2) gives $D-C=-n^2+O(a)$ by summing the rectangle areas. Hence this inverted term has no coefficient at any nonnegative weight for large $a$ since $n\gtrsim a^{2/3}$.

For each remaining group with $K=(E-s)/2\to\infty$, (4) gives $\mu_0-K=(s+\deg V-E)/2\gg S_*$. Choose $t$ by $\mu_t=K$. As in TC Section 2.2, $\mu_t\le C/t^2$ implies $t=o(1)$ and the variance bounds give $t\sigma_t\gtrsim1$. Equation (7) and the tail estimate give
\[
 [q^K](1-q)P_{jh}(q)
       = \frac{\rho^{-K}P_{jh}(\rho)(1-\rho)}{\sqrt{2\pi}\,\sigma_t}
                               (1+o(1))>0 .
\]
The odd term in the normalized factor $(1-q)/(1-\rho)$ integrates to zero, as in Hooks (8).

A group with $K<0$ contributes zero. For bounded $K\ge0$ use (1). A contributing index has $n-k=O(1)$, so $k\to\infty$. In TC (3) the prefactor, after multiplying by $1-q$, agrees through degree $K$ with $(1-q)(1-q^{m-n+1})$, since $r-p,k,k-1$ tend to infinity. The second rectangle has $v\to\infty$ and first side $m-k+1+h\ge m-n+1$. Its reciprocal product supplies a part of size $m-n+1$ when this size is at most $K$. The final rectangle has $k-2-h\to\infty$ and first side $m-k+2+h\ge2$, so supplies a part of size one. This cancels both factors even if their sizes agree, with nonnegative coefficients still present. The other rectangles are positive. This treats all groups by taking subsequences for the bounded or diverging indices.


## 5. The center and the discarded index

Now $s/S_*$ is bounded. Use TC (9) for the full inverted expression on the line $t=1/S_*$, $\xi=t-i\theta$, $z=e^{\xi/2}$. This choice has $t\sigma_t\asymp1$. For bounded $S_*\theta$ we have
\[
 \frac{z^E P_{jh}(e^{-\xi})}{P_{jh}(1)}
        =\exp(\sigma_0^2\xi^2/2)(1+o(1)).                         \tag{8}
\]
Indeed the argument for (7) applies. To compare the window centers at zero and $t$, the odds of each trial change by a relative $O(at)$ because all lengths are $O(a)$. The same is true of the success probabilities. Their sum at zero is $O(n)$, so $|\kappa_t-\kappa_0|=O(\sqrt n)$. This change has relative effect $o(1)$ on the products of Section 2, and every geometric sum has ratio $1+O(a|\xi|)$ to its value at one. Thus the factor outside $V$ in (3) has ratio $1+o(1)$. For $V$ expand around zero as in TC (10), using $\ell=n$ there for the rectangle scales. The error is $O(na^3|\xi|^3)=o(1)$, and the linear term after centering by $E$ is $O(a|\xi|)=o(1)$ by (4). This proves (8).

The absolute integral bounds from Section 3 and (8) at $\theta=0$ give the same domination as TC Section 2.3. In the averaged integral (9) of TC, writing $u_0=(s+1)/2$, this group's contribution is therefore
\[
       \frac{P_{jh}(1)u_0}{\sqrt{2\pi}\sigma_0^3}
               \left(e^{-u_0^2/(2\sigma_0^2)}+o(1)\right).
\]
In particular it is at least a positive constant times $P_{jh}(1)u_0/S_*^3$ eventually.

It remains to control $k=1$ on this line since both reflected weights occur in the averaged integral. The sum of the values $R(1)$ of those terms is at most $a^{O(1)}\binom mn$, by TC (2), since $x,y,h$ are bounded. On the other hand the group $j=h=0$ in (3) gives
\[
             P_{00}(1)\ \ge\ a^{-O(1)}\binom mn\binom{n+b}{n}.
\]
In fact $F(1)$ costs at most a polynomial, the mean of $W_k$ is bounded below by Section 2, and the second Gaussian has dimension $\binom{b-1}{n+y-1}$, differing from $\binom mn$ by at most polynomial factors since both indices differ by bounded amounts. The last binomial in the bound is at least $2^n$. At the chosen radius the inverted terms with $k=1$ have $D-C<0$, hence $|z^{D-C}|\le1$. All their ordinary Gaussian factors are bounded by their values at one and the fixed number of geometric factors and inverses cost at most a polynomial in $a$, since $1/(1-\rho)=O(S_*)$. The hyperbolic factors are bounded for $s/S_*$ bounded. Thus their total integral is negligible even on the smallest scale $P_{00}(1)/S_*^3$. This proves the theorem.

The proof keeps $d,x$ fixed so that the number of factors in $W_k$ is bounded independently of the parameters tending to infinity. Concentration alone would not justify treating such a product as locally constant if the number of its factors were comparable to $a$.

