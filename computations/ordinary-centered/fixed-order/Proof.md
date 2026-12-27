# Fixed orders of coincidence in the adjacent Foulkes comparison

Research draft of 27 December 2026, developed with OpenAI Codex. We work over $\mathbb C$. Independent review and formal verification are pending.

## 1. A constraint on the kernel

Put $b=a+1$, $d=a-1$, $m=a-2$. Let $\lambda$ be a partition of $a(a+1)$ with exactly $a$ parts and $\lambda_a=1$. Define
$$
      \mu=\lambda-(1^a),\qquad
      g=\sum_{j=1}^{d}(a-\mu_j)_+
        =\sum_{j<a}(a+1-\lambda_j)_+ .
$$
Use $d$ letters. The [two-operator lift](../leading-collision/Proof.md#1-a-descent-at-every-odd-order-above-one) is a map $\mathcal L$ from $X=\bigwedge^a\operatorname{Sym}^a V$ into a quotient. Its source and target multiplicities at $\mu$ are the ordinary Foulkes multiplicities at $\lambda$ in $\operatorname{Sym}^a\operatorname{Sym}^{a+1}$ and $\operatorname{Sym}^{a+1}\operatorname{Sym}^a$, respectively. Use $[\mu]$ for a highest weight space.

Regard $F\in X$ as alternating in $a$ covectors. Its order $r$ is the first nonzero power in
$$
 F(x+\epsilon z/2,x-\epsilon z/2,Z)
                     =\epsilon^r f(x,z;Z)+O(\epsilon^{r+2}),
                  \qquad Z=(v_1,\ldots,v_m).
$$
Write $X_{\ge r}$ for order at least $r$, including zero. The order of a nonzero vector is odd and at most $a-1$. The coefficient $f$ has degrees $2a-r,r,a,\ldots,a$. In particular $\mu_1\ge2a-r$ by Pieri.

**Theorem 1.** Fix an odd $r\ge3$ and a nonnegative integer $G$. For all sufficiently large $a$, if $g\le G$ then
$$
         \boxed{\quad \ker\mathcal L[\mu]\cap X_{\ge r}[\mu]
                          \ \subseteq\ X_{\ge r+2}[\mu].\quad}       \tag{1}
$$
A sufficient onset is computable from $r,G$. For $r=3$ we have the following finite versions, with an exact polynomial calculation in Section 6.

* If $a\ge5$ is odd, (1) holds for $g=0$.
* If $a\ge7$ is odd, (1) holds for $g\le1$.

For example, if $\mu_1=2a-3$ in either finite range then all vectors start at order at least three. Thus the rank is at least $\dim (X/X_{\ge5})[\mu]$. More generally (1) adds the dimensions of all the successive quotients in any fixed interval of odd orders starting at three, by taking a maximum of finitely many onsets. If $\mu_1\le 2a-2$, this bounds the potential loss in the ordinary comparison by the dimension of the remaining high-order space. Section 7 gives an explicit lower bound at $\mu_1=2a-r$.

The [preceding determinant test](../leading-collision/Proof.md#1-a-descent-at-every-odd-order-above-one) vanishes identically at $\mu_1<2a$. We work directly with the equation before that test. The [ordinary comparison at bounded deficit](../first-coordinates/Proof.md) already applies eventually here. The result concerns the rank of this specific lift. It leaves the case of orders growing with $a$ uncontrolled and does not establish the unrestricted conjecture.

## 2. The polynomial to be tested

For the exact map and notation, set $V_i=\operatorname{Sym}^i V$ and $E_{uv}=u\cdot\partial_v$. Introduce a receiver $u$ and put
$$
 \begin{aligned}
  D&=\prod_{i=1}^a E_{u v_i},&
  B&=D+\sum_{i=1}^a s_{u v_i}\prod_{j\ne i} E_{u v_j},\\
  \mathcal L&=\pi(D+\mathrm i B),&
  \pi&:V_a\otimes\bigwedge^a V_d
                  \longrightarrow (V_a\otimes\bigwedge^a V_d)/jJ .
 \end{aligned}
$$
Here $s$ swaps two arguments, $J=V\otimes\bigwedge^{a+1} V_d$, and $jT=\langle u,T(u,v_1,\ldots,v_a)\rangle$.

Use $Y=(y_0,\ldots,y_m)$, with its list after deletion denoted by $Y_{\widehat i}$. For a polynomial $f$ in $z,Z$, suppressing the spectator $x$, put
$$
 \begin{aligned}
 K_i(h)&=(-1)^i\left[\prod_{j\ne i}u_j\right]
      f\left(\sum_{k=0}^m h_k y_k\,;\,(y_j+u_j y_i)_{j\ne i}\right),\\
 \mathcal E f&=\sum_{i=0}^m
       \left(\partial_{h_i}-\alpha h_i\partial_{h_i}^2\right)K_i(h),
                  \qquad \alpha=\frac{a-r+2}{2(a-r+1)} .             \tag{2}
 \end{aligned}
$$
Here $u_j$ are scalar variables. For any lost $F$ of order $r\ge3$ its coefficient must satisfy $\mathcal E f=0$, by [the two leading equations and their substitution](../leading-collision/Proof.md#3-retaining-the-choice-of-tangent-direction). Indeed the first derivative of $K_i$ is exactly the term called $[W_i]$ there.

It suffices to exclude a highest polynomial in the kernel of (2) on $V_r\otimes\bigwedge^m V_a$ at every type $\nu$ that can contribute. The test ignores $x$ and commutes with the letter action. By Pieri,
$$
 \mu_j\ge\nu_j\ge\mu_{j+1},\qquad
       t=\nu_{m+1}\le r,\qquad
       p=\sum_{j=1}^m(a-\nu_j)_+\le g .                              \tag{3}
$$
The bound on $t$ also uses that the $m$ equal slots alone have at most $m$ rows. In what follows we prove injectivity at these residual types just from the bounds on $t,p$.

## 3. A bounded number of letters

Put $l=r-t$, $A=a-t$, $P=l+p$. The total excess above $a$ among the first $m$ rows of $\nu$ is $P$, since $|\nu|=ma+r$. We can assume $m\ge P+p$ in the asymptotic argument. For the finite calculation use the actual lengths of the excess and deficit partitions whenever fewer coordinates suffice.

Take the first $m$ coordinates of the old columns as an invertible matrix $C$ and those of $z$ as $z'$. Write $X_j$ for the first $k$ coordinates of the $j$th column, where $k$ is the number of rows longer than $a$. Let $B$ be the matrix of the last $q$ columns of the $m$ by $m$ identity, where $q$ is the number of rows shorter than $a$ among those $m$ rows. Use
$$
            L=C^{-1}B,\qquad v=C^{-1}z',\qquad XL=0 .
$$
Write $L_j$ for row $j$. Every highest polynomial of type $\nu$ in the space under test has on this chart the form
$$
        \det(Z,z)^t\,\det(C)^A
                     H\big((X_j,L_j,v_j)_{1\le j\le m}\big).         \tag{4}
$$
The last argument of the first determinant is $z$. Here $H$ is polynomial of total degrees $P,p,l$ respectively. In each monomial at each site, the $X$-degree equals the sum of the $L$- and $v$-degrees.

Indeed by matrix Cauchy and the initial minor description of highest vectors we may use products of initial row minors with sizes the column lengths of $\nu$, at the prescribed slot degrees. Remove $t$ full determinants. For the next $A$ columns of the diagram all lengths lie between $m-q$ and $m$. Expand any occurrence of $z'$ using $Cv$. Each nonzero minor becomes a minor on old columns. Dividing by $\det(C)$ gives, up to sign, the complementary minor on $L$. Every remaining initial minor uses just rows of $X$, again expanding $z'$ by $Cv$. This gives the stated counts. Rescaling old columns makes the balance condition immediate, or one may retain just the balanced part since it has the required multidegrees.

Permuting old columns allows $H$ to be chosen with character $\operatorname{sgn}^{1-a}$. At even $a$ and $m>P+1$ the alternating part is zero because every monomial leaves two sites unused. At odd $a$ write $H$ as a polynomial in the moments
$$
      U_{\beta,\gamma,e}=\sum_j X_j^\beta L_j^\gamma v_j^e,
                  \qquad |\beta|=|\gamma|+e\ge1.                     \tag{5}
$$
Products of sums give all distinct-index sums by induction on the number of indices, subtracting coincidences. Omit the degree-one moments $XL=0$ and call the vector of remaining degree-one moments $Z_*=\sum_j v_j X_j$. In the formal polynomial $H$ we treat $Z_*$ separately from the higher moments. Only orders up to $P$ occur. We can enlarge $k,q$ to $P,p$ when $m\ge P+p$. For fixed $r,t,p$ the formal space is finite dimensional, independent of $a$.

For the proof we need only that every highest vector admits (4). A zero formal expression would give a zero vector on the dense chart. We will test the whole space of formal expressions of these degrees.

## 4. An explicit limit of the equations

Take a frame $Y$ with the first $m$ rows $Y'$ of rank $m$, summing to zero across columns. Normalize the last row to have sum one. Denote the top $k$ rows by $X$ and take rows $b_i$ of a matrix $b$ satisfying $Y'b=B$. Thus
$$
                  \sum X_i=0,\qquad \sum X_i b_i=0 .                 \tag{6}
$$
In this section $b_i$ are auxiliary rows and $X_i b_i$ is an outer product. The scalar $b=a+1$ is no longer needed. All tests on these data extend to arbitrary $X,b_i$ satisfying (6) when $m\ge k+q$. In fact take the column index space modulo the constant vector, whose annihilator consists of the rows summing to zero. Its dimension is $m$. A pair consisting of $k$ independent row functionals $X$ and $q$ independent columns of $b$ in their kernel can be completed to such an isomorphism $Y'$ by choosing bases. Every other pair is a limit of these. First extend the image of $b$ to dimension $q$ inside $\ker X$ and perturb $b$ to full rank in this subspace. Perturb the rows of $X$ inside its annihilator to independent rows. The equations below are polynomial.

Set $h_i=\xi+w_i$ with a common shift $\xi$ and put
$$
 T=1-\sum_{j\ne i}u_j,\qquad
 M_i=\xi T+w_i-\sum_{j\ne i}u_j w_j,\qquad
 N_i=b_i-\sum_{j\ne i}u_j b_j .
$$
Up to a single nonzero factor independent of $i$, the expression inside coefficient extraction in $K_i$, including its sign, is
$$
 T^{a-r-p} M_i^t\,
 H\left((X_j+u_j X_i,\ b_j T-N_i,\ w_j T-M_i+\xi T)_{j\ne i}\right).       \tag{7}
$$
Indeed deleting column $i$ of $Y'$ gives determinant $(-1)^i\Delta$ for the same $\Delta$ at all sites, and the perturbation multiplies it by $T$. In the perturbed basis the coordinates of $B,z'$ are $(b_j T-N_i)/T$ and $(h_j T-M_i)/T$, by substitution. The determinant in all $d$ rows with $z$ last is $(-1)^i\Delta M_i$ before taking its $t$th power. Its last row calculation uses the sum one normalization. Hence the total sign including $(-1)^i$ is positive at odd $a$. Clearing denominators gives (7). The first moment $Z_*$ in (7) becomes exactly $T\sum_j w_jX_j$. The moments involving one $X$ and one auxiliary letter remain zero. For the derivatives in (2), vary $w_i$ with $\xi$ fixed.

Use a finite set $I$ of sites with specified $X_i,b_i,w_i$ satisfying (6). All other sites have these three entries zero. The number of those sites grows with $a$. Evaluate $H$ at the moments of this list, with $L_i=b_i$, $v_i=w_i$ and $Z_*=\sum_i w_i X_i$. Write $\partial_i^*$ for differentiation in $Z_*$ along $X_i$, holding all higher moments fixed. Write $D_0 H$ for the derivative under adding the same scalar to all $w_i$ in the higher moments only. First moments are unchanged under that shift by (6).

Define a linear operation $\mathcal N_i$ on moment polynomials for $i\in I$. Leave $Z_*$ at its full value. In the higher moments omit $i$ and replace $X_j$ by $X_j+u_j X_i$ for the remaining sites of $I$, keeping $b_j,w_j$ fixed. If this polynomial is $R(u)$, take
$$
             \mathcal N_i R=
                  \sum_{S\subset I\setminus\{i\}}
                          \frac{2(-1)^{|S|}}{(2+|S|)!}[u_S]R(u),
                    \qquad u_S=\prod_{j\in S}u_j .
$$
In $\mathcal N_i\partial_i^*H$ and similar expressions the direction is fixed before this operation.

**Lemma 2.** Divide (2) by $\Delta^a(-1)^m a!/2$. On these evaluations the limit as odd $a$ increases, for one fixed formal $H$, is
$$
 \begin{split}
    &2t\,\xi^{t-1}H-2\xi^t D_0 H\\
    &\hspace{6mm}+\xi^t\sum_{i\in I}
          \mathcal N_i\left(\partial_i^* H
                         -\tfrac12(\xi+w_i)(\partial_i^*)^2 H\right).
 \end{split}                                                        \tag{8}
$$
When $t=0$ the first term is zero. The limit is coefficientwise in all the bounded data.

**Proof.** Count one possible factor $T$ for each $M_i$ and for every auxiliary or scalar letter of $H$ in (7). Together with the initial power this gives $a$ factors. For $Z_*$ always use its exact simplified form. For higher moments a choice other than $b_jT,w_jT$, or a choice other than $\xi T$ in $M_i$, costs one factor. After differentiation use the same count on each resulting term. Losing $e$ factors and specifying $j$ distinct variables $u$ outside $T$ gives the following exact normalized multiplier, with $(a)_e$ a falling factorial,
$$
        \frac{[u_1\cdots u_m]\,u_S T^{a-e}}{(-1)^m a!/2}
              =\frac{2(-1)^j}{(a)_e(2+j-e)!},\qquad |S|=j .          \tag{9}
$$
Here the variables are relabeled $1,\ldots,m$ after deleting $i$. The value is zero for $e>2+j$. Terms with repeated variables give zero as well.

No higher moment can use a site outside $I\cup\{i\}$, since its vector factor has degree at least two and would supply $u_j^2$. Every occurrence of a $u$ outside $T$ thus has a bounded set of possible labels, including in the sums involving $w_j,b_j$. The simplification of $Z_*$ before this step matters.

For $i\in I$, only $e=0$ survives in the limit. The derivative can then act only on $Z_*$. Formula (9) gives precisely $\mathcal N_i$, and $\alpha$ tends to $1/2$. For $i$ outside $I$, $X_i=0$ and the first moment has derivative zero. A derivative of $M_i$ or of the scalar letter of a higher moment loses one $T$. With exactly one loss, the contributions before (9) are $t\xi^{t-1}H$ and $-\xi^t D_0 H$. They have $j=0$. A second derivative costs at least two factors. There are $a-1-|I|$ identical sites outside $I$, and their combined multiplier for one loss tends to two. This gives (8). $\square$

## 5. The limit has zero kernel

We use the freedom of the moment coordinates. Include the omitted order-one moments $\sum X_j b_j$ temporarily. Any finite list of distinct balanced monomials on a single site has linearly independent evaluation functions. Thus for $N$ such monomials, their columns of values at $N$ suitable sites are independent. Double each site by adjoining its copy with $X$ negated. This cancels all order-one moments. The Jacobian of the sum of the moments in the $N$ scale parameters of the original $X$'s is invertible at scale one, since it multiplies the evaluation rows by their positive orders. Hence the moments vary over a neighborhood, retaining the prescribed zero entries if desired. One further site with $b_i=w_i=0$ arranges $\sum X_i=0$ without affecting any moment. This proves independence of the retained coordinates on (6).

We can also prescribe one additional site independently and keep the total moment coordinates independent of that site. Take this site near zero, compensate its contribution to the order-one constraints with the preceding neighborhood, and use the same free site to center the $X$'s. Polynomial identities on this open set hold identically in the retained coordinates and the chosen site.

Suppose (8) is zero on all finite lists. If $t\ge1$, the coefficient of $\xi^{t-1}$ is $2tH$. This proves the assertion in that case.

Suppose $t=0$. We may append sites with $b_i=w_i=0$ and vectors summing to zero. These additions leave all previous terms in (8) unchanged. In higher moments their contribution is zero, including after differentiation for $D_0$, and the new $u$ variables give no contribution for the old receiving sites. The extra terms are therefore a sum of values of one polynomial in the appended vector $W$. It has zero constant term. Using $W,-W$ shows that its quadratic part vanishes. This holds for the coefficient of $\xi$ and for the constant coefficient separately.

For the coefficient of $\xi$ that quadratic part is $-\tfrac12(\partial_{Z_*,W})^2 H$, since only the empty subset of $\mathcal N_i$ occurs. Hence $H$ is at most linear in $Z_*$. Write it as
$$
                  H_0+\langle Z_*,H_1\rangle
$$
with $H_0,H_1$ depending only on higher moments. For the constant coefficient the quadratic part comes from the one-element subsets, with coefficient $-1/3$. Consequently
$$
                \sum_{j\in I}\partial_{X_j,W}
                          \langle W,H_1\rangle=0 .                   \tag{10}
$$
Here derivatives act on the indicated higher moment expression before restriction. The representation without the vanishing first moments has been fixed throughout.

Each summand in (10) vanishes separately. Indeed independently rescale
$$
      (X_j,b_j,w_j)\longmapsto (s_j X_j,b_j/s_j,w_j/s_j)
$$
and recenter by an extra site with zero $b,w$. All balanced moments stay fixed. The $j$th derivative scales by $s_j^{-1}$, and the extra site contributes zero. This proves the assertion.

At a single site now vary $X,b,w$ independently of the total higher moments as above. Fix a monomial $b^\gamma w^e$ with $n=|\gamma|+e\ge2$. Its coefficient before taking the derivative in (10) is described by the homogeneous vector polynomial
$$
                 R(X)=\sum_{|\beta|=n} X^\beta
                           \frac{\partial H_1}{\partial U_{\beta,\gamma,e}} .
$$
The partial derivatives here are evaluated at the independent total moments. We have $\langle W,dR(X)[W]\rangle=0$ for every $W$. Polarization gives a skew Jacobian. Taking $W=X$ first gives $\langle X,R(X)\rangle=0$ by Euler. Differentiating this identity and using skewness gives $(1-n)R(X)=0$. Thus every displayed partial derivative is zero. Since $H_1$ has scalar degree $r-1>0$ in the $w$ letters, it is zero.

The equation reduces to $D_0H_0=0$. Separating the sites by the same rescaling, now with factor $s_j$ for the derivative in $w_j$, gives at a single site
$$
       \sum_{\substack{|\beta|=|\gamma|+e\ge2\\ e\ge1}}
          e X^\beta b^\gamma w^{e-1}
                     \frac{\partial H_0}{\partial U_{\beta,\gamma,e}}=0.
$$
The sum is over the higher moments with $e\ge1$. Independence of the chosen site and total moments kills these partial derivatives. The scalar degree $r$ is positive, so $H_0=0$.

**Passage to finite widths.** For each fixed $r,t,p$ the preceding proof uses only bounded lists. For example, with $N$ the number of moment coordinates through order $P$ including the omitted ones, $2N+8$ sites suffice for the construction, the prescribed site, recentering and the pair $W,-W$. The zero-coordinate case just tests constants. Since (8) has zero kernel, finitely many evaluation rows give a nonzero maximal minor on the formal space. The exact normalized rows converge entrywise to them by Lemma 2. Their minor remains nonzero for all sufficiently large $a$. This argument also rules out a kernel whose coefficients vary with $a$.

For an algorithm, use $k=P,q=p$, enumerate rational evaluations with (6), rational shifts and lengths through this bound until such a minor is found. Rational points are dense by the full rank parametrization in Section 4 and the limit argument there. Using (9), the rows are rational functions of $a$ with possible denominators from $(a)_{r+p}$ and $2(a-r+1)$, besides constants. Clear them and take a polynomial root bound for the nonzero determinant. Also require $a-1$ at least the list length, $m\ge P+p$, $m>P+1$ and $a>r+p$. Taking maxima over $0\le t\le r$, $0\le p\le G$ proves Theorem 1 in the asymptotic range. This is an effective procedure and need not give a small bound.

## 6. A finite certificate for order three

Let $r=3$ and $p=0,1$. Take $n=4+2p$ specified sites and $a\ge n+1$ odd. Then $m\ge P+p$ for $P=3-t+p$, so we can use $P$ vector coordinates and $p$ auxiliary coordinates. For the kernel test on formal expressions it suffices to polarize in the vector letters. Indeed replacing each $X_j$ by the same linear substitution preserves (6) and commutes with the test. Any nonzero homogeneous expression of vector degree $P$ gives a nonzero multilinear coefficient in $P$ distinct vector letters under such substitutions. To see this, take a nonzero multidegree, split each variable into as many new variables as its degree and take the coefficient in which each occurs once. Identifying them again gives the original expression times a product of factorials.

For $p=0$ the multilinear moment products are indexed by set partitions of $P$ labels. A block $S$ supplies
$$
                       \sum_j w_j^{|S|}\prod_{k\in S}X_{kj} .
$$
For $p=1$ choose also one block of size at least two and replace one $w_j$ in it by $b_j$. The excluded singleton would be the vanishing moment in (6). This enumerates all columns of the formal multilinear test.

Use rows given by (2), (7), (9), with the normalization of Lemma 2, multiplied further by
$$
                    (n+2)!\,(a)_{3+p}(a-2).
$$
Every entry is a polynomial in $a$ of degree at most $5+p$. Indeed only $3+p$ factors can be lost. After a loss of $e$ the falling factorial ratio has degree $3+p-e$. The coefficient of the first Taylor term contributes the linear factor $a-2$ and the second contributes $-(a-1)(\xi+w_i)$ since $2\alpha=(a-1)/(a-2)$. The sites outside the list have multiplicity $a-1-n$, giving at most one further degree. At most $n$ distinct variables occur outside $T$. Thus the factorial clears constant denominators.

For each nonempty column set the [integer certificate](ranks.py) takes four square matrices of these rows. The rows come from specified pseudorandom integer data satisfying (6). All determinant calculations and the ensuing test are exact. With $s$ columns, evaluations at $(5+p)s+1$ consecutive integers determine each determinant polynomial. Values at even arguments simply interpolate the row formula for odd $a$. Discarding nonzero scalar factors, take the primitive greatest common divisor of the four determinants with positive leading coefficient. The [results](ranks.txt) are as follows.

| $p$ | $t$ | $s$ | degree of gcd | minimum coefficient of gcd at $a=n+1+x$ |
|---:|---:|---:|---:|---:|
| 0 | 0 | 5 | 7 | 1 |
| 0 | 1 | 2 | 3 | 1 |
| 0 | 2 | 1 | 3 | 2 |
| 0 | 3 | 1 | 2 | 1 |
| 1 | 0 | 17 | 19 | 1 |
| 1 | 1 | 4 | 3 | 1 |
| 1 | 2 | 1 | 0 | 1 |

For $p=1,t=3$ there is no allowed block. Each gcd is positive throughout $x\ge0$. At each required width at least one maximal minor is nonzero. This proves the two finite statements using (3). The certificate is computer assisted and uses no inference from sampled widths to untested ones without the polynomial bound.

## 7. A family below the first-row cutoff

Let $r\ge3$ be odd, let $a>3r$ be odd, and suppose (1) holds at order $r$ and $g=0$. Put $K=(a-r)/2$. For the weight
$$
          \mu=(2a-r,a+r,a^{a-3}),\qquad
          \lambda=(2a-r+1,a+r+1,(a+1)^{a-3},1)
$$
we have
$$
                  \operatorname{rank}\mathcal L[\mu]\ge p(r),         \tag{11}
$$
where $p(r)$ is the number of partitions of $r$. In particular the bound holds at $r=3$ for every odd $a\ge11$, and eventually at every fixed odd $r\ge3$.

Use the signed cofactors $p_i=(-1)^{i-1}\det(v_1,\ldots,\widehat v_i,\ldots,v_a)$ and put $q_i=p_i v_i$. Write $\ell$ for the first coordinate and $[v,w]$ for the bracket on the first two coordinates. For a symmetric homogeneous scalar polynomial $Q$ of degree $r$ on $m$ variables, form
$$
          F_Q=\sum_{i\ne j}
              \ell(q_i)^{K-r}\ell(q_j)^K
                    Q\big(([q_i,q_s])_{s\ne i,j}\big) .              \tag{12}
$$
Each $q_i$ has multidegree one at every slot, and under permutations they transform by the common sign and the permutation of the list. Thus the total degree $2K+r=a$ in the $q$'s gives the required alternation and multidegrees. The powers of the first coordinate and the brackets give a highest vector at $\mu$ whenever nonzero.

At a collision of the first two arguments only $q_1,q_2$ have nonzero constant terms, proportional to $x,-x$. When the first index of a summand is outside that pair, its first power factor alone gives order $K-r$ and all $r$ brackets vanish to order at least one. When the second index alone is outside, its power gives order $K$. Both orders exceed $r$. For $(i,j)=(1,2),(2,1)$ every bracket has order at least one and the two coefficients of order $r$ agree, since the powers of the two surviving vectors are $K$ each.

Set $x$ to the first basis covector. Write $Z_s=(b_s,w_s)$ and let $y$ be the transverse part of the difference direction $z$. Put $D=\det(w_1,\ldots,w_m)$ and let $D_s$ replace its $s$th column by $y$. The constant values of $q_1,q_2$ are $Dx,-Dx$. By expanding a cofactor the other $q$'s have first coefficients $\pm D_s Z_s$ with common sign. Hence the coefficient of order $r$ of (12) is, up to a nonzero common factor,
$$
                         D^{2K}Q\big((D_s(w_s)_1)_{1\le s\le m}\big).
$$
Choose an invertible transverse frame with all $(w_s)_1\ne0$. The $D_s$ vary freely with $y$ by Cramer's rule. Thus these leading coefficients are independent as $Q$ runs over a basis. There are $p(r)$ of them since $m\ge r$. Applying (1) proves (11).

At this weight the test of $DF$ with its receiver equal to one old argument has zero image because its merged slot has degree $2a-1>\mu_1$. All vectors have zero first derivative, and the determinant of the [previous order test](../leading-collision/Proof.md) would require first row at least $2a$. Thus the ordinary lift has a growing rank lower bound along a sequence of weights invisible to all three tests. This is a lower bound on rank. It leaves open the multiplicities of the full kernel at larger orders.
