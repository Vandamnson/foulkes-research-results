# A weighted comparison up to the first two large sites

Research draft of 31 December 2026, developed with OpenAI Codex.
Characteristic zero. Independent mathematical review and formal
verification are pending.

## 1. Statement

Let $2\le a<b$ and let $\lambda=(ab-d,\mu)$ be a partition with
$d=|\mu|$ and $h=\ell(\mu)$, where $2\le h\le a-1$. The cases
$h<2$ are equality by the binary calculation, and $h\ge a$ have
zero source by Pieri. Write
$$
 \beta=\mu-(1^h),\qquad
 D=[s_\lambda](h_b[h_a]-h_a[h_b]).
$$
Assign any real costs $1=p_1\le\cdots\le p_h$ to an alphabet
$W=(w_1,\ldots,w_h)$. Write $\Omega_j$ for the sum of the $j$
least costs of **distinct** monomials, including the constant.
Cost means the scalar product of the exponent vector with $p$.

**Theorem (proposed).** If some such costs satisfy
$$
              p\cdot\beta < C=a+h+\Omega_{h-1},                    \tag{1}
$$
then $D\ge0$. In this range there is also an exact formula (5)
for the difference, using only one large site at a time.

The [minimum cost calculation](../minimum-difference/Proof.md)
uses $L=h+1$. It shows that no degree cap removes a coefficient
at cost below $B=a+\Omega_h$. This already follows from a test in
[the odd-cap argument](../odd-cap/Cap.md). Here
$$
                 C-B=h-(\Omega_h-\Omega_{h-1})\ge1
$$
by using the powers of $w_1$. We thus pass the first possible cap
loss, allowing it to be nonzero. All costs one give
$d\le a+3h-3$. The principal interest is in unequal costs. The
condition can involve tail size quadratic in the height.

We use the mixed differences in the earlier
[transfer argument](../polarized-quotient/Comparison.md) and
[mixed differences draft](../mixed-layers/Proof.md). The step
here is to count the excluded sites by exterior powers. A bound
on the remaining distinct monomials shows exactly which terms may
be dropped in (1). We handle the first-row straightening signs
separately. No unrestricted sign is asserted.

## 2. Centered increments

Use graded characters in $W$, taking each coefficient in finite
degree. Set
$$
  P_c=\sum_{j=1}^c h_j,\qquad P=\sum_{j\ge1}h_j,\qquad
  K=\prod_{w\in W}(1-w),\qquad G_r=K h_r[P].
$$
For $r\ge2$ the character $G_r$ is effective. In fact it is the
character of the joint derivative kernel in $\operatorname{Sym}^r P$
when derivatives in a linear site are set to zero.

To see this, work first with $r$ sites admitting constants, so the
space is $\operatorname{Sym}^r(1+P)$. The simultaneous derivatives
act as derivatives in the mean coordinate after splitting off the
space of centered tuples. The mean is fixed by permutations of
sites, so taking the kernel removes the factor $1/K$. Multiplication
by one constant site embeds the analogous space with $r-1$ sites.
This commutes with the derivatives and its quotient is
$\operatorname{Sym}^r P$. Every vector in the joint kernel of
the quotient lifts to one in the joint kernel upstairs. Indeed
the derivatives of any representative form a closed polynomial
one-form in the mean coordinate of the $r-1$ sites, with coefficients
in their centered space. It has an invariant primitive by integration
along radial lines, which one subtracts. This uses $r-1\ge1$.
Subtracting the two characters gives $G_r$ as claimed.

Two consequences matter.

* For $n>m\ge2$ the following character is Schur-positive.
  $$
                    h_{m+1}G_n-h_{n+1}G_m .                       \tag{2}
  $$
  This is [the singleton transfer](../polarized-quotient/Comparison.md),
  equation (5), with the cap dropped. Write $z$ for the donor
  variables and $[w]$ for a linear site. Apply
  $(\sum_w [w]\partial_{z_w})^{n-m}$ to the donor of degree $n+1$
  and $m$ positive sites. It commutes with the simultaneous
  derivatives in the quotient. With the nonlinear sites fixed,
  the degree $t$ in the linear sites is at most $m$. In the
  two-position $\mathfrak{sl}_2$ action the initial weight
  $n+1-t$ is at least $n-m$. Hence the displayed power of the
  lowering operator is injective by the weight strings. This
  proves (2).
* If $s_\xi$ occurs in $G_r$, let $u=\ell(\xi)$ and
  $\gamma=\xi-(1^u)$, padded with zeros. Then $1\le u\le r-1$ and
  $$
                 p\cdot\gamma\ge \Omega_{u+1}+r-1-u.               \tag{3}
  $$
  Indeed the mean splitting gives the difference in stable
  centered multiplicities between $r$ and $r-1$ sites. Equivalently
  it is the corresponding ordinary outer increment at a common
  sufficiently large inner degree with tail $\xi$, by first-row
  extraction. The length bound follows from the centered space of
  dimension $r-1$ and the constant term vanishes. In
  [the column formula](../minimum-difference/Proof.md), (4),
  the subtraction leaves $u+1+i$ distinct marks and exactly
  $r-u-1-i$ nonconstant unmarked sites for some $i\ge0$. This
  costs at least $\Omega_{u+1+i}+r-u-1-i$, which suffices since
  each further distinct monomial costs at least one.

## 3. The exact subtraction

Define the following coefficient even when the first row is short.
$$
 F(r,c)=[s_\mu]K h_r[1+P_c].
$$
By ordinary Weyl extraction on one more variable, this uses the
shifted exponents of $(rc-d,\mu)$. It gives the actual
multiplicity when $rc-d\ge\mu_1$. Otherwise it is zero for a
repeated shifted exponent and has the sign of the straightening
permutation when all shifted exponents are distinct and nonnegative.

For $n\ge a$, $F(h,n)=0$ under (1). Indeed
$$
 |\beta|\le a+\binom h2,\qquad
 hn-d\ge(h-1)a-h-\binom h2\ge0,
$$
using $\Omega_{h-1}\le\binom{h-1}2$ and $a\ge h+1$. The shifted
exponents are all positive. Straightening would still require $h+1$
rows, impossible for $h$ sites by Pieri.

Write
$$
 \begin{aligned}
 U_c&=\sum_{v\ge c} h_v,\qquad
 A_{m,j}=e_j[U_{m+1}]-e_j[U_{m+2}],\\
 X(n,m)&=F(n+1,m+1)-F(n,m+1)-F(n+1,m)+F(n,m).
 \end{aligned}
$$
The character $A_{m,j}$ selects $j$ distinct monomials of degrees
at least $m+1$, at least one exactly $m+1$. Multiplying the generating
series of $h_r[P]$ by $\sum_{j\ge0}(-t)^j e_j[U_{m+1}]$
gives that of $h_r[P_m]$. Thus
$$
 X(n,m)=[s_\mu]K\big(h_{n+1}[P_{m+1}]-h_{n+1}[P_m]\big)
       =[s_\mu]\sum_{j=1}^{n+1}(-1)^{j-1} A_{m,j}G_{n+1-j}.      \tag{4}
$$

We claim that under (1) the result is
$$
 \boxed{
 D=F(b,h)-F(a,h)+
   \sum_{m=h}^{a-1}\sum_{n=a}^{b-1}
            [s_\mu](h_{m+1}G_n-h_{n+1}G_m).}                     \tag{5}
$$
Indeed before truncation replace the summand by
$X(n,m)-X(m,n)$. This is exact by double telescoping and
$F(h,b)=F(h,a)=0$. It remains to justify keeping only $j=1$ in (4).

## 4. Cost of the exterior corrections

Suppose $m,n\ge h$ and the $j$th term of (4) gives a nonzero
coefficient, for $j\ge2$. We claim
$$
      p\cdot\beta\ \ge\
      jm-h+n+\Omega_{\max(1,h-j+1)}.                             \tag{6}
$$
If $r=n+1-j\ge2$, there is some $\xi$ from $G_r$ such that
$\mu/\xi$ is obtained by adding $j$ horizontal strips of size at
least $m+1$ each. Indeed $A_{m,j}$ is a direct summand of the
corresponding tensor product summed over the possible degrees, by
antisymmetrizing distinct factors. Pieri gives $h-j\le u=\ell(\xi)
\le h$. After removing first columns the cost still increases by
at least $j(m+1)-(h-u)$, since precisely $h-u$ boxes of those
strips were in the first column. Add this to (3) to get (6).

For $r=0,1$ one has $j\ge n\ge h$. The series $G_0=K$ and
$G_1=1-K$ can have signs. Using only total degree gives
$p\cdot\beta\ge j(m+1)-h\ge jm-h+n$, also (6).

The right side of (6) is smallest at $j=2$. The saving from
decreasing the subscript of $\Omega$ is at most $h-2$ by the
powers of a cheapest letter, whereas $m\ge h$. For $h\le m<a$
and $a\le n<b$ the lower bound is at least $C$. After interchanging
$m,n$ the same argument gives a bound at least $2a+\Omega_{h-1}$
which is strictly larger. Thus all the terms with $j\ge2$ vanish
in both orientations. The surviving factors
$A_{m,1}=h_{m+1}$ and $A_{n,1}=h_{n+1}$ give (5).

## 5. The two smaller first rows

It remains to handle the first two terms in (5). If $\beta_2=0$,
the whole difference $D$ vanishes by the [binary and ones
calculation](../minimum-difference/Proof.md), Section 5. Assume
$\beta_2\ge1$. Write $t_r=rh-d$.

If $t_a\ge\mu_1$, the two shapes are legal and
$F(b,h)\ge F(a,h)$ by multiplication by a highest pure power
in the symmetric algebra on degree-$h$ forms. Otherwise the same
inequality holds if
$$
                    t_a\ge\beta_2-1,\qquad t_b\ge\beta_1.         \tag{7}
$$
Indeed $t_b\ge\mu_1-1$ gives a legal shape or a repeated exponent.
The lower bound $t_a\ge\mu_2-2$ gives a repeated exponent or
exactly one swap when the first row is too short. Its virtual
coefficient is then nonpositive.

First suppose $h\ge3$. Since $\beta_2\ge1$, replacing the last
of $1,w_1,\ldots,w_1^{h-2}$ by $w_2$ in the estimate of
$\Omega_{h-1}$ gives
$$
  |\beta|\le a+\binom h2-(h-3).
$$
In detail, $p\cdot\beta\ge|\beta|+p_2-1$ and the replacement
bounds $\Omega_{h-1}$ by $\binom{h-1}2+p_2-(h-2)$. Use (1)
and integrality. Now $t_a-\beta_2+1\ge(a-1)h+1-3|\beta|/2$.
Already using $|\beta|\le a+\binom h2$ gives at least
$(h^2-3h-2)/4\ge-1/2$, so the first inequality of (7) holds.
Also
$$
 t_b-\beta_1\ \ge\ (b-1)h-2|\beta|+1\ \ge\ 2h-7 .
$$
Thus (7) holds unless $h=3$ and every bound here is tight,
which requires $a=4,b=5,\beta=(6,1,0)$. Directly its two
virtual coefficients both vanish, as checked below.

Now let $h=2$. Then $|\beta|\le a+1$, $t_a\ge a-3$ and
$t_b\ge a-1$. For $a\ge4$,
$\beta_2\le\lfloor(a+1)/2\rfloor\le a-2$. For $a=3$ the
first part of (7) can fail only at $\beta=(2,2)$. For both ranges
the second part can fail only for $b=a+1,\ \beta=(a,1)$.

* At $\beta=(a,1)$, $b=a+1$, the two lists to straighten are
  $(a-3,a+1,2)$ and $(a-1,a+1,2)$. On the source a swap gives
  $(a,a-2,2)$, singular if $a=3$. On the target a swap gives
  $(a,a,2)$. By the even-row expansion of $h_r[h_2]$ each signed
  value is $-1$ if $a$ is even and zero otherwise.
* At $a=3,\beta=(2,2)$, straightening $(0,3,3)$ gives
  $(2,2,2)$ with positive sign. The second virtual coefficient
  is zero, by singularity at $b=4$ and by the odd parts of
  $(2b-6,3,3)$ when $b\ge5$. Thus the smaller difference can
  genuinely be negative. Here $D\ge0$ directly because the
  actual source at tail $(3,3)$ vanishes at $b=4$ and retains
  its value for every $b\ge4$. In the first-row formula a site
  of degree $>3$ could not contribute to type $(3,3)$ even after
  multiplication by any component of $K$, by horizontal Pieri.

The finite calculations used here are as follows. The columns are
the actual source and target followed by the two virtual terms.

| $a$ | $b$ | $\mu$ | $S$ | $T$ | $F(a,h)$ | $F(b,h)$ |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 4 | $(3,3)$ | 0 | 0 | 1 | 0 |
| 4 | 5 | $(7,2,1)$ | 1 | 2 | 0 | 0 |

For reproduction, [the calculation](compare.py) uses
$[s_\mu]K h_r[1+P_c]$ in each column. Equivalently expand the
$r$th complete function by Newton recursion, then take the
ordinary alternant on $h+1$ letters. The missing first exponent
is determined by the total degree. The even-row identity used
above is Littlewood's identity
$\prod_{i\le j}(1-z_i z_j)^{-1}=\sum_\rho s_{2\rho}(z)$.

This proves the theorem by (2) and (5).

## 6. An example with a genuine loss

Take $a=6,b=7,\mu=(11,5,1,1,1)$, so $h=5$ and
$\lambda=(23,11,5,1,1,1)$. With $p=(1,1,2,2,2)$ the cost is
$14$ and $\Omega_4=4$, so $C=15$. Equal costs would give
$C=14$ and fail the strict test. The [calculation](compare.txt)
gives $S=14,T=41$. The unrestricted centered multiplicity for
seven sites is $57$, so the degree cap removes $16$ copies.
The two terms of (5) contribute $19-2$ and $10$, giving $27$
as required.

The [exterior comparison](Exterior.md) extends the positivity of
(2) to each separate order of (4) while both residual site counts
are at least two. The terms enter with alternating signs. A uniform
comparison beyond the range (1) remains open here.
