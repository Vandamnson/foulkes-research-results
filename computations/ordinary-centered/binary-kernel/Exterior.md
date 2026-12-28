# Two neighboring exterior inequalities

Research draft, 28 December 2026. We use complex binary special linear characters. The estimates and some of the finite calculations use earlier research drafts. Independent review is pending.

## 1. Statement

Put $U_n=\operatorname{Sym}^n\mathbb C^2$, $[n]=U_{n-1}$ at positive integers, $G(n,q)=\operatorname{Sym}^q U_n$. Write
$$
 B_j^N=\bigwedge^j U_{N-1}=G(j,N-j),\qquad
 [a]=\frac{z^a-z^{-a}}{z-z^{-1}},\qquad \theta_a=z^a+z^{-a},
$$
where $z$ is the torus variable. Use zero for exterior indices outside the range. The Gaussian expression follows by subtracting a staircase from the distinct weight indices. Write $c_v$ for multiplicity at $U_v$ and $w_v$ for weight multiplicity at $z^v$, so $c_v=w_v-w_{v+2}$. We write $F\succeq H$ if all irreducible multiplicities of the difference are nonnegative.

**Theorem.** Let $L=2h-1\ge3$, $B_j=B_j^L$ and $Z_j=B_j-B_{j-1}$. For $1\le j<h$,
$$
                [L]Z_j\succeq Z_{j-1}.                                      \tag{1}
$$
For $8\le j<h$ we also have
$$
                [L]Z_j\succeq B_{j+1}.                                      \tag{2}
$$
The second inequality does fail at some smaller indices. These estimates treat the last summand in [the kernel comparison](Proof.md#2-the-last-summand).

At $L\le257$ the [finite calculation](ends.py) uses [Gaussian recursion and Clebsch–Gordan](../two-column-splitting/binomial.py) to check every multiplicity. It includes $B_h=B_{h-1}$ by duality. We now assume $L\ge259$.

## 2. Large output weights

For $v\ge a\ge0$, $c_v(\theta_a F)=c_{v-a}(F)+c_{v+a}(F)$. We also use
$$
 B_r^N=z^r B_r^{N-1}+z^{r-N} B_{r-1}^{N-1}
      =z^{-r} B_r^{N-1}+z^{N-r}B_{r-1}^{N-1},                                \tag{3}
$$
by separating an endpoint weight. At any exponents we may apply weight subtraction to these identities. In particular
$$
 c_{v+r}(B_r^N)\ge c_v(B_r^{N-1}),\qquad
 c_{v+N-r}(B_r^N)\ge c_v(B_{r-1}^{N-1})\qquad(v\ge0).                          \tag{4}
$$

### Proof of (1) at high weights

By factorial cancellation $[h]Z_j=[h-j]B_j^{L+1}$. Since $\theta_{h-1}[h]=[L]+1$,
$$
            [L]Z_j-Z_{j-1}=\theta_{h-1}[h-j]B_j^{L+1}-B_j+B_{j-2}.
$$
At $v\ge h-1$ the first term contributes at least $c_{v+j}(B_j^{L+1})$, using the output $v+h-1$ of $[h-j]B_j^{L+1}$ and its lower input endpoint. This pays for $B_j$ by (4).

### Proof of (2) at high weights

Put $A_r=B_r^{L-1}$ and $C_r=B_r^{L-2}$. Apply (3) to $B_j$ and $B_{j-1}$ with opposite choices of endpoint, multiply each by $z^L$, subtract the reflection and divide by $z-z^{-1}$. This gives
$$
 [L]Z_j=[L-j]A_j-[j-1]A_{j-2}
                   +([2L-j]-[L+j-1])A_{j-1}.
$$
The last bracket is $\theta_{3h-2}[h-j]$. The factorial identity
$$
                  [L-j]A_j-B_{j+1}=[j]A_{j+1}
$$
and $A_{j+1}\succeq A_{j-1}$ reduce (2), for $v\ge3h-2$, to controlling $[j]A_{j-1}-[j-1]A_{j-2}$. The exterior comparison used here is multiplication by the invariant symplectic bivector on $U_{L-2}$, injective below the middle degree $h-1$ by the exterior multiplication and contraction strings.

Using (3) once more gives $[j]A_{j-1}=C_{j-1}+[L]C_{j-2}$ and the corresponding formula one index lower. Thus the remaining difference is
$$
 C_{j-1}-C_{j-3}+\theta_h[h+1-j]A_{j-2}.
$$
Indeed $[L]-1=\theta_h[h-1]$ and the adjacent exterior identity applies at length $L-2$. At $v\ge h$ the last term contributes at least $c_{v+L+1-j}(A_{j-2})$, using the upper input endpoint at output $v+h$. This dominates $c_v(C_{j-3})$ by (4) at $N=L-1$, $r=j-2$. This proves (2) for $v\ge3h-2$.

## 3. Short outputs at small exterior indices

Only (1) needs this step. Take $0\le v<h-1$ even since odd weights all vanish. At $j=1$ use $[L]Z_1=[L]^2-[L]$, which contains a scalar with genuine remainder. At $j=2$ use
$$
                Z_2=\sum_{l=0}^{h-2}U_{4l+2}-U_{L-1}.
$$
For $2\le v<h-1$ the interval $[L-1-v,L-1+v]$ contains a term of this sum, so $c_v([L]Z_2)\ge0$. At $v=0$ the lower bound $-1$ suffices since $Z_1=[L]-1$.

For $3\le j\le8$, all multiplicities of $Z_j$ in the interval $[L-1-v,L-1+v]$ are nonnegative.

* At $j=3,4$ use [Lemma 3 of the adjacent calculation](../adjacent-twists/Proof.md#4-all-xge129), where the only possible loss is at two.
* At $j=5,6,7$ use [the exterior comparisons (6)](../odd-exterior/Proof.md#2-reduction-to-small-gaussian-indices).
* At $j=8$ use [the central estimate (6)](../long-strings/Proof.md#1-the-comparison-for-long-strings) up to $2(L+1)-2$.

Hence it suffices to have
$$
        c_{L-1}(Z_j)\ \ge\ w_0(B_{j-2})\ \ge\ c_v(B_{j-1}).                   \tag{5}
$$
The second inequality follows from the surjection $U_{L-1}\otimes B_{j-2}\to B_{j-1}$ and Clebsch–Gordan. Each constituent of the second factor contributes at most once and their number is $w_0(B_{j-2})$.

For the first inequality [narrow.py](narrow.py) checks univariate polynomials. For $r\le8$ put $p=L-r$ and $P_r(a)=[q^a]\prod_{l=1}^r(1-q^l)^{-1}$, zero for $a<0$. Then
$$
 w_{2e}(B_r)=\sum_{S\subseteq\{1,\ldots,r\}}(-1)^{|S|}
          P_r(rp/2-e-|S|p-\textstyle\sum_{l\in S}l).
$$
At $e=0,h-1,h$, the arguments are affine in $h$ with constant term of absolute value below 130. At $h\ge130$ each argument therefore always uses the nonnegative branch or always the negative branch. By partial fractions the nonnegative branch has degree at most $r-1$ on each residue class modulo $\operatorname{lcm}(1,\ldots,j)$ for $r\le j$. On every such progression starting at its first $h\ge130$ the program checks the first $j+1$ values of the difference in (5) for nonnegative initial forward differences through order $j-1$ and vanishing difference of order $j$. The binomial expansion proves (5) throughout.

## 4. Short outputs at large exterior indices

We give the estimates explicitly to specify the uniformity needed in (2). Put $W=L+1$, write $F_{i,N}=B_i^N/\binom Ni$, $Q_j=Z_j/Z_j(1)$, evaluating characters at $z=e^{\mathrm i\theta}$. Set $\operatorname{sinc}(a)=\sin(a)/a$ by continuity and $S_e(\theta)=\operatorname{sinc}(e\theta)/\operatorname{sinc}\theta$. For a normalized character $f$ define
$$
        I_v(f)=W^3\int_0^{\pi/2}\sin^2\theta\, S_{v+1}(\theta)
                                   f(\theta)\,d\theta .
$$
At even $v$ the multiplicities of our even characters are obtained by multiplying $I_v$ by the dimension and a common positive factor, by Fourier inversion.

**Estimates.** For $0\le v<3h-2$ we have
$$
 \begin{aligned}
 j^{3/2}I_v(S_L Q_j)&>14/5 && (8\le j<h),\\
 j^{3/2}I_v(S_L Q_j)&>51/10 && (64\le j<h).
 \end{aligned}                                                               \tag{6}
$$
Also $|I_v(Q_j)|<20/j^{3/2}$ for $8\le j<h$, and $|I_v(F_{i,L})|<20/i^{3/2}$ for $9\le i<h$.

**Proof.** We use [the tail bounds (10), (11)](../long-strings/Proof.md#3-fourier-bounds-away-from-the-origin) and [the principal interval estimates](../long-strings/Proof.md#4-the-principal-arcs) from the long-string proof. In detail, the absolute integral with $\sin^2\theta$ on $[\pi/W,\pi/2]$ for $Q_j$, scaled by $j^{3/2}W^3$, is below $3/20$. For $F_{i,L}$ on $[\pi/L,\pi/2]$ the bound scaled by $i^{3/2}L^3$ is $1/30$. The $S$ factors have absolute value at most one. On the respective initial intervals,
$$
 F_{j,W}\le Q_j\le\exp(-j(W-j)(W-1)\theta^2/6),\quad
 0\le F_{i,L}\le\exp(-i(L-i)(L+1)\theta^2/6).
$$
In the variables $x=W\sqrt j\,\theta$ and $x=L\sqrt i\,\theta$ respectively, the upper exponentials are bounded by $\exp(-0.49 x^2/6)$. The integral of $x^2$ times that exponential on the positive axis is less than 19. Including the tails and a possible factor $(260/259)^3$ gives the upper bounds.

For (6) put $t=W\theta$, $x=\sqrt j\,t$. After scaling by $j^{3/2}$ the integrand is
$$
       x^2\operatorname{sinc}(L\theta)\operatorname{sinc}((v+1)\theta)Q_j(\theta).
$$
For $0\le x\le9/2$, $j\ge n$ with $n=8$ or $64$, it is at least
$$
              x^2(1-x^2/(6n))^{n+1}(1-3x^2/(8n)).
$$
Indeed $(v+1)/W\le3/2$, the quadratic sinc bounds are nonnegative here, and the product formula for $F_{j,W}$ has $j$ numerator sinc factors with arguments at most $t$ and denominators at most one. Use monotonicity of $(1-y/j)^j$ in $j$ here. The two lower integrals exceed $317/100$ and $552/100$ respectively.

Up to $t=\pi$ the rest can only be negative at $t>2$. Bound $Q_j$ above by $\exp(-cjt^2/6)$ with $c=9/10$ through $j=24$ and $c=49/100$ for $j\ge25$. Putting $w=4cj/6$ and using $t^2\ge4+4(t-2)$, the cost is at most
$$
             j^{3/2}e^{-w}(4/w+4/w^2+2/w^3)<1/5 .
$$
Each term decreases with $j$ on its range, so it suffices to evaluate at eight and 25. Subtract also $3/20$ for the outer interval. The [rational checks](arcs.py) verify the constants. $\square$

### Completion of the two inequalities

For (1) at $j\ge9$ use
$$
             \frac{Z_{j-1}(1)}{LZ_j(1)}
             =\frac{j(h-j+1)}{L(2h-j+1)(h-j)}\le \frac2L .
$$
The upper bound costs at most $20(2/259)(9/8)^{3/2}<14/5$ after normalization at $j$, proving (1).

For (2) use $i=\min(j+1,L-j)\ge j$ in the Gaussian bound. The dimension ratio is
$$
 \frac{\binom L{j+1}}{L Z_j(1)}
       =\frac{1}{j+1}\left(1+\frac{j(j-1)}{L(L-2j+1)}\right).
$$
Through $j=63$, twenty times this ratio is at most
$20(1+63\cdot62/(259\cdot134))/9<14/5$. From $j=64$ on, for $L\ge2j+3$ the ratio is at most $1/65+1/8$, and for $L=2j+1$ it is $(h+1)/(2(2h-1))\le131/(2\cdot259)$. Twenty times either bound is less than $51/10$. This proves (2) and completes the theorem. $\square$
