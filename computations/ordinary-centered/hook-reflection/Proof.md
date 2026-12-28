# The ordinary Foulkes comparison through third part two

Research draft, 28 December 2026. Work over the complex numbers. The proof includes finite exact checks. Independent review is pending.

## 1. Result

**Theorem 1.** For $1\le a\le b$ and $\lambda\vdash ab$ with $\lambda_3\le2$,
$$
                    [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
There is no restriction on the lengths of the top two rows or the height of $\lambda$. The unrestricted ordinary conjecture remains open here.

Use binary special linear characters, with
$$
 U_j=\operatorname{Sym}^j\mathbb C^2,\quad
 [i]=\frac{z^i-z^{-i}}{z-z^{-1}},\quad
 [i]!=\prod_{r=1}^i[r],\quad
 G(w,r)=\frac{[w+r]!}{[w]![r]!}.
$$
Here $[i]=U_{i-1}$ for $i>0$, and $G(w,r)=\operatorname{Sym}^r U_w$ at nonnegative arguments. We use $P\succeq Q$ if $P-Q$ is genuine, meaning every irreducible coefficient is a nonnegative integer.

The following refinement treats the range left by the [positive-twist reduction](../odd-exterior/Proof.md#1-the-comparison). For $m\ge l\ge3$ and $p=m+l$, put $\nu=(2^l,1^{m-l})$ and
$$
 \Delta_{m,l}=\sum_{\substack{A_0+B_0=ab-p\\A_0\ge B_0\ge2}}
 \big([s_{(A_0,B_0,\nu)}]h_b[h_a]-[s_{(A_0,B_0,\nu)}]h_a[h_b]\big)U_{A_0-B_0}.
$$

**Theorem 2.** Suppose $a\ge p+3$ and $d=b-a\ge3$ is odd. Then
$$
           \Delta_{m,l}\succeq [m-l+1]\,G(b,a-p)G(p-2,b-p+1).                 \tag{1}
$$

In effect one term of the occupied-site sum pays for the hook and still leaves the positive lower bound in (1). We prove this by reflecting exterior powers for large $A_0-B_0$ and estimating binary multiplicities by Fourier inversion for small $A_0-B_0$.

**Reduction to a single inequality.** Put
$$
 \begin{gathered}
 u=a-p+1,\quad v=b-p+1,\quad t=p-2,\quad A=u+v,\quad N=A+t,\\
 H=u+t+1=a,\qquad W_0=v+t+1=b,\qquad d=v-u,\\
 S=G(u,v-2)-G(v,u-2),\qquad
 P=G(t,A)S,\qquad B=G(H,v-1)G(u,t).
 \end{gathered}
$$
The claim we need is
$$
 \boxed{\quad J=[N]P-B\succeq0\qquad
        (u,t\ge4,\quad d\ge3\ \text{odd}).\quad}                             \tag{2}
$$
Indeed [Corollary 2 of the reduction](../odd-exterior/Proof.md#1-the-comparison) gives
$$
 \Delta_{m,l}\succeq[m-l+1]\big([N]P-C_{p-1}(a,b)\big).
$$
With $T=G(t,A)G(u,v)$ the bracket formulas give
$$
  P=\frac{[d]}{[A]}T,\qquad
  C_{p-1}(a,b)=\frac{[d][N+1]}{[H][W_0]}T
             =\left(\frac{[v]}{[H]}-\frac{[u]}{[W_0]}\right)T
             =B-G(W_0,u-1)G(v,t).
$$
For the middle identity use $[v][W_0]-[u][H]=[d][N+1]$. This proves Theorem 2 from (2).

To obtain Theorem 1, the diagonal is equality. Use the earlier arguments for [adjacent degrees](../super-characters/Adjacent.md), [even gaps](../even-gap-transfer/Proof.md), and [tail area at least $a-2$](../long-strings/Proof.md#6-the-ordinary-multiplicities). The empty tail and single columns give equality by the [binary specialization](../even-gap-transfer/Proof.md#6-comparison-at-even-gaps). The first two positive numbers of twos in $\nu$ have separate proofs for [one](../hook-recurrence/Proof.md) and [two](../paired-twos/Proof.md). This leaves exactly the parameters of Theorem 2.

## 2. Exterior powers above the central range

For a character $F$ let $w_i(F)$ be its weight coefficient at $z^i$ and $c_j(F)=w_j(F)-w_{j+2}(F)$ its multiplicity at $U_j$ for $j\ge0$. A monomial translate $z^r F$ of a genuine character has nonnegative weight difference at $j\ge r$ since the difference equals $c_{j-r}(F)$. We decompose $J$ into translates with $|r|\le N$. This will prove (2) at $j\ge N$.

Write $E_s^M=G(s,M-s)=\bigwedge^s U_{M-1}$, the latter identity by subtracting a staircase from the chosen indices. Then $T=E_{H-1}^N G(u,t)$ and $B=E_H^N G(u,t)$. If $a_1,b_1$ are positive of the same parity and $M=a_1+b_1-1$, put
$$
 D(a_1,b_1)=\frac{[|b_1-a_1|][M]!}{[a_1]![b_1]!}.
$$
For equality this is zero. Otherwise put $c=\min(a_1,b_1)$, so $c\le(M-1)/2$. By the bracket formula $D(a_1,b_1)=E_c^{M-1}-E_{c-2}^{M-1}$, with a negative exterior index giving zero. Indeed the difference of products $[b_1][b_1-1]-[a_1][a_1-1]$ is $[b_1-a_1][M]$. The space $U_{M-2}$ has even dimension and its invariant alternating form gives the symplectic Lefschetz injection from exterior degree $c-2$ to degree $c$. Thus $D(a_1,b_1)$ is genuine.

Write $k_1=b_1-a_1$. Two identities follow by taking $E_{a_1}^{M}/E_{a_1-1}^{M}=[b_1]/[a_1]$,
$$
 \begin{aligned}
 [k_1+1]E_{a_1-1}^{M}-E_{a_1}^{M}
       &=[a_1-1]D(a_1,b_1) && (k_1\ge0),\\
 z^{\pm(-k_1)} E_{a_1-1}^{M}-E_{a_1}^{M}
       &=z^{\pm a_1}D(a_1,b_1) && (k_1\le0).
 \end{aligned}                                                               \tag{3}
$$
Both signs in the second identity work, taken consistently.

For $k=v-H=d-t-1$ choose a shift $\sigma$ by the following table.

| | $k\ge0$ | $k<0$ |
|---|---:|---:|
| $t$ even | $0$ | $t$ |
| $t$ odd | $1$ | $4-t$ |

Let $e=(t+\sigma)/2$ and $f=t-e$. Each is zero or at least two. Splitting the string $[N]$ into lengths $e,A,f$ and using $[A]P=[d]T$ gives
$$
 J=z^{e-N}[e]P+z^{N-f}[f]P+
     \big(z^\sigma[d] E_{H-1}^N-E_H^N\big)G(u,t).                             \tag{4}
$$
For $r\ge2$, $[r]P$ is genuine by [the positive-twist theorem](../odd-exterior/Proof.md#1-the-comparison), taking $s=t+1$, twist two, $x=u-1$, $y=v-1$, and $i=1$ in its expansion (5). Thus the first two terms have the required form.

The exponents of $z^\sigma[d]$ are at most $t+d-1<N$ in absolute value. Unused monomials times $E_{H-1}^N$ may therefore be put aside.

If $t$ is even, $k$ is even. At $k\ge0$ retain $[k+1]$ from $[d]$ and apply (3) with $(a_1,b_1)=(H,v)$. At $k<0$ retain $z^{-k}$, the lowest monomial of $z^t[d]$, and use the positive sign in (3). The resulting shift $H$ is at most $N$.

If $t$ is odd, $k$ is odd. Let $V$ be the part retained from $z^\sigma[d]$,
$$
       V=z[k+2]\quad(k>0),\qquad
       V=z^k+z^{k+2}\quad(k<0).
$$
For the first inclusion use $k+1\le d-1$ with both even. For the second, the endpoints of the available interval are $5-t-d$ and $k+4$ and $d\ge3$. Remove the lowest weight from $U_{N-1}$ in the two exterior powers. With $M=N-1$ this gives
$$
 \begin{aligned}
 VE_{H-1}^N-E_H^N
  ={}&z^H\big(z^{-1}V E_{H-1}^{M}-E_H^{M}\big)\\
     &+z^{1-v}\big(z^{-1}V E_{H-2}^{M}-E_{H-1}^{M}\big).
 \end{aligned}                                                               \tag{5}
$$
Now the pairs $(H,v-1)$ and $(H-1,v)$ have even differences $k-1$ and $k+1$.

For $k>0$, use $[k]$ from $[k+2]$ in the first pair, and all of $[k+2]$ in the second. By (3) the only further shifts to check are $H\pm(k+1)$, both bounded by $N$ in absolute value. For $k<0$, use $z^{k-1}$ in the first pair and $z^{k+1}$ in the second, with the negative sign in (3). The total shifts are $0$ and $1-N$, and the unused two monomials have total shifts $v+1$ and $-H$. This finishes the proof above the central range.

## 3. The central integral

Take $0\le j<N$ in (2). All weights in $[N]P$ and $B$ have the same parity, with respective top weights
$$
    D_0=tA+uv+t+d-1,\qquad D_0-2t.
$$
Assume $j\equiv D_0\bmod2$. We treat $N\ge270$ analytically. Section 5 covers the smaller values. The inequalities on numerical constants in Sections 3 and 4 are checked in [bounds.py](bounds.py).

For a character $Y$ with positive dimension $Y(1)$ put $\widehat Y(\theta)=Y(e^{\mathrm i\theta})/Y(1)$. Use
$$
 F_{r,M}=\widehat{G(r,M-r)},\qquad
 \operatorname{sinc}x=\frac{\sin x}{x},\qquad
 D=\frac{tA(N+1)+uv(A+1)}{N^2}.
$$
Here and below use continuous values at removable singularities. The numerator of $D$ is symmetric in $u,v,t$ since it is three times the difference of the sums of the squared indices in $N!$ and $u!v!t!$. Consequently
$$
 \frac{15}{2}\le D\le\min(t+u,u+v),\qquad
 D\le m_0+\frac{uv(A+1)}{N^2},\qquad m_0=\min(t,A).                             \tag{6}
$$
Indeed for $n=N-\max(u,v,t)$ we have $8\le n\le 2N/3$ and $D\ge n(1-n/N)\ge8(1-8/N)$. For the upper bounds use $tA(N+1)/N^2\le m_0$ and $uv(A+1)/N^2\le u$, and reorder the factors for the other pair.

Normalize $J$ by the dimension of $[N]P$. The resulting function is
$$
     \widehat{[N]P}-\beta\widehat B,\qquad
     \beta=\frac{v A}{H N d}\le\frac13,
$$
since $3v=3(u+d)\le d(u+t+1)$. For $c_j(J)$ the sign is that of
$$
 I=N^3D^{3/2}\int_0^{\pi/2}\sin^2\theta\,
    \frac{\operatorname{sinc}((j+1)\theta)}{\operatorname{sinc}\theta}
      \big(\widehat{[N]P}-\beta\widehat B\big)\,d\theta .                       \tag{7}
$$
This follows from the difference of the cosine coefficients at $j,j+2$ by symmetry and the parity condition. The sinc ratio has absolute value at most one, by the geometric sum.

On $0\le\theta\le\pi/N$ put $s=N\theta$, $w=s\sqrt D$. We have
$$
 \widehat{[N]P}=
 \frac{\operatorname{sinc}s}{\operatorname{sinc}\theta}
 \frac{\operatorname{sinc}(d\theta)}{\operatorname{sinc}(A\theta)}
 F_{t,N} F_{u,A}.
$$
The integrand for this term is nonnegative throughout that interval. The second ratio is at least one. For $w\le4$ we have $s\le4/\sqrt{15/2}<\pi/2$, and
$$
                    F_{t,N} F_{u,A}\ge e^{-5w^2/24}.
$$
Indeed $1/x-\cot x\le5x/12$ on $(0,\pi/2]$. The function $(5x^2-12)\sin x+12x\cos x$ is nonnegative at both endpoints and has derivative $x\sin x(5x\cot x-2)$ which changes sign once, from positive to negative. Integrate the bound on the negative logarithmic derivative over each sinc ratio in
$$
       F_{r,M}=\prod_{i=1}^r
            \frac{\operatorname{sinc}((M-r+i)\theta)}{\operatorname{sinc}(i\theta)}.
$$
The sum of the differences of squared arguments is $D N^2\theta^2=w^2$. The two denominator factors $\operatorname{sinc}\theta$ in (7) and the string cancel against $\sin^2\theta$. Both numerator sinc factors at $j+1$ and $N$ are at least $1-w^2/45$. Thus the positive contribution is greater than
$$
           \int_0^4 w^2(1-w^2/45)^2e^{-5w^2/24}\,dw>13/4,                     \tag{8}
$$
using the Taylor polynomial through degree 15 in $5w^2/24$ for the last lower bound.

On the same principal interval use $1/x-\cot x\ge x/3$ through $0<x<\pi$, by $\sin x-x\cos x=\int_0^x y\sin y\,dy$ and the chord bound. The Gaussian product $B$ has corresponding sum of squares parameter
$$
                 D_B=D+(v^2-H^2)/N^2\ge D-1
$$
by $B=T[v]/[H]$. It follows from its product expression that $0\le\widehat B\le e^{-D_B s^2/6}$. Its cost including the dimension ratio is at most
$$
 \frac13\int_0^\infty w^2e^{-(13/15)w^2/6}\,dw
 =\frac{\sqrt\pi\,6^{3/2}}{12}\left(\frac{15}{13}\right)^{3/2}<27/10 .         \tag{9}
$$

## 4. Bounds for the outer interval

We show that the two contributions to (7) from $\theta\ge\pi/N$ have absolute values below $1/4$ and $1/10$ respectively. For clarity, write
$$
 \begin{gathered}
  \mathcal T(f,M)=M^3\int_{\pi/M}^{\pi/2}\sin^2\theta\,|f(\theta)|\,d\theta,\\
  L=A-2,\quad W=L+1,\quad \delta=W/N,\qquad
  Z_i=G(i,L-i)-G(i-1,L-i+1),\quad Q_i=\widehat{Z_i}\quad(1\le i<W/2).
 \end{gathered}
$$
We use the following [Fourier bounds, Lemma 4 and Section 4 of the long-string proof](../long-strings/Proof.md#3-fourier-bounds-away-from-the-origin),
$$
 \begin{aligned}
 r^{3/2}\mathcal T(F_{r,M},M)&<
 \begin{cases}
 3 & 5\le r\le8,\\
 1/30 & 9\le r\le M/2
 \end{cases}
 && (M\ge258),\\
 (1+i/5)^{3/2}|Q_i|&\le1 && (W\ge260,\ \theta\ge\pi/W),\\
 i^{3/2}\mathcal T(Q_i,W)&<3/20 && (W\ge260,\ i\ge8),\\
 0\le Q_i&\le e^{-i(W-i)(W-1)\theta^2/6} && (0\le\theta\le\pi/W).
 \end{aligned}                                                               \tag{10}
$$
For all our $W$, $|Q_i|\le1$ by nonnegative weights. In fact $[W/2] Z_i=[W/2-i]G(i,W-i)$, so weight subtraction on the left gives $w_r(Z_i)\ge w_{r+W}(Z_i)$ for $r\ge0$. Also $|\widehat{[N]}|\le1/4$ on $\theta\ge\pi/N$ by the [geometric sum estimate](../long-strings/Proof.md#permutation-expansion).

**The subtracted term.** Write $r=\min(H,v-1)$, so $\widehat B=F_{r,N}F_{u,H-1}$. By (6), $D\le 2r$. If $r\ge9$, the bound is $2^{3/2}/90$. Otherwise $r=v-1$ is between 6 and 8, and $\beta\le9/(3\cdot262)$ since $H=N-v+1$. The bound here is $3\cdot2^{3/2}\cdot9/(3\cdot262)$. Both are less than $1/10$.

**The first term, large indices.** Since $S=Z_u+Z_{u-1}$, $\widehat P$ is a convex combination of $F_{m_0,N}Q_i$ for $i=u-1,u$. We treat each separately.

Suppose $m_0\ge9$. For $W\ge260$, (6) gives
$$
       D/m_0\le 1+u\delta^2/m_0\le1+i\delta^2/5,
$$
where $v(A+1)\le W^2$. Thus $(D/m_0)^{3/2}|Q_i|\le1$ on the outer interval. Indeed use (10) directly above $\pi/W$. Between $\pi/N$ and $\pi/W$ the exponential there gives at most $\exp(-49i\delta^2\pi^2/600)$, which absorbs $\exp(3i\delta^2/10)$. This gives a bound $1/120$ for the scaled contribution by (10). For $W<260$ we have $A\le260$ and $m_0\ge10$. Since $uv(A+1)/N^2\le A/4$, $D/m_0\le15/2$. The resulting bound is $(15/2)^{3/2}/120<1/4$.

If $m_0\le8$, then $m_0=t$ and $\delta\ge29/30$. Suppose $u\ge9$. Then $i\ge8$, $D\le i+9$. From $\pi/N$ to $\pi/W$, (10) gives
$$
             D^{3/2}|Q_i|\le(i+9)^{3/2}e^{-37i/50}<1/4
$$
by the value at eight and monotone decrease. Hence the scaled contribution here is at most $(30\pi/29)^2(\pi/29)/16<2/25$, using $|\widehat{[N]}|\le1/4$ and $|F_{t,N}|\le1$. From $\pi/W$ on it is bounded by
$$
           \frac{3}{80}(30/29)^3(17/8)^{3/2}<3/20 .
$$
This again gives less than $1/4$ in total.

**The first term, both indices small.** It remains to check $4\le u,t\le8$. We give details of the 50 rational bounds, including how they apply for unbounded $N$. Use
$$
        Q_i=\frac{(W-i)F_{i,L}-iF_{i-1,L}}{W-2i}.
$$
For $b_1=i,i-1$ bound $\mathcal T(\widehat{[N]} F_{t,N} F_{b_1,L},N)$ by the permutation expansion [used to prove (10)](../long-strings/Proof.md#permutation-expansion). Write $\Delta_M(\theta)=|\sin(M\theta)/(M\sin\theta)|$. For each permutation contributing to $F_{r,M}$ include the factor
$$
    R(r,M)M^{m-k},\qquad R(r,M)=\frac{M^r}{M(M-1)\cdots(M-r+1)},
$$
where $k$ is the number of nonfixed letters and $m$ the number of cycles on them. Each cycle of length $c$, including singletons, also contributes $\Delta_M(c\theta)$. This bound follows by expanding the indicator of distinct samples as the signed sum of permutations preserving the sample. The counts of permutations on $k$ letters with $m$ cycles and no fixed points are the numbers $D_{k,m}$ computed in [tails.py](../long-strings/tails.py).

With $f,g$ fixed letters in the two permutations respectively, set $h=f+g+1$ (including the string), $k=t-f+b_1-g$, and let $m$ now count all the longer cycles. The multiplicity for a split $m=m_1+m_2$ is
$$
        \binom tf\binom{b_1}g D_{t-f,m_1}D_{b_1-g,m_2}.
$$
Use $R(t,L)R(b_1,L)L^{m-k}$ for the prefactor. Bound the singletons by $(N/L)^g(N\sin\theta)^{-h}$. For $h\ge3$ discard all longer factors. After scaling, the bound for the integral besides the prefactor is
$$
 (N/L)^g H_h,\qquad H_h=N^{3-h}\int_{\pi/N}^{\pi/2}\csc^{h-2}\theta\,d\theta .
$$
Use the [integration by parts bounds](../long-strings/Proof.md#integral-estimates-for-the-individual-terms)
$$
 H_2\le \pi N/2,\quad H_3\le\log N,\quad
 H_h\le\frac{(50/157)^{h-3}+(h-4)H_{h-2}/N^2}{h-3}\quad(h\ge4).
$$

For $h=1,2$ keep one longer factor if $m=1$, or two if $m\ge2$. The integrals of $\Delta_M(c\theta)$ and its square on $[0,\pi/2]$ are respectively at most $\pi(1+\log M)/(2M)$ and $\pi/(2M)$ by periodicity and the geometric sum. Apply Cauchy–Schwarz when keeping two. Using $\sin^{2-h}\theta\le1$ gives the bound besides the prefactor
$$
           (N/L)^{g+1}\frac{\pi N^{2-h}}{2}
                 \begin{cases}1+\log N & m=1,\\1&m\ge2.\end{cases}
$$
All resulting bounds can be taken at $N=270$. In fact $R(r,L)$ and $N/L$ decrease, $k-m\ge3-h$ for $h\le2$, and any logarithm is accompanied by at least one inverse power after extracting factors $N/L$. For $h=3$ we have $k>0$. For $h\ge4$ the same assertion follows within the recursion. The two absolute coefficients in $Q_i$ also decrease. Thus [the calculation](bounds.py) with $D\le t+u$ gives a bound below $1/25$ for each choice of $t,u,i$.

Combining (8)–(10) and the mixed estimates gives
$$
                         I>13/4-27/10-1/4-1/10=1/5.
$$
This proves strict positivity on the supported parity for all $j<N$ when $N\ge270$.

## 5. Exact verification below 270

For $15\le N<270$ take $q=z^{-2}$ and use the polynomial in $q$ obtained by stripping off the leading power of $z$. Write $T(q)$ for the resulting multinomial. By the ratios in Section 1, for $0\le j<N$ of supported parity the required multiplicity is the coefficient at $i=(D_0-j)/2$ of
$$
     T(q)\left(
        \frac{(1-q^N)(1-q^d)}{1-q^A}
          -q^t\frac{(1-q)(1-q^v)}{1-q^H}\right).                             \tag{11}
$$
The factor $1-q$ from multiplicity extraction cancels the denominator from the long string. The power $q^t$ compensates for the two different leading weights.

[finite.cpp](finite.cpp) first builds $G(t,A)$ by increasing $t$ at fixed $N$. It next multiplies by $G(u,v)$ by increasing $u$ at fixed $A$. For a step with ratio $(1-q^\alpha)/(1-q^\gamma)$ the array update from $X$ to $Y$ is
$$
                      Y_i=X_i+Y_{i-\gamma}-X_{i-\alpha}
$$
with zero outside the range, followed by reflection about the midpoint. All arrays in these two recurrences are reciprocal Gaussian products. Compute $F=T(q)/(1-q^A)$ and $G=T(q)/(1-q^H)$ by forward addition through $\lfloor D_0/2\rfloor$. At $k=i-t$ compare
$$
       F_i+F_{i-N-d}+G_{k-1}+G_{k-v}
       \quad\text{with}\quad
       F_{i-N}+F_{i-d}+G_k+G_{k-v-1}.
$$
Their difference is (11).

To justify the integer sizes, all coefficients of each Gaussian product are bounded by its dimension, at most $3^N$. There are fewer than $2^{15}$ terms in each forward sum since $tA+uv\le N^2/3$ and $t+d-1<N$. Both sides of the comparison are less than $2^{17}3^N<2^{17+8N/5}$ using $3^5<2^8$. All recurrences may therefore use modular arithmetic with $64\lceil(17+8N/5)/64\rceil$ bits. The two sides in the comparison are their exact nonnegative representatives. The program uses unsigned words with a double-width accumulator for carry and complement subtraction.

The [output](finite.txt) gives strictly positive coefficients for all 72,762,880 tested indices in 707,264 triples. [finite.py](finite.py) independently counts the required indices by enumerating $t,u,v$, and [verify.py](verify.py) checks selected digests by direct Gaussian products. This completes (2) and both theorems.
