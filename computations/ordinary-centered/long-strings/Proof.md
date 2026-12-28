# Long binary strings and two-column tails at every gap

Research draft of 28 December 2026. Work over the complex numbers. The proof uses finite exact calculations. Independent review is pending.

**Theorem 1.** Let $1\le a\le b$ and $\lambda=(A,B,\nu)\vdash ab$. If
$$
                       \lambda_3\le2,\qquad |\nu|\ge a-2,
$$
then
$$
                        [s_\lambda]h_b[h_a]\ \ge\ [s_\lambda]h_a[h_b].
$$
There is no bound on the gap, on the difference of the first two rows or on the number of ones or twos. In particular the comparison holds for $\nu=(2^l)$ as soon as $2l\ge a-2$. The unrestricted conjecture remains open here.

For the binary special linear group let $U_i=\operatorname{Sym}^i\mathbb C^2$, $[i]=U_{i-1}$ for $i>0$, and $G(n,p)=\operatorname{Sym}^p U_n$. We use the same letters for characters and set
$$
 [i]=\frac{z^i-z^{-i}}{z-z^{-1}},\quad [i]!=\prod_{k=1}^i[k],
 \qquad G(n,p)=\frac{[n+p]!}{[n]![p]!}.
$$
The bracket formula applies also to zero and negative integers. Multiplication of characters means tensor product. A genuine character has nonnegative irreducible multiplicities. In $P\succeq Q$ we mean that $P-Q$ is genuine.

The main estimate treats the successive exterior powers of an odd-dimensional binary representation. Set
$$
   L=2h-1,\quad B_j=\bigwedge^j U_{L-1}=G(j,L-j),\quad
                       Z_j=B_j-B_{j-1}\quad(1\le j<h).
$$
The equality follows by subtracting a staircase from each set of distinct indices in the exterior power. A negative exterior index gives zero.

**Theorem 2.** For every odd $L\ge259$, $1\le j<h$, $n\ge5$ and $p\ge L+1$,
$$
                               G(n,p) Z_j\succeq0 .                            \tag{1}
$$
The conclusion holds for the individual differences, including $Z_1=U_{L-1}-1$. This last character has negative trivial multiplicity. Even $[2]Z_1$ need not be genuine.

An earlier [two-column splitting](../two-column-splitting/Proof.md) controls the differences needed for Theorem 1 when $L\le257$ or the number of rows of the tail is at least quadratic in the largest $L$. Here the key ingredients are a comparison for long input and output strings, an extension of [central concavity](../binary-concavity/Proof.md), and a separate estimate for short outputs. The proof will also work when the two parameters of the Gaussian are very different.

## 1. The comparison for long strings

Write $w_P(u)$ for the coefficient of $z^u$ in $P$ and $c_v(P)$ for the multiplicity of $U_v$. Weight subtraction gives
$$
              c_v([E]P)=w_P(v+1-E)-w_P(v+1+E),\qquad E\ge1.                 \tag{2}
$$
Elementary cancellation using $[2h-j]-[j]=(z^h+z^{-h})[h-j]$ gives
$$
                       [h] Z_j=[h-j]G(j,2h-j).                               \tag{3}
$$
Consequently $w_{Z_j}(u)\ge w_{Z_j}(u+2h)$ for $u\ge0$, by taking $v=u+h-1$ in (2). In particular all weights have nonnegative coefficients.

**Lemma 3.** Let $L\ge259$. Then
$$
                       c_v([E] Z_j)\ge0\qquad(E\ge h,\ v+1\ge h).             \tag{4}
$$

**Proof.** By reflection and (2) we can take $E=\min(E_{\rm old},v_{\rm old}+1)$ and the new $v+1$ equal to the maximum. Set $u=v+1-E\ge0$. We can assume $u$ even. Let $A_i=\bigwedge^i U_{L-2}$, of either parity as determined by $i$. Then $A_j\succeq A_{j-2}$ by the symplectic exterior power decomposition since $U_{L-2}$ has its invariant alternating form and $j\le(L-1)/2$. Equivalently, wedging with its inverse is injective on exterior degree $j-2$ by the strings of the exterior multiplication and contraction action.

First suppose $u\ge L-j$. Removing the top weight from $U_{L-1}$ gives $B_j=z^{-j}A_j+z^{L-j}A_{j-1}$. Remove the bottom instead for $B_{j-1}$. Multiply these expressions by $z^E$, subtract their reflections under $z\mapsto z^{-1}$, and divide by $z-z^{-1}$. This gives
$$
 [E]Z_j=[E-j]A_j-[E-L+j-1]A_{j-2}
             +\big([E+L-j]-[E+j-1]\big) A_{j-1}.                             \tag{5}
$$
Each first length in a pair exceeds the second by $L-2j+1$, positive and even. The first lengths are positive and at most $v+1$. At $U_v$ the contribution from any $[k]U_s$, $1\le k\le v+1$, equals one exactly when $v+1-k\le s\le v+k-1$ with $s\equiv v+1-k\bmod2$. These intervals are nested for lengths increasing by two. A nonpositive subtracted length gives only a nonnegative contribution. This proves the claim in this range.

Now take $0\le u<L-j$. We need $w_{Z_j}(u)\ge w_{Z_j}(u+2E)$. For $j\ge8$ we use the following central estimate, proved in Section 4 with $W=L+1$,
$$
                c_v(Z_j)\ge0\qquad(0\le v\le 2W-2).                          \tag{6}
$$
Write $E=qh+r$ with $0\le r<h$. First compare the weights at $u$ and $u+2r$ by (6), then advance by $2h$ repeatedly using (3).

For $j=1$ the second weight lies beyond the support. For $2\le j\le7$ the following two inequalities are proved in Section 5. In them $w_j=w_{B_j}$.
$$
 \begin{aligned}
     w_j(2\lceil h/2\rceil)-w_j(2h)&\ge w_{j-1}(0),\\
     w_j(2h)-w_j(2h+2\lfloor h/2\rfloor)&\ge w_{j-1}(0).
 \end{aligned}                                                               \tag{7}
$$
As $B_j$ is genuine its even weight coefficients decrease weakly away from zero. The first inequality applies for $u\le h$, the second for $h\le u<2h$. They give $w_j(u)-w_j(u+2E)\ge w_{j-1}(0)$, which suffices. $\square$

## 2. Grouping the short constituents

For $n,p$ in Theorem 2 put $P=G(n,p)$. We use two more estimates, proved in Sections 4 and 5,
$$
\begin{aligned}
  c_{v+2}(P)&\ge c_v(P) && (v\ge0,\ v+2\le L-1),                              \tag{8}\\
  c_v(P Z_j)&\ge0       && (0\le v<h-1).                                      \tag{9}
\end{aligned}
$$

**Proof of Theorem 2.** Put $c_{-1}=c_{-2}=0$ and use $c_v=c_v(P)$. For each $0\le r<h-1$ take $c_r-c_{r-2}$ copies of
$$
                     [h]U_{h-1-r}=U_r+U_{r+2}+\cdots+U_{2h-2-r}.
$$
These coefficients are nonnegative by (8). The displayed strings use exactly $c_r$ copies at each $r<h-1$, by summation. At $h-1\le v\le2h-2=L-1$ they use at most $c_{2h-2-v}\le c_v$. Hence the remainder in $P$ is genuine with every constituent of length at least $h$. The strings give genuine products with $Z_j$ by (3), while the remainder contributes nonnegatively at $v\ge h-1$ by Lemma 3. For smaller outputs apply (9) to the whole product. $\square$

## 3. Fourier bounds away from the origin

This section provides explicit error estimates. We use $\theta$ with $z=e^{\mathrm i\theta}$, $0\le\theta\le\pi/2$. Define
$$
 F_{n,N}=\frac{G(n,N-n)}{\binom Nn},\qquad
 Q_j=\frac{Z_j}{\dim Z_j},\qquad
 W=L+1=2h.
$$
Here dimension means evaluation at one. We take $n\le N/2$ by Gaussian symmetry. Let
$$
 \mathcal T(f,N)=N^3\int_{\pi/N}^{\pi/2}\sin^2\theta\,|f(\theta)|\,d\theta.
$$

**Lemma 4.** For $N\ge258$, $5\le n\le N/2$,
$$
 n^{3/2}\mathcal T(F_{n,N},N)<
 \begin{cases}
   3&5\le n\le8,\\
   1/30&9\le n<96,\\
   1/(30n)&n\ge96.
 \end{cases}                                                                 \tag{10}
$$
For $L\ge259$ we have
$$
 \begin{aligned}
      (1+j/5)^{3/2}|Q_j(\theta)|&\le1              &&(\theta\ge\pi/W),\\
       j^{3/2}\mathcal T(Q_j,W)&<3/20             &&(8\le j<h).
 \end{aligned}                                                               \tag{11}
$$

**Proof.** The numerical inequalities in this proof are checked by rational arithmetic in [tails.py](tails.py). We give details of the bounds whose endpoints it verifies.

### Permutation expansion

Let $\Delta(t)=|\sin(Nt)|/(N|\sin t|)$, extended at removable singularities. Allow $\theta\ge\pi/(N+1)$ in the pointwise bounds below. Then $\Delta(\theta)\le1/4$. Indeed above $2\pi/N$ use the chord bound for sine. For $\pi/N\le\theta\le2\pi/N$ use $|\sin(N\theta)|\le\min(1,N\theta-\pi)$ and $\operatorname{sinc}(\theta)\ge1-\theta^2/6$ where $\operatorname{sinc}(t)=\sin(t)/t$. On the extra interval before $\pi/N$ the numerator is at most $\pi/(N+1)$ and the denominator at least $2N/(N+1)$.

Up to phase $F_{n,N}$ averages the products of $e^{2\mathrm i r\theta}$ over $n$-subsets of $0,\ldots,N-1$. For ordered samples the indicator of distinctness is the sum of signs of permutations preserving the sample, by cancellation in each nontrivial stabilizer. Each cycle of length $i$ contributes a geometric sum of modulus $N\Delta(i\theta)$. Thus
$$
 |F_{n,N}|\le R_{n,N}\sum_{\sigma\in S_n}
       N^{m-k}\Delta(\theta)^f\prod_{i\ge2}\Delta(i\theta)^{m_i},
 \quad R_{n,N}=\frac{N^n}{N(N-1)\cdots(N-n+1)},                                \tag{12}
$$
where $f$ denotes the fixed points, $k=n-f$, and $m=\sum_{i\ge2}m_i$ counts the longer cycles, with $m_i$ of length $i$. Their number at given $k,m$ is obtained from the derangement counts
$$
 D_{k,m}=(k-1)(D_{k-1,m}+D_{k-2,m-1}),\quad
 D_{0,0}=1,\quad D_{1,m}=0
$$
with impossible indices zero. Remove the last letter or the two-cycle containing it. Choose the $k$ letters in $\binom nk$ ways. Substituting $1/4$ for $\Delta(\theta)$ and one for the other factors gives the bound called $\mathrm{point}(n,N)$, decreasing with $N$.

### Integral estimates for the individual terms

For $f\ge3$ discard the longer $\Delta$ factors. After including $N^3\sin^2\theta$ the integral is at most
$$
     a_f H_f,\qquad a_f=\binom{2r}r/4^r,\quad r=\lfloor f/2\rfloor,\quad
     H_f=N^{3-f}\int_{\pi/N}^{\pi/2}\csc^{f-2}\theta\,d\theta .
$$
Indeed replace $|\sin(N\theta)|^f$ by $|\sin(N\theta)|^{2r}$. Extend the interval symmetrically through $\pi-\pi/N$, then divide by two. On each complete period the weight $\csc^{f-2}$ is convex. Averaging it with its reflection in the midpoint makes it increasing with distance from the midpoint. The sine power is decreasing in that distance, so the mean of their product is at most the product of their means by the reversed integral Chebyshev inequality. The mean of the sine power is $a_f$.

Use $H_2\le\pi N/2$, $H_3=\log\cot(\pi/(2N))\le\log N$ and integration by parts to get
$$
 H_f\le \frac{(50/157)^{f-3}+(f-4)H_{f-2}/N^2}{f-3}\qquad(f\ge4).
$$
Here $N\sin(\pi/N)>3.14$. For $f\le2$ we have $m\ge1$. Bound $\sin^2\theta\,\Delta(\theta)^f$ by $N^{-f}$. For every positive integer $i$,
$$
 \int_0^{\pi/2}\Delta(i\theta)^2\,d\theta=\frac{\pi}{2N},\qquad
 \int_0^{\pi/2}\Delta(i\theta)\,d\theta\le\frac{\pi}{2N}(1+\log N).
$$
Periodicity and symmetry reduce to $i=1$, then use orthogonality for the first and $\min(1,\pi/(2N\theta))$ for the second. Two longer factors give the first bound by Cauchy–Schwarz, and one gives the second. In the single case $f=0,k=5,m=2$ use
$\sin\theta\le|\sin(2\theta)|+|\sin(3\theta)|$ to bound the integral including the scaling by $\pi N(1+\log N)$.

After multiplication by $N^{m-k}$ these bounds decrease for $N\ge258$. For clarity, $m\le k/2$, so every positive power in the $f\le2$ bounds is absorbed. Every $\log N$ or $1+\log N$ occurs with at least one net inverse power, using $n\ge5$. The same holds within the recursion for $H_f$. Evaluate the resulting bounds at $258$, using $\pi<22/7$ and $\log258<6.3$. This proves (10) through 95 by the first check in the script.

### Large indices

We recall also the independent-choice estimate from [central concavity, Section 3](../binary-concavity/Proof.md#3-two-bounds-for-the-rest-of-the-integral),
$$
                         |F_{n,N}|\le6\sqrt n\,(13/20)^n.                      \tag{13}
$$
It uses only $\Delta(\theta)\le1/4$. Indeed with $\alpha=n/N$, take the coefficient of $w^n$ in $\prod_{r=0}^{N-1}(1-\alpha+\alpha w e^{2\mathrm i r\theta})$. Divide by the modal binomial probability, at least $1/(6\sqrt n)$ by the variance bound. On $|w|=1$ apply the arithmetic-geometric mean inequality to squared moduli. This gives $(1-\tfrac32\alpha(1-\alpha))^{N/2}\le e^{-57n/128}\le(13/20)^n$ before division.

For $n\ge96$, if $N\le16n$, (13) gives $\mathcal T\le6(16n)^3\sqrt n(13/20)^n$, using $\int_0^{\pi/2}\sin^2\theta\,d\theta<1$. Otherwise we can bound (12) by $(28/45)^n$ at $N=16n$. Indeed $R_{n,N}\le(16/15)^n$ and $\sum_m D_{k,m}N^{m-k}\le3^{-k}$ by the recurrence for $k\le n$. Thus the base is $(16/15)(1/4+1/3)=28/45$. For the integral at any larger $N$, if $f\ge4$ use $4^{4-f}H_4$ for the fixed point contribution. For $f\le3$ use the bounds above. After including $N^{m-k}$ all may be evaluated at $16n$, and the integral factors there are each at most $32(16n)^3 4^{-f}$. This gives $\mathcal T\le32(16n)^3(28/45)^n$. Both tests pass at 96 and continue by successive ratios.

### Normalized adjacent differences

At $\theta\ge\pi/W$ use
$$
             Q_j=\frac{(W-j)F_{j,L}-jF_{j-1,L}}{W-2j}.
$$
For $j<32$ the pointwise bound from (12) at $N=258$, with the prefactors bounded using $W=260$, proves the first line of (11). For $j\ge32$ use (13) and $W/(W-2j)\le j+1$. The test at 32 continues by ratios.

For the integral from $\pi/L$ to $\pi/2$ use (10), retaining the actual rational bounds through 96 from the permutation expansion when $8\le j\le96$. The scaling costs at most $(260/259)^3$. On $[\pi/W,\pi/L]$ the integral of $W^3\sin^2\theta$ is at most $32/259$, so use the pointwise bounds for the same two terms. The script checks the combined estimate. For $j\ge97$ the bound after multiplication by $j^{3/2}$ is at most
$$
  (260/259)^3\frac{j+1}{30(j-1)}
              \left(\frac{j}{j-1}\right)^2
       +\frac{32}{259}\,6j^2(j+1)(13/20)^{j-1}<3/20
$$
by (10), (13) and the initial value. This proves Lemma 4. $\square$

## 4. The principal arcs

At frequency $v$ of the supporting parity, Fourier inversion on $[0,\pi/2]$ gives the sign of $c_v$ for any of the normalized characters $f$ above from the sign of
$$
       \int_0^{\pi/2} \sin^2\theta
       \frac{\operatorname{sinc}((v+1)\theta)}{\operatorname{sinc}\theta}
       f(\theta)\,d\theta .                                                    \tag{14}
$$
Indeed subtract weights at $v$ and $v+2$ and divide out the positive factor proportional to $v+1$. The quotient in (14) has absolute value at most one by the geometric sum. For $c_{v+2}-c_v$ the kernel is $\sin^2\theta\cos((v+2)\theta)$ up to a positive scalar. At unsupported parities the multiplicities vanish.

On the interval $0\le\theta\le\pi/N$ we have
$$
  F_{n,N}=\prod_{i=1}^n
    \frac{\operatorname{sinc}((N-n+i)\theta)}{\operatorname{sinc}(i\theta)},
   \qquad
  0\le F_{n,N}\le \exp(-n(N-n)(N+1)\theta^2/6).
$$
In fact $1/t-\cot t\ge t/3$ for $0<t<\pi$, since $\sin t-t\cos t=\int_0^t x\sin x\,dx$ and $\sin x\ge x\sin(t)/t$. Integrate this inequality for the logarithm. On $0\le\theta\le\pi/W$, (3) gives
$$
   Q_j=F_{j,W}
       \frac{\operatorname{sinc}((h-j)\theta)}{\operatorname{sinc}(h\theta)},
   \qquad
   F_{j,W}\le Q_j\le\exp(-j(W-j)(W-1)\theta^2/6).
$$
For the upper estimate use $1/t-\cot t\le2t/3$ through $\pi/2$, by the same integral with $\sin x\le x$ and the chord bound for $\sin t$. The extra logarithm is at most $j(W-j)\theta^2/3$.

### The two single-factor estimates

For (8) assume first $9\le n\le p$ and put $N=n+p$. The cosine has parameter $(v+2)/N\le1$. For (6) use $j\ge8$, $N=W$ and the kernel of (14), of parameter $(v+1)/N\le2$. Write $r=n$ or $j$ respectively and $t=N\theta$. Multiply the integral by $N^3$.

For $0\le t\le2/\sqrt r$ the product of the numerator sinc factors gives at least $1-rt^2/6\ge1/3$, the denominators are at most one, and the extra ratio in $Q_j$ is at least one. After removing $\sin^2\theta$, both kernels give at least $2/3$ on this interval by the quadratic bounds for cosine and sinc. Also $\operatorname{sinc}^2\theta\ge99/100$. Its contribution exceeds $1/(2r^{3/2})$.

On the rest up to $t=\pi$ the integrand can only be negative past $b_0=157/100<\pi/2$. For the cosine use the upper bound $t-b_0$ on its negative part. For the second integral, after extracting $t^2$ the sine factors are $\operatorname{sinc}\theta\,\operatorname{sinc}((v+1)\theta)$. The negative part is at most $(t-b_0)/b_0$ by the first zero of the second sinc and the unit Lipschitz bound for sine.

In both cases the upper exponential bounds take the form $e^{-c r t^2/6}$ with $c=9/10$ through $r=24$ and $c=49/100$ above 24, since $N\ge258$ and $r\le N/2$. Write $a'=cr/6$ and $w=2a'b_0$. We have
$$
  \int_{b_0}^{\infty} t^2(t-b_0)e^{-a't^2}\,dt
  \le e^{-a'b_0^2}
    \left(\frac{b_0^2}{w^2}+\frac{4b_0}{w^3}+\frac{6}{w^4}\right)
$$
by dropping the quadratic term in the exponent about $b_0$. After multiplication by $r^{3/2}$ the bound decreases for fixed $c$. The [rational evaluations](arcs.py) bound it by $19/50$ from 8 and $6/25$ from 9, including the restart at 25. The respective remaining lower bounds, in units of $r^{-3/2}$, are thus
$$
                   1/2-6/25-1/30>0,\qquad
                   1/2-(19/50)/b_0-3/20>0
$$
using (10) for (8) and (11) for (6).

### The product at short outputs

For (9) assume $5\le n\le p$, set $N=n+p$ and use (14) for $F_{n,N}Q_j$. Write
$$
              \delta=W/N\le1,\qquad R=n+j\delta^2 .
$$
The principal interval $0\le\theta\le\pi/N$ is nonnegative since $v+1\le W/2$. At $t=N\theta\sqrt R\le4$ we have
$$
 F_{n,N}Q_j\ge(1-t^2/(6R))^n(1-\delta^2t^2/(6R))^j
                 \ge(1-t^2/(6R))^R\ge(1-t^2/30)^5.
$$
The middle inequality uses concavity of $\log$ and the last uses $R\ge5$. Also $\operatorname{sinc}((v+1)\theta)\ge1-t^2/120$. After multiplying by $N^3$, this part of the integral exceeds $4/R^{3/2}$ by
$$
       \frac{99}{100}\int_0^4 t^2(1-t^2/120)(1-t^2/30)^5\,dt>4 .
$$
This polynomial integral is also evaluated in [arcs.py](arcs.py).

For $\theta\ge\pi/N$ we claim $(R/n)^{3/2}|Q_j|\le1$. This follows from (11) above $\pi/W$. On the intervening interval the exponential bound gives $|Q_j|\le\exp(-j\delta^2\pi^2(1-1/W)/12)$, whereas $(R/n)^{3/2}\le\exp(3j\delta^2/10)$. The remaining part of the scaled integral has magnitude less than $3/R^{3/2}$ by (10). This proves (9). Exchanging $n,p$ when necessary leaves the larger parameter at least $L+1$.

## 5. Short ranges by polynomial certificates

All finite checks in this section are in [short.py](short.py). The two arguments both work for arbitrarily large $L$.

### Completing the proof of (8)

For $5\le n\le8$ we prove the strict increase at supported $v$ through $v\le p$ for $p\ge259$. Use the short-width method of [central concavity, Section 5](../binary-concavity/Proof.md#5-widths-five-through-eight). In detail, put
$$
 H(q)=\frac{(1-q)^2}{\prod_{i=1}^n(1-q^i)},\quad H_m=[q^m]H,\quad
              K=\frac{np-v}2 .
$$
Weights in $G(n,p)$ are the coefficients of the Gaussian polynomial in $q=z^{-2}$ shifted by $z^{np}$. The second difference is
$$
      c_{v+2}-c_v=-\sum_{S\subseteq\{1,\ldots,n\},\ i=|S|<n/2}
                           (-1)^i H_{K-ip-s},\qquad s=\sum_{t\in S}t .
$$
The omitted larger subsets have negative index and contribute zero. The full partial-fraction coefficient formula for $H_m$ has a polynomial $P(m)$ from the pole at one, of degree $n-3$, and a remainder polynomial on each residue modulo $\operatorname{lcm}(1,\ldots,n)$ of degree at most $\lfloor n/2\rfloor-1$. Use the [polynomial expansion and residue interpolation](../binary-concavity/narrow.py) to take coefficientwise absolute maxima on these latter polynomials, giving a polynomial $D$ with nonnegative coefficients.

The partial-fraction formula also yields zero for negative indices $-M<m<0$, $M=n(n+1)/2-2$. Indeed the expansion of each $(1-\alpha q)^{-k}$ at infinity has coefficient at $q^m$, $m<0$, equal to the negative of its polynomially continued coefficient $\alpha^m\binom{m+k-1}{k-1}$. The full function is $O(q^{-M})$. All retained indices are at least $-s>-M$ since $v\le p$. Consequently the following polynomial in $x=v,y=p-v$ is a lower bound,
$$
              -\sum_S\big((-1)^i P(K-ip-s)+D(K-ip+s)\big),
                        \qquad p=x+y.
$$
Indeed $K-ip+s\ge |K-ip-s|$. The script verifies positivity at $(256,0),(0,256)$ and nonnegativity of all mixed forward differences there up to total order $n-3$. These are the coefficients in the bivariate binomial basis for nonnegative integer increments. The remaining $259\le p\le510$ are checked by the product recurrence. This proves (8).

### The diagonal for short exterior powers

For (7) use $j=2,\ldots,7$. The weight $w_j(2x)$ is the coefficient in the $j$ by $p=2h-1-j$ Gaussian at index $jp/2-x$. The four arguments $x$ required are $\lceil h/2\rceil,h,h+\lfloor h/2\rfloor$ and zero, the last for $j-1$. In the subset expansion the indices for the denominator $\prod_{i=1}^j(1-q^i)^{-1}$ are
$$
                         (j/2-i)p-x-s.
$$
On either parity of $h$ each has constant sign, allowing zero, from $h=130$ onward. Indeed the slopes in $h$ are half-integral, with any nonzero one of magnitude at least $1/2$, and the absolute constants are at most $j(j+1)/2+\sum_{r=1}^j r+1\le57$. Negative indices give zero. For nonnegative indices the denominator coefficients are polynomials of degree at most $j-1$ on each residue modulo $\operatorname{lcm}(1,\ldots,j)$ by partial fractions.

Thus both differences in (7) after subtracting their right sides are polynomials of degree at most $j-1$ in the step number on each progression in $h$ of step $2\operatorname{lcm}(1,\ldots,j)$. The script takes the first $j+1$ values from $h\ge130$, verifies nonnegative initial forward differences through order $j-1$ and checks that the next one vanishes. This proves (7) by the univariate binomial expansion, completing Theorem 2.

## 6. The ordinary multiplicities

We prove Theorem 1. We also obtain an unrestricted sign for the occupied part of the [positive splitting](../two-column-splitting/Proof.md#1-two-results) at odd gaps at least three if the tail has at least three ones, regardless of its area. In the latter statement the hook is separate.

The cases of equality of the parameters, [gap one](../super-characters/Adjacent.md) and [even gaps](../even-gap-transfer/Proof.md) are already covered. At length exceeding $a$ the source vanishes by Pieri. Tails of at most one column have equality by the one-letter calculation in [the even-gap argument](../even-gap-transfer/Proof.md#6-comparison-at-even-gaps). The case of a [single two](../hook-recurrence/Proof.md) has a proof at every gap. We may assume
$$
  \nu=(2^l,1^{m-l}),\quad 2\le l\le m\le a-2,\quad
                P=m+l,\qquad d=b-a\ge3\text{ odd}.
$$

In binary characters, with output $U_{A-B}$ for the target minus source multiplicity, the splitting gives a hook contribution and terms indexed by $m+2\le s\le P$, $P-s+2\le t\le l$. At $s>a$ there is only the genuine target. For $s\le a$ put $x=a-s$, $y=b-s$, $L=x+y$. Each term is
$$
   G(P-s,t-P+s-2)\,\mathbf S_{(m-t,l-t)}U_t\ D_{s,t},
   \qquad
   D_{s,t}=G(a,y)G(s,x+t)-G(b,x)G(s,y+t).
$$
By [the common-root expansion (8)](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference),
$$
 D_{s,t}=\sum_{i=1}^{\min(t,y)}
   G(s-i,L+t)G(i,t-i)
   \big(G(x+i,y-i)-G(y+i,x-i)\big) .                                         \tag{15}
$$
Here a negative second argument gives zero. Only $i\le x$ needs a comparison. Write
$$
         K=x-i,\qquad J=\min(x+i,y-i),\qquad n=s-i .
$$
We have $0\le K<J<h$ with $J-K=\min(2i,d)\ge2$ and $n\ge m-l+2\ge2$. The parenthesis in (15) is $B_J-B_K=\sum_{j=K+1}^J Z_j$.

For each $L\le257$ use [the finite comparison in Section 6 of the splitting](../two-column-splitting/Proof.md#6-uniform-verification-through-width-257), which proves the required signs separately in (15) for every $s\ge t+2$, $t\ge2$. If $L\ge259$ and $n\ge5$, Theorem 2 with Gaussian parameters $n,L+t$ proves the sign. This completes the occupied assertion for $m-l\ge3$.

### The remaining small Gaussian indices

Now let $P\ge a-2$ and $L\ge259$. For $2\le n\le4$ we have
$$
             K=a-2s+n\le n-2\le2
$$
because $2s\ge 2m+4\ge P+4$. If $J\ge5$, then $B_J$ contains $B_K$. Indeed $B_K$ is multiplicity free for $K\le2$, with highest weight at most $2(L-2)$. By [Pak and Panova, Theorem 6](https://math.ucla.edu/~pak/papers/StrictCR.pdf#page=3) the Gaussian for $J,L-J$ is strictly unimodal after its initial equality. Both parameters are at least five and the larger exceeds 20. Weight subtraction gives every even highest weight through $J(L-J)-4$, sufficient here.

For $J=2$ we must have $K=0$ and $i=1$, so $x=1$. At $J=4,K=2$ the distance is again two, so $x=3$. In both cases use [the odd-gap comparison, Lemma 4](../odd-contractions/Proof.md#5-the-hook-and-the-third-exterior-index), whose argument proves the sign at each $i$ in (15).

There remain $J=3,4$ with $K=0,1$. For $K=1$ the required $U_{L-1}$ occurs in $B_3=G(3,L-3)$ by counting partitions with parts two and three at deficit $L-4$ from its top in steps of two. At this deficit the width cap is inactive, and consecutive subtraction cancels the factor for parts of size one. For $B_4=G(4,L-4)$ the deficit is $(3L-15)/2$. An alternative construction avoiding any width cap is to put $p=L-4$ odd. In $\operatorname{Sym}^3 U_4$ there are highest vectors of weights four and six. In $\operatorname{Sym}^2 U_4$ there are highest vectors of weights zero and four. From the first pair choose weight six if $p\equiv3\bmod4$, four otherwise. Adding $(p-3)/2$ of the quadratic weights gives the required $p+3$ by using $(p-3)/4$ fours or $(p-1)/4$ fours respectively. The products are nonzero in the polynomial algebra.

For $K=0$, $B_4$ contains an invariant by a cubic invariant of $U_4$ and powers of its quadratic invariant. If $4\mid L-3$, $B_3$ contains an invariant by a quartic invariant of $U_3$. Otherwise $B_3$ contains $U_2+U_8$ by multiplying up from $\operatorname{Sym}^6 U_3$. All these small occurrences are immediate from the Gaussian coefficients and are recorded in [checks.py](checks.py). In this last case use the [shift at eight, (12)](../two-column-splitting/Proof.md#5-two-small-shifts-of-an-invariant) with $G(L+t,n)$ to absorb $U_2+U_8-U_0$. This proves the occupied comparison.

### The hook

For $P\ge a$ the source hook vanishes. For $P=a-1$ or $a-2$ the remaining difference is
$$
 [m-l+1]\big(G(b,a-P)G(P,b-P-1)-G(a,b-P)G(P,a-P-1)\big).
$$
This is $[m-l+1]C_P(a-P,d)$ in [the odd-contraction argument, Sections 5 and 6](../odd-contractions/Proof.md#5-the-hook-and-the-third-exterior-index). That argument proves the sign for $a-P=2$ by the invariant four-form, and for $a-P=1$ by the skew matrix unless $m=l$. In that last case $P$ is even, so the symmetry $C_P(1,d)=C_d(1,P)$ reduces to the even gap. Theorem 1 follows. $\square$
