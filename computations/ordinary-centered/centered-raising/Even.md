# Higher even-order shifts

Use §2 of [the main draft](Proof.md). The following extends its two-box shift. All representations and ranks are in characteristic zero.

**Claim.** For $m=A-B\ge k$, the map $P\mapsto(P,H)_k$ is injective for a generic degree-$n$ binary form $H$ in either of these ranges.

* $k=4,\ n\ge9$.
* $k\ge4$ even and $n\ge40k$.

Consequently the shift $(A,B,\nu)\mapsto(A+n-k,B+k,\nu)$ is injective on the corresponding highest spaces both in the site construction at inner degree $c\to c+1$, with any fixed site symmetry, and in the polynomial algebra at outer degree $c\to c+1$ with inner degree $n$. These two injections give the cokernel identity of the main draft.

## 1. The general pairing

For $n\ge2k+1$ take $k\le s\le n-k$. Start with $H=X^n+Y^n$ and perturb by $zX^{n-s}Y^s$. Write $[v]_d=v^{\underline d}$ for falling factorials. The only chains to consider have
$$
 m=nN+r+\epsilon,\quad 0\le r,\epsilon<k,\quad j_\ell=r+n\ell,\quad 0\le\ell\le N.
$$
In the output class shifted by $s$, the rows are $u_\ell=j_\ell+s$ for $0\le\ell\le N$, and the unperturbed columns in that class have indices $u_0,\ldots,u_{N-1}$. Indeed $k\le r+s<n$ and $k\le n+\epsilon-s<n$. As in §3 of the main draft, it suffices to find a single $s$ for the given $m,n,k$ such that every associated sum is nonzero, where
$$
 \begin{aligned}
 c_k(j)&=\sum_{d=0}^k(-1)^d\binom{k}{d}
       [m-j]_{k-d}[j]_d[s]_{k-d}[n-s]_d,\\
 B&=\sum_{\ell=0}^N A_\ell c_k(j_\ell),\qquad A_0=1,\\
 \frac{A_{\ell+1}}{A_\ell}&=
 \frac{[m-j_\ell]_k[j_\ell+s]_k}{[j_\ell+n]_k[m-j_\ell-s]_k}.
 \end{aligned}
 \tag{1}
$$
Indeed the ratios of right kernel coefficients are $-[m-j_\ell]_k/[j_\ell+n]_k$, those of left null coefficients are $-[j_\ell+s]_k/[m-j_\ell-s]_k$, and the perturbation entries are exactly $c_k(j)$. The ratios of the $A_\ell$ are positive and increasing, so the sequence is log-convex and hence convex.

## 2. A finite certificate at order four

We first reduce (1) to geometric weights. Let $X_0,Y_0$ be products of $k$ independent beta variables each, all $2k$ variables independent. For $d=0,\dots,k-1$ take parameters
$$
 \left(\frac{r+s-d}{n},\frac{n-s}{n}\right)
 \quad\text{and}\quad
 \left(\frac{\epsilon+n-s-d}{n},\frac{s}{n}\right)
$$
respectively. They are positive. For a beta variable with parameters $(a,b)$, consecutive moments have ratio $(a+i)/(a+b+i)$ at step $i\to i+1$, by integration by parts in the density proportional to $x^{a-1}(1-x)^{b-1}$. Thus
$$
 A_\ell=\frac{\mathbb E[X_0^\ell Y_0^{N-\ell}]}{\mathbb E[Y_0^N]}
$$
by the ratio in (1). It suffices for positivity that $G(t)=\sum_{\ell=0}^N c_k(j_\ell)t^\ell>0$ for all $t>0$, by evaluating at $X_0/Y_0$ and multiplying by $Y_0^N$. For even $k$ we may treat $0<t\le1$ and include the reflected parameters $n-s,\epsilon,r$.

Take $k=4,\ s=\lfloor n/2\rfloor$, also using the upper rounding for reflection. For $i+M=N$, set $f(\ell)=c_k(r+n\ell)$, with $m=n(i+M)+r+\epsilon$. Write $\Delta$ for the forward difference in $\ell$. Expand $f(\ell)=\sum_{d=0}^k\Delta^d f(0)\binom{\ell}{d}$ and sum against $\binom{N-\ell}{i}$. As in §4 of the main draft, the coefficient of $v^i$ in $(1+v)^N G((1+v)^{-1})$, multiplied by $\prod_{j=2}^{k+1}(i+j)/\binom{N+1}{i+1}$, becomes
$$
 U=\sum_{d=0}^k\Delta^d f(0)[M]_d\prod_{j=d+2}^{k+1}(i+j).
 \tag{2}
$$

The following certificate is implemented in [four.py](four.py) with [exact output](four.txt). It uses expansions in products of binomial coefficients of nonnegative integer variables. For a polynomial of degree at most $D$ in one variable the coefficients are its forward differences of orders $0,\dots,D$ at zero. Apply this successively in each variable. In each check of $U$ all coefficients are nonnegative and the constant term is positive. The degree bounds used are as follows.

* When $n,s$ vary affinely in $x$, the degree in $x$ is at most $2k$, directly from the $2k$ factors in each term of $c_k$.
* The degree of $f$ in $(\ell,M,i)$ together is at most $k$. Taking $d$ forward differences and evaluating at zero leaves degree at most $k-d$ in $(M,i)$. Thus $U$ has degrees at most $k$ in $M$ and $2k$ in $i$.

Use every pair $0\le r,\epsilon<4$ for the following tests.

1. For $n=19+2x$ or $20+2x$, use (2) with $(i,M)=(0,1+y)$ or $(1+z,y)$. This covers $N\ge1$. The six tests over parity, rounding and the two choices of $(i,M)$ give 96 polynomials. The least constant term is 2,340,264,960.
2. For $9\le n\le18$, use (2) with $i=j,\ M=37-j+y$ for $0\le j<37$, or $i=37+z,\ M=y$. This covers $N\ge37$, with 9,120 polynomials and least constant term 1,724,405,760.
3. When $n=19+2x$ or $20+2x$ and $N=0$, test $c_4(r)$ with $m=r+\epsilon\ge4$ and $s=\lfloor n/2\rfloor$. It has degree at most four in $x$, and either it or its negative passes the same coefficient check.
4. For $9\le n\le18,\ 0\le N<37$, group all chains with the same $r+\epsilon$ and $m\ge4$. Test (1) directly over the rationals using $s=\lfloor n/2\rfloor$. Only $(n,m)=(11,13),(11,14)$ have a zero. Use $s=4$ for all chains of these two pairs. In increasing $r$, the pairings are
$$
 (423280,-205920,2376000),\qquad
 (13917904/25,-5687968/9,592416,6621120).
$$

This proves the claim for $k=4$.

## 3. A polynomial with real roots

Assume $k\ge4$ even and $n\ge40k$. Section 5 of the main draft treats $k\le m<n$. For $m\ge n$ use (1) with $s=\lfloor n/2\rfloor$, so any chain has $N\ge1$. We will prove positivity by estimating the signed counts of matchings between two sets of sizes $m$ and $n$.

Set $F_{a,b}(z)=\sum_i [a]_i[b]_i z^i/i!$ for nonnegative integers $a,b$. Its coefficient of $z^i$ counts matchings of size $i$ in a complete bipartite graph. For $a\le b$,
$F_{a,b}(z)=\prod_i(1+\lambda_i z)$ with
$0\le\lambda_i\le(\sqrt a+\sqrt b)^2$. To see this, take the
lower bidiagonal matrix $L$ of size $a$ with diagonal
$\sqrt{b-a+i}$ and subdiagonal $\sqrt{i-1}$ in row $i$.
The eigenvalues of $LL^{\mathsf T}$ satisfy the bound by the
triangle inequality for the operator norm. Its leading principal
minors in $xI-LL^{\mathsf T}$ are
$x^jF_{j,b-a+j}(-1/x)$, as follows by substitution in the
tridiagonal determinant recurrence with diagonal
$x-(b-a+2j-1)$ and squared off-diagonal
$(j-1)(b-a+j-1)$. The case $a=0$ is the empty product.

For fixed $j$ put
$$
 \begin{aligned}
 \prod_i(1+\xi_i z)&=
      F_{m-j,s}(z/(mn))F_{j,n-s}(-z/(mn)),\\
 x&=j/m,\qquad y=s/n,\qquad q=y-x,\qquad Z=\sum_i\xi_i^2 .
 \end{aligned}
$$
Then $\sum_i\xi_i=q$ and $|\xi_i|\le3/n$ by $m\ge n$ and
$\max(s,n-s)\le(n+1)/2$. Using the first two coefficients of
each factor gives
$$
 nZ=q^2+(1+n/m)y(1-y)-(n/m)(1-2y)q
                    -\frac{(1-x)y+x(1-y)}m\le q^2+\tfrac12 .
$$
Here $n|1-2y|\le1$ and $(1-x)y+x(1-y)\ge|q|$. In particular
$nZ\le0.76$ since $|q|\le(1+1/n)/2$.

Form the monic polynomials
$$
 T_d(u)=d![z^d]\exp((u-q)z)\prod_i(1+\xi_i z),
             \qquad T_k(q)=c_k(j)/(mn)^k .
$$
They have only real roots, since they are obtained by applying
the factors $1+\xi_i\partial_u$ to $(u-q)^d$. Each such factor
preserves real roots by Rolle's theorem applied after multiplying
by an exponential, including the one further root on the outer
interval where that exponential decays. Comparing the top two
lower coefficients gives root mean zero and mean square
$(d-1)Z$.

## 4. Two bounds for the same polynomial

Put $h=\sqrt{(k-1)Z}$ and $\kappa=(k-1)/n$. For $d\le k$ and
$u\ge2h+3\kappa$ we have
$$
        T_d(u)/T_{d-1}(u)\ \ge\ u-\frac{d-1}{k-1}h .
$$
Indeed logarithmically differentiating the generating series
gives
$$
 T_d=uT_{d-1}+\sum_{i=1}^{d-1}(-1)^i[d-1]_i
                           \left(\sum_j\xi_j^{i+1}\right)T_{d-1-i}.
$$
Inductively the error in the ratio is bounded by the geometric
sum $(d-1)Z/(u-h-3\kappa)\le (d-1)h/(k-1)$.
If $Z=0$ the assertion follows directly. The bound applies at
the negative end by replacing every $\xi_i$ by $-\xi_i$.
Consequently all roots lie in $[-2h-3\kappa,2h+3\kappa]$.
For $|u|\ge2h+3\kappa$, pair the opposite factors in the
product of ratios to get
$$
          T_k(u)\ge[|u|(|u|-h)]^{k/2}\ge(|u|-0.6h)^k ,
$$
where the second step uses $|u|\ge2h$.

Use the following exact decimal constants.
$$
 \begin{array}{c|ccc}
   k & R&E&C\\\hline
   4,6 &0.283&0.076&0.304\\
   \ge8 &0.321&0.083&0.344
 \end{array}
$$
They satisfy
$$
 R\ge2\sqrt{\kappa(1/2+R^2)}+3\kappa,\quad
 E\ge0.6\sqrt{0.76\kappa},\qquad
 C^2\ge R^2+\kappa(1/2+R^2).
$$
Use $\kappa\le1/48$ in the first row and $\kappa\le1/40$ in
the second. For $|q|\ge R$ we have $|q|\ge2h+3\kappa$, since
$t-2\sqrt{\kappa(1/2+t^2)}$ is increasing on $t\ge0$.
Thus $T_k(q)\ge(|q|-E)^k$.

Suppose $|q|<R$ and $T_k(q)<0$. Reflect if necessary to
assume $q\ge0$. All roots lie in $[-R,R]$ and one lies above
$q$. Its distance is at most $R-q$. The sum of squared
distances to all roots is $k(q^2+h^2)$, at most
$k(C^2-R(R-q))$. By arithmetic and geometric means on the
other $k-1$ squared distances,
$$
 |T_k(q)|\le(R-q)
   \left(\frac{k}{k-1}(C^2-R(R-q))\right)^{(k-1)/2}
 \le \frac{2C^{k+1}}{(k+1)R}
                 \left(\frac{k}{k+1}\right)^{(k-1)/2}
 \le \frac{1.68 C^k}{k+1}.
$$
The second step maximizes in $R(R-q)/C^2$ at $2/(k+1)$.
For the last use $C/R<1.12$ and
$(1+1/k)^{k-1}\ge16/9$ for $k\ge4$, already from the first
three binomial terms.

## 5. Both ends of a chain

At $j=r+n\ell$ we have $|q|\ge|\ell/N-1/2|-1/40$.
Indeed $j/m-\ell/N$ interpolates between $r/m$ and
$-\epsilon/m$, and $|y-1/2|\le1/(2n)$. Define
$$
        f(t)=\left((|t-1/2|-1/40-E)_+^k-(R-E)^k\right)_+ .
$$
From the two bounds,
$T_k(q)\ge f(\ell/N)-1.68 C^k/(k+1)$.
The function $f$ is convex and symmetric about $1/2$.
Since $A_\ell$ is convex,
$A_\ell+A_{N-\ell}$ increases weakly toward the ends.
By pairing opposite indices and the rearrangement inequality,
the $A$-weighted mean of $f$ dominates the uniform grid mean.
For a convex function this mean is at least the integral, by
the trapezoidal bound and the endpoint mean.

Put $W=0.475-E$ and $z=(R-E)/W$. After integrating and
multiplying by $(k+1)/W^k$, it suffices that
$$
       2W\big[1-z^k(k+1-kz)\big]>1.68(C/W)^k.
$$
Within a row the left side increases with $k$ and the right
side decreases. At $k=4$ the left side exceeds $0.628$ and
the right side is below $0.567$. At $k=8$ the respective
bounds are $0.724$ and $0.591$. This proves positive pairings.
