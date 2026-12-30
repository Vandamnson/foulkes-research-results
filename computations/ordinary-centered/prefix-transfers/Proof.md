# Two transferred degrees and a bound from the first rows

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

We propose sufficient conditions for the ordinary Foulkes comparison
$$
                   [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
$$
at $\lambda\vdash ab$. A simplified condition in Section 5 depends on the total area below the first row and the height. The more precise version counts repeated and distinct large degrees separately by the partial sums of the rows. The [companion argument](Area.md) gives an all-height conclusion if $0<\lambda_2-a\le2^{-36}a$ and $d\le a^2/10000$, as well as an alternative using only the first $\lfloor a/238\rfloor+1$ entries of the tail. The unrestricted conjecture remains open here.

We use the [fixed-tail comparison](../singleton-angles/Proof.md) (FA), [Veronese transfers](../veronese-transfer/Comparison.md) (V) and [moving equal degrees](../degree-shift/Comparison.md) (DS). The placement argument applies to a whole translation kernel, even when its separate coefficients do not satisfy the translation equations. It does not require a bound on the height for lifting the linear-site filtration.

## 1. A criterion using prefixes

Use the tail notation of FA. Let $b>a$, $\mu=(\lambda_2,\ldots)$,
$1\le h=\ell(\mu)\le a-1$, $M=\mu_1=a+D_0>a$, $d=|\mu|$,
$G=\min(b,M)-a$ and $A=h-G+1$. Write $S_v=\mu_1+\cdots+\mu_v$ with zero padding. Define for integral $w\ge1$
$$
 B(w)=\max\{s\ge0:a+1+sw\le S_{s+1}\},\qquad
 F(w)=\max\{s\ge0:a+1+sw+\tbinom{s}{2}\le S_{s+1}\}.
$$
The $s$ here are integers and may exceed $h-1$. In a nonzero input after separating a donor of degree $i\ge a+1$, these bound, respectively, the number of other positions of degree at least $w$ and the number of **distinct** such degrees. This is horizontal Pieri applied first to the selected factors and then containment in $\mu$.

Choose integers $c,D,e,f$ satisfying
$$
 1\le c<e\le f,\qquad 1\le D,\qquad e\ge D_0,\qquad f\le a+1-D,
 \qquad d+M\le ac,
$$
$$
                 A-f\ge\max(c,B(e)).
$$
Put
$$
 x_0=A+1-f,\quad E=F(x_0),\quad
 Q=F(a+2-D),\quad \chi=\mathbf 1_{x_0\le f},
 \qquad e_s=\max(e,s+B(a+2-s)).
$$

**Theorem (proposed).** The ordinary Foulkes comparison holds if
$$
 \sum_{s=Q+1}^{D}(f-e_s+1-E-\chi)_+
                         \ge D(E+1+\chi).                              \tag{1}
$$

An easier sufficient test replaces each $e_s$ on the left by
$\max(e,D+B(a+2-D))$. The criterion only counts the candidate degrees that could actually obstruct the comparison. The use of $B(e)$ can restrict attention to old positions in the interval of the new degree.

## 2. The map on actual positive-site kernels

Take the staircase of FA, $(n,i)=(a+j_0,a+G-j_0)$, $0\le j_0<G$, with $N=n+1$, $\delta=i-N$ and $H=M-i$. Write
$$
          \mathcal P(n,i)=[s_{(ni-d,\mu)}]h_n[h_i],\qquad
          C=\mathcal P(n,i)-\mathcal P(n,i-1),\quad
          K=\mathcal P(N,i-1)-\mathcal P(n,i-1).
$$
We have $\delta\ge1-G$, $H\le D_0-1$. Use FA, equation (5), for the cap and site increments, with this $c$. For the site increment use DS Sections 3 and 3.1 with $d+M\le ac$ and $n\ge a$. Indeed a residual type $\eta$ after a high list $\beta$ satisfies
$$
  |\eta|+\eta_1\le d-|\beta|+M\le(n-\ell(\beta))c,
$$
so the equality for the positive-site kernel is valid. All intermediate first rows are legal. No resolution for the ideal of singleton brackets is used.

Explicitly, put $V_i=\operatorname{Sym}^i V$ on a letter space of dimension $h$, $W_\alpha=\bigotimes_v\operatorname{Sym}^{n_v(\alpha)}V_v$ for a list with $n_v(\alpha)$ occurrences of $v$, and $[W]_\mu$ for the multiplicity of $\mathbf S_\mu V$ in $W$. Juxtaposition denotes tensor product. We have
$$
 \begin{aligned}
 C&\le\sum_{\alpha,q}[V_i W_\alpha L_q]_\mu,
     &1+\ell(\alpha)+q\le n,\qquad &c<v\le i\quad (v\in\alpha),\\
 K&=\sum_\beta[W_\beta L_{N-\ell(\beta)}]_\mu,
     &\ell(\beta)\le N,\qquad &c<v\le i-1\quad(v\in\beta).
 \end{aligned}
$$
The profiles are multisets. Counts are denoted by $\ell$ and sums by $|\cdot|$. The upper bound separates one prescribed site at the cap, then takes the largest number of occupied sites followed by the largest sum of high degrees. The equality follows by splitting the positive-site character by high degrees and applying the translation-kernel formula at each residual type.

Fix a contributing input $V_i W_\alpha L_q$ of occupied count
$j=1+\ell(\alpha)+q\le n$. Here $L_q$ is the simultaneous translation kernel on $q$ positive sites through degree $c$ with constant results discarded, and $\alpha$ consists of high degrees above $c$. On each profile let $k$ count singletons and $\ell=j-k$ count the other positions including the donor. Then $j\ge h$ and $\ell\ge h-1$ by Pieri after grouping the singletons as $V_k$.

For each integer $1\le s\le D$ set $u=i-s$, excluding choices with $u+1\in\alpha$. Let $\Delta$ be the number of old positions above $u$ and $\alpha'$ the list obtained by lowering those by one. We have $\Delta\le B(a+2-s)$ and $u\ge a+1-D\ge f>c$. Above $u$ every changed position ends at least $u+1$, so this relabelling keeps distinct old degrees distinct.

Choose an integer $y\in[e_s,f]$ and set
$$
 z=N-j-1\ge0,\qquad x=i-z-y=j+\delta+1-y,
 \qquad X=x+\Delta.
$$
Exclude $X\in\alpha'$ and $X=y$. Then $x\ge x_0>c$ by $j\ge h$, $X\le i-y+\Delta\le i-s=u$, and $c<y\le u$. Put $\beta=\alpha'\sqcup\{X,y\}$.

First create $z$ singleton brackets and a single high bracket of degree $y$ from $V_i$ by $Z_1^z Z_y$ of V Section 1, leaving $V_x$. An equal old high degree $y$ is allowed. The high factors are spectators to the low translations, and the inserted singletons are inert. Thus these operations act on the whole positive-site kernel. Next transfer one letter from each old high position above $u$ into the separate $V_x$, obtaining $V_X$. This common operation is injective by the two-position strings since every donating position ends above $u$ while the receiver ends at most $u$. The transfers commute and respect equal-degree symmetries. Insert the separate $X$ into the high list without any merging. The target is exactly
$$
 W_\beta L_{q+z}= W_\beta L_{N-\ell(\beta)}
$$
at cap $i-1$, since $u\le i-1$. The only possible merging in the construction is at $y$.

## 3. All values of the inserted degree in a group are independent

Fix $(\beta,s,X)$. Remove $X$ and increase by one all entries above $u$, obtaining a common list $\Gamma=\alpha\sqcup\{y\}$. This also recovers $\Delta$ and $x$. The final common transfer into $x$ can therefore be omitted in proving independence. A value of $y$ determines $j$ from $x+y=j+\delta+1$, then $\alpha,q,z$, so there is at most one input per value.

For a relation among these maps project in the **ambient bracket space** to a fixed count $t$ of singletons and a fixed low nonlinear profile. This does not require that the separate profile coefficients lie in the low kernels. In the input for $y$ the only possible singleton count is $k_y=t-z$, and
$$
    x-k_y=i-t-y=\ell+1+\delta-y\ge A-f\ge B(e).
$$
In this calculation discard impossible or zero input projections. Let $\Gamma_I$ be the sublist of $\Gamma$ in $I=[e,f]$. Act on singleton and $\Gamma_I$ brackets only. The other high degrees and the low nonlinear profile are common spectators. The active target profile is $\theta=(1^t)\sqcup\Gamma_I$ with separate donor degree $x$. For a candidate $y$ the active source has
$$
                \theta_y=(1^{k_y})\sqcup(\Gamma_I\setminus\{y\})
$$
with donor degree $i$. Since $\ell(\Gamma_I)-1\le B(e)$, each active source has at most $x$ brackets. The minimum donor hypothesis of V Theorem 2 is satisfied.

For clarity, use the primitive decomposition in V Section 3.3, equation (7), on these active profiles at fixed total active degree $d'=x+|\theta|$. A source summand for a subprofile $\gamma\subseteq\theta_y$ maps by a nonzero scalar to the corresponding target summand, since the transfer operators commute. These target summands are independent for the subprofiles in the sources. If $\gamma$ also occurs for a distinct $y'$, its multiplicity at level $y'$ is strictly smaller than in $\theta_y$. Consequently
$$
                  d'-|\gamma|\ge i+y'\ge i+D_0>M .
$$
The primitive coefficient $B_\gamma$ of V is a quotient of
$V_{d'-|\gamma|}W_\gamma$. Its tensor product with the spectators has zero $\mu$-multiplicity by Pieri and containment. Thus **on type $\mu$ every nonzero primitive summand occurs in at most one column**. This proves joint injectivity. The argument also accounts for repeated occurrences of $y$ among the old positions, since $Z_y$ uses symmetric multiplication.

The projection to all counts and profiles is faithful on the ambient space, so the joint injection holds on the original kernels.

## 4. Counting and conclusion

A fixed input loses at most $Q$ choices of $s$ by the exclusion at $u+1$. At a permitted $s$ it loses at most $E$ integers $y$ from collisions of $X$ with an old degree, since $X\ge x_0$, the old shift cannot increase a degree, and $X$ changes by one at each choice. It loses at most $\chi$ more from $X=y$. The lower bound $(f-e_s+1-E-\chi)_+$ decreases weakly in $s$, so deleting the first $Q$ terms gives the left side of (1) as a lower bound.

For a fixed output $\beta$ that occurs, at most $E+1+\chi$ distinct levels are at least $x_0$. Indeed any one presentation has at most $E$ such distinct old levels, the new $X$, and possibly $y$. This bounds all possible $X$ in all presentations. Hence at most $D(E+1+\chi)$ groups charge this output. Each group is jointly injective and the count in (1) suffices. This compares the two increments at every step. Thus $\mathcal P(n,i)\le\mathcal P(n+1,i-1)$. Telescoping and FA, Section 1, give
$$
         \mathcal P(a,b)=\mathcal P(a,a+G)
                 \le\mathcal P(a+G,a)\le\mathcal P(b,a).
$$
This proves the theorem. $\square$

## 5. Simpler conditions

For an integer $p\ge1$ suppose
$$
 A\ge9p,\qquad A-D_0+1\ge6p,\qquad d+M\le3pa,\qquad
 S_{p+1}<a+1+p(3p+1).                                               \tag{2}
$$
Then take $c=3p$, $D=2p$, $e=\max(3p+1,D_0)$ and $f=A-3p$. The prefix gives $B(3p+1)\le p-1$, since the successive differences of $S_{s+1}-a-1-s(3p+1)$ are nonincreasing and it starts nonnegative. Thus $Q,E\le p-1$, $e_s=e$, and $f-e+1\ge3p$. The two sides of (1) are bounded below and above respectively by $(p+1)2p$ and $2p(p+1)$.

A pure area version takes $p=\lceil\sqrt{(d-a-1)/3}\rceil\ge1$ and requires only the first two inequalities of (2). Indeed $d\le a+1+3p^2$ gives the prefix and
$$
 d+M\le3a+3p^2-6p+1\le3pa
$$
using $D_0\le A-6p+1\le a-6p$ and $a\ge9p+1$. At $p=1$ the bound on the left is $3a-2$. In fact $p=1$ in the pure area version forces $d\le a+4$, incompatible with $h\ge9$ and $M>a$.

A version **without an area condition** takes
$$
 A\ge9p+6,\qquad A-D_0+1\ge6p+3,\qquad
 S_{p+1}<a+1+p(3p+1).                                                \tag{3}
$$
Now take $c=3p+3$, $D=2p$, $e=\max(c+1,D_0)$ and $f=A-c$. The same counting works. The prefix gives $\mu_{p+1}\le3p$ by averaging the $p$ entries after $M$, hence
$d\le a+3ph-2p$ and $d+M\le(3p+3)a$. This permits tails with $d$ of order $ah/3$ even when $h$ is close to $a$, for example if $D_0\le p$ and $\mu_2\le3p$.

For instance let $a=600,\ b=607,\ \mu=(680^{10},10^{495})$. Then $h=505,\ G=7,\ A=499,\ D_0=80$ and $d=11750$. Taking $p=50$ in (2) gives $S_{51}=7210<8151$. In this example the prefix test applies even though the largest old levels allowed by the two-factor bound need not fit the final cap.

## 6. Original increments when old levels already fit

For the remainder use the original increments of DS, Section 3.1,
$$
 C_i=\mathcal P(a,i)-\mathcal P(a,i-1),\qquad K_i=\mathcal P(i,a)-\mathcal P(i-1,a),
 \qquad a<i\le\min(b,M).
$$
The high-low formulas hold under $d+M\le ac$. This avoids any subtraction of $G$ from the height. As before $j\ge h$ and $\ell=j-k\ge h-1$. Each old degree is at most $M+\mu_2-i\le\mu_2+D_0-1$ by the two-factor Pieri bound.

### 6.1. One new high degree

Suppose $c=h-1\ge1$, $d+M\le ac$, and $\mu_2+D_0\le h$. Then the high profile $\alpha$ of every contributing input is empty. Put $x=j\ge h=c+1$. Create $i-j$ singletons by $Z_1^{i-j}$ and place the residual $V_j$ as the sole high degree. Since $j\le a$ and $j-k=\ell\ge h-1$, the strings give injectivity on all profiles. Distinct $j$ give distinct high degrees, and the maps act on the actual kernels. Thus $C_i\le K_i$ at every step.

For $h\ge9$ and $D_0\ge2$ the single inequality $\mu_2+D_0\le h$ suffices. Indeed
$$
 a(h-1)-d-M\ge a(h-1)-2(a+D_0)-(h-1)(h-D_0)
                   =(h-3)(a-h+D_0-2)-6\ge0.
$$

### 6.2. Two new high degrees

Assume $\mu_2+D_0\le a+1$ so all old high positions already fit the final cap $a$. Choose $1\le c<e\le f$ with $d+M\le ac$, $e\ge D_0$ and
$$
 h-f\ge\max(c,B(e)),\qquad
 f-e+1\ge2F(h+1-f)+1+2\mathbf1_{h+1-f\le f}.                       \tag{4}
$$
Use $z=i-j-1\ge0$, $x=j+1-y$, $e\le y\le f$. There are no shifts. The other conditions are $x\notin\alpha$ and $x\ne y$. We have $c<x,y\le a$ and $x-k=\ell+1-y\ge h-f$. The proof in Section 3 works at fixed $(\beta,x)$, now with $t=k+z$ and $i$ output sites. The count has one possible threshold choice, and (4) is exactly the resulting comparison by Section 4.

For instance let $p\ge1$. It suffices that
$$
 \mu_2+D_0\le a+1,\quad d+M\le2pa,\quad
 S_{p+1}<a+1+p(2p+1),\qquad h\ge6p+1,\quad h-D_0\ge4p.
$$
Take $c=2p$, $e=\max(2p+1,D_0)$, $f=h-2p$. The prefix gives $B(e),F(2p+1)\le p-1$, and $f-e+1\ge2p+1$. Alternatively omit $d+M\le2pa$, require $h\ge6p+7$ and $h-D_0\ge4p+3$, and take $c=2p+3$, $e=\max(c+1,D_0)$, $f=h-c$. The same argument works since $\mu_{p+1}\le2p$ gives $d+M\le (2p+3)a$.
