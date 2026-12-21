# Column heights for ordinary Foulkes multiplicities

Research draft of 21 December 2026. The argument and its dependencies await independent mathematical review. No formal verification or numerical onset is claimed.

The lower diagram can have columns of height proportional to the smaller degree, including several columns which are nearly full. We propose a comparison that permits any fixed linear bound on its area when the second row has quadratic size and the third row is sufficiently short. In the interior we give a formula for the ratio of the two multiplicities. At the boundary, the obstruction in the formula is the distance from a rectangle of odd width. We use a different character expansion there.

## 1. Statements

In characteristic zero write $\lambda=(ab-B-p,B,\nu)\vdash ab$, $p=|\nu|$, $g=b-a>0$,
$$
            S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Use zero padding. By Pieri we can assume $\ell(\lambda)\le a$.

**Theorem 1.** For each $\delta>0$ and $C<\infty$ there are $\epsilon>0$ and $a_0$ such that
$$
   \boxed{\quad b>a\ge a_0,\quad B\ge\delta a^2,\quad
                  p\le Ca,\quad \lambda_3\le\epsilon a
                                      \quad\Longrightarrow\quad S\le T .\quad} \tag{1}
$$
The hypothesis $p\le Ca$ can instead be replaced by $\ell(\lambda)\le(1-\eta)a$ for fixed $\eta>0$, with constants depending on $\delta,\eta$.

For the second assertion, by the [linear deviation estimate](../thin-classes/Thin.md#1-the-comparison), a failure has $\sum_{i=3}^b|\lambda_i-c|\le C_\delta a$ for some integer $c\ge0$. At least a fraction $\eta$ of the $b$ rows are zero. Hence $bc=O_{\delta,\eta}(a)$, which gives $p=O_{\delta,\eta}(a)$. The first assertion suffices.

The [earlier height theorem](../cycle-sums/Cycles.md) allows height at most a small fraction of $a$ for such $B$. The [linear area estimate](../linear-area/Area.md) permits arbitrary second rows if $p$ is a sufficiently small multiple of $a$. The new range in (1) includes $b=a+1$ and, for example, $p=3a+o(a)$ with columns of limiting heights $1,0.9,0.8,0.3$ in units of $a$. It does not require a fixed number of columns. The [two-column result](../two-column-tails/Tails.md) allows all second rows for $\nu_1\le2$.

We prove (1) by sequences with $a\to\infty$ and $\lambda_3=o(a)$. Otherwise violations for successive choices $\epsilon=1/j$ and $a_0=j$ supply such a sequence. By the [fixed relative gap result](../relative-gap/Ratio.md#1-main-assertion-and-inputs) it suffices to take $g=o(a)$. After subsequences write
$$
       B/a^2\to v\in(0,1/2],\qquad p/a\to M,\qquad
       \nu_i'/a\to r_i\in[0,1],\qquad D=M-\sum_i r_i\ge0 .
$$
A prime denotes conjugation. Put
$$
 \begin{aligned}
  d_j&=D+\sum_{i\le j}(1-r_i)+\sum_{i>j}r_i,\qquad
  \gamma=\max_{j\ge1\ {\rm odd}}(1-d_j)_+,\qquad v_0=\gamma^2/2,\\
  c&=\#\{i:r_i=1\}.
 \end{aligned}                                                                 \tag{2}
$$
Here $d_j$ is the limiting number divided by $a$ of boxes by which the lower rows, padded through row $a$, differ from length $j$. The maximum is attained. At most one odd $j$ has $d_j<1$, by the triangle inequality.

**Theorem 2.** Suppose $v>v_0$ under these sequence hypotheses. Then eventually $S,T>0$. If $c=0$, the positive parameters of Section 2 give
$$
         \frac1g\log(S/T)\ \longrightarrow\ \log z+G(ze^{-w}).                 \tag{3}
$$
The limit is strictly negative unless $D=0$ and at most one $r_i$ is positive. If $c>0$, then $\log(S/T)/g\to-\infty$. The case $v<v_0$ gives $S=T=0$ eventually. At $v=v_0>0$ we prove $S\le T$ eventually. Section 11 gives a strictness criterion including the boundary.

For the exception in (3), $p-\ell(\nu)=o(a)$. If $p=o(a)$ use the linear area estimate above. Otherwise use the [first column criterion](../column-fraction/Column.md#1-statement) since $\ell(\nu)\asymp a$ and the excess is sublinear. These inputs and Theorem 2 prove Theorem 1. The unrestricted conjecture remains open here.

## 2. The parameters and the boundary

Remove the $c$ limiting full columns. Index the positive remaining heights by $t_i=r_{c+i}$, so $0<t_i<1$. There may be none or countably many. For their positive variables $X_i$ put $X_I=\prod_{i\in I}X_i$ for a finite subset $I$, with $X_\varnothing=1$. Write
$$
 \begin{gathered}
   \phi_0(u)=-\log(1-u),\qquad \phi_1(u)=\log(1+u),\qquad
       \epsilon_I=(c+|I|)\bmod 2,\\
   G(u)=\sum_I\phi_{\epsilon_I}(u X_I)
                  +u(e^d-1)\prod_i(1+X_i),\qquad
   \mathcal H=\int_0^1 G(ze^{\kappa s})\,ds .                                  \tag{4}
 \end{gathered}
$$
Take $d>0$ if $D>0$ and $d=0$ otherwise. Use log variables for $z,X_i,d$, omitting the last when absent. Require $\sum X_i<\infty$ and $ze^{\kappa s}X_I<1$ for both endpoints when $\epsilon_I=0$. The parameters have
$$
       \partial_{\log z}\mathcal H=1,\quad
       \partial_\kappa\mathcal H=v,\quad
       \partial_{\log X_i}\mathcal H=t_i,\quad
       \partial_{\log d}\mathcal H=D\quad(D>0),\qquad w=-\kappa .              \tag{5}
$$
In particular $w\ge0$ by monotonicity of $uG'(u)$, with equality just at $v=1/2$.

**Finite lists.** We prove existence and uniqueness for $v>v_0$. At finite truncations use $D$ unchanged. The threshold computed from the truncated list converges to $v_0$. In finding a closest odd vertex of the cube of column coordinates one can include all the full columns. Indeed, for any chosen size a closest subset is an initial segment, and omitting a full column already costs one. For the remaining list the vertices of interest have $\epsilon_I=1$.

Here are details of the convex support calculation. Regard the integration variable $s$ as a position. A vertex $I$ with parity zero can carry arbitrary nonnegative density of sites, and one of parity one can carry density at most one. These are the slopes permitted by the two functions in (4). In addition any vertex can carry unbounded density with an extra positive integer mark $j$, from the term $u X_I d^j/j!$. The four moments are total mass, first moment in $s$, column sums and total mark.

With mass one and column sums $t_i$, the least total mass required at odd vertices before using marks is
$$
         \beta=\max_{\epsilon_I=1}
             \left(1-\sum_{i\in I}(1-t_i)-\sum_{i\notin I}t_i\right)_+          \tag{6}
$$
with empty maximum zero. For the lower bound take distance to a vertex. For attainment when a distance is below one, take the vertex and its one-coordinate flips with weights equal to the corresponding distances in the coordinates, leaving the balance at the vertex. Otherwise the point is a mixture of even vertices. To see this intersect the cube with the linear inequalities requiring distance at least one to every odd vertex. A point with one fractional coordinate cannot be a vertex, as any tight distance equation would force integrality. With two or more fractional coordinates a single tight distance equation cannot suffice. Two distinct tight odd vertices have distance exactly two, and all fractional coordinates are among the two differing coordinates. The active equations on these coordinates have proportional normals, again excluding a vertex. This proves the assertion, also in dimension zero by inspection.

Use marks first on the odd mass. The mass still requiring density at most one is $(\beta-D)_+=\gamma$ at a single vertex if positive. Surplus marks can be realized by mixtures with arbitrary integer marks. The first moment lies between $\gamma^2/2$ and $1-\gamma^2/2$ in the closure, and every interior value is realizable by bounded densities. Place the constrained mass first on an end interval and concentrate all unrestricted mass near that end, then interpolate with the reflection. The same construction applies in a neighborhood of the prescribed moments, including varying the mass $N$ near one. Normalize the columns by $N$ and use constrained mass $(N\beta-D)_+$ with $\beta$ computed after normalization. Thus the moment vector is interior when $v>v_0$.

Subtract the linear form with these moments from $\mathcal H$. The result is coercive. Indeed for each of finitely many nearby moment vectors enclosing the desired one, the corresponding linear form is bounded above by $\mathcal H$ plus a constant. For odd terms use $\log(1+e^u)\ge l u$ for $0\le l\le1$. For even terms the log of the argument is nonpositive. For a marked term use the exponential bound for a linear function with bounded nonnegative slope. Taking the maximum gives coercivity. At a finite endpoint pole the inward gain on decreasing $\log z$ has infinite derivative by integration. Consequently a minimum is interior. Strict convexity follows from the spanning vectors given by the empty set, singleton subsets, the variable $s$ and the first mark when present. This proves (5).

**Infinite lists.** The same argument bounds the initial log parameters uniformly. Subtract $t_i\log(X_i/t_i)$ for each coordinate in the minimization. Beyond a sufficiently large fixed cutoff the singleton terms alone pay for these penalties up to the linear term
$$
                      \sum_{\rm tail}t_i(\log z+\kappa/2).
$$
Indeed $\phi_\epsilon(u)\ge t_i\log(u/t_i)$ for either parity by concavity of the log for parity one and $-\log(1-u)\ge u\ge t_i\log(u/t_i)$ for parity zero. Dropping the remaining terms beyond the cutoff gives the finite problem with mass and first moment reduced by this tail mass and half of it, respectively. Its moments are uniformly interior for a sufficiently large cutoff by (6) and the strict margin in $v$. A fixed trial $X_i=t_i$, $z$ small, $\kappa=0$ and $d=1$ if present gives a uniform upper bound. Thus $z,\kappa,d$ and the initial log coordinates stay bounded in their respective charts.

For the other coordinates the singleton derivative gives $X_i\le C t_i$ since $z$ stays away from zero. The even pole gap is uniform by the count equation, as a pole approaching either endpoint would give a divergent integral of its log derivative. The full derivative now gives $t_i\le C X_i$ by summability of the products. Take a diagonal limit. All differentiated sums converge by domination. Uniqueness follows from strict convexity along the log segment between any two such solutions, since the differences of log coordinates are bounded. Symmetry and strict convexity also give $X_i>X_j$ exactly when $t_i>t_j$.

## 3. Transposition and moving the circles

Assume $v>v_0$. Write $(n,f)=(b,a)$ for $T$ and $(a,b)$ for $S$. Remove $c$ columns, using
$$
      \rho_i=(\nu_i-c)_+,\qquad \eta_n=( (c-\nu_i)_+)_{i=n-2,\ldots,1}
$$
with zero parts suppressed. Write $\sigma=\rho'$, $\beta_n=\eta_n'$, $m_n=|\beta_n|$. We have $\beta_b=\beta_a+(g^c)$ after padding to $c$ rows, and $m_n=o(a)$. Also $\ell(\sigma)=o(a)$. Split $\sigma$ after $k$ rows into lengths $\sigma_i$ and a remaining partition $\xi$ of size $m$. In a finite list of positive $t_i$ take all of them, including none when appropriate. In an infinite list choose $k$ sufficiently large with $t_k>t_{k+1}$. Thus
$$
            m/a\to\mu=D+\sum_{i>k}t_i,\qquad
               \xi_1/a\to t_{k+1},\quad \ell(\xi)=o(a).
$$
Use zero for missing limits. For the moment $k$ is fixed.

The binary letters are $1,x$, the first $k$ positive letters are $X=(X_i)$ and the remaining positive alphabet is $Y$. Let $V$ be a deficit alphabet. In the next formulas $X$ denotes indeterminates which will be evaluated at the radii above. Use the [mixed character identity](../mixed-center/Mixed.md), with the first two letters included on the positive side, and transpose separately in the other positive and deficit alphabets. This applies since $2+\ell(\rho)+\ell(\eta_n)\le n$. At each cycle length $l$ put
$$
     E_l(Z;u)=\exp\left(\sum_{j\ge1}(-1)^{lj-1} p_{lj}(Z)u^j/j\right),
         \qquad P_l(I)=\prod_{i\in I}((-1)^{l-1} X_i^l).
$$
Define the site series $\mathcal F_f$ by its formal logarithm
$$
  \sum_{l\ge1}\frac{(-1)^{c(l-1)} z^l}{l}
    \sum_{I\subseteq[ k ]} P_l(I)
    \sum_{i,j\ge0} h_{f-c-|I|-i+j}(1,x^l)\,
           [u^i]E_l(Y;u)\ [u^j]E_l(V;u).                                      \tag{7}
$$
Negative binary indices are zero. The signs come from the action $p_r\mapsto(-1)^{r-1}p_r$ after multiplying the indices by $l$. In the absence of $Y,V$, exponentiation gives the product for all $I$ and $0\le j\le f-c-|I|$ with factors
$$
       (1-z X_I x^j)^{-1}\quad(\epsilon_I=0),\qquad
       1+z X_I x^j\quad(\epsilon_I=1).                                         \tag{8}
$$
Keep the second kind as polynomials even if the argument exceeds one.

The multiplicity is the coefficient
$$
       [z^n x^{B-c}\prod_i X_i^{\sigma_i} s_\xi(Y)s_{\beta_n}(V)]
           (1-x)\prod_{i<j}(1-X_j/X_i)\ \mathcal C\,\mathcal F_f,               \tag{9}
$$
where, for $Z=X+Y$,
$$
   \mathcal C=\prod_{u\in Z}\frac1{(1+u)(1+u/x)}
     \prod_{v'\in V}\frac1{(1+v')(1+xv')}
     \prod_{u\in Z,v'\in V}(1-uv')
     \prod_{i,y\in Y}(1-y/X_i).
$$
The last product runs over the $k$ retained letters and all $y$. This follows by first applying Weyl extraction between the binary letters and the positive remainder. After both transpositions the contraction between the two transposed alphabets retains its sign. The last product and the retained Vandermonde extract the first $k$ rows of $\sigma$. Homogeneity fixes the first exponent.

**Poles of the crossing factors.** In (9) the initial series expansion uses $|X_i|<\min(1,|x|)$. After the other extractions the circles can be enlarged to the prescribed radii, avoiding exact coincidences of moduli. To see this first take $z^n$ and the two remaining Schur coefficients. The only nonzero finite poles to cross in an $X_i$ are $-1,-x$. At $X_i=-x$ the letter $x$ disappears from the site series, since in (7) the binary degree series is multiplied by $1-x^l u$. The crossing denominators involving $x$ disappear as well. The factor $1-x$ cancels $1+X_i$ there, the contraction with $V$ cancels $1+xv'$, and the retained Vandermonde and the last product in $\mathcal C$ cancel the factors involving $u/x$. Each earlier retained index contributes at most one power of $x$ in this cancellation. Thus the residue in logarithmic measure after dividing by $X_i^{\sigma_i}$ has $x$ exponent $i-1-\sigma_i$. This cannot give $B-c$.

At $X_i=-1$ interchange the initial letters before specializing the first to one. The same reasoning forces the first exponent to be bounded above by $k+1$ including the binary Weyl shift. Both required exponents have order $a^2$. Equivalently one can compute the residue at $-1$ by homogeneity, using the binary degree $ab-2c-p$. Hence every crossed residue gives zero. Use $|x|\ne1$ for this argument. The outer $z$ circle can then be taken in the region of convergence of the even factors of (8), since the other alphabets are extracted through finite degrees. At the saddle we may change log radii by $O(a^{-8})$ to keep all possible radial coincidences separated by at least a constant times $a^{-9}$. All denominators just discussed then cost at most a fixed power of $a$ away from the positive point. We give the local evaluation on the unperturbed circles in Section 6.

## 4. The remaining positive letters

We detail the use of the [cycle calculation](../cycle-sums/Cycles.md), denoted by L. We use its Lemma 3 and Sections 4–5 on sums of permutations. These statements concern arbitrary coefficient arrays with a geometric bound. They do not require the site powers to be symmetric. The fixed-point-free character estimate used there is the one in [Shalev, Theorem 1.2(i)](https://ems.press/content/serial-article-files/46123#page=7).

Use $x=e^{\kappa/a}$. Temporarily keep $V$ formal in power sums $v_j=p_j(V)$. We can work on $|v_j|\le c_1^j$ for a sufficiently small constant $c_1>0$. Bounds on such a polydisc imply coefficient sums at most $C^j$ in degree $j$ times the bound for the function, by Cauchy and the number of partitions. One can first use finite polydiscs through any required degree. In the following estimates a fixed number of retained letters may vary on small absolute discs, uniformly in $k$. Indeed $\sum X_i$ is bounded, products over subsets are summable and the even pole gap is uniform. In (7) positive total remaining degree $j$ uses $l\le j$, with absolute coefficient sum bounded by $a C^j$. The binary sum has length at most $f+1+j$ and costs at most $(a+j)C^j$ on the circles. The subset factors sum to at most $C^l$ since $\prod_i(1+|X_i|^l)\le\prod_i(1+|X_i|)^l$. The series for an increment in $f$ has the bound $C^j$ since exactly one terminal exponent is added. When summing over the deficit degree on a polydisc, the extra powers $|x|^{lj_V}$ for unbounded deficit index $j_V$ require care. For the extracted coefficient we may truncate deficit degree at $m_b=o(a)$ in (7) before exponentiation. Then $|x|^{lj_V}\le C^l$ for $j_V\le m_b$, uniformly also on slightly enlarged log radii. Equivalently in the bound by total degree $j$ use $lj_V\le j$. All constant terms in the remaining alphabets are treated by (8).

Suppose first $\mu>0$. Write $p_l=p_l(Y)$, substitute $p_1=y$, and split the log of (7)'s exponential into $H^0_f(y,V)+\sum_\alpha h_{\alpha,f}(y,V)p_\alpha$ with every part of $\alpha$ at least two. The pure term from (8) is understood as a product away from the positive neighborhood. For the singleton contribution the exponential series in $y$ is uniformly summable on bounded discs, including differentiated bounds. Consequently
$$
        \sum_{|\alpha|=j}|h_{\alpha,f}|\le a C^j,\qquad
        \sum_{|\alpha|=j}|h_{\alpha,b}-h_{\alpha,a}|\le g C^j.                 \tag{10}
$$
Terms containing $V$ of positive degree have analogous bounds before specializing on the polydisc.

Set $u=t/a$, $d\Gamma_m(t)=e^{-t}t^m dt/m!$, $d_\xi=f^\xi/m!$ for the Specht dimension $f^\xi$. Define
$$
 \begin{aligned}
 B_f&=\sum_{\alpha} h_{\alpha,f}(y,V)(y/t)^{|\alpha|}p_\alpha,\qquad
 F_f=\mathcal P_\xi(e^{B_f}),\qquad
 \mathcal P_\xi(H)=d_\xi^{-1}[s_\xi] e^{p_1}H,\\
 C_l'&=(-1)^l(1+x^{-l})-\sum_i X_i^{-l}-v_l,\\
 E_f&=\exp(y C_1')\,\mathcal P_\xi\left(
       e^{B_f}\exp\left(\sum_{l\ge2}(y/t)^l C_l' p_l/l\right)\right)/F_f .
 \end{aligned}
$$
Here the sum over $i$ is through $k$. The $Y$ extraction of $\mathcal C\mathcal F_f$ equals
$$
            f^\xi [y^m]\int e^{H_f^0} F_f E_f\,
                                  \mathcal C|_{Y=0}\ d\Gamma_m(t).             \tag{11}
$$
As in L (17), a degree $j$ monomial without singletons has a falling factorial from $\mathcal P_\xi$ canceled by the integral of $t^{-j}$. The formula is exact with the quotient multiplied out.

**Bounds for (11).** Put
$$
        A=\int_0^1 ze^{\kappa s}e^d\prod_i(1+X_i)\,ds,\qquad
        y_0=d+\sum_{i>k}X_i,\qquad u_0=A y_0 ,
$$
using the full solution (5). Both $y_0,u_0\asymp\mu$ uniformly in the cutoff. On $c_2 m\le t\le c_3 m$ at nearby parameters, (10) gives the hypotheses of L (4) since $|y|/u$ is bounded. Thus for any fixed small $\epsilon_1$ we may take $k$ large enough in an infinite list to have
$$
                  |\log F_f|\le\epsilon_1 m                                   \tag{12}
$$
on the full phase tori and the indicated polydiscs. For a finite list $\xi_1=o(a)$ and there is no further cutoff choice. The same argument applies to linear interpolation of the arrays in (10). Vary the interpolating coefficient on a disc of radius proportional to $a/g$ using (10). Cauchy then gives $\log F_b-\log F_a=O(g)$ and the same bound for fixed derivatives near the saddle.

For clarity we check the two changes to L, Section 7. In the crossing product the factors from the retained $X_i$ are elementary series in $Y$, still bounded by (18) there since $\ell(\xi)=o(a)$. The binary factors are now inverse products. Multiplication by $h_j$ removes a horizontal strip. The [horizontal strip bound](../short-suffix/Dual.md#2-a-single-inverse-factor) for the sum of $d_{\xi'}/d_\xi$ over such removals, with $\xi'$ here meaning a subshape, is the coefficient of degree $j$ in a series bounded by $\prod_i(1-u'\xi_i)^{-1}$. At $u'=C/a$ this is bounded by a constant for $\xi_1/a$ sufficiently small. The two binary inverse letters stay bounded. For $V$ one can use its power sums directly, with coefficient-sum bounds $C^j$ and the single-box branching estimate $(m)_{\downarrow j}$ at degree $j$. On the middle interval the deletion ratios for $F_f$ cost at most $2^j$. Expanding a power-sum monomial in the remaining $j$ labels uses the same estimate since permutation averages have norm at most one. Taking $c_1$ small and then the allowed width small, all crossing tails on this interval are summable with a fixed exponential weight. The estimates for the retained letters can depend on their smallest radius only after choosing $k$.

At the two ends use the same argument without deletion ratios and evaluate homogeneous terms at $t=m$. As in L (21) the bound for the degree $h$ part of $e^{B_f}$ on any subshape is
$$
                    [r^h]\exp\left(a\sum_{j\ge2}(C\mu_a r)^j\right),
                           \qquad \mu_a=m/a .
$$
Through degree $m$ this costs $e^{O(m)}$. Above $m/4$ it saves any prescribed exponential in $m$ by taking $r$ a small constant times $\mu_a^{-1/2}$ when $\mu_a$ is small. Otherwise use L (5) on the fixed-point-free class average of the selected labels, taking the width sufficiently small. For the crossing part obtain the same saving above $m/4$ with a cutoff-dependent prefactor, by the preceding strip bounds at a sufficiently large fixed multiple. For the deficit terms shrink $c_1$ accordingly. Total degree $j$ introduces at most $e^m$ times the corresponding probability for $\Gamma_{m-j}$. At $j<m/2$ these end probabilities can be made arbitrarily small exponentially in $m$ by the choices of $c_2,c_3$. This gives L (20) with any prescribed saving, first at $V=0$ and on a sufficiently small fixed polydisc with additional cost $O(a c_1)$ in the log. The constants needed to choose $c_2,c_3$ and the width are independent of the smallest retained radius. For bounds off the middle interval we can shrink the final deficit polydisc after fixing $k$, since $\mu$ is then a positive constant.


## 5. Recovering the parameters

At $V=0$ introduce the following function of the remaining power sums. Use $U=ze^{\kappa s}$ inside the integral, $p_1=y$ and $E_l(p;1)$ as in (7).
$$
 \mathcal H_k(p)=\int_0^1\left[
    \sum_{I\subseteq[ k ]}\phi_{\epsilon_I}(U X_I)
     +\sum_{l\ge1}\frac{(-1)^{c(l-1)}U^l}{l}
        \prod_{i\le k}(1+(-1)^{l-1}X_i^l)
                     \big(E_l(p;1)-1\big)\right]ds .                          \tag{13}
$$
The first sum is kept separate. Some odd arguments can exceed one. In the second sum $l\ge2$ is accompanied by degree at least $l$, which gives absolute convergence for $|p_j|\le r^j$ for $j\ge2$ with $r$ small enough, uniformly on bounded $y$ discs. By (7), (8) and the Riemann sums for the binary exponents divided by $a$, the limits of $H_f^0/a,h_{\alpha,f}/a$ are the coefficients of $1,p_\alpha$ in (13), locally with derivatives. The corresponding limits of the differences divided by $g$ are obtained by taking the integrand at $s=1$. Indeed at each fixed residual degree increasing $f$ adds exactly the last exponent in each binary string, and the bounds in Section 4 justify the tails. These assertions also hold coefficientwise in the $v_j$ on inserting $E_l(V;1)$ as a factor of $E_l(p;1)$ in (13).

Suppose $\mu>0$. For the limit of the marked sums L (11), the function $B_\infty(P)$ is (13) minus its constant term in $p_2,p_3,\ldots$, with $p_l=(y/u)^l P_l$ for $l\ge2$. At $y_0,u_0$ the small solution in that equation has
$$
              R(t_i)=A X_i\quad(i>k),\qquad P_l=\sum_{i>k}(A X_i)^l.            \tag{14}
$$
Indeed substitute these values. Then $p_l=\sum_{i>k}X_i^l$ for $l\ge2$. With $p_1=y_0$ the second sum in (13) restores all terms of (4) beyond the first sum, by expansion of the logarithms with an omitted letter, which have small arguments. The extra $d$ contributes only in the first cycle. In particular $\partial_{p_1}\mathcal H_k=A$ and the chain rule gives
$$
          t_i=A X_i+\sum_{l\ge2}l X_i^l\,\partial_{p_l}\mathcal H_k
             =A X_i+\sum_{l\ge2}l (A X_i)^l\,\partial_l B_\infty .
$$
This is exactly the equation for $R$ on the omitted list, with $AX_i/t_i=1+O(X_i)$. Uniqueness in L (11) proves (14).

Put $\Psi_f=H_f^0+\log F_f$ and $\mathcal A_f=E_f\mathcal C|_{Y=0}$. By L (12), differentiation of $\Psi_f/a$ tends at the prescribed point to differentiation of (13) with the $P_l$ held fixed. For the retained variables this gives (5). The $\log y,\log u$ derivatives have limits
$$
        u_0+\sum_{i>k}(t_i-A X_i)=\mu,\qquad
                   -\sum_{i>k}(t_i-A X_i)=u_0-\mu .
$$
For $v_1$ the limit is $A$ since only $l=1$ contributes. The normalized derivatives converge locally by the same marked sum theorem. Also L (19) with the crossings of (11) gives
$$
   \mathcal A_f(0)\ \longrightarrow\
     e^{-d(2+\sum_{i\le k}X_i^{-1})}
          \prod_i(1+X_i)^{-2}\prod_{i\le k<j}(1-X_j/X_i)>0 .                  \tag{15}
$$
Here zero refers to $V$, and all parameters tend to their prescribed values. In fact each monomial in the crossing power sums of degrees at least two is replaced in the limit by the product at (14), by the closed pattern limit in L, Section 5. Section 4 bounds the tails, including restoration of the linear power sum in the strip expansion and its compensating exponential. The gap at the cutoff and summability give the strict sign.

**A small extraction.** We give details to handle $V$ and also $Y$ when $\mu=0$. For an alphabet $Z$ suppose $\Psi$ has degree $j\ge1$ coefficient sum at most $a C^j$ in the power sums and $\mathcal A$ has bound $C^{j+1}$ for $j\ge0$. Assume $L_1=a^{-1}\partial_{p_1(Z)}\Psi(0)$ is bounded away from zero in a complex neighborhood. For a partition $\tau$ of size $h=o(a)$, write $d_\tau=f^\tau/h!$. Then
$$
 [s_\tau(Z)]e^\Psi\mathcal A
     =d_\tau a^h e^{\Psi(0)+h\log L_1+R_\tau}
                            \big(\mathcal A(0)+O(h/a)\big),                   \tag{16}
$$
where $R_\tau=O(h^2/a)$, changing by $O(h/a)$ on one deletion. All corrections are analytic there, with the same bounds for any fixed derivatives on smaller neighborhoods. Log branches are chosen real for positive data.

To verify (16) use the [subset expansion](../mixed-deletions/Factorization.md#1-two-expansions-on-subsets). Scale $p_j$ by $(aL_1)^{-j}$. The linear exponent is $p_1$. Terms of degree $j\ge2$ in the exponent give blocks on $j$ labels of norm at most $j! C_4^j a^{1-j}$ in the sum of absolute coefficients of permutations. Sum products on disjoint blocks, allowing unused labels. The operator divided on the right by the sum omitting one specified label differs from one by at most
$$
             \sum_{j\ge2}\binom{h-1}{j-1}j! C_4^j a^{1-j}2^{j-1}=O(h/a).
$$
Indeed partition by the block containing that label and use induction for successive inverse ratios, each of norm at most two. The sum is central. Taking its log scalar on $[\tau]$ gives the bounds on $R_\tau$ by branching. One extra block from the amplitude has positive-degree contributions bounded after division by $\sum_{j\ge1}\binom hj j!(2C_5/a)^j=O(h/a)$, using the same inverse ratios. This proves (16). If two exponents differ in degree $j\ge1$ by at most $g C^j$, interpolate along the difference on a disc of radius $c_5 a/g$ for a small $c_5$. The change in $R_\tau$ is $O(g h^2/a^2)$ by Cauchy's estimate. This argument also works with outer formal parameters on a smaller fixed polydisc.

Apply (16) to $\beta_n$ in $V$ after (11), using the derivative $A>0$ just proved. If $\mu=0$ omit (11) and apply (16) first to $\xi$ in $Y$ with $V$ still formal, then to $\beta_n$. Indeed in this case $d=0$ and the omitted list is empty. Both linear derivatives divided by $a$ tend to $A$ by (13), with the first extraction changing the second by $o(1)$. The amplitude limit is still (15). In all cases call the resulting exponent and amplitude $\widehat\Psi_{n,f},\widehat{\mathcal A}_{n,f}$, keeping the factors $d_\tau a^h$ outside. The corrections to the exponent from (16) are $o(a)$ with fixed derivatives. Their changes between the two orientations at identical parameters are $O(g)$ with fixed derivatives by (10), (12), interpolation, and $cg$ deletions for the change of $\beta_n$. For $c=0$ they change by $o(g)$.

For global upper estimates one does not need nonvanishing in (16). On a small fixed polydisc take absolute coefficient bounds before extracting. Division by $d_\tau a^h$ costs at most $h!(C_6/a)^h$ times the supremum by the normalized character bound one. Thus even exponential savings away from a fixed neighborhood are preserved by first choosing the radii sufficiently small and then taking $a$ large. The cost in the site exponent and in the log of the middle-interval correction is $O(a r)$ for radii $r^j$ by the same estimates as in Section 4. Keep any pure factors (8) outside these bounds.


## 6. Inversion and the ratio

Let $e=\binom{k}{2}$ and $\iota=1$ when $\mu>0$, zero otherwise. Omit $y,u$ and their terms when $\iota=0$. Set
$$
 \begin{aligned}
     \Phi={}&\widehat\Psi_{n,f}-n\log z-(B-c)\kappa/a
                 -\sum_{i\le k}\sigma_i\log X_i
                   -m\log y+m\log u-au\\
          &+\frac{1+e}{2a}\kappa-\sum_{i\le k}(k-i)\log X_i,\\
     \widetilde z={}&z x^{(f-c)/2},\qquad
       \widetilde X_i=X_i x^{-1/2},\qquad \widetilde y=y x^{-1/2},\\
     \mathcal V={}&-2\sinh(\kappa/(2a))
                        \prod_{i<j}(\widetilde X_i-\widetilde X_j),\qquad
     \mathcal L=u^\iota\widehat{\mathcal A}_{n,f}.
 \end{aligned}                                                               \tag{17}
$$
Use $u^\iota=1$ in the omitted case. Let $h=k+2+\iota$, $J=\operatorname{diag}(\mathrm i I_h,I_\iota)$. For the nearby real stationary point $P_\ast$ let $H$ be the Hessian of $\Phi/a$ in the centered log variables at that point, using $\kappa$ and, when present, $\log u$ last among the real integration variables. We obtain
$$
   [s_\lambda]h_n[h_f]\ \sim\
   \frac{d_{\beta_n}a^{m_n}\,d_\xi a^m}{(2\pi)^h a^{1-\iota}}
       \left(\frac{2\pi}{a}\right)^{(h+\iota)/2}
        \frac{e^{\Phi(P_\ast)}\mathcal V(P_\ast)\mathcal L(P_\ast)}
                   {\sqrt{\det(-J H J)}}.                                    \tag{18}
$$
Here and below the stationary point depends on $n,f,a,\lambda$. We supply the analytic details since the formula is relative even for equal rows and gaps of one.

**Localization.** Section 5 gives $\nabla\Phi/a\to0$ at the prescribed parameters. In the uncentered variables the Hessian in the angular log coordinates before rotation is positive definite in the limit. More precisely for the pure factors and the terms involving only $p_1=y$ at $V=0$, the lower bound for the normalized quadratic form is a positive constant times
$$
             h_z^2+h_\kappa^2+\mu h_y^2+\sum_{i\le k}X_i h_i^2 .
$$
Keep in (8) the empty set and singletons, and in the remaining exponent the term with one $y$ and no other letters. The log variances for a geometric or Bernoulli factor of parameter $r$ are $r/(1-r)^2,r/(1+r)^2$ respectively. These are bounded below by a constant times $r$ on the indicated ranges. The mean squares of $h_z+j h_\kappa/a$ for $0\le j\le a/2$ and their translates give the bound, using $\sum_i X_i=O(1)$. All other terms kept in $H_f^0$ have nonnegative curvature at $V=0$.

The contribution of $\log F_f/a$ is bounded in modulus by $C\epsilon_1\mu$ times
$$
                h_z^2+h_\kappa^2+h_y^2+h_u^2+\sum_{i\le k}X_i h_i^2 .
$$
Indeed apply Cauchy's estimate to (12) on absolute discs in one or two $X_i$ and fixed log discs in the other variables as in L (25). Each log index of a distinct $X_i$ gives a factor $O(X_i)$. The constants are uniform in the cutoff. Take $\epsilon_1$ small enough before fixing $k$. The $\log u$ diagonal from $-au$ is strictly negative after normalization and comparable in magnitude to $\mu$. Finally (16) makes a vanishing change for fixed $k$. These signs give nonsingularity by the Schur complement, as well as positivity of $\det(-J H J)$. Local derivative convergence and the inverse function theorem give a unique nearby stationary point tending to the prescribed one.

For real phases $\theta_z,\theta_i,\theta_y$ in $[-\pi,\pi]$ and $\varphi=a\arg x$ the log modulus drops in the pure and singleton terms by at least
$$
    c_7 a\left(\theta_z^2+\min(1,\varphi^2)+
                        \mu\theta_y^2+\sum_{i\le k}X_i\theta_i^2\right).
$$
For the Bernoulli factors this follows from $|1+r e^{\mathrm i\theta}|^2=(1+r)^2-2r(1-\cos\theta)$, also when a factor vanishes. The geometric factors have the corresponding bound by the even pole gap. The mean squared chord estimate over the consecutive indices is L (28). For $|\varphi|\le1$ integrate the second differential bound for $\log F_f$ along the phase segment using reality at zero, and otherwise use (12). The loss at zero phase in $\log u$ is at least $c_8 m|\log(u/u_\ast)|^2$ on the middle interval by the negative second derivative. The gamma ends have the arbitrarily large exponential saving of Section 4, compared with a cost $O(m)$ from moving to $u_\ast$ and from (12). The crossing poles only cost a polynomial on the perturbed contours of Section 3. Section 5 now excludes the complement of any sufficiently small fixed box. Inside the box return to the exact stationary radii by contour deformation. The connecting faces have a fixed exponential saving by the same estimates, since the displacement is $O(a^{-8})$ and the box itself is away from the poles.

**Ties.** In centered variables the nonlinear exponent is even in $\kappa$ and symmetric in the retained letters. Indeed before (16) use $\widetilde V=x^{1/2}V$ and the same scaling for $Y$ as for $X$ in the small extraction case. Each term of (7) then uses binary letters $x^{-1/2},x^{1/2}$. The normalizations of the extracted linear terms in (16) leave only homogeneous linear shifts. The coefficient of $\kappa$ in the linear part is $(\lambda_1-B+1)/(2a)$, using $n(f-c)-|\rho|+m_n=ab-2c-p$. The amplitude $\mathcal L$ is invariant under these symmetries. If the limiting $\kappa$ is zero, subtraction of the two reflected derivative equations gives
$$
          -\kappa_\ast=\frac{\lambda_1-B+1}{2a^2 H_0}.
$$
For $t_i=t_j$, $i<j$, transposition gives
$$
      \log(\widetilde X_{i,\ast}/\widetilde X_{j,\ast})
                      =\frac{\sigma_i-\sigma_j+j-i}{a H_{ij}} .
$$
The denominators use the average normalized second derivatives along the corresponding segments in the unit $\kappa$ and $(e_i-e_j)/\sqrt2$ directions, respectively. Both have positive limits. Other factors have the signs given by (5). Hence $\mathcal V(P_\ast)>0$ with at most polynomial loss.

For the relative error apply the local argument of L, Section 9 in these coordinates. Explicitly, at a variable complex center near the limiting one subtract the linear Taylor polynomial including the constant and use displacements $Jt/\sqrt a$ with $|t|\le a^{1/16}$. The Gaussian approximation with amplitude $a\mathcal V\mathcal L$ has uniform additive error $O(a^{-1/2})$ by the third derivative bound and Gaussian domination. Its error is holomorphic and alternating in each tied group, also odd under reflection at a binary tie, since the ball is invariant. Divide by the tied log differences and by $\kappa$ at a binary tie. The bound persists on a smaller neighborhood by removable singularities and the maximum principle on a complex circle in a direction separating all tied coordinates. These divisors together have modulus comparable to $a\mathcal V(P_\ast)$ at the real center. This gives the relative error by (15). The excluded annulus is exponentially small in $a^{1/8}$. Finally the angular scaling supplies $1/a$ and the gamma substitution, when present, gives $a^{m+1}/m!$ with $u$ in the amplitude. Together with (11) or (16) these prove (18).

**Comparison.** At identical uncentered parameters the exponents of (17) differ by $O(g)$ with fixed derivatives, by Sections 4–5 and the count term. The stationary points therefore differ by $O(g/a)$ and moving between them costs $O(g^2/a)=o(g)$ in critical value. The Hessians and amplitudes have identical limits. The alternant ratio tends to one even at ties by the formulas above.

If $c>0$ use the dimension formula $d_\beta=\prod_{i<j}(b_i-b_j)/\prod_i b_i!$ with $b_i=\beta_i+c-i$. All $b_i$ increase by $g$ in the target, so
$$
          S/T\ \le\ \exp(O(g))\left((m_b+c)/a\right)^{cg}.
$$
This proves the asserted divergence. If $c=0$ the count change contributes $g\log z$. For $\mu>0$ interpolate the two arrays in (10) and apply L (12) to the differences scaled by $a/g$. At every interpolation point (14) gives the same limit. The marked bounds in L (7) justify summation, as the marked patterns here have all parts at least two. Together with the constant term the change per step is the integrand of (13) at $s=1$ with all omitted letters restored. For $\mu=0$ the same follows directly from (8) and the $o(g)$ change in the corrections of (16). This proves (3).

**Sign.** For $c=0$ write
$$
                   e^{G(u)}=\frac{1+u Y(u)}{1-u}.
$$
The empty set supplies the denominator. The other factors are geometric series, positive linear polynomials and an exponential with nonnegative coefficients. Thus $Y$ has nonnegative coefficients and is strictly increasing for $u>0$ unless $D=0$ and there is at most one positive column. For $q=e^{-w}<1$ the count equation gives $G(z)-G(qz)=w$, so
$$
 (1-q)\big(1-(1+q)z-qz^2Y(qz)\big)
                   =qz(1-qz)\big(Y(z)-Y(qz)\big).
$$
The left bracket is $(1-qz)(1-ze^{G(qz)})$. When $q=1$ use $zG'(z)=1$ directly, obtaining $1-2z-z^2Y(z)=z^2(1-z)Y'(z)$. This proves the strict sign in (3) and the zero limit in the exception.


## 7. An odd rectangle

It remains to treat $0<v\le v_0$. Let $j$ be the unique odd width with $d_j<1$. In the rest of the paper remove $j$ columns in place of $c$, keeping the notation $\rho,\eta_n$ of Section 3 with this replacement. Put
$$
 \begin{gathered}
    P=|\rho|,\qquad U_n=|\eta_n|,\quad E_n=P+U_n,\quad N=E_b,\quad
    R_n=n-E_n,\quad F=f-j,\\
    H_n=F+1-R_n,\qquad \omega=\lambda_1-B,\qquad
       n(\alpha)=\sum_i(i-1)\alpha_i .
 \end{gathered}
$$
Thus $R_n/a\to\gamma>0$, $N/a\to1-\gamma$ and $U_b-U_a=jg$. Write $U(m)$ for the binary irreducible with highest weight $m$. We use the exterior expansion of [Odd, (1)](../growing-odd/Comparison.md#2-the-leading-binary-characters). In binary letters $Z=(z,z^{-1})$ take
$$
\begin{aligned}
 [s_\rho(A)s_{\eta_n}(L)]\
 &\prod_{u\in A,x\in Z}(1-u/x)\prod_{v'\in L,x\in Z}(1-xv')
      \prod_{u\in A,v'\in L}(1-uv')\\
 &{}\cdot \bigwedge^n\left(\bigoplus_{i,l\ge0} U(F-i+l)
                   \otimes\operatorname{Sym}^i A\otimes\operatorname{Sym}^l L\right).
\end{aligned}                                                                 \tag{19}
$$
The required answer is the multiplicity of $U(\omega)$. The identity only uses $B\ge j$ and $2+\ell(\rho)+\ell(\eta_n)\le n$. Negative binary indices mean zero. All weights have the required parity.

A list fixes the degrees of the prefactor products and the counts of each occupied type $(i,l)\ne(0,0)$. Resolve each occupied type by exterior Cauchy and the prefactors by dual Cauchy, retaining the binary Schur factors and the nonnegative multiplicities on $A,L$ separately from the signs. If $s,r$ letters of $A,L$ respectively come from the prefactors and $b_{il}$ counts the types with $i+l\ge2$, put
$$
     k=s+r+\sum_{i+l\ge2}(i+l-1)b_{il},\qquad G_n=R_n+k .
$$
Here $G_n$ is the exterior order of the unoccupied type, so only $k\le H_n$ contributes. If $\alpha,\beta$ are the two singleton shapes on $A,L$, their binary factors are $\mathbf S_{\alpha'} U(F-1)$ and $\mathbf S_{\beta'}U(F+1)$. They are subshapes of $\rho,\eta_n$ on the color side and have lost at most $2k$ boxes in total.

The $k=0$ character has formal maximum
$$
 W_n=nF-R_n(R_n-1)-P+U_n-2n(\rho')-2n(\eta_n').
$$
It occurs if $H_n\ge0$ for large $a$ since $\rho_1=o(a)$ and $\eta_{n,1}\le j$. The maximum of any list is at most
$$
                           W_n-2k(R_n-o(a)).                                  \tag{20}
$$
Indeed the unoccupied correction increases by $k(2R_n+k-1)$. The singleton corrections lost are at most $4k\max(\rho_1,j)$, all other Schur corrections are nonnegative, and the change from prefactor letters is $O(k)$. Exactly
$$
          W_b-W_a=(j-1)g\big(2R_b+(j-1)g-1-j\big).                             \tag{21}
$$
For this use $\eta_b'=\eta_a'+(g^j)$ and $R_b=R_a-(j-1)g$. As $n(\rho')+n(\eta_n')=o(a^2)$, we have $(W_n-\omega)/a^2\to2v-\gamma^2$. This proves the vanishing below the boundary. At equality put $J_0=(W_b-\omega)/2=o(a^2)$. If it is negative both sides vanish. All contributing lists have $k=o(a)$ by (20).

We treat $j\ge3$ and $j=1$ with the same coefficient estimates but different groupings. For $j\ge3$ we may assume $N\ge\sqrt a$ since otherwise the [odd width theorem](../growing-odd/Comparison.md#1-statement) applies. In this range both $H_n\asymp N$ since
$$
         H_a=P+U_a+g-j+1,\qquad H_b=P+U_a+(j-1)(g-1).
$$
For $j=1$ we can assume $P\asymp a$ after subsequences. Indeed $\ell(\nu)+2=R_a+P\gtrsim a$ and if $P=o(a)$ the first column criterion applies. Thus $\gamma<1$ in this case.

## 8. Comparing lists at the boundary

Call a list without prefactor letters a base. Use $q=z^{-2}=e^{-t/a}$, $t\ge0$, with continuous values at zero tilt. For a genuine character $C$ of maximum $W$, write $C(z)=z^W C^\circ(q)$ and call $z^{-\omega}C(z)$ its tilted mass. Use $Q_h=\prod_{i=1}^h(1-q^i)$. The normalized Schur factor for $\theta$ on $U(m)$ is
$$
     \prod_{(i,l)\in\theta}\frac{1-q^{m+1+l-i}}{1-q^{h_\theta(i,l)}} .
$$
Here $h_\theta$ denotes hook length. The unoccupied factor gives $Q_{F+1}/(Q_{G_n}Q_{F+1-G_n})$.

**Widths at least three.** Restore all prefactor letters to their corresponding singleton groups and keep the nonsingleton groups fixed. To bound a source base by a target base, add $(g^j)$ to the transpose of its deficit singleton shape, padding to $j$ rows. This preserves the color multiplicity. In fact transpose the Schur product on $L$ and specialize to $j$ variables. The total desired shape and the singleton shape there both acquire the determinant power $g$, so every coefficient needed is the same. All other colors and shapes are unchanged. The target fits whenever the source does since $H_b-H_a=(j-2)g$ and all relevant occupied factors have $o(a)$ rows. The maximum increases by (21) with $R_b$ replaced by $R_b+k$.

Each restoration brings the resulting target base above the original list by at least $c_0 a m$ downward steps of two, where
$$
         m=s+r+g\,{\bf1}_{\rm source}
$$
and $c_0>0$ is fixed. Indeed the change from prefactors alone uses (20) with the same proof starting at the restored singleton shapes and $R_n$ increased by the base loss. The further change uses (21). Only target bases with nonnegative coefficient index $K=(W-\omega)/2$ need be retained.

Here and below the following precise summation rule is used. For an old singleton shape $\alpha$ and a restored one $\psi$ on the color side, the cost of the $s$ restored letters is at most $f^{\psi/\alpha}$, summing over $\psi$ times their restored color multiplicities. This follows by embedding the prefactor color representations in tensor powers and using Pieri. The product of the two path counts suffices for two colors. Prefactor shapes and degree choices and their binary dimensions together cost at most $C^{s+r}$ for $s+r>0$, by compositions, Cauchy and the binary tensor power bound. In real estimates we retain the factor $f^\alpha/f^\psi$, so the paths sum out exactly since
$$
        \sum_{|\alpha|=|\psi|-s} f^\alpha f^{\psi/\alpha}=f^\psi .              \tag{22}
$$
For the source this summation takes place before addition of the determinant rectangle. The rectangle addition is injective on base lists. Thus each bound can be summed at the tilt of the particular restored target, even if different shapes require different tilts.

For a given target base the tilted masses of all lists with this $m\ge1$ charged to it, divided by its own mass including multiplicity, are bounded by
$$
               \left[C(1+t)^C e^{-c_0 t}\,N/a\right]^m .                       \tag{23}
$$
We may decrease $c_0$ and increase $C$ throughout. Here are the details. Removing $s$ boxes from a singleton Schur factor in top normalization costs at most
$$
              \left(C(1+t)N/a\right)^s f^\alpha/f^\psi .
$$
The removed numerator lengths are at least $a/2$ for large $a$. For the inverse hooks the ratio is at most $(1-q)^s N^s f^\alpha/f^\psi$ since $(1-q^u)/u$ decreases and remaining hook lengths can only shrink. Each increase in the unoccupied exterior order costs at most $1/(1-q^{G_n+1})$ times a numerator of length $O(a)$, bounded in ratio by a constant since $G_n\gtrsim a$. Prefactor binary factors have the dimension bound above.

To pass from the target base back to the source base the $jg$ extra boxes in the deficit singleton are removed as full columns of height $j$ on its binary label. In the hook products the numerator of the dimension formula for $d_\beta$ in Section 6 cancels. Hence this costs at most $(C(1+t)N/a)^{jg}$ including the removed finite numerators. For the exterior factor use its hole order, which decreases by $(j-2)g$ at cost at most $C^g$ since the other side is at least a constant times $a$. The increase of the binary degrees by $g$ on common factors costs at most $\exp(Cg)$, pairing remaining finite numerators of lengths $\gtrsim a$ and using $(1-q^{u+g})/(1-q^u)\le1+g/u$ on $O(N)$ factors. For the exterior rectangle first decrease the hole order at fixed total alphabet size, then increase the alphabet. The maximum changes already proved give the exponential in (23). Finally $N=O(a)$, so any extra powers of $N/a$ can be dropped at exponential cost in $m$.


**Width one.** Use the paired expansion of [Column, Section 2](../column-fraction/Column.md#2-a-paired-product), obtained by transposing only the deficit alphabet in (19). In the notation here $P$ is the excess and $g$ is the gap. Count $j_1$ occupied exterior sites and $v_1$ occupied symmetric sites of positive index. Let the prefactor supply $s$ positive letters and $l$ deficit letters. Write
$$
 \begin{gathered}
     d=j_1+v_1,\quad k=P-j_1+l,\quad G=R_a+k,\qquad
           D_1=a-G-d=U_a-l-v_1 .
 \end{gathered}
$$
The unoccupied factors are $\bigwedge^G U(f-1)$ and $\operatorname{Sym}^{n-G-d}U(f)$. The leading maximum is $W_a=W_b$. The estimate (20) holds here too. Indeed at most $2k$ positive boxes are lost from the exterior singletons, reducing their correction by at most $4k\rho_1$. The unoccupied exterior maximum changes by $k(f-2R_a-k)$, the remaining site count drops by $k$ and other changes can increase weight by only $O(k)$ besides that correction, as in [Binary lift, (26)](../binary-lift/Lift.md#10-a-finite-estimate-near-the-first-weight). Thus $k=o(a)$ for any contributing list. In particular $G\sim\gamma a$, $d=P-o(a)\asymp a$, $v_1\le k$.

Pair the target and source with the same occupied list. Their maxima agree because all $d$ occupied factors change by $g$ per box in binary degree and the change of the unoccupied maximum cancels this. The unoccupied normalized products are
$$
         T:\ \frac{Q_{b+D_1}}{Q_G Q_{D_1+d}Q_{D_1+g}},
       \qquad S:\ \frac{Q_{b+D_1}}{Q_G Q_{D_1}Q_{D_1+g+d}} .                  \tag{24}
$$
The source requires $D_1\ge0$ and the target $D_1+g\ge0$, since $D_1+d=a-G\asymp a$. The occupied Schur numerators have lengths $a+\delta_i,b+\delta_i$ for $1\le i\le d$. Crucially $\delta_i\ge-o(a)$ even though $P$ can be linear in $a$. The exterior singleton binary label has length at most $\rho_1=o(a)$, and other occupied groups have sizes and indices $O(k+1)$. Also $\delta_i=O(a)$. Hence $a+\delta_i-D_1-i\ge G-o(a)\gtrsim a$. No small constant on $P/a$ is needed.

For the pair of characters $C_T,C_S$ put $\Delta=1-C_S(z)/C_T(z)$ at the real tilt. This is one if the source is missing. Otherwise (24) gives
$$
 \begin{aligned}
    \Delta&=1-\prod_{i=1}^d(1-B_i),\\
    B_i&=q^{D_1+i}\frac{1-q^g}{1-q^{D_1+i+g}}
                         \frac{1-q^{a+\delta_i-D_1-i}}{1-q^{a+\delta_i}} .
 \end{aligned}                                                               \tag{25}
$$
The last quotient is bounded above and below by positive constants, and $0<B_i<1$. Consequently $\Delta\gtrsim a^{-1}e^{-2t}$. At $q'=q e^{\mathrm i\xi}$, $a|\xi|=o(1)$, the difference ratio is $\Delta(1+O(a|\xi|))$ by [Column, (18)](../column-fraction/Column.md#5-the-gain-from-keeping-a-pair-together). Its proof uses the length bounds just checked, regularizing the quotients at zero and telescoping the product.

Restore the $s$ positive prefactor letters as exterior singletons and remove all prefactors. With $m=s+l$ the old parameters relative to the base are $G+m,D_1-l,d-s$. The target fits after restoration. The old maximum falls short by at least $c_0 a m$ steps by the preceding correction estimate starting at the base. The old gain satisfies
$$
              \Delta_{\rm old}\le C(l+1)e^{tl/a}\Delta                        \tag{26}
$$
by (25), as in Column (19). For $D_1\ge l$ compare the first two factors termwise and use $\Delta\asymp\min(1,\sum_i B_i)$. For $0\le D_1<l$ use $B_1$ alone, and for negative $D_1$ use $\Delta=1$. The target masses satisfy (23). The exterior order increases at bounded normalized cost, the symmetric order decreases and the singleton removal uses (22) as before. Binary prefactor dimensions cost at most $C^m$ including the reciprocal coefficient $U(l_0)$ for $l_0\le l$. Use $\Delta=1$ for all unpaired target bases at $j\ge3$.

## 9. Individual coefficients

Here are the estimates turning (23) into a comparison of multiplicities. If $\gamma<1$, $N\asymp a$ and all relevant $k=o(a)$. If $\gamma=1$ then $j\ge3$, $\sqrt a\le N=o(a)$ and we first retain only $k\le\eta N$ for a sufficiently small fixed $\eta>0$. Restoration can only decrease $k$. In these ranges there is a Gaussian rectangle from the unoccupied exterior factor on every side, with sides comparable to $a,N$ respectively, since $G_n\sim\gamma a$ and $H_n-k\asymp N$ or, for $j=1$, $a-G\asymp a$. The other factors together use $O(N)$ boxes with binary dimensions $O(a)$, and all their finite numerator lengths except those of the prefactors are at least a constant times $a$. A binary prefactor factor of small dimension can always be kept as a polynomial. Charges below refer to the absolute value of the old coefficient, paired before taking the absolute value at width one, with multiplicities distributed by (22).

**Indices $K\ge aN/\log^3 a$.** For each base tilt the target character $C_T$ to have mean weight $\omega$, equivalently mean step $K$ from its maximum. The tilt is unique and nonnegative by symmetry and positive variance. For $t>0$ each inverse hook contribution to the mean step is at most $a/t$, so $t=O(\log^3 a)$. If $\gamma<1$ then $K\le J_0=o(a^2)$ forces $t\to\infty$. In fact at bounded tilt the rectangle alone has mean step comparable to $aN$.

We spell out the application of [Column, Sections 6–7](../column-fraction/Column.md#6-the-coefficient-scale). The hypotheses used in its Fourier bounds are the rectangle, $N\ge\sqrt a$, the hook counts and length bounds just verified, and the tilt bound. If $\sigma$ is the standard deviation in steps for any of these products at the base tilt, then
$$
         c\,Na^2/(1+t)^3\le\sigma^2\le C Na^2 .
$$
On $|\xi|\le\log^{16}a/(a\sqrt N)$ the centered log characteristic function is $-\sigma^2\xi^2/2+O(Na^3|\xi|^3)$ and off the arc the modulus is at most $\exp(-c\log^{18}a)$. The lower variance and the decay follow from the single rectangle, by the consecutive Bernoulli representation in Column (21)–(23). Other factors are independent genuine characters. For their derivative bounds one regularizes every numerator and denominator by its linear term, or splits binary prefactors into irreducibles. These estimates apply also to the old lists at the same tilt.

Along subsequences with $\omega/(a\sqrt N)\to\infty$, the base difference coefficient is asymptotic to
$$
           \Delta\,\frac{(1-q)z^{-\omega}C_T(z)}{\sqrt{2\pi}\sigma_T},          \tag{27}
$$
where $\sigma_T$ denotes the target deviation. Indeed $(1-q)\sigma_T\to\infty$ by the variance bound at growing tilt and by integration of the variance at bounded tilt. Multiply by $1-q'$ for the binary first difference, and use (25) on the central arc. At $\omega=O(a\sqrt N)$ instead take zero tilt for this base and all its charges. Here the coefficient is asymptotic to
$$
    \frac{\Delta C_T(1)}{\sqrt{2\pi}\sigma_T}
       \left(e^{-\omega^2/(8\sigma_T^2)}
                          -e^{-(\omega+2)^2/(8\sigma_T^2)}\right).             \tag{28}
$$
Use symmetry to integrate the two sines $2\sin((\omega+1)\xi/2)\sin(\xi/2)$, bounded in modulus by $(\omega+1)\xi^2/2$. This gives relative accuracy also at $\omega=0$, since the bracket is comparable to $(\omega+1)/\sigma_T^2$ for any fixed bound on $\omega/(a\sqrt N)$. The off-arc bounds beat the loss from $\Delta^{-1}$ in both cases. The second case requires $\gamma=1$ by $v=\gamma^2/2$ and $p=O(a)$.

For each old list the corresponding absolute bound divided by the base coefficient is at most $C(1+t)^C(l+1)e^{tl/a}$ times the ratio of target masses, or of the single old mass to the target mass at $j\ge3$ with $l=0$. Indeed centering an old integrand is unnecessary in the upper bound. Use (26) and the variance ratio on the arc, integrating $1-q+|\xi|$ in (27) and the sine bound in (28), exactly as in Column (25). The factor $(1-q)\sigma_{\rm old}$ also diverges in the first case. Now (23) is summable with sum $o(1)$ relative to (27) or (28), since either $t\to\infty$ or $N/a\to0$. This proves the comparison for these bases.


**Indices $0\le K<aN/\log^3 a$.** For a base remove the finite numerators temporarily. Let $\mathcal D$ be the product of all occupied inverse hooks. At $j\ge3$ use
$$
            F_0=\mathcal D/Q_{H_b-k},\qquad h_0=0 .
$$
At $j=1$ use
$$
             F_0=\mathcal D/(Q_{D_1+d}Q_{D_1+g}),\qquad
                    h_0=\max(0,D_1+1).
$$
The leading series after taking the first difference dominates coefficientwise
$$
                           q^{h_0}(1-q)F_0 .                                  \tag{29}
$$
For $j\ge3$ this is the whole leading series. At $j=1$ with $D_1<0$ the source is absent. For $D_1\ge0$ factor out the common $Q_{b+D_1}/Q_G$ before dropping numerators. Keeping $1/Q_{D_1+d}$ on both sides and replacing $Q_{D_1+d}/Q_{D_1+d+g}$ by one in the source leaves the factor $1/Q_{D_1+g}-1/Q_{D_1}$. The partitions counted there include all obtained by adjoining a part $D_1+1$ to a partition with parts at most $D_1+g$. Cancel $1-q$ against $Q_{D_1+d}$. This proves (29), and there are no terms before $h_0$.

The corrections to this leading series start at least $c_9 a$ steps after $h_0$ for a fixed $c_9>0$. At width one the common product $Q_{b+D_1}/Q_G$ multiplies the whole difference and starts changing it only at $G+1$ additional steps. The other changes have absolute starting lengths at least $D_1+d+1$ or $a-o(a)$, both exceeding $h_0+c_9 a$ since $d,G\gtrsim a$. With $j\ge3$ the exterior numerator starts at $G_b+1$ and the claim follows from the other length bounds. For old lists the maximum loss is at least $c_0 a m$ and at width one their $h_0$ decreases by at most $l\le m$. Thus, after decreasing $c_9$, if $K'=K-h_0<c_9 a$ the base coefficient is nonnegative and there are no charges.

Suppose now $K'\ge c_9 a$. Write $F_1=(1-q)F_0$. This product of inverse factors contains the run $2,\ldots,H$ with $H\gtrsim N$ from one $Q$ denominator, and has $O(N)$ lengths each $O(a)$. Choose $q=e^{-s}$ so its mean degree is $K'$. It has a unique such $s>0$ and
$$
                c\log^{3/2}a/a\le s\le C .                                   \tag{30}
$$
Indeed the mean is $\sum_h h/(e^{sh}-1)$, at most $C N/s$. At $s=c\log^{3/2}a/a$ the run alone gives at least a constant times $\min(N,1/s)/s$, larger than $aN/\log^3 a$ for small $c$. We claim
$$
          [q^{K'}]F_1\ \ge\ a^{-C} e^{-o(as)} q^{-K'}F_1(q) .                 \tag{31}
$$
The coefficient notation on the left refers to the series before evaluation at the indicated real point.

Here is a proof uniform over the possible hook lists. If $M=1/s\ge a^{2/5}$, tilt the independent geometric factors at this $s$. Their step variance $\sigma^2$ lies between $c L M^2$ and $C N M^2$, with $L=\min(H,\lfloor M\rfloor)$. The lower bound uses the run. For $|\theta|\le1/(20M\log a)$ the centered log characteristic function is
$$
             -\sigma^2\theta^2/2+O(M\log a\,\sigma^2|\theta|^3),
$$
and the modulus is bounded by $\exp(-c\sigma^2\theta^2)$. Indeed each length $h$ has variance $h^2 e^{-sh}/(1-e^{-sh})^2$, and the absolute third derivative is bounded by this times $2h/(1-e^{-sh})$. Terms with $h>20M\log a$ are negligible even after summing these derivatives. On shorter lengths use the exact modulus
$$
              \left(1+\frac{\sin^2(h\theta/2)}
                                 {\sinh^2(sh/2)}\right)^{-1/2}.
$$
Off the small arc on $[-\pi,\pi]$ the run up to $L$ bounds the product by $\exp(-c L/\log^2 a)$. For $L|\theta|\le1$ use the preceding formula on the upper half of the run, obtaining a drop of order at least $L\min(1,M^2\theta^2)$. For $L|\theta|\ge1$ the sum of squared sines on the run is at least $cL$ by the geometric sum bound and its compact scaled limit. Thus Fourier inversion gives probability asymptotic to $1/(\sqrt{2\pi}\sigma)$ at the integer mean, since $M\log a/\sigma=o(1)$. This proves (31).

If $1/s<a^{2/5}$, reserve one copy each of lengths two and three and let $\sigma_0$ be the deviation of the remaining product at $s$. At a new parameter $s'\ge s$ give the remaining product mean $K'-4\sigma_0-4/s-10$. This is possible for large $a$ since $\sigma_0=O(\sqrt N/s)=o(a)$ and the reserved mean is at most $2/s$. Its deviation decreases in $s'$ so Chebyshev places at least $3/4$ of the mass between $K'-6\sigma_0-4/s-10$ and $K'-2$. Fill each missing degree by twos and threes. For precision in comparing the two evaluations, the mean at $2s$ is at most $K'/2$, so $s'\le2s$. At $s'$ the reserved factors cost at most a polynomial in $a$ times $\exp(O(s'\sigma_0))$ to supply the missing degree. Also $e^{s'K'}F_1(e^{-s'})\ge e^{sK'}F_1(e^{-s})$ by minimization. Since $s'\sigma_0=O(\sqrt a)=o(as)$, this proves (31) in this case as well.

To bound errors take absolute series coefficients in finite corrections at this real point. A product or reciprocal product of $O(a)$ factors of lengths at least $c a$ differs from one in this norm by $O(a e^{-c a s})$. Relative to $q^{h_0} F_0(q)$ the base corrections cost at most $a^C e^{-c a s}$ after decreasing $c$. At width one apply the common numerator to the difference first, using
$$
          0\le 1-\prod_{i=D_1+1}^{D_1+g}(1-q^i)\le g q^{D_1+1}
                         \qquad(D_1\ge0)
$$
in the real bound for the nonnegative partition difference. The other errors start at lengths at least $h_0+c a$ as above. Applying $1-q$ in absolute value costs at most two. For old lists the analogous absolute bound is $a^C q^{h_{0,\rm old}}$ times their target normalized real product, since all removed numerator products are $1+o(1)$ there. This bound keeps the cancellation at width one. Include prefactor polynomials by their real values. Thus after the maximum shift and (22)–(23) the total cost relative to $q^{h_0}F_0(q)$ is at most
$$
         a^C\sum_{m\ge1}\left[C(1+as)^C e^{-c_0 as+s}\,N/a\right]^m .
$$
The estimates in (23) hold for arbitrary $t=as\ge0$. By (30) this and the base errors are negligible compared with (31), even paying $(1-q)^{-1}=O(a)$ and converting the absolute series bound to the coefficient bound by $q^{-K}$. This finishes the comparison at small indices.

## 10. Summation

The estimates in Section 9 are uniform over the retained bases. Indeed a failure of uniformity selects a sequence of offending bases. Pass to the two index ranges and, as necessary, to bounded or divergent $\omega/(a\sqrt N)$ and $t$. The constants just used apply on that subsequence. Hence summing the charges using (22) proves comparison when $\gamma<1$. If a restored base has no contribution and its shift or coefficient range excludes the charges, no relative bound is needed for it.

It remains to justify dropping $k>\eta N$ when $\gamma=1$. In this case $j\ge3$ and $\sqrt a\le N=o(a)$. If any such list contributes, (20) gives $J_0\gtrsim aN$. Thus the leading target base has bounded tilt and by (27) or (28) its coefficient is at least $a^{-C}e^{-C N}$ times its dimension. Indeed its maximum is $O(aN)$ by the hole representation, and all dimensions in that product are positive. The near charges leave at least half this lower bound eventually.

For clarity we give the dimension estimate for the discarded lists. On each side put $x=P-|\alpha|$, $y=U_n-|\beta|$, $B_0=\sum_{i+l\ge2}b_{il}$. Then $x+y=k+B_0$ and $B_0\le k$. Relative to that side's leading dimension, the unoccupied holes and two singleton groups together cost at most
$$
     (CN/a)^{k+x+y}\frac{f^\alpha f^\beta}{f^\rho f^{\eta_n}} .
$$
This is the same hook bound as for (23) at zero tilt, now keeping the factor $N/a$ on each removed hole. All remaining binary dimensions per site are $O(a)$. For a nonsingleton type with count $b_0$ the Cauchy sum costs at most $(Ca)^{b_0}/b_0!$ times the unrestricted tensor power of its color factor in coefficientwise Schur order. Indeed the binary dimension for label $\theta$ is at most $(Ca)^{b_0} f^\theta/b_0!$ by hook-content. Summing $f^\theta$ times the transposed color Schur functor gives its tensor power. Embed each color factor in the tensor power of its letters and include the prefactors, whose binary dimensions and choices cost at most $C^k$. Then (22) on both colors pays for all paths. Thus the total relative dimension bound for the counts, after summing shapes, is
$$
               C^k(N/a)^{2k}\frac{N^{B_0}}{\prod b_{il}!}.
$$
Summing the last fraction over counts of cost at most $N$ gives at most $2^N\exp(N\sum_{i+l\ge2}2^{-(i+l-1)})$ by weighting each item by $2^{-(i+l-1)}$. The source leading dimension is at most $e^{O(N)}$ times the target's by the determinant comparison at zero tilt. Therefore the discarded absolute contributions relative to the leading target dimension are at most
$$
                       e^{O(N)} (N/a)^{2\eta N}=o(a^{-C}e^{-CN})
$$
for any fixed $C$, since $\sqrt a\le N=o(a)$. This proves comparison also at $\gamma=1$, completing the proof of Theorem 2 and hence Theorem 1 subject to the indicated earlier results.

The main limitation of the argument is the condition on the third row. It controls both the deletion of singleton boxes in (20) and the transposed length in (11). A third row of linear size can cause a quadratic change in the maximum through $n(\rho')$. The boundary in (2) should not be extrapolated to that setting.

## 11. Where the inequality is strict

We record a finite rule in the range of the limiting calculation. The onset of its validity is still asymptotic.

**Theorem 3.** Fix $\delta>0$ and $C<\infty$. For some $\epsilon>0$ and all sufficiently large $a$, suppose
$$
     1\le g\le\epsilon a,\qquad B\ge\delta a^2,\qquad
     p\le Ca,\qquad 2\le\nu_1\le\epsilon a,\qquad\ell(\lambda)\le a .
$$
For each odd $j\ge1$ form the data of Section 7, in particular $R_b=b-\sum_{i=1}^{b-2}|\nu_i-j|$. Keep only $R_b>0$ and put
$$
 \begin{aligned}
      B_j&=j+\binom{R_b}{2}+
               \sum_{i=1}^{b-2}\binom{|\nu_i-j|}{2}
                  +{\bf1}_{j=1}(U_a+1),\\
      B_\ast&=\max(\{0\}\cup\{B_j:R_b>0,\ j\ {\rm odd}\}).
 \end{aligned}                                                               \tag{32}
$$
Then $T>S$ exactly for $B\ge B_\ast$, with two exceptions.

* There is equality if $g=1$, $\nu=(2,1^{a-3})$, $a\equiv1\pmod4$ and $\lambda_1=B$.
* If $g=1$ and $\nu=(j^{a-2})$ for odd $j\ge3$, replace the test by the exact formula
$$
             S=0,\qquad T=[U(\omega)]\bigwedge^j U(a-j+1).                     \tag{33}
$$
In the latter case the coefficient may have gaps. Tails of width at most one, excluded in the hypotheses, always give equality.

**Proof.** Again work along sequences with $g=o(a)$, $\nu_1=o(a)$. Only bounded $j$ can occur in (32), since $(b-2)j\le p+b$ when $R_b>0$. The sum of binomials in (32) is $o(a^2)$ for such $j$. Thus $B_\ast/a^2\to v_0$ and if $v_0>0$ only the unique odd $j$ with $d_j<1$ matters eventually. Theorem 2 settles $v<v_0$ and $v>v_0$ except for its zero log ratio. In that exception $p=o(a)$ or the first column criterion applies. In the former case the minimum threshold of [Linear area, (2)](../linear-area/Area.md#1-results) is $O(a+p^2)=o(a^2)$ and its extra equality is at a subquadratic second row. In the latter case use the first column criterion with $R_b=2+\ell(\nu)-P\asymp a$ and its stated exception. Indeed for $j=1$ its threshold is precisely $B_1$.

Suppose now $v=v_0>0$. For the relevant width, by homogeneity,
$$
   J_0=B-j-\binom{R_b}{2}-n(\rho')-n(\eta_b')
              =B-B_j+{\bf1}_{j=1}(U_a+1).                                    \tag{34}
$$
If $j=1$ and $P=o(a)$ use the first column criterion again. Otherwise in the width-one argument $P\asymp a$. The leading list has $h_0=U_a+1$. For every other list the drop in $h_0$ is at most $l+v_1\le k$, while its step loss is at least $k(R_a-o(a))$. Hence there is no difference below $J_0=U_a+1$. For $j\ge3$ there is nothing below $J_0=0$ by (20)–(21).

For $J_0$ at or above the required threshold, Sections 9–10 give strict positivity wherever applied. In the initial interval $0\le J_0-h_0<c_9a$ the leading series in (29) has a part of size one left after the first difference. At width one this follows from $d=P\ge1$ in the leading list and $D_1+d\ge1$. At larger widths it follows from $H_b\ge1$ and $U_b>0$. The further indices have strictly positive leading contribution by (27), (28) or (31), after all charges.

For completeness consider $j\ge3$, $N<\sqrt a$, omitted in Section 7. Write $D_2=N+H_b$. If $H_b=0$ then $P=U_a=0$, $g=1$. The source has negative hole order, and on the target only the leading character fits. Its unoccupied factor is a determinant and $\eta_b'=(1^j)$, giving (33). Otherwise $H_b\ge1$. In $0\le J_0<a/2$ the leading inverse hooks give a strictly positive coefficient as above, since other target groups, finite numerators and the entire source start later by (20)–(21) and the length bounds. Suppose $J_0\ge a/2$.

* For bounded $N$ pass to fixed data. Then $D_2\ge5$, since the minimum $N=3$ forces $H_b=0$. Also $W_b=D_2a+O(1)$ and $\omega/a$ has subsequential limits strictly below $D_2$. The [bounded tensor estimate](../binary-holes/Bulk.md) gives a positive target, and the [bounded changes comparison](../binary-holes/Comparison.md#1-statement) gives strictness if the source is positive.
* For $N\to\infty$, $D_2\asymp N$, $D_2^{3/2}=o(a)$. Apply the [odd width theorem](../growing-odd/Comparison.md#1-statement) for strictness when $S>0$. When $S=0$ only its target estimates are needed. We specify why they apply. In [Small index](../growing-odd/SmallIndex.md) with $J_0/D_2^2$ bounded the target proof takes $m=0$ there and requires a remaining size-one factor in the leading product. This follows from $H_b\ge1$ and $U_b>0$ in place of the lower bound on $H_b$ inferred there from $S>0$. The tilted lower bound and target error estimates then give positivity, omitting all source terms. In [Large index](../growing-odd/LargeIndex.md) with $J_0/D_2^2\to\infty$ take $\Delta=1$ and keep the target character alone. Its variance and localization use $D_2$ hooks of lengths at most $D_2$ with numerators $a+O(D_2)$. The bound (8) there for the target errors is $(C D_2^3/a^2)^k$ relative to the leading mass. The proof of (9) there applies to these errors alone, using at least half the hooks at losses $k\le D_2/8$ and the geometric bound thereafter. The two positive formulas (2) there now apply to $T$. Neither target estimate needs a source support assumption.

This proves (32)–(33). In particular the uniform choice of $\epsilon$ and the onset follow by excluding violating sequences exactly as for (1).

**Example.** Let $4\mid a$, $g=1$ and $\nu=(3^{3a/4})$. The relevant odd width is three, $R_b=a/4+4$, and
$$
       v_0=1/32,\qquad B_\ast=3a/4+\binom{a/4+4}{2}.
$$
For sufficiently large $a$ the difference is positive from $B_\ast$ through the largest permitted $B$ and zero below it. In fact the interval $B<B_\ast$ is excluded by (20) since $R_b\sim a/4$, also if $B=o(a^2)$. At $B=B_\ast$ the difference is one. The predicted ratio at $B/a^2\to1/2$ is approximately $0.025563753$ by (3). At $B/a^2\to1/4$ it is approximately $0.021633465$. The [finite coefficients](rectangles.txt) and [limiting parameters](parameters.txt) are separate calculations. At $a=8$ this family is the exceptional full rectangle (33).
