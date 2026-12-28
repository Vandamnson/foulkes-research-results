# Central concavity for Gaussian polynomials of arbitrary aspect ratio

Research draft, 28 December 2026. The proof includes finite exact calculations. Independent review is pending.

Let $5\le n\le p$, $N=n+p$. Put
$$
 g(q)=\prod_{i=1}^n\frac{1-q^{p+i}}{1-q^i}=\sum_l a_l q^l,\qquad
 c_j=a_{(np-j)/2}-a_{(np-j)/2-1}
$$
for nonnegative $j\equiv np\pmod 2$. Thus $c_j$ is the multiplicity of $\operatorname{Sym}^j\mathbb C^2$ in $\operatorname{Sym}^n(\operatorname{Sym}^p\mathbb C^2)$ for the binary special linear group. Indeed the weight character is $z^{np}g(z^{-2})$, by enumerating monomials in the weight basis, and consecutive weight subtraction gives $c_j$.

**Theorem.** Throughout the interval
$$
                             2j+4\le N,                                    \tag{1}
$$
we have $c_{j+2}>c_j$ if $n\ge9$ or $p\ge25$. For $n\ge5$ in general, there are exactly 45 triples with a decrease and 16 with equality. The [complete list](centers.txt) groups the exceptions by $n,p$ and gives all corresponding $j$. All remaining comparisons in (1) are strict increases.

Equivalently, with $K=(np-j)/2$, the sign in question is that of
$$
                         2a_{K-1}-a_{K-2}-a_K .
$$
The distinction between a first and a second difference matters in applying the theorem.

## 1. A division consequence

Write $[k]=(z^k-z^{-k})/(z-z^{-1})$ and $G(n,p)=z^{np}g(z^{-2})$. For $k>0$ the string $[k]$ is the character of the binary irreducible of highest weight $k-1$. Call a character genuine if its irreducible multiplicities are nonnegative integers.

**Corollary.** Let $np$ be even, $R\ge2$ even, $S\ge1$ odd. If
$$
            2(R-S-1)\le n+p
$$
and there is no listed decrease at $n,p$ for $0\le j\le R-S-3$, then
$$
                             \frac{[R][S]}{[2]}G(n,p)
$$
is genuine.

Indeed, for even $j$ from zero through $R-S-3$, pair the remaining copies of $[j+1]$ with copies of $[j+3]$, in increasing order. There are enough partners by the theorem. Each pair sums to $[2][j+2]$. For each remaining $j$ we have $S+j\ge R-1$. In the Clebsch–Gordan decomposition of $[S][j+1]$ there are an odd number of consecutive odd lengths. Pair off all except the longest. Its contribution is genuine by the identity
$$
                \frac{[R][S+j]}{[2]}=\sum_{i=0}^{R/2-1}[S+j+R-2-4i]
$$
obtained by expanding $[R]/[2]$. The last length is at least zero. This proves the corollary.

## 2. An integral with a positive first interval

Suppose $n\ge9$. Write
$$
 f(u)=e^{-\mathrm i np u/N}\frac{g(e^{2\mathrm i u/N})}{g(1)}
     =\prod_{i=1}^n
     \frac{\operatorname{sinc}((p+i)u/N)}{\operatorname{sinc}(iu/N)},
 \qquad \operatorname{sinc}(v)=\frac{\sin v}{v}.
$$
At removable singularities use continuity. By Fourier inversion the sign of $c_{j+2}-c_j$ is the sign of
$$
         \int_0^{\pi N/2} N^2\sin^2(u/N)\cos((j+2)u/N) f(u)\,du.               \tag{2}
$$
Indeed in the variable $\theta=2u/N$ the three terms of the second difference give the multiplier $4\sin^2(\theta/2)e^{\mathrm i(j+2)\theta/2}$, with the phase of $g$ included. Symmetry retains the cosine.

On $0\le u\le\pi$ every factor is nonnegative by (1). On $0\le u\le2/\sqrt n$ the numerator sinc factors give $f(u)\ge1-nu^2/6\ge1/3$. The denominator sinc factors are positive and at most one. Both $\operatorname{sinc}(u/N)$ and the cosine in (2) are at least $5/6$. Hence this first interval contributes at least
$$
                \frac13\left(\frac56\right)^3\frac{8}{3n^{3/2}}
                         >\frac1{2n^{3/2}} .
$$
It therefore suffices to prove
$$
                 I:=\int_\pi^{\pi N/2} u^2 |f(u)|\,du < \frac1{2n^{3/2}}.      \tag{3}
$$

Let
$$
               \Delta=\left|\frac1N\sum_{s=0}^{N-1} e^{2\mathrm i s u/N}\right|
                     =\frac{|\sin u|}{N\sin(u/N)} .
$$
Throughout (3), $\Delta\le\min(1/4,\pi/(2u))$. The second bound follows from the chord for sine and gives the first for $u\ge2\pi$. For $\pi\le u\le2\pi$, use $|\sin u|\le\min(u-\pi,1)$, so $|\sin u|/u\le1/(\pi+1)$. Also $\operatorname{sinc}(u/N)\ge1-(2\pi/18)^2/6>4/(\pi+1)$.

## 3. Two bounds for the rest of the integral

Up to phase $f$ is the mean of $\prod_{s\in A} e^{2\mathrm i s u/N}$ over uniform $n$-subsets $A$ of $0,\ldots,N-1$. To see this, subtract the staircase $0,\ldots,n-1$ from the elements in increasing order. This gives precisely the weakly increasing sequences of $n$ entries from $0,\ldots,p$ counted by $g$.

### A bound from independent choices

Set $\alpha=n/N$. The coefficient of $w^n$ in
$$
       \prod_{s=0}^{N-1}(1-\alpha+\alpha w e^{2\mathrm i s u/N})
$$
has modulus $|f|$ times the probability of $n$ successes under $\operatorname{Bin}(N,\alpha)$. This probability is maximal by the ratios of consecutive probabilities and is at least $1/(6\sqrt n)$. Indeed the variance is at most $n$, so probability at least $3/4$ occurs on at most $4\sqrt n+1$ integers about the mean.

On the unit circle in $w$, the arithmetic mean of the squared factor moduli is at most $1-2\alpha(1-\alpha)(1-\Delta)$. By the arithmetic-geometric mean inequality and coefficient extraction,
$$
 |f|\le 6\sqrt n\left(1-\tfrac32\alpha(1-\alpha)\right)^{N/2}
       \le 6\sqrt n\,e^{-57n/128} \le 6\sqrt n\,(13/20)^n.
$$
For the middle inequality use $-\log(1-v)\ge v+v^2/2$. The resulting exponent divided by $n$ is bounded below in magnitude by
$\tfrac34(1-\alpha)(1+\tfrac34\alpha(1-\alpha))$, decreasing to $57/128$ for $0<\alpha\le1/2$. The quadratic truncation of $e^{57/128}$ already exceeds $20/13$. Integrating the squared sine in (2) gives the sufficient test
$$
                    12 N^3 n^2(13/20)^n<1 .                                 \tag{4}
$$
Here $\int_0^{\pi N/2}N^2\sin^2(u/N)\,du=\pi N^3/4<N^3$. Test (4) controls the absolute error in (2) directly, without needing (3).

### A bound from cycle lengths

Define $A_0=1$, $A_1=0$ and
$$
  A_k=\frac{k-1}{N}(A_{k-1}+A_{k-2}),\qquad
  F_N=\frac{N^n}{N(N-1)\cdots(N-n+1)} .
$$
Then
$$
                    |f|\le F_N\sum_{h=0}^n\binom nh A_{n-h}\Delta^h.            \tag{5}
$$
In fact sum over ordered samples of $n$ indices. The indicator that they are distinct is the sum of the signs of permutations preserving the indices. For a repeated index the stabilizer contains a transposition and its sign sum vanishes. A permutation with $h$ fixed points gives $h$ factors of magnitude $N\Delta$ and one factor of magnitude at most $N$ per longer cycle. After dividing by $N^n$, a derangement of $k=n-h$ letters contributes at most $N^{\#\mathrm{cycles}-k}$ besides $\Delta^h$. Their weight sum is $A_k$. Removing the last letter from a longer cycle, or deleting a two-cycle containing it, gives the recurrence.

In the variable $v=u/\pi$, bound $\int_1^{N/2} v^2\Delta^h\,dv$ by
$$
 J_h(N)=
 \begin{cases}
 N^{3-h}/(8(3-h)),&h=0,1,2,\\
 N/32,&h=3,\\
 4^{-h}(7/3+8/(h-3)),&h\ge4 .
 \end{cases}
$$
Use $\Delta\le1/(2v)$ for the first row, then $J_2/4$ for the second. For the third, split at two and use $1/4$ before the split and $1/(2v)$ afterwards. Since $\pi^3<32$,
$$
                 I\le B(n,N):=32 F_N\sum_{h=0}^n \binom nh A_{n-h}J_h(N).    \tag{6}
$$
For fixed $n\ge9$ this bound decreases in $N$. Indeed $F_N$ decreases and every power of $1/N$ in $A_k$ has exponent at least $\lceil k/2\rceil$. This absorbs all the positive powers in $J_h(N)$.

## 4. Uniform and intermediate widths

If $n\ge96$ and $N\le64n$, (4) holds. If $N\ge64n$, use (6) at $N=64n$. Here $A_k\le4^{-k}$ for $k\le n$ by the recurrence, $F_N\le(64/63)^n$ and $J_h\le(64n)^3 4^{-h}$. Thus
$$
                    B(n,64n)\le32(64n)^3(32/63)^n<1/(2n^{3/2}).
$$
Both numerical tests follow at $n=96$ by integer arithmetic, then by the ratios of successive terms after multiplying through by $2n^{3/2}$ in the last test. The larger ratio is at most $(13/20)(97/96)^5<1$.

For $9\le n<96$, [remote.py](remote.py) finds an integer $N_0\ge2n$ satisfying $4n^3 B(n,N_0)^2<1$, by exact rational arithmetic. It starts at $2n$ and increases $N$ by $\max(2,\lfloor N/8\rfloor)$ until the test passes. This proves (3) for $N\ge N_0$. If (4) passes at $N_0$, it covers the entire interval $2n\le N<N_0$ too. Otherwise this interval goes to the finite check below. The [output](remote.txt) gives the first covered $N$ and the last $p$ needing a check for each $n$. The largest such $p$ is 644 in this width range.

## 5. Widths five through eight

For $5\le n\le8$ set
$$
               H(q)=\frac{(1-q)^2}{\prod_{r=1}^n(1-q^r)},\qquad
               H_m=[q^m]H(q)
$$
with zero for negative indices. Then
$$
       c_{j+2}-c_j=-\sum_{A\subseteq\{1,\ldots,n\}}
           (-1)^{|A|} H_{K-|A|p-\sum_{i\in A} i}.                             \tag{7}
$$
We can discard all $|A|\ge n/2$ since those indices are negative. The rational function is proper, its pole at one has order $n-2$, and every other pole has order at most $\lfloor n/2\rfloor$. Their orders as roots of unity divide $L=\operatorname{lcm}(1,\ldots,n)$. By partial fractions, for $m\ge0$,
$$
                      H_m=P(m)+Q_{m\bmod L}(m),
$$
where $P$ is the contribution at one, of degree $n-3$, and $Q_i$ have degree at most $r=\lfloor n/2\rfloor-1$.

The following construction gives a rational certificate for all large $p$ in these four widths. It is implemented in [narrow.py](narrow.py).

1. Expand the reciprocal of $\prod_{h=1}^n \frac{1-(1-t)^h}{t}$ through degree $n-3$ at $t=0$. A term $v_i t^i$ in the reciprocal contributes $v_i\binom{m+n-3-i}{n-3-i}$ to $P(m)$. This uses $t=1-q$.
2. For each residue $0\le l<L$, interpolate $Q_l$ using the $r+1$ arguments $l+uL$, $0\le u\le r$. These values are obtained from the power series of $H$ by subtracting $P$. Set $E(t)=\sum_{i=0}^r \max_l |[m^i]Q_l(m)|\,t^i$. In particular $|Q_l(m)|\le E(m)$ for $m\ge0$.
3. Set $x=j$, $y=p+n-4-2j$. These are nonnegative by (1), and $p=2x+y+4-n$. For $A$ retained in (7) put $m_A=(np-x)/2-|A|p-\sum_{i\in A}i$. Both slopes of $m_A$ are nonnegative. Wherever all these indices are nonnegative the difference (7) is bounded below by the polynomial
$$
                B_n(x,y)=-\sum_A\left((-1)^{|A|}P(m_A)+E(m_A)\right)
$$
of total degree at most $n-3$. Only the original lattice points require integral $m_A$. The lower polynomial can be evaluated at any rational arguments.
4. At $(x,y)=(T,0)$ and $(0,T)$ check $p\ge n$, $\min_A m_A\ge0$, $B_n(x,y)>0$ and every mixed forward difference $\Delta_x^i\Delta_y^l B_n(x,y)\ge0$ for $i+l\le n-3$. By the two-variable Newton expansion, the polynomial stays positive on both translated nonnegative integer quadrants. Indeed these differences are its coefficients in the basis $\binom{u}{i}\binom{v}{l}$ for increments $u,v$.

The [certificates](narrow.txt) give $T=128,256,64,64$ at $n=5,6,7,8$ respectively. Outside those quadrants $0\le x,y\le T-1$ so $p\le3T+1-n$.

## 6. Finite check

For all the remaining $n,p$, [centers.py](centers.py) computes the whole coefficient sequence by
$$
                g_{n,p}=g_{n-1,p}+q^n g_{n,p-1},\qquad g_{0,p}=g_{n,0}=1.
$$
It checks symmetry, total size and the product relation
$(1-q^n)g_{n,p}=(1-q^{n+p})g_{n-1,p}$ for each tested rectangle. Then it compares the three consecutive coefficients for every permitted $j$ in (1), including both endpoints whenever their parity permits. The [output](centers.txt) records 220,751 comparisons in 4,735 rectangles. A [second calculation](product.py) expands the defining products through degree $K$ and checks all signs again by direct coefficient extraction. Together with the two infinite-range arguments this proves the theorem. $\square$
