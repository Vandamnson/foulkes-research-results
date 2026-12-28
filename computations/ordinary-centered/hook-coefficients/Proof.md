# Threes and ones, and the major index of a tableau with two long rows

Research draft, 28 December 2026. Work in characteristic zero, over the complex numbers by base change. This proposed proof uses finite exact calculations. Independent review and proof assistant verification are pending.

## 1. Ordinary comparison

**Theorem 1.** Suppose $1\le a\le b$, $v\ge1$, $f\ge1$ and $\lambda=(A,B,3^v,1^f)\vdash ab$ with $A\ge B\ge3$. Then
$$
                 [s_\lambda]h_b[h_a]\ \ge\ [s_\lambda]h_a[h_b].
$$

With [the result for mixed tails](../hook-generators/Proof.md#1-ordinary-multiplicities) this allows any number of twos between the threes and the ones. We require the final one in Theorem 1. The unrestricted conjecture remains open in this work.

The proof uses the following coefficient result. Throughout, $P_j=\prod_{i=1}^j(1-q^i)$. For integers $x\ge3$, $y>x$ and $t\ge3$, put
$$
 d=y-x,\quad N=x+y+t+1,\quad H=x+t+1,\quad W=y+t+1,\quad
 D=xy+d-1+t(x+y-1).
$$

**Theorem 2.** Write
$$
 F(q)=\frac{(1-q^d)P_N}{(1-q^H)(1-q^W)P_x P_y P_t}=\sum_{j=0}^D c_j q^j.
$$
Then $c_\ell\ge c_{\ell-1}$ up to and including $\lfloor D/2\rfloor$, with the sole exception $t=4,x=5,y=6$, $\ell=D/2=35$. There $c_{35}-c_{34}=-1$ and $c_{34}-c_{33}=73$.

Indeed $F$ is the fake degree of shape $(y,x+1,1^t)$ with the initial monomial removed. In the first row the hook lengths are $W$ and $1,\ldots,y$ with $d$ omitted. In the second they are $H$ and $1,\ldots,x$. The remaining hooks are $1,\ldots,t$. Thus the [major-index hook formula](https://arxiv.org/pdf/1701.04963#page=5) gives polynomiality and nonnegativity. Reciprocity of degree $D$ follows directly. See [Billey, Konvalinka and Swanson](https://www.mat.univie.ac.at/~slc/wpapers/FPSAC2020/64-Swanson.pdf#page=10) for questions about unimodality. The use of an exponential tilt centered between two consecutive indices below is inspired by [the proposed proof for rectangles at itsdavis.com](https://itsdavis.com/solved-conjectures/results/bks-rectangular-tableaux/rectangles/).

For binary special linear characters write $[k]=U_{k-1}=\operatorname{Sym}^{k-1}\mathbb C^2$ for $k\ge1$, $G(i,j)=\operatorname{Sym}^j U_i$ and $G(i,-1)=0$. Call a character genuine if all its irreducible multiplicities are nonnegative. For $r=t+1$ the [correction identity (12)](../boundary-generators/Proof.md#5-a-shifted-schur-formula-for-the-correction) gives
$$
 C=G(W,x)G(r,y-1)-G(H,y)G(r,x-1)=z^{-D} F(z^2).
$$
Thus $c_\ell-c_{\ell-1}$, with $c_{-1}=0$, is the multiplicity at $U_{D-2\ell}$. In particular [even-gap exterior transfer, (4)](../even-gap-transfer/Proof.md#3-one-map-at-all-twists) proves Theorem 2 for $d$ even.

**Deduction of Theorem 1.** The case $v=1$ is [known here](../three-with-ones/Proof.md). Take $v\ge2$ and put $t=v+f$, $r=t+1$. By [the occupied comparison and (3)](../all-occupied/Proof.md#1-ordinary-multiplicities) it suffices to prove genuineness of $[E]C$ at each
$$
 \max(a-v,r)\le H\le\min(a,b-v-1),\quad W=a+b-v-H,\quad E=ab+f-v+1-HW,
 \quad x=H-r,\quad y=W-r.
$$
Here $W>H$ and $E\ge va+f-v+1\ge2a\ge2H$ since $HW$ is greatest at the largest allowed $H$ and is at most $a(b-v)$. For $x\le2$ use [the shifted Schur formula](../boundary-generators/Proof.md#5-a-shifted-schur-formula-for-the-correction), which suffices at $E\ge xH$. Otherwise apply Theorem 2. In the exceptional case the tensor product $[E]U_2$ contains $[E]$ since $E\ge2$, so one of the 73 copies suffices. This proves Theorem 1.

## 2. Finite range and two small parameters

For the remainder $d$ is odd. The verification for $N\le400$ is [here](check.cpp), with [driver](check.py) and [output](check.txt). For fixed $N$ the outer update forms $P_{N-1}/(P_t P_{N-1-t})$, then the inner one multiplies by $P_{N-1-t}/(P_xP_y)$. Both updates are Gaussian recurrences. For a multiplier $(1-q^u)/(1-q^v)$ the new coefficient at $j$ equals the old one there minus the old one at $j-u$ plus the new one at $j-v$. Reciprocity supplies the other half. Apply the remaining factors $(1-q^N)(1-q^d)/((1-q^H)(1-q^W))$ by formal series to the middle. Arithmetic modulo $2^{64k}$ is exact for the final comparisons since each coefficient is at most
$$
           F(1)=\frac{Nd}{HW}\binom{N-1}{x,y,t}\le N3^{N-1}<2^{(8N+55)/5}<2^{64k}.
$$
Here $3^5<2^8$. Intermediate reductions are harmless. The driver counts the index set separately and checks samples from the two Gaussian products. It verifies the size and location of the exception by the latter formula.

Take $N\ge401$. Write $L=\max(y,t)$, $B=\min(y,t)$, $m=N-L=x+B+1$. For $m<30$ we use a polynomial certificate covering all $L\ge401-m$. Cancel factors to write
$$
 F=\prod_{a\in I}(1-q^{L+a})\bigg/\prod_{b\in J}(1-q^b),\qquad
 n=|I|=|J|,\qquad D=nL+\delta,\quad\delta=\sum I-\sum J .
$$
Start $I$ with $1,\ldots,m$ omitting $B+1$, and $J$ with the two lists $1,\ldots,x$ and $1,\ldots,B$. For $L=y$ append $-x$ to $I$ and $m$ to $J$. For $L=t$ remove $x+1$ from $I$ and one copy of $B-x$ from $J$. These are multisets.

Put $h(u)=[q^u]\,(1-q)/\prod_{b\in J}(1-q^b)$, zero at negative integers. For $u\ge0$, write
$$
               |h(u)-P(u)|\le R(u)
$$
with $P$ the polynomial contribution from the pole at one and $R$ a polynomial with nonnegative coefficients. Both have degree at most $n-2$. Here are the details of [the construction](narrow.py).

- At a primitive root $\zeta$ of order $k$ use $w=1-q/\zeta$. The pole has order $h_k=\#\{b:k\mid b\}-\mathbf1_{k=1}$. Remove one $w$ from each vanishing denominator factor, and also from the numerator at one. Invert the remaining factors through degree $h_k-1$. At one use exact arithmetic.
- At other poles use absolute values. For $\zeta=\exp(2\pi i a/k)$ and $k\nmid b$ the constant has modulus at least $4\min(ab\bmod k,-ab\bmod k)/k$ by the chord bound. For $k\mid b$ the reduced constant is $b$. The other terms are bounded by binomial coefficients from the expansion. The reciprocal recurrence with absolute values and these lower bounds controls the inverse. Bound the numerator by $2+w$ coefficientwise in absolute value.
- A term $w^{-j}$ contributes $\zeta^{-u}\binom{u+j-1}{j-1}$. Sum the exact terms at one for $P$ and the bounds at other roots for $R$. The rational function is proper. The lists have at least one 1, so $h(u)\ge0$.

The coefficient difference at $\ell$ is
$$
              \sum_{T\subseteq I}(-1)^{|T|}
                     h\big(\ell-|T|L-\sum T\big).                              \tag{1}
$$
Set $o=x$ for $L=y$ and $o=0$ otherwise. Below $L-o$ only the empty subset contributes. Starting at $j=1$ use the strips $jL-o\le\ell<(j+1)L-o$, ending with $j=\lfloor(n-1)/2\rfloor$, where the right end is replaced by $D/2$ inclusive. Write the ends as $u,v$.

For size $i\le j$ use the signed polynomial $P$ and subtract $\binom ni R(v-iL-\min_{|T|=i}\sum T)$. For $i<j$ all arguments are nonnegative. At $i=j$ also subtract for each subset the maximum of $|P(-w)|$ for $1\le w\le o+\sum T$, or zero for an empty range. This handles any negative arguments. Larger subsets have negative arguments, with a possible exception in the last strip for even $n$ and $i=n/2$. There use as an absolute bound the coefficient of $1/\prod_{b\in J}(1-q^b)$ at $\lfloor\delta/2\rfloor-\sum T$. Its coefficients are nondecreasing since $1\in J$. The endpoint comparisons are checked at $L=401-m$ with the slopes in $L$ giving the same inequalities thereafter.

The resulting lower bound is polynomial. Substitute $L=401-m+S$, $\ell=(u+av)/(1+a)$ and clear $(2+2a)^{n-2}$ and the common positive rational denominator. The [certificate](narrow.txt) checks that every coefficient in $S,a$ is nonnegative in every strip. This suffices for $S,a\ge0$, with the right endpoint also obtained by continuity. The calculation uses subset counts by size and sum. For $L=y$ it does not need the parity of $d$.

## 3. Reduction to an integral

Take $m\ge30$, $N\ge401$ and $L\ge N/3$. The following lists of numerator and denominator exponents require no choice at $y=t$:
$$
 {\cal A}=(L+1,\ldots,N,d),\qquad
 {\cal B}=(1,\ldots,x,1,\ldots,B,H,W).
$$
They have equal length. If $\ell\le L$, after multiplication by $1-q$ the numerator $1-q^d$ and the extra $1-q$ can use the two denominator copies of $1-q$. The remaining numerator factors have degree greater than $\ell$. Hence the desired difference is nonnegative.

Take $L<\ell\le D/2$. For $s\ge0$ let the probability at $j$ be $c_j e^{-sj}/F(e^{-s})$, with mean $\mu_s$ and variance $\sigma_s^2$. The derivative of $\mu_s$ is $-\sigma_s^2<0$, and $\mu_0=D/2$, $\mu_\infty=0$. There is a unique $s>0$ with
$$
                              \mu_s=\ell-1/2.
$$
At least $W$ cancels among $L+1,\ldots,N$. With $L=t$ also $H$ cancels. By logarithmic differentiation and a decreasing integral bound,
$$
 L<\mu_s\le 2\sum_{j\ge1}\frac j{e^{sj}-1}+\frac1s
       \le\frac{\pi^2}{3s^2}+\frac1s .
$$
In particular $s\le0.165$. Use
$$
 \lambda(z)=\frac{z^2}{4\sinh^2(z/2)},\quad
 \kappa(z)=z\coth(z/2)\lambda(z),\quad
 V=s^2\sigma_s^2=\sum_{\cal B}\lambda(sb)-\sum_{\cal A}\lambda(sa).
$$
Functions at removable singularities use their continuous values. Write $\sigma=\sigma_s$, $u=\theta/s$, $w=\sigma\theta=\sqrt V u$. Define the centered characteristic function by
$$
 e^{-A+i\Phi}=e^{-i\mu_s\theta}F(e^{-s+i\theta})/F(e^{-s}).
$$
Then $A=\sum_{\cal B} f_{sb}(u)-\sum_{\cal A} f_{sa}(u)$, where
$$
 f_z(u)=\tfrac12\log\left(1+\frac{\sin^2(zu/2)}{\sinh^2(z/2)}\right)
       =\tfrac12\log\big(1+\lambda(z)u^2\operatorname{sinc}^2(zu/2)\big).
$$
The phase is $\sum_{\cal A}g_{sa}(u)-\sum_{\cal B}g_{sb}(u)$, with
$$
 g_z(u)=\sum_{k\ge1} e^{-kz}\frac{kzu-\sin(kzu)}{k},\qquad
            0\le g_z(u)\le \kappa(z)u^3/6\quad(u\ge0).
$$
These identities follow by taking logarithms, subtracting the linear term and using $0\le v-\sin v\le v^3/6$ at $v\ge0$.

Cauchy's formula for $(1-q)F$ at $\ell$, divided by a positive constant, gives the sign of
$$
 J=\int_0^{\pi\sigma} e^{-A} K\,dw,\quad
 K=\cos(\theta/2)\cos\Phi+\coth(s/2)\sin(\theta/2)\sin\Phi.                     \tag{2}
$$
Indeed $e^{-i\theta/2}(1-e^{-s+i\theta})/(1-e^{-s})=\cos(\theta/2)-i\coth(s/2)\sin(\theta/2)$. In particular $|K|\le\sqrt{1+u^2}$ by taking the modulus.

For $sL\ge6$ [the outer estimate](Edge.md) shows $J>0$.

## 4. The remaining integral

Take $sL<6$. Put
$$
      \delta=D/2-\ell+1/2,\quad \alpha=m/N,\quad Z=sN,\quad v=N\theta,
      \quad R_Z=\sigma_{Z/N}^2/N^2 .
$$
In particular $0<\alpha\le2/3$ since $x<y$. Here $0<Z<6/(1-\alpha)\le18$. We also use $Z$ as a free parameter in that interval, including zero. Define the entire even function
$$
              M(\xi)=e^{D\xi/(2N)}F(e^{-\xi/N})/F(1).
$$
Then $|M(Z+iv)|/M(Z)=e^{-A}$, using $s=Z/N$. By [the scale calculation](Center.md#1-the-scale), $R_Z\le R_0$. Integrating the mean derivative gives $\delta\le s\sigma_0^2$ at the chosen tilt.

Use (2) if $\delta>\sigma_0$. Otherwise we work on the unit circle. In the latter case the centered characteristic function $M(iv)$ is real. The coefficient difference has the sign of
$$
       J_0=\int_0^{\pi\sigma_0} M(iv)\, w^2\operatorname{sinc}(\theta/2)
                         \operatorname{sinc}(\delta\theta)\,dw,
             \quad w=\sigma_0\theta .                                        \tag{3}
$$
Indeed the real part of $e^{i(D/2-\ell)\theta}(1-e^{i\theta})$ is $2\sin(\theta/2)\sin(\delta\theta)$. The factor in (3) uses the positive normalization $\sigma_0^2/\delta$.

The [central estimate](Center.md) gives a contribution greater than $0.35$ for $0\le v\le4$ in the chosen integral. The [outer angle estimate](Outside.md) bounds the absolute integral for $4\le v\le\pi N$ by $0.30$. This proves the desired sign, completing Theorem 2 and hence the ordinary comparison.

The calculations do not assume that every fake degree is unimodal. In particular a direct application of such a statement at the exceptional shape in Theorem 2 would give a false inequality.
