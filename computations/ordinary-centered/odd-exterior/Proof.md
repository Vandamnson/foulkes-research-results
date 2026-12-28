# Positive twists at every gap for two-column tails

Research draft, 28 December 2026. Work over the complex numbers. The proof includes finite exact computations. Independent review is pending.

## 1. The comparison

Use binary special linear characters, writing
$$
 U_j=\operatorname{Sym}^j\mathbb C^2,\qquad
 [j]=\frac{z^j-z^{-j}}{z-z^{-1}},\qquad
 [n]!=\prod_{i=1}^n[i],\qquad
 G(v,w)=\frac{[v+w]!}{[v]![w]!} .
$$
Thus $[j]=U_{j-1}$ for $j>0$ and $G(v,w)=\operatorname{Sym}^w U_v$ for $v,w\ge0$. Set $G(v,w)=0$ at a negative parameter. We write $P\succeq Q$ when $P-Q$ is genuine, meaning all irreducible multiplicities are nonnegative integers.

**Theorem 1.** Let $s\ge t+2$, $t\ge2$, $0\le x<y$. If $d=y-x\ge2$, then
$$
        D_{s,t}=G(s+x,y)G(s,x+t)-G(s+y,x)G(s,y+t)\succeq0 .                 \tag{1}
$$
In fact each summand of (5) below is genuine at odd gaps $d\ge3$. In its $i=1$ summand one may replace $G(1,t-1)$ by any $[r]$ with $r\ge2$.

The [two-column splitting](../two-column-splitting/Proof.md#1-two-results) proves the ordinary occupied-site comparison under a bound on the width of the exterior power calculation or a lower bound on the tail height. The [long-string estimate](../long-strings/Proof.md#6-the-ordinary-multiplicities) removes those restrictions for the ordinary comparison if the tail area is at least $a-2$. Here we remove the restrictions on the occupied-site part for **all** areas, including the cases with zero, one or two ones. The unpaired hook still matters.

More precisely, let $b=a+d$, $m\ge l\ge3$, $p=m+l$, $\nu=(2^l,1^{m-l})$, $H=[m-l+1]$. Write
$$
 \Delta_{m,l}=
   \sum_{\substack{A+B=ab-p\\A\ge B\ge2}}
     \big([s_{(A,B,\nu)}]h_b[h_a]-[s_{(A,B,\nu)}]h_a[h_b]\big)U_{A-B}.
$$
For $a\ge p$, write $x=a-p$, $y=b-p$, $L=x+y$, $N=p+L$. Define
$$
 C_r(a,b)=\frac{[d][a+b-r]!}{[a][b][a-r]![b-r]![r-1]!},\qquad
 S=G(x+1,y-1)-G(y+1,x-1).
$$

**Corollary 2.** For odd $d\ge3$ and $a\ge p+3$ we have
$$
 \begin{aligned}
   \Delta_{m,l}&\succeq H\,R_p(x,d),\\
   R_p(x,d)&=C_p(a,b)+[p-2]G(p-1,L+2)S\\
           &=[N]G(p-2,L+2)S-C_{p-1}(a,b).                                 \tag{2}
 \end{aligned}
$$
Consequently to prove the ordinary comparison through third part two, it would suffice to show $R_p(x,d)\succeq0$ for $p\ge6$, $x\ge3$, odd $d\ge3$. This test allows the hook to use part of the positive contribution. It depends on the area $p$ without reference to its subdivision into column heights. No assertion that the residual is always genuine is made here. The unrestricted conjecture remains open.

**Deduction from Theorem 1.** Use the [exact splitting, (1)–(2)](../two-column-splitting/Proof.md#1-two-results). For $s=m+2,\ldots,p$ and $t=p-s+2,\ldots,l$ the summands of the ordinary difference are (1) at $x=a-s$, $y=b-s$, multiplied by
$$
              G(p-s,t-p+s-2)\ \mathbf S_{(m-t,l-t)}U_t .
$$
Here $s\ge t+2$ and for $s>a$ there is only the genuine target. There is a separate hook difference $H C_p(a,b)$ for $p\le a$ by the [binary character formula](../hook-recurrence/Proof.md#1-the-binary-character).

At $s=p,t=2$ take the $i=1$ term of (5). The Schur factor is $H[m][l-1]/[2]$ by the hook-content formula. The $[2]$ in (5) cancels the denominator. By
$$
                   [m][l-1]=[p-2]+[m-1][l-2]
$$
we can reserve $H[p-2]G(p-1,L+2)S$ and the rest remains genuine by the last assertion of Theorem 1 with $r=m-1$. This proves the inequality.

For the two expansions put $Q=G(p-2,L+2)S$. Direct cancellation gives
$$
 \begin{aligned}
 S &=\frac{[d][L+1]!}{[x+1]![y+1]!},\\
 C_p+C_{p-1}&=G(p-1,L+1)S=\frac{[L+2]}{[p-1]}Q,\\
 [a][b] C_{p-1}&=[N+1][L+2]Q.                                               \tag{3}
 \end{aligned}
$$
Use $[a][b]=[x+1][y+1]+[p-1][N+1]$ in the middle identity. Since $[L+2]+[p-2][N+1]=[p-1][N]$, (2) follows.

For the sufficiency statement the diagonal is equality, and the [adjacent](../super-characters/Adjacent.md), [even](../even-gap-transfer/Proof.md) and [area at least $a-2$](../long-strings/Proof.md) comparisons are available. The empty tail and single columns give equality, and there are separate arguments for [one two](../hook-recurrence/Proof.md) and [two twos](../paired-twos/Proof.md). This leaves exactly the indicated parameters for a sufficient test.

## 2. Reduction to small Gaussian indices

The even gaps in (1) follow from [symplectic transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists). Suppose $d\ge3$ is odd. Write $L=x+y=2h-1$ and put
$$
        B_j=\bigwedge^j U_{L-1}=G(j,L-j),\qquad
        Z_j=B_j-B_{j-1}\quad(1\le j<h),\qquad W=2h .
$$
The new estimate needed here is the following.

**Lemma 3.** For $L\ge259$, $8\le j<h$, $2\le n\le4$, and
$$
                      W\le P,\qquad P+n\le 31W/20 ,
$$
one has
$$
                              G(n,P)Z_j\succeq0 .                             \tag{4}
$$

By the [common-root expansion](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference),
$$
 D_{s,t}=\sum_{i=1}^{\min(t,y)}
       G(s-i,L+t)\,G(i,t-i)
        \big(G(x+i,y-i)-G(y+i,x-i)\big).                                    \tag{5}
$$
For $i>x$ the subtraction vanishes. Otherwise set
$$
        K=x-i,\quad J=\min(x+i,y-i),\quad n=s-i,\quad P=L+t .
$$
The parenthesis is $B_J-B_K$ with $J-K=\min(2i,d)\ge2$ and $J<h$. The [finite proof for $L\le257$](../two-column-splitting/Proof.md#6-uniform-verification-through-width-257) gives the desired signs for each summand. In that proof the multiplier $[t]$ for $i=1$ is tested at every length at least two, independently of the other Gaussian, which only needs positive index and first parameter at least four in the invariant shift.

Now assume $L\ge259$. At $n\ge5$ use the [long-string theorem, Theorem 2](../long-strings/Proof.md) for every $Z_j$ in the sum from $K+1$ to $J$. At $2\le n\le4$ one has $t\le i+n-2$, hence
$$
       P+n\le L+x+2n-2\le \tfrac32 W+3\le31W/20.
$$
Thus Lemma 3 applies for $j\ge8$. For $5\le J\le7$ we use
$$
           B_5\succeq B_k\ (0\le k\le4),\qquad
           B_7\succeq B_6\succeq B_5,                                       \tag{6}
$$
proved in Section 5. This also covers a difference crossing the index seven.

For $J\le4$ the [small-index argument of the long-string proof](../long-strings/Proof.md#6-the-ordinary-multiplicities) applies without any further restriction on $K$ since $0\le K\le J-2$. In detail, $(J,K)=(2,0),(4,2)$ require $i=1$ and use the [calculations at $x=1,3$](../odd-contractions/Proof.md#5-the-hook-and-the-third-exterior-index), valid with any $[r]$, $r\ge2$, in that term. At $J=3,4$ both terms contain $B_1$. Also $B_4$ contains $B_0$, and $B_3$ contains either $B_0$ or $U_2+U_8$. In the latter case apply the [invariant shift](../two-column-splitting/Proof.md#5-two-small-shifts-of-an-invariant) to $G(n,P)$. This completes Theorem 1 subject to (4) and (6).

## 3. Reflected lengths

We prove (4) first at outputs $U_v$ with $v\ge h+10$. We use two estimates in the [long-string proof, (4) and (6)](../long-strings/Proof.md#1-the-comparison-for-long-strings). With $c_v$ denoting irreducible multiplicity,
$$
 \begin{aligned}
    c_v([E]Z_j)&\ge0 &&(E\ge h,\ v+1\ge h),\\
    c_v(Z_j)&\ge0 &&(0\le v\le2W-2).
 \end{aligned}
$$
They imply $[H]Z_j$ is genuine for $h\le H\le h+11$. Indeed for $v<h-1$ the Clebsch–Gordan rule uses indices at most $v+H-1\le2W-2$.

Let $\mu_E$ be the multiplicity of $[E]$ in $G(n,P)$. For each $1\le E<h$ with $\mu_E>0$, take $H$ to be the least integer at least $h$ congruent to $E$ modulo $r_n$, where
$$
                           r_2=2,\qquad r_3=6,\qquad r_4=12 .
$$
Set $E'=2H-E$. The partners $E'$ are distinct as $E$ varies, since $E'\equiv E\bmod 2r_n$ determines $H$ and hence $E$. We claim $\mu_{E'}\ge\mu_E$. Then pair off all short lengths by
$$
                      [E]+[E']=(z^{H-E}+z^{E-H})[H].
$$
If $Y$ is genuine then $(z^k+z^{-k})Y$ contributes nonnegatively at $U_v$ when $v\ge k$. This follows by subtracting its weights at $v,v+2$. Since $H-E\le h+10$, all the pairs work, and all unpaired lengths are at least $h$.

To check the claim, at $n=2$ the lengths are $2P+1,2P-3,\ldots$ while positive, each with multiplicity one. The partner has the same residue modulo four and is at most $P+1$.

At $n=3,4$ let $f_n(k)$ count partitions of $k$ into parts $2,\dots,n$, zero at negative indices. At supported parity put $k=(nP-E+1)/2$. Only one factor of the Gaussian numerator can be used at a time through the center, so
$$
                       \mu_E=f_n(k)-\sum_{i=1}^n f_n(k-P-i).                 \tag{7}
$$
The following identities follow from the generating functions $\prod_{i=2}^n(1-q^i)^{-1}$,
$$
 \begin{aligned}
 f_3(k)-f_3(k-6)&=1\quad(k\ge2),\qquad |f_3(k)-k/6|\le1\quad(k\ge0),\\
 f_4(k)-f_4(k-12)&=(k-3(k\bmod 2))/2\quad(k\ge12).
 \end{aligned}
$$
For example, multiplication by $1-q^{12}$ in the last case gives $(1+q^3+q^6+q^9)/((1-q^2)(1-q^4))$. The coefficient is the sum of the counts for parts two and four at two indices differing by six, giving the stated formula.

At $n=3$, advancing $E$ by 12 while the new length is at most $P+1$ increases $\mu_E$ by two, since before the step $k\ge P+6$. If $E'>P+1$, then $E'\le P+9$ and $E\le10$. The old multiplicity is at most $(E+5)/6+4$ by (7). The new one is at least $(P-4)/6-1$, since the new $k$ lies between $P-4$ and $P$. This suffices as $P\ge260$.

At $n=4$ advance $E$ by 24 up to $E'\le P+21$. We have $k\ge3P/2-10$, so all the arguments before a step are at least 12. The change in (7) is at least
$$
                -k/2+2(k-P)-5-6=3k/2-2P-11
                              \ge P/4-26>0 .
$$
This proves the partner claim and the long-output case.

## 4. Small outputs

Take $0\le v<h+10$ of supported parity. Write $N'=P+n$ and evaluate at $z=e^{\mathrm i\theta}$. Let $F_{n,N'}=G(n,P)/\binom{N'}n$ and $Q_j=Z_j/\dim Z_j$, with dimension obtained at $z=1$. We use [the Fourier estimates, (11) and (14)](../long-strings/Proof.md#3-fourier-bounds-away-from-the-origin). The required sign is that of
$$
 \int_0^{\pi/2}
   \sin^2\theta\ \frac{\operatorname{sinc}((v+1)\theta)}
                         {\operatorname{sinc}\theta}
                 F_{n,N'} Q_j\, d\theta ,
 \qquad \operatorname{sinc}(t)=\sin(t)/t .
$$
At zero take the continuous value. The sinc ratio and $F_{n,N'}$ have absolute value at most one, by the geometric sum and the weight character respectively. Multiply the integral by $W^3 j^{3/2}$ and put $u=W\sqrt j\,\theta$.

On $0\le\theta\le\pi/N'$ all factors are nonnegative since $v+1\le 11W/20$ and $W\le N'$. On $0\le u\le5/2$ the normalized Gaussian products give
$$
     F_{n,N'} Q_j\ \ge\
               (1-u^2/48)^8(1-5u^2/96)^4 .
$$
Indeed the $j$ numerator sinc factors of $F_{j,W}$ give at least $(1-u^2/(6j))^j$ and $Q_j\ge F_{j,W}$ on this interval. Use monotonicity of $(1-a/j)^j$ and $j\ge8$. The other $n\le4$ factors have squared arguments at most $(31/20)^2u^2/j\le5u^2/16$. All denominator sinc factors are positive and at most one. The kernel with the scaling and differential becomes $u^2\operatorname{sinc}(\theta)\operatorname{sinc}((v+1)\theta)\,du$, at least $9u^2\,du/10$ here by the quadratic lower bound for sinc. Thus this contribution exceeds one by [polynomial integration](intervals.py).

From $\pi/N'$ to $\pi/W$ use the [exponential estimate on $Q_j$](../long-strings/Proof.md#4-the-principal-arcs), namely
$$
           0\le Q_j\le e^{-c u^2/6},\quad
           c=\begin{cases}9/10&j\le24,\\49/100&j\ge25.\end{cases}
$$
Indeed $(1-j/W)(1-1/W)\ge c$ since $W\ge260$ and $j<W/2$. Here $u>2\sqrt j$. With $a'=c/6$ the possible loss is bounded by
$$
 \int_b^\infty u^2 e^{-a'u^2}\,du
 \le e^{-a'b^2}\left(\frac{b}{2a'}+\frac1{4(a')^2 b}\right)<1/4 ,
$$
using $b=141/25$ through $j=24$ and $b=10$ thereafter. Integrate by parts and bound the remaining Gaussian tail by inserting $u/b$. The [rational checks](intervals.txt) use the first 18 terms of the positive exponential series in the denominator. Beyond $\pi/W$ the scaled loss is below $3/20$ by the cited bound (11) for $j\ge8$. Thus the full sign is positive. This proves Lemma 3.

## 5. The first seven exterior powers

For (6) the needed pairs $(n,k)$ with $B_n\succeq B_k$ are
$$
                           (5,2),(5,3),(5,4),(6,5),(7,6).
$$
Indeed $B_4$ contains $B_0$ and $B_3$ contains $B_1$ in this range, as recalled in Section 2. We give the details making [shells.py](shells.py) a finite certificate for the unbounded range.

Write $T_n=n(n+1)/2$. At $U_{2r}$ for $0\le r\le kh-T_k$ compute the multiplicity of $B_n$ by the ordinary Gaussian product. The first difference cancels the factor for parts of size one. A subset $S\subseteq\{1,\ldots,n\}$ of size $i$ in the numerator then contributes
$$
           (-1)^i f_n\big((n-2i)h-r-T_n+i(n+1)-\sum_{t\in S}t\big),          \tag{8}
$$
where $f_n$ is the coefficient sequence used in (7), now for $2\le n\le7$. The same formula with $k$ gives the subtracted character. Write
$$
                   r=q h+u,\qquad h=u+v,\qquad 0\le u<h .
$$
Then $0\le q<k$ and $v\ge v_0$, where $v_0=T_k$ for $q=k-1$ and $v_0=1$ otherwise. Use $m=n-2i-q$ and $b=-T_n+i(n+1)-\sum_{t\in S}t<0$. The index in (8) is $a=(m-1)u+mv+b$. For $m\le0$ it is negative. For $m>0$ it is at least $(m-1)130+v_0+b>1-T_n$, the last inequality checked for every retained subset.

The reciprocal $\prod_{t=2}^n(1-z^t)^{-1}$ has a pole of order $n-1$ at one. Write the corresponding polynomial in the coefficient index as $P_n(a)$, of degree $n-2$. The other poles have orders at most $\lfloor n/2\rfloor$, hence contribute a polynomial of degree at most $\lfloor n/2\rfloor-1$ on each residue modulo $\operatorname{lcm}(1,\ldots,n)$. The full continued formula is zero for $1-T_n<a<0$. In fact in the expansion at infinity the coefficient of $z^a$ for $a<0$ of a partial fraction $(1-\alpha z)^{-j}$ is minus the continuation $\alpha^a\binom{a+j-1}{j-1}$. The reciprocal is $O(z^{1-T_n})$ there.

The script computes $P_n$ by expansion about one and the residue polynomials by interpolation, with one additional value on each residue as a check. Let $D_n$ have coefficients equal to the maxima of the absolute coefficients over the latter polynomials. For a sign $\epsilon$ including the subtraction of $B_k$ when applicable, use
$$
      \epsilon f_n(a)\ \ge\
       \epsilon P_n(a)-D_n\big((m-1)u+mv-b\big).
$$
The argument of $D_n$ bounds $|a|$. Summing these lower bounds gives a polynomial of total degree at most $n-2$. For each $q$ the script checks all mixed forward differences through that degree at
$$
                    (0,130),\qquad (130-v_0,v_0).
$$
All are nonnegative. The bivariate binomial expansion proves positivity for all nonnegative integer increments from either point. The remaining $130\le h<260$ are covered by exact Gaussian products. The multiplicities with $r>kh-T_k$ require no test since $B_k$ has no such weights. This proves (6) and completes Theorem 1. $\square$
