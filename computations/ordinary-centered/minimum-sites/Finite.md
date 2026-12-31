# Free low-degree sites under a finite upper cap

Research draft developed with OpenAI Codex, for review in characteristic zero. Use
$P_t=\bigoplus_{j=1}^t V_j$, where $V_j=\operatorname{Sym}^j V$,
and $K=\prod_{x\in V}(1-x)$. Let
$$
 G_{r,c}=K h_r[P_c],\qquad d=|\mu|,\quad m=\mu_1 .
$$
Fix $1\le t<c$ and $r\ge2$. Let $W^{(c)}_{p,t+1}$ be the image of
simultaneous translation invariants on $p$ symmetric sites of cap $c$
on deleting every monomial with at least one site of degree at most $t$.
The inputs allow constant sites. Omitting the cap gives $W_{p,t+1}$
of [the minimum-degree splitting](Decomposition.md). In degree above $p(t+1)$
this unrestricted space is the entire derivative kernel on the
minimum-degree quotient. The finite-cap image need not be the entire
kernel on the doubly truncated space.

## 1. A simultaneous bound

Assume $d+m\le(r-1)c+1$. With $[l]$ denoting homogeneous degree $l$,
$$
 [s_\mu]G_{r,c}\ \ge\
 \sum_{\substack{p+q=r,\ p\ge2\\q\le l\le qt,\ d-l+m\le pc}}
 [s_\mu]\left(h_q[P_t]_{[l]} W^{(c)}_{p,t+1}\right).             \tag{1}
$$
This includes every one-low-site contribution. At $q=0$ the sole
possible $l$ is zero. Only degree $d-l$ of the high factor contributes.

Indeed in this range $[s_\mu]G_{r,c}$ counts the derivative kernel
on $r$ positive sites by [Adding sites, §§2–3](../polarized-quotient/Comparison.md).
Here a linear site differentiates to zero. Choose a fixed multiset
of $q$ low degrees with sum $l$, giving a product of symmetric powers
$B=\bigotimes_{j=1}^t\operatorname{Sym}^{m_j} V_j$.
Choose a highest copy of tail type $\alpha$ of degree $d-l$
in the high image, lifting it equivariantly to translation invariants
on $p$ sites of cap $c$. After homogenizing with initial letter $x$,
this lift is the top $x$-weight part of a representation of type
$(R,\alpha)$, with $R=pc-d+l$. The chosen copies can be lifted
independently by semisimplicity.

Enlarge $B$ to the same functor on $(x,V)$. Every type $\beta$
of $B$ couples to $(R,\alpha)$ with multiplicity
$c^\mu_{\alpha,\beta}$ at type $(R,\mu)$ since $R\ge m$ and
the skew diagram lies entirely below the first row. Projection to
$x$-free low sites identifies the resulting highest space with the
desired product multiplicity. To verify injectivity take a component
of largest $x$ degree in the high block. All operators raising into
$x$ in that block annihilate it since raising in the low block
cannot increase that degree. In type $(R,\alpha)$ this forces
$x$ degree $R$, using the entire available $x$ degree. Equality of
dimensions follows from the indicated Littlewood–Richardson rule.

Multiply each low site of prescribed degree $j$ by $x^{c-j}$,
symmetrize all sites, set $x=1$ and delete constant sites. More
precisely, set every monomial containing any constant site to zero.
These operations preserve the highest or projected translation
conditions as appropriate. Each output has at most $p$ high sites.
In the part with exactly $p$ high sites read the maximal total
degree of the remaining low sites. At degree $l$ this recovers
the original product after projection on the high block, up to
a nonzero scalar. Every other term at the same high count has
smaller low degree. Distinct low profiles at fixed $l$ have
disjoint leading terms. Ordering first by $p$, then by $l$,
proves simultaneous independence and hence (1).

## 2. Variants and the size of the loss

If the low profile contains $s$ singletons, one may first couple
only the nonsingleton low sites to the high block at intermediate
type $\eta$ and afterwards multiply by $h_s[V_1]$ in the positive
quotient. Here $R=pc-d+l$ is unchanged and it suffices that
$R\ge\eta_1$. The singleton generators have zero derivative in the
positive quotient and are disjoint from all other leading factors.
The same triangular argument works simultaneously for all profiles.
In particular if $q=s$ the slack test is automatic, since a high
input of label $\alpha$ has $\alpha_1\le R$.

A uniform variant in (1) keeps every profile for each $p,q$ and
replaces $W^{(c)}_{p,t+1}$ by
$$
 W^{(c')}_{p,t+1},\qquad c'=c-\left\lceil\frac{qt}{p}\right\rceil.
$$
Interpret the factor as zero if $c'<t+1$. Indeed this is a subspace
of the original high image. For any contributing $\alpha$ one has
$d-l+\alpha_1\le pc'$ by homogenization, and $m\le\alpha_1+l$
by Pieri. Thus $d-l+m\le pc'+qt\le pc$. One may sharpen this
choice by replacing $qt$ with $l-s$ in the singleton variant.

Write $I_{p,c}$ for the space of simultaneous translation invariants
on $p$ sites of cap $c$ allowing constant sites. For any $C\ge0$,
$$
 0\preceq W_{p,t+1}-W^{(C)}_{p,t+1}
 \preceq I_{p,\infty}-I_{p,C}
 \preceq \sum_{j>C} V_j\otimes I_{p-1,j}.                         \tag{2}
$$
The first two bounds follow from taking images of nested spaces.
For the last, filter unrestricted invariants by their maximum site
degree $j$. Extract degree exactly $j$ at a fixed site. Its kernel
is the preceding filtration step by symmetry. Its image has
translation-invariant coefficients in the other sites since the
derivative at the extracted site cannot contribute to degree $j$.
This gives (2). In particular $W^{(C)}_{p,t+1}$ agrees with $W_{p,t+1}$
in every label $\alpha$ with $\alpha_1\le C$, by Pieri. For a fully
unrestricted right side one may further replace $I_{p-1,j}$ by
$I_{p-1,\infty}$.

The weaker condition $d_H+\alpha_1\le pC$ at high degree $d_H$
does not suffice. On three scalar sites take $t=2$, $C=8$ and
$d_H=\alpha_1=11$. Thus $d_H>3(t+1)$ and
$d_H+\alpha_1=22<24=pC$. Put $z_i=3x_i-\sum_h x_h$.
The unrestricted invariant $(\sum_i z_i^2)^4 z_1z_2z_3$ has
coefficient $435456$ on $x_1^5x_2^3x_3^3$, so the unrestricted
image is nonzero. But the capped input multiplicity is
$[s_{(13,11)}]h_3[h_8]=12-12=0$ by binary Weyl extraction.
Thus the capped image vanishes. A finite-cap result using the
unrestricted image needs an additional argument or a loss term.

## 3. An alternative bound using finite cohomology

Here put $k=t+1$, $H_{u,c}=\bigoplus_{j=u}^c V_j$, and let $E,D$ be
the characters of [Decomposition.md](Decomposition.md). Define
$$
 B_{p,k,c}=K h_p[H_{k,c}]-E_{p,k}.
$$
Expansion by the minimum degree as in (4) of that note gives the
exact identity
$$
 G_{r,c}
 =\sum_{u=1}^{t}\sum_{i=2}^r h_{r-i}[P_{u-1}]D_{i,u}
           +\sum_{p+q=r} h_q[P_t] B_{p,k,c}.                     \tag{3}
$$
Indeed $B_{p,u,c}=D_{p,u}+\sum_{j=0}^p h_{p-j}[V_u]B_{j,u+1,c}$
by subtraction of (1) in that note at two successive thresholds.
Here $B_{0,u,c}=D_{0,u}=D_{1,u}=0$, and $B_{r,1,c}=G_{r,c}$ for
$r\ge2$. The first sum in (3) is positive. The second sum need not
be positive term by term.

For $p\ge1$ let
$$
 A_j=\Lambda^j(\operatorname{Sym}^{k-1}(\mathbb C\oplus V))
      \otimes\operatorname{Sym}^{p-j}
                   (\operatorname{Sym}^{c}(\mathbb C\oplus V)),\qquad
 0\le j\le p.
$$
The cohomology uses the operators raising into the initial coordinate,
as in [Decomposition.md](Decomposition.md). There is a bound
$$
 B_{p,k,c}\ \succeq\ W^{(c)}_{p,k}
     -\sum_{j=0}^{p-1}\sum_{\substack{u\ge1\\u\ \mathrm{odd}}}
                                H^{j+u}(A_j).                    \tag{4}
$$
In particular $[s_\alpha]B_{p,k,c}\ge[s_\alpha]W^{(c)}_{p,k}$
without any loss if
$$
 |\alpha|+\alpha_{j+1}\le (p-j)c+jk+1
     \quad(0\le j<p,\ j+1\le\ell(\alpha)).                       \tag{5}
$$
When using (4) in (3), retain losses from every residual term for
which they have not been excluded. A favorable condition on just
one term does not suffice to discard the other terms.

For the proof, the $A_j$ are the Koszul resolution of
$Z_0=\operatorname{Sym}^p H_{k,c}$ obtained by removing the sites
below degree $k$. Thus $Z_p=A_p$ and
$0\to Z_{j+1}\to A_j\to Z_j\to0$ are exact for $j<p$.
Write $U_j^v$ for the image of $H^v(A_j)\to H^v(Z_j)$,
so $U_0^0=W^{(c)}_{p,k}$. By the long exact sequences
$$
 \operatorname{ch} H^v(Z_j)=
 U_j^v+\operatorname{ch} H^{v+1}(Z_{j+1})
                          -\operatorname{ch} H^{v+1}(A_j)+U_j^{v+1}.
$$
Iterate and sum alternately from $v=0$. The $U$ terms telescope
and the last term $\sum_{v\ge0}(-1)^v H^{p+v}(A_p)$ equals
$E_{p,k}$ by (6) of [Decomposition.md](Decomposition.md). This gives
$$
 B_{p,k,c}=\sum_{j=0}^{p-1} U_j^j
       +\sum_{j=0}^{p-1}\sum_{u\ge1}(-1)^u H^{j+u}(A_j),
$$
so discarding positive terms proves (4).

To verify (5) use the Laplacian of [Decomposition.md](Decomposition.md).
For a homogeneous representation of degree $N$ its $s$-th cohomology
in type $\alpha$ vanishes if $|\alpha|+\alpha_s\le N+s$,
or if $\ell(\alpha)<s$. For the first assertion the eigenvalue
$u=N-|\alpha|+s$ of $E_{00}$ is at least $\alpha_s$.
On polynomial type $\rho$ retain the first $s-1$ terms in
$\sum E_{a0}E_{0a}$ on highest vectors, giving the lower bound
$\sum_{a<s}\rho_a-(s-1)u$. The exterior Casimir term before the
minus sign is at most $\sum_{a\le s}\rho_a$, with equality only
for the strip on the first $s$ rows. The Laplacian is at least
$u-\rho_s\ge0$, and equality would require that same strip, forcing
$\rho_s=\alpha_s-1<u$. The length assertion is exterior Pieri.
Now $A_j$ has degree $(p-j)c+j(k-1)$. Apply the criterion at
$s=j+1$ and then at every higher $s$, proving (5).

## 4. When the unrestricted high image survives intact

Take $p\ge2$, $k=t+1$, and $d_H=pk+\delta$ with $\delta\ge0$.
For $\ell(\alpha)<p$ there is equality of the capped and unrestricted
high images at $\alpha$ if
$$
 \boxed{\quad \delta+\alpha_j\le(p-j)(c-k)\quad
            (1\le j\le\ell(\alpha)).\quad}                       \tag{6}
$$
Also require $\delta\le c-k$.
A uniform sufficient condition implying both is
$$
                  p\delta+(2p-1)k\le(p-1)c.                      \tag{7}
$$
These tests can allow $\alpha_1>c$. They concern the image on high
sites. For a free product with low sites also check the lifting
condition of Section 1 or use Section 3.

Indeed every monomial in the minimum-$k$ space at this degree has
maximum site degree at most $k+\delta$. Consequently the capped
minimum-$k$ kernel agrees with the unrestricted one if
$\delta\le c-k$. The only issue is lifting its solutions to unital
sites of the finite cap. In the notation of Section 3, the cokernel
of $H^0(A_0)\to H^0(Z_0)$ is a subspace of $H^1(Z_1)$. By (6) and
the Laplacian estimate, $H^j(A_j)$ vanishes at $\alpha$ for
$1\le j<p$, and the same holds at $j=p$ by length. The long exact
sequences then inject $H^j(Z_j)$ into $H^{j+1}(Z_{j+1})$ through
$Z_p=A_p$. Thus the cokernel vanishes. The unrestricted kernel in
length $<p$ is $W_{p,k}$ by [Decomposition.md](Decomposition.md).

For (7) use $\alpha_j\le(pk+\delta)/j$. The function
$\delta+(pk+\delta)/j-(p-j)(c-k)$ is convex on $[1,p-1]$.
At $p-1$ the required bound is exactly (7) and at $1$ it replaces
$p\delta$ by $2\delta$. This proves the assertion.
