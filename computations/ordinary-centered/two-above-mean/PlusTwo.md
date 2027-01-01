# Ordinary Foulkes at two boxes above mean two

Let $1\le a\le b$ and $\lambda=(A,B,\nu)\vdash ab$.
Write $m=\ell(\nu)$, $q=\nu_1$ and $N=\sum_i(\nu_i-2)_+$.

**Theorem.** If $|\nu|=2m+2$, $m\ge24$ and $N\ge10$, then
$$
                 [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
There is no restriction on the gap or on the leading rows.
The proof uses the [letter-width-four theorem](../four-threes/Proof.md)
at $q\le4$, so suppose $q\ge5$. Put
$$
    \rho=\nu-(1^m),\qquad R=|\rho|=m+2,\quad k=\ell(\rho)=R-N,\quad
    f=m-k=N-2,\quad C_*=N-q+2 .
$$
The number of ones of $\nu$ is $f$, and $C_*$ counts boxes after
column two below the first row. Take $b>a\ge R$ since equal orders
are immediate and the source vanishes at $a<R$ by Pieri.

## 1. Reducing to occupied sites

Use the characters $K_{n,c}$, $P_{s,c}$ and $Y_{n,c}$ from
[the occupied calculation](../mean-two/GeneralRow.md#1-statement-and-notation).
In particular, with $G(n,t)=\operatorname{Sym}^t(\operatorname{Sym}^n\mathbb C^2)$,
$$
                 Y_{n,c}=\sum_{s=R}^{\min(n,2m+2)}
                                       G(c,n-s) P_{s,c}.
$$
The theorem will follow by comparing the occupied terms individually.

Indeed by [the terminal-cut argument](TwoFirst.md#1-the-determinant-and-the-shear-calculation)
the final cut in every positive shuffle must be $m$ at every inner
degree. At $c\ge R\ge q-1$ the first cut is zero, so only $(t,h)=(m,0)$
can contribute to the correction. Thus
$$
               K_{b,a}-K_{a,b}\succeq Y_{b,a}-Y_{a,b}.                       \tag{1}
$$
For precision the [correction argument](../hook-classification/Proof.md#2-the-criterion-at-every-gap)
states $q\le m+1$. At the two extra widths its proof still applies.
The exclusion of other shuffles above is uniform in the number of sites.
The centered type $\rho$ has width at most $c$, so its site cap is
automatic and the maximal first-letter slice still computes the
action on the sole surviving shear row. Its binary index is $nc-2$.
At a start $M\ge2$ and $J\le c$ the evaluation kernel has twist
$Mc-2-J\ge c-2$. Thus [the exact correction](../third-width-transfer/Proof.md#5-the-exact-formula)
holds. In the resulting character difference, the string length is
$E\ge(M-1)a-1\ge25$, excluding every exception in Theorem 2 of the
correction argument. This proves (1).

For $s>a$ only the target term occurs. At $s=R$ the comparison is
proved in [the determinant calculation](TwoFirst.md). Now take
$$
      s=m+1+r,\qquad 2\le r\le m+1,\qquad s\le a .
$$
Since $s>R$, [the binary-line calculation](LineSlice.md) gives
[the expansion (10)–(11)](../mean-two/GeneralRow.md#5-why-the-relations-separate)
for $P_{s,c}$ and generation through degree $s$.

Set $x=a-s,\ y=b-s$. At $x=0$ use multiplication, and at even
gap use [the quotient transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists).
For $1\le x<y$ and odd gap the factor at shift $h=s-g$ in the
occupied comparison is
$$
            D_h=G(s+x,y)G(s,x+h)-G(s+y,x)G(s,y+h).
$$
For each relation block (11) there the comparison follows from
[the two-box supplement](TwoPair.md). The remaining free list has
genuine coefficients $W_h=F_{s,s-h}$ for $0\le h\le s-2$.
At $h=0$ the difference vanishes. The
[positive-twist theorem](../odd-exterior/Proof.md),
[first-twist comparison](../occupied-splitting/Proof.md#5-the-first-positive-twist)
and [adjacent theorem](../adjacent-twists/Proof.md#1-the-result)
give genuine products except possibly at
$$
                  h=1,\qquad x=1,\qquad y=2.
$$
Here $D_1=G(s-1,4)(U_2-U_0)$ in the usual notation
$U_i=\operatorname{Sym}^i\mathbb C^2$, so at worst only the scalar
multiplicity can fall. It suffices to show either
$(U_2-U_0)W_1\succeq0$ or the scalar criterion on the whole free list,
$$
             12s^2(\mathscr T-2\mathscr R)\ge\mathscr J,                    \tag{2}
$$
using the [two-moment notation](../mean-two/EqualMean.md#4-euler-and-free-moments-at-higher-sites).
Indeed $|\nu|$ is even, so the parity of $W_h$ is $s(h+1)$
as required in [the binary rank estimate](../rank-compensation/Proof.md#4-the-binary-estimate).

## 2. Varying the number of ones

Let $V_r(m)$ denote the coefficient at $G(s,c-s+1)$ in the
occupied Euler character at large $c$, with $\rho,r$ fixed.
By the [Euler cancellation](../mean-two/GeneralRow.md#6-the-first-positive-twist)
the Tor terms below the surviving index have degrees at most $s-r$.
Thus $W_1=V_r(m)$, since $r\ge2$. In the notation of
[the continued twists](../hook-generators/Proof.md#2-evaluating-the-occupied-series-at-two-negative-twists)
we have
$$
                    V_r(m)=[u^s](Y_1-U_s Y_0).                              \tag{3}
$$
This evaluation uses only the Euler expansion, for which the shifts
are supported in degrees $2$ through $s$ by the same cancellation.

If $k>N$, the [two-variable coefficient formula and division](../hook-generators/Proof.md#3-eliminating-the-first-two-transverse-variables)
apply to the conjugate partition $(m,k,\theta)$, $|\theta|=N$.
They give $W_1=U_f J$ with $J$ genuine. Since $f\ge1$ this proves
the required first-twist sign.

Henceforth $k\le N$, so $N\ge(m+2)/2\ge13$.
At $r=2,3$ criterion (2) holds by
[the rank estimate](TwoRank.md). Take $r\ge4$.
We will use
$$
                  N+C_*>19 .                                                 \tag{4}
$$
The remaining cases are finite and treated in §3.

Apply the same argument at $m'=m\pm2$, $s'=m'+1+r$, by putting
$\nu'=\rho+(1^{m'})$ (here the prime denotes the new shape).
We have $s'>R$ and $\nu'_{m'}=1$. In a positive shuffle with
final cut $t<m'$ the centered shape has length $m'+1$,
at least $h\ge N-4$ terminal ones and size at most
$m'+R+q-2$. As in [the strip argument](../mean-two/EqualMean.md#3-shifting-two-rows-at-higher-site-counts)
the excess above two in rows past the first two is at most $C_*$,
and the size minus $2(m'+1)+h$ is at most $6-C_*$.
Thus [the strip estimate](../mean-two/Strip.md)
would require
$$
                       N-4\le h\le3+C_*+2(6-C_*)=15-C_* ,
$$
contrary to (4). Hence [the line calculation](LineSlice.md) and
(3) apply at both shifted counts, making $V_r(m\pm2)$ genuine.

For completeness the moving-pole calculation of
[the shift identity](../neighboring-tails/Proof.md#4-three-twists-and-the-shift-identity)
works in (3) at every one of the three counts. No bound comparing
$m'$ to $N$ is needed. Set aside the Vandermonde in **all** variables
after the first in the extraction of $Y_t$ for $t=0,1$. The budget
in these variables is $R=k+N$. Expand all factors involving any such
variable up to that budget, leaving the first-variable denominator
$$
 (1+zx_1)(1+z^{-1}x_1)\prod_{\alpha\in A_t}(1-\alpha x_1),
              \qquad A_0=\{u\},\quad A_1=\{uz,uz^{-1}\}.
$$
Each numerator factor of $u$ costs at least one degree after $x_1$.
At a fixed pole the inverse moving factors have order $u^{-t-1}$
at $u=\infty$. The same bound holds coefficientwise in the Laurent
expansion at $x_1=\infty$, hence also for the polynomial part of
partial fractions. Thus both contributions have $u$-degree at most
$R-t-1<s'$. The original extraction is polynomial in $u$, so we
may compute it at infinity.

At a moving pole the coefficient of $x_1^{m'+q-1}$ depends on $m'$
only through $\alpha^{m'+q-1}$. Extracting $u^{m'+1+r}$ absorbs the
variation of the $u$ power. Thus (3) is of the form
$z^{m'}C_++z^{-m'}C_-$ with rational functions of $z$ independent
of $m'$, including the term with $U_{s'}$.
Consequently
$$
                   (U_2-U_0)W_1=V_r(m-2)+V_r(m+2)\succeq0 .
$$

## 3. The remaining moments

Suppose $k\le N$ and $N+C_*\le19$. Then $24\le m\le36$,
$13\le N\le19$ and $C_*\le6$. We enumerate the tails as
$$
       \nu=(N+2-|\delta|,2+\delta_1,\ldots,2+\delta_l,
                                  2^{w},1^{N-2}),\qquad
           \delta\vdash C_*,\quad l=\ell(\delta),\quad v=1+l,\quad w=k-v.
$$
Here $w\ge6$ since $k=m+2-N$ and $v\le20-N$.
There are no centered increments on $\rho$. Indeed by
[the monomial bound](../neighboring-tails/Proof.md#2-two-centered-restrictions)
the least sum of degrees of $w$ distinct monomials of degrees at least
two on $v$ letters cannot exceed $N-v$ if any increment occurs.
The [finite check](two_remaining.py) finds precisely three triples
$(m,N,\delta)$ satisfying this inequality, by counting
$\binom{v+j-1}j$ monomials in degree $j$.

* At $(24,16,(1,1,1))$ we have $\rho=(14,2^3,1^6)$.
  The [strip estimate](../mean-two/Strip.md)
  has $\Delta=C=0$, so six ones are impossible.
* At $(24,17,(1,1))$ we have $\rho=(16,2^2,1^6)$.
  Six distinct monomials of total degree at most fourteen on three
  letters require at least four quadratics. Their total number of
  occurrences outside the first letter is at least $0+1+1+2=4$,
  already the full budget there. Thus the last two are distinct
  pure powers of degrees at least three, forcing total degree
  at least fifteen.
* At $(24,18,(1))$ we have $\rho=(18,2,1^6)$. At most two
  occurrences of the second letter force four distinct pure first
  powers. The resulting minimum $2+3+4+5+2+2=18$ exceeds sixteen.

In the last two exclusions the budget is the sum of rows two through
$v$ of $\rho$. To justify it, use the restriction in the proof of
the monomial bound. In the higher-factor partition remove one box from
each of its last $w$ rows to get $\eta'$, selecting the exterior type
on the $w$ remaining letters. This gives an $X$ weight $\eta'$,
where $X$ has $v$ letters. Since $\eta'\subseteq\rho$ has at most
$v$ parts, even including all other higher factors the budget applies.

Thus the free and Euler moments agree. The finite check runs
[the exact moment routine](../mean-two/ranksweep.py) of
[the free endpoint calculation](../mean-two/EqualMean.md#5-exact-finite-checks) on all
these shapes. It uses the Euler formulas (5) of
[the equal-size calculation](../mean-two/EqualMean.md#4-euler-and-free-moments-at-higher-sites),
which depend only on the occupied Euler expansion. It checks (2)
at each $m+5\le s\le2m+2$ by integer arithmetic. The
[output](two_remaining.txt) gives 6,530 tests on 267 shapes.

This proves the comparison at every occupied count. By (1) it
gives the stated ordinary inequality. $\square$
