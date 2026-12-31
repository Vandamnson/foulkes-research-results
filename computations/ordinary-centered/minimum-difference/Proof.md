# The least cost at which ordinary Foulkes multiplicities differ

Research draft of 31 December 2026, developed with OpenAI Codex.
Independent mathematical review and formal verification are pending.
We work in characteristic zero. This refines the [one-box
embedding](../weight-faces/Embedding.md) by treating all positive
prices and all heights at once. See [Padding.md](Padding.md) for
applications to the encoded coefficients.

## 1. Statement

Fix integers $2\le a<b$ and $1\le L\le a$. For
$\lambda\vdash ab$ of length exactly $L$ put
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
 \qquad D=T-S.
$$
Delete the first column and then the first row to obtain
$\beta=(\lambda_2-1,\ldots,\lambda_L-1)$, dropping zeros. Thus
$$
  \lambda=(ab-L+1-|\beta|,\ 1+\beta_1,\ldots,1+\beta_{L-1}),
$$
where missing parts of $\beta$ are zero. Restrict to $\ell(\beta)\le r$.
Use an alphabet $W=(w_1,\ldots,w_r)$ with positive costs in increasing
order, allowing ties. Normalize $1=p_1\le\cdots\le p_r$. Write
$\operatorname{cost}(\beta)=p\cdot\beta$. For each $m$ let $\Omega_m$
be the sum of the $m$ lowest costs of **distinct** monomials in $W$,
including the constant, with $\Omega_0=0$. Put
$$
 N=a-L,\qquad s=\Omega_L-\Omega_{L-1},\qquad
 A=\Omega_L+N+1,\qquad B=\Omega_{L-1}+a.
$$
The cost of a monomial is the scalar product of its exponents with $p$.
Powers of $w_1$ give $s\le L-1$ and $B-A=L-1-s\ge0$.

**Theorem (proposed).** For $L\ge3$ and $r\ge2$,
$$
 \boxed{\displaystyle
 \min_{\lambda:\,D\ne0}\operatorname{cost}(\beta)
     = A+\max(0,p_2-L+1).}                                    \tag{1}
$$
Every nonzero difference attaining this minimum is strictly positive.
The minimum is taken at the fixed parameters and alphabet above. If
$L\le2$ or $\ell(\beta)\le1$, the difference vanishes, as recalled
in Section 5.

Here are all the coefficients on the minimum layer. At costs below
(1) all differences are zero.

1. If $p_2\ge L-1$, the only nonzero coefficient is $1$ at
   $$
        \beta=\left(\binom{L-1}{2}+N+1,\ 1\right).
                                                                    \tag{2}
   $$
2. If $s=1$, the only nonzero coefficient is $1$ at
   $\beta=(N+2,1^{L-2})$.
3. In all other cases $1<s<L-1$. Group variables by equal cost.
   Write $W_1$ for the group of cost one. Let $F$ be the set of all
   monomials of cost strictly below $s$ and $J$ the set of those of
   cost $s$. Form the following character on the product of the general
   linear groups of the equal-cost blocks.
   $$
     \left(\prod_{u\in F}u\right)
      e_{L-|F|}\!\left[\sum_{u\in J}u\right]\,
      h_{N+1}(W_1).                                              \tag{3}
   $$
   The coefficient for $\beta$ is the multiplicity of its consecutive
   blocks as Schur labels in (3). Every constituent of (3) concatenates
   to a partition giving a legal $\lambda$.

In particular, with $r\ge L-1$ and all costs one, the least
number of boxes below the first row at which a difference can
occur at height $L\ge3$ is $a+L-1$. At that number the unique
nonzero difference is one, at
$$
  (ab-a-L+1,\ a-L+3,\ 2^{L-2}).
$$

The result concerns the beginning of the support of a signed
difference. It gives no assertion about its sign everywhere. In
particular it does not settle the unrestricted ordinary conjecture.

## 2. Extracting the first column and the first row

The convention for the first column agrees with the [ordered mixed
alphabet](../weight-faces/Original.md). We derive the coefficient
formula directly. Let $mc=ab$, with $m$ the number of slots and $c$
their degree. Put $\mu=\lambda-(1^L)$. Expanding the Jacobi–Trudi
determinant for $\lambda'=(L,\mu')$ along its first row and applying
the standard involution gives
$$
       s_\lambda=\sum_{i\ge0}(-1)^i e_{L+i} h_i^\perp s_\mu.
$$
Indeed the minor in column $i+1$ before the involution is the skew
Schur function for $\mu'/(1^i)$. Here $f^\perp$ is adjoint to
multiplication by $f$ in the Hall inner product.

For an alphabet $Z$ one has
$$
  (e_j^\perp h_m[h_c])(Z)
      =e_j[h_{c-1}(Z)]h_{m-j}[h_c(Z)] .
$$
To see this, adjoining one odd letter $y$ replaces each power sum
$p_d(Z)$ by $p_d(Z)+(-1)^{d-1}y^d$. The coefficient of $y^j$
then applies $e_j^\perp$, by the Schur coproduct and involution
on the last alphabet. In the generating series for the plethysm,
a slot with $y$ is a degree-$(c-1)$ monomial in $Z$ times $y$,
and can be used only once. A slot without $y$ is unrestricted.
Equivalently the substitution sends $p_d[h_c]$ to
$h_c(Z^d)+(-1)^{d-1}y^d h_{c-1}(Z^d)$, giving the same formula.

Take $Z=(x,W)$, which has at least $\ell(\mu)$ letters. Extract
$s_\mu$ by the alternant. Since the total degree determines the
power of $x$, set $x=1$ after including its Weyl factors. Define
$$
 \begin{aligned}
  R_c&=\sum_{h=0}^c h_h(W),\qquad
  H_{j,c}=\sum_{t=0}^{j} h_t[R_c-1],\\
  \Delta_W&=\prod_{u<v}(1-w_v/w_u),\qquad
  K_W=\prod_{u=1}^r(1-w_u).
 \end{aligned}
$$
An empty sum for $H_{j,c}$ is zero. This gives
$$
  [s_\lambda]h_m[h_c]
    =[W^\beta]\Delta_W K_W
      \sum_{i\ge0}(-1)^i h_i(1,W)
       e_{L+i}[R_{c-1}]\,H_{m-L-i,c}.                           \tag{4}
$$
Thus the $i$th term chooses $L+i$ distinct monomials of degrees at
most $c-1$ and a multiset of at most $m-L-i$ nonconstant monomials
of degrees at most $c$. Call the former marked and the latter
unmarked. Constant unmarked slots fill the unused positions.
The factors $\Delta_W,K_W,h_i(1,W)$ never reduce cost. The terms
of cost zero in $\Delta_W$ form exactly the Weyl product within
equal-cost groups. The other two factors have constant term one
and every other term has positive cost.

## 3. The first possible change

In (4) subtract the source $(m,c)=(a,b)$ from the target $(b,a)$,
pairing identical choices of monomials for each fixed $i$. This is
done before the sign $(-1)^i$ is applied.

* A choice left in the target uses at least
  $\max(N+1-i,0)$ nonconstant unmarked monomials. Its cost is at
  least
  $$
      \Omega_{L+i}+\max(N+1-i,0)\ \ge\ A+i(s-1).
  $$
* A choice left in the source has a marked monomial of degree at
  least $a$ or an unmarked one of degree at least $a+1$. Its cost
  is at least
  $$
     a+\Omega_{L+i-1}\ \ge\ B+is .
  $$

This proves equality below $A$. It also explains the connection
with the [earlier degree-cap test](../odd-cap/Cap.md). At odd base
one, its Section 1 has $H=a$ and $M=L-1$. The greedy removal of
$a$ boxes drops cost by at least $a$ whenever such removal is
possible. Hence cost below $B$ already suffices in that test to
exclude a loss at the target cap. The computation here determines
when a difference first appears, including the cancellation possible
at $A=B$.

For clarity, at cost below $B$ **both** multiplicities agree with
their individual limits as inner degree grows with the lower tail
fixed. In each summand of (4) a newly allowed marked monomial would
have degree at least $a$ and a newly allowed unmarked one degree at
least $a+1$. The same lower bound applies. Thus $D\ge0$ below $B$
also follows from monotonicity of the unrestricted centered invariant
spaces in the number of sites, as in Section 2 of the earlier test.

## 4. The coefficients at cost $A$

Suppose first $1<s<L-1$. The only contribution at cost $A$ has
$i=0$ in the target. The marked selection uses all of $F$ and
$L-|F|$ elements of $J$. All their degrees are at most $L-1\le a-1$.
The $N+1$ unmarked monomials must all be single letters of $W_1$.
The target has enough slots since $b\ge a+1$. After the cost-zero
Weyl factors this is precisely the block extraction in (3).

Formula (3) is a nonzero genuine character. Both monomial spans are
stable under the block groups and the product over $F$ is the
determinant of its span. To check dominance between blocks, consider
the difference of the two symmetric sums in (4) before multiplying
by $\Delta_W K_W$. It has no term below $A$. Its cost-$A$ part
is (3). If a monomial there has a strictly larger exponent on a more
expensive letter than on a cheaper one, swapping the two produces a
nonzero monomial below $A$, impossible by symmetry. Thus the highest
weights in (3), already dominant within blocks, concatenate to
partitions. Each choice of $L$ marked monomials is downward closed
under divisibility, since every proper divisor costs strictly less.
It includes the constant. Each variable used occurs by itself among
these monomials, so at most $L-1$ variables occur. All letters of
$W_1$ already occur, since $s>1$. Hence the unmarked selection
cannot increase this count.

Suppose $s=1$. Then $B>A$ and there are at least $L-1$ letters
of cost one. In the target only $0\le i\le N+1$ can contribute at
$A$. The marked selection consists of the constant and $L+i-1$
distinct letters of cost one. The unmarked selection uses $N+1-i$
letters of cost one, with repetitions permitted. Thus the cost-$A$
character before the block Weyl product is
$$
    \sum_{i=0}^{N+1}(-1)^i e_{L+i-1}(W_1)h_{N+1-i}(W_1)
       =s_{(N+2,1^{L-2})}(W_1).
$$
The equality is the hook expansion of Jacobi–Trudi and includes
zero elementary functions when the alphabet is too small.

Suppose $s=L-1$. Equivalently $p_2\ge L-1$, since if $p_2<L-1$
the first $L-1$ powers $1,w_1,\ldots,w_1^{L-2}$ and $w_2$ all
cost less than $L-1$. Write $v=w_1$, the unique cheapest letter.
The first $L-1$ marked monomials are exactly those powers of $v$.
Only $i=0$ can contribute at $A=B$. A target selection chooses
one further marked monomial, either $v^{L-1}$ or a letter of
price $L-1$. It also uses $N+1$ unmarked copies of $v$. The only
source selection left uses $v^a$ as its further marked monomial,
which is permitted because $b-1\ge a$. There is no nonconstant
unmarked monomial in this selection. Since $a=L-1+N+1$, this
cancels exactly the contribution from $v^{L-1}$. At $p_2=L-1$
the remaining character is
$$
       v^{\binom{L-1}{2}+N+1}\sum_{i:\,p_i=L-1}w_i ,
$$
giving (2).

All the labels just found are legal. Indeed
$|\beta|\le\binom{L}{2}+N+1$ by using the powers of a cheapest
letter to bound $\Omega_L$. Consequently
$$
      L+|\beta|+\beta_1\le L^2+2(a-L)+2\le a^2+2\le ab ,
$$
which is the required comparison of the first two rows.

## 5. The edge with a very expensive second variable

Recall the [two-row and ones calculation](../super-characters/One-two.md),
Section 1. Here is the relevant equality directly. For
$\ell(\beta)\le1$ we can extract (4) using just two even variables
$x,v$. The coefficient at odd degree $j$ before removing the first
column is the character of
$$
       \bigwedge^j\operatorname{Sym}^{c-1}\mathbb C^2
       \otimes \operatorname{Sym}^{m-j}\operatorname{Sym}^c\mathbb C^2.
$$
At $x=1,v=z$ this is zero for $j>\min(m,c)$, and otherwise is
$$
      z^{\binom j2}{c\brack j}_z{c+m-j\brack m-j}_z .
$$
Here the Gaussian polynomial $\left[{u\atop h}\right]_z$ counts
partitions in an $h$ by $u-h$ rectangle. The exterior factor uses $j$
distinct exponents from $0,\ldots,c-1$, from which one subtracts the
staircase. The formula is symmetric in $m,c$ by the Gaussian factorial
formula. Homogeneity therefore gives equality before extraction,
so $D=0$. This covers $L=1,2$ as well.

If $p_2>L-1$, replace $p$ by $p'=(1,L-1,\ldots,L-1)$. Its $A$
is unchanged. Every nonzero difference must have $\beta_2\ge1$,
so its cost for $p$ is at least its cost for $p'$ plus
$p_2-L+1$. The lower bound is attained exactly by (2), since
this is the only label attaining $A$ at $p'$. This proves (1).

The minimum itself extends to nonnegative sorted prices with
$p_1=0$. It equals $p_2$ in that case, by the same condition
$\beta_2\ge1$ and the witness (2). The strict-positivity assertion
for all minimizing labels was only made for positive prices.
