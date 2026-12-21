# Products of row lengths at growing height in ordinary Foulkes multiplicities

Research draft of 21 December 2026. Independent review and formal verification are pending.

For a fixed number of rows below the first, we propose a bound on the product of their lengths in a possible counterexample of sublinear height. A large constant in an earlier sufficient condition can then be replaced by any positive constant. We prove a strict comparison of increments at a scale determined by the product. The estimate keeps a lower partition of comparable size in the calculation.

## 1. Statements

Let $1\le a<b$ and $\lambda\vdash ab$. Over $\mathbb C$ write
$$
             S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
                  \qquad p_j=\sum_{i>j}\lambda_i .
$$
Use zeros for missing rows. A counterexample means $S>T$.

**Theorem 1.** Fix an integer $d\ge2$ and constants $\eta,\delta>0$. For some $\epsilon>0$ and all sufficiently large $a$, uniformly in $b>a$,
$$
 \boxed{\quad
 \ell(\lambda)\le\epsilon a,\qquad \lambda_{d+1}\ge a^{1+\eta},\qquad
       \prod_{i=2}^{d+1}\lambda_i\ge\delta a^{d+1}
                      \quad\Longrightarrow\quad S\le T .\quad}              \tag{1}
$$
For example, this treats two rows below the first of lengths at least $c a^{3/2}$, for any fixed $c>0$, with no further size condition on the lower rows. The height constant may depend on $c$.

**Corollary 2.** Along any sequence of counterexamples with $a\to\infty$ and $\ell(\lambda)=o(a)$ one must have
$$
      \boxed{\qquad p_j=o(a^{1+1/j})\quad\text{for every fixed }j\ge1,
                                   \qquad b=o(a^{3/2}).\qquad}                \tag{2}
$$
In particular for any fixed $c>0$, all sufficiently large counterexamples with $b\ge c a^{3/2}$ would have height at least $\epsilon_c a$ for some $\epsilon_c>0$. The previous [degree bound](../cycle-sums/Degrees.md#1-a-bound-with-no-condition-on-the-partition) permits all heights at a sufficiently large constant. Here the constant in the degree condition can be arbitrarily small at the cost of a height hypothesis.

**Theorem 3.** Write $\lambda=(\lambda_1,\mu_1,\ldots,\mu_d,\sigma)$, with $d\ge2$ fixed and $\mu_d>0$. Set
$$
     N=\left(\prod_{i=1}^d\mu_i\right)^{1/(d+1)},\qquad
       R_i=\mu_i/N,\qquad R=R_1,\qquad B=N/R .
$$
Suppose $a\to\infty$ and
$$
 \begin{gathered}
       \liminf\mu_1/a>1,\qquad N=O(a),\qquad R_d\to\infty,\qquad
                     B/\log N\to\infty,\\
                   |\sigma|=O(N),\qquad\ell(\sigma)=o(N).
 \end{gathered}                                                               \tag{3}
$$
Then $T>S$ eventually. In fact for the centered increment $D$ and upper bound $Z$ for the cost of the cap defined in Section 2, there is a constant $c>0$ along the sequence such that
$$
                        D>0,\qquad Z\le e^{-cB}D .                            \tag{4}
$$
There is no upper restriction on $b$. No small fixed constant on $|\sigma|/N$ is needed. For instance one can take $a=h^2$, $b=a+1$, $\mu_1=\mu_2=h^3$ and $\sigma=((C h)^h)$ for any fixed positive integer $C$, filling the first row from the area. Then $N=a$, $R=B=h$, and the mass after every fixed initial block divided by $N$ tends to $C$.

**Deductions.** We first give the dependencies of the first two statements. If (1) fails take a sequence of failures with $a\to\infty$ and $\ell(\lambda)/a\to0$. The [absolute product bound](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) with $r=d+1$ gives $N=O(a)$ and the lower product bound gives $N\gtrsim a$. Thus $R_d\gtrsim a^\eta$ and $B=\prod_{i=2}^d R_i\gtrsim a^{(d-1)\eta}$. The [linear deviation bound](../thin-classes/Thin.md#1-the-comparison) with the same $r$ gives $\sum_{i>d+1}^b|\lambda_i-c'|=O(a)$ for some $c'\ge0$. Since $b-o(a)$ entries are zero, $bc'=O(a)$, so $|\sigma|=O(N)$. This contradicts Theorem 3.

For (2), the first index is the [first-row consequence of the height bound](../cycle-sums/Cycles.md#11-a-positive-limiting-relative-gap). For fixed $j\ge2$, the same zero argument in [Absolute bounds, Corollary 2](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) at index $j+2$ gives $p_{j+1}=O(a^{1+1/(j+1)})$. If $p_j\ge c a^{1+1/j}$ on a subsequence then $\lambda_{j+1}\ge(c/2)a^{1+1/j}$ eventually there. This contradicts (1) with $d=j$, $\eta=1/(2j)$ and $\delta=(c/2)^j$. Finally $b<a+p_2$ in a counterexample by [Peng, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3). This proves (2), including the uniform consequence by contradiction.

**Method.** The proof of Theorem 3 below uses the marked permutation estimates from [Cycles, Sections 3 to 5](../cycle-sums/Cycles.md#3-a-sum-of-permutations-with-no-marked-fixed-points). It does not require the absolute product or linear deviation bounds. We use the strip method of [Peng, Section 6](https://hexagonmath.org/pdf/2612.01518v1#page=14) and the [earlier growing-height argument](../singleton-count/Strip.md). The earlier small partition estimate in this range assumed $|\sigma|=o(N)$. At size $O(N)$ the count mean and the spatial equations can both change at leading order. We keep the corrections inside the exponent, and compare at identical radii on the two sides.

## 2. A centered increment with an unrestricted count of sites

Write $\omega=(\mu_1,\ldots,\mu_d,\sigma)$, $t=\ell(\omega)$, $n=a+1$ and $L=|\omega|$. We have $\prod R_i=N$, $R\ge N^{1/d}$, $R\log N=o(N)$, $a\le NR$ eventually and $N\to\infty$. Thus
$$
                L+\mu_1=O(NR)=o(a^2),\qquad L>n+t
$$
eventually, the latter since $\liminf\mu_1/a>1$ and $t=o(a)$.

For an alphabet $U$ of $t$ letters set $H=\sum_{i\ge0}h_i(U)$ and $W=\prod_{u\in U}(1-u)$. Let $I_j(\xi)$ be the multiplicity of $\xi$ in translation-invariant polynomials on $j$ vector arguments, symmetric under their permutations. Each argument is called a site. The character is $W h_j[H]$, since separating the mean gives one free polynomial ring on which permutations act trivially. Write $\omega\succ\chi$ for interlacing, so $\omega/\chi$ is a horizontal strip. Put
$$
       D=I_n(\omega)-I_a(\omega),\qquad
       Z=\sum_{j=n}^{\mu_1} Z_j,\qquad
       Z_j=\sum_{\omega\succ\chi,\ L-|\chi|=j} I_a(\chi).
$$
Then
$$
                          T-S\ge D-Z .                                        \tag{5}
$$

For completeness, dehomogenize each degree-$f$ site in the initial letter. The other letters transform as the defining representation. Raising into the initial letter becomes simultaneous differentiation over sites. Thus the multiplicity with first row $mf-L$ and lower label $\omega$ on $m$ symmetric sites counts the indicated highest vectors subject to degree at most $f$ at each site. Homogenizing recovers them since the first row is legal here. In particular $S\le I_a(\omega)$. On $n$ sites the relative coordinates are the centered first $a$ sites and the last site minus the mean of the first $a$. Only this last vector depends on the last site. Its homogeneous parts of degrees $j\ge n$ have coefficients on the centered first $a$ sites invariant under their permutations. By Pieri their total multiplicity at $\omega$ is at most $Z$. Killing these parts caps every site at $a$ by symmetry. Multiplying by the initial pure power in the symmetric algebra of $\operatorname{Sym}^a$ then raises the site count to $b$ injectively. This proves (5), as in [the centered projection argument](../separated-coordinate/Projection.md#2-retaining-the-shape-of-the-loss).

Let
$$
    Q(z;U)=\prod_{|\alpha|\ge2}(1-z U^\alpha)^{-1}
            =\sum_{v\ge0}z^v h_v[H-1-h_1],\qquad
             B_v(\rho)=[z^v s_\rho(U)] W Q(z;U).
$$
Products and coefficient identities are interpreted at fixed degree. Since $h_n[H]-h_{n-1}[H]=h_n[H-1]$, splitting the sites of degree one gives
$$
         D=\sum_{v=0}^n\ \sum_{\omega\succ\rho,\ L-|\rho|=n-v} B_v(\rho).
                                                                                \tag{6}
$$

**Sign of the summands.** Every summand in (6) is nonnegative for $L>n+t$. Here is a degree argument for the usual Koszul calculation. Let $A=\operatorname{Sym}(\mathbb C^t)$ and $J=A_{\ge2}$. The Koszul complex on the $t$ coordinate sums acting on $J^{\otimes v}$ has Euler character $W h_v[H-1-h_1]$ after averaging over the $v$ sites. Resolve $J^{\otimes v}$ by tensoring $v$ copies of the complex $A\to A/J$, with $A$ in position zero. Every term except the last has a free polynomial site, so is free over the algebra of the coordinate sums by changing this site to the sums. The long exact sequences shift positive Koszul homology in position $i$ to homology in position $i+v$ on $(A/J)^{\otimes v}$. The latter chain groups have total degree at most $v+t$, since the exterior degree is at most $t$ and the quotient has degrees zero and one. Thus in degree $|\rho|=L-n+v>v+t$ all positive homology vanishes before taking invariants. Exactness of averaging proves the assertion. For $v=0$ it follows directly from the degree of $W$.

**Two upper bounds.** By Pieri,
$$
        Z_j\le [s_\omega] h_j Q(1;U),\qquad
        Z_j\le [s_\omega] h_j h_a[H].                                        \tag{7}
$$
Indeed the centered ring is a quotient of the free algebra on polarized power sums of degrees at least two. To see generation before centering, multiply single-site sums and induct on coincidences of the chosen sites. On centering the degree-one sums vanish, and any centered invariant extends by subtracting the mean. The second bound simply drops the centering condition. We will use (6) for a single $v$ and (7) with the same spatial evaluation as in that summand.
## 3. The choice of strip and the coefficient estimates needed

A strip of size $n-v$, $0\le v\le n$, is removed from the first $d$ rows of $\omega$ in row order. Use capacities $\mu_i-\mu_{i+1}$ with $\mu_{d+1}=\sigma_1$ and zero when absent. Denote the amounts by $r_i(v)$, with $\theta_i=\mu_i-r_i(v)$. This is defined even for real $v$. The strip fits since $\sigma_1=O(N)=o(\mu_1)$ and $n$ stays a fixed fraction below $\mu_1$. Any affected row still has length at least $\mu_1-n$ by summing the earlier capacities. Thus $\theta_i\asymp\mu_i$ throughout. Take subsequences as necessary for the limits below.

Write $\sigma_i/N\to t_i$, $|\sigma|/N\to M$ and $D_0=M-\sum_i t_i\ge0$. Keep a fixed initial block of $k$ positive limits. If there are finitely many, keep them all, possibly none. Otherwise take $k$ as large as needed with $t_k>t_{k+1}$. Put
$$
  \nu=(\sigma_{k+1},\ldots),\quad m=|\nu|,\quad \mu_0=M-\sum_{i\le k}t_i,
  \qquad \gamma=(\theta_1,\ldots,\theta_d,\sigma_1,\ldots,\sigma_k).
$$
Then $m/N\to\mu_0$. Use $d$ letters $X_i$, $k$ further letters $V_j$ and the remaining alphabet $Y$. Denote $(X,V)$ by $P$, of length $h=d+k$. Set $\Delta(P)=\prod_{i<j}(P_i-P_j)$, $\gamma_i^+=\gamma_i+h-i$, and
$$
    C(P,Y)=\prod_{y'\in Y}(1-y')\prod_{p\in P,\ y'\in Y}(1-y'/p).
$$
The Weyl formula gives
$$
   B_v((\theta,\sigma))=
     [z^v P^{\gamma^+}]\,\Delta(P) W(P)
                    [s_\nu(Y)]\, C(P,Y) Q(z;P,Y).                             \tag{8}
$$

Use real radii $x_i=\exp(-w_i/R_i)$ with $w_i\asymp1$ for $X$, and $s_j$ for $V$. Write $p=(x,s)$. The $s_j$ will be bounded away from zero for fixed $k$, uniformly bounded away from one, with bounded sum independently of the cutoff. The main prices are $\alpha_i=-\log x_i$. Hereafter the count variable is $z=e^{-\xi}$ with
$$
  \xi_0=\min\left\{\frac{\sqrt{B\log N}}R,\frac{\log N}{\sqrt N}\right\},\qquad
                      \xi_0\le \xi\le C_0 .                                  \tag{9}
$$
In particular $R\xi_0=o(B)$ and $\xi_0\to0$. The constant $C_0$ will be sufficiently large and fixed.

We give first the estimates that connect (8) to the comparison. Sections 4 through 8 prove them. Use a real exponent $F$ depending on $z,p$ and, for large $m$, two more radii $y,u$. It does not include the prices for the retained powers of $P$ or the count. Put $K_\nu=f^\nu N^m/m!$, with $f^\nu$ the Specht dimension.

* Solve the spatial equations for $F-\sum_i\gamma_i^+\log p_i$, including $y,u$ when present. There are continuous solutions on (9) and $0\le v\le n$ with the stated bounds. The prices $\alpha_i$ are increasing. Define $g(v,\xi)=\partial_{\log z}F$ there. We have $g\gtrsim N$ and can ensure $g(n,C_0)<n$. Rounding $v$ by at most one and solving again changes $g$ by $O(1)$.
* When $v$ is integral and $|v-g(v,\xi)|=O(1)$, the extraction in (8) satisfies
$$
          B_v((\theta,\sigma))\ge N^{-C} K_\nu
                                  p^{-\gamma^+} z^{-v} e^F .                  \tag{10}
$$
* For any of the spatial solutions and $n\le j\le\mu_1$, put
$$
      C_j(x)=\min\left\{\sum_{i=1}^d l_i\alpha_i+
                         \left(j-\sum_i l_i\right)\alpha_d:
             0\le l_i\le\mu_i-\mu_{i+1},\quad\sum_i l_i\le j\right\}.
$$
Then
$$
 \begin{aligned}
 Z_j&\le N^C K_\nu\, x^{-\mu}s^{-(\sigma_1,\ldots,\sigma_k)}
                              e^{-C_j(x)} z^{-a} e^F ,\\
 Z_j&\le N^C K_\nu\, x^{-\mu}s^{-(\sigma_1,\ldots,\sigma_k)}
               e^{-C_j(x)} z^{-v} e^{F+o(B)}
                  &&(\xi=\xi_0,\ |v-g(v,\xi_0)|=O(1)).
 \end{aligned}                                                               \tag{11}
$$
The second estimate evaluates the first product in (7) at count radius one. The errors can depend on the subsequence and the fixed cutoff.

**How these estimates give (4).** If $g(n,\xi_0)>n$, increase $\xi$ until $g(n,\xi)=n$ and take $v=n$. Otherwise solve $g(v,\xi_0)=v$ by continuity, round within $[0,n]$, and use the spatial solution for the rounded slopes. In both cases $v\gtrsim N$. The greedy removal has least cost for its size and all further boxes cost at least $\alpha_1$. Thus
$$
                C_j(x)-\sum_i r_i(v)\alpha_i
                     \ge(j-n+v)\alpha_1\gtrsim N/R=B .                       \tag{12}
$$
In the first case $z^{-a}\le z^{-v}$. In the other case use the second line of (11). Divide by (10). The shifts in $\gamma^+$ have bounded cost, and there are only polynomially many $j$ since $\mu_1=NR<N^2$. All polynomial losses are absorbed by $B/\log N\to\infty$. This proves (4) by (6). It is enough to prove such estimates on further subsequences of every sequence in (3). A failure of eventual positivity or of any positive constant in (4) would survive passage to a suitable subsequence.

## 4. The limiting spatial parameters

Write $c_i=\lim\theta_i/\mu_i$, each in a fixed compact positive interval. Allow $e^{-C_0}\le z\le1$ at the limit. Introduce radii $s_j\in(0,1)$ for all positive $t_j$, and $d_0>0$ for the mass $D_0$ if positive, with $d_0=0$ otherwise. Set
$$
 \begin{aligned}
 C_l&=\exp(\mathbf1_{l=1}d_0)\prod_j(1-s_j^l)^{-1},&
 A_l&=\frac{C_l z^l}{l^d\prod_i w_i},&
 J&=\sum_{l\ge1} A_l/l,\qquad A=A_1 .
 \end{aligned}
$$
The equations are
$$
           c_i w_i=J,\qquad
           t_j=\sum_{l\ge1} A_l \frac{s_j^l}{1-s_j^l},\qquad D_0=A d_0 .     \tag{13}
$$
The limiting normalized count is $G=\sum_l A_l$. We require $d\ge2$ even at $z=1$ for this sum.

To prove existence, first truncate the list of positive $t_j$. Minimize
$$
                  J+\sum_i c_i w_i-\sum_j t_j\log s_j-D_0\log d_0
$$
with the last term omitted for $D_0=0$. The positive linear cost in the $w_i$ and the first term $z e^{d_0}/\prod_i w_i$ in the lower bound on $J$ control escape to infinity. Indeed minimizing their sum over positive $w_i$ gives at least a positive constant times $e^{d_0/(d+1)}$. Thus $d_0$ stays bounded, then all $w_i$ stay bounded and away from zero. The other boundary costs diverge for every variable present. The Hessian in $-w_i,\log s_j,\log d_0$ is positive definite. Expand the products and use
$$
                   l^{-d}/\prod w_i
                 =\int_{\mathbb R_+^d}\exp(-l w\cdot r)\,dr .
$$
The first term of the series already spans all directions after expansion, using the continuous coordinates and the individual powers of each other variable. The minimum is unique and gives (13).

Uniformly in the truncation, $A\le J\le A\sum l^{-d-1}$ and $A\le G\le A\sum l^{-d}$. Substituting $w_i=J/c_i$ gives a positive lower bound on $A$ at $z\ge e^{-C_0}$. This bounds $d_0$ and $\sum s_j/(1-s_j)$ by (13). Hence $C_1$ is bounded, giving an upper bound on $A$ as well. In particular $s_j\asymp t_j$ and all radii stay uniformly below one. The diagonal limit exists along subsequences and satisfies (13) by summability. Two solutions have bounded differences of all corresponding log radii, so strict convexity on the joining segment gives uniqueness in the infinite list as well. The derivatives on this segment converge by the same summability. These estimates give continuous dependence on $c,z$ by compactness. At fixed data $G\to0$ as $z\downarrow0$, uniformly for allowed $c$. Otherwise $A$ stays bounded below on a subsequence, giving the same upper bound on $C_1$ and positive lower bounds on the $w_i$, contrary to $A=z C_1/\prod w_i$. Choose $C_0$ with $G<\liminf n/N$ there, with positive slack.

At the selected cutoff use
$$
               y_0=d_0+\sum_{j>k}s_j,\qquad u_0=A y_0 .
$$
Both are comparable to $\mu_0$ when positive, uniformly in the cutoff. The order of the $s_j$ is exactly the order of the $t_j$. All constants needed to choose $k$ below will be uniform for the compact set of allowed $c,z$.
## 5. Keeping the lower diagram in the exponent

Use $p_l(Y)$ for power sums, with the alphabet indicated when needed to distinguish them from the real radii. Let
$$
  H_\ast=\log Q(z;P,0),\qquad
  H_{\mathrm{all}}=H_\ast+
      \sum_{l\ge1}\frac{z^l}{l}
         \left\{\prod_{p'\in P}(1-(p')^l)^{-1}
           \left[\exp\left(\sum_{j\ge1}p_{lj}(Y)/j\right)-1\right]
                     -p_l(Y)\right\}.                                       \tag{14}
$$
Then $H_{\mathrm{all}}=\log Q(z;P,Y)$, by removing the singleton modes. Put $p_1(Y)=y$ in the series and expand
$$
           H_{\mathrm{all}}=H^0(y)+\sum_\rho h_\rho(y)p_\rho(Y),
         \qquad H^0=H_\ast+z\left[\prod_{p'\in P}(1-p')^{-1}(e^y-1)-y\right].
$$
Here and below $\rho$ in a power-sum expansion is nonempty with all parts at least two. Only $H_\ast$ can have a singularity near count one. The remaining coefficients are analytic in fixed neighborhoods in $\log z$, the scaled variables $R_i\log X_i$, and the other log radii at the real center. For $|y|$ bounded we have
$$
                 \sum_{|\rho|=j}|h_\rho(y)|\le N C^j\qquad(j\ge2).            \tag{15}
$$
Indeed $l\le j$ for a contribution of degree $j$, the geometric factors from the $X_i$ cost $O(\prod R_i)=O(N)$, and those from the $V_i$ are bounded by the uniform sum and maximum conditions. The absolute coefficient sum of each homogeneous complete function in power sums is one. These estimates work at all phases, and also when moving one or two of the $V_i$ on fixed small absolute discs, independently of $k$.

**The integral for $m>(\log N)^2$.** Use $u>0$ and set
$$
 \begin{aligned}
     \mathcal P_\nu(G')&=\frac{m!}{f^\nu}[s_\nu(Y)]e^{p_1(Y)}G',\\
       B_\ast&=\sum_\rho h_\rho(y)(y/(Nu))^{|\rho|}p_\rho(Y),
          &F_\nu&=\mathcal P_\nu(e^{B_\ast}),\\
       F&=H^0+\log F_\nu-m\log y +m\log u-Nu .
 \end{aligned}                                                               \tag{16}
$$
On the right $p_1(Y)$ in $\mathcal P_\nu$ is again a power sum in $Y$. For the crossing factor in (8) let $b_l=-1-\sum_{p'\in P}(p')^{-l}$. Define
$$
     E=\exp(b_1 y)
        \frac{\mathcal P_\nu\left(e^{B_\ast}
           \exp\left(\sum_{l\ge2} b_l (y/(Nu))^l p_l(Y)/l\right)\right)}
             {F_\nu}.
$$
By [the gamma identity in Cycles](../cycle-sums/Cycles.md#6-an-exact-coefficient-integral), the inner coefficient of (8) is
$$
       K_\nu N\int_{0}^{\infty}\int_{-\pi}^{\pi}
                       e^F E\,\frac{d\arg y}{2\pi}\,du .                     \tag{17}
$$
The product means the undivided expression wherever a denominator has not been justified. Indeed each nonsingleton monomial of degree $j$ contributes $(m)_{\downarrow j}$ times a normalized character under $\mathcal P_\nu$. The inverse moment at $Nu$ of gamma shape $m+1$ cancels this factor. Formula (17) also holds for crossing factor one or $\prod_{y'\in Y}(1-v' y')^{-1}(1-v'' y')^{-1}$, with $b_l=0$ or $b_l=(v')^l+(v'')^l$ respectively. We only need $|v'|,|v''|\le2$.

Take $|y|\asymp m/N$ and first restrict to $c_1m\le Nu\le c_2m$, with small $c_1>0$ and large $c_2$. By (15) the coefficients of $B_\ast$ have the form $N^{1-j}b_\rho$ with $\sum_{|\rho|=j}|b_\rho|\le C^j$. The estimates of [Cycles, Lemma 3](../cycle-sums/Cycles.md#3-a-sum-of-permutations-with-no-marked-fixed-points) apply with real scale $N$ since only its size is used there. We can ensure
$$
                 F_\nu\neq 0,\qquad \lvert\log F_\nu\rvert\le\epsilon_1 m .                \tag{18}
$$
for any prescribed $\epsilon_1>0$. Indeed $m=O(N)$, $\ell(\nu)=o(N)$ and $\nu_1/N$ can be made as small as required by the cutoff. The log uses continuation from zero coefficients and is real at positive radii. For any subshape the ratio for one deletion is bounded by two. If $\mu_0=0$ the bound on the log is $o(m)$.

**Amplitudes and ends.** At fixed $k$, $E$ is uniformly bounded on the retained interval at all phases and on smaller complex neighborhoods near the real point. For the crossing in (8), [the vertical strip bound in Cycles](../cycle-sums/Cycles.md#7-the-crossing-factors-and-the-ends-of-the-integral) applies with the extra upper letter one. Indeed rewrite the exponential starting in degree two by restoring its degree-one term and compensating with $\exp(-b_1 (y/(Nu)) p_1(Y))$. The elementary factors remove vertical strips and compensation removes single boxes. For $\xi\subseteq\nu$ write $d_\xi=f^\xi/|\xi|!$. With $r'=C_k/N$ the sum for a vertical strip from $\xi$ to $\beta$ of the quantities $(r')^{|\xi|-|\beta|}d_\beta/d_\xi$ is bounded by $\prod_i(1-r'\xi_i')^{-1}$, where $\xi'$ is the transpose. Each single box costs $|\xi|$ after summation. This bounds the series even after any fixed exponential weight in the total crossing degree, using $\ell(\nu)=o(N)$. The factors two from deletion are absorbed into $C_k$.

For the inverse factors in the upper bounds one uses [the horizontal version](../short-suffix/Dual.md#2-a-single-inverse-factor), bounded by $\prod_i(1-r'\xi_i)^{-1}$. Here $r'=C/N$ is independent of $k$, because the parameters $v',v''$ are bounded. Any prescribed fixed exponential weight is allowed by decreasing the width cutoff first. We need only a finite choice of these weights for the upper bounds.

For clarity the omitted ends in (17), divided by $K_\nu$, cost at most
$$
        C_k\exp\{ H^0_{\mathrm{real}}-m\log|y|+m\log(m/N)-m-cm\}                    \tag{19}
$$
for any prescribed fixed $c$, after choosing the endpoints and width. Here the positive radii are used in $H^0_{\mathrm{real}}$. We detail the uniformity when $m/N$ is small. Evaluate first at $Nu=m$ and separate total nonsingleton degree $j$ before integrating. The degree $h'$ contribution of $e^{B_\ast}$ in absolute value on any subshape is at most
$$
                [s^{h'}]\exp\left(N\sum_{l\ge2}(C(m/N)s)^l\right)
$$
by the injection count in the disjoint-block expansion. Through degree $m$ this costs $e^{C'm}$. In degrees $h'\ge m/4$ one gains any fixed exponential saving in $m$ for small $m/N$ by testing $s=c'/\sqrt{m/N}$. Otherwise $m\gtrsim N$. For these same degrees one uses the fixed-point-free class estimate (5) of [Cycles](../cycle-sums/Cycles.md#3-a-sum-of-permutations-with-no-marked-fixed-points) on the $h'$ selected labels, making the width cutoff small. All the cycles in these blocks move their labels. The crossing expansion first removes strips and single boxes as above, now without deletion ratios. It gives the same saving if the crossing degree is at least $m/4$ by taking a sufficiently large exponential weight.

On a set $I$ of $Nu$ values the gamma multiplier at degree $j$ is at most $e^m\Gamma_{m-j}(I)$, where $\Gamma_l$ has density $e^{-t}t^l/l!$. This follows from $m^j(m-j)!/m!\le e^m$. Use the preceding saving at $j\ge m/2$. For smaller $j$ the two tails of $\Gamma_{m-j}$ have any prescribed exponential saving by choosing $c_1,c_2$, from its moment generating function. Stirling's formula gives (19), absorbing polynomial factors in $m$ into the saving. Thus the exponential cost, the endpoints and then the width condition can be fixed in that order. The bounds on the smallest retained letter affect only $C_k$.

**When $m\le(\log N)^2$.** Use no additional variables. Put
$$
         L_1=z\left(\prod_{p'\in P}(1-p')^{-1}-1\right),\qquad
                          F=H_\ast+m\log(L_1/N).
$$
Then the inner coefficient in (8) equals $K_\nu e^F(1+o(1))$ locally uniformly on a fixed small complex chart, with a symmetric analytic quotient. This applies also to the upper crossings. Indeed $|L_1|\asymp N$ there. Scale $Y$ by $1/L_1$ and take out $e^{p_1(Y)}$. The remaining terms in the logarithm have absolute coefficient sum $O_k(1/N)$ in degree one, and $C_k^j N^{1-j}$ as an upper bound in degrees $j\ge2$ by (14), now including ones. Each power-sum monomial of degree $j$ costs at most $m^j$ under $\mathcal P_\nu$. This proves a relative error $O_k((m+m^2)/N)$ by exponentiation. For arbitrary phases scale by $1/N$ instead, bounding the linear term as well. The absolute bound becomes $K_\nu\exp(\Re H_\ast+O_k(m))$. This treats $m=0$ too.
## 6. The saddle for the spatial variables

We record estimates for the product $H_\ast$. On the real torus of radii $p$ write
$$
    d_\beta=-\log p^\beta,\qquad q_\beta=z p^\beta,\qquad
        \mathcal D^2=\sum_{|\beta|\ge2}\frac{q_\beta}{(1-q_\beta)^2}.
$$
Here the multi-index $\beta$ runs through modes on $P$ alone. The same statements hold for nearby real radii within the bounds in Section 3. Uniformly at $0\le\xi\le C_0$,
$$
    cN\le\mathcal D^2\le C\left(N\log N+\frac R{\xi+1/R}\right).
                                                                                \tag{20}
$$
After dividing by $N$, $H_\ast$ and its fixed-order spatial derivatives converge along convergent parameters to the corresponding derivatives of
$$
             \sum_{l\ge1}\frac{z^l}{l^{d+1}\prod_i w_i}
                                     \prod_{j\le k}(1-s_j^l)^{-1}.             \tag{21}
$$
The same holds with one additional $\log z$ derivative. For real positive $z$ these convergences are locally uniform also on small complex spatial neighborhoods in the scaled variables. For derivatives involving the $V_j$ we can fix $k$.

To check the estimates, the number of modes with $0<d_\beta\le r$ for small $r$ is $O(Rr+Nr^2)$ and there are none for $r<c/R$. For such $r$ all $V$ exponents vanish. Count the first axis separately. For a mode with a positive exponent on a different axis $i$, that coordinate has $O(R_i r)$ choices and the first coordinate has $O(Rr)$ choices since $R\ge R_i$. Sum the others using $O(R_l)$ choices. At bounded positive costs away from zero, exponential summation gives $O(N)$ with any fixed polynomial weight in $d_\beta$. At small costs sum the inverse squares on the first axis and use dyadic intervals on the rest to obtain (20). A box with each of the first $d$ exponents between $R_i$ and $2R_i$ gives the lower bound. For (21) use Riemann sums on the first $d$ coordinates and geometric summation on $V$. A spatial differentiation in the scaled coordinates inserts a factor $O(d_\beta)$ in the mode, paying for the additional pole. Thus costs up to $r$ contribute at most $O(R\log R+Nr)$ for a single count derivative, after spatial differentiation as well, and the normalized bound has limsup $O(r)$. The log without differentiation is integrable by the same argument. Complex neighborhoods keep all real costs comparable.

We solve in the variables $R_i\log x_i,\log s_j$ and, for (16), $\log y,\log u$. When $\mu_0>0$, take as starting point the limiting radii of Section 4 with $y=y_0,u=u_0$. We explain the marked calculation. By (14) and (21), $H^0/N$ and the coefficients $h_\rho/N$ have respective limits given by setting $p_1=y$ and taking the constant term or the coefficient of $p_\rho$ in
$$
    \mathcal H(p_1,p_2,\ldots)=
       \sum_{l\ge1}\frac{z^l}{l^{d+1}\prod_i w_i}
         \prod_{j\le k}(1-s_j^l)^{-1}
                         \exp\left(\sum_{i\ge1}p_{il}/i\right).               \tag{22}
$$
The symbol $p_l$ in this formula is an independent power sum. Terms with $l\ge2$ that involve these power sums contribute to any fixed degree only for finitely many $l$. For the marked series of [Cycles, equations (11) and (12)](../cycle-sums/Cycles.md#5-limits-of-marked-cycles), the limiting function $B_\infty$ is (22) minus its constant term in degrees at least two, after substituting $p_l=(y/u)^l P_l$ for $l\ge2$. Here $P_l$ are the limiting marked powers. The root and derivative rules there read
$$
 \begin{aligned}
  t_j&=r_j+\sum_{l\ge2}l r_j^l\,\partial_l B_\infty,\qquad
          P_l=\sum_{j>k} r_j^l,\qquad j>k\text{ in the first equation},\\
       N^{-1}\partial\log F_\nu &\longrightarrow
                                   \partial B_\infty\big\vert_{P_l\ \mathrm{fixed}} .
 \end{aligned}                                                               \tag{23}
$$
In the first line $\partial_l$ acts on $P_l$. The analytic solution with $r_j/t_j$ near one for positive entries is unique for a sufficiently small width. Conditions for (23) follow from (15), $m/N\to\mu_0>0$ and $\ell(\nu)=o(N)$. Convergence of the derivative in (23) is locally uniform, also for the regular part near $z=1$.

Substitute $r_j=A s_j$ for the omitted positive entries. Then $p_l=\sum_{j>k}s_j^l$ for $l\ge2$, and together with $p_1=y_0$ these restore exactly the missing factors of $C_l$. At this point
$$
     \partial_{p_i}\mathcal H=\frac1i\sum_{l\mid i} A_l,\qquad
     A s_j+\sum_{i\ge2} i(A s_j)^i\partial_i B_\infty
                   =\sum_{i\ge1}s_j^i\sum_{l\mid i}A_l=t_j .
$$
Also $As_j/t_j=1+O(s_j)$ uniformly on the omitted list. This verifies (23). The normalized derivatives of $H^0+\log F_\nu$ in the main, retained and count variables are therefore those of (22) with the omitted powers held fixed. These give $c_i,t_j,G$ in the limit by (13). The $\log y$ derivative divided by $N$ tends to
$$
                  u_0+\sum_{j>k}(t_j-As_j)=\mu_0 .
$$
For $\log u$ it tends to the negative of the sum after $u_0$. The last three terms of (16) now give the spatial stationary equations to $o(N)$, including the bounded shifts in $\gamma^+$.

If $\mu_0=0$ and $m>(\log N)^2$, use instead $y=(m/N)/A$, $u=m/N$ as starting values. Divide the last two equations by $m$. The derivative from $\log F_\nu$ is $o(m)$ by (18) and Cauchy's estimate. In the two coordinates $\log(yN/m),\log(uN/m)$ the limiting gradients after normalization are $A(yN/m)-1$ and $1-uN/m$. The other equations still have error $o(N)$. For $m\le(\log N)^2$ the term $m\log(L_1/N)$ is $o(N)$ with its derivatives and only the retained equations occur.

**Curvature.** In scaled directions $h_z,h_i,h'_j,h_y,h_u$ for the count, main, retained secondary, singleton and integration variables, the second differential of $\log F_\nu$ has modulus bounded by
$$
           C\epsilon_1 m\left(h_z^2+\sum_i h_i^2+\sum_{j\le k}s_j(h'_j)^2
                                                    +h_y^2+h_u^2\right).      \tag{24}
$$
This holds on the full phase tori for $u$ in the retained interval, by (18) and Cauchy estimates. For one secondary index use a fixed absolute disc from (15), giving a factor $s_j$ for a log derivative. For two distinct indices use two such discs and sum with $\sum s_j=O(1)$. Higher derivatives on fixed charts for fixed $k$ are $O_k(m)$. These assertions also hold in the count direction since the marked series is regular there.

The log Hessian of $H^0$ at positive radii bounds below a fixed positive multiple of
$$
                    Nh_z^2+N\sum_i h_i^2+N\sum_{j\le k}s_j(h'_j)^2+m h_y^2 .  \tag{25}
$$
Use the box after (21) with neither extra letter, then with one secondary or singleton letter. The mean square of an affine function on the scaled box controls its coefficients since $R_d\to\infty$, and the translated functions control the additional coordinates by bounded total weight. The singleton contribution is available because $y\asymp m/N$. The $\log u$ diagonal from $-Nu$ is negative and comparable in magnitude to $m$ throughout the retained interval. Thus (24) with sufficiently small $\epsilon_1$ preserves a positive angular block and a negative real diagonal, giving nonsingularity by the Schur complement. For the small-$m$ formula use just the box without $y$ and its secondary translates, with an $o(N)$ perturbation at fixed $k$.

These bounds justify the finite equations. First take the count range and endpoint losses, then $\epsilon_1$ small and the cutoff large enough to give all the estimates. The constants in (24) and (25) needed in that order are independent of $k$. For the fixed cutoff keep $s_j>0$ on each retained coordinate. Divide the first $h$ spatial equations by $N$, and the last two when present by $m$. The Jacobian has bounded inverse near each limiting center. When $m=o(N)$ this follows also from the limiting block triangular matrix with last diagonal entries $1,-1$. The normalized equations have bounded second derivatives in the spatial variables there. Hence a unique nearby real solution exists by the inverse function theorem, or by iteration with the inverse Jacobian at the starting point.

Uniformity and continuity follow by using (13) with the current $\theta_i/\mu_i$ and $z$ as starting data. All convergent subsequences have the stated errors and nonsingular estimates. Local solutions agree in a fixed small uniqueness neighborhood by compactness. In particular $g/N$ has the positive limits $G$ above. Moving the slopes by a bounded amount changes the normalized spatial equations by $O(1/N)$, and the spatial derivatives of $g$ are $O(N)$ by (21) and (24). This proves the rounding assertion. Finally if two main scales have divergent ratio, the radii are ordered by their scales. For comparable scales, a violation of the order can only occur when the original sizes divided by each other tend to one or when the strip equalizes the leading slopes in the limit. In both instances the limiting scaled log prices coincide in a common scale by $c_i w_i=J$. The positive spatial Hessian on the segment to the transposed point then orders the radii strictly according to the shifted slopes. This proves the first assertion of Section 3.
## 7. Lower bound for a count coefficient

Use the spatial solution of Section 6, with $\xi$ in (9) and $v=g+O(1)$ integral. In (8) make the angular change of variables with scales
$$
   \mathcal D^{-1}\quad\text{for }\log z,\qquad
   N^{-1/2}\quad\text{for scaled spatial logs},\qquad
   m^{-1/2}\quad\text{for }\log y,\log u .                                   \tag{26}
$$
The last pair occurs only in (16), with $\log u$ integrated on the real line. For each group of comparable $R_i$ use one common scale $R_i^\circ$ equal to a representative of the group in defining the scaled log $R_i^\circ\log X_i$. This bounded change is made after passing to subsequences with limits of all scale ratios. The secondary logs remain unscaled before the factor $N^{-1/2}$. Integration in $\log u$ gives an additional amplitude $u$. All Jacobian factors and their reciprocals are polynomially bounded in $N$.

**Local quadratic form.** Scale the real log Hessian of $F$ by (26) in both indices and call it $H_2$. Its angular block has spectrum bounded above and away from zero, with constants allowed to depend on $k$. To see this for the pure part, the spatial diagonal block is $O(N)$ in the coordinates before (26), and the count diagonal is exactly $\mathcal D^2$. The box in (25) controls the spatial directions even in the presence of the count. Subtracting these spatial directions in the weighted square norm of all modes then controls $\mathcal D^2 h_z^2$. Include the positive singleton modes from (25) when present. The regular terms in (24) are a small perturbation, or in the small-$m$ case use the $o(N)$ bound. The last diagonal in the real integration direction, if present, is negative and bounded away from zero. All mixed entries are bounded. Thus for $J_2$ diagonal with $\mathrm i$ on angular directions and $1$ in the real direction, $-J_2 H_2 J_2$ has positive definite real part. Its determinant is positive real at the saddle by the Schur complement.

We have
$$
                         \mathcal D^2\xi^2/\log N\longrightarrow\infty .        \tag{27}
$$
If $\xi\ge(\log N)/\sqrt N$, use (20). Otherwise $R\xi\ge\sqrt{B\log N}\gg\log N$, with the ratio tending to infinity. Use first-axis exponents between $R\xi$ and $2R\xi$ to get $\mathcal D^2\gtrsim R/\xi$. For a displacement of scaled length $T_0\le C_2\sqrt{\log N}$, Taylor expansion of the exponent in (8) after the linear terms gives a remainder bounded by
$$
        C_k T_0^3\left(N^{-1/2}+(\mathcal D\xi)^{-1}
                                      +m^{-1/2}\right) .                     \tag{28}
$$
Omit the last term when appropriate. For the pure product, apply the third derivative bound $C q_\beta/(1-q_\beta)^3$ per mode to the cube of its phase. The spatial contribution follows as in (21) and the count contribution uses one extra factor $O(1/\xi)$ over the variance. Split cubes by the triangle inequality. On complex neighborhoods of the spatial center, real mode costs stay comparable, so the absolute derivative bounds persist. The remaining terms follow from the analytic derivative bounds in Sections 5 and 6. Thus the error is $o(1)$ on bounded sets and $o(1)T_0^2$ throughout this ball. The bounded count mismatch contributes a linear phase $O(T_0/\mathcal D)$.

**Localization.** We justify truncation to the ball for any required polynomial accuracy by choosing the fixed $C_2$ sufficiently large. Let $\phi$ be the principal count angle and $\psi_i,\tau_j,\beta_0$ the principal angles of $X_i,V_j,y$. At fixed $u$ in the retained interval, the decrease in the real part of $H^0$ is at least
$$
  cN\left(\phi^2+\sum_i\min(1,R_i^2\psi_i^2)
                    +\sum_j s_j\tau_j^2\right)+c m\beta_0^2 .                 \tag{29}
$$
Use the modes of the box in (25). The average squared chord of $\phi+\sum \beta_i\psi_i$ over this box controls the first two terms. For $R_i|\psi_i|$ large this follows from the geometric sum in that coordinate. On compact scaled intervals use the continuous box limit, vanishing only at zero phases, and the positive quadratic moment matrix near zero. The translates with one additional letter give the other terms by the triangle inequality. The log correction changes in real part by at most a small multiple of (29). Use (24) along the phase segment when all $R_i|\psi_i|\le1$, since the real linear term vanishes at zero. Otherwise use (18). In the small-$m$ case use the pure part of (29), the local estimate for $\log L_1$ in Section 5, and the absolute estimate there outside a fixed small chart. At fixed $k$ that exterior loses order $N$. In the integration variable the real exponent at zero phase drops by at least $cm|\log(u/u_\ast)|^2$ from the stationary value at $u_\ast$, by (24) and the negative diagonal on the whole interval. Formula (19) covers its complement with any necessary fixed exponential loss in $m$. Indeed $Nu_\ast/m$ is bounded above and away from zero and (18) costs at most $\epsilon_1m$.

To retain the count scale when $\mathcal D/\sqrt N$ is large, reserve a fixed fraction of the pure product. For pairs of modes $\beta,2\beta$ with $|\beta|\ge2$ and $d_\beta$ below a sufficiently large constant, at least one of their phases has circular distance at least $|\phi|/3$ by subtraction. Their variances are comparable and the pairs have bounded overlap. Such $\beta$ carry a fixed proportion of $\mathcal D^2$ by exponential tails and (20). The geometric modulus for a mode with variance $V$ at angle $t'$ is $(1+2 V(1-\cos t'))^{-1/2}$. Since $V\le C/\xi^2$, concavity of the logarithm gives the extra bound
$$
                  (1+c\phi^2/\xi^2)^{-c'\mathcal D^2\xi^2}.                  \tag{30}
$$
This is Gaussian in $\mathcal D\phi$ for $|\phi|\le\xi$ up to constants and saves every polynomial beyond by (27). Together with (29) and the estimate on the ends this proves the claimed truncation. All amplitudes on the retained interval are bounded for fixed $k$, and powers lost in volumes and in the value of $u_\ast$ are harmless since $m>(\log N)^2$ there.

**Alternation.** The amplitude $E$ at the real center has positive limit. When $\mu_0>0$ it tends by (23) and the crossing estimate of Section 5 to
$$
        \prod_{p'\in(1,1^d,s_1,\ldots,s_k)}
                         \left(e^{-d_0/p'}\prod_{j>k}(1-s_j/p')\right).       \tag{31}
$$
Here the list begins with $d+1$ unit letters. Indeed each crossing power sum marks one closed cycle, whose limit after scaling is given by (23). The outside singleton supplies $y_0$. The vertical-strip majorant permits summation, and strict separation gives positivity. When $\mu_0=0$ the crossing factor tends to one, by the same strip majorant with $m/N=o(1)$, or by the small-$m$ estimate. The actual analytic amplitudes are bounded on a fixed smaller neighborhood of the spatial center. Include $u/u_\ast$ when present, taking $u_\ast$ a constant for this normalization.

For detail at ties, normalize $W(P)\Delta(P)$ by multiplying by
$$
                  \prod_{i=1}^d R_i\ \prod_{1\le i<j\le d} R_j .
$$
This is bounded with fixed derivatives on spatial neighborhoods. Each scaled difference of comparable main letters tends to a nonzero constant times the difference of their common-scale log coordinates, in the sense that the analytic quotient has nonzero limit. For separated scales with $R_i/R_j\to\infty$ the scaled difference has positive limit. The other possibly vanishing factors are the secondary differences at equal limiting radii. The scaled single-letter factors have positive limits. For a tied pair in either group subtract the two spatial equations and integrate the Hessian on the segment to the transposed point. In common log coordinates with scale $R_i^\circ$ for a main pair and scale one for a secondary pair, the difference of these coordinates equals
$$
                  \frac{\gamma_i-\gamma_j+j-i}{N R_i^\circ H_{ij}} ,
$$
where for secondary pairs $R_i^\circ=1$. Here $H_{ij}$ is the average second derivative of $F/N$ in direction $(e_i-e_j)/\sqrt2$ along the segment. It is bounded above and below by positive constants. Thus the normalized alternant has the desired sign and loses at most a fixed power of $N$.

On the scaled ball in (28) vary the spatial center holomorphically in a small fixed neighborhood of the limiting center in common-scale coordinates. In the exponent subtract the constant and linear Taylor terms at the variable center, keeping only the same fixed count mismatch as at the real saddle. The integral at the actual saddle is unchanged after removing its central exponential. Its approximation on this chart is the central normalized amplitude, including the normalized alternant, times
$$
                  (2\pi)^{l_0/2}/\sqrt{\det(-J_2 H_2 J_2)}
$$
plus a uniform additive $o(1)$, where $l_0$ is the number of integration variables. Indeed (28) gives Gaussian domination and convergence of the difference on bounded sets. On shrinking the complex spatial neighborhood the real part of the scaled quadratic form remains positive definite by the uniform derivative bounds for the scaled Hessian in spatial directions. The square root uses its positive value at the actual center.

The error alternates under permutations within the limiting tied groups because the ball is invariant, the linear slopes were subtracted and the remaining amplitude apart from the alternant is symmetric. Divide by the product of all tied coordinate differences. This preserves the uniform $o(1)$ on a smaller ball. The quotients have removable singularities on the hyperplanes, and a small complex circle in a direction separating all ties bounds every divisor away from zero for centers sufficiently close to the limit. Apply the maximum principle. The divided main term is bounded away from zero at the actual center by (31) and the normalized differences above. This gives relative error $o(1)$. Truncation losses were adjustable to any fixed polynomial accuracy. Restoring the positive factors in (8) and (17) proves (10).
## 8. Paying for the degree cap

To prove (11), apply Pieri to (7). Fix removals $l_i$ in the $d$ main rows and write $l'=j-\sum_i l_i$. The rest of the strip is horizontal in $\sigma$. For either character $Q(1;U)$ or $h_a[H]$, the sum of multiplicities for these removals is at most
$$
       x^{-\mu+l}[s_\sigma(V,Y)]\, h_{l'}(V,Y)
                              \,\operatorname{ch}(x,V,Y),                    \tag{32}
$$
where $\operatorname{ch}$ denotes the chosen character. Indeed, each remaining shape contains, on restriction, the term of main weight $\mu-l$ and its own remaining smaller shape, by filling the main rows with their indices. The smaller shape then contributes by Pieri. All other terms have nonnegative multiplicities at $x>0$.

Use $v'=\exp(\alpha_d)$, which tends to one. Sum the complete functions at this radius, extracting the factor $(v')^{-l'}$ as an upper bound by positivity. Restrict further to the weight $(\sigma_1,\ldots,\sigma_k)$ on the retained secondary letters and label $\nu$ on $Y$, again using the top filling. Evaluation at $s$ costs $s^{-(\sigma_1,\ldots,\sigma_k)}$, and the complete series contributes $\prod_{j\le k}(1-v's_j)^{-1}=O_k(1)$ and the inverse crossing on $Y$. Summing the possible main removals costs a polynomial. Their combined spatial charge is bounded by $e^{-C_j(x)}$ after taking out $x^{-\mu}$.

For the second character in (32), take an upper bound on the count coefficient at radius $z$, paying $z^{-a}$. The full product is
$$
      \frac{Q(z;p,Y)}{1-z}
              \prod_{p'\in p}(1-zp')^{-1}\prod_{y'\in Y}(1-zy')^{-1}.
$$
The scalar factors outside $Q$ cost a polynomial by (9). Use the upper crossing with $v''=z$. By Section 5 the remaining Schur coefficient is at most $N^C K_\nu e^F$. For the integral use the real stationary radii, the angular and integration bounds in (29) and the paragraph following it, and (19) on the ends. All these bounds were for the exponential alone with a bounded amplitude, so apply to the inverse crossings as well. In the small-$m$ formula use its direct estimate. This gives the first line of (11).

It remains to compare the first character in (32) at count one with the exponent evaluated at $z=e^{-\xi_0}$. Keep all spatial radii fixed, including $y$ when present. In the large-$m$ case let $\mathcal L(t')$ be the value of $F$ at count $e^{-t'}$, maximized over $\log u$ in the retained interval, for $0\le t'\le\xi_0$. The maximizer is interior throughout. Indeed the $\log u$ derivative is $m-Nu+O(\epsilon_1m)$ by (18) and its second derivative is negative of order $m$ by (24). Use endpoints enclosing $Nu=m$ with fixed slack. In the other case take simply $\mathcal L(t')=F$. Thus
$$
 \begin{aligned}
      \mathcal L(\xi_0)&=F,\qquad
          -\mathcal L'(\xi_0)=g=v+O(1),\\
      |\mathcal L''(t')|&\le C_k\left(N\log N+\frac{R}{t'+1/R}\right).
 \end{aligned}                                                               \tag{33}
$$
The pure term uses (20). The remaining second derivatives are $O_k(N)$ and the mixed derivative in $\log u$ and count is $O_k(m)$. The Schur complement for the maximized coordinate therefore adds only $O_k(m)$.

At count one the inner coefficient with just $v'$ in the inverse crossing is at most $N^C K_\nu\exp\mathcal L(0)$ by the same integral bounds. The count angle is not integrated here. The estimates for the other variables hold up to count one, since the pure product is finite there at the real radii and has no empty mode. Now
$$
 \begin{aligned}
  \mathcal L(0)-F-v\xi_0
     &=\int_0^{\xi_0}t'\mathcal L''(t')\,dt'+O(\xi_0)\\
     &\le C_k\big(N\xi_0^2\log N+R\xi_0+\xi_0\big)=o(B).
 \end{aligned}                                                               \tag{34}
$$
Indeed $R\xi_0/B\le\sqrt{(\log N)/B}\to0$. For $B\ge N^{1/4}$ we have $N\xi_0^2\log N/B\le(\log N)^3/B\to0$. Otherwise it is at most $B^2(\log N)^2/N\to0$. This gives the second line of (11). By Section 3 the proof of Theorem 3 is complete.

**Scope.** The height enters through the marked-cycle limits and the vertical strip bound. The comparison of the cost and gain also needs $N/R$ larger than the logarithmic losses. The argument leaves open possible counterexamples at linear height and at smaller products where the number of lower boxes can be much larger than $N$. It does not resolve the unrestricted ordinary conjecture.
## 9. A finite check by changing one column

There is a short way to sum the entire loss bound $Z$ that works for arbitrary $\omega$. For $\pi\in S_a$, let
$$
        \sum_{j\ge0} h^\pi_j t'^j=\prod_{l\in\pi}(1-(t')^l)^{-1},
                 \qquad c^\pi_j=h^\pi_j-h^\pi_{j-1}.
$$
Use zero at negative indices and take each cycle once in the product. The two lists are complete functions on the permutation and standard representations evaluated at $\pi$. Write $A(\pi)$ for the Jacobi–Trudi matrix $(c^\pi_{\omega_i-i+j})_{1\le i,j\le t}$. Let $A'(\pi)$ have the same columns except for column one. Then
$$
      \boxed{\quad A'_{i1}(\pi)=h^\pi_{\omega_i-i-a},\qquad
        I_a(\omega)=\frac{1}{a!}\sum_{\pi\in S_a}\det A(\pi),\qquad
        Z=\frac{1}{a!}\sum_{\pi\in S_a}\det A'(\pi).\quad}                     \tag{35}
$$
Indeed Cauchy's identity identifies the centered multiplicity with the dimension of the $S_a$ invariants of the Schur functor of shape $\omega$ on the standard representation. To obtain the second average, add a single letter $u'$ to this representation in the character calculation. By branching, the contribution to $Z$ is the sum of the coefficients of $(u')^j$ for $j\ge a+1$. Each entry of the new matrix at index $l$ is $\sum_{r\ge0}(u')^r c^\pi_{l-r}$. From right to left subtract $u'$ times the preceding column from each column after the first. They become independent of $u'$. In the first column the desired sum telescopes to $h^\pi_{\omega_i-i-a}$. Multilinearity proves (35).

**Example with no asymptotic threshold.** For $a=36$ take $\omega=(216,216,6^6)$ and $\lambda=(36b-468,\omega)$. For every integer $b>36$ the difference satisfies
$$
                          T-S\ \ge\ D-Z\ >\ 4\cdot10^{66} .                  \tag{36}
$$
Here $|\omega|+\omega_1=684\le36^2$, so the finite argument (5) applies. The [exact calculation](firstcolumn.py) sums the 17,977 and 21,637 cycle types of $S_{36}$ and $S_{37}$ with their class sizes. The [integer record](firstcolumn.txt) gives $I_{36}$, $I_{37}$ and $Z$. The [second calculation](rectangles.py) sums strips using rows of the determinant, giving [the same difference](rectangles.txt). Both calculations retain the equality of the large parts.

For the same construction with $a=k^2$ and $\omega=(k^3,k^3,k^k)$, the lower bound $D-Z$ is negative at $k=4,5$. These are inconclusive values for (5). A positive lower bound at $k=6$ gives no onset for the asymptotic theorem. The estimate in Section 1 uses all sufficiently large parameters and remains subject to independent review.
