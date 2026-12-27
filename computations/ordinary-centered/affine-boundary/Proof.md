# When the gradient determines a simultaneous transfer

Research draft of 27 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent review and formal verification are pending.

## 1. Two tests for the ordinary problem

Use a letter space $V$ and covector arguments $u,v_1,\ldots,v_n$, with $c\ge n\ge 2$. Write $E_i=u\cdot\partial_{v_i}$. Starting with a polynomial $F$ of degree $c$ in each $v_i$, independent of $u$, put
$$
                 DF=\prod_{i=1}^n E_i F .
$$
The resulting degrees are $n$ at $u$ and $c-1$ at each donor. Given $G$ of those degrees, consider the equations
$$
             E_i H_i=G\quad(1\le i\le n),\qquad
             \nabla_u G=\sum_i\nabla_{v_i}H_i.                       \tag{1}
$$
Here $H_i$ has degree $n-1$ at $u$, degree $c$ at $v_i$ and degree $c-1$ elsewhere. The $H_i$ are unique if they exist. The Fischer adjoint of $E_i$ is $v_i\cdot\partial_u$, and the difference of their squared norms on a vector is the donor degree minus the receiving degree times the squared norm of the vector. This proves uniqueness, injectivity of $D$ in successive steps, and existence of each $H_i$ when $c=n$ by equal dimensions. For a transfer take $H_i$ to be the product with $i$ omitted. The product rule proves (1).

The converse is a question from [the earlier gradient argument](../gradient-lift/Gradient.md#5-what-the-gradient-equations-can-detect). The unequal degrees in the counterexamples there do not occur below. A type means the full isotypical component. For a type $\mu$ of size $nc$, put
$$
                          U=nc-\mu_1 .
$$

**Theorem 1.** On the following types, (1) is equivalent to $G\in\operatorname{im}D$. Take an integer $p\ge0$. Either take $p=0$ and $n\ge 4$, or assume
$$
                 n-2>7(p+1)(p+3)9^p.                               \tag{2}
$$

* For labelled donors it suffices that $U\le c+1+p$.
* For alternating donors it suffices that $U\le c+n-1+p$.

There is no dimension bound. The first part includes symmetric donors. In both parts the preimage has the same permutation symmetry as $G$. The extra $p$ is unbounded, for example one can take $\lfloor\log(n)/(2\log 9)\rfloor$ for sufficiently large $n$. The constants are generous. We give a sharper numerical test in Section 6.

**Theorem 2.** Take $c=n$ and alternating $F$. If $U<3n-4$, the map
$$
            F\longmapsto DF(u;u,v_2,\ldots,v_n)                     \tag{3}
$$
is injective on type $\mu$. More generally, for $n\ge3$, let $d=\dim V-1$ and let $\sigma_d(r)$ be the minimum sum of the degrees of $r$ distinct nonconstant monomials in $d$ variables. The empty sum is zero and an impossible choice gives infinity. It suffices that
$$
                      U<2n-1+\sigma_d(n-3).                          \tag{4}
$$

**Ordinary Foulkes.** For $\lambda$ of size $n(n+1)$ with $n$ parts and $\lambda_n=1$, put $\mu=\lambda-(1^n)$ and use dimension $n-1$ after the determinant reduction. Then $U=\sum_{i=2}^n(\lambda_i-1)$. Theorem 2 gives
$$
       [s_\lambda] h_n[h_{n+1}]\le [s_\lambda] h_{n+1}[h_n]
                     \quad\text{if }U<3n-4.                         \tag{5}
$$
Here $h_j$ is the complete symmetric function. In the smaller alternating range of Theorem 1 we can also certify the comparison using the gradient alone on the relation space. If $n$ and $p$ satisfy its assumptions and $2n-1+p<3n-4$, the relation map $j$ of Section 7 satisfies
$$
           \ker(\Gamma j)[\mu]=0,\qquad
           \Gamma G=\nabla_u G-\sum_i\nabla_{v_i}E_i^{-1}G,
                  \qquad U\le 2n-1+p .                              \tag{6}
$$
For $n\ge6$ the ordinary inequality in (5) is already within the [earlier area estimate](../alternating-recovery/Recovery.md#1-a-bound-from-any-initial-group-of-rows). The point here is which individual tests suffice. The general converse in (1) and the unrestricted ordinary conjecture remain open.

## 2. What is lost on the affine chart

It is enough to work on highest vectors since the maps commute with changes of letters and the representations are semisimple. Write $V=\mathbb C x\oplus W$ with $x$ first. A highest polynomial is invariant under adding multiples of $x$ to the other letters. With $u=(1,s)$ and $v_i=(1,z_i)$ its value is therefore determined by its value at $s=0$, by substituting $z_i-s$ for $z_i$. Homogeneity recovers the full polynomial. The unique $H_i$ have the same invariance. Set
$$
         g=G((1,0);(1,z)),\qquad h_i=H_i((1,0);(1,z)).
$$
Both have total degree $U$ in the transverse variables. Put $A_j=c-z_j\cdot\partial_{z_j}$, $A_I=\prod_{j\in I}A_j$. A hat on a list deletes those indices from $[n]$. At $s=0$ equation (1) gives
$$
                A_i h_i=g,\qquad
        \sum_i\nabla_{z_i}g+\sum_i\nabla_{z_i}h_i=0 .                \tag{7}
$$
The second identity uses the components transverse to $x$.

Construct $f$ of degree at most $c$ at each site. In multidegrees strictly below $c$ everywhere put $f=A_{[n]}^{-1}g$. At degree exactly $c$ in site $i$ alone use $A_{\hat i}^{-1}h_i$. Set all terms with two or more sites of degree $c$ to zero. These rules give
$$
                     A_{[n]}f=g,\qquad A_{\hat i}f=h_i .             \tag{8}
$$
The construction respects alternation when imposed. For the total differential in the common translation direction put $R=\sum_i\nabla_{z_i}f$. Since $\nabla_{z_i} A_i=(A_i-1)\nabla_{z_i}$, (7) gives $A_{[n]}R=0$. Thus
$$
              R=\sum_i R_i,\qquad \deg_{z_i} R_i=c                 \tag{9}
$$
with all other degrees at most $c-1$. We will show that $R=0$. Then $f$ is invariant under simultaneous translations. Homogenizing to degree $c$ at each donor gives $F$ with $DF=G$ by (8), first at $s=0$ and then on the dense chart by translation and homogeneity.

The differential of the one-form $R$ in the common translation directions is zero. In the stated ranges the exterior derivative of $R_i$ in $z_i$ alone must vanish. Indeed cancellation with a term from a different $R_j$ would require degree at least $c-1$ in both $i,j$ in total degree $U-2$. In the alternating case there must also be at least $n-3$ degrees among the other $n-2$ sites, since they still alternate and at most one can be constant. The two strict bounds needed are $U<2c$ and $U<2c+n-3$ respectively, which follow from the hypotheses. Terms from differentiating another site of $R_i$ retain degree $c$ at $i$. Hence pairing $R_i$ with a direction is the polarization of a symmetric tensor of degree $c+1$ at $i$, by equality of mixed partials or Euler's formula.

If $R\ne0$, we need $U\ge c+1$ in general, and $U\ge c+n-1$ with alternation. The second assertion counts $n-2$ positive degrees among the other $n-1$ sites.

## 3. Equations for a single full site

Fix a transverse direction $s$, put $x_j=s\cdot\partial_{z_j}$ and $\Delta=\sum_j x_j$. In formulas for differential operators $x_j$ has only this meaning. The translation degree of $h_h$ is at most $n-1$ because $H_h$ has this degree at the receiver. Therefore
$$
             0=\Delta^n A_{\hat h}f
               =\sum_{K\subseteq\hat h}(-1)^r n^{\underline r}
                 A_{\hat h\setminus K} x_K\Delta^{n-1-r}
                                      \langle s,R\rangle ,
               \qquad r=|K| .                                      \tag{10}
$$
Here $x_K=\prod_{j\in K}x_j$, and underlining denotes falling factorials. Commute the $n$ derivatives past the $A_j$ using $[\Delta,A_j]=-x_j$ to get this formula. Crucially every term uses at least one derivative on $f$.

Fix the contribution from $R_i$. To separate the directions temporarily, write $r_i(y)$ for the polynomial in $y$ of degree $c+1$ from (9), with other donor variables suppressed. Thus $\langle s,R_i\rangle=r_i(z_i^c,s)$ in symmetric multilinear notation. Put
$$
      b=c-n+1,\quad w=b+u,\quad X=\sum_{j\ne i}x_j .
$$
From here through Section 6 the index $u$ is an integer, measuring the excess above $b$ at site $i$. When $w$ letters remain there, there are $u$ directional derivatives at other sites. Their directions form a separate symmetric power of degree $u$ in $s$. Define
$$
  P_u:\operatorname{Sym}^{c+1}W\otimes\operatorname{Sym}^u W
          \longrightarrow \operatorname{Sym}^{w}W\otimes\operatorname{Sym}^n W,
  \qquad r(y)q(s)\longmapsto r(z_i^w,s^{n-u})q(s).
$$
Set $C_u=c^{\underline{n-1-u}} n!/(n-1-u)!$. All other sites are spectators for $P_u$.

Every term from $i$ has degree at least $b$ there. In the labelled range the sum at the other sites is at most $p-u$. In the alternating range it is at most $n-2+p-u$. For the contribution to (10) when $h\ne i$ there can be **two** exceptional sites $i,h$ with only the others alternating. We will use a support restriction below to keep track of this distinction.

On the other sites introduce commuting operators $B_j=A_j^{-1}x_j$ for $j\ne i$. All occur on degrees strictly below $c$. Define formal series in $t$, using $B_K=\prod_{j\in K} B_j$,
$$
 \begin{aligned}
   B(t)&=\sum_{K\subseteq\hat i}\frac{(-t)^r}{n-r}B_K,\\
   B_h(t)&=\sum_{K\subseteq\widehat{ih}}
                     \frac{(-t)^r}{(n-r)(n-1-r)}B_K \qquad(h\ne i).
 \end{aligned}
$$
The contribution of $R_i$ to (10) at degree $w$ in $z_i$ is
$$
 \begin{cases}
  C_u P_u A_{\hat i}[t^u]B(t)e^{tX} r_i & h=i,\\
  -(n-1-u) C_u P_u A_{\widehat{ih}}[t^u]B_h(t)e^{tX} r_i
                         & h\ne i .
 \end{cases}                                                        \tag{11}
$$
We only use the second line at $u<n-1$.

Indeed, for $h=i$ choose $u-r$ derivatives from $X$ and the remaining $n-1-u$ from $x_i$ in (10). The coefficient before applying the latter is
$$
       n^{\underline r}\binom{n-1-r}{u-r}
                  =\frac{n!}{(n-1-u)!(n-r)(u-r)!}.
$$
The $x_i$ derivatives supply the falling factorial in $C_u$ and the polarization. For $h\ne i$ pair $K\subseteq\widehat{ih}$ with $K\cup\{i\}$. The first term gains $A_i$ of value $n-1-u$. The second contributes relatively $-(n-r)(n-1-u)/(n-1-r)$. Adding leaves $-(n-1-u)/(n-1-r)$, as required. These computations apply whenever the displayed factorials are defined, with terms $r>u$ absent.

## 4. Removing the common series

Write $\Phi(t)=\prod_{j\ne i}(1-t B_j)$. Form a collection of polynomials $Z_i$, using a subscript $u$ for its part of degree $w=b+u$ at $i$,
$$
            Z_{i,u}=\frac{n-1-u}{n}\, C_u P_u A_{\hat i}
                                   [t^u]\Phi(t)e^{tX}r_i .          \tag{12}
$$
We use $0\le u\le p$. In fact the unpolarized coefficients in (12) vanish for $u>p$ by the degree count in Section 3, since they still alternate in all $n-1$ other sites in the alternating case. At $u=0$ the operator is injective on $r_i$, since $A_{\hat i}$ is invertible there and the symmetric tensor can be read on the diagonal. Thus the collection is nonzero if (9) is nonzero.

The two series to apply to these collections, before the factors outside coefficient extraction in (12), are
$$
                 \frac{nB(t)}{\Phi(t)},\qquad
                 \frac{n(n-1)B_h(t)}{\Phi(t)}.                       \tag{13}
$$
For a monomial $\prod_j(tB_j)^{\eta_j}$ in the first series, put $l=\#\{j:\eta_j>0\}$. Its coefficient is
$$
           \sum_{v=0}^l(-1)^v\binom lv\frac{n}{n-v}
                        =\frac{(-1)^l}{\binom{n-1}l}.                \tag{14}
$$
For the second series exclude $h$ when counting $l$. The coefficient is
$$
       \sum_{v=0}^l(-1)^v\binom lv\frac{n(n-1)}{(n-v)(n-1-v)}
                       =\frac{(-1)^l(l+1)}{\binom{n-2}l}.           \tag{15}
$$
These follow by integrating the binomial expansion using $1/(n-v)=\int_0^1 z^{n-1-v}\,dz$ and $1/((n-v)(n-1-v))=\int_0^1 z^{n-2-v}(1-z)\,dz$.

By Section 5 every $P_u$ used in (12) is injective. A series in (13) therefore acts on $Z_i$ by undoing the outside factors of (12) on their images, applying the series, and restoring the outside factors at the new degree. In particular the constant terms act as the identity. Multiply the equation (10) for $h$ by $A_h$. At each multidegree that will be used, equations (11)–(13) give
$$
               0=Z_h-\frac{1}{n-1}\sum_{i\ne h} Z_i + e_h .          \tag{16}
$$
The error $e_h$ consists of the same terms with positive series degrees only, using the first series for $i=h$ and the second otherwise. Multiplication by $A_h$ at $i=h$ has supplied $n-1-u$ in (12).

Here and below the **support of a multidegree** is the set of sites of positive degree. A series step from $Z_i$ keeps $i$ positive and can only decrease degrees elsewhere. Choose a support $S$ of maximum cardinality among nonzero parts of the $Z_i$, and restrict output equations to support exactly $S$. All contributing inputs have the same support, because only supersets could contribute. This argument uses injectivity of $P_u$ to rule out hidden inputs. In the alternating case $|S|\ge n-1$. Thus on the retained terms $u\le p$, even for $h\ne i$, by the same total degree count with $|S|-1$ other positive sites. This justifies the truncations in (11)–(16).

## 5. The cost of changing the polarization

Give all symmetric powers the metric from symmetric tensors in tensor powers, so pure powers of unit vectors have norm one. A multiplication into a symmetric power is orthogonal symmetrization and has norm at most one. A polarized derivative at a site of degree $d$ has norm at most $d$, since it separates a tensor position and multiplies by $d$.

On the two-row summand of second row $j$, the squared singular value of $P_u$ is
$$
                L_{u,j}^2=
           \frac{w^{\underline j}u^{\underline j}}
                {(c+1)^{\underline j}n^{\underline j}},\qquad 0\le j\le u.
                                                                        \tag{17}
$$
To see this, use the multiplicity-free Pieri decomposition and two letters. On $[y,s]^j y_1^{c+1-j}s_1^{u-j}$, with $[y,s]=y_1s_2-y_2s_1$, the coefficient of the corresponding highest vector in the image is $w^{\underline j}/(c+1)^{\underline j}$, since all bracket positions have to go to $z_i$. At degrees $a_1,a_2$ the squared norm of this highest vector is
$$
       \sum_{v=0}^j\frac{\binom jv^2}{\binom{a_1}v\binom{a_2}{j-v}}
          =\frac{j!(a_1+a_2-j+1)^{\underline j}}
                       {a_1^{\underline j}a_2^{\underline j}} .
$$
After clearing factorials the sum is the convolution of the coefficients of $(1-z)^{-(a_1-j+1)}$ and $(1-z)^{-(a_2-j+1)}$ in degree $j$. This proves (17), including injectivity. In one letter retain only $j=0$. With no transverse letters, the positive-degree residuals under consideration vanish.

Consider a series monomial of degree $r=|\eta|>0$ going from $u=v$ to $u=v+r$. The multiplication of the additional $r$ directions into the second symmetric power, between $P_v^{-1}$ and $P_{v+r}$, costs at most
$$
                            (r+1)\binom{v+r}r .                      \tag{18}
$$
Indeed by Pieri the input summand of second row $j$ can reach only second rows $j'$ between $j$ and $j+r$. This statement is for multiplying the symmetric directions after separating them from the low sites, so all remaining variables are spectators. Each such block has norm at most
$$
            L_{v+r,j'}/L_{v,j}\ \le\ L_{v+r,j}/L_{v,j}
                          \ \le\ \binom{v+r}r .
$$
For the last inequality square the ratio. Writing $w_0=b+v$, it is
$$
      \frac{\binom{w_0+r}r}{\binom{w_0+r-j}r}
      \frac{\binom{v+r}r}{\binom{v+r-j}r} .
$$
The first factor is at most the second since $w_0\ge v$. For each fixed $j'-j$ the blocks have orthogonal inputs and orthogonal outputs. Sum over at most $r+1$ differences to obtain (18).

For an input multidegree $\gamma$ of $Z_i$ on $S$, put
$$
                         D_0=\frac{n}{c-p-1}.
$$
In the labelled case $\gamma_j\le p$ for $j\ne i$. In the alternating case each other positive site has degree at most $p+1$. Conjugating $B_j$ by $A_{\hat i}$ gives $x_j A_j^{-1}$. Therefore $\eta_j$ derivatives at that site cost at most $\gamma_j^{\underline{\eta_j}}/(c-p-1)^{\eta_j}$ before multiplication of the separated directions. The scalar ratio in (12) is bounded by
$$
  \frac{n-1-v-r}{n-1-v}\frac{C_{v+r}}{C_v}
                  \le \frac{n^r}{(v+1)\cdots(v+r)} .
$$
Combining this with (18), the norm of the monomial action before its series coefficient is bounded by
$$
                    (r+1)D_0^r \prod_{j\ne i}\binom{\gamma_j}{\eta_j}.
                                                                         \tag{19}
$$

## 6. Solving the equations

Use the sum of tensor norms over the multidegrees of support $S$ and then over sites. Denote this norm by $\|\cdot\|_1$. For a retained monomial step, each differentiated site must initially have degree at least two. Among sites other than $i$ the sum of the degrees at these sites is at most $2p$, since each such degree is at most twice its excess over one. In the labelled case even $p$ suffices. Moreover $r\le p$. Summing the product of binomials in (19) at fixed $r$ gives at most $\binom{2p}r$ by Vandermonde.

At positive degree the absolute coefficient in (14) is at most $1/(n-1)$. For (15) there is at most one choice of $h$ for which $l=0$ and the absolute coefficient is one. At each other $h$ it is at most $(r+1)/(n-2)$, since $1\le l\le p<n-2$. Including $1/(n-1)$ in the off-diagonal terms, the total absolute coefficient over all equations for this input and monomial is at most $(r+3)/(n-2)$. Thus
$$
     \|e\|_1\le \epsilon\|Z\|_1,\qquad
     \epsilon=\frac1{n-2}\sum_{r=1}^p(r+3)(r+1)D_0^r\binom{2p}r .      \tag{20}
$$
The error vanishes when $p=0$. Under (2), $D_0\le2$, and hence $\epsilon\le (p+3)(p+1)9^p/(n-2)<1/7$.

Fix an output multidegree on $S$ and let $M=\sum_i Z_i/n$ there. The main term of (16) is $n(Z_h-M)/(n-1)$. Write $d_h=\|Z_h-M\|$. In the labelled case at least $n-p-1\ge n/2$ sites have $Z_h=0$, by $|S|\le p+1$. So $\sum_h d_h\ge n\|M\|/2$.

In the alternating case the entire collection changes by the sign together with permutation of its index. If $S$ is proper and $p=0$, equation (16) outside $S$ already gives $M=0$. Otherwise, for $c>n$, every site of degree one has $Z_h=0$ since $b\ge2$. For $c>n$ the total excess above one on $S$ can be large at a single site. To count the other sites, choose any nonzero $Z_i$ at this multidegree. Among the other $|S|-1\ge n-2$ positive sites at most $p$ have degree above one. For $c=n$ the same count applies. Thus, when (2) holds, there are at least $n/2$ sites of degree one.

For $c=n$ and such a site $j$, $Z_j$ comes from $u=0$, so is completely symmetric in that position and the $n$ receiver positions by $P_0$. Fix one receiver tensor position and let $\tau_j$ exchange it with position $j$. Then $\|(1-\tau_j)M\|\le2d_j$. On two distinct degree-one sites $j,k$, the exchange $\tau_j\tau_k\tau_j$ acts on $M$ by $-1$ by alternation. The triangle inequality gives $2\|M\|\le4d_j+2d_k$. Average over ordered pairs of these sites to see that the mean of their $d_j$ is at least $\|M\|/3$. For $c>n$ the zero components already give this estimate. Consequently $\sum_h d_h\ge n\|M\|/6$. When $p=0$ in the alternating case, $|S|=n-1$ because the other $n-1$ sites have total degree $n-2$.

In all cases, using (16) where needed for $p=0$, we obtain
$$
        \sum_h\|Z_h\|\le7\sum_h d_h,\qquad
                     \|Z\|_1\le7\|e\|_1 .
$$
This contradicts the choice of $S$ by (20). Hence $R=0$, proving Theorem 1.

**Numerical variant.** The same argument works for $n\ge 2p+4$ if the exact sum in (20) is less than $1/7$. This version uses no rounding or asymptotic threshold.

## 7. A collision by a change of origin

We prove Theorem 2. Work on a highest vector $F$ and let $f$ be its dehomogenization in the donor variables. Then $f$ is alternating, invariant under simultaneous translations and of total transverse degree $U$. It is determined by
$$
                     q(z_2,\ldots,z_n)=f(0,z_2,\ldots,z_n).
$$
If (3) vanishes, evaluation at $u=(1,0)$ gives
$$
                        n\prod_{j=2}^n A_j q=0 .
$$
Consequently every multidegree of $q$ has a site of degree $n$. This already proves the first assertion for $n=2$, since $U<2$ then. Assume $n\ge3$. Each site has positive degree, by alternation with the position at zero. If some site had degree $n-1$ then another would have degree $n$ and the other $n-3$ positions would alternate on nonconstant monomials. This would require at least $2n-1+\sigma_d(n-3)$ degrees. In particular $3n-4$ is always a lower bound. Under (4) there is no term of degree $n-1$ at any site.

Choose a site $i$ of degree $n$ in some nonzero term and denote the entire degree-$n$ part at $i$ by $Q$. Choose a different site $j\ge2$. Exchanging the zero position with $j$ and translating back gives
$$
                q(z)=-q(z'),\qquad
                z'_j=-z_j,\quad z'_k=z_k-z_j\quad(k\ne j).
$$
At degree $n-1$ in $z_i$ the left side vanishes. On the right only $Q$ contributes, by taking the linear Taylor term of the shift at $i$. Undo the invertible substitution at the other sites to obtain
$$
                              z_j\cdot\partial_{z_i} Q=0 .
$$
This holds for each $j\ne i$ among the remaining positions. The two-slot norm identity in Section 1 now rules out every degree below $n$ at $j$, separately in each multidegree. Thus every site must have degree $n$. If $q\ne0$ this requires at least $n-1$ distinct degree-$n$ monomials. In particular $\sigma_d(n-3)\le n(n-3)$, and $U=n(n-1)>2n-1+\sigma_d(n-3)$, a contradiction. This proves Theorem 2.

To relate this to the ordinary multiplicities, use [removal of a determinant](../exterior-transfer/Exterior.md#2-removing-a-determinant). With $V_j=\operatorname{Sym}^j V$, the gap at $\lambda$ is the multiplicity at $\mu$ in
$$
   V_n\otimes\bigwedge^n V_{n-1}
       -\bigwedge^n V_n-V\otimes\bigwedge^{n+1}V_{n-1}.
$$
On the last space $jT=\langle u,T(u,v_1,\ldots,v_n)\rangle$ is injective in dimension $n-1$, since alternation gives the pairings at all arguments and a generic tuple spans. Also $jT$ vanishes at $u=v_1$. Thus (3) separates the images of $D$ and $j$ on the indicated types, giving (5). Under the hypotheses of (6), if $\Gamma jT=0$ then $jT=DF$ by Theorem 1. A collision gives $F=0$ and then $T=0$. This proves (6).

**Positive sources.** Use $d\ge3$, $n=\binom{d+3}3$, and the wedge of the homogenizations to degree $n$ of all monomials of degree at most three in $d$ transverse variables. Every elementary raising either kills a term or repeats a wedge factor. The residual highest weight has
$$
         U=d\binom{d+3}2,\qquad
         \mu=(n^2-U,(U/d)^d).
$$
Here the exponent on a part denotes repetition. Since $3n-U=\binom{d+3}2>4$, (3) detects this vector. At $d=4$ we get $n=35$, $U=84$, with 63 letters outside the first two. The target is obtained by the determinant lift in [the collision construction](../three-directions/Proof.md#1-a-collision-test).

The two arguments have distinct limitations. Section 2 uses the separation of two possible full sites, and Section 6 needs enough control of the higher derivatives. The change of origin in Section 7 uses the absence of the degree just below the cap. No claim about the canonical Foulkes–Howe map is needed.
