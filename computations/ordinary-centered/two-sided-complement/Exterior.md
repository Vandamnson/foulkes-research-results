# Exterior powers with few unoccupied monomials

This appendix to [the two-sided comparison](Proof.md) extends strict positivity in odd width. It uses [the shifted integral](../shifted-matrix/Proof.md) (M). All results have the same provisional status as the main proof.

## 1. Consequences for ordinary multiplicities

Assume (1) of the main proof and $q$ odd. Write $D,s,t,m,m'$ as there.

* If $m-b\ge 2^{40}s^4$ and $D\le (m-b)/(2^{20}s)$, then $T>0$ and hence $T>S$ by (2).
* If $t\ge40$, $m'-a\ge2^{40}s^4$ and $D\le (m'-a)/(2^{20}t)$, then $S>0$ and hence $T>S>0$.

These conditions apply independently. In particular neither one requires an upper bound of $.26$ on the fraction of occupied monomials. We use the number of unoccupied monomials to set the size of the contour when that number is smaller than the power.

## 2. A general exterior estimate

Use the signed list of [the character calculation](Extraction.md) at order $b$ and degree $s$. Take $\epsilon=-1$, $n=s$, $k=0$. Thus $D=B+N$, with $B=|\zeta|$ and $N=|\kappa|$, and the positive part of the list is $(\tau,\zeta)$ with $\tau$ padded to length $s$. Let $\tau_0$ be $\tau$ with its mean subtracted. Put
$$
  m=\binom{2s-1}s,\qquad b_0=\min(b,m-b),\qquad D_*=\frac{b_0}{2^{14}s}.
$$
Assume
$$
 s\ge40,\quad b_0\ge2^{40}s^4,\quad
 D\le \frac{b_0}{2^{20}s},\qquad
 \|\tau_0\|+2s^{3/2}\le D+D_*/1024.                              \tag{A1}
$$
Then $D_{-1}(b,s;\rho)>0$. Here the exterior sign refers to the signed list. The sign in the ordinary shifted formula (1) of the character calculation still includes the prescribed determinant twist.

### The power parameter

Keep $r=b/m$, $h=r/(1-r)$, $H=1+h$, $v=r(1-r)$ and $L=\sqrt{mv}$. Allow $h\ge1$. The power expansion used for M §3 is a polynomial for exterior powers. Its normalized factor is the characteristic function of a Bernoulli variable of mean $r$. Thus the normalization $h^{b-p}H^{-m}$ of the main proof and the scalar phase $e^{ipz}$ in M (8) are unchanged.

In M's analytic estimates take
$$
 u=\min(r,1-r),\qquad M=b_0,\qquad \Lambda=1,\qquad
 R_*=\frac1{128s},\quad A_*=LR_*,\quad T_*=\frac{D_*^2}{L^2}.
$$
The identities $v=u(1-u)$ and $L^2=b_0(1-u)$ give
$$
 \frac1L\le\frac2{\sqrt{b_0}},\qquad
 \frac1{L^2}\le\frac2{b_0},\qquad
 \frac{L^2}{1+v}\ge b_0/3,\qquad
 b_0/2\le\frac{b_0^2}{L^2}\le2b_0 .
$$
These are M (4) with $b_0$ replacing $b$ in the scales. In particular M (7) holds with $M=b_0$. The bounds for the absolute value of the characteristic function, including the two estimates for the far region of M §4, depend on $r$ only through $v$. Indeed $|\phi(w)|^2=1-4v\sin^2(w/2)$ for real $w$. A zero of this characteristic function poses no difficulty since the logarithm is needed only on the small complex ball.

### The analytic derivatives

Use $\sigma=1$ for $r\le1/2$ and $\sigma=-1$ otherwise. The centered scalar logarithm of M §3 is
$$
       f(w)=\log(1+u(e^{\sigma w}-1))-\sigma u w .
$$
Indeed a Bernoulli variable of mean $1-u$ equals one minus a Bernoulli variable of mean $u$ in distribution. The sign reversal here acts only on the centered variable.

Starting at degree two, the absolute values of the Taylor coefficients are bounded termwise by those of
$$
       -\log(1-u(e^w-1))
          =-\log(1+u)+\sum_{j\ge1}\frac1j
                            \left(\frac u{1+u}\right)^j e^{jw}.
$$
For the bound expand the original logarithm in $u(e^{\sigma w}-1)$ and take absolute coefficients before summing. The majorant converges on $|w|\le1/16$, covering the matrix arguments in the ball of M (11). Put $x=u e^{1/16}/(1+u)$. Thus $x\le.36$ and $x\le1.067u$ since $e^{1/16}\le16/15$ and $u\le1/2$. The third and fourth derivatives of the majorant at $1/16$ are bounded by
$$
 \frac{x(1+x)}{(1-x)^3}\le5.54u\le14v,\qquad
 \frac{x(1+4x+x^2)}{(1-x)^4}\le16.4u\le36v .
$$
The trace differentiation of M §5 costs $9m$ and $81m$, respectively, by its Schatten norm estimates. Consequently $\|G'''\|\le128L^2$ and $\|G^{(4)}\|\le3072L^2$. The original centered logarithm gives $G''(0)=L^2 I$. All real and complex derivative estimates therefore apply with $\Lambda=1$.

### From the shifted integral to positivity

With these estimates M §§3–5 give the same integral, shifts and bounds (10)–(15). In particular the bound on the variation of $\log J_d$ in M (13) uses $D_*/L^2\le2/(2^{14}s)$ and $\Lambda/L^2\le 2/b_0$. The displacement in M (8) still has first coordinate $p$. Its variation under the unitary rotation is at most $2\|(\tau+\delta)_0\|\le D_*/6$ by (A1) and $D\le D_*/64$. The same hypotheses give exactly the displacement estimate in the main proof after (8), since $D_*\ge2^{26}s^3$. Therefore its estimates (6), (7) hold. The variance argument only uses $p\le D$ and the bounds on $D_*$, and the scalar condition is $|\tau|=sb-B+N$.

Use now the two costs and the Pieri couplings of the main proof in (3), (4), (9). Both insertion dimensions satisfy $n_j\ge m/2$ and $n_j-D\ge m/3$, with $1/h=(m-b)/b\le m/b_0$. Each cost ratio in (9) is at most $9sD/b_0\le9/2^{20}<1/4$. With $J_*=C_s L^{-s^2}$, the estimate just before the final comparison is therefore
$$
   D_{-1}(b,s;\rho)\ \ge\
   \tfrac14 J_* e^{-T_*/64}h^{-b}H^m \sum_{p=0}^D h^p d_{p,0} >0 .
$$
Indeed $d_{D,0}>0$ by the occupancy-one construction after (5). This step uses only $h>0$. There is no ratio with a source in this general estimate. $\square$

## 3. Applying the estimate at the two orders

For the target take the list of the main proof. The first criterion in §1 gives the size and area assumptions of (A1) since $b\ge a$. The last assumption follows from $\|\tau_0\|\le st+B-N$ and $D_*\ge 2^{26}s^3$.

For the source take the list $\rho^-$ of length $a$, changing the degree to $t$ and the binomial dimension to $m'$. The new order parameter $b_0'=\min(a,m'-a)$ is at least $2^{40}s^4$. Since $as-bt=g(a-t)>0$, we have
$$
              D\le\frac{b}{2^{20}s}<\frac{a}{2^{20}t},
              \qquad D\le\frac{b_0'}{2^{20}t}.
$$
The top $t$ positive rows of this list have the same total deficit $st+B-N$ from width $q$. The last condition of (A1) follows from
$$
   \|(\tau^-)_0\|+2t^{3/2}\le st+D+2t^{3/2},\qquad
   \frac{b_0'}{2^{14}t}\ge 2^{26}s^3 .
$$
This proves the second criterion by (2) of the character calculation.

## 4. An example approaching full occupancy

Keep $g=1$ and $t=s-1$ as in §5 of the main proof. For all sufficiently large $s$, choose
$$
       a=m'-2^{40}s^4-e,\qquad e\in\{0,1\}
$$
so that $q=a+s$ is odd. Take the same signed list
$\rho^-=(a^t,\zeta,0,\ldots,0,-\kappa_{\ell(\kappa)},\ldots,-\kappa_1)$
with $\zeta,\kappa$ any two partitions of $j$, where $1\le j\le2^{18}s^3$. Then $D=2j\le2^{19}s^3$ and $m'-a\ge2^{40}s^4$. The hypotheses of the main comparison and the second criterion in §1 hold for large $s$, since $m'$ grows exponentially in $s$. Thus $T>S>0$ while $a/m'\to1$.
