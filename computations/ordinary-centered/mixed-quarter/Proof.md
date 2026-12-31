# A quarter-area bound beyond the column $a+2$

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. The argument depends on earlier research drafts. Independent mathematical review and formal verification are pending.

## 1. Statement and inputs

For $1\le a<b$ and $\lambda\vdash ab$ write
$$
 \begin{gathered}
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad L=\log(2a),\\
 B_j=\sum_{i\ge2}(\lambda_i-a-j)_+,\qquad
 J_j=\#\{i\ge2:\lambda_i\ge a+j\},\qquad B=B_2 .
 \end{gathered}
$$
Missing parts are zero. Thus $B_{j-1}=J_j+B_j$.

**Theorem (proposed).** Fix $0<\varepsilon<1/4$. For all sufficiently large $a$, uniformly in $b>a$ and in the height of $\lambda$,
$$
 \boxed{\qquad
   \lambda_2\le a+\frac{\sqrt a}{L^3},\qquad
   B\le(1/4-\varepsilon)a
             \quad\Longrightarrow\quad S\le T .
       \qquad}                                                     \tag{1}
$$
The first row is unrestricted. The area $B$ counts only boxes beyond column $a+2$ below the first row. In particular, rows equal to $a+2$ carry no charge. The onset may depend on $\varepsilon$. The unrestricted conjecture remains open.

The argument develops the [mixed comparison](../mixed-cutoff/Proof.md). Two changes matter. For even $a$ we count occurrences of a *single* one of the two leading letters, using the first part of each remaining label. For odd $a$ at the adjacent gap we center the mixed character at $a+1$. A block of upper triangular substitutions removes the degree-one factors that would otherwise be too expensive.

We use the following earlier results. The calculations involving the mixed groups, the bounds on their labels and the comparison of multiplicities are given here.

* The [moving-column argument](../past-column-two/Proof.md) (MC), in particular the theorem with variable column in §1, the failure estimate in §2, and the independent source bound and large-profile estimate in §3.
* [Two estimates near column $a+2$](../mixed-cutoff/Profiles.md) (Profiles), including the refinement of the profile threshold.
* The [mixed contraction cutoff](../mixed-cutoff/Cutoff.md) (Cutoff), which guarantees positivity after certain factors have been separated.
* The [rational Cauchy identity](../mixed-center/Mixed.md), §1.

Write $S^i$ for a symmetric power, using $h_i$ for its character. If $W$ is an alphabet of representations, $\mathcal S[W]$ is the full symmetric algebra. Multiplication of characters denotes tensor product. We use $[\alpha,\beta]_{X,Y}$ for extraction at $s_\alpha(X)s_\beta(Y)$. All $o$ and $O$ estimates below are uniform for fixed $\varepsilon$.

## 2. Reductions and parameters

Suppose (1) fails. By Pieri, pad $\lambda$ with zeros through row $a$. Put
$$
             q=\lambda_2=a+s,\qquad D_0=100000s+a^{.94}.
$$
The small-excess results cited in MC §1 give $s\ge3$. We have $s\le2^{-36}a$ eventually and $D_0=o(a)$. Apply the moving-column theorem with column parameter $2$ and $B\le a/2$. It disposes of every gap at least three and of gap two for odd $a$. Indeed the gap after the reduction in MC is $\min(b-a,s)$, so any remaining gap is unchanged. For $g=b-a$ the only possibilities on a failure are
$$
 \begin{array}{c|c|c}
       & g & \text{necessary condition}\\ \hline
    a\ \text{even} & 1,2 & B_1>a-2-D_0\\
    a\ \text{odd}  & 1   & J_2-B<D_0 .
 \end{array}                                                       \tag{2}
$$
For even $a$ use the $g=2$ and $g=1$ cases with $B_1\le a-2-D_0$ in MC. For odd $a$ and $g=1$ use its last case.

Choose the even integer $c$ as follows.
$$
 w=\begin{cases}2 & a\ \text{even},\\1 & a\ \text{odd},\end{cases}
 \qquad c=a+w,\quad d=w-g\in\{0,1\},\quad f=s-w=q-c.
$$
Let
$$
 \begin{aligned}
   \kappa&=(c-\lambda_a,\ldots,c-\lambda_2)_+,
       & H&=\ell(\kappa),\\
   \tau&=(\lambda_2-c,\ldots,\lambda_a-c)_+,
       & \Delta&=|\tau|=B_w,\\
   N&=\lambda_1-c,\qquad \delta=(N,\tau),
       & v&=|\delta|=N+\Delta .
 \end{aligned}                                                     \tag{3}
$$
The positive parts are taken entrywise and zeros suppressed. We have $\tau_1=f\le N$ and $|\kappa|=da+v$. The even case in (2) gives
$$
          \Delta=B,\qquad H=a-1-J_2\le B+1+D_0,\qquad
                       \ell(\tau)\le B .
$$
In the odd case it gives
$$
          \Delta=J_2+B\le2B+D_0,\qquad \ell(\tau)=J_2\le B+D_0 .
$$
We need a bound on $H$ in the odd case as well.

## 3. The source and an upper triangular slice

We use MC §3. A profile on $a-1$ independent sites is a multiset of degrees $s-g+j$, $j\ge0$. Let $k$ count the sites with $j>0$. At these degrees take one exterior power per site on a space of dimension $q$. For the group of $m$ sites at degree $u$ take the symmetric power $S^m$ of $\Lambda^u$ if $q+u$ is even and its exterior power otherwise. Write $M_\alpha$ for the multiplicity at
$$
                \sigma',\qquad \sigma=(q-\lambda_a,\ldots,q-\lambda_2)
$$
in the resulting product for profile $\alpha$. A prime on a partition denotes transposition. The independent source bound is $S\le\sum_\alpha M_\alpha$. Only profiles of total degree $|\sigma|$ matter. By MC §2 the size estimate needed in its §3 holds on a failure under $B\le a/2$. Its profile estimate makes the sum with $k\ge D_0$ or largest degree at least $D_0$ at most $o(1)T$. Thus some profile with $k<D_0$ has $M_\alpha>0$.

Split the letter space as $F\oplus W$ of dimensions $f,c$ in this order. The required weight is
$$
          \sigma'=(a-1-\tau'_f,\ldots,a-1-\tau'_1,\ \kappa') .
$$
A highest vector remains highest for the two diagonal blocks. We will use this to bound the multiplicity from above. In the case $d=0$ we can first remove some components of the degree-$f$ sites without losing any highest vectors.

**Slice at $d=0$.** A site with $j=0$ has degree $f$ and $q+f$ is even. Such sites form a symmetric power of $\Lambda^f(F\oplus W)$. Use its polynomial algebra of generators, with other site degrees included as tensor factors. Let $U$ be the generator $e_1\wedge\cdots\wedge e_f$ in $\Lambda^f F$. Let $A_{ij}$ be the generators obtained by replacing $e_i$ in this expression by a basis vector $w_j$ of $W$ in the same position. Projection by setting every $A_{ij}$ to zero is injective on the highest vectors.

Indeed the upper block matrices fixing $F$ and sending $w_j$ to $w_j+\sum_i z_{ij}e_i$ act by
$$
                          A_{ij}\longmapsto A_{ij}+z_{ij}U.
$$
They fix every highest vector. In that identity substitute $z_{ij}=-A_{ij}/U$ after localization at $U$. This substitution is permitted because the entries are commuting polynomials after localization, and the identity for arbitrary complex $z_{ij}$ holds coefficientwise. The other generators and tensor factors may also transform. If the projection was zero, every term had a factor from the $A_{ij}$, so the transformed expression is zero. Multiplication by $U$ is injective on the full polynomial algebra tensored with the other factors, proving the claim. This applies in the given homogeneous degree, including degree zero. The projection is block-equivariant since the omitted summand is exactly $\Lambda^{f-1}F\otimes W$ of the degree-$f$ alphabet.

**Two ordinary alphabets.** Twist the $F$ block by $\det(F)^{-(a-1)}$, using one inverse determinant per site. Each site of degree $f+d+j$ splits by the number $m$ of omitted $F$ letters into
$$
              \Lambda^i W\otimes\Lambda^m F^*,\qquad
                        i=d+j+m,\quad 0\le m\le f.
$$
The $F$ label after twisting is dual to $\tau'$. Transpose in both alphabets to count $\kappa,\tau$ on ordinary letters $X,Y_*$ of dimensions at least $H,\ell(\tau)$, respectively. To check parity, twist the polarized letter permutations in each alphabet by sign. This transposes the two Specht labels and adds $i+m$ to the site symmetry exponent on each equal group. The resulting exponent is
$$
           q+(f+d+j)+i+m=q+f+2(d+j+m)\equiv c\equiv0\bmod 2 .
$$
The determinant twist itself is by ordinary one-dimensional factors. The requested labels fit the original dimensions before transposition and the chosen dimensions afterwards, so their multiplicities are preserved. This is the transposition argument of MC §3 applied to each alphabet.

We obtain the following upper bound on $M_\alpha$. Sum the joint $\kappa,\tau$ multiplicities over all multisets of factors
$$
                   h_i(X)h_m(Y_*),\qquad i=d+j+m,                  \tag{4}
$$
with the specified $j$-multiset of $\alpha$, omitting $(j,m)=(0,1)$ when $d=0$. Each group of $e$ equal pairs $(i,m)$ contributes $h_e[h_i(X)h_m(Y_*)]$. The direct sum rule for powers gives these groups once per multiset, and $(i,m)$ recovers $j$. At a nonzero joint coefficient
$$
                   \sum m=\Delta,\qquad \sum j=N+d .
$$
Call the $(j,m)=(0,0)$ positions ground positions. For $d=0$ their factors are scalars. At most $k+\Delta/2$ positions then contribute positive $X$ degree, by the slice. Pieri gives $H\le k+\Delta/2$. In particular the nonzero profile with $k<D_0$ in the odd case gives $H\le B+o(a)$.

In both parities we have proved
$$
 H\le B+o(a),\quad \ell(\tau)\le B+o(a),\quad
    (H+g)+\ell(\delta)\le (1/2-2\varepsilon)a+o(a).                 \tag{5}
$$
At least $a-1-H$ of $\lambda_2,\ldots,\lambda_a$ are at least $c$, hence at least $.7a$ are at least $a$ eventually. Also $B_0\le2(a-1)+B\le3(b-1)$ and $a\le q\le2a$. We may use Profiles §1 with $.7a$ in place of $.9a$. In its proof that hypothesis is used only for $\lambda'_j-1\ge (b-1)/2$ on the first $a$ columns, which still holds. Thus
$$
                             \lambda_1=O(aL).                     \tag{6}
$$

## 4. Mixed characters and two extraction rules

Use $X,Y$ of dimensions $H+g,\ell(\delta)$. Write $Y=1+Y_*$ when branching off the first letter and setting it to one. Put
$$
 \mathcal E(XY)=\prod_{x\in X,\ y\in Y}(1-xy),\qquad
 \mathcal F_{l,h}^{C}
   =\mathcal E(XY)\,h_l\left[\sum_{p=h}^C h_p(X)h_{p-h}(Y)\right].
$$
The upper bound $C$ may be infinite at fixed degrees. By rational Cauchy,
$$
         S=[\kappa,\delta]_{X,Y}\mathcal F_{a,d}^{\infty},
    \qquad T=[(c^g,\kappa),\delta]_{X,Y}\mathcal F_{b,w}^{\infty}.  \tag{7}
$$
Indeed on $l$ sites of inner degree $e$, ordinary Cauchy gives the invariant multiplicity in weight $(e^l)$ of the representation of type $\lambda$ on the sites. Dualize and twist by $\det^c$, preserving the invariant multiplicity since $c$ is even. The weight becomes $((c-e)^l)$, the positive label records deficits below $c$, and the negative label records excesses. The deficits on $b$ sites include $g$ further parts $c$. In the rational Cauchy identity, taking weight $c-e$ on one site gives the alphabet $\sum_{p\ge c-e}h_p(X)h_{p-(c-e)}(Y)$. Taking site invariants gives (7). The dimension sum in (5) suffices for the identity. We may specialize to smaller ranks whenever the desired labels fit.

We record the formulas for the first one or two $X$ rows. Take $C\ge3$ and a $Y$ label $\eta$ of size $U$. In the formulas $\nu$ is the rest of the $X$ label and $Z$ is the corresponding remaining alphabet. Empty first parts are read as zero.

**One row, $h=1$.** For desired $X$ type $(p_0,\nu)$ with $p_0+|\nu|=l+U$, define
$$
       \mathcal A_C^{(1)}
           = h_2(Z)Y+
                \sum_{p=3}^C\sum_{u=0}^p h_u(Z)h_{p-1}(Y).
$$
Then
$$
 [(p_0,\nu),\eta]_{X,Y}\mathcal F_{l,1}^C
                =[\nu,\eta]_{Z,Y}\mathcal S[\mathcal A_C^{(1)}]
                       \qquad\text{if } 2U\le p_0.                \tag{8}
$$
To prove this, the difference of the two letter degrees counts sites, so we can use the full symmetric algebra. Split $X=x+Z$ in the Weyl alternant, inserting $\mathcal E(Z/x)$, and remove the factor $(1-x)^{-1}$. At the specified $Z,Y$ degrees the remainder is a finite Laurent polynomial in $x$, with largest exponent at most $2U$. Indeed every positive $x$ power remaining uses at most two per $Y$ letter. Thus extraction at $x^{p_0}$ after restoring the factor amounts to setting $x=1$ in the remainder. The linear $Z$ generators cancel $\mathcal E(Z)$, and the generators $(1+Z)Y$ inside $h_2(1+Z)Y$ cancel $\mathcal E((1+Z)Y)$. This gives (8).

**Two rows, $h=2$.** Write $X=P+Z$ with $P$ binary. In isotropic coordinates of $\mathrm O_2$, the two letters of $P$ have torus weights $1,-1$ and reflection interchanges them. Let $V_j$ be the span of their two pure $j$th powers for $j>0$, and $V_0$ the trivial line. Set
$$
 \mathcal A_C^{(2)}
   = h_2(Z)+(V_3+V_2 Z+P h_2(Z)+h_3(Z))Y
      +\sum_{p=4}^C\sum_{u=0}^p h_{p-u}(P)h_u(Z)h_{p-2}(Y).
$$
For type $(c,c-t,\nu)$ with $2c-t+|\nu|=2l+U$ we have
$$
 [(c,c-t,\nu),\eta]_{X,Y}\mathcal F_{l,2}^C
    =[\nu,\eta]_{Z,Y}
        \left(h_t(P)\mathcal S[\mathcal A_C^{(2)}]\right)^{\mathrm O_2}
        \quad\text{if}\quad t+\nu_1+2U+\eta_1\le c.               \tag{9}
$$
Here $c$ is even. We give the argument to explain the dependence on the first parts $\nu_1,\eta_1$.

The difference of the letter degrees counts twice the number of sites. Use the full symmetric algebra and split the Weyl alternant, inserting $\mathcal E(ZP^*)$ with inverse binary letters. To extract binary type $(c,c-t)$ we may multiply by $h_t(P)$ and extract $\det(P)^c$. Temporarily remove $\mathcal S[h_2(P)]$. Its expansion is the sum of the binary irreducibles with two even nonnegative parts, each once, as follows directly from the two-letter product. The determinant extraction after restoring this factor sums the multiplicities of rational binary labels with both parts even and first part at most $c$ in the remainder.

Fix the $Z,Y$ labels $\nu,\eta$ in that remainder. It is finite there, since all remaining generators spend $Z$ or $Y$ degree and the exterior and auxiliary factors are finite. Count only the first binary coordinate $x$.

* The auxiliary $h_t(P)$ contributes at most $t$ and the Weyl cross terms contribute nonpositive powers.
* The mixed quadratics using $x$ give $\mathcal S[xZ]$. Their count is at most $\nu_1$, since choosing $j$ of them gives $h_j(Z)$.
* Among generators of positive $Y$ degree only $x^3Y$ can contribute more than two $x$ letters per $Y$ letter. Each occurrence costs one $Y$ letter and adds one above that bound. Their count is at most $\eta_1$ since choosing $j$ gives $h_j(Y)$. Indeed $p\le2(p-2)$ for $p\ge4$, and each factor in $\mathcal E(XY)$ uses at most one $x$ per $Y$ letter.

The last two bounds use Pieri with polynomial factors in $Z,Y$. They hold termwise also in the alternating products. Thus the maximum first coordinate is at most $t+\nu_1+2U+\eta_1$, and under (9) the cutoff on binary labels is automatic.

For a rational binary label $(u,v')$, the representation $\det(P)^{v'}S^{u-v'}P$ has a torus fixed line precisely when $u-v'$ is even. Reflection acts there by $(-1)^{v'}$. Thus summing the even-part multiplicities amounts to taking $\mathrm O_2$ invariants. Restrict first. Since $P^*\simeq P$ on $\mathrm O_2$, the mixed quadratics cancel $\mathcal E(ZP^*)$. Also $h_3(P)=V_3+P$ and $h_2(P)=V_2+1$, so the summands $(P+Z)Y$ in the cubic alphabet cancel $\mathcal E((P+Z)Y)$. This proves (9).

## 5. When $N\le\varepsilon a/2$

**Case $d=0$.** In this case $|\kappa|=v$. Every factor except the scalar at degree zero in the source uses some $Y$, so $v\le a$ makes the site limit automatic by filling with scalars. The degree-one alphabet cancels $\mathcal E(XY)$. The required source coefficient is that at $\kappa,\delta$ in
$$
                        \mathcal S\left[\sum_{i\ge2}h_i(X)h_i(Y)\right].
$$
For $w=g=1$ apply (8) on the target with $p_0=c$, $\nu=\kappa$, $\eta=\delta$. Indeed $2v\le4B+\varepsilon a+o(a)<c$. The terms $p=i+1,u=i$ supply the source alphabet. For $w=g=2$ apply (9) with $t=0,\nu=\kappa,\eta=\delta$, since $\kappa_1+2v+N\le4v\le4B+2\varepsilon a<c$. Use $p=i+2,u=i$ and the invariant line in $h_2(P)$, again supplying the whole alphabet. In both cases $\dim Z=H$ suffices.

**Case $d=1$.** Here $w=2,g=1,\Delta=B$. Write $\kappa=(c-t,\nu)$. A nonzero source requires $c-t\ge a-v$, since any term in (7) at $Y$ degree $v$ uses at least $a-v$ linear $X$ sites and hence contains that symmetric power as a factor. This argument is termwise even in the presence of $\mathcal E(XY)$. We have $v\le(1/4-\varepsilon/2)a$ and $a-v>2v$. Thus the source is given by (8) with $p_0=c-t,\eta=\delta$, and $|\nu|=v+t-2$. For this extraction use $H$ letters on the source so that the remaining $Z$ has dimension $H-1$, as on the target.

We claim that (9) applies to the target. Consider any nonzero source contribution after (8), taking $n$ generators with repetitions, including $z$ from the $h_2(Z)Y$ summand. Each of the other generators costs at least two in $Y$. Consequently
$$
          2n-z\le v,\qquad t=|\nu|-v+2\le n+2.
$$
The first coordinate in $Z$ is at most $n+v-z+N$. In fact each generator at index $p$ uses at most $p$ letters of $Z$, and their total allowance is $n+v$. Among the $z$ quadratic generators at most $N$ can use the first coordinate twice, since those choices supply a factor $h_j(Y)$ with $j\le\delta_1=N$ by Pieri. If $Z$ has dimension zero the first-part bound is automatic. Thus
$$
    t+\nu_1+2v+N
       \le 4v+2+2N=4B+6N+2<c.
$$

To compare (8) with (9), map each source summand of index $i$ and $Z$ degree $u$ to $p=i+1$ with the same $Z$ and $Y$ factors. At $i=2,u=2$ take the binary factor $P$. At $i\ge3$ use $V_0$ or $V_1$ in $h_{p-u}(P)$ according to parity. Distinct summands stay distinct. For $e$ copies of a chosen factor $V_j M$, the one-row Cauchy summand supplies $S^e V_j\otimes S^e M$, keeping the two other alphabets together in $M$.

The chosen binary factors, including $h_t(P)$, are symmetric powers of $P$ or trivial. Their total order has parity $t+v-|\nu|\equiv0\bmod2$. Choose a monomial of weight zero in each even order and choose weights $1,-1$ equally often in the odd orders. Their product has nonzero reflection average, because reflection permutes these monomials with positive sign. This gives an invariant for each source multidegree and proves $S\le T$ in this case.

## 6. Separating the high sites when $N>\varepsilon a/2$

Use the thresholds
$$
       D=\sqrt a\,L^{5/2},\qquad C=\left\lceil\sqrt a/L^{11/4}\right\rceil .
$$
Then $C>f+10$ eventually, $CD=o(a)$, $Df=o(a)$ and $D/C=O(L^{21/4})$. By (6) and Profiles §2 the sum of the independent source multiplicities at $k\ge D$ or largest degree at least $D$ is at most $o(1)T$. Use (4) on all remaining profiles. They satisfy $k<D$ and every $j<D$.

Let $\gamma$ be the multiset of degrees $i>C$ in (4), ignoring $m$, and put $r=\ell(\gamma)$. Each such site has $j>0$, and the sum of $j$ over sites with $i\le C$ is at most $CD$. Since $\sum j=N+d$, eventually
$$
             \frac{\varepsilon a}{3D}<r<D,\qquad
                   f=o(r),\qquad 1+D/C=o(r).                      \tag{10}
$$

On the target expand (7) by the profile of $X$ degrees above $C$. Each term at total $X$ degree $wb+v$ is a genuine character by Cutoff §4. Indeed this total is $O(aL)$ by (6), so every possible profile leaves $l=b-O(aL/C)=a-o(a)$ sites of degree at most $C$. The total $X$ degree $A$ left there is $O(aL)$. In Cutoff (1) use $l$ sites and $K=L^2$. Its left side is $(1/2-o(1))a$. The error terms $A/(2C)$ and $(A+l)\sqrt{K(C+1)}/C$ are $o(a)$, while (5) bounds the sum of dimensions by $(1/2-2\varepsilon)a+o(a)$. The total degree is less than $b(C+1)$ eventually. This proves positivity for all high profiles, so those needed in (10) may be used on their own.

For such a $\gamma$ the target term is the product
$$
  W_\gamma(X,Y)\,\mathcal F_{b-r,w}^{C},\qquad
  W_\gamma=\prod_{i>C} h_{n_i(\gamma)}[h_i(X)h_{i-w}(Y)],            \tag{11}
$$
where $n_i(\gamma)$ is the count of $i$. On putting $Y=1+Y_*$, its high factor contains every high product of (4) at that profile, with separate summands for the different $m$ counts. This follows from $h_{i-w}(1+Y_*)=\sum_{m=0}^{i-w}h_m(Y_*)$ and $i-w\ge f$. We will carry out this substitution in §9, after extracting the low character.

For a low source $X$ label $\rho$ contributing to $\kappa$, we have $\rho\subseteq\kappa$ and $|\rho|=|\kappa|-|\gamma|$. Use low target label $(c^g,\rho)$. For every high $X$ label $\xi$ the Littlewood–Richardson coefficients satisfy
$$
          c^\kappa_{\rho,\xi}
            =c^{(c^g,\kappa)}_{(c^g,\rho),\xi}.                   \tag{12}
$$
Indeed the skew diagrams are translates. We keep the $Y$ character carried by each high $X$ multiplicity space. Distinct $\rho$ yield different low target labels.

Write
$$
 \begin{aligned}
    U_0 &=\sum_{i\ {\rm low}}(i-d)=v+d-|\gamma|+dr
                          \le\Delta+CD,\\
    U &=v-|\gamma|+wr=U_0+gr-d .
 \end{aligned}                                                     \tag{13}
$$
The sum is over sites with repetition. The first equality after the sum uses $a-1-r$ low source sites of total $X$ degree $da+v-|\gamma|$. Its bound uses $i-d=j+m$. The low target $Y$ degree is $U$.

For the next estimate, a $Y$ label $\eta$ of size $U$ can contribute after (11) if
$$
            [s_\delta(Y)]\left(s_\eta(Y)\cdot\big([s_\xi(X)]W_\gamma(X,Y)\big)\right)>0
$$
for some high $X$ label $\xi$. This condition is independent of whether $\eta$ occurs on the low sites. Every such $\eta$ satisfies
$$
                   \eta_1\le U-\Delta+rf=o(a).                    \tag{14}
$$
In fact the high groups are summands of tensor products of $r$ one-row factors in $Y$. Thus $\delta$ must be obtainable from $\eta$ by $r$ horizontal strips. Iterating the interlacing condition gives $\eta_i\ge\delta_{i+r}$, so $\sum_{i\ge2}\eta_i\ge\Delta-rf$. Now use (10), (13) and $Df=o(a)$. This bound concerns all relevant labels before any branching in $Y$.

## 7. The low labels

Fix $\gamma,\rho$ with a nonzero source contribution. In the cases $d=0$, the low ground factors are scalars. The low source uses the type $\nu=\rho$ of size $U_0$. For $w=1$ we can use (8) for the low target at $p_0=c$, since
$$
                    2U\le 4B+o(a)<c .
$$
For $w=2$ we use (9) with $t=0$. Here $\Delta=B$, and $\nu_1+2U+\eta_1\le4B+o(a)<c$, even using $\eta_1\le U$. In either case $Z$ has dimension $H$.

Suppose $d=1$, so $w=2$, $\Delta=B$. Write $\rho=(c-t,\nu)$, making the low target type $(c,c-t,\nu)$. Let $n$ be the number of nonground low source sites in a contributing term. They give a product character $Q(X,Y_*)$ of $X$ degree $n+U_0\le2U_0$. The ground factor is $h_e(X)$ with
$$
              e=a-1-r-n>2U_0,\qquad c-t\ge e,\qquad t\le3+r+n.
$$
These inequalities use $U_0\le B+o(a)$ and Pieri. We have
$$
           [s_\rho(X)]\,h_e(X)Q(X,Y_*)
                   =[s_\nu(Z)]Q(1+Z,Y_*).                         \tag{15}
$$
For each label in $Q$, branching off a single letter gives exactly the interlacing conditions from horizontal Pieri. The extra upper bound $c-t$ on that label's first part is automatic by the degree bound. The $H$ letters in $1+Z$ suffice since the interlacing labels have length at most $\ell(\rho)\le H$.

We need a stronger bound than $|\nu|\le2U_0$ for the use of (9). Let $z$ count the low sites $(i,m)=(2,1)$ and $z_0$ count $(2,0)$. We have
$$
               2n-z\le U_0+z_0,\qquad z_0\le k<D .
$$
Indeed every other nonground site contributes at least two to $U_0$. The first coordinate of any $X$ label in $Q$ that can contribute to $\tau$ in the other alphabet is at most $n+U_0-z+f$. To see this, among the $z$ sites of the first kind, choosing $j'$ copies of the square of this coordinate gives a factor $h_{j'}(Y_*)$. Hence $j'\le\tau_1=f$ by Pieri. Each other site among those $z$ contributes at most one in that coordinate, losing at least $z-f$ from their total allowance $2z$. This bound also follows by splitting the alphabet $h_2(X)Y_*$ at its pure square and using the direct sum rule. By interlacing, $\nu_1$ is at most the first part of that label. Therefore
$$
             t+\nu_1\le 2U_0+3+r+z_0+f\le2B+o(a).
$$
This is a bound on the fixed $\rho$ once it has any nonzero source contribution. It follows from (13) and (14) that $t+\nu_1+2U+\eta_1\le4B+o(a)<c$ for **every** $\eta$ that can contribute after the high factors are restored. Thus (9) may be used for exactly the coefficients needed in (11).

In all cases the nonground low factors after (15), or directly at $d=0$, are of the form
$$
 \begin{gathered}
 h_u(Z)h_m(Y_*),\qquad d+1\le i\le C,\qquad 0\le m\le\min(f,i-d),\\
     u=i\quad(d=0),\qquad 0\le u\le i\quad(d=1).
 \end{gathered}                                                     \tag{16}
$$
Keep the index $i$. A group with a fixed triple $(i,u,m)$ uses the symmetric power of the product in (16). At $d=1$ this is precisely the direct sum expansion of (15). At $d=0$, $i=1$ requires $m=0$ by the slice. The number of ground sites is determined by $a-1-r$ and the nonground count.

## 8. Supplying the low factors twice

We will work with the right sides of (8) or (9), initially retaining the full $Y$ alphabet. Group (16) by $(i,u)$ before recording $m$ and let $e_{i,u}$ denote the counts. Use only lists with the required $Z$ degree $\sum e_{i,u}u=|\nu|$ and with $\sum e_{i,u}(i-d)=U_0$. We construct at least two copies of a character
$$
                         D_*(Z,Y)\,h_R(Y),\qquad R\ge f,            \tag{17}
$$
for each list in the applicable symmetric algebra, including the binary invariants when needed. Here $R$ is determined by making the total $Y$ degree $U$. After substituting $Y=1+Y_*$ in $D_*$, the different $m$ counts will be separate summands. We will ensure that different lists remain distinct.

### 8.1. Two leading rows

Suppose $w=2$. In $\mathcal A_C^{(2)}$ assign to each pair $(i,u)$ a distinct summand
$$
         V_h\,h_u(Z)h_{p-2}(Y),\qquad
                  m\le p-2\le i-d,\qquad 0\le h\le3 .              \tag{18}
$$
The lower bound holds for every allowed $m$ for the pair. At $p\ge4$ the available $h$ in $h_{p-u}(P)$ are $p-u,p-u-2,\ldots$ down to $0$ or $1$. At $p=3$ the available $h$ equals $3-u$ for $0\le u\le3$.

At $d=0$ take $p=i+2$ for $i\le C-2$ and $p=i$ otherwise. Use $h=2$ at $i=1$ and $h=0$ at larger $i$. Here $u=i$, and $C>f+10$.

At $d=1$, let $F_0=f+7$. Take $p=i+1$ at $2\le i<F_0$ and also at $(i,u)=(F_0,F_0-1)$. Use $p=i$ otherwise. At $p=3$ use $h=3-u$. At $p\ge4$ take the smallest available $h$. If two pairs have the same $(p,u)$, increase $h$ by two for the larger $i$. The repetitions occur exactly at $p=F_0,u\le F_0-2$ and at $p=F_0+1,u=F_0-1$. Here $p-u\ge2$, so the larger $h$ exists. Unshifted positions have $p-2\ge f$.

For each assigned summand the one-row Cauchy component supplies $S^{e_{i,u}}V_h$ times $h_{e_{i,u}}[h_u(Z)h_{p-2}(Y)]$. Put
$$
     D_*=\prod_{i,u}h_{e_{i,u}}[h_u(Z)h_{p-2}(Y)],\qquad
     R=U-\sum_{i,u}e_{i,u}(p-2)\ge gr-d .
$$
The choices $(p,u,h)=(4,0,4),(5,0,3),(6,0,2)$ have not been used. With respective counts $b_4,b_3,b_2$ satisfying $2b_4+3b_3+4b_2=R$, these supply
$$
                \bigotimes_{h=2}^4 S^{b_h}V_h\quad\text{times }h_R(Y).
$$
Indeed take the one-row Cauchy components, then use the surjective multiplication of the ordinary $Y$ symmetric powers and complete reducibility. By (10), $R\ge f$ and $R\to\infty$ uniformly.

In each assigned $S^{e_{i,u}}V_h$ choose a monomial of weight zero for even count or $h=0$, and either weight $\pm h$ otherwise. Use $h=1$ in this rule for $h_t(P)$. Choosing signs successively to decrease the absolute value of the sum gives a total weight $z$ of absolute value at most three. We have $z\equiv R\bmod 2$, by $h\equiv p-u\bmod2$, $\sum e_{i,u}u=|\nu|$ and $2c-t+|\nu|=2(b-r)+U$.

Use weights in the unused $V_3,V_2$ to correct by $-z$. Their cost in $Y$ degree is zero for $z=0$, three for $|z|=3$, four for $|z|=2$, and seven for $|z|=1$ by taking opposite signs. The remaining cost is even and eventually at least $24$. Use opposite-weight pairs in $V_4,V_3$ at costs four and six. Taking the number of cost-six pairs between zero and three in the required parity gives at least two choices. Each final weight-zero monomial has nonzero reflection average, since reflection exchanges the isotropic powers and fixes the invariant quadratic. This proves (17) twice. The two choices have different counts among the three unused summands.

### 8.2. One leading row

Suppose $w=1$, so $d=0$ and $u=i$. For $2\le i<C$ use $p=i+1,u=i$ in $\mathcal A_C^{(1)}$. At $i=C$ use $p=C,u=C$. These assigned summands have $m\le p-1\le i$. Take their symmetric powers with the given counts.

There may also be $e=e_{1,1}$ occurrences of $i=1$. All have $m=0$, $j=1$, so $e<D$ and the joint factor needed is $h_e(Z)$. Divide $e$ into blocks of size $C-2$ and a last smaller positive remainder when needed. For each size $l'$ use $p=l'+2,u=l'$ with multiplicity equal to its block count. This is a summand of $\mathcal A_C^{(1)}$ since $1\le l'\le C-2$. Its index difference $p-u=2$ distinguishes it from the ordinary choices above. Write $D_*$ for the product of the assigned symmetric powers, including these blocks. After $Y=1+Y_*$ the block factors with $m=0$ contain $h_e(Z)$, because multiplication from the product of the symmetric powers of $h_{l'}(Z)$ onto $h_e(Z)$ is surjective. The block counts determine $e$.

The extra cost of the blocks over $e$ is $\lceil e/(C-2)\rceil=o(r)$ by (10). Thus $R=U-\deg_Y D_*\ge r-o(r)\ge f$ and $R\to\infty$. The summands with $p=3,4$ and $u=0$ are unused. They provide $h_R(Y)$ in at least two ways, using $2x+3y=R$ with $0\le y\le3$ of the required parity and applying symmetric multiplication as before. This proves (17) twice also in this case.

## 9. Keeping the multiplicities separate

In both constructions the assigned summands record the entire list of $e_{i,u}$ independently of the counts used to complete $R$. Symmetric powers of a direct sum preserve these separate multidegrees. In the binary case each summand is stable under $\mathrm O_2$, so taking invariants preserves the distinction as well.

For any homogeneous polynomial character $D(Y)$ of degree $v-R$, with other alphabets allowed as coefficients,
$$
         [s_{(N,\tau)}(Y)]\,h_R(Y)D(Y)
                =[s_\tau(Y_*)]D(1+Y_*)\qquad(R\ge\tau_1).          \tag{19}
$$
For a summand $s_\xi$ in $D$, the rule on the right is interlacing $\xi_i\ge\tau_i\ge\xi_{i+1}$. Pieri on the left asks also for $\xi_1\le N$. This follows from
$$
              \xi_1\le v-R-(|\tau|-\tau_1)=N+\tau_1-R .
$$
Thus only the first part of $\tau$ is relevant for this rule.

For clarity fix $\gamma,\rho$ and a high $X$ label $\xi$. Put $W_{\gamma,\xi}(Y)=[s_\xi(X)]W_\gamma(X,Y)$. For either version of (17) the contribution available in the target for each copy is at least
$$
 c^{(c^g,\kappa)}_{(c^g,\rho),\xi}\,
     [\nu,\delta]_{Z,Y}\,W_{\gamma,\xi}(Y)\,D_*(Z,Y)h_R(Y).        \tag{20}
$$
At two leading rows this follows by applying (9) separately at **every** low $Y$ label contributing to $\delta$ with $W_{\gamma,\xi}$. The other labels contribute zero on multiplying by that high factor, so the right side of (9) can be used as a whole in (20). At one leading row use (8). The nonnegative low characters from Cutoff allow restriction to the selected low $X$ types.

Use (19) on (20), since $|\gamma|-wr+U=v$. The high factor supplies all high products of (4) after branching. In $D_*$ the factors from (18), or the ordinary assignments in §8.2, give precisely the needed copies of (16) by choosing their $m$ values in $h_{p-w}(1+Y_*)$. For each choice of counts the symmetric power is taken on the whole tensor product $h_u(Z)h_m(Y_*)$. Distinct $m$ counts give separate summands by the direct sum rule. The special blocks in §8.2 use only $m=0$ and supply the one additional factor $h_e(Z)$. We can keep just the summands satisfying the original restrictions on $j=i-d-m$.

The high $X$ coefficients in (20) agree with the source by (12). Thus restoring the high factors and summing over $\xi$ supplies the required source multiplicities twice. Different $\rho$ were matched to distinct low $X$ types, different lists in (17) were distinguished by their multidegrees, and different high profiles lie in the positive sum (11). The ground count on the source is fixed by the number of other sites. Hence there is no repetition of a target contribution in this count.

The remaining independent source profiles together contribute at most $T/2$. With the large-profile estimate from §6 we get $S\le(1/2+o(1))T$, contradicting the assumed failure. The small-$N$ case was proved in §5. This proves (1). $\square$

## 10. Reproducible checks

Run the following in this directory with Python 3.10 or later and assertions enabled. The scripts use the standard library.

```sh
set -eo pipefail
for name in shear extractions pairs allocations
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
```

* [The slice check](shear.py) builds the cross-block raising operators on 16 tensor products with symmetric and exterior groups. On the columns killed by the projection the combined operator has full column rank in all cases, covering 9575 columns in total modulo $1000003$. It compares the projected two-block characters against the ordinary symmetric groups after both transpositions, and checks the upper bound against the full highest multiplicities. See the [transcript](shear.txt).
* [The extraction check](extractions.py) compares the mixed Euler product and Weyl alternant with direct enumeration of the alphabets in (8) and (9), using two variables each in $Z,Y$. For the binary invariants it counts the torus weight-zero dimension and reflection trace separately. The [transcript](extractions.txt) includes 4244 one-row and 26275 two-row tests. Of the latter, 1440 lie beyond the bound $t+3U+|\nu|\le c$, including 1411 nonzero coefficients. It also gives failures of the identities outside the sufficient bounds.
* [The ordinary examples](pairs.py) use the routines in the extraction check and an additional calculation for minimum degree zero. The [transcript](pairs.txt) covers 787 finite pairs of ordinary coefficients computed from (7) in the three cases of §5. In 537 of the comparisons the source is positive, and in 268 the source multiplicity exceeds one.
* [The allocation check](allocations.py) exercises the encodings at both floors, checks distinctness and degree costs, and recovers the original counts from the assigned summands after branching. The [transcript](allocations.txt) includes 2124 synthetic profiles, 10743 blocks for the linear factors and 2691 binary correction checks.

The computations test the individual arguments at finite parameters. The profiles are not required to carry highest vectors. The examples do not specify an onset for (1).
