# A finite test for the degree cap using an odd determinant twist

Research draft for independent review, 15 December 2026. Work in characteristic zero. The gap and all numbers of rows can vary.

## 1. Statement

Take $2\le a<b$, $q=b-a$. Pad $\lambda\vdash ab$ to $a$ rows and write $\nu=(\lambda_2,\ldots,\lambda_a)$,
\[
           S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]
Let $I(n,\nu)$ be the multiplicity of the trivial representation of $\mathfrak S_n$ in $\mathbf S_\nu(\mathrm{Std}_n)$ for its sum-zero representation. Choose any positive odd integer $c\le a$. Let $\mu$ be the list of positive differences $\lambda_i-c$ below the first row, and $\beta$ the list of positive deficits $c-\lambda_i$ there, put in decreasing order. Set
\[
        d=\ell(\mu),\quad \eta=(c^q,\beta),\quad
        H=a-c+1,\quad M=\max(0,b-1-|\eta|).
\]
For positive prices $p=(p_1,\ldots,p_d)$ define $\Omega_m(p)$ to be the sum of the $m$ smallest costs $p\cdot u$ for **distinct** $u\in\mathbb Z_{\ge0}^d$. Include the zero vector and count ties with their multiplicities. Put $\Omega_0=0$.

If $\mu_1<H$ (including empty $\mu$), the target cap is automatic. Otherwise take $0<p_1\le\cdots\le p_d$. Remove $H$ boxes from $\mu$ as a horizontal strip, using the first row as much as possible, then the second, and so on. In row $i$ the capacity is $\mu_i-\mu_{i+1}$ with $\mu_{d+1}=0$. Denote the remaining shape by $\theta$. Equivalently $\theta$ is the smallest in dominance order among the shapes remaining after such removals.

**Proposition.** If the target cap removes any multiplicity from $I(b,\nu)$, then $\mu_1\ge H$ and there must exist $b-1$ distinct pairs $(u,v)$ of nonnegative integral vectors in the two alphabet lengths such that
\[
                       \sum u\le\theta,\qquad\sum v\le\eta          \tag{1}
\]
coordinate by coordinate. Thus infeasibility of (1) proves
\[
                         S\le I(a,\nu)\le I(b,\nu)=T .              \tag{2}
\]
This is a sufficient test for the ordinary inequality. For a check on the converse, at $(a,b,c)=(5,6,3)$, $\lambda=(18,6,3,3,0)$, (1) is feasible. Indeed $\theta=(0)$, $\eta=(3,3)$, and the five deficit vectors $(0,0),(1,0),(0,1),(2,0),(0,2)$ suffice with zero positive parts. The [exact check](verify.txt) gives $(S,I(a,\nu),T,I(b,\nu))=(1,1,3,3)$, so there is no cap loss.

In particular (2) holds in each of the following cases.

1. $\mu_1<H$.
2. Some positive increasing (allowing ties) prices give
\[
                             p\cdot\theta<\Omega_M(p).              \tag{3}
\]
3. Some such $p$ and arbitrary positive prices $z$ for the entries of $\eta$ give
\[
                     p\cdot\theta+z\cdot\eta<\Omega_{b-1}(p,z),    \tag{4}
\]
where the right side uses the concatenated list.

At equality in (3) with $M>0$, the same conclusion holds if no set of $M$ distinct vectors of total minimum cost has vector sum $\theta$.

## 2. Centered invariants

For clarity recall why the first two inequalities and the upper bound $T\le I(b,\nu)$ always hold. A highest vector in $\operatorname{Sym}^n(\operatorname{Sym}^k V)$ uses $n$ symmetric sites, each homogeneous of degree $k$. Set each first coordinate equal to one. The equations raising any other coordinate to the first become joint translation invariance in all sites. The remaining equations select a highest vector of type $\nu$. Conversely such a polynomial of degree at most $k$ in each site homogenizes back, recovering the first weight $nk-|\nu|$ when the label is a partition. Dropping the degree condition gives the full space of centered invariants, with the stated multiplicity $I(n,\nu)$ by matrix Cauchy. The degree condition is immaterial for sufficiently large $k$ at fixed $\nu$.

Restriction by appending $b-a$ zero vectors to centered $a$-tuples is onto from centered symmetric invariants on $b$ sites. To lift, first extend a polynomial on centered $a$-tuples by subtracting the mean on arbitrary tuples. Express this symmetric polynomial in the positive-degree multisymmetric power sums, use the same expression on $b$ sites and restrict to centered tuples. Appended zeros do not change those sums. Generation follows by expanding products of sums and induction on the number of distinct indices in the orbit sums. The restriction is equivariant for the linear action on coordinates, so it is onto on each type in characteristic zero.

It remains to show $T=I(b,\nu)$ in the test. In that case every centered invariant in type $\nu$ on the larger number of sites already satisfies the site bound. In particular any centered lift within this type can be homogenized to the target.

## 3. The distinct vectors

Use [the mixed identity](../mixed-center/Mixed.md) at base $c$. On the target there are $b$ sites of mixed degree $f=a-c$. The leading positive coordinate can be set equal to one after separating its Weyl factors, since its exponent is determined by the total degree. With $U$ for the other positive letters, $Y$ for the deficits, put
\[
 \begin{split}
 D&=\prod_i(1-U_i)\prod_j(1-Y_j)\prod_{i,j}(1-U_iY_j),\\
 W_f&=\bigoplus_{i,j\ge0,\ i-j\le f}
                    \operatorname{Sym}^i U\otimes\operatorname{Sym}^j Y .
 \end{split}
\]
The dimensions are $d,\ell(\eta)$, and $1+d+\ell(\eta)\le b$. Since the twist is odd,
\[
     T=[s_\mu(U)s_\eta(Y)]\,D\bigwedge^b W_f,\qquad
     I(b,\nu)=[s_\mu(U)s_\eta(Y)]\,D\bigwedge^b W_\infty.           \tag{5}
\]
Here $W_\infty$ includes all $i,j\ge0$. For the second identity raise the inner degree while leaving the tail $\nu$ and the site count fixed. Only the first row increases. Eventually the centered upper bound is attained, and the condition on $i-j$ is vacuous in the two extracted degrees. In both identities the zero mode is present once.

Write $B=W_\infty/W_f$ as the sum of the forbidden types. The difference of the exterior powers in (5) is a sum over $s\ge1$ of $\bigwedge^s B\otimes\bigwedge^{b-s}W_f$. Every signed homogeneous factor of $D$ is a genuine character up to its sign. To prove equality, exclude the requested Schur coefficient even before cancellation. Embed $\bigwedge^s B$ in $B\otimes\bigwedge^{s-1}B$ and select a type $(i,j)$ in the first factor. Necessarily $i\ge H+j$.

Since $\operatorname{Sym}^i U$ embeds in $\operatorname{Sym}^H U\otimes\operatorname{Sym}^{i-H} U$, we may separate exactly $H$ positive letters from this factor, keeping the others in the remaining representation. By Pieri that representation must contain a type $(\delta,\eta)$ for which $\mu/\delta$ is a horizontal strip of size $H$. This is impossible if $\mu_1<H$.

Every such $\delta$ dominates $\theta$, since each prefix has lost at most the greedy number of boxes. Thus $s_\delta$ contains weight $\theta$ by the tableau criterion for dominance. Take a term of torus weight $(\theta,\eta)$ in the remaining representation. Its $b-1$ exterior sites give distinct pairs of exponent vectors. They are distinct within each wedge and across the two wedges since their type sets are disjoint. The tensor factors left over from the separated site and the unsigned part of the prefactor use only nonnegative exponents. This proves (1).

Summing costs proves the obstruction (4). Also at most $|\eta|$ of the remaining sites have $v\ne0$, leaving at least $M$ distinct vectors in the pure positive alphabet. Their cost is at most $p\cdot\theta$, proving (3). At equality their full sum must be $\theta$, by positivity of the prices and the coordinatewise bounds. This proves the last assertion.

## 4. A finite linear relaxation

For exact feasibility only pairs in the finite box $0\le (u,v)\le(\theta,\eta)$ matter. Give each such pair a variable in $\{0,1\}$, impose the two vector budgets and prescribe sum $b-1$. The relaxation to $[0,1]$ is infeasible exactly when a strict inequality (4) exists.

Indeed put $L=b-1$, $\tau=(\theta,\eta)$. Consider the closed upward convex hull of sums of $L$ distinct vectors in the nonnegative lattice. One may restrict to $[0,L-1]$ in each coordinate before adding the nonnegative orthant. If a selected vector exceeds the box, some point on the corresponding axis of height at most $L-1$ is unused and can replace it coordinatewise. The hull of the sums from this finite grid equals the linear image of $0\le x_i\le1,\sum x_i=L$ because its vertices are integral.

The two finite boxes give equivalent feasibility for the relaxation as well. Indeed minimize the sum of all coordinates consumed among feasible points in the union of the two boxes. Any vector of positive assigned mass forces all its strictly smaller vectors in the coordinatewise order to have mass one, since otherwise a transfer would improve the objective. In particular its coordinate $k$ on any one axis must satisfy $k\le L-1$ by counting the $k$ smaller points on that axis. If $k\ge1$, those points also consume $k(k-1)/2$ in the corresponding coordinate, and the vector itself uses a positive amount there. Hence the integer budget is at least $k$, since $k(k-1)/2\ge k-1$. Thus its support lies in both boxes.

If $\tau$ is outside the upward convex hull, strict separation gives a nonnegative price list, since the entire orthant can be added. The minimum in this direction is the sum of the $L$ smallest costs. The finite grid permits perturbation to strictly positive prices. Sorting the prices within each alphabet in increasing order can only lower their pairing with the decreasing budgets and preserves the minimum over the grid. This gives (4). The converse follows immediately by taking the cheapest $L$ vectors against fractional selections at total mass $L$.
