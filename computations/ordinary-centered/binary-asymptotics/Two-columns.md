# A growing number of twos and any number of ones

Research draft, 13 December 2026. Independent review pending. Ordinary Foulkes multiplicities in characteristic zero.

Set
\[
       \lambda=(A,B,2^n,1^{m-n})\vdash ab,\qquad
       1\le n\le m,\quad a<b,\qquad
       c_\lambda=[s_\lambda](h_b[h_a]-h_a[h_b]).
\]
The source vanishes for $m>a-2$ by horizontal Pieri, so suppose $m\le a-2$. Write $d=b-a$, $x=a-m-1\ge1$, $y=b-m-1=x+d$, and $\ell=\min(a,y)$.

**Theorem.**

1. For every fixed $n$ there is an $a_0(n)$ such that $c_\lambda\ge0$ for every $a\ge a_0(n)$, without a further bound on the number of ones, the gap or the top rows.
2. There are absolute $\epsilon>0$ and $a_0$ such that $c_\lambda\ge0$ for $a\ge a_0$ and $n\le\epsilon\sqrt{\ell}$.

The argument uses the exact shifted sum of [Shifted.md](../super-characters/Shifted.md), which uses the [terminating q-Pfaff–Saalschütz identity](https://dlmf.nist.gov/17.7.E4). The Gaussian estimates and their proofs are in [Growing-tails.md](Growing-tails.md) and [Hooks.md](Hooks.md). No numerical onset is asserted. We can take $n\ge2$ by Hooks and $d\ge2$ by [Adjacent.md](../super-characters/Adjacent.md).

## 1. Summing the longest index

Write $N=a+b$, $w=m+n$, $s=A-B$, $[v]=(z^v-z^{-v})/(z-z^{-1})$, $G(v,u)=[v+u]!/([v]![u]!)$, and use the corresponding factorial binomial coefficient. As in Shifted, $D_{m,n}(z)$ is the symmetric binary Laurent polynomial for which the weight $s$ coefficient minus the weight $s+2$ coefficient is $c_\lambda$.

Index groups by $1\le k\le n$, $0\le j<\min(k,d)$ and put
\[
                p=a-k+j+1,\qquad r=b-j .
\]
In a single such group, the original sum in Shifted, (4), involves shifted genuine characters with shifts at most
\[
                 W_{kj}=2pr-ab-(m-k+2)(N-w).                     \tag{1}
\]
Thus **this group** contributes nonnegatively whenever $s+1\ge W_{kj}$, by the weight symmetry and monotonicity of a binary character. It is important that a group need not itself be symmetric.

We claim the same group has the following shorter expansion as a sum of $z^C R(z)$.

* For $k=1$ take $0\le h\le\min(n-1,x)$ and
\[
 \begin{split}
 C&=(n-1)(m+1)-h,\\
 R&=\frac{[d][m-n+1]}{[a]}
      G(b,x-h)G(m,y-h)G(m-n+1+h,n-1-h)G(b-1-h,h).              \tag{2}
 \end{split}
\]
* For $k\ge2$ put $L=n-k+1$, $0\le h\le\min(k-2,x+j)$, $u=x+j-h$, $v=y+k-j-1-h$. Then
\[
 \begin{split}
 C&=pr-ab+(n-1)(m-k+2+h),\\
 R&=\frac{[r-p][m-n+1]}{[k][k-1]}
       G(r-L,u)G(m-k+1+h,v)\\
  &\hspace{15mm}{}\cdot G(p-L,n-k)G(m-k+1,h)G(m-k+2+h,k-2-h).
                                                                    \tag{3}
 \end{split}
\]
All bracket arguments in these prefactors are positive. All rectangles have nonnegative parameters. Each $R$ is symmetric as a rational function. In coefficient computations use its expansion at $z=\infty$. We never assume termwise polynomiality or termwise positivity of its first differences.

**Derivation.** In the product in Shifted, (4), the two-row Schur character and the two-column Schur character respectively equal
\[
 \frac{[r-p][r-1]![p-1]!}{[i]![i-1]![r-i]![p-i]!},\quad
 \frac{[m-n+1][i-2]![i-1]!}
 {[m-k+1]![n-k]![i-2-m+k]![i-1-n+k]!}.
\]
These follow from the two-by-two Jacobi–Trudi determinants in complete and elementary functions, using the Gaussian formulas for symmetric and exterior powers. Multiply by $G(i-2,k)$. Put $M=m-k+2$ and, for this computation, $(L,f)=(0,n-1)$ if $k=1$, $(L,f)=(n-k+1,k-2)$ otherwise. After removing the common factor
\[
       \frac{[r-p][m-n+1][r-1]![p-1]!}
                      {[m-k+1]![n-k]![k]!},
\]
the remaining rational coefficient at index $i$ is
\[
      \frac{[f]!\binom{i-M+m}{f}_{\!z}}
       {[p-i]![r-i]![i-M]![i-L]!}.
\]
Indeed for $k=1$ we use $[i-n]!^{-1}/[i]=[i-1]\cdots[i-n+1]/[i]!$. Here the centered binomial symbol denotes the quotient of bracket factorials.

For integers $X,Y\ge0$ the centered Vandermonde rule is
\[
  \binom{X+Y}{f}_{\!z}=
     \sum_h z^{hY-(f-h)X}\binom{X}{h}_{\!z}\binom{Y}{f-h}_{\!z}.
\]
This follows by splitting the weights of the exterior power of a string of length $X+Y$ into its first $X$ and last $Y$ letters. Apply it with $X=i-M,Y=m$. The denominator $[i-M]!$ is changed to $[i-M-h]!$ with an extra factor $1/[h]!$. In the combined shift the multiplier of $-i$ becomes $N-w+f-h=p+r-(M+h)-L$. Use the identity
\[
 \sum_i\frac{z^{-i(p+r-U-L)}}
   {[p-i]![r-i]![i-U]![i-L]!}
 =
 z^{UL-pr}\frac{[p+r-U-L]!}{[p-U]![r-U]![p-L]![r-L]!}
\]
with $U=M+h$, omitting negative factorial arguments in the sum. This is the same Vandermonde rule with block lengths $p-U,r-L$, choosing $p-L$ letters with $p-i$ in the first block. The constant shift left over is
\[
              pr-ab+hm+(f-h)M+(M+h)L .
\]
Substitution and cancellation give (2) and (3). In particular no degree shifts have been discarded.

Let $D$ denote the highest exponent at infinity of $R$, obtained by adding the rectangle areas and adding or subtracting $j-1$ for each numerator or denominator $[j]$. In every term $D+C\equiv ab-w\bmod 2$, either by substitution or by the exterior decompositions above. At the weight under consideration its first difference is
\[
        [q^K](1-q)P(q),\qquad
        K=(D+C-s)/2,\qquad P(z^{-2})=z^{-D} R(z).                \tag{4}
\]
Thus $P=VF$ where $V$ is the product of the ordinary Gaussians of the indicated rectangles and $F$ is the same prefactor with each bracket replaced by $[j]_q=(1-q^j)/(1-q)$.


## 2. Growing $y$ and $n=o(\sqrt\ell)$

Suppose $a,y\to\infty$ and $n=o(\sqrt\ell)$. In particular $n^2=o(y)$ and $n^2=o(a)$. We prove eventual nonnegativity on every such sequence. The constants in the following estimates are uniform over the summands.

### 2.1. Scale and angular decay

For $t=o(1)$ nonnegative, $\rho=e^{-t}$, write
\[
  L_t=\min(\ell,1/t),\qquad M_t=\min(b,1/t),\qquad S_* = b\sqrt\ell .
\]
Take the usual infinity convention at zero. Every $V$ has at least one rectangle with larger parameter comparable to $b$ and smaller parameter comparable to $\ell$. If $x\ge\ell/4$, use the first rectangle, since $n=o(\ell)$. Otherwise $m=a-x-1$ is comparable to $a$ and $m+y=b-1$, so use the second. In every rectangle the smaller parameter is $O(\ell)$ and the larger is $O(b)$. For $V$ let $\mu_t,\sigma_t^2$ denote the mean and variance of the exponents at $\rho$. By G (14) of [Growing-tails.md](Growing-tails.md), summing the estimates for at most five Gaussians gives
\[
  \sigma_t^2\asymp L_t M_t^2,\qquad
  \frac{V(\rho e^{i\theta})}{V(\rho)}
      =\exp(i\mu_t\theta-\sigma_t^2\theta^2/2+
                               O(L_t M_t^3|\theta|^3))             \tag{5}
\]
on $|\theta|\le c/M_t$ for sufficiently small fixed $c$. As in Hooks the modulus is bounded by $\exp(-c'\sigma_t^2\theta^2)$ there. The dominant rectangle alone gives the lower variance bound.

We will always use $t>0$ with $t\sigma_t\gtrsim1$. At this radius every denominator of $F$ is nonzero and
\[
  \left|\frac{F(\rho e^{i\theta})}{F(\rho)}\right|
       \le (1+C_0\sigma_t|\theta|)^2,\qquad
  \frac{F(\rho e^{i\theta})}{F(\rho)}=1+O(M_t|\theta|)
           \quad (|\theta|\le c/M_t).                            \tag{6}
\]
The second bound follows from the means of at most four geometric sums as in Hooks. For the first, each inverse geometric sum has normalized modulus at most $|1-\rho e^{i\theta}|/(1-\rho)$, by the reverse triangle inequality for its numerator before inversion. The ordinary factors have normalized modulus at most one.

For every fixed $J\ge0$ we have
\[
 \int_{c/M_t\le|\theta|\le\pi}
       (1+\sigma_t|\theta|)^J
       \left|\frac{P(\rho e^{i\theta})}{P(\rho)}\right|
                              \sigma_t\,d\theta=o(1).              \tag{7}
\]
Indeed apply the single-rectangle estimate proved in [Hooks.md, Section 2](Hooks.md) to the dominant rectangle with $J+2$ in place of $J$, using (6). To recall why this is uniform even for very large $b$, the bound $O((L_t+1)\exp(-c_1 L_t))$ suffices for $M_t\le L_t^{10}$ or $M_t|\theta|\le L_t^4$. In the remaining range, for the smaller side $v\asymp L_t$ of the dominant rectangle, the cycle expansion bounds the modulus by
$(C_1 L_t)^v((M_t|\theta|)^{-v}+M_t^{-v/2})$. After setting $u=M_t|\theta|$, its integral on $L_t^4\le |u|\le\pi M_t$ tends to zero even with any fixed polynomial loss in $L_t$ and $|u|$.

### 2.2. Far from equal top rows

Pass to subsequences with either $s/S_*\to\infty$ or $s/S_*$ bounded. In the first case consider only groups with $s+1<W_{kj}$, since the others are covered by (1). For each term of such a group, $K$ in (4) tends to infinity. Here are details verifying the direction of this cutoff. Substitution in (1)–(3) gives, uniformly,
\[
 D+C-W_{kj}=
 \begin{cases}
 (m-1)(x+y)+2y+m(n-1-2h)+O(n^2),& k=1,\\
 (m-k)(x+y)+2y+m(k+n-2-2h)+O(n^2),& k\ge2.
 \end{cases}                                                       \tag{8}
\]
For $k=1$ use $m\ge2$ and $n=o(y)$ to absorb a possible loss of $mn$. For $k\ge2$, $h\le k-2$ makes the coefficient of $m$ positive and $m\ge k$. Since $n^2=o(y)$ in both cases, the expression tends to infinity. This proves the assertion about $K$.

We have $|C|=O(nb)=o(S_*)$ and $|D-\deg V|=O(b)$, so $\mu_0-K=(s-C+\deg V-D)/2\gg S_*$ in this case. Choose $t>0$ with $\mu_t=K$. It is unique by positive variance and is $o(1)$ because $\mu_t\le C/t^2$ as in Hooks. Moreover $t\sigma_t\gtrsim1$, either because $bt\ge1$ or by integrating (5)'s variance estimate from zero to $t$ when $bt<1$. Thus (5)–(7) give
\[
     [q^K](1-q)P(q)=\frac{\rho^{-K}P(\rho)(1-\rho)}
                               {\sqrt{2\pi}\,\sigma_t}(1+o(1))>0
\]
as in Hooks (8). Only analyticity for $|q|<1$ is needed here. The estimate is uniform, so summing over these terms and using (1) for the remaining groups proves the comparison.

### 2.3. Near equal top rows

Suppose $s/S_*$ stays bounded. The full sum is symmetric, even though individual terms can have poles on the unit circle. Work on the displaced line $\xi=t-i\theta$, $t=1/S_*$, $-\pi\le\theta\le\pi$, with $z=e^{\xi/2}$. Write $u=(s+1)/2$. Averaging the coefficient at $s$ minus that at $s+2$ with the equal expression at $-s,-s-2$, the exact integral is
\[
    c_\lambda=-\int_{-\pi}^\pi D_{m,n}(e^{\xi/2})\,
           2\sinh(u\xi)\sinh(\xi/2)\ \frac{d\theta}{2\pi}.         \tag{9}
\]
**Sign correction, 21 December 2026.** The two factors before averaging are $2e^{-u\xi}\sinh(\xi/2)$ and $-2e^{u\xi}\sinh(\xi/2)$. Thus (9) and the normalized factor below both require a minus sign, missing in the first version. On the imaginary axis this gives the positive sine product, in agreement with the Gaussian integral below and the uses in [Height](Height.md) and [Dense](Dense.md).

All exponents match parity. This is coefficient extraction in the full Laurent polynomial, followed by substitution of (2)–(3) on a line where their denominators are nonzero.

For each term $\sigma_0\asymp S_*$ and $t\sigma_t\asymp1$. On bounded $v=S_*\theta$,
\[
 \frac{z^C R(z)}{R(1)}
       =\exp\left(\frac{\sigma_0^2}{2S_*^2}(1-iv)^2\right)(1+o(1)).
                                                                    \tag{10}
\]
In fact $z^C R(z)=e^{(D+C)\xi/2}V(e^{-\xi})F(e^{-\xi})$. Expand $\log V$ at zero as in (5), now for complex $\xi$ of size $O(1/S_*)$. The third-order remainder is $O(\ell b^3|\xi|^3)=o(1)$ by the same analytic expansion of $(1-e^{-u})/u$ near zero as in G. The linear term cancels the contribution of $\deg V/2$, and $(|C|+|D-\deg V|)|\xi|=o(1)$. The finitely many geometric factors have ratio $1+O(b|\xi|)$. This proves (10), including the boundedness of the normalized term at $\theta=0$.

After division by $u/S_*^2$, the hyperbolic factor in (9) is bounded by $C(1+|v|)^2$ throughout, since $u/S_*$ is bounded and $|\sinh z|\le |z|\cosh(\Re z)$. On compact sets this normalized factor is
\[
            -(1-iv)\frac{\sinh((u/S_*)(1-iv))}{u/S_*}+o(1)
\]
with a continuous limit at $u/S_*=0$. The estimates (5)–(7) and (10) at $\theta=0$ give uniform integrability. Shifting the resulting Gaussian integral from $\Re(1-iv)=1$ to zero is permitted by Gaussian decay on the intervening strip. Equivalently differentiate the Gaussian Fourier integral as in G (17). The contribution of the term to (9) is
\[
       \frac{R(1)\,u}{\sqrt{2\pi}\,\sigma_0^3}
                       \big(e^{-u^2/(2\sigma_0^2)}+o(1)\big)>0 .
\]
The leading exponential is bounded below, and $R(1)>0$. This use of symmetry concerns the averaged integral only. It does not assert symmetry of each shifted term. This finishes the growing-$y$ case and proves assertion 2 by the sequential criterion. Indeed failures for arbitrarily small $\epsilon$ and arbitrarily large onset would give $a\to\infty$, $\ell\to\infty$ and $n=o(\sqrt\ell)$ since $n\ge1$.


## 3. Fixed $n$ and bounded $y$

It remains to prove assertion 1 when $a\to\infty$ and $y$ is bounded. Pass to a subsequence with $x,y,n$ fixed, $d\ge2$, $n\ge2$. Now $m=a-x-1$. Formula (1) gives $W_{kj}=(n-k)a+O(1)$, so we need only treat
\[
                             s\le(n-1)a+O(1).                    \tag{11}
\]
Put $H=x+y+2n-2\ge6$. For each term of (2)–(3), define $e=x+y+n+k-2-2h$. We have $3\le e\le H$, and $e=H$ precisely when $k=n,h=0$. These indices always occur with $j=0$. At those indices $C=O(1)$, since the linear term in $pr-ab$ is $-(n-1)a$.

### 3.1. The fixed denominators

Each term of (4) has the form
\[
 (1-q)P(q)=B_0(q)\prod_{\alpha=1}^e (1-q^{a+c_\alpha}) ,          \tag{12}
\]
with fixed integer offsets and a fixed rational function $B_0$ regular at zero. Its pole at one has order $e-1$, with positive leading coefficient in powers of $(1-q)^{-1}$. All other poles, at roots of unity, have order at most $H-3$.

To verify this, for each rectangle use its fixed side $j$ and the other side $a+O(1)$, giving $j$ large factors and denominator $(q)_j=\prod_{i=1}^j(1-q^i)$. For (2) the sum of these fixed sides is $x-h+y-h+n-1-h+h=e$. The large numerator factors of $G(m,y-h)G(b-1-h,h)$ together run from $m+1$ to $b-1$, so one cancels $1-q^a$. The string $[m-n+1]_q$ restores one large factor. The remaining $[d]_q$ is fixed. Thus the pole order at any other root is at most $\lfloor e/2\rfloor\le H-3$. For (3) the five fixed sides sum to
\[
                u+v+n-k+h+k-2-h=e-1 .
\]
The string $[m-n+1]_q$ supplies one more large factor. The fixed denominators $[k]_q[k-1]_q$ add at most one to any nontrivial pole order since consecutive integers are coprime. Hence the order is at most $\lfloor(e-1)/2\rfloor+1\le H-3$. In both cases all fixed strings are positive at one, giving the asserted principal coefficient. In this section $e\ge3$ follows also from $h\le\min(n-1,x)$ at $k=1$ and $h\le k-2$ otherwise.

Write $\alpha_0>0$ and $\beta_0$ for the coefficients of $(1-q)^{1-e}$ and $(1-q)^{2-e}$ in $B_0$ (allowing zero for the second). Put $T=a+e^{-1}\sum c_\alpha$. Symmetry of $P$ gives
\[
       B_0(1/q)=(-1)^{e-1}q^{eT-D-1} B_0(q).
\]
Comparing the first two orders at one yields
\[
                  \beta_0/\alpha_0=(eT-D-1-e+1)/2 .
\]
Indeed $(1-1/q)^{1-e}=(-1)^{e-1}q^{e-1}(1-q)^{1-e}$, and the next order has opposite sign.

By the same partial fraction and inclusion-exclusion calculation as Hooks (10)–(11), for $|K|=O(a)$,
\[
 [q^K](1-q)P(q)=
      \alpha_0 T^{e-2}\,
       f_e'\left(\frac e2+\frac{K-(D+1)/2}{T}\right)
                        +O(a^{H-4}).                              \tag{13}
\]
Here $f_e$ is the density of a sum of $e$ independent uniforms on $[0,1]$, extended by zero. For clarity, the top two terms of the coefficient of $B_0$ at $l$ combine into
$\alpha_0(l+(eT-D-1)/2)_+^{e-2}/(e-2)!$ to the claimed accuracy. Indeed their shift is $(e-1)/2+\beta_0/\alpha_0$. The other poles give $O(a^{H-4})$ by the order bounds. As in Hooks, summing over subsets of like size replaces their large-factor sums by size times $T$ at cost $O(a^{e-4})$ for $e\ge4$. For $e=3$ the positive-part function is Lipschitz so $O(1)$ suffices. This proves (13) including outside the support of the density. The coefficient convention at negative indices is zero.

### 3.2. Averaging the shifts

The full $D_{m,n}$ equals its inversion. Since each $R$ is invariant under inversion as a rational function, we may replace each $z^C$ by $(z^C+z^{-C})/2$ and then expand at infinity. Thus average (13) at
\[
      K_\pm=(D\pm C-s)/2,\qquad
      \frac e2+\frac{K_\pm-(D+1)/2}{T}
                           =\frac e2-\frac{s+1\mp C}{2T}.
\]
All these $K_\pm$ are $O(a)$ by the fixed offsets in (12) and (11).

For $e<H$, the derivative $f_e'$ is Lipschitz on the real line since $e\ge3$, and it is odd about $e/2$. Averaging therefore bounds the contribution by
\[
         O\big((s+1)a^{e-3}+a^{H-4}\big)
                       =O((s+1)a^{H-4}).                          \tag{14}
\]
For $e=H$ the shifts $C$ are bounded. Replacing both arguments in the average by $H/2-(s+1)/(2T)$ costs $O(a^{-2})$ inside the derivative, by the bounded second derivative of $f_H'$ and cancellation of the linear terms. By (11) the replacement argument is bounded away from zero and lies below $H/2$, since $H>n-1$. The strict increase and strictly negative central second derivative in Hooks Section 3 then imply that the averaged contribution is at least
\[
                     c(s+1)a^{H-3}-O(a^{H-4})
\]
for a positive constant depending on the fixed indices. At least one such term occurs. There are only boundedly many other terms, so (14) is absorbed. This proves the comparison and completes assertion 1.

The two assertions allow unbounded height. Neither covers two-column tails uniformly when the two columns are both long and $n$ exceeds the indicated scale. Tails with a part larger than two are outside this argument.

