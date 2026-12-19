# The derivative at the next degree

This part extends [Separating high degrees](../cap-separation/Separation.md), abbreviated S. Independent review is pending. We work in characteristic zero.

## 1. Candidate extension

Use $n\ge8$, $p=n-1$, $m=p-1$ letters, $D=2n-4=2p-2$. Take centered sites $v_1,\ldots,v_p$ and a degree $n$ donor $x$. On $V_n\otimes(R_p)_D$ the proposed kernel character of $\prod_i E_{v_i x}$ is still
\[
                  \sum_{q=n}^D s_{(q,n)}I_{n-2}(D-q).
\]
The restriction to at most $m$ rows is retained. This is one degree beyond S (17).

Write $J_i$ for the ideal of the coordinates at site $i$. In degree $2p-1$, for at least five centered arguments, the spaces $J_i^p$ are independent. In the proof of S Section 4.1 the least degree $b\ge p$ leaves at most $p-1$ derivatives with the chosen argument fixed. The remaining capacity is at least $4(p-1)-2(2p-1-b)\ge b$, including equality in the possible individual counts.

Call a polynomial high on a specified centered tuple if it lies in the sum of these $p$th powers. We use this elementary observation on either $m$ or $p$ sites. If a high polynomial of degree at most $2p-1$ restricts to zero when site $l$ is zero, then the restrictions of the individual summands are zero by directness on one fewer site. Its transverse derivative there is still high on the remaining tuple. For the summand at $h\ne l$ use coordinates including $h,l$ and adjust a third site. The derivative preserves the power at $h$. The choice of adjustment makes no difference since the restriction is zero. For the summand at $l$ the derivative is zero. In particular a high polynomial on $m$ centered arguments vanishing to order two at every zero argument must vanish. Each of its summands also vanishes twice at every other zero by applying directness to these derivatives. In $m-1$ independent positions including $h$ that requires $p+2(m-2)>2p-1$ letters.

## 2. The two possible low terms

Take a kernel element $F$ and set $H_j=E_{v_j x}F$. Use the $m$ sites $z_i$ other than $j$ as independent variables. In site degree $D+1=2p-1$ the ordered transfer argument of S Section 8.1 leaves only the following terms outside individual powers $J_i^p$.

* Two sites have degree $p-1$, and one other site has degree one.
* One site has degree three, and every other site has degree two.

Indeed $i(p+1-i)\le2p-1$ for $2\le i\le p-1$ only at the endpoints $2,p-1$, and each has one letter to spare. Each separate multidegree must be killed by the remaining transfers.

Put $S_z=\sum_i z_i=-v_j$. The first kind of term for a pair $h,l$ has the form
\[
             (S_z-z_h-z_l)\cdot f(x;z_h,z_l)
\]
by symmetry in the other sites. The same vector polynomial $f$ is used for every pair and every omitted index, symmetric in the pair, of degree $p-1$ at each site and $p$ in $x$. Its two-site test satisfies
\[
                         E_{z_h x} E_{z_l x} f=0 .                 \tag{A}
\]
To see this fix the linear site $t$ of a multidegree and transfer first to $h,l$. Transfer next to $t$, which is injective since the donor still has degree $p-2>1$. Transfers to the empty sites are also injective. Thus the pair of transfers kills $z_t\cdot f$, which gives (A) by independence of $z_t$.

Write $Q_i$ for the second kind of term with cubic at $i$ and $Q=\sum Q_i$. At $S_z=0$, the whole $H_j$ is zero and the first kind has become high. Thus $Q$ is high on this centered tuple. Each argument occurs at least twice, so Section 1 forces $Q=0$ on the centered tuple.

## 3. Recovering a vector from the cubic terms

For arbitrary directions $z_i$ and scalars $c_i$ with $\sum_i c_i z_i=0$ and all $c_i\ne0$, substituting $c_i z_i$ and dividing by $\prod c_i^2$ gives
\[
                             \sum_i c_i Q_i(z)=0 .
\]
There is a vector polynomial $P$ with $Q_i(z)=z_i\cdot P(z)$ simultaneously for all $i$. Indeed put the $m$ columns $z_i$ in a square matrix $Z$ and solve $Z^{\mathsf T}P=(Q_i)_i$ by Cramer's rule. On the dense open subset of the determinant hypersurface where rank is $m-1$ and all dependence coefficients are nonzero, the displayed equation makes the system consistent. Every numerator vanishes there, hence is divisible by the irreducible determinant. This proves polynomiality. Uniqueness on invertible matrices gives symmetry in the sites and degree two in every site. Permutation symmetry in the original $p$ sites makes $P$ the same for each omitted $j$.

We show $P=0$. Now $Q=S_z\cdot P$. Summing $H_j$ over $j$ gives zero. The sum of the first kind of terms over the choices of $j$ is high on the original tuple, since modulo high terms each pair gives $-v_j\cdot f(v_h,v_l)$ and $\sum_{j\ne h,l}v_j=-v_h-v_l$. Thus
\[
                         \sum_j v_j\cdot P(v_{\ne j})
\]
is high. It vanishes when $v_j=0$. Its first transverse derivative there is $u\cdot P(v_{\ne j})$ for arbitrary $u$, since all the other summands use $v_j$ twice. By Section 1, $P$ is high on the centered $m$ sites, so its quadratic degrees force its restriction to vanish.

On independent sites $P$ consequently has the form $\det(Z)^2 B(x)$ by the argument in S Section 8.2. Since each $Q_i$ is separately killed by the product of the remaining transfers, $Z^{\mathsf T}(\prod_h E_{z_h x})P=0$. The matrix is generically invertible. Polarization of $B(x)$ with one free slot is injective, so $B=0$.

## 4. Recovering the two-site terms

Modulo high terms on the original tuple we now have
\[
                       H_j\equiv -v_j\cdot\sum_{h<l}f(x;v_h,v_l).
\]
The extra pairs involving $j$ already contribute a power at least $p$ at $j$. Since the donor derivatives commute and preserve high terms, for distinct $i,j$ we obtain
\[
 \sum_{h<l}\big(v_j\cdot E_{v_i x}f(x;v_h,v_l)
              -v_i\cdot E_{v_j x}f(x;v_h,v_l)\big)
                      \ \in\ \sum_t J_t^p .                         \tag{B}
\]

Fix four distinct indices $h,l,i,j$ and three further ones $a,b,c$. Apply paired derivatives from $a$ to $h$ and $b$ to $l$ each $p-2$ times. Apply one from $c$ to each of $h,l,i,j$. The $2p$ derivatives touch the seven sites
\[
                     p-1,\ p-1,\ 1,\ 1,\ p-2,\ p-2,\ 4
\]
times respectively. Each count is below $p$. Thus the right side of (B) gives zero at total order $2p$. On the left only the pair $h,l$ can survive, since each pair requires at least $p-1$ touches at each of its sites. On that pair these derivatives give the full polarization in four independent arguments, because the three compensating indices are absent. The bracket for the pair therefore vanishes identically.

Thus $f$ has symmetric partial derivatives in $x$. It is the donor gradient of $G=x\cdot f/(p+1)$ by Euler's identity. By (A) the donor gradient of $E_{z_h x}E_{z_l x}G$ vanishes. This expression has positive donor degree $p-1$, hence is zero. But these two transfers on $G$ are injective. The sending degrees are $p+1,p$, and both receiving degrees are $p-1$. Hence $G=f=0$.

We conclude each $H_j$ is a sum of high terms on the independent sites other than $j$. The sum over $j$ is zero and the high powers are direct by Section 1. The contraction and inversion in S Section 8.3 now give the claimed formula.

## 5. Application to the ordinary comparison

The double-polarization argument S (18) also extends one degree to $T=n-4$. The reserved block of degree $d\ge2$ leaves $m'\ge d+4$ sites. At each other block the lower bound for the sending degree after transfer is $4+d+d_i-k_i\ge d_i+k_i$ since $k_i\le3$. The last scale space has dimension $m'-3\ge3$, which is enough for the same three mixed pairs. The one-step transfers there remain injective.

Consequently at $L=3a-1$, $a\ge7$, the character $X$ of S (12) is nonnegative on the required alphabet at the adjacent step $n=a+1$. The cap corrections in S (14) still hold, since $L<2(a+1)+n-2$ and $T=a-3\le a-2$. Formula (15) reduces to
\[
       K_n-C_n=[s_\mu]\left(X-\sum_{q\ge a+2}h_q Z_{a,L-a-q}\right).
\]
In particular this yields the ordinary comparison for $b\ge a\ge7$ and $L=3a-1$ whenever $\lambda_2\le a+1$. Indeed all subtracted terms have width at least $a+2$, and subsequent inner increments vanish. More generally it suffices that no indicated strip leaves a constituent of the corresponding quotient, for this first increment.

For wider tails S (5) still excludes $E=p-3$ at $N=a+2$. The [full comparison](Comparison.md) uses a replacement for the missing copy and a different separation argument to cover these tails and all later increments.
