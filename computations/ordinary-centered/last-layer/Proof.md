# A reduction to adjacent equal leading rows for threes followed by twos

Research draft, 28 December 2026. Work over the complex numbers. This proposed proof uses exact finite checks. Independent review and formal verification are pending.

## 1. Ordinary comparison

Take
$$
   \lambda=(A,B,3^\ell,2^w)\vdash ab,\qquad
   1\le a\le b,\quad A\ge B\ge3,\quad \ell\ge1,\quad w\ge3 .
$$
Put $M=\ell+w+2$, $X=a-M$, $Y=b-M$, $t=w-2$. We compare
$$
                      [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].                \tag{1}
$$

**Theorem 1.** The comparison (1) holds except possibly when all the following conditions hold.
$$
          b=a+1,\qquad A=B,\qquad \ell\ \text{even},\qquad
                   w\ge7,\qquad 2\le X\le t .
$$
In particular the gap may be arbitrary at unequal leading parts, or at $w\le6$. The cases $w=1,2$ are in [the one-two case](../end-twos/Proof.md#1-results) and [the first-site comparison](../first-site/Proof.md#1-the-ordinary-comparison). Section 6 gives a shorter test even within the exceptions. The unrestricted conjecture remains open here.

The proof removes a term from the [first-site test](../first-site/Proof.md#1-the-ordinary-comparison) for every $w$. Write
$$
       U_j=\operatorname{Sym}^j\mathbb C^2,\quad [j+1]=U_j,\quad
       G(m,p)=\operatorname{Sym}^p U_m,\quad E_j^m=G(j,m-j).
$$
Negative arguments of $G$ give zero. Denote by $\mu_u$ the multiplicity of $U_u$, and by $F\succeq0$ genuineness, or equivalently nonnegativity of all $\mu_u$.

Take $1\le X<Y$ and $D=X+Y$ odd since the earlier results suffice otherwise. In [formula (3) of the first-site calculation](../first-site/Proof.md#1-the-ordinary-comparison), set $n=M-t=\ell+4\ge5$. The term at $i=t$ is $W T_t$ with
$$
 \begin{split}
 W={}&G(n-2,t+2)G(n,D+t)-[n+t][t+2]G(n,D-1)\\
     &\hspace{38mm}+[t+3][t+1]G(n,D-2),\\
 T_i={}&E_{X+i}^D-E_{X-i}^D .
 \end{split}                                                                  \tag{2}
$$
Indeed only $j=w,1,0$ contribute there. The character $W$ is genuine by the [section-space argument](../first-site/Proof.md#5-the-first-t-terms). Its weight parity is $n\bmod 2$. Our main assertion is
$$
                                   W T_t\succeq0 .                              \tag{3}
$$

All terms at $i>t$ are settled by [the hook comparison](../first-site/Proof.md#1-the-ordinary-comparison). Consequently (3) proves the claim at $w=3$. It also finishes odd $\ell$ at every $w$ since the only exception there was at $X=t$, gap one, coming from this term. We handle the remaining terms at even $\ell$ in Section 6.

## 2. Central differences

For a character $P$ in weight variable $z$ put
$$
               c_h=z^h+z^{-h},\qquad B_h(P)=\mu_0(c_hP)
                  =2[z^h]P-[z^{h-2}]P-[z^{h+2}]P.
$$
Thus $B_0=2\mu_0,\ B_1=\mu_1$ and $B_h=\mu_h-\mu_{h-2}$ for $h\ge2$. In particular
$$
                     B_h(PQ)=\sum_u ([z^u]Q)B_{h-u}(P).                       \tag{4}
$$
The following estimates are for the supported parity. Put
$$
  p=D+t,\quad k=t+2,\quad N=n+p,\quad N'=n+D-1,\quad
  V=np(N+1),\quad F=G(n-2,k),\quad
  K=\frac{\dim F\,\binom Nn}{V^{3/2}} .
$$

**Lemma 2.** Suppose $t\ge1,\ n\ge5$ and $D\ge2t+1$ odd. Then
$$
                          B_h(W)\ge0\qquad(2\le h\le2t+4).                    \tag{5}
$$
If $n\ge9,\ D\ge11,\ N'\ge111$, then
$$
  B_h(W)\ge K/2\quad(16h^2\le V),\qquad |B_h(W)|\le40K\quad(h\ge0).           \tag{6}
$$
For $D\le9,\ n\ge220,\ t=1$ one may extend the range in (5) through $(D^2-1)/4+2$.

The proof occupies Sections 3–5. First we explain how to use these estimates.

### The exterior factor

If $X<t$, then (3) follows at once. Otherwise $D\ge2t+1$. At $X=t$ use $T_t\succeq U_{2t}-1$ by multiplication with powers of a quadratic invariant. Now $U_{2t}-1=c_{t+1}[t]$, and $c_{t+1}W$ is genuine by (5) and the [shift criterion](../folded-products/Proof.md#2-the-shift-test), using monotonicity through $2t$.

Take $X>t$. We will use that $[2]T_t$ is genuine. At $D\le43$ see [the calculation](small.py), at $D\ge45$ use [the exterior classification and its Lemma 4](../exterior-drops/Proof.md#3-the-exterior-differences). In the latter range, whenever $T_t$ has a loss it consists of a genuine remainder and a piece
$$
                     Q_R=U_{R-2}-U_R+U_{R+2},\qquad R\ge2\text{ even}.
$$
Clebsch–Gordan gives $U_e Q_R\succeq0$ at $e\ge1$ unless $e=R$, when the only loss is a scalar. At $t\ge2$ one has $R\le2t+2$ whenever this occurs, and the same bound holds at $t=1$ for gaps at least three.

If the multiplicities of $W$ are nondecreasing in steps of two through $H+2$, we may pair all copies of $U_e$ at $e\le H$ with copies at $e+2$. Work up from the bottom, pairing only copies still unused. Each pair is $[2]U_{e+1}$, so its product with $T_t$ is genuine. It therefore suffices that $U_eT_t$ be genuine at $e>H$. With $H=2t+2$ this proves (3) for the stated large-$D$ cases. For $D\le43$ and $t\ge2$, [the same check](small.py) verifies the last condition. It also verifies nonnegative weights of $T_t$. The calculation uses
$$
    \mu_{d+e-2j}(U_eT_t)=f_j-f_{j-e-1},\qquad
       T_t=z^d\sum_{j=0}^d f_j z^{-2j}
$$
at nonnegative outputs and with missing coefficients zero. Thus only $e<d$ need testing.

### The first exterior difference

It remains to treat $t=1$. When $D\le43$, at $e\ge4$ any loss in $U_e T_1$ is scalar by the short check. Pair through $H=2$ by (5), so it suffices to test the scalar of the entire product at even $n$. The [finite calculation](small.py) does so for $D\le9,\ n<220$ and for $11\le D\le43$ when $N'<111$ or $16((D^2-1)/4+2)^2>V$. In the remaining range Lemma 2 permits pairing through $(D^2-1)/4\ge d$, which suffices.

For $D=2s-1\ge45$ only gap one remains. The exceptional weight is $R=s(s-1)-2$. By the same pairing argument, we need check only the scalar when $n$ is even. For $n\le8$ the top of $W$ is at most $n(D+1)+3(n-2)<R$. For $N'<111$ the scalar is [checked directly](small.py).

Suppose then $n\ge9,\ N'\ge111$. Here $16s^2\le V$ since $p=D+1=2s$. By (6) every even-indexed multiplicity of $W$ through $s$ is at least $K/4$, whereas $\mu_R(W)\le20(R+1)K$. To compensate the loss, use the [identity for adjacent exterior powers](../long-strings/Proof.md#1-the-comparison-for-long-strings)
$$
                              [s]T_1=G(s-1,s+1).
$$
At output $0$ for odd $s$ or $1$ for even $s$ the multiplicity on the right is the sum of the multiplicities of $T_1$ at even indices among $s-2,s-1,s$. It exceeds $100s^2$. For $23\le s\le54$ this is [checked](small.py). For $s\ge55$ the unmultiplied Gaussian estimate in Section 3 gives a lower bound
$$
          \frac{\binom{2s}{s-1}}{((s-1)(s+1)(2s+1))^{3/2}}
                          \ \ge\ \frac{4^s}{36s^6}>100s^2
$$
by the middle binomial bound. These contributions more than cover $\mu_R(W)$. This proves (3) subject to Lemma 2.

## 3. Both Gaussian indices large

We prove (6), which gives (5) in its range. The ingredients are the principal interval estimates and the outer bound from [the shift theorem, Section 3](../folded-products/Proof.md#3-both-gaussian-indices-at-least-nine). The constants in this section are checked using [rational arithmetic](estimates.py).

Write $G=G(n,p)$ with $\min(n,p)=m\ge9$, $N=n+p\ge110$, $V=np(N+1)$. For a character $P$ of positive dimension use the normalization $\phi_P(\theta)=P(e^{\mathrm i\theta})/\dim P$. If $P$ has a single weight parity and $h$ has that parity, Fourier inversion gives
$$
 \frac{B_h(P)}{\dim P}
         =\frac8\pi\int_0^{\pi/2}\sin^2\theta\cos(h\theta)\phi_P(\theta)\,d\theta .
                                                                            \tag{7}
$$
On $0\le\theta\le\pi/N$ we have
$$
 \phi_G=\prod_{i=1}^m
         \frac{\operatorname{sinc}((N-m+i)\theta)}{\operatorname{sinc}(i\theta)},
 \qquad 0\le\phi_G\le e^{-V\theta^2/6}.
$$
Here $\operatorname{sinc}x=\sin(x)/x$, with the value one at zero. On the remaining interval the [outer estimate (7)](../folded-products/Proof.md#32-the-outer-interval) gives
$$
        V^{3/2}\int_{\pi/N}^{\pi/2}\sin^2\theta\,|\phi_G|\,d\theta
                \le (1+1/N)^{3/2}/3<0.34
$$
since $V\le mN(N+1)$. Using $|\phi_Q|\le1$ for any nonzero genuine character $Q$, the absolute value of the integral in (7) for $GQ$ is at most $6.9/V^{3/2}$. Indeed $\int_0^\infty y^2e^{-y^2/6}dy<6.52$.

### A lower bound with a second Gaussian

Let $F$ be another Gaussian of upper parameter at most $N$, and let $V_0$ be the analogous product of its two indices times one plus their sum. We allow $F=1,V_0=0$. Set $w_0=V_0/V$, $S=V+V_0$ and assume $w_0\le1/2,\ 16h^2\le V$. We claim
$$
 V^{3/2}\int_0^{\pi/2}\sin^2\theta\cos(h\theta)\phi_{GF}\,d\theta
     \ \ge\ \frac{5.5-29.4/16}{(1+w_0)^{3/2}}-0.34 .                          \tag{8}
$$
First $S\ge V\ge8N^2$, since $m(N-m)\ge9(N-9)$. On $0\le y=\theta\sqrt S\le5$ every sinc argument is at most $9/5$. There
$$
              -x^2/6-x^4/120\le\log\operatorname{sinc}x\le-x^2/6.
$$
For the lower inequality compare the degree-six lower Taylor bound for sinc with the fourth Taylor polynomial for $\exp(-z)$ at $z=x^2/6+x^4/120$. The program substitutes $x^2=(9/5)^2 u/(1+u)$ and checks nonnegative coefficients after clearing denominators. The upper inequality follows from the sine product. For each Gaussian the sum of the differences of squares of paired indices is its variance parameter $V$ or $V_0$. Each numerator index $a$ is at least twice its paired denominator $b$, so $a^4\le(4/3)N^2(a^2-b^2)$. It follows that
$$
            \phi_{GF}\ \ge\ \exp(-y^2/6-y^4/720).
$$
Since $\operatorname{sinc}^2\theta\ge0.999$ on this interval, the contribution without the cosine, scaled by $S^{3/2}$, exceeds $5.5$. The script integrates the lower Taylor bound of order 21 for the exponential. On the entire principal interval $\phi_{GF}$ is nonnegative and at most $e^{-y^2/6}$. Replacing the cosine by $1-h^2\theta^2/2$ thus costs at most $29.4h^2/S$ at the same scale, since $\int_0^\infty y^4 e^{-y^2/6}\,dy<58.8$. Including the outer error gives (8). In particular (7)–(8) at $F=1$ give the unmultiplied Gaussian bound used in Section 2, even allowing the factor two at $h=0$.

### The comparison of three terms

Return to (2) with $n\ge9,D\ge11,N'\ge111$. The second Gaussian of the leading product has $V_0=(n-2)(t+2)(n+t+1)$. Thus
$$
             V_0/V\le(t+2)/(D+t)\le1/2 .
$$
The quantity $\binom{n+p}{n}/(np(n+p+1))^{3/2}$ is increasing in $p$ for $n\ge9,p\ge9$. Indeed the successive ratio is bounded below by $(1+n/(p+1))/(1+1/p)^3\ge1$.

In units of $K$ from Section 2 the absolute contributions of the second and third terms to (7), without the constant $8/\pi$, are at most $6.9\rho$ and $6.9\sigma$, where
$$
           \rho=\frac{(n+t)(t+2)}{\binom{n+t}{n-2}},\qquad
           \sigma=\frac{(t+3)(t+1)}{\binom{n+t}{n-2}} .
$$
Indeed the upper parameters of the two Gaussians there are $N'$ and $N'-1\ge110$. We have $\rho+\sigma\le1/5$ except at $(n,t)=(9,1),(10,1)$, where $\rho+\sigma\le1/3$. Both ratios decrease with $n$. For increasing $t$ their successive ratios are $(t+3)^2/((t+2)(n+t))$ and $(t+4)(t+2)/((t+1)(n+t+1))$, at most one for $n\ge9$. At the exceptional pairs $w_0\le1/10$ by $N'\ge111$. The lower bound (8) minus $6.9(\rho+\sigma)$ exceeds $\pi/16$ in both ranges. This proves the lower assertion in (6). The absolute bound follows from $(8/\pi)6.9(1+\rho+\sigma)<40$.

Finally $16(2t+4)^2\le V$. In fact $(2t+4)/(D+t)\le7/8$ by $D\ge\max(11,2t+1)$. This suffices at $n\ge13$. For $9\le n\le12$ use $D\ge99$ and the stronger ratio bound $7/10$.

## 4. A bounded first index

Suppose $5\le n\le8,\ N'\ge111$. We use a quadratic lower bound for the whole sequence of second differences. For $G=G(n,L-n)$ with $L\ge109$ and $u$ of the supported parity, take the following constants.
$$
  \begin{array}{c|rrr}
        n&a&b&c\\\hline
        5&105&90&157\\
        6&80&77&134\\
        7&78&55&93\\
        8&64&45&82
  \end{array}
$$
We claim
$$
 a-b(u/L)^2\ \le\ \frac{100L^3}{\binom Ln}B_u(G),\qquad
                 \frac{100L^3}{\binom Ln}|B_u(G)|\le c .                      \tag{9}
$$

### Verification of the constants

Here is the [integer and polynomial calculation](thin.py). Set $j=(n(L-n)+2-u)/2$ for $u\ge0$. The desired $B_u$ is the negative coefficient of $q^j$ in
$$
                  (1-q)^2 \frac{\prod_{i=0}^{n-1}(1-q^{L-i})}
                                            {\prod_{i=1}^n(1-q^i)} .
$$
For $j<0$ the coefficient vanishes and the asserted lower bound is negative. For $109\le L<1100$ check all remaining indices by the series recurrence, multiplying by one numerator factor and dividing by one denominator factor at each step.

For $L\ge1100$, use [the short Gaussian calculation](../binary-concavity/narrow.py) for the series with only $(1-q)^2$ in the numerator. Its coefficient at a nonnegative integer $j'$ equals $P(j')$ up to an error bounded by $E(j')$, where $P$ is the pole contribution at one and $E$ has nonnegative coefficients. In detail, $P$ is obtained by recursively inverting the local factors at one. The remaining poles at roots of unity have order at most $\lfloor n/2\rfloor$. Thus on any nonnegative progression modulo $\operatorname{lcm}(1,\ldots,n)$ the residual coefficient is exactly a polynomial of degree at most $\lfloor n/2\rfloor-1$. The routine interpolates on all those progressions and takes the maximum absolute coefficient at each power. Both $P$ and $E$ have degree at most $d=n-3$.

For a subset of $\{0,\ldots,n-1\}$ of cardinality $i$ and sum $s$, the argument for this coefficient is $j'=j-iL+s$ and the sign in $B_u$ is $(-1)^{i+1}$. Cover $j/L$ by the closed intervals $[r/8,(r+1)/8]$ from zero through $n/2$.

* When $8i\le r$, use the signed $P(j')$ and charge the error $E((r+1-8i)L/8+s)$.
* At $8i=r+1$ the argument is at most $s$. Charge the largest absolute coefficient through $s$ by a direct count. At $8i>r+1$ the argument is negative.

This gives upper and lower polynomial estimates. Substitute
$$
            j/L=\frac{r+(r+1)x}{8(1+x)}
$$
and clear denominators, including $(1+x)^d$ and $L^2$ for the first inequality. The coefficients at each power of $x$ in the resulting differences are polynomials in $L$ of degree at most $n+2$. The code checks their forward differences through that degree at $L=1100$. Nonnegativity implies the claims by the binomial expansion at every integer $L\ge1100$ and every real $x\ge0$, including the right endpoint by continuity.

### Using the quadratic bound

For the leading term $GF$ in (2), (4) averages (9) over the weights of $F$. Their mean is zero and their mean square is $V_0/3$, by expansion of the sinc product at zero. The same rule applies to the two brackets in the last term, with mean square $v=((t+3)^2+(t+1)^2-2)/3$. The quantity $\binom Ln/L^3$ is increasing with $L\ge n$ since $(1-1/(L+1))^3\ge1-n/(L+1)$.

Put $D_*=\max(111-n,2t+1)$, $h_*=2t+4$. It follows that
$$
 \frac{100(N')^3 B_h(W)}{\binom{N'}n\dim F}\ \ge\
      a-b\frac{h_*^2+V_0/3}{(n+D_*+t)^2}-c\rho
      +\mathbf1_{t\le3}\,\sigma\frac{D_*-1}{n+D_*-1}
                   \left(a-b\frac{h_*^2+v}{(n+D_*-2)^2}\right).              \tag{10}
$$
The first estimate $a-b(h_*^2+V_0/3)/(n+D_*+t)^2$ is positive by the same bounds as below, so the larger normalization $\binom Nn/N^3$ in that term can be replaced by $\binom{N'}n/(N')^3$. For the last term at $t\le3$ the corresponding ratio is $(D-1)(N'/(N'-1))^3/(n+D-1)\ge(D_*-1)/(n+D_*-1)$, multiplying a positive lower estimate. For $t\ge4$ we can discard the last term of (2) since $G(n,D-2)$ allows shifts through $n+D-2\ge h_*$ by [the Gaussian theorem](../folded-products/Proof.md#1-claims), using reciprocity.

The [parameter calculation](estimates.py) checks positivity of the parenthesis for $t\le3$ and a positive lower bound for (10) through $t=64$. For $t\ge65$ the fraction multiplying $b$ in the first line is at most $7/10$ by a quadratic comparison at $D_*=2t+1$. The ratio $\rho$ decreases with $t$ for $n\ge5$. Checking the resulting lower bound at 65 suffices.

## 5. The remaining ranges

### Small odd dimensions with unbounded $n$

Suppose $D\le9$ and $n\ge220$. The [polynomial calculation](rays.py) checks (5) and its extension for $t=1$. For $q=z^{-2}$ remove the top monomial in $W$ of weight $d=n(D+2t+2)-2t-4$. Compute $B_h(W)$ as the negative coefficient at $(d+2-h)/2$ after multiplication by $(1-q)^2$. The resulting signed rational functions, with the negative sign included, have the form
$$
   \epsilon q^{s n+c}\frac{\prod_{i\in I}(1-q^{n+i})}{\prod_{a\in J}(1-q^a)}.
$$
The lists before expanding the short numerator brackets are as follows. Write $[u,v]_{\mathbb Z}$ for the consecutive integer list, with repeated elements retained in unions.

| Sign | Shift | $I$ | $J$ | Additional numerator |
|---|---|---|---|---|
| $-$ | $0$ | $[-1,k-2]_{\mathbb Z}\sqcup[1,p]_{\mathbb Z}$ | $[2,k]_{\mathbb Z}\sqcup[2,p]_{\mathbb Z}$ | $1$ |
| $+$ | $(t+1)(n-2)$ | $[1,D-1]_{\mathbb Z}\sqcup\{t\}$ | $[1,D-1]_{\mathbb Z}$ | $1-q^k$ |
| $-$ | $(t+2)n-2t-3$ | $[1,D-2]_{\mathbb Z}$ | $[1,D-2]_{\mathbb Z}$ | $(1-q^{t+3})(1-q^{t+1})$ |

A subset with size $i$ and sum $u$ in $I$ gives the argument
$$
           \frac{(D+2t+2-2s-2i)n-2t-2-h-2c-2u}{2}.
$$
The slope of twice the argument is odd. The program verifies that the sign at 220 persists for larger $n$ by comparing with the slope. At nonnegative arguments the [partial fraction estimate](../first-site/Proof.md#polynomial-bounds-for-all-subsequent-coefficients) applies with the list $J$ enlarged by one part 1 to cancel the numerator of the routine. Sum the signed principal polynomials and subtract all error bounds. The program checks positive coefficients in $n-220$ after using the moments of the subset sums. The argument is used only at supported parity.

### Finite calculation

The [finite sweep](small.py) checks (5) for $D\le9,\ n<220$ and for $D\ge11,\ N'<111$. It includes the additional scalar tests specified in Section 2. To obtain the leading product start with $G(n,D)$ and multiply by $G(n-2,2)$. On increasing $t$ to its new value the two ratios are
$$
                          \frac{[n+t]}{[t+2]},\qquad
                          \frac{[n+D+t]}{[D+t]} .
$$
Use series division and reflect after the midpoint, checking each product dimension independently. The other terms are handled by the identity
$$
     (1-q)^2(1+\cdots+q^{a-1})(1+\cdots+q^{b-1})
                     =(1-q^a)(1-q^b).
$$
For scalar tests sum the second differences from $B_0/2$ upward in steps of two, giving the multiplicities of $W$. Take the dot product with those of $T_1$. The program uses unbounded integers. This completes Lemma 2 and the proof of (3).

## 6. Earlier sections

Take even $\ell$ and $1\le i<t$. Write $W_i$ for the section character in [the first-site expansion (3)](../first-site/Proof.md#1-the-ordinary-comparison). It is genuine with even weights. At $i\ge X$ we already have $W_i T_i\succeq0$ by the last-factor argument there. Hence we may take $X>i$.

### Reduction of the possible losses

At $i>1$ we use [the earlier multiplication test](../exterior-drops/Proof.md#4-applying-the-classification). Only a scalar at gap one can be lost. At $D\ge45$ it requires $i=X-1$ odd. At $D\le43$ the [list of possible pairs](../exterior-drops/layers.txt) is
$$
                 (X,i)=(4,3),(5,3),(6,3),(6,5),(7,3),(7,5)
          \quad\text{or}\quad (X,X-1)\text{ for even }8\le X\le20 .            \tag{11}
$$

For $i=1$ we have $t\ge2$ and the [line splitting (14)](../first-site/Proof.md#5-the-first-t-terms) gives
$$
                     W_1=\sum_{e=t-1}^{t+1} L_e U_e
$$
with genuine $L_e$. At $D\ge45$ and gap one, a loss requires $e=X(X+1)-2$, so in particular $2\le X\le t$ and $t\ge5$. The loss in $U_e T_1$ is a scalar covered at two by the $Q_e$ formula in Section 2. Therefore even after further genuine multiplication only a scalar can be lost, since $(U_2-U_0)U_j$ is genuine for $j\ge1$. For larger odd gaps a loss requires $X=3,\ e=2$, so $t=2$ or $3$.

At $D\le43$ use the [short list calculation](early.py) on each $U_e T_1$ as in Section 2. It verifies that every loss at $e\ge4$ is scalar and covered at two. Thus at $t\ge5$ only a scalar needs testing. Retain as exceptions for now just the gap-one cases with $t\ge5$ and $X\le t$, for (11) as well as for this line test. At gaps at least three with $21\le D\le43$ the only remaining possibility for the line test is $X=3,\ e=2,\ t=2,3$. We handle that family uniformly through all $D\ge21$ below. Every other remaining tuple $(D,t,i,X)$ comes from a finite list, still with $\ell$ unbounded.

Consequently, subject to the next two calculations, a sufficient further test in the exceptions of Theorem 1 is nonnegative **scalar** multiplicity for the sum of $W_iT_i$ over these indices.

* For $D\ge45$ use $i=X-1$ when $X$ is even, and $i=1$ if $|t-X(X+1)+2|\le1$.
* For $D\le43$ use the indices in (11) at this $X$, and include $i=1$ only if some $e\in[t-1,t+1]$ has a loss in $U_eT_1$.

Intersect both lists with $1\le i<\min(X,t)$. An empty list proves the comparison. These are sufficient tests since the terms already discarded are genuine.

### The family $X=3,\ t=2,3,\ D\ge21$

In this section use $n=M-i$, so at $i=1$ we have $M=n+1$. It suffices that $B_2(W_1),B_4(W_1)$ be nonnegative, by the pairing argument with $H=2$ and the exterior tests. In the finite range through 43 this follows for the exterior multipliers from the same direct test. Indeed the code considers every $t\ge2$ with $|t-e|\le1$ for any loss at $e>0$. All such $t$ must lie in $\{2,3\}$, so $e\le2$ and the odd multipliers are already genuine.

Take $n\ge18,\ n+D-2\ge110$. In $W_1$ the leading positive term, at $j=t+2$, is
$$
                  [t] E_{t+2}^{n+1}G(n,D+t).
$$
For $t=2$ the negative terms have total coefficient dimension
$2\binom{n+1}3+10$ after omitting their last Gaussian $G(n,D+j-2)$. For $t=3$ this total is $4\binom{n+1}4+5(n+1)$. These follow by substitution in the first-site formula. In both cases the ratio to $t\binom{n+1}{t+2}$ is at most $9/20$, by checking $n=18$ and decreasing ratios. Each omitted Gaussian meets the upper estimate of Section 3 and the normalized dimensions increase with the second index.

For the leading term apply (4) to $[t]$, so that only shifts of absolute value at most six are needed. Use (8) with second Gaussian $E_{t+2}^{n+1}$. Its variance parameter divided by $V=n(D+t)(n+D+t+1)$ is at most $(t+2)/(D+t)\le1/4$. Here $36/V\le1/100$, so the proof of (8) gives the better numerator $5.5-29.4/100$. The leading contribution suffices since
$$
                 \frac{5.5-29.4/100}{(5/4)^{3/2}}-0.34
                                      >6.9\cdot9/20 .
$$
Each other positive term contributes nonnegatively by the Gaussian shift theorem at $h=2,4$. This proves the assertion in this range.

### The remaining one-parameter calculations

The [calculation](early.py) uses $n=\ell+t+4-i$ with $\ell\ge2$ even. For the remaining fixed $(D,t,i)$ take $H$ equal to two plus the largest $e$ at which $U_e T_i$ has a loss for any of the relevant $X$. It suffices that $B_h(W_i)\ge0$ for even $2\le h\le H$, by the pairing argument and $[2]T_i\succeq0$ checked at each tuple. For the family $X=3,\ t=2,3,\ D\ge21$ take $H=4$ as above.

Here are the details for the two infinite ranges. At fixed $D$ let $L=n$ vary from $160$ onwards. In the $X=3$ family at fixed $n<18$ let $L=D$ vary from $420$ onwards. It suffices in both cases to test the polynomial bounds on the appropriate parity. Write a summand in $W_i$ as
$$
                 \epsilon P E_j^{n+i}G(n,D+j-2)
$$
where $P$ is the fixed product of the bracket and the unsigned Euler factor, $\epsilon$ includes the sign of that factor, and $j$ runs over $0,1,i+2,\ldots,t+2$. Use normalized weight polynomials in $q=z^{-2}$ with the leading power of $z$ removed. In the second range absorb $E_j^{n+i}$ into $P$ first. In either range the contribution to $B_h$ is
$$
 -\epsilon [q^{(sL+c-h)/2}]\, P(q)
           \frac{(1-q)\prod_{a\in I}(1-q^{L+a})}
                {\prod_{b\in J}(1-q^b)} .                                     \tag{12}
$$
With intervals denoting multisets of integers and $\sqcup$ retaining repetitions, the parameters are as follows.

* At $L=n$ put $p=D+j-2$, $s=j+p$, $c=j(i-j)+\deg P+2$. Use $I=[i-j+1,i]\sqcup[1,p]$ and $J=[2,j]\sqcup[2,p]$, adjoining one copy of $1$ to $J$ if $j>0$.
* At $L=D$ put $s=n$, $c=n(j-2)+\deg P+2$, $I=[j-1,n+j-2]$ and $J=[2,n]$.

These follow by cancellation in $(1-q)^2$ times the Gaussian product formula. Expand the numerator factors indexed by $I$. At a subset of size $v$ and sum $a$ and a term $q^b$ of $P$, the remaining coefficient argument is $(mL+k-h)/2$ with $m=s-2v$ and $k=c-2(a+b)$. For $m<0$ the argument is negative already at the initial $L_0$. For $m=0$ use exact series division at the constant argument, with negative indices zero. For $m>0$ apply the same partial fractions as in Section 5 to $(1-q)/\prod_{b\in J}(1-q^b)$. Take the signed polynomial from the pole at one minus the error polynomial at that argument. To allow negative arguments, subtract also the polynomial with the absolute coefficients of the principal part plus the error polynomial evaluated at
$$
                          \max(0,H-mL_0-k)/2
$$
whenever $H>mL_0+k$. This covers every possible overestimate when the actual coefficient is zero at a negative index. Group equal slopes by summing the powers of $k$ with their multiplicities. The resulting lower bound has nonnegative coefficients in $L-L_0$ in each test.

For $n<160$ at fixed $D$, and the remainder of the $X=3$ family, use direct Gaussian products as in Section 5. In the latter family we need only $D<420$ if $n<18$, and $n\le90$, $n+D-2<110$ otherwise. If the pairing test fails in a direct calculation, the program tests $W_iT_i$ itself at every even output $u$ below the degree of $T_i$. This uses the sum of $\mu_{u-v}(W_i)$ with weights $[z^v]T_i$, extending by $\mu_{-r-2}=-\mu_r$ as given by the Weyl numerator. At all larger outputs the sum is nonnegative by nonnegative weights of $T_i$.

The [output](early.txt) records 36 fixed $D$ profiles covering 54 tests, with 2,741 finite points of which 72 used direct products. The fixed $n$ calculation has 11 profiles and the remaining family has 3,569 finite points. All tests succeed. This proves Theorem 1. $\square$
