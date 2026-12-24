# Two consecutive lengths after three unrestricted rows in ordinary Foulkes multiplicities

Research draft of 23 December 2026. Work in characteristic zero. This argument and the earlier project estimates it uses await independent mathematical review.

## 1. Statement

For $b>a$ and $\lambda=(A,B,q,\ldots)\vdash ab$ put
$$
  S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
  U=\min\{a,\max((Bq)^{1/3},a/(\log a)^{2/3})\}.
$$
Use natural logarithms and pad by zeros. For any integer $j\ge0$ define
$$
    m_j=\sum_{i=4}^a\big((j-\lambda_i)_++(\lambda_i-j-1)_+\big).
$$
This is the number of boxes needed to change lengths in rows four through $a$ to the nearer of $j$ and $j+1$, counting both additions and deletions.

**Theorem 1.** There are absolute constants $\epsilon>0$ and $a_0$ such that for all $b>a\ge a_0$,
$$
                    \boxed{\qquad\min_{j\ge0}m_j\le\epsilon U
                                \quad\Longrightarrow\quad S\le T.\qquad}       \tag{1}
$$
In particular either length may occur with arbitrary frequency and both may grow. The first three row lengths and the gap are unrestricted. The constants are unevaluated. The unrestricted conjecture remains open.

The [previous one-length estimate](../ternary-completion/Steps.md#1-results) allows distance $\epsilon a$ from one odd length or $\epsilon U$ from one even length. For two equally frequent neighboring lengths the smallest distance from any single length is already about $a/2$, even at $m_j=0$. For $j=0$ the [bound in terms of height](../ternary-completion/Completion.md#1-results) is stronger. The point here is the uniform result for $j\ge1$. A [separate tableau argument](../binary-tableaux/Tableaux.md#1-a-comparison-beyond-termwise-positivity) allowed two consecutive lengths starting at row **three** under $2B\le\ell(\lambda)(\ell(\lambda)-2q)$. In both examples of Section 8 that right hand side is negative.

Use the odd member $r$ as the base for a determinant twist. In the diagram of differences, every row using the even member contributes to one column. We extract this whole column in one variable. Its generating function is a multiset, whereas the unmarked part of the odd twist counts distinct choices. The column can lie on either side of the base. In one direction it grows when the outer degree increases. In the other direction its length stays fixed. We compare the two multiplicities at the same four radii, keeping the remaining diagrams in two Schur coefficients.

## 2. Parameters on a sequence of failures

Suppose (1) is false and take a sequence of failures with $a\to\infty$ and $m=m_j=o(U)$. By Pieri the height is at most $a$. Exclude $j=0$ by the height bound just cited. Let $r$ be the odd member and $r+\sigma$ the even member, with $\sigma=\pm1$. Thus $r\ge3$ if $\sigma=-1$. Pass to fixed sign. Set
$$
 k=\#\{4\le i\le a:\sigma(\lambda_i-r)>0\},\qquad
 d_v=\sum_{i=4}^a|\lambda_i-v|,\qquad N_0=a-k-m .
$$
Exactly
$$
        d_r=k+m,\qquad d_{r+\sigma}=a-3-k+m.
$$
By [the one-length estimate, Theorem 1](../ternary-completion/Steps.md#1-results),
$$
          k\gtrsim a,\qquad N_0=d_{r+\sigma}+3-2m\gtrsim U.                   \tag{2}
$$
Throughout, $f\lesssim h$ means $f\le C h$ for a constant along the sequence, and $\asymp$ indicates both bounds.

We give the reductions to ensure that they do not require closeness to a single length. The [relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs), [second row](../quadratic-second/Second.md#1-result-and-outline) and [full column](../three-blocks/Comparison.md) estimates give $g=b-a=o(a)$, $B=o(a^2)$ and $\lambda_a<6g$. Hence $r\le\lambda_a+1+m=o(a)$. Since $j\ge1$, there are at most $m$ missing rows. Thus $q\gtrsim a$ by [the height estimate](../tail-prefix/Prefix.md#2-two-previous-estimates-and-a-short-initial-sum). The area $p$ below row two is between $(a-3)(r-1)-m$ and $q+a(r+1)+m$. Consequently $A\sim a^2$, and [the first row estimate](../binary-minors/Minors.md#1-the-first-row) and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) give
$$
 \begin{gathered}
 p<a^{9/5}(\log a)^5,\qquad B\gtrsim a^2/(\log a)^2,\qquad
 r=O(a^{4/5}(\log a)^5)=o(U),\\
 M=B-r\sim B,\qquad Q=q-r\sim q,\qquad
 Q=o(M),\quad U\asymp\min\{a,(MQ)^{1/3}\}.
 \end{gathered}                                                               \tag{3}
$$
Since $r=o(a)$ and $N_0=a-d_r$, the [product interval through row $a$, Theorem 2](../ternary-completion/Steps.md#1-results) with $\delta=1/2$ excludes $Bq/N_0^3\le 2/9+\eta_{1/2}$ on this sequence. After passage to a subsequence,
$$
                         N_0^3/(MQ)\longrightarrow\rho_0<9/2.                 \tag{4}
$$
The limit can be zero. In that case $N_0\asymp a$ by (2)–(3).

### 2.1. Changes of degree

Fix the parts after the first and adjust the first to the required total at every step. The total tail is $o(a^2)$, so these are partitions. Take
$$
       J=\lceil g N_0/(ar)\rceil,\qquad Jr\le r+g N_0/a=o(N_0).
$$
Divide $g$ as evenly as possible into $J$ positive integers $e$. Starting at $(a,b)$ take steps
$$
          (n,c+e)\longrightarrow(n+1,c),\qquad
             e\le1+ar/N_0,\qquad n,c\sim a.                                   \tag{5}
$$
The pair records outer and inner degree. After reaching $(a+J,a)$, multiplication by a pure highest vector in the symmetric algebra gives the remaining increases of outer degree to $b$.

For any endpoint of outer degree $l$ use the alphabet of positive deviations from $r$ among rows four through $l$, and that of deficits read in reverse. These give partitions. Delete the first column in the partition on side $\sigma$ (positive side for $+1$, deficit side for $-1$). Denote the remaining positive and negative partitions by $\gamma,\eta$, the deleted length by $K$, their residual size by $D=|\gamma|+|\eta|$, and put $N=l-K-D$. At $l=a$ the data are $K=k,D=m,N=N_0$. Define
$$
                h=\mathbf 1_{\sigma=-1},\qquad R=r-h\ge1 .
$$
For a step write the target data without a subscript and use a subscript $S$ for the source. The positive partition is fixed and
$$
       K_S=K-h,\qquad \eta=(R,\eta_S),\qquad D_S=D-R,\qquad
                       N_S=N+r-1 .                                            \tag{6}
$$
Indeed a new zero row adds $r$ deficit boxes, one of which goes into the long column precisely for $h=1$. Uniformly along the path,
$$
             K\asymp a,\quad D=o(N_0),\quad N\sim N_0 .
$$
It suffices to compare the multiplicities $P_S,P_T$ along any sequence of chosen steps. Set
$$
       X=M/N,\quad Y=Q/N,\quad \rho=N/(XY).
$$
Then
$$
 \begin{gathered}
  \rho\to\rho_0\in[0,9/2),\qquad Y\to\infty,\qquad
  Y=o(X),\qquad X=o(N),\qquad a/N=O(Y),\\
           \rho_0=0\quad\Longrightarrow\quad K\asymp N\asymp a .            \tag{7}
 \end{gathered}
$$
Indeed $M/N^2\lesssim M/a^2+(M/Q^2)^{1/3}=o(1)$ by (2)–(3), and $Y=N/(\rho X)$. All degrees, $X,Y$ and $1/\rho$ are at most polynomial in $N$.

## 3. An exact column identity in both directions

At either endpoint take its own $l,K,D,N,\gamma,\eta$ and write $d$ for the inner degree minus $r$. Put $\mathcal T=\{1,x,u\}$, $\Delta=(1-x)(1-u)(1-u/x)$, $\mathcal H_j=\{x^v u^i:v,i\ge0,\ v+i\le j\}$ and $H_j=\sum_{t\in\mathcal H_j}t$. Empty alphabets are allowed. Define
$$
 V_d=\prod_{t\in\mathcal H_d}(1+zt),\qquad
 W_d=\prod_{t\in\mathcal H_{d-\sigma}}(1-yt)^{-1},\qquad
 C=\prod_{\tau\in\mathcal T}(1+y\tau^{-\sigma}/z)^{-1}.
$$
Let $P,L$ be alphabets for $\gamma,\eta$. Write $(E,F)=(P,L)$ for $\sigma=1$ and $(E,F)=(L,P)$ for $\sigma=-1$. Use
$$
 \begin{aligned}
 \mathcal A={}&\prod_{p\in P,\tau\in\mathcal T}(1-p/(z\tau))
      \prod_{v\in L,\tau\in\mathcal T}(1-\tau v/z)
      \prod_{p\in P,v\in L}(1-pv/z^2)\\
    &{}\cdot\prod_{p\in E}(1+p/y)^{-1}
              \prod_{v\in F}(1+yv/z^2)^{-1},\\
 \mathcal B_d={}&\mathcal A
  \prod_{\substack{i,j\ge0\\i+j>0}}\prod_{w\in h_i[P]h_j[L]}
   \frac{\displaystyle\prod_{t\in\mathcal H_{d+j-i}}(1+z^{1-i-j}wt)}
        {\displaystyle\prod_{t\in\mathcal H_{d+j-i-\sigma}}(1-y z^{-i-j}wt)},\\
 B_d={}&[s_\gamma(P)s_\eta(L)]\mathcal B_d .
 \end{aligned}                                                               \tag{8}
$$
Here $w$ runs through the monomials. Truncate in $P,L$ at total degree $D$. After this extraction $B_d$ is a Laurent polynomial. Its partition arguments will usually be implicit.

**Lemma 2.** At either endpoint the required multiplicity is
$$
                   [x^M u^Q z^N y^K]\,\Delta C V_d W_d B_d .                  \tag{9}
$$
For $0<u<x<1$ and $0<y<1$ as radii one may use any positive $z$ radius away from the three equalities $z=y\tau^{-\sigma}$.

**Proof.** Use the [mixed character identity](../mixed-center/Mixed.md) at odd base $r$, with the [first three variables separated](../ternary-exterior/Exterior.md#2-the-discrete-minimum). The two original deviation partitions together have length at most $l-3$. Work in symmetric functions before specializing their variables. The coefficients of the prescribed shapes agree with finite specialization, since longer Schur functions vanish there.

We recall the column extraction rule. For a partition $\alpha$ of length at most $K$ and a symmetric series $G$ in an alphabet $E$,
$$
 [s_{\alpha+(1^K)}(E)]G(E)=
    [s_\alpha(E)y^K]\prod_{p\in E}(1+p/y)^{-1}\,G[E+\varepsilon y],
 \qquad p_i[\varepsilon y]=(-1)^{i-1}y^i.                                    \tag{10}
$$
Here add zeros to $\alpha$ to length $K$ and $p_i$ denotes a power sum. To verify it, expand the first row of the Jacobi–Trudi determinant for $(K,\alpha')$, where a prime denotes conjugation. The minor at position $j+1$ is the skew Schur function $s_{\alpha'/(1^j)}$ by the skew determinant. Transposing gives
$s_{\alpha+(1^K)}=\sum_{j\ge0}(-1)^j e_{K+j}h_j^\perp s_\alpha$,
where the superscript means adjoint to multiplication for the Hall product. Pair against $G$. Extracting $y^i$ after adding $\varepsilon y$ acts by $e_i^\perp$, by Schur branching and transposition. The sum of the other factors is $\sum_j(-1)^j h_j(E)y^{-j}$, proving (10). Signed powers in this sum terminate at the prescribed $E$ degree.

Apply (10) on side $\sigma$. A complete function on that side gives $h_i[E]+y h_{i-1}[E]$ at cycle length one. At cycle length $t$ the added choice has the extra sign $(-1)^{t-1}$, canceling the exterior cycle sign. It therefore gives a multiset with cap changed by $-\sigma$. With no added choice the distinct product remains. The three roots between the column and the leading letters give $C$ after normalization. The contraction with the opposite alphabet gives the final product in $\mathcal A$. More explicitly these follow by applying (10) to the logarithm of each root product. Replace $P,L,y$ by $P/z,L/z,y/z$, respectively. The distinct and multiset terms now have the powers of $z$ in (8), the insertion factor is unchanged, and the requested power becomes $l-K-D$. This proves (9), initially expanding $C$ at $y=0$.

### 3.1. Reversing any crossing

For clarity restore the first variable, writing $\mathcal T=(t_1,t_2,t_3)$ and using **homogeneous** degree $d$ letters for $\mathcal H_d$. Homogeneity prescribes exponents $(\lambda_1-r,M,Q)$, all positive. Undo the divisions by $z$ in $P,L$ only, so the inverse power in the contour becomes $z^{-(l-K)}$. At $z=-y\tau^{-\sigma}$, $\tau\in\mathcal T$, the two reciprocal products on the second line of $\mathcal A$ cancel the small-alphabet roots involving $\tau$. The remaining factor from $\Delta C$, up to sign, is
$$
      \frac{\prod_{i<j}(1-t_j/t_i)}
                   {\prod_{\xi\ne\tau}(1-(\tau/\xi)^\sigma)}.                 \tag{11}
$$
This is a Laurent polynomial. Its power of $\tau$ equals minus the number of later letters for $\sigma=1$, and the number of earlier letters for $\sigma=-1$.

At every pair of small degrees, including $(0,0)$, put $f=d+j-i$. For $\sigma=1$ the denominator cancels numerator letters in $\tau\mathcal H_{f-1}$. Each surviving site has the factor $y/\tau$ with a degree $f$ monomial omitting $\tau$. For $\sigma=-1$ the numerator cancels denominator letters in $\tau\mathcal H_f$, leaving multiset letters with factor $y$ and degree $f+1$ monomials omitting $\tau$. The inverse powers $z^{-(l-K)}y^{-K}$ require exactly $l$ surviving sites. Thus before (11) the $\tau$ exponent is $-K$ for the positive column and $-(l-K)$ for the negative column. Even after (11) it is at most zero since $K\le l-3$. No required exponent is available. This proves separate vanishing at all three crossings, also for $\tau=t_1$ by homogeneity. The remaining geometric products are analytic at the specified $y$ radius after setting $t_1=1$. $\square$

## 4. The two remaining partitions

From now on $d=c-r$ is the target cap and the source cap is $d+e$. Use the scales in (7) for both endpoints, and positive radii
$$
       x=\exp(-s/X),\qquad u=\exp(-t/Y),\qquad z=\rho e^w,
          \qquad 0<y<1,\qquad y\asymp\rho.                                   \tag{12}
$$
Use compact boxes in $s,t>0,w\in\mathbb R$ and fixed positive lower and upper bounds on $y/\rho$. These bounds will be chosen in Section 5. Write $H=XY=N/\rho$, $F_\pi=\dim[\pi]/|\pi|!$ for symmetric group dimension, and
$$
 \begin{aligned}
      L_p&=H_{d-1}+(y/z)H_{d-1-\sigma},\\
      L_v&=H_{d+1}+(y/z)H_{d+1-\sigma}.
 \end{aligned}
$$
Both are comparable with $H$. Replace $d$ by $d+e$ for the source.

**Lemma 3.** Uniformly in (12) the real coefficient is positive and
$$
          B_d=F_\gamma F_\eta L_p^{|\gamma|}L_v^{|\eta|}\exp(E_d),
                 \qquad |E_d|\lesssim D(D+1)/N.                               \tag{13}
$$
The exponent is real at the real point and analytic with the same bound on a fixed complex neighborhood of the four parameters $s,t,w,\log(y/\rho)$. At fixed cap adding one box to the deficit partition changes $E_d$ by $O((D+1)/N)$, using $D$ as an upper bound on size. At fixed shapes the cap change costs
$$
                |\log B_{d+e}-\log B_d|\lesssim
                     D(e/X)\exp(-c_1 a/X)                                    \tag{14}
$$
at the real point for some $c_1>0$. With primes denoting arbitrary phases at the stated radii, $|B'_d|\le B_d\exp(o(N))$.

**Proof.** Use the [two-color expansion in the group algebra](../ternary-deviations/Deviation.md#3-a-logarithm-for-the-exceptional-rows). For a prescribed block of $i$ positive and $j$ negative labels put $b'=i+j$. In the bidegree $(i,j)$ part of $\log\mathcal B_d$, replace power sum products by uniform measures on the corresponding conjugacy classes of the two symmetric groups. Multiply by $i!j!L_p^{-i}L_v^{-j}$. Call the resulting element $D_I$. Its sum of absolute coefficients satisfies
$$
        \|D_I-1\|\lesssim 1/N \quad (b'=1),\qquad
        \|D_I\|\le b'! C_1^{b'}N^{1-b'}\quad (b'\ge2).                         \tag{15}
$$
To check this, a site in the logarithm with cycle length $l$ has $l\mid i,j$ and cap $d+(j-i)/l$ or $d+(j-i)/l-\sigma$. Its scalar uses $z^{l-b'}/l$ times a sign or $(y/z)^l$. Both powered geometric sums have modulus $O(H)$ on a small fixed complex neighborhood. The complete symmetric functions on powered letters each give a probability distribution in the power sum basis. The two single-site contributions for each color give exactly $L_p$ or $L_v$, which stay bounded below in modulus by a multiple of $H$ by summing first derivatives. The remaining site bounds use
$H^{1-b'}\rho^{l-b'}=N^{1-b'}\rho^{l-1}$.
The logarithm of $\mathcal A$ has power sum norm at most $(C_2/\rho)^{b'}$, including the insertion term because $y\asymp\rho$. Normalization gives (15).

For completeness sum the products of the $D_I$ over all partitions of a label set into nonempty blocks. This element $Z$ is central. On the two irreducibles its scalar is the quotient of $B_d$ by the prefactor in (13), by the exponential formula and the power sum character formula. For a specified label let $Z_-$ be the corresponding element without it, embedded in the larger group algebra. Then
$$
                        \|ZZ_-^{-1}-1\|\lesssim (D+1)/N.
$$
Indeed expand on the block containing that label. Inductively every inverse ratio of a smaller set with one label removed has norm at most two. Terms of size at least two cost at most
$\sum_{j=2}^D\binom{D-1}{j-1}j!C_1^j N^{1-j}2^{j-1}=O(D/N)$.
The singleton gives the remaining bound and closes the induction. On an irreducible branch the ratio is the quotient of successive scalars. Summing the analytic logs near one proves (13), positivity and the one-box estimate. For arbitrary phases normalize by the real $L_p,L_v$. The singleton norm is at most $1+O(1/N)$, and (15) still holds for larger blocks. The same expansion without division bounds the total norm by $(1+C_3(D+1)/N)^D$, proving the global bound.

For (14) the difference of a powered sum at the two caps is at most
$$
        C eY x^{l(d-1)-b'}\le C_4^{b'}H\,\delta,\qquad
                        \delta=(e/X)\exp(-c_1 a/X).
$$
Sum each added diagonal using $u/x\le\exp(-c_2/Y)$. Here $\delta=o(1)$ since $e=O(ra/N)$, $r=o(N)$ and $a/X\to\infty$. Interpolate linearly between the old and new powered sums with complex parameter of modulus up to $c_3/\delta$ for small $c_3>0$. Both singleton sums stay comparable in modulus with $H$ and (15) persists with changed constants. Cauchy's estimate gives change $O(\delta D(D+1)/N)$ for $E_d$. The two singleton powers cost $O(D\delta)$ in the log. This proves the lemma. $\square$

## 5. A stationary point at the target

Minimize at the target
$$
   \Phi=N(s+t)-N\log z-K\log y+\log V_d+\log W_d+\log B_d .                    \tag{16}
$$
The factors $C,\Delta$ are kept outside the minimum. We claim an interior minimum on a suitable box as in (12). Remove the constant
$\log(F_\gamma F_\eta H^D)-N\log\rho$.
By (13) the contribution of the marked coefficient left over is $O(D)=o(N)$. Uniformly on fixed boxes,
$$
      \frac{\log V_d}{N}=\frac{\mathcal I(\rho e^w)}{\rho st}+o(1),
       \qquad \mathcal I(v)=\int_0^\infty l\log(1+v e^{-l})\,dl .              \tag{17}
$$
This is the [quadrant sum for the distinct product](../ternary-hooks/Hook.md#41-the-regular-case), valid even as $\rho\to0$ by geometric domination after dividing by $\rho$. The cap satisfies $d/X\to\infty$.

If $\rho_0>0$ the function
$$
                  s+t-w+\mathcal I(\rho_0 e^w)/(\rho_0 st)
$$
has compact sublevel sets. Indeed the sum before $-w$ is at least $3(\mathcal I(\rho_0 e^w)/\rho_0)^{1/3}$ and $\mathcal I(\rho_0 e^w)\sim w^3/6$ as $w\to+\infty$. This uses $\rho_0<9/2$. For bounded $w$ the positive terms control $s,t$ in both directions. The multiset contribution $-K\log y+\log W_d$ is nonnegative. At $s=t=1,w=0,y=K/(K+1)$ it is $O(N)$, since the unit costs $O(\log(K+1))$, and the nonunits cost $O(XY+X+Y)$ by summing their logarithmic series as in the same quadrant estimate. Choose a fixed box in $s,t,w$ large enough to exclude its boundary by (17). Since $K\gtrsim N$, a fixed small positive lower bound on $y$ excludes that face by $-K\log y$. As $y\uparrow1$ the unit term diverges. These bounds are compatible with (13) since the box and lower bound are chosen first and the remainder there is $o(N)$ on every such fixed box.

If $\rho_0=0$, take $K/N\to l\in(0,\infty)$ on a subsequence. Use $y=\rho v$ in a fixed positive compact interval for $v$, removing the additional constant $-K\log\rho$. Since $H_{d-\sigma}\sim H/(st)$ and $y^2H=o(N)$, the limiting function after division by $N$ is
$$
                    s+t-w-l\log v+(e^w+v)/(st).
$$
Writing $w'=w-\log(st)$, $v'=v/(st)$ separates this into
$e^{w'}-w'$, $v'-l\log v'$, $s-(1+l)\log s$ and $t-(1+l)\log t$. Thus a large fixed box suffices here too. This proves the claim.

At the chosen radii give each letter $t'$ of $\mathcal H_{d-\sigma}$ an independent occupation $L_{t'}$ with probabilities $(1-yt')(yt')^j$ at $j\ge0$. Let $Z=\sum L_{t'}$ with mean $\mu$ and standard deviation $\sigma_Z$. Then
$$
       K=\mu+b_0,\qquad b_0=\partial_{\log y}\log B_d=O(D),\qquad
             yH\asymp N,\qquad N\lesssim\sigma_Z^2\le\mu+\mu^2.              \tag{18}
$$
The derivative bound follows from (13) in the log coordinates. In particular $\mu\sim K$, and all inverse masses needed below grow at most polynomially. The unit gives $1/(1-y)\le1+\mu$.

## 6. Lower and upper coefficient estimates

Use the same positive radii at the two ends. For either endpoint define the real expression
$$
           \mathcal D_*=\frac{\Delta x^{-M}u^{-Q} z^{-N_*}y^{-K_*}
                     V_{d_*}W_{d_*}B_{d_*}}{XY},
    \qquad d_T=d,\quad d_S=d+e.                                               \tag{19}
$$
Use the corresponding small partitions and counts, so $N_T=N$ and $K_T=K$. The claim is
$$
          P_T\gtrsim\frac{\mathcal D_T}{\sigma_Z N^{3/2}},\qquad
          |P_S|\lesssim\frac{\mathcal D_S}{\sigma_Z N^{3/2}}.                 \tag{20}
$$

Here we give the details adapting the [weighted count integral](../ternary-count/Count.md#5-conditioning-and-a-weighted-integral-estimate). One must allow $K/N\to\infty$, and the marked factor now has **negative** powers of $y$. The latter are controlled by $y\asymp\rho$ at the minimizer. No relative estimate at an uncentered source count is required.

### 6.1. The multiset count

Write $p=(\arg z,Y\arg u,X\arg x)$ and $\omega=\arg y$, using one symmetric period for each unscaled angle. For $t'=x^v u^i$ put $a_{t'}=(0,i/Y,v/X)$ and $D_0=\sum a_{t'}L_{t'}$. A subscript $*$ on a random quantity means the analogous construction at cap $d_*-\sigma$. The standard deviations at both ends are comparable with $\sigma_Z$. Indeed the added letters have parameter at most $y x^{d-\sigma+1}=o(1)$, and their total variance is $O(yH)=O(N)$. With $j_0$ a nearest integer to $\mu$ we have
$$
 \begin{aligned}
   &\sup_j\Pr(Z_*=j)\lesssim 1/\sigma_Z,\qquad
       \Pr(Z=j_0)\gtrsim 1/\sigma_Z,\\
   &\mathbb E\big[|D_0-\mathbb E D_0|^2\mid Z=j_0\big]=O(N).
 \end{aligned}                                                               \tag{21}
$$
The center in the second line is unconditional. For the first line use [the count probability proof](../ternary-count/Count.md#51-count-probabilities). In detail, the mass sequence is log concave by the complete symmetric function inequality $h_j^2\ge h_{j-1}h_{j+1}$ at nonnegative letters. A maximum $p_*$ forces geometric decay by a factor at least two per interval of length $\lceil4/p_*\rceil$ on either side of a mode, giving variance $O(p_*^{-2})$. Conversely the fourth centered moment of a sum of independent geometric variables is $O(\sigma_Z^2+\sigma_Z^4)$ by expansion. Hölder gives $\mathbb E|Z-\mu|\gtrsim\sigma_Z$. Equal first moments on the two sides of $\mu$, Cauchy–Schwarz and Chebyshev give positive mass bounded below on each side at distances between two and $C\sigma_Z$. Each interval contains a point of mass $\gtrsim1/\sigma_Z$ and log concavity interpolates through $j_0$.

For the second line the unconditional variance trace is $O(N)$ by
$$
 \sum |a_{t'}|^2\frac{yt'}{(1-yt')^2}
            \lesssim y\sum \sqrt{t'}=O(yH),
$$
omitting the unit on the left. Conditional on a given size, distinct occupations have nonpositive covariance, by log concavity applied to their joint tail probabilities. Also
$$
         \Pr(L_{t'}\ge l\mid Z=j_0)
             =(t')^l h_{j_0-l}/h_{j_0}
           \le \min\{(t')^l,(j_0 t'/H_{d-\sigma})^l\}.
$$
Here $h_j$ is on the unweighted multiset alphabet and is zero at negative indices. The first inequality uses a unit letter, the second uses $j h_j\ge H_{d-\sigma}h_{j-1}$. For $\rho_0>0$ the first bound gives conditional variance trace $O(H)=O(N)$ by the same summation, since geometric second moments are at most twice the variance. For $\rho_0=0$ use $j_0/H_{d-\sigma}=O(\rho)=o(1)$ in the second bound. Finally the conditional coordinate means are nondecreasing in size by log concavity in the same tail formula. Their variance under random size is $O(N)$, so each displacement at $j_0$ is $O(\sqrt N)$ by the lower mass on either side. This proves (21).

### 6.2. The count angle

The [weighted estimate for the count angle](../ternary-count/Count.md#53-an-integral-with-a-vanishing-factor) gives, for any fixed small $\delta>0$ and a suitable $\nu>0$,
$$
  \int_{-\pi}^{\pi}|\omega|^j\frac{|W_{d_*}'|}{W_{d_*}}e^{\nu N\omega^2}
                    \frac{d\omega}{2\pi}
       \lesssim\frac{e^{\delta N|p|^2}}{\sigma_Z N^{j/2}},\qquad j=1,2 .        \tag{22}
$$
We recall the argument. The factor for a letter of variance $v_{t'}$ is
$(1+2v_{t'}(1-\cos(\omega+p\cdot a_{t'})))^{-1/2}$.
Reserve a small fraction of the rectangle $[X,2X]\times[Y,2Y]$ inside either cap. The vectors there are bounded and the variances comparable with $y$. Since $yH\asymp N$, this gives $\exp(-2\nu N\omega^2+\delta N|p|^2)$ after choosing the fraction and $\nu$ small, using $1-\cos(\omega+v)\ge c_4\omega^2-Cv^2$ on this period. Reserve at most a quarter of the total variance. If the unit has at least one eighth of the total variance it supplies $O(1/(\sigma_Z|\omega|))$ because its vector is zero. Otherwise split the remaining letters into two groups of variance $\asymp\sigma_Z^2$, possible since the unit has maximal variance. Each group of variance $V$ has squared modulus ratio with integral $O(1/\sqrt V)$. Apply Hölder with powers $V/v_{t'}$ and then Bernoulli's inequality, bounding each raised integrand by $(1+2V(1-\cos(\omega+p\cdot a_{t'})))^{-1}$. Cauchy–Schwarz between the groups proves (22). The powers $j=1,2$ avoid needing a uniform unweighted absolute integral bound in the unit case.

Let
$$
 I_*(p)=\int e^{-\mathrm i K_*\omega}
         \frac{W_{d_*}'}{W_{d_*}}\frac{B_{d_*}'}{B_{d_*}} C'
                            \,\frac{d\omega}{2\pi}.
$$
To avoid a crossing, decrease $\log y$ by at most $N^{-8}$ to distance at least $N^{-10}$ from each crossing log modulus. Interpret the integral on this perturbed circle with the original real normalization, including the radial factor for $y^{-K_*}$. This is legitimate for the full coefficient by Lemma 2. The change of the inverse power is $1+o(1)$ since $a=O(N(\log a)^{2/3})$. The real $W$ can only decrease, $C'$ has polynomial growth, and (13) and the global bound still give $\exp(o(N))$ for the marked ratio by the local log derivative. Thus $I_*(p)=O(\exp(o(N)))$ globally. For $p$ on a fixed sufficiently small ball the rectangle in the proof of (22) gives exponential decay outside a fixed small arc about $\omega=0$, also on its two short radial ends. The three crossing arguments on this arc lie near zero, away from the negative real axis. Return just the arc to the original circle with exponentially small error.

On the small ball and arc, (13) gives real $b_*,l_*$, a scalar and a vector, with
$$
 \log(B_{d_*}'/B_{d_*})
   =\mathrm i\,l_*\cdot p +O(D|p|^2)
      +\mathrm i b_*\omega+O(D(|p||\omega|+\omega^2)).                          \tag{23}
$$
Use the first two terms for the value at $\omega=0$. Here $b_T=b_0$ of (18). Both $C'$ and its $\omega$ derivative are bounded. Replace $C'$ and the marked ratio by their values at $\omega=0$, retaining a factor $\exp(\mathrm i t_*\omega)$ with $t_T=K-j_0$ and $t_S$ a nearest integer to $b_S$. In either case $|t_*-b_*|\le1$. By (22) the integrated absolute error is at most
$$
       \frac{C_5}{\sigma_Z}e^{2\delta N|p|^2}
          \left(N^{-1/2}+\frac{D}{N}(1+\sqrt N|p|)\right).                    \tag{24}
$$
Indeed the difference before integration costs $O(|\omega|+D|p||\omega|+D\omega^2)$ times $\exp(O(D(|p|^2+\omega^2)))$ after removing the multiset ratio. Use $D=o(N)$. Extend the frozen integral to the full period with exponentially small error by the same rectangle estimate. The multiset integral at this stage equals
$$
           \mathbb E\left[e^{\mathrm i p\cdot D_{0,*}}\,
                                \mathbf 1_{Z_*=K_*-t_*}\right] .
$$
By (21)–(24), for any fixed $\delta'>0$ after choosing $\delta$ small enough,
$$
 \begin{aligned}
     |I_*(p)|&\lesssim \sigma_Z^{-1}e^{\delta' N|p|^2}
                                         &&(|p|\text{ small}),\\
     I_T(p)&=C\, e^{\mathrm i l_T\cdot p}\,
                 \mathbb E[e^{\mathrm i p\cdot D_0}\mathbf 1_{Z=j_0}]
                         +o(1/\sigma_Z) &&(\sqrt N|p|\text{ bounded}).
 \end{aligned}                                                               \tag{25}
$$
Here $C$ is the real crossing factor, bounded above and away from zero. The source estimate is valid at every integer count.

### 6.3. The three remaining angles

By the [regular distinct product estimate](../ternary-hooks/Hook.md#6-three-angles-from-the-distinct-letters), on the full three-angle period,
$$
     |V_{d_*}'|/V_{d_*}\le\exp(-c_5 N\min(1,|p|^2)).
$$
The negative log modulus Hessian at zero is $N\Sigma_*$ with eigenvalues of $\Sigma_*$ bounded above and below by positive constants. Third log derivatives near zero are $O(N)$. These estimates use the same full rectangle as in (22), since $zXY\asymp N$, $d/X\to\infty$ and $Y=o(X)$. The Jacobian is $1/(XY)$, already in (19). The ratio $\Delta'/\Delta$ is polynomially bounded globally and $1+o(1)$ on $|p|\le N^{-2/5}$ by (7), (12). Thus (25) with $\delta'<c_5/2$ proves the source upper bound. For both products the portion outside this small ball is negligible, using first the fixed small ball of (25) and then the global bound.

For the target the stationary equations for (16) cancel the linear phases from the inverse monomial, $V_d'$, the marked factor at $\omega=0$ and $p\cdot\mathbb E D_0$. In the last term the expectation is unconditional. Let $\zeta$ have the law of $(D_0-\mathbb E D_0)/\sqrt N$ conditional on $Z=j_0$. Then
$$
 \frac{P_T N^{3/2}}{\mathcal D_T\Pr(Z=j_0)}
    =\frac{C}{(2\pi)^{3/2}\sqrt{\det\Sigma_T}}
        \mathbb E\exp(-\zeta^{\mathsf T}\Sigma_T^{-1}\zeta/2)+o(1).           \tag{26}
$$
Indeed on bounded sets of $\sqrt N p$ use the second line of (25) and the quadratic expansion of the distinct product. The first line supplies a Gaussian majorant after multiplication by that product. Extend the integral and take the Fourier transform of the Gaussian against the conditional law. By (21) the second moment of $\zeta$ is bounded. Jensen's inequality gives a positive lower bound for the expectation, proving (20).

## 7. Comparing the real products

Changing the cap from $d$ to $d+e$ in the unmarked products costs at most
$$
          O(e(z+y)Y\exp(-c_6 a/X))
                =O(r(a/X)\exp(-c_6 a/X))=o(r)
$$
in the logarithm. Sum the $e$ added diagonals, using $(z+y)Y\asymp N/X$ and $e=O(ra/N)$. The marked change (14) is also $o(r)$ since $D=o(N)$. At fixed cap add the $R$ deficit boxes of (6). By Lemma 3 and symmetric group branching,
$$
    \frac{B_d(\gamma,\eta)}{B_d(\gamma,\eta_S)}
     =\frac{F_\eta}{F_{\eta_S}}L_v^R\exp(o(R))
     \ge (c_7 H/D)^R\exp(o(R)).
$$
Indeed $\eta$ contains $\eta_S$ and its dimension is at least that of $\eta_S$, so the quotient of normalized dimensions is at least $D^{-R}$. Although the extra row is inserted at the top, the inclusion is ordinary diagram inclusion.

It follows from (6), (19) that
$$
   \frac{\mathcal D_T}{\mathcal D_S}\ \ge\
        z^{r-1}y^{-h}(c_7 H/D)^R\exp(o(r))
           \ \ge\ \rho^{-1}(c_8 N/D)^R\exp(o(r)).                              \tag{27}
$$
The residual power of $\rho$ is always $r-1-h-R=-1$. In both directions $R\ge1$ and $r\le 3R/2$. Since $\rho$ is bounded above and $D=o(N)$, (20) gives $P_T>0$ and $P_S/P_T\to0$. This holds along every sequence of selected steps. Hence no violating step can occur infinitely often, and the remaining pure highest weight multiplications give $S\le T$, a contradiction. This proves Theorem 1. $\square$

## 8. Examples and scope

The strict comparison above can also be applied directly when the scales hold. For example let
$$
 \begin{gathered}
  r=2\lfloor a^{1/3}\rfloor+1,\quad g=\lfloor a^{3/4}\rfloor,\quad
  b=a+g,\quad M=\lfloor a^2/\log a\rfloor,\quad Q=\lfloor a\log a\rfloor,\\
  k=\lfloor a/2\rfloor,\qquad m=\lfloor a/\log a\rfloor .
 \end{gathered}
$$
Use $(A,M+r,Q+r)$ followed by the sorted list consisting of $m$ copies of $r+2\sigma$, $k-m$ copies of $r+\sigma$, and $a-3-k$ copies of $r$. Choose $A$ for size $ab$. These are legal eventually for either sign. The pair distance is at most $m=o(U)$, while every single length costs at least $(1/2-o(1))a$. Here $N_0\sim a/2$ and $\rho\to1/8$. Equations (5)–(7) hold with the grouping in Section 2.1. Thus $T>0$ eventually and $S/T\to0$, using the first step and monotonicity along the remaining path.

For an uneven example keep $r,g$ and replace the other parameters by
$$
    M=\lfloor a^2/(\log a)^2\rfloor,\qquad Q=4a,\qquad
    w=\lfloor (MQ)^{1/3}\rfloor,\qquad k=a-w,\qquad
                       m=\lfloor w/\log a\rfloor .
$$
Now $N_0\sim w=o(a)$, $U\sim w$ and $\rho\to1$. The same direct conclusion holds. Here the distance to the even length is asymptotic to $U$ and that to the odd length is asymptotic to $a$. These examples compare scales only. They make no priority claim about other arguments.

One limitation is easy to express. At a positive even length $v$, let $h_+$ and $h_-$ count rows strictly above and strictly below $v$ among rows four through $a$. Then
$$
           \min\{m_{v-1},m_v\}
             =\min(h_+,h_-)+\sum_{i=4}^a (|\lambda_i-v|-1)_+ .                \tag{28}
$$
Consequently (1) does not give distance $\epsilon a$ at every even length. For instance when $U=o(a)$ both $h_+$ and $h_-$ can be of order $U$ while $d_v=o(a)$. Treating two long columns at once would require additional control of their joint character.

### 8.1. Finite steps

The sign in (20) and domination in (27) use limits. With odd base one and the positive column, the [finite calculation](step.txt) gives
$$
   [s_{(11,7,4,2)}]h_4[h_6]=1,\qquad
   [s_{(7,7,4,2)}]h_5[h_4]=0 .
$$
With odd base three and the negative column, it gives
$$
   [s_{(25,10,4,1)}]h_5[h_8]=30,\qquad
   [s_{(15,10,4,1)}]h_6[h_5]=23.
$$
These are individual decreases along changes of degree with the first part adjusted. Neither pair of degree changes exchanges the two degrees.
