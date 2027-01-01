# When the lower rows vary enough

Use the [main notation](Proof.md) with $E$ here denoting the chosen
scalar cap $e$ and $q\le a-1$. Suppose along a sequence
$$
  a\to\infty,\quad 0\le E=o(a),\quad a/4\le K,\quad
  2(K+1)\le aE,\qquad
  \#\{i\le a-2: \nu_i\le(1-\eta)a\}=o(a)
$$
for every fixed $0<\eta<1$, padding by zeros. Set
$$
        M=\frac1a\min_{z\in\mathbb R}\sum_{i=1}^{a-2}|\nu_i-z| .
$$
There is an absolute $C$ such that when $M\ge C\log a$ one has
eventually
$$
   \langle R_{K+1}^{\le E}(a),W_a\rangle_a
    \ge (K+2)\langle U_N\otimes P_K(N),W_N\rangle_N,\qquad N=a-1 .
   \tag{1}
$$
There is no lower bound on the growth of $E$ in this assertion.
The input here is [the relative flag estimate (1)](../balanced-flags/Relative.md)
with the [normalizations in Flow](../balanced-flags/Flow.md).

## 1. The trace of a permutation

Let $j=N$ or $a$, $n=j-1$, and $D_j=\dim W_j$.
Use $\nu$ padded to length $n$, with
$$
      R=\sum_{i<l\le n}(\nu_i-\nu_l),\qquad
      R\ge\frac n2\sum_{i=1}^n|\nu_i-\bar\nu|\ge naM/2
$$
by averaging the triangle inequality, where $\bar\nu$ is the mean.

The width is at most $a$. We give an explicit version of the
[relative flag estimate](../balanced-flags/Relative.md), using the
[real flag integral](../balanced-flags/Flow.md#2-the-real-flag).
If $\pi\in\mathfrak S_j$ moves $u$ letters, its matrix $T$ on $V_j$
has trace $n-u$. Thus $n-(n-u)^2/n\ge3u/4$ for $n\ge4$ since
$u\le n+1$. For $U$ Haar on $\mathrm{SU}(n)$ and $P_h$ the fixed
projection on the first $h$ coordinates put
$$
  F=\frac12\sum_{h<n}(\nu_h-\nu_{h+1})
               \|(1-P_h)U^*TU P_h\|_{\rm HS}^2.
$$
The flag integral gives
$$
   \frac{|\operatorname{tr}_{W_j}\pi|}{D_j}\le\mathbb E e^{-F},
   \qquad \mathbb E F=\frac{R(n-|\operatorname{tr}T|^2/n)}{2(n^2-1)}
                        \ge\frac{3a M u}{16n}.
$$
Indeed conjugation by a Haar special unitary has the same law as
unitary conjugation. The normalized trace is the mean of the
product of the leading principal minors of $U^*TU$ raised to the
successive row differences, by averaging the rank-one projector
of the unit highest wedge tensor. Applying $\log x\le x-1$ to squared
singular values bounds its modulus pointwise by $e^{-F}$. The mean
follows by summing the expected squared absolute values of the
off-diagonal entries, each equal to
$(n-|\operatorname{tr}T|^2/n)/(n^2-1)$ as calculated in the flag integral.

Differentiating $U^*TU$ in a Hilbert--Schmidt unit tangent direction
costs at most two in that norm. Cauchy--Schwarz therefore gives
$|\nabla F|^2\le8a F$. Use the logarithmic Sobolev inequality with
constant $2/n$ for $\mathrm{SU}(n)$ from
[Meckes, equation (5.2) and Theorem 5.16](https://case.edu/artsci/math/mwmeckes/elizabeth/Haar_book.pdf#page=159)
on $\exp(-tF/2)$. For $G(t)=-\log\mathbb E e^{-tF}$ it reads
$$
         G(t)-tG'(t)\le (8a/n)t^2 G'(t).
$$
Thus $(1+8at/n)G(t)/t$ increases for $t>0$ from $\mathbb E F$.
At $t=1$ this yields $G(1)\ge\mathbb E F/(1+8a/n)\ge M u/48$.
Hence
$$
     |\operatorname{tr}_{W_j}\pi|/D_j\le\exp(- M u/48).
$$
At most $j^u$ permutations move $u$ letters. For $M\ge48\log(4a)$
and **every** $\mathfrak S_j$-module $Y$,
$$
 \left|\langle Y,W_j\rangle_j-\frac{\dim Y\cdot D_j}{j!}\right|
      \le\frac1{12}\frac{\dim Y\cdot D_j}{j!},                       \tag{2}
$$
since $|\operatorname{tr}_Y\pi|\le\dim Y$ and $\sum_{u\ge2}4^{-u}=1/12$.
No permutation basis for $Y$ is required.

The Weyl dimension formula and the row hypothesis give
$$
 \frac{D_a}{D_N}=\prod_{i=1}^{a-2}
          \left(1+\frac{\nu_i}{a-1-i}\right)\ge\exp((\log4-o(1))a).
 \tag{3}
$$
Indeed restrict to $\eta a\le a-1-i\le a-2$ and $\nu_i\ge(1-\eta)a$,
take the logarithmic Riemann sum and then let $\eta\downarrow0$.
The limiting integral is $\int_0^1\log(1+1/x)\,dx=\log4$.

## 2. A lower bound from two equal tensor products

Put $k=K/a$, $m=\lfloor 2(K+1)/a\rfloor$. Use $a$ site caps $d_i$
equal to $m$ or $m+1$ with sum exactly $2(K+1)$, all at most $E$.
In the scalar space at cap $E$ one may count the simultaneous
translation invariants using these smaller, possibly different caps.
Their dimension in degree $K+1$ is the dimension of the
$\mathrm{SL}_2$ invariants in $\bigotimes_i\operatorname{Sym}^{d_i}\mathbb C^2$
by homogenization, since the degree is the middle of the strings.
We need only a dimension here, so the choice of which sites use each
cap need not respect permutations.

The odd cap occurs an even number of times. If the even cap occurs
an odd number of times, set aside one copy when it is zero, or three
of that same degree when possible. For a positive even cap occurring
only once, set it aside together with two copies of the odd cap.
In each case the reserved factors have a nonzero invariant by the
binary Clebsch--Gordan rule. In the last case the positive even cap
is at most twice the odd one. The other factors split into two
identical tensor products $X$. If
$X=\bigoplus_s m_s\operatorname{Sym}^s\mathbb C^2$, then
$$
 \dim (X\otimes X)^{\mathrm{SL}_2}=\sum_s m_s^2
 \ge \frac{(\dim X)^2}{(K+2)^3}.
$$
This is Cauchy--Schwarz with $s\le K+1$. In particular
$$
           \dim R_{K+1}^{\le E}(a)\ge(m+1)^{a-3}/(K+2)^3 .           \tag{4}
$$

On the other side,
$$
 \dim P_K(N)\le\binom{K+a}a\le H(k)^a,\qquad H(k)=(k+1)(1+1/k)^k .
$$
The last inequality follows by taking a single term in a binomial
expansion with probabilities $1/(k+1),k/(k+1)$. If $m=0$, then
$k<1/2$ and $H(k)\le H(1/2)<3$. If $m\ge1$, then
$$
     H(k)\le\mathrm e(k+1)\le\mathrm e(m+3)/2<3(m+1).
$$
Consequently (2) through (4) leave an exponential margin even after
the factorial ratio, the factor $N$ for the marked site and all the
other polynomial factors. This proves (1). $\square$

## 3. An explicit finite comparison

Suppose $a\ge6$, $b>a$, $1\le q\le a-1$, $K\ge0$, $\ell(\lambda)\le a$,
and $2B+|\nu|\le a^2-1$. Take the scalar cap $E=a-1-q$, or
$E=a-q$ if $q$ is even. Suppose $2(K+1)\le aE$. Put
$m=\lfloor2(K+1)/a\rfloor$. The following two tests suffice for
$S_b\le T_b$ at the given integers.
$$
 \begin{gathered}
 M\ge48\log(4a),\\
 (m+1)^{a-3}\prod_{i=1}^{a-2}\left(1+\frac{\nu_i}{a-1-i}\right)
         \ge 2a(a-1)(K+2)^4\binom{K+a}a .
 \end{gathered}                                                     \tag{5}
$$
Indeed (2) and (4) hold at these parameters. The product equals
$D_a/D_N$ exactly and the factor two exceeds $(13/12)/(11/12)$.
This gives (1). Apply the loss estimate with degree $K$ and the gain
estimate of [Section 2 of the main paper](Proof.md#2-reduction-to-a-scalar-estimate).
Here the first-row margin at the smaller cap is nonnegative by
hypothesis. The degree-$K$ loss test and the marked-site gain use
no limiting argument under these hypotheses.

For example take
$$
 a=4095,\quad b=4096,\quad K=2046,\qquad
 \lambda=(2106364,6142,4094^{3581}).
$$
Here $q=a-1$ is even, the scalar cap in this appendix is one,
and $m=0$. There are 512 zero parts of $\nu$ after padding.
Thus $M=512\cdot4094/4095>480>48\log(4a)$. The product in (5) is
$$
         \binom{8187}{4093}\Big/\binom{4606}{512}.
$$
The second test holds even with an additional factor $2^{160}$
on the right, by integer arithmetic in [the check](variation_check.py).
The source multiplicity is positive by the real square argument of
the main paper.
