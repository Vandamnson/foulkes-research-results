# Conditioning the number of missing rows in the ordinary Foulkes comparison

Research draft of 23 December 2026. The argument and the earlier project results used in it await independent mathematical review. All multiplicities are in characteristic zero.

## 1. A bound independent of the number of missing rows

For $b>a$ and $\lambda=(A,B,q,\ldots)\vdash ab$ put
$$
 \begin{gathered}
   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad L=\ell(\lambda),\\
   m=\sum_{j\ge4}(\lambda_j-1)_+,\qquad
   L_*=\max\{L,a/(\log a)^{2/3}\}.
 \end{gathered}
$$
Use zeros for absent parts and natural logarithms. We write $f\lesssim g$ if $f\le Cg$ for a fixed positive constant, and $f\asymp g$ if both bounds hold. Only the boxes below row three and to the right of column one count toward $m$.

**Theorem 1.** There are absolute constants $\epsilon>0$ and $a_0$ such that whenever $b>a\ge a_0$,
$$
       \boxed{\qquad m\le\epsilon\frac{a}{(\log a)^5}
                       \quad\Longrightarrow\quad S\le T .\qquad}               \tag{1}
$$
More precisely, one can replace $a/(\log a)^5$ in (1) by
$$
       R=\frac{L_*}{\log a}
             \max\left\{\frac{1}{(1+q/L_*)^2},
                          \frac{(a/L_*)^4}{(\log a)^4}\right\}.                \tag{2}
$$
For each fixed $\delta>0$, there are constants $\epsilon_\delta>0$ and $a_\delta$ such that for $b>a\ge a_\delta$,
$$
        \left|\frac{Bq}{L^3}-\frac29\right|\ge\delta,\qquad
        m\le\epsilon_\delta L_*
                          \quad\Longrightarrow\quad S\le T .                 \tag{3}
$$

The constants and the onset are unevaluated. For $L\le a$ the second entry of (2) alone gives at least $a/(\log a)^5$. For $L>a$ the source is zero. The unrestricted comparison remains open.

### Relation to the previous bounds

We refer to the [hook argument](../ternary-hooks/Hook.md) as H, [growing deviations](../ternary-extras/Extras.md) as E and the [exterior boundary argument](../ternary-edge/Edge.md) as F. E gives the allowance $\epsilon\sqrt{L_*}$. F at base one gives the scale in (1) with $m+b-L$ on the left. Here the gap and the number of missing rows are both free. Section 8 exhibits a family beyond both of those ranges.

Removing a column gives a distinct choice and a multiset. The $m$ extra boxes interact with both. The estimate in E, Section 5.2 compares the multiset with the one at its original size. The error of order $m^2/N$ comes from a change of size that can exceed a standard deviation. We put the full Schur coefficient in a four-variable stationary point. The fourth equation centers the multiset at its shifted count. To use the resulting estimate we need a bound with no logarithmic loss even when one geometric variable carries most of the count variance. The unit letter has exactly zero phase in the other variables after a change of coordinates. This gives the weighted integral estimate in Section 5.

### 1.1. Reduction

If either assertion fails, choose counterexamples with $a\to\infty$ and $m=o(R)$ or $m=o(L_*)$ with the separation in (3), respectively. By Pieri $L\le a$, so $R=O(L_*)$ and $m=o(L_*)$, hence $m=o(a)$. We may take $m>0$ by H. Let
$$
  \gamma=(\lambda_j-1)_{4\le j\le L}\ \text{with zeros omitted},\qquad
  N=L-m,\quad M=B-1,\quad Q=q-1 .
$$
The reduction of [H, Section 1.2](../ternary-hooks/Hook.md#12-deduction-of-theorem-1) applies with the area beyond column one below row two equal to $q-1+m$, the area below row two equal to $q+L-3+m$, and the area below row three equal to $L-3+m$. In detail the [relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [second row](../quadratic-second/Second.md#1-result-and-outline) estimates give $b/a\to1$ and $B=o(a^2)$. Thus $A\sim a^2$ because $q\le B$ and $L+m=O(a)$. The [column allowance](../tail-prefix/Prefix.md#1-a-column-allowance-with-an-explicit-coefficient) gives $q\ge(2-o(1))a$ since $m=o(a)$. The [first row estimate](../binary-minors/Minors.md#1-the-first-row) and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) then give
$$
      q+L-3+m < a^{9/5}(\log a)^5,\qquad B\gtrsim a^2/(\log a)^2 .
$$
In particular $Q=o(M)$. The [leading row estimate](../arbitrary-leading-rows/Scale.md#1-statement) gives
$$
          L-3+m\gtrsim\min\{a,(MQ)^{1/3}\}\gtrsim a/(\log a)^{2/3}.
$$
Thus $N\sim L\asymp L_*$, $m=o(N)$. Define
$$
              X=M/N,\qquad Y=Q/N,\qquad \rho=N/(XY).
$$
As in H, $M/N^2\lesssim M/a^2+(M/Q^2)^{1/3}=o(1)$. The [distinct pair estimate](../ternary-exterior/Exterior.md#2-the-discrete-minimum) at base one uses $a-(a-L+m)=N$ and gives $(M+N/2)(Q+N/2)\ge2N^3/9$. Hence on a subsequence
$$
   Y\to\infty,\quad Y=o(X),\quad X=o(N),\quad a/N=O(Y),\quad
                 \rho\to\rho_0\in[0,9/2].                                    \tag{4}
$$
At $\rho_0=0$, $(MQ)^{1/3}/N\to\infty$ so $a=O(N)$.

At $\rho_0=9/2$ we have $Bq/L^3\to2/9$, excluding this case for (3). Here
$$
    X\asymp N/Y,\qquad Y=\frac{N^2}{\rho M}\lesssim (N/a)^2(\log a)^2,
      \qquad m=o\left(\frac{N}{Y^2\log N}\right).                             \tag{5}
$$
Indeed $Y\asymp q/L_*$ and $\log N\sim\log a$, so both terms of (2) are $O(N/(Y^2\log N))$ after including the prefactor.

Write $F_j(\xi)$ for the sum of the first $j$ costs $v+\xi i$ over distinct nonnegative integer pairs in increasing order, including ties, and $e(\gamma)=\sum_i\binom{\gamma_i}{2}$. Uniformly over $X/(4Y)\le\xi\le4X/Y$, the $N$th cost is comparable with $X$ by rectangle counting as in H. Thus $\xi=o(X)$ and $m=o(\xi)$. The [finite test F (7)](../ternary-edge/Edge.md#3-the-cost-of-the-exceptional-letters) applies at base one. Its negative partition $(1^{a-L})$ has largest part at most one and cost zero. Its positive partition $\gamma$ has cost $e(\gamma)$. The diagonal is legal because $B+q+L+m=o(a^2)$. Consequently a failure requires
$$
           M+\xi Q\ge F_N(\xi)+e(\gamma)+a-o(N).                              \tag{6}
$$
We retain $e(\gamma)$ even when it is larger than $a$.

### 1.2. The comparison to prove

As in [H, Section 2](../ternary-hooks/Hook.md#2-separating-an-outer-increment-from-a-change-of-cap), fix all rows after the first, changing the first to match the degree. Denote the multiplicity for $h_n[h_c]$ by $P(n,c)$. Split $b-a$ as evenly as possible into $\min(b-a,\lfloor N/3\rfloor)$ positive parts. Starting from $(a,b)$ each step goes from $(n,c+d)$ to $(n+1,c)$ for one part $d$. Write
$$
       k=n+1-L,\quad 1\le k\le a-2N/3,\quad c\ge a,\quad
                         d=O(1+a/N),\quad n,c\sim a .
$$
Pure highest weight multiplication gives the remaining increases in outer degree up to $b$. It suffices to prove, on every sequence of chosen steps,
$$
 \begin{aligned}
   G&=P(n+1,c)-P(n,c)>0,\\
   D&=P(n,c+d)-P(n,c),\qquad |D|=o(G).
 \end{aligned}                                                               \tag{7}
$$
The proof uses (4), $a=O(N)$ if $\rho_0=0$, $m=o(N)$ and, at $\rho_0=9/2$, (5)–(6) with $Y=O((\log N)^2)$. Hence these hypotheses also give strict comparison directly on sequences with $b/a\to1$, $L\le a$.
## 2. Two multisets with a common unit letter

Take $\mathcal H_c=\{x^vu^i:v,i\ge0,\ v+i\le c\}$ and $\mathcal H_c^+=\mathcal H_c\setminus\{1\}$. Write $H_j=\sum_{t'\in\mathcal H_j}t'$ for the **sum of letters**, zero at negative caps. Use
$$
 \begin{aligned}
 V_c&=\prod_{t'\in\mathcal H_{c-1}}(1+zt'),&
 W_c(y)&=\prod_{t'\in\mathcal H_c}(1-yt')^{-1},\\
 C(y)&=\prod_{\tau\in\{1,x,u\}}(1+y\tau/z)^{-1},&
 J(y)&=V_{c+d}W_{c+d}(y)/(V_cW_c(y)),\\
 \Delta&=(1-x)(1-u)(1-u/x).
 \end{aligned}
$$
For an auxiliary alphabet $P$ let
$$
 B_c(y)=[s_\gamma(P)]\
 \prod_{p\in P}\frac{\prod_{\tau\in\{1,x,u\}}(1-p/(z\tau))}{1+yp/z^2}
 \prod_{j\ge1}\prod_{l\in h_j[P]}
   \frac{\prod_{t'\in\mathcal H_{c-1-j}}(1+z^{1-j}lt')}
        {\prod_{t'\in\mathcal H_{c-j}}(1-yz^{-j}lt')}.                        \tag{8}
$$
Here $l$ runs over monomials and degrees in $P$ stop at $m$. In the gain use $y=r/x$ and in the loss use $y=r$. Put
$$
   \mathcal A_+=x^{-1}\mathcal H_c^+,\qquad \mathcal A_-=\mathcal H_c,
       \qquad W_\pm=\prod_{t'\in\mathcal A_\pm}(1-rt')^{-1}.
$$
The signs on $B,C$ denote these same two substitutions at cap $c$. From [E (4)–(5)](../ternary-extras/Extras.md#2-exact-marked-character) the exact formulas are
$$
 \begin{aligned}
  G&=[z^N r^k x^{M-k} u^Q]\,\Delta V_c C_+ W_+ B_+,\\
  D&=[z^N r^{k-1} x^M u^Q]\,\Delta V_c C_- W_- (J(r) B_{c+d}(r)-B_-).
 \end{aligned}                                                               \tag{9}
$$
In particular the $x$ exponent changes by $k$ for the gain, including when some of the $k$ powers of $r$ come from (8). The residues at $z=-y\tau$ still vanish after all extractions as proved in E. That argument only needs $m=o(a)$, $M+Q=o(a^2)$ and $n,c\sim a$. Thus for $0<u<x<1$ we may use any real $0<r<1$ and $z>0$ as radii avoiding equal crossing moduli. The change $y=r/x$ just shifts a full angle period at fixed $x$.

### 2.1. Scales

Minimize the real expression
$$
   \Phi=\alpha(M-k)+\beta Q-N\log z-k\log r+
               \log V_c+\log W_++\log B_+,\qquad x=e^{-\alpha},\ u=e^{-\beta}. \tag{10}
$$
Positivity of $B_+$ here will follow in Section 3. Set the three other radii as in H, with a changed upper endpoint at the boundary,
$$
 \begin{array}{c|ccccc}
 & z & \alpha & \beta & U & K\\ \hline
 \rho_0<9/2 & \rho e^w & s/X & t/Y & 1/\alpha & N\\
 \rho_0=9/2 & e^w & sw/X & tw/Y & 1/\alpha & UY .
 \end{array}
$$
Use fixed compact boxes with $s,t>0$, $w\in\mathbb R$ in the regular case and $1/5\le s,t\le1/2$, $1\le w\le N^{4/5}$ at the boundary. Write
$$
  H=H_{c-2}\asymp U(1+1/\beta),\qquad r_0=\min\{1,\rho\},\qquad
                   \eta=d(z+r_0)(1+1/\beta)x^c.
$$
Thus $U\to\infty$, $\beta/\alpha\to\infty$, $c\alpha\to\infty$, $zH\gtrsim N$. At the boundary $K\asymp N/w$, $H\gtrsim N/w^2$, $U\asymp N/(wY)$. All integer parameters are polynomially bounded in $N$ and $K\gtrsim N^{1/5}$. Use $r\le C_0 r_0$ for a sufficiently large fixed $C_0$. The diagonal bounds [H (14)–(15)](../ternary-hooks/Hook.md#5-the-gain-compared-with-the-added-diagonals) give
$$
       \eta x^{-k}=o(1),\qquad |J'-1|\lesssim\eta,\qquad
                        W_-/W_+\le\exp(O(\eta)).                              \tag{11}
$$
A prime denotes arbitrary phases at the given moduli. For the last inequality use $\mathcal H_{c-1}\subset\mathcal A_+$ and bound the missing diagonal of $\mathcal A_-$ by $O((1+1/\beta)x^c)$. The bound for $J$ holds also on multiplying $r$ by any fixed bounded factor since only added diagonals occur in the quotient. At the boundary the estimate uses $\alpha(c-k)\gtrsim wY$, so $\eta x^{-k}$ is smaller than every inverse power of $N$ if $w\ge10^6Y\log N$.

Use $\psi,\phi,\theta,\omega$ as the arguments of $z,u,x,r$. Put
$$
 p=(\psi,Y\phi,X\theta)\quad\text{or}\quad
 p=(\psi+w U\theta,\ Y(\phi-\beta\theta/\alpha),\ U\theta),
$$
respectively. Let $J_0=1/(XY)$ or $1/(UY)$ be the corresponding Jacobian for the three angles. We use the periods and estimates of [H, Section 6](../ternary-hooks/Hook.md#6-three-angles-from-the-distinct-letters). In particular
$$
   |V_c'|/V_c\le e^{-c_1 K\min(1,|p|^2)},\qquad
       \Delta'/\Delta=1+o(1)\quad (|p|\le K^{-2/5}).                           \tag{12}
$$
The first bound holds globally. The negative Hessian of $\log V_c'$ at zero is $K\Sigma$ with eigenvalues of $\Sigma$ bounded above and away from zero, and the third log derivatives are $O(K)$ on a small fixed ball. Those proofs use $U,Y\to\infty$, $X=o(c)$, and apply on the enlarged boundary box. Both $\Delta^{-1}$ and $J_0^{-1}$ are polynomial in $N$.

## 3. The full exceptional coefficient

Use **moderate** to mean the regular case or the part of the boundary with $w\le w_0=10^6Y\log N$. In this range
$$
      R_0=H\min(1,z),\qquad m=o(R_0),\qquad m=o(K).
$$
Indeed at the boundary $H\gtrsim U\gtrsim N/(Y^2\log N)$ by (5). In the regular case $R_0\asymp N$. Below, $F_\gamma=f^\gamma/m!$ with $f^\gamma$ the dimension of the symmetric group representation.

### 3.1. Logarithm and change of cap

For the moment use $v=y/z$ as a separate argument. In the moderate range we have
$$
 B_c(vz)=F_\gamma \mathcal L^m \exp E,\qquad
 \mathcal L=H_{c-2}+v H_{c-1},\qquad
                |E|\lesssim m(m+1)/R_0=o(m).                                \tag{13}
$$
The log correction is real at real positive arguments and analytic on a fixed complex neighborhood of $p=0$ and $0\le v\le C_2$, for any fixed $C_2$. In analytic estimates radii on the right are always the original real ones.

To see this use the [labelled expansion](../ternary-deviations/Deviation.md#3-a-logarithm-for-the-exceptional-rows) with one color. In the logarithm inside (8) take the component of degree $j$ in $P$, replace each power sum product by the uniform measure on permutations of that cycle type on $j$ prescribed labels and multiply by $j!/\mathcal L^j$. Write $D_I$ for this element of the group algebra on a block $I$ of $j$ labels. In the sum of absolute coefficients norm we have
$$
  \|D_I-1\|\lesssim R_0^{-1}\quad(j=1),\qquad
              \|D_I\|\le j! C_3^j R_0^{1-j}\quad(j\ge2).                      \tag{14}
$$

Here are the details for the variable $v$. A site of positive degree $h$ and cycle length $l$ with $hl=j$ gives a complete polynomial on powered letters with power sum norm one. Its scalar uses $z^{l-j}$, with an additional $v^l$ for the multiset. The powered alphabet sums are $O(H)$ on the complex neighborhood by geometric summation. There $|\mathcal L|\gtrsim H$ since the unpowered sums change by at most $O(|p|H)$, by summing the first derivatives. The two singleton sites give exactly $\mathcal L$. The first product in (8) costs at most $(C_4 e^{\operatorname{Re}\beta'}/|z'|)^j$ before normalization, writing $\beta'=-\log u'$ and using the complex parameters. In the regular case $|z'|\asymp z$. At the boundary $|z'|\ge e^{w/2}$ on a sufficiently small fixed neighborhood, while $\operatorname{Re}\beta'=O(w/Y)$. These bounds imply (14) including the singleton error.

On a subset of labels sum the products of the $D_I$ over its set partitions. This gives a central element. On the full set its scalar at $\gamma$ equals $B_c/(F_\gamma\mathcal L^m)$ by expansion of the exponential and the normalized character formula. The ratio of the central sum to the one with a particular label deleted differs from the identity by $O((m+1)/R_0)$ in norm. Indeed induct on the set size, expand on the block containing that label, and bound each prior inverse ratio by two. The nonsingleton terms cost at most
$$
          \sum_{j=2}^m\binom{m-1}{j-1}j!C_3^j R_0^{1-j}2^{j-1}=O(m/R_0).
$$
On each branch of restriction these ratios are scalar. Summing their analytic logarithms near one gives (13). In particular the coefficient at real arguments is positive.

For real phases with $|p|$ small and $v$ in the indicated neighborhood, one has
$$
                    B_{c+d}(vz)/B_c(vz)-1=O(m\delta_0)=o(\eta),
       \qquad \delta_0=\frac{d(1+1/\beta)x^c}{H}.                             \tag{15}
$$
In a site logarithm the change of the powered sum at $hl=j$ is at most
$$
 C d(1+1/\beta)x^{l(c-1-h)}\le C_5^j H\delta_0
$$
by summing the new diagonals. We used $l(1+h)\le2j$ and $\alpha\to0$. Interpolate the powered sums linearly from the old to the new with a complex parameter $\tau$. On $|\tau|\le c_2/\delta_0$ for small fixed $c_2>0$, the singleton sum stays comparable in modulus with $H$. The block bounds (14) persist with changed constants. By Cauchy's estimate the change in $E$ costs $O(\delta_0 m(m+1)/R_0)$ and the singleton power costs $O(m\delta_0)$ on the log scale. Since $m\delta_0/\eta=m/(H(z+r_0))=o(1)$, (15) follows. The bound persists for a derivative in $v$ on a smaller neighborhood. This argument does not differentiate a diagonal bound in $p$.

On the entire phase torus,
$$
        |B_\pm'|+\eta^{-1}|B_{c+d}'(y')-B_c'(y')|
                         \le B_\pm\exp(o(K)),                                \tag{16}
$$
with the matching choice of $y$. Indeed normalize by the real $\mathcal L$. On $|\tau|\le 1/(m\delta_0)$ the singleton norm is at most $1+O(R_0^{-1}+m^{-1})$, and the nonsingleton bounds still hold. Expanding by the block of one label now bounds the entire norm by $\exp(O(1+m(m+1)/R_0))$ by induction. Use Cauchy's estimate to gain $O(m\delta_0)$ for the change, then divide by the lower bound in (13).

### 3.2. Consequences for phases

Write $v_\pm=r/(xz),r/z$, respectively, and let $T_0=rH$. We have $T_0=O(K)$ and
$$
 b_\pm=\partial_{\log r}\log B_\pm
      =(1+o(1))m\frac{v_\pm H_{c-1}}{H_{c-2}+v_\pm H_{c-1}},
       \qquad m(1+|w|)^2v_\pm=o(T_0).                                        \tag{17}
$$
Use Cauchy's estimate for the $v$ derivative of (13) before multiplying by $v_\pm$. For the second assertion use $zH\gtrsim N$ in the regular case and $zH\gtrsim e^wN/w^2$ at the boundary. Thus $B_-\le B_+$ by the same derivative estimate between $v_-$ and $v_+$.

Let $B_\pm(p,\omega)$ include the substitution of the phased variables in $y$, so $B_\pm(0,0)=B_\pm$. On fixed small balls in $p,\omega$ we obtain
$$
 \begin{aligned}
 \log B_\pm(p,0)&=\log B_\pm+\mathrm i\,p\cdot l_\pm+O(m|p|^2),\\
 \log\frac{B_\pm(p,\omega)}{B_\pm(p,0)}
             &=\mathrm i b_\pm\omega+o(T_0)(|p||\omega|+\omega^2).
 \end{aligned}                                                               \tag{18}
$$
The $l_\pm$ are real, and $\mathrm i^2=-1$. For these claims first take derivatives of (13) with $v$ independent, costing $O(m)$ up to order two for the log after removal of the constant $\log F_\gamma$. Upon substituting $v$, each derivative through $v$ gains a factor $v_\pm$ at real phases and costs at most $O(1+|w|)$ per differentiation, by the formula for $\psi$. Every term with an $\omega$ derivative has this gain. The neighborhoods suffice even at unbounded $w$ because then $v_\pm\to0$. More generally when $r/z\to0$ the second line of (18) holds through $|\omega|\le\pi$ by continuation in the disk around $v=0$. In these same ranges of phases define
$$
   F_+(p,\omega)=C_+',\qquad
   F_-(p,\omega)=C_-'\left(J'\frac{B_{c+d}'(r')}{B_c'(r')}-1\right).
$$
Then $|F_\pm|+|\partial_\omega F_\pm|\lesssim h_\pm$ with $h_+=1$, $h_-=\eta$ by (11), (15). Also $F_+(0,0)\asymp1$ is positive and $F_+(p,0)=F_+(0,0)+o(1)$ as $p\to0$. These are local statements, so no division by a potentially zero $B_\pm'$ away from the indicated phases is involved.

### 3.3. Large values of the distinct count parameter

At the boundary with $w\ge w_0$ put
$$
            P_\gamma(x)=x^{e(\gamma)}
                          \prod_{\square\in\gamma}(1-x^{h(\square)})^{-1}
$$
where $h(\square)$ denotes hook length. Uniformly on the torus,
$$
 \begin{aligned}
   B_\pm' &=P_\gamma(x')+O(N^{-100}P_\gamma(x)),\\
   |B_{c+d}'(r')-B_c'(r')|&\lesssim\eta P_\gamma(x).
 \end{aligned}                                                               \tag{19}
$$
The first estimate also holds through two derivatives at real arguments in the scaled log coordinates corresponding to $p,\omega$.

We detail why the large parameter estimates of E, Sections 3–4 suffice for the larger $m$. The reference product in (8) is $\prod_{p\in P,j\ge0}(1+px^j)$, with Schur coefficient $P_\gamma$ by exterior Cauchy and principal specialization. One corner deletion costs at most $(1-x)^{-2}e^{\alpha m}$ in the ratio of these coefficients at real radii, by telescoping hooks in the affected row and column. Thus a power sum term of degree $j$ multiplying that product costs at most $b_*^j P_\gamma(x)$ with $b_*=m(1-x)^{-2}e^{\alpha m}$, by the rim hook rule and refinement to at most $m^j$ corner paths. Here
$$
                 \alpha m=o(w/Y),\qquad b_*\le N^4\exp(o(w/Y)).
$$
In the log quotient the distinct sites of degree one in the auxiliary alphabet lose the letters with $i>0$ or beyond the cap. Their total power sum norm in degree $j$ is at most $CH(e^{-j\beta}+x^{j(c-1)})$. The degree-one multiset sites contribute at most $C^j H e^{-wj}$, and each higher site has $z^{l-j}\le e^{-wj/2}$. The first product in (8) contributes at most $(Ce^\beta/z)^j$. Since $w/Y\ge10^6\log N$, the sum weighted by $b_*^j$ is $O(N^{-500})$. Exponentiation in this weighted norm proves the first bound. On log disks of radius $N^{-10}$ the bounds persist with room to spare. The reference majorant changes by a bounded factor since its log derivative in $\log x$ is $O(m^2+m/\alpha)$. Cauchy's estimate therefore permits the asserted derivatives.

For the change of cap apply the same weight to the log difference of (8). As in [E (13)](../ternary-extras/Extras.md#41-bounds-before-weighting), a site with $hl=j$ costs at most
$$
        C^j d(1+1/\beta) z^{l-j} x^{l(c-1-h)}
           \le C^j d(1+1/\beta)x^c e^{\alpha(1+m)}e^{-w(j-1)}
$$
before weighting, since $\alpha(c-1-h)\ge w$ eventually. This sums after weighting to $d(1+1/\beta)x^c\exp(o(w))=O(\eta)$. Exponentiating and using the first log bound proves the second line of (19). In particular $B_\pm>0$ at real arguments in both ranges.

## 4. A stationary point with the shift included

For $0<r<1$ write
$$
  \mu_\pm=\sum_{t'\in\mathcal A_\pm}\frac{rt'}{1-rt'},\qquad
  \sigma_\pm^2=\sum_{t'\in\mathcal A_\pm}\frac{rt'}{(1-rt')^2}.
$$
We prove that (10) has a stationary point with the specified radii. For fixed other coordinates, $-k\log r+\log W_+$ tends to infinity at either endpoint. Its value at $r=k/(k+1)$ is bounded above by $O(1+\log(k+1)+H)$. Indeed isolate the unit. For $v\ge1$ the shifted letters $x^{v-1}u^i$ other than one obey the logarithmic sum bound of H, Section 4.1. The remaining $u^i/x$ are at most $e^{-\beta i/2}$, giving an additional $O(1/\beta)$ by the logarithmic series.

For $0<\rho_0<9/2$, subtract $\log F_\gamma+m\log(XY)$ from $\log B_+$ to leave $O(m)=o(N)$ uniformly, by (13). Also $k\alpha=o(N)$. With $N\log\rho$ added, the nonmultiset part divided by $N$ therefore has the same limiting function as in [H, Section 4.1](../ternary-hooks/Hook.md#41-the-regular-case),
$$
       s+t-w+\frac{\mathcal I(\rho_0 e^w)}{\rho_0 st},
       \qquad \mathcal I(z)=\int_0^\infty v\log(1+ze^{-v})\,dv.
$$
Its sublevel sets are compact by the argument there. The nonnegative multiset part costs $O(N)$ at the trial point $s=t=1,w=0,r=k/(k+1)$. Thus a sufficiently large fixed box has its minimum in the interior, with the whole $0<r<1$ allowed.

For $\rho_0=0$ we have $k=O(N)$. On a fixed box restrict first to $r\le C_0\rho$, with $C_0$ chosen after the box. Let $H_+=\sum_{t'\in\mathcal A_+}t'\sim XY/(st)$. Then
$$
     \min_r\{-k\log r+\log W_+\}
                 = k+k\log(H_+/k)+o(N).
$$
Use the lower bound $\log W_+\ge rH_+$ and the trial $r=k/H_+$ with error $O(k^2/H_+)=o(N)$. The subtraction for $\log B_+$ works uniformly as above. Passing to $k/N\to l$, discard the extra constant $k+k\log(XY/k)$. The limiting function is $s+t-w+e^w/(st)-l\log(st)$, with compact sublevel sets as in H. Choose the box first, then $C_0$ large enough that the trial fits and $\mu_+\ge rH_+>k$ on its right $r$ face. By (17) this face cannot minimize (10).

At $\rho_0=9/2$, uniformly $\log B_+=o(Nw)$ by (13), (19) and (5). Indeed its absolute value is $O(m\log N+\alpha m^2)$, and $m\log N=o(N)$, $m^2/(NX)=o(1)$. For the other terms use [H, Section 4.2](../ternary-hooks/Hook.md#42-the-boundary-case). With $f_{vi}=w-\alpha v-\beta i$ the uniform lower bound is
$$
  \frac{\Phi}{Nw}\ge s+t-1+\frac1{27st}
               +\frac{\sum_{v+i<c}\log(1+e^{-|f_{vi}|})}{Nw}-o(1).
$$
Here $k\alpha/(Nw)=o(1)$. The first expression is nonnegative and vanishes just at $s=t=1/3$. The additional sum is of order $N$ for bounded $w$ and is $O(K)$ throughout. At $s=t=1/3,r=k/(k+1)$ let $w$ grow sufficiently slowly. Then $\Phi/N\to0$ by the uniform integral estimate there, the trial bound above and (13). Hence at a minimum $w\to\infty$, $s,t\to1/3$.

To exclude $w=N^{4/5}$ differentiate at fixed $s,t,r$. As in H the positive parts of $f_{vi}$ give at least $Nw-\alpha F_N(\beta/\alpha)$ and are homogeneous in $w$. The remainder costs $O(K/w)$ in the derivative. For the shifted letters of energy $e=-\log t'$ the multiset derivative costs at most $w^{-1}\sum_{e>0}e/(\exp(e)-1)=O(H/w)$, by bounding each summand before division by $w$ by $C\exp(-e/2)$. The monomial in (19) contributes $-s e(\gamma)/X$. Each hook length occurs at most $\sqrt{2m}$ times since equal hooks lie in distinct rows and columns, forcing a triangular subdiagram. Hence the derivative from the remaining product costs
$$
    \frac{\sqrt{2m}}w\sum_{h\ge1}\frac{\alpha h}{\exp(\alpha h)-1}
                                  =O(\sqrt m\, U/w)=o(1)
$$
on this face. Consequently, with $\xi=\beta/\alpha$,
$$
     \partial_w\Phi\ge\frac{s}{X}(M+\xi Q-k-F_N(\xi)-e(\gamma))-o(1)>0
$$
by (6), since $k\le a-2N/3$ and $N/X\to\infty$. This gives an interior minimum. In all cases the log coordinates are nonsingular there. In particular
$$
                 k=\mu_++b_+,\qquad b_+=o(T_0)+O(N^{-100}),                    \tag{20}
$$
using (17) or (19) with $b_+$ defined by the log derivative.

## 5. Conditioning and a weighted integral estimate

At the chosen radii give each letter $t'\in\mathcal A_\pm$ an independent occupation $L_{t'}$ of law $(1-rt')(rt')^j$ for $j=0,1,\ldots$. Write $Z_\pm=\sum L_{t'}$ and $P^\pm_j=\Pr(Z_\pm=j)$. Its mean and variance are $\mu_\pm,\sigma_\pm^2$. The sum of letters in either alphabet is comparable with $H$, so $\mu_\pm\gtrsim T_0$. Since $H\to\infty$, if $T_0$ were to tend to zero then $r\to0$ and $\mu_+\to0$, contradicting (20). Hence $T_0\gtrsim1$, $\mu_+\sim k$ and
$$
       T_0\lesssim\sigma_+^2\le\mu_++\mu_+^2,\qquad
                           \sigma_-\asymp\sigma_+=:\sigma.                    \tag{21}
$$
For the last estimate match the unit on both sides. Each nonunit $t'\ne x$ of $\mathcal A_-$ matches $t'/x$ of $\mathcal A_+$, and $\alpha v+\beta i\ge 2\alpha$ for that letter. Hence $1-rt'\le2(1-rt'/x)$, and the variances are comparable. The spare $x$ on the minus side costs at most the unit variance.

### 5.1. Count probabilities

We claim that
$$
        \max_j P_j^\pm\lesssim1/\sigma,\qquad
          P_j^+\asymp1/\sigma\quad\text{for a choice } |j-\mu_+|\le1.        \tag{22}
$$
If $T_0$ stays bounded take $j=k$. Indeed $r\to0$, $\mu_+=k+o(1)$, $k$ is bounded and the generating function of $Z_+$ differs from $\exp(k(t-1))$ by $o(1)$ on the unit circle, by the log series with $\sum(rt')^2=o(1)$. The same estimate bounds $\sigma$ in this case.

Otherwise pass to $T_0\to\infty$. The probabilities are log concave since they are proportional to $r^j h_j[\mathcal A_\pm]$. A log concave mass function on the integers with maximum $p_*$ has variance $O(p_*^{-2})$. Indeed at distance $\lceil4/p_*\rceil$ on each side of a mode the mass is at most $p_*/2$ by monotonicity. Log concavity gives geometric decay by this factor per such interval, bounding the second moment about the mode. This proves the upper bound.

For $Z=Z_+$ independence gives
$$
      \mathbb E(Z-\mu_+)^4\le C(\sigma^2+\sigma^4)
$$
by expansion, since a geometric of variance $v$ has fourth centered moment $v+9v^2$. Hölder gives $\mathbb E|Z-\mu_+|\gtrsim\sigma$. The positive and negative parts have the same expectation. Removing distances up to two and using Cauchy–Schwarz shows each side beyond distance two has probability bounded below by a positive constant. Chebyshev then gives on both sides a point within $C\sigma$ of the mean with mass $\gtrsim1/\sigma$. Log concavity between those points proves the lower estimate for **every** integer within one of $\mu_+$. Thus when (19) applies we can also take $j=k$.

### 5.2. Exponents at the conditioned size

For the plus alphabet let $d_{t'}$ be the vector giving phase $p\cdot d_{t'}$ at the letter. Write $E_{t'}=-\log t'$. The unit has zero phase, and $|d_{t'}|\lesssim E_{t'}$ for all other letters. Indeed in the regular case the two nonzero coordinates are $i/Y,(v-1)/X$ and at the boundary they are $i/Y,\alpha(v-1)+\beta i$, with $\beta/\alpha\to\infty$. The same bound holds on the minus side with $v-1$ replaced by $v$. Put $D_+=\sum d_{t'}L_{t'}$. For the $j$ of (22) we have
$$
           \mathbb E\big[|D_+-\mathbb E D_+|^2\mid Z_+=j\big]=O(K),           \tag{23}
$$
where the mean inside is **unconditional**.

First, the unconditional variance trace is $O(T_0)$ since
$$
    \sum_{t'} E_{t'}^2\frac{rt'}{(1-rt')^2}
            \le C r\sum_{t'}\exp(-E_{t'}/2)=O(T_0).
$$
The same holds for either sign part of each coordinate separately. For bounded $T_0$ this proves (23) by (22). When $T_0\to\infty$ the conditional variance trace at fixed size $j$ is $O(K)$ by [H, Lemma 3](../ternary-hooks/Hook.md#31-conditioning-on-exactly-k-letters). In detail the conditioning weights are products of the letters, and the factor $x^{-j}$ cancels. Different occupations have nonpositive covariance by log concavity. Split each coordinate into its two signs, and use $\Pr(L_{t'}\ge h\mid Z_+=j)\le (t')^h$ by adding units. This gives $O(H)$ from the same geometric sums, sufficient unless $\rho_0=0$. There $j=O(N)$ and the alternative bound $(jt'/H_+)^h$ gives $O(N)$ since $j/H_+=O(\rho)\to0$.

For each nonnegative coordinate part, the conditional mean is nondecreasing in the size by [the coupling in E](../ternary-extras/Extras.md#51-two-elementary-facts). The variance of that conditional mean under the random size is at most the unconditional variance, hence $O(K)$. The probabilities on both sides of $j$ are bounded below as in Section 5.1. If the conditional mean at $j$ exceeds its unconditional value, the same excess persists at every larger size. For a deficit use the smaller sizes. It follows that the displacement is $O(\sqrt K)$. This proves (23).

### 5.3. An integral with a vanishing factor

For either sign, denote by $W_\pm(p,\omega)$ the phased product. Given any fixed $\delta_1>0$, there is $\nu>0$ such that on a fixed small ball in $p$, for $l=1,2$,
$$
 \int_{-\pi}^{\pi}|\omega|^l
       \frac{|W_\pm(p,\omega)|}{W_\pm}\exp(\nu T_0\omega^2)
                     \frac{d\omega}{2\pi}
     \lesssim\frac{\exp(\delta_1 K|p|^2)}{\sigma T_0^{l/2}}.                  \tag{24}
$$
The constants may depend on $\delta_1$. The factor $|\omega|^l$ is useful because an unweighted integral of absolute values can cost an additional $\log(2+\sigma)$.

For a letter with variance $v_{t'}=rt'/(1-rt')^2$ the absolute ratio is
$$
       \big(1+2v_{t'}(1-\cos(\omega+p\cdot d_{t'}))\big)^{-1/2}.
$$
Use $\lceil U\rceil\le v\le\lfloor 2U\rfloor$, $0\le i\le\lfloor1/\beta\rfloor$, inside the cap eventually. Both alphabets have $\asymp H$ such letters of energy bounded above and bounded away from zero. On a fraction $\kappa>0$ of these letters, multiplying the bounds gives
$$
              \exp(-c_3\kappa T_0\omega^2+C_6\kappa T_0 |p|^2).
$$
Indeed the variances there are comparable with $r$ and $1-\cos(\omega+p\cdot d)\ge c_4\omega^2-C_7|p|^2$ on this period. Choose $\kappa$ small enough to spend at most $\delta_1 K|p|^2$ and remove at most a quarter of the total variance. Choose $\nu<c_3\kappa/2$.

If the unit contributes at least one eighth of the original variance, its factor is bounded by $C/(\sigma|\omega|)$ since its other phase is exactly zero. Integrating $|\omega|^{l-1}\exp(-\nu T_0\omega^2)$ proves (24). Otherwise the remaining factors split into two groups each of variance comparable with $\sigma^2$, by accumulating letters since the unit has maximal variance. For a group of variance $v_*$ let $f$ be its product of modulus ratios. We have $\int f^2\,d\omega/(2\pi)\le C/\sqrt{v_*}$. Apply Hölder to the squares with exponents $v_*/v_{t'}$. Bernoulli's inequality bounds the raised integrand by
$$
        (1+2v_*(1-\cos(\omega+p\cdot d_{t'})))^{-1}
$$
whose integral on a period is $O(1/\sqrt{v_*})$. Cauchy–Schwarz between the two groups and $\sup|\omega|^l\exp(-\nu T_0\omega^2)\lesssim T_0^{-l/2}$ finish (24).

## 6. The four integrations in the moderate range

Pass to a subsequence on which $T_0$ stays bounded or tends to infinity, and $r/z\to0$ or $r/z$ stays bounded below. Let $k_+=k$, $k_-=k-1$. For fixed $p$ the normalized integral in the count angle is
$$
 I_\pm(p)=\int_{-\pi}^{\pi} e^{-\mathrm i k_\pm\omega}
          \frac{W_\pm(p,\omega)}{W_\pm}
           \frac{B_\pm(p,\omega)}{B_\pm} F_\pm(p,\omega)
                                      \,\frac{d\omega}{2\pi}.                 \tag{25}
$$
In the minus product always cancel the denominator in $F_-$ before using it outside its local domain. We specify the contour at crossings below.

Let $j$ be chosen as in (22) and let $\chi_j(p)=\mathbb E(\exp(\mathrm i p\cdot D_+)\mid Z_+=j)$. For any sufficiently small fixed $\delta_2>0$ we claim, on a fixed small ball in $p$,
$$
  |I_\pm(p)|\lesssim (h_\pm/\sigma)\exp(\delta_2 K|p|^2),                      \tag{26}
$$
and uniformly for $\sqrt K\,|p|$ bounded,
$$
   I_+(p)=F_+(0,0)\,e^{\mathrm i p\cdot l_+} P_j^+\,\chi_j(p)+o(1/\sigma).       \tag{27}
$$
On the rest of the torus the bounds $h_\pm\exp(o(K))$ suffice.

### 6.1. Crossings

If $r/z\to0$, use the chosen circles directly. Otherwise we are in the regular case, $T_0\gtrsim N$ by $zH\gtrsim N$, and all estimates in (18) hold on fixed small arcs. To avoid poles decrease $\log r$ by at most $N^{-8}$, keeping distance at least $N^{-10}$ from all six crossing log moduli. In this case (25) denotes the integral on the perturbed circle with the original positive normalization, so the inverse power includes the corresponding radial ratio. The full coefficient is given by this perturbed contour by the residue calculation in Section 2. This gives a polynomial bound on the crossings. The ratio from the inverse power is $1+o(1)$ since $k=O(N^2)$, and the real $W_\pm$ can only decrease. The global estimates in (11), (16) give the asserted global bound, also at the perturbed radius by the same absolute majorants.

For $p$ small, outside a fixed small arc $|\omega|\le c_5$ the loss in the strip of Section 5.3 is $\exp(-c_6N)$ by choosing the $p$ ball sufficiently small. This holds also on the two radial segments at $\pm c_5$ because the parameters in that strip are comparable to the unperturbed ones. There are no crossing poles on the intervening central sector, since the arguments of all three monomials $y\tau/z$ stay close to zero. Deform just that arc back to the original radius. The errors are bounded by $h_\pm\exp(-c_7N)$, including the factor for the cap change. We may therefore work on the central arc at the exact stationary radii in this case. In the case $r/z\to0$ take the whole period as the arc.

### 6.2. Freezing the factors that depend on the count

First suppose $T_0\to\infty$. Take integers
$$
              t_+=k-j,\qquad t_-=\text{a nearest integer to } b_- .
$$
By (20) and (22), $|t_\pm-b_\pm|\le1$. In (25) replace $F_\pm(p,\omega)$ by $F_\pm(p,0)$ and $B_\pm(p,\omega)$ by $B_\pm(p,0)e^{\mathrm i t_\pm\omega}$. Write $a_N=o(T_0)$, $a_N\ge0$, for a uniform bound on the error coefficient in (18). The absolute cost in the normalized product of these two factors is at most
$$
 C h_\pm e^{C m|p|^2}
      (|\omega|+a_N |p||\omega|+a_N\omega^2)
      \exp\big(a_N(|p||\omega|+\omega^2)\big).
$$
This follows by separating the purely imaginary rounding term and using the derivative bound on $F_\pm$. The last exponential is at most $\exp(\nu T_0\omega^2+o(K)|p|^2)$ by $T_0=O(K)$. Apply (24) with $\delta_1<\delta_2/4$. Since $m=o(K)$, the integrated error is bounded by
$$
    \frac{C h_\pm}{\sigma} e^{\delta_2 K|p|^2/2}
       \left(T_0^{-1/2}+\frac{a_N}{T_0}(1+\sqrt{T_0}|p|)\right).              \tag{28}
$$
It is $o(h_\pm/\sigma)$ on bounded scaled sets. Elsewhere the remaining half of the exponent in (26) absorbs the linear factor since $T_0=O(K)$. When the arc was restricted, extend the frozen integral to a period by the same strip loss. The integral of the remaining multiset factor is exactly
$$
     P^\pm_{k_\pm-t_\pm}\,
          \mathbb E\left[\exp\left(\mathrm i p\cdot
                   \sum_{t'}d_{t'} L_{t'}\right)\ \middle|\ Z_\pm=k_\pm-t_\pm\right]
$$
with a negative index interpreted as zero. Its modulus is at most $C/\sigma$ by (22). This proves (26). For the gain the size is precisely $j$, and the first line of (18) and $m=o(K)$ give (27).

If $T_0$ is bounded, $\sigma\asymp1$, $r/z\lesssim T_0/N\to0$ and $j=k$. Use (18) on the entire period with $b_\pm=o(1)$ and $F_+=1+o(1)$, $F_-=O(\eta)$. Taking $t_+=0$ gives (26) and (27) directly. Thus no branch needs an unweighted absolute integral estimate with a logarithm.

### 6.3. Positivity

Set
$$
       \mathcal D=\Delta x^{-(M-k)}u^{-Q}z^{-N}r^{-k}V_c W_+ B_+ J_0 .
$$
All factors are evaluated at positive radii. Take $\delta_2<c_1/2$ in (12), (26). Equations (9), (11), (12), (17), (26) then give
$$
      |D|\lesssim\frac{\mathcal D}{\sigma K^{3/2}}\,
                \eta\,r x^{-k}\frac{W_- B_-}{W_+ B_+}
                       =o\left(\frac{\mathcal D}{\sigma K^{3/2}}\right).       \tag{29}
$$
Outside the fixed small ball in $p$, (12) absorbs $\exp(o(K))$ and any polynomial. Between $K^{-2/5}$ and that fixed radius use the Gaussian bound with exponent $-(c_1-\delta_2)K|p|^2$ to absorb the polynomial cost of $\Delta'/\Delta$.

For the gain, stationarity of (10) makes the linear phase of the inverse monomial in $z,u,x$ cancel the sum of the linear phases of $V_c$, $B_+(p,0)$ and $p\cdot\mathbb E D_+$. This uses the derivative at fixed $r$ throughout. Let $\zeta$ have the law of $(D_+-\mathbb E D_+)/\sqrt K$ conditional on $Z_+=j$. Then
$$
  \frac{G K^{3/2}}{\mathcal D P_j^+}
     =\frac{F_+(0,0)}{(2\pi)^{3/2}\sqrt{\det\Sigma}}\,
        \mathbb E\exp\left(-\tfrac12\zeta^{\mathsf T}\Sigma^{-1}\zeta\right)
       +o(1).                                                                 \tag{30}
$$
Indeed on bounded sets of $v=\sqrt K\,p$ use (27) and Taylor expansion of the centered $V_c'/V_c$, whose log error is $O(|v|^3/\sqrt K)$ by (12). The remaining characteristic function belongs to $\zeta$. Bounds (12), (22), (26) allow truncation and extension of the Gaussian integral as in [H (22)](../ternary-hooks/Hook.md#8-a-positive-average-of-gaussian-values). Fourier integration against the conditional law gives (30). By (23) this expectation is bounded below by a positive constant using Jensen. Thus (29)–(30) prove (7) in the moderate range.

## 7. The boundary at large parameter

Suppose $w>w_0$. The circle is free of crossings and $C_\pm'=1+O(e^{-w})$. By (19), replacing $C_+'B_+'$ by $P_\gamma(x')$ costs $O(N^{-100}P_\gamma(x))$ uniformly. Use (11) and the second bound in (19) for the loss. With $\mathcal D$ as above these two errors after integration, namely the change of the gain and the entire loss, are bounded respectively by
$$
  O\left(\frac{\mathcal D}{\Delta J_0}N^{-100}\right),
       \qquad O\left(\frac{\mathcal D}{\Delta J_0}\eta\, r x^{-k}\right).
$$
Here $B_+\sim P_\gamma(x)$ and $W_-/W_+\le\exp(O(\eta))$. Both bounds are negligible compared with $\mathcal D/(\sigma K\sqrt{K+m})$ by (11), (21) and the explicit scales of Section 2.1. In particular $J_0^{-1}=K$, $\Delta^{-1}=O(U)$ and $\sigma=O(N^2)$ in this range.

Take the $r$ coefficient in the principal term exactly. This gives $P_k^+\chi_k(p)$ with positive normalization $W_+ r^{-k}$, and (22)–(23) hold at $j=k$. Set
$$
 V_*=\sum_{\square\in\gamma}
       \frac{(\alpha h(\square))^2\exp(-\alpha h(\square))}
            {(1-\exp(-\alpha h(\square)))^2},\quad
 W_*=K+V_*,\qquad A_*=\operatorname{diag}(\sqrt K,\sqrt K,\sqrt{W_*}).
$$
By [F, Section 9.2](../ternary-edge/Edge.md#92-the-hook-fluctuations-and-the-integral) the normalized hook product on $|p|\le K^{-2/5}$ is bounded in modulus by $C\exp(-c_8 V_* p_3^2)$. Indeed hooks with $\alpha h>30\log N$ contribute $o(1)$ to $V_*$, and the others have $|\alpha h p_3|=o(1)$ there. The same split bounds the third derivative of the logarithm in $p_3$ by $O((1+\log N)V_*+1)$. The monomial gives only linear phase. Thus for $A_*p$ bounded the centered product of $V_c$ and $P_\gamma$ has Gaussian approximation with covariance
$$
        \Sigma_*=A_*^{-1}\big(K\Sigma+\operatorname{diag}(0,0,V_*)\big)A_*^{-1},
$$
whose eigenvalues lie between fixed positive constants. The linear phases still cancel up to $o(1)$ by the derivative assertion of (19). Outside the small ball use $|P_\gamma(x')|\le P_\gamma(x)$ and (12).

Now use (30) with $K^{3/2}$ replaced by $K\sqrt{W_*}$, $F_+(0,0)$ by one, $j$ by $k$, $\Sigma$ by $\Sigma_*$ and the conditional vector by $A_*^{-1}(D_+-\mathbb E D_+)$. The change in normalization from $B_+$ is $1+o(1)$. The conditional second moment is bounded by (23) since $W_*\ge K$. The same positive lower bound follows. Since $W_*\le K+m$, the two errors are negligible. This proves (7) in the last range. A failing comparison would require a step with $D\ge G$, which contradicts (7). Theorem 1 follows. $\square$

## 8. A family beyond the square root

Take $a\to\infty$, $l=\lfloor\log a\rfloor$, and put
$$
 \begin{gathered}
  b=a+\lfloor a/l^{1/6}\rfloor,\quad N=\lfloor a/l^{1/3}\rfloor,\quad
               M=\lfloor a^2/l\rfloor,\quad Q=3a,\\
  s=\lfloor\sqrt{N/l}\rfloor,\quad m=s^2,\quad L=N+m,\\
  \lambda=(A,M+1,Q+1,(s+1)^s,1^{L-3-s}),\qquad |\lambda|=ab.
 \end{gathered}
$$
These are legal partitions eventually. Here $\rho\to1/3$, $X\sim a/l^{2/3}$, $Y\sim3l^{1/3}$ and $a/N=O(Y)$. We have $m=o(N)$ but $m/\sqrt{L_*}\to\infty$ and $(b-L)/a\to1$. The stronger estimate (3) applies since $Bq/L^3\to3$. In fact (7) gives $T>S$ eventually. Both the fourth row and the number of rows longer than one below the third tend to infinity. The example illustrates the difference from E and F at base one. It does not assert that these are the only project arguments applicable to this family.

### 8.1. An example at the critical product

For integers $h\to\infty$ let $t=2^h$ and consider the triangle $E=\{(v,i)\in\mathbb Z_{\ge0}^2:v+ti\le th\}$. Put
$$
 \begin{gathered}
       N=|E|,\qquad M_0=\sum_E v,\qquad Q=\sum_E i,\qquad
                a=2N,\quad b=a+\lfloor N/\sqrt h\rfloor,\\
       m=\lfloor N/h^4\rfloor,\qquad L=N+m,\qquad
       M=M_0+\binom m2+2a,\\
       \lambda=(A,M+1,Q+1,m+1,1^{L-4}),\qquad |\lambda|=ab.
 \end{gathered}
$$
Summing the $1+t(h-i)$ entries in each row gives $N\sim th^2/2$, $M_0\sim t^2h^3/6$ and $Q\sim th^3/6$. In particular $M\sim M_0$, $X\sim th/3$, $Y\sim h/3$, $\rho\to9/2$ and $Bq/L^3\to2/9$. These are legal partitions eventually and $(b-L)/a\to1/2$. The cost $e(\gamma)=\binom m2$ satisfies $e(\gamma)/a\to\infty$. For every slope $\xi$ the same set $E$ gives $F_N(\xi)\le M_0+\xi Q$, so (6) holds with room at least $a$. The hypotheses (4)–(5) hold because $\log N\asymp h$ and $mY^2\log(N)/N\to0$. Again (7) gives strict comparison eventually. This family uses the extra range of (2) since $m(\log a)^5/a\to\infty$.
