# Symmetric weight shifts and the third occupied term

Research draft, 28 December 2026. Work over the complex numbers. The argument uses finite exact checks. Independent mathematical review is pending.

## 1. Claims

Take $v\ge2$, $f\ge1$, $\nu=(3^v,1^f)$, $r=v+f+1$ and $\beta=f-v$.

**Theorem 1.** In [Theorem 1 of the boundary calculation](../boundary-generators/Proof.md#1-ordinary-comparison), one can replace the entire list of sufficient conditions on the occupied terms by
$$
       b-a\text{ even}\qquad\text{or}\qquad v\le 2f+6
                           \qquad\text{or}\qquad a\le r+3 .                    \tag{1}
$$
The list of correction tests there remains unchanged. In particular, for $v\le2f+6$ and $\lambda=(A,B,\nu)\vdash ab$, $A\ge B\ge3$, we get
$$
                [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
$$
at every $1\le a\le b$ with $a\le r+v$ or $b-a\equiv v\bmod2$. The result also holds in the additional ranges of the correction tests. The unrestricted conjecture remains open here.

The new input is a comparison of two consecutive twists with different coefficients. It applies even in the presence of the signed exterior differences at odd gaps. We first give a uniform estimate that allows weight translations in such comparisons.

Use the binary characters $U_i=\operatorname{Sym}^i\mathbb C^2$, $[i+1]=U_i$,
$G(n,p)=\operatorname{Sym}^p U_n$ and $\displaystyle {n\brack i}=G(i,n-i)$, zero at a negative argument of $G$. Write $Y\succeq0$ for a genuine character. In intermediate inequalities we allow rational multiplicities and ask that they are nonnegative.

For odd $D\ge3$ define
$$
   Z_j(D)={D\brack j}-{D\brack j-1},\qquad 1\le j\le(D-1)/2 .
$$
We allow $Z=1$ or one such $Z_j(D)$.

**Theorem 2.** Let $n\ge9$, $p\ge5$, $N=n+p$ and suppose $D<p$ when $Z=Z_j(D)$. For every integer $0\le h\le N$ one has
$$
                       (z^h+z^{-h}) G(n,p)Z\succeq0                          \tag{2}
$$
provided $N\ge53$ or $p\ge13$. In the entire domain there are precisely [147 exceptional tuples](finite.txt) for which (2) fails for at least one $h$. For $Z=1$ these are recorded with $D=j=0$.

In particular one may multiply $G(n,p)Z$ by **any** symmetric Laurent polynomial with nonnegative coefficients supported on $[-N,N]$. For positive integers $a'\ge b'$ of the same parity with $a'+b'\le2N$, one also has
$$
                    ([a']-[b'])G(n,p)Z\succeq0.                              \tag{3}
$$
Indeed the difference of brackets equals $(z^{(a'+b')/2}+z^{-(a'+b')/2})[(a'-b')/2]$.

## 2. The shift test

Write $\mu_j(F)$ for the multiplicity of $U_j$ in a symmetric Laurent polynomial $F$, given by its coefficient at $z^j$ minus that at $z^{j+2}$. We use only polynomials with all weights of one parity. At output $U_u$ the multiplicity after a symmetric shift by $h$ is
$$
 \mu_{u+h}+
 \begin{cases}
   \mu_{u-h} & u\ge h,\\
   0 & u=h-1,\\
   -\mu_{h-u-2}& u\le h-2.
 \end{cases}
$$
Consequently shifts through $H$ work exactly when $F$ is genuine and
$$
  \mu_k\le\mu_j\quad(0\le k<j,\quad k+j\le2H-2,\quad k\equiv j\bmod2).        \tag{4}
$$
Equivalently, check monotonicity through $H-1$ on the supported parity and check $\mu_k\le\mu_{2H-2-k}$ for $k<H-1$. For $j>H-1$ use the latter test at $2H-2-j$ and monotonicity.

### The finite range

For $N<110$ the [exact sweep](finite.cpp) checks all multiplicities and (4) at $H=N$. In descending weights at step two, successive Gaussian factors at fixed top parameter $b$ are computed by multiplying by $(1-q^{b+1-i})/(1-q^i)$ at index $i$, with $q=z^{-2}$. If $A$ is the previous array and $B$ the new one, then
$$
              B_k=A_k+B_{k-i}-A_{k-b-1+i}
$$
with zeros off the range. The computation runs through the midpoint and reflects, by symmetry. Apply the same recurrence starting from $G(n,p)$ to get its products with the exterior powers at width $D$. Consecutive arrays are aligned at their centers before subtraction.

Arithmetic in the arrays is modulo $2^{64L}$. Each product before subtraction has dimension at most $2^{n+p+D}$, and each signed weight difference uses at most four entries. The program enforces $n+2p+2<64L$. Thus the sign bit of the result is correct and after the sign checks comparisons of nonnegative results are exact. A negative multiplicity makes the tuple exceptional regardless of the other tests. The [driver](finite.py) checks the count independently and repeats all 1,304 tests through $N=28$ using direct Gaussian products. Among 1,024,984 tuples the exceptional ones have $N\le52$, $p\le12$.

## 3. Both Gaussian indices at least nine

Suppose $N\ge110$ and $m=\min(n,p)\ge9$. We first prove (2) at outputs $0\le u<N$ of the relevant parity. Write $W=D+1$, $\delta=W/N$, $w=j\delta^2$, $R=m+w$ for an exterior difference. At $Z=1$ put $w=0$ and omit all factors involving the difference.

Use the normalized Gaussian and exterior difference
$$
       F_{m,N}(\theta)=\frac{G(n,p)(e^{\mathrm i\theta})}{\binom Nm},
       \qquad Q_j(\theta)=\frac{Z_j(D)(e^{\mathrm i\theta})}{Z_j(D)(1)}.
$$
The latter denominator is positive, and $|Q_j|\le1$ by nonnegative weights, as follows from $[W/2]Z_j=[W/2-j]G(j,W-j)$ and the weight subtraction in [the long-string proof, Section 1](../long-strings/Proof.md#1-the-comparison-for-long-strings). Put $\operatorname{sinc}t=\sin(t)/t$, with continuous extension. By Fourier inversion as in [that proof, (14)](../long-strings/Proof.md#4-the-principal-arcs), the sign we need is that of
$$
 I=N^3 R^{3/2}\!\int_0^{\pi/2}\!\sin^2\theta\,
       \cos(h\theta)\frac{\operatorname{sinc}((u+1)\theta)}{\operatorname{sinc}\theta}
              F_{m,N}(\theta)Q_j(\theta)\,d\theta .                           \tag{5}
$$
The cosine and the ratio of sinc functions have absolute value at most one. Arithmetic estimates below are verified in [tails.py](tails.py).

### 3.1. Principal interval

On $0\le\theta\le\pi/N$ both factors $F_{m,N},Q_j$ are nonnegative. We use the [sinc products and Gaussian bounds](../long-strings/Proof.md#4-the-principal-arcs)
$$
 \begin{aligned}
    F_{m,N}&=\prod_{i=1}^m
           \frac{\operatorname{sinc}((N-m+i)\theta)}{\operatorname{sinc}(i\theta)}
           \le \exp(-m(N-m)(N+1)\theta^2/6),\\
    F_{j,W}&\le Q_j=
       F_{j,W}\frac{\operatorname{sinc}((W/2-j)\theta)}
                       {\operatorname{sinc}(W\theta/2)}
           \le\exp(-j(W-j)(W-1)\theta^2/6).
 \end{aligned}
$$
The second line holds through $\pi/W$.

For $t=N\theta\sqrt R\le3$, the numerator sinc factors and concavity of the logarithm give
$$
 F_{m,N}Q_j\ge(1-t^2/(6R))^m(1-\delta^2t^2/(6R))^j
                  \ge(1-t^2/(6R))^R\ge(1-t^2/54)^9 .
$$
The contribution to (5) exceeds
$$
             \frac{99}{100}\int_0^3
                      t^2(1-t^2/54)^{10}(1-t^2/18)\,dt>\frac{13}{5}.
$$
Indeed $(u+1)\theta,h\theta\le t/3$, and $\operatorname{sinc}\theta\ge99/100$.

For the possible negative contribution put $b_0=157/100$ and $x=N\theta$. Negativity in the rest of the principal interval requires $x>b_0$ because $u+1,h\le N$. The negative part of the cosine is at most $x-b_0$. With $c=85/100$ for $9\le m\le16$ and $c=1/2$ otherwise, the product bound above gives
$$
                 F_{m,N}Q_j\le \exp(-cmx^2/6-wx^2/16).
$$
Indeed $1-m/N\ge c$ and $(1-j/W)(1-1/W)\ge3/8$. The absolute cost of the negative part is at most
$$
 (1+w/m)^{3/2}e^{-wb_0^2/16}\ m^{3/2}
                    \int_{b_0}^{\infty}x^2(x-b_0)e^{-cmx^2/6}\,dx
                         <\frac{11}{20}.                                    \tag{6}
$$
For the first two factors the maximum occurs before $w=1$ by logarithmic differentiation, and the logarithm there is at most $1/6-b_0^2/16<1/50$, giving a bound of $11/10$. For the remaining expression put $a'=cm/6$, $v'=2a'b_0$. Dropping the quadratic term about $b_0$ in the negative exponent bounds the integral by
$$
          e^{-a'b_0^2}\left(\frac{b_0^2}{(v')^2}
                             +\frac{4b_0}{(v')^3}+\frac6{(v')^4}\right).
$$
Even after multiplication by $m^{3/2}$ this decreases at fixed $c$, and is below $1/2$ starting at 9 and at 17 respectively. This proves (6).

### 3.2. The outer interval

We claim that
$$
 \begin{split}
 m^{3/2}N^3\int_{\pi/N}^{\pi/2}\sin^2\theta\,|F_{m,N}(\theta)|\,d\theta
                      &<1/3,\\
 (1+w/m)^{3/2}|Q_j(\theta)|&\le11/2\qquad(\pi/N\le\theta\le\pi/2).            \tag{7}
 \end{split}
$$

For the first line use the [cycle estimate in the long-string proof](../long-strings/Proof.md#3-fourier-bounds-away-from-the-origin). We give the details of the change from $N\ge258$ to $N\ge110$. For $9\le m\le95$ the formula called [tail](../long-strings/tails.py) bounds the integral including the $N^3$ scaling. Its derivation uses $N\sin(\pi/N)>3.14$ and the geometric-sum bound $|\sin(N\theta)|/(N\sin\theta)\le1/4$ on this interval, both valid at $N\ge110$ by the same elementary sine estimates. Before substituting rational upper bounds at a given starting $N$, the estimate decreases with $N$. In the terms with at most two fixed points the powers of $N$ from the nontrivial cycles absorb all positive powers and leave at least one inverse power with each logarithm. For more fixed points the same property follows from the integral recurrence for $H_f$ there. Thus a check at a starting value is uniform above it, using the true logarithm before bounding it at that value.

For $m\le46$ the check already works at 110. For $47\le m\le95$ the script takes a starting value at least $\max(110,2m)$ where it works, and checks every smaller admissible $N$ by the independent-choice bound
$$
          6N^3m^2\left(1-\tfrac32(m/N)(1-m/N)\right)^{N/2}<1/3.
$$
This is the proof of (13) there before the last exponential estimate. At $m\ge96$, $N<258$ use $6\cdot258^3m^2(13/20)^m<1/3$ through $m=128$. For $m\ge96$, $N\ge258$ the original bound (10) suffices.

For the second line of (7), through $\theta=\pi/W$ use $|Q_j|\le e^{-w\pi^2/16}$ and the first-factor estimate of (6). On the rest, for $j\le19$ use $(1+19/9)^{3/2}<11/2$ and $|Q_j|\le1$. At $j\ge20$ write
$$
       Q_j=\frac{(W-j)F_{j,W-1}-jF_{j-1,W-1}}{W-2j}.
$$
The geometric-sum bound at width $W-1\ge41$ holds already from $\pi/W$. On the short interval up to $\pi/(W-1)$ its numerator is at most $\pi/W$ and the denominator at least $2(W-1)/W$. On the following interval the original proof uses the chord bound above $2\pi/(W-1)$ and the quadratic sinc bound below that point. Thus the independent-choice bound gives
$$
      (1+w/m)^{3/2}|Q_j|
       \le (1+j/9)^{3/2}\,6\sqrt j(j+1)(13/20)^{j-1}<1
$$
by the check at 20 and successive ratios. Here $W/(W-2j)\le j+1$.

Equations (5)–(7) now give $I>13/5-11/20-11/6>0$.

### 3.3. Larger outputs

To finish this range it suffices to have nonnegative unshifted multiplicities at all indices, by Section 2. At $Z=1$ this holds automatically. For $D\ge259$ use [Theorem 2 of the long-string proof](../long-strings/Proof.md) since $p\ge D+1$. At smaller odd $D$ write $D=2x+1$ and use [the verified exterior decomposition, Sections 2 and 3.1](../adjacent-twists/Proof.md#31-a-finite-list-of-small-pieces).

Indeed $Z_1(D)=U_{2x}-U_0$ has no possible losses at outputs at least $x$ after genuine multiplication. For $j\ge2$ the only pieces with possible losses are $U_2-U_0$, the four-term piece $T$ there, and $Q_l=U_{l-2}+U_{l+2}-U_l$ for $l>0$ even. This last notation is local to the decomposition. The first two have losses only at outputs at most four. For $Q_l$ the only loss above zero is at $l$ from a trivial input. Each copy of $U_2$ in $G(n,p)$ supplies at least one copy there. The unmultiplied Gaussian has $\mu_2\ge\mu_0$ by (5) at $Z=1,h=2,u=0$ or by parity. This proves nonnegativity at all $u\ge N$, completing the proof with both indices at least nine.

## 4. A bounded Gaussian index

It remains to take $N\ge110$, $m=p\in\{5,6,7,8\}$. The exterior difference has nonnegative weights of radius at most twelve. Since $N+12\le n+20$, it suffices by linearity to check (4) on $G(n,m)$ at $H=n+20$.

On the supported parity let $\Delta(k)=\mu_k-\mu_{k-2}$. It suffices to verify
$$
 \Delta(k)\ge0,\qquad \Delta(k)+\Delta(2H-k)\ge0
                         \qquad(2\le k\le H).                                \tag{8}
$$
Indeed in the sum for $\mu_{2H-2-j}-\mu_j$ the indices of $\Delta$ pair about $H$, with the single central term covered as well.

Here are the details of the [rational certificate](central.py). Put
$$
 H_l=[q^l]\frac{(1-q)^2}{\prod_{i=1}^m(1-q^i)},\qquad K=\frac{mn-k+2}{2}.
$$
Take $H_l=0$ when $l<0$. The Gaussian numerator and weight subtraction give
$$
        \Delta(k)=-\sum_{T\subseteq\{1,\ldots,m\}}(-1)^i H_{K-in-s'},
               \qquad i=|T|,\quad s'=\sum_{j\in T}j .
$$
Omit $2i\ge m$ since their arguments are negative. At the reflected index $2H-k$ omit $2i=m-1$ as well, since $2H-k\ge n+20$.

As in [the narrow rectangle certificate](../binary-concavity/narrow.py), the pole at one gives a polynomial $L(l)$ of degree $m-3$. The remainder on nonnegative integers is polynomial of degree at most $\lfloor m/2\rfloor-1$ on each residue class modulo $\operatorname{lcm}(1,\ldots,m)$, from the other poles. Interpolation on each class and taking the maximum absolute value of each coefficient gives a polynomial $R$ with nonnegative coefficients satisfying $|H_l-L(l)|\le R(l)$ for $l\ge0$.

Write $x=k-2$, $y=H-k$, so $n=x+y-18$ and $2H-k=x+2y+2$. For a retained subset let $u=K-in-s'$ at the chosen index, ordinary or reflected. Put $q_0=9$ for $2i=m-1$ at the ordinary index, $q_0=18$ for $2i=m-2$ at the reflected index, zero otherwise. Then $u\ge-s'-q_0$ by $k\le n+20$ and $2H-k\le2n+38$. Thus a polynomial lower bound for the signed summand is
$$
 -(-1)^i L(u)-R(u+2(s'+q_0))
             -\max\big(\{0\}\cup\{|L(-j)|:1\le j\le s'+q_0\}\big).
$$
The last term handles negative indices, where the true contribution vanishes.

For $m=5,6,7,8$ use $t=256,384,128,128$, respectively. For each expression in (8) the program takes the sum of its polynomial lower bounds. At $(x,y)=(t,0),(0,t)$ it checks positivity of the constant and nonnegativity of all mixed forward differences through total order $m-3$. Higher differences vanish by degree. Newton expansion gives polynomial positivity on both translated integer quadrants, covering $n\ge2t-18$. The polynomial may be evaluated off the supported parity in this check. Its lower bound on the multiplicity expression is used only on the supported parity. The remaining $110-m\le n<2t-18$ are covered by [direct checks of (8)](central.txt). This proves Theorem 2.

## 5. Applying the shifts to the occupied comparison

### 5.1. Matching weights

Put $N=S+P$, $S,P\ge2$, and for a fixed symmetric factor $Z'$ put
$$
       F=G(S,P)Z',\qquad V=G(S,P-1)Z',\qquad Y=G(S-1,P)Z'.
$$
Assume (2) for $F$ through $N$ and for $Y$ through $N-1$. We use both versions of the centered Pascal identity
$$
                      F=z^{\pm S}V+z^{\mp P}Y .                              \tag{9}
$$
Let $A_0,B_0$ be symmetric Laurent polynomials with nonnegative coefficients, of radii at most $N,2S$ respectively. Suppose the coefficient of $z^2$ in $B_0$ is at least half its constant coefficient. Assign every exponent $\mu$ of $B_0$, with multiplicity, to the exponent
$$
                    j=\mu-\epsilon S,\qquad \epsilon=\operatorname{sgn}\mu
$$
of $A_0$, splitting weight zero equally between $\epsilon=1,-1$. If the available coefficient of $A_0$ at every exponent suffices, then
$$
                              A_0 F\succeq B_0 V .                           \tag{10}
$$

Indeed the unused coefficients of $A_0$ are symmetric, so they give a genuine contribution after multiplication by $F$. Apply (9) with sign $\epsilon$ to each assigned $z^j F$. Subtracting $z^\mu V$ leaves $z^{\mu-\epsilon N}Y$. The remaining shifts pair by reflection, and for $\mu\ne0$ have absolute value at most $N-1$. The zero weight gives a pair at $N$, with half the constant coefficient on each side. Group it with the same amount from $\mu=\pm2$. This works because
$$
              z^N+z^{-N}+z^{N-2}+z^{2-N}=[2]\,(z^{N-1}+z^{1-N}).
$$
All remaining terms therefore give nonnegative multiplicities. This proves (10) including the endpoint.

### 5.2. The third site above the base

Use [the exact occupied character (5) and its sign analysis](../boundary-generators/Proof.md#4-signs-of-the-occupied-terms). The only extra case needed is $\rho=3\le v$ with
$$
        s=r+3,\qquad K=3(f+3)-2v\le0
        \qquad\text{or with}\qquad K=1,\quad f<5.
$$
Indeed $K\ge2$ and the remaining cases at $f\ge5$ are already covered. We can take $b-a$ odd and $s\le a$. When $s=a$ the whole occupied term is genuine since the occupied module is generated in degrees at most $s$. Multiplication from degree $s$ by $G(s,b-s)$ is onto degree $b$.

Hence write $x=a-s\ge1$, $y=b-s>x$, $D=x+y$ odd and $P=D+2\ge5$. Use the local notation
$$
 B=f+4,\qquad k=B-K=2v-2f-5,\qquad
 D_h=G(a,y)G(s,x+h)-G(b,x)G(s,y+h).
$$
The free terms are covered by the earlier sign analysis. In the relation sum the term at $h=3$ is genuine and $D_0=0$. It remains to prove
$$
                   {v+1\brack 2}[k]D_2-[v+1][k+B]D_1\succeq0.               \tag{11}
$$
Put $n=v$, $S=s-1=n+B-1\ge10$. First take $P\ge13$ or $S-1+P\ge53$.

By the [common-root product formula](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference),
$$
  D_h=\sum_{i=1}^{\min(y,h)} G(s-i,D+h){h\brack i} Z'_i,\qquad
          Z'_i=G(x+i,y-i)-G(y+i,x-i).
$$
For $i\le x$ the difference is the sum of $Z_j(D)$ from $j=x-i+1$ through $\min(x+i,y-i)$ by complementary degrees. For $i>x$ it is genuine and can multiply the estimate for $Z=1$. The $i=2$ term in (11) is therefore genuine by Theorem 2 at $(S-1,P)$. For $i=1$ write $Z'=Z'_1$ and use $[2]{v+1\brack2}=[v+1][v]$. The expression becomes
$$
                      [n+1]\big([n][k]F-[k+B]V\big).                         \tag{12}
$$
The hypotheses on $F,Y$ in Section 5.1 follow from Theorem 2.

Suppose $K\le0$. Then $n\ge B$, $B\le k\le2n$. Take $k_0$ the largest number of the parity of $k$ at most $\min(k,B+3)$. By (3) we can replace $[k]$ by $[k_0]$ for a lower bound, since $k+k_0\le2(S+P)$. Use (10) with $A_0=[n][k_0]$, $B_0=[k+B]$. The radii are at most $S+2$ and $2S$, and the condition at weight two holds. Each assigned $j$ has $|j|\le S$ and the parity of $n+k_0$. On this parity in its support the coefficient of $A_0$ equals
$$
                 \min\big(n,k_0,(n+k_0-|j|)/2\big).
$$
When $k_0\ge B+2$ this is at least two throughout the required range, and at most two exponents can land at each $j$. Otherwise $k=k_0=B$ or $B+1$. The support still contains all assigned exponents, since for $k=B$ there is no zero weight in $[k+B]$ and $|j|\le S-1$. If both signs assign to $j$, then $|j|\le k+B-1-S=k-n$. The coefficient there is $n$. This proves (12) in this case.

If $K=1$ and $f<5$, then $(n,B)=(7,6)$ or $(10,8)$. Use $A_0=[n+1][n][B-1]$, $B_0=[n+1][2B-1]$. The radii for $A_0$ are 17 and 25, within $S+P$ since here $P\ge13$. The condition at two follows from the interval coefficients of the two brackets. The [two exact assignments](third.py) give nonnegative unused coefficients with both radii checked.

Finally, if $P<13$ and $S-1+P<53$, the same program checks (11) directly by Gaussian weights. It runs through $P=5,7,9,11$, $v\ge3$, $f\ge1$, $v+f+2+P<53$ with the above restrictions on $K$, and $1\le x<y=P-2-x$. All [2,619 comparisons](third.txt) pass. This covers the third site.

For $\rho\ge4$ the earlier sign argument applies whenever $2v\le4f+13$, by monotonicity of $\rho(f+\rho)-\rho+1$. For $a\le r+3$ no such site is needed. Together with the unchanged correction tests this proves Theorem 1.
