# A quarter of a second row at even widths

Research draft of 26 December 2026, developed with OpenAI Codex. We study ordinary characteristic-zero multiplicities over $\mathbb C$. This draft and its earlier project inputs await independent mathematical review and formal verification.

## 1. Bounds

Let $1\le a<b$ with $b$ even, and $\lambda\vdash ab$. We may restrict to length at most $a$ by Pieri and pad by zeros. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 q=b-a,\quad d=q+1,\quad e=\lambda_a .
$$
The number of boxes moved from the rectangle $(b^a)$ is
$$
                M=\sum_i(\lambda_i-b)_+=b-e+g,\qquad
                g=\sum_{i<a}(b-\lambda_i)_+ .
$$

**Theorem 1.** For each fixed $\epsilon>0$, uniformly in $a$, for all sufficiently large even $b$,
$$
                   \boxed{\quad M\le(5/4-\epsilon)b
                          \quad\Longrightarrow\quad S\le T .\quad}               \tag{1}
$$
For a finite version, set $U=\lceil8M^{2/3}\rceil$. The following suffices at even $b$ without another cutoff.
$$
                         \boxed{\quad b\ge 4g+256d^2 U+13q .\quad}              \tag{2}
$$
The constants in (2) deliberately allow slack. At gap one the [adjacent result](../column-derivatives/Proof.md) gives the sharper $b\ge3g+10$.

**Structure of the proof.** Write the positive shortfalls from $b$ in the first $a-1$ rows in decreasing order as $\gamma$. Put $l=\ell(\gamma)$, so $|\gamma|=g$. When $l$ is small we can keep track of it in the [missing-column argument](../missing-columns/Proof.md). When $l$ is large we use $\gamma_1\le g-l+1$ and construct four independent copies of an enlarged source space. We include the long deficit $b-e$ in a core of $q+1$ letters. This costs an extra degree in the core character compared with the degree difference at a site. The [determinant lemma](Core.md) handles exactly this difference. We use the contraction steps of the [odd-width lift](../staged-lift/Proof.md) with a separate reserve for each family of equations.

The proof of (2) treats $l\le 2g/3$ and $l\ge 2g/3$ separately. In the latter range, at $q\ge2$ with $e<13q$, we obtain the stronger $T\ge2S$ under (2). Both estimates hold at the meeting point. For odd $b$ the [previous comparison](../missing-columns/Proof.md) covers $(6/5-\epsilon)b$ moved boxes for sufficiently large $b$. The unrestricted conjecture remains open in this work.

### Passage to all gaps

To deduce (1), assume $M\le(5/4-\epsilon)b$ and let $b$ grow. By [disjoint transfer](../disjoint-transfer/Surplus.md) we may assume $e<13q$. By equality at $a=1$ and [quadratic stabilization as used in the rectangle draft](../rectangle-window/Comparison.md#1-how-far-the-boxes-move), take $a>\sqrt b$. If $q\ge b^{1/8}$, use $N=ab-M\ge(a-2)b$. Since $\max(a,q)\ge b/2$, we have $qN/b^2\ge b^{1/8}/4$ eventually. Apply [Theorem A of the interpolation draft](../slot-interpolation/main.tex), whose sufficient condition is $qN/b^2\ge\exp(C\sqrt{\log b})$ for a fixed absolute $C$ and sufficiently large $b$.

For $q<b^{1/8}$ we have $d^2 U=O(b^{11/12})$ and $g\le(1/4-\epsilon)b+13q$. Thus (2) applies eventually, uniformly in this range. No practical onset is asserted for (1).

## 2. The profile estimate

Prove (2). We may take $q\ge2$ by the adjacent result and $e<13q$ as above. In particular
$$
                   M>5g+256d^2 U,\qquad b\ge 4g+13q,\qquad
                   U\ge d,\quad e\le U .                                      \tag{3}
$$
Indeed $M>0$, and $M>256d^2 U$ gives $M^{1/3}>2048d^2$. This also makes $M/U>4d^2$.

Let $\alpha$ record the excesses from $b$ and put $\beta=(b-e,\gamma)$. Use the [profile reduction and splitting inequality](../missing-columns/Proof.md#5-counting-all-splits-at-once). A profile $\rho$ is a partition of $M$ into parts $t_i\ge2$. The number $H(\rho)$ is the multiplicity of highest types $\beta,\alpha$ in products of one-site generators
$$
                       \operatorname{Sym}^{t_i}Y\otimes\operatorname{Sym}^{t_i}X
$$
with equal sites of the same degree symmetrized. Here $Y$ has $1+l$ positive letters and $X$ has $\ell(\alpha)$ negative letters. There are no contractions imposed in $H(\rho)$. A profile is small if $t_i<U$ for every $i$ and marked if small with two consecutive integers occurring once each as parts. Then
$$
       S\ \le\sum_\rho H(\rho)
            \ \le\sum_{\rho\ {\rm small}} H(\rho)
                          +\sum_{\rho\ {\rm marked}} H(\rho) .                   \tag{4}
$$
For the first inequality restrict the harmonic source to the slice with constant generator one and linear generators zero. For the second, split one largest part $k\ge U$ into $s,s+1,k-2s-1$ for $k/4\le s\le k/3-1$, avoiding collisions with old parts. Polarization gives a highest-space injection along each edge. The lower bound $24M^2/U^2$ on outgoing edges and upper bound $12M^2/U^2$ on incoming edges give (4) by summing. These arguments use just the profile sizes and parity, independently of the stronger width condition in the earlier proof.

## 3. When there are few short rows

Suppose $l\le2g/3$. In the target with $b$ sites use positive rows $A,Y$ with $q$ new rows $A$, negative rows $X$, differences $q$ at the sites, and simultaneous permutation invariance. We need highest labels $(b^q,\beta),\alpha$ and restriction to $\binom{A}{Y}X^{\mathsf T}=0$. The [mixed model](../rectangle-window/Comparison.md#2-matrix-and-polynomial-models) identifies the quotient multiplicity with $T$.

The [proof of the missing-column lemma](../missing-columns/Proof.md#3-what-a-missing-column-costs) up to its penultimate inequality gives the following bound on a monomial of any nonzero relation without singleton negative degrees.
$$
                     \sum_{i>d}\rho_i\le 3g-2e-2+3l+5d-2 .                     \tag{5}
$$
Here $\rho$ is its decreasing list of negative degrees. To check the hypotheses with the present width, put $p=d+l$. In that proof the derivative has at most $p-1$ missing columns, and the choice of $l$ free columns of degrees zero or one requires
$$
                     b-p-(g-e+2p-2)\ge l .
$$
This follows from $g+4l+3d-2\le 11g/3+3d-2\le b$ by (3). The pivot change and bottom-degree estimate use only the site differences, total degrees and these columns. In the last line of that argument retain $3l$ and bound $2(z-\min(z,l))\le2d-2$. This gives (5) without replacing $l$ by $g$. Thus the small profiles stay independent upon restriction, since
$$
                   d(U-1)+3g-2e+3l+5d-4<M
$$
by (3).

We next verify the [two-copy projection test](../missing-columns/Proof.md#4-two-copies-when-there-is-a-consecutive-pair) at this width. Use its initial and ordinary blocks of size $m=2\lceil d/2\rceil$ with the last even remainder added to the last block. Use its ordinary input on each small profile, plus the input with two positive columns interchanged and one $A$ degree transferred on a fixed consecutive pair when marked. In the product of initial-row $Y$ minors testing each coefficient, a site is rich if it has at least two minors of height one. As before the nonrich sites have total degree at most $4g$. We have $M>(2m+1)(U-1)+4g$ by (3), so two full rich blocks outside the pair are available. All occupied sites are before the last block since $\ell(\rho)\le(b+g)/2\le b-2m$. Put the pair first in the third block, then the remaining rich sites, other occupied sites, and empty ones.

There is one change in the demand estimate for assigning minors to strictly later determinants. After any nonrich site outside the pair has already appeared, all remaining sites are nonrich. There are at most $2g$ occupied nonrich sites, since each uses at least one occurrence in a taller minor. Each carries at most one height-one factor. The total number of taller minors is at most $g$. Consequently the number of minors meeting the remaining sites is at most $3g$. With $z<g+m$ preceding sites this fits in $b-z-m$ since $b\ge4g+2m$. With $z\ge g+m$ use the bound $M-2z$. For the first two blocks of preceding sites and for prefixes rich except possibly at the pair, the earlier bounds use only $m\ge2$ and $\beta_1\le b$. This verifies the full assignment. The stacked determinant pairing in the cited test proves independence before restriction. Equation (5) preserves it in the quotient, so the last expression in (4) is at most $T$.

## 4. When there are many short rows

Suppose $l\ge2g/3$. Use zero for an absent first part, so $\gamma_1\le g-l+1\le g/3+1$. Write $Y=\mathbb C y\oplus Z$ with $y$ the first letter. Forget the raising conditions from $Z$ to $y$. At fixed total positive and negative degree $M$ and $Z$ type $\gamma$, the degree of $y$ is necessarily $M-g=b-e$.

Remove this single letter from the notation. For each small profile we now count joint highest types $\gamma,\alpha$ on $Z,X$ in the polynomial algebra on generators
$$
                  Y_{\eta,\nu},\qquad s=|\eta|\le t=|\nu|,\qquad 2\le t<U .
$$
The generators transform as $z^\eta\xi^\nu$ and stand for $y^{t-s}z^\eta\xi^\nu$ on one site. Let $A_{\mathcal L}$ count this space on the multiset $\mathcal L$ of pairs $(s_i,t_i)$, with $\sum s_i=g$ and $\sum t_i=M$. The decomposition into lists is direct and stable under both letter groups. Consequently
$$
               S\le 2\sum_{\rho\ {\rm small}}H(\rho)
                              \le 2\sum_{\mathcal L} A_{\mathcal L} .            \tag{6}
$$
We construct the right side of (6) in the target.

Use a core $H$ with $d$ positive letters $u_i$, including $y$, along with $Z,X$ as above. The brackets
$$
                 [f z^\eta \xi^\nu],\qquad f\in\operatorname{Sym}^{q+t-s}H
$$
are the one-site generators with the required difference $q$ and arbitrary $s,t\ge0$ with $q+t-s\ge0$. They are linear in the one-site polynomial. The polynomial algebra of brackets implements simultaneous site symmetry. Site degree counts brackets.

Include an auxiliary factor $\operatorname{Sym}^e H$ and take character $\det^b$ in the combined core, with highest types $\gamma,\alpha$ and the joint kernel of the derivations
$$
             A_{ij}=u_i\partial_{z_j},\qquad
             B_{iv}=\partial_{u_i}\partial_{\xi_v},\qquad
             C_{jv}=\partial_{z_j}\partial_{\xi_v} .                            \tag{7}
$$
They act inside each bracket, ignoring the auxiliary factor. At $b$ sites this gives $T$. Indeed the imposed core label on the brackets is $(b^q,b-e)$ by duality, and (7) gives the raising equations and the harmonic realization of the relations. The lengths fit by padding $\lambda$ to $b$ rows. In this section $A,B,C$ denote operators.

### Reserving the sites

Set
$$
 \begin{aligned}
 n_A&=2d\lceil\gamma_1/(2q)\rceil,\qquad
 n_B=2d,\qquad n_C=2d\lceil g/(2d)\rceil,\\
 R&=n_A+n_B+n_C,\qquad n=b-R,\qquad c=b-qR/d .
 \end{aligned}                                                                 \tag{8}
$$
For each reserve use a power $D_A,D_B,D_C$, respectively, of the [degree $2d$ ground polynomial](Core.md#2-a-supply-of-invariant-factors) $D$, taking one copy per $2d$ sites and the constant one at zero sites. These have characters with exponents $qn_A/d,qn_B/d,qn_C/d$. In particular $qn_A/d\ge\gamma_1$.

Since $d/q\le3/2$, (2) gives
$$
        R\le g+(d/q)\gamma_1+6d\le3g/2+7d,\qquad
        n-M/2\ge(b-4g)/2-7d\ge64d^2 U .                                        \tag{9}
$$
Each list has $M/U<k\le M/2$ factors. Put $N=n-k$, so $N\ge64d^2 U$. We have $c$ even and
$$
                  qN+\sum_i(q+t_i-s_i)+e=qn+b=dc .
$$
Apply the [four-tensor lemma](Core.md) to get four independent tensors symmetric within the types of this list.

Insert the ordinary components $f_i$ of each tensor into the respective brackets, retaining the ground and auxiliary factors. This is well defined on each list by symmetry. All the resulting vectors are independent for independent choices of highest vectors and the four tensors, before imposing (7). Indeed distinct lists have disjoint bracket degrees. For a given list use
$$
                [f z^\eta\xi^\nu]\longmapsto F_{s,t}(f)Y_{\eta,\nu}
$$
with an arbitrary linear functional $F_{s,t}$ on the whole core symmetric power at each occupied type. Keep the ground and auxiliary arguments variable. The four coefficient polynomials are independent by polarization in each type and in the ground. The original highest polynomials in the $Y_{\eta,\nu}$ are independent too, and their variables are separate from the coefficients.

## 5. Projection and recovery

Call a bracket mixed if $s>0$, pure if $s=0$. Fix a mixed monomial with $k_m$ factors, total negative degree $v_m$, and put $v_p=M-v_m$ and $n_p=n-k_m$. By (9) and $v_m\ge2k_m$,
$$
               n_p-v_p/2\ge n-M/2\ge64d^2U .                                   \tag{10}
$$

**Pure projection.** Project the $n_p$ pure sites orthogonally to the joint kernel of $B$ there, keeping the mixed monomial and auxiliary factor as coefficients. Use the factorial monomial metric on ordered sites. The projection preserves site symmetry and the degrees of positive minus negative letters at each site. It intertwines the row groups by compact equivariance and complexification.

This is injective on the entire input span. A polynomial killed by the projection would vanish on $V\Xi^{\mathsf T}=0$, where $V$ is the $d$-row core array and $\Xi$ the negative array on these sites. This follows by adjointness with multiplication by the entries of $V\Xi^{\mathsf T}$. Fix $V$ general with every $d$ columns independent. In every input monomial each $\Xi$ column has degree zero or between $2$ and $U-1$.

For completeness suppose a nonzero polynomial with those degrees vanishes on this space. As in the [missing-column argument](../missing-columns/Proof.md#3-what-a-missing-column-costs), take the first order $j\ge1$ giving a nonzero restricted derivative, with all differentiations on $d$ pivot sites. These directions span the normal quotient. After eliminating the pivots, any nonzero free monomial uses at least $n_p-2d+1$ sites. Indeed its gradient coefficient after the first $j-1$ differentiations lies in the row span of $V$ and vanishes in each omitted free column because the input has no singleton there. Omitting $d$ such columns would force that coefficient to vanish.

Trace one monomial back to a contributing input. Its free-site degree $E$ before elimination satisfies $E\ge v_p-d(U-1)$. Those sites supply at most $E/2$ occupied positions, and eliminated letters supply at most $v_p-j-E$ more. Therefore
$$
       n_p-2d+1\le E/2+v_p-j-E
                            \le v_p/2+d(U-1)/2-1 ,
$$
contrary to (10). This proves the claimed injectivity, also for linear combinations of different pure lists. At degree zero the projection is the identity. Write $P$ for the result, which may now involve pure singletons.

**The three reserves.** We specify the maps from [Sections 4 and 5 of the staged lift](../staged-lift/Proof.md#4-using-the-existing-ground-factors). Their algebraic identities use the site difference only in the ground degree, and they work here at difference $q$ and core dimension $q+1$.

1. Polarize $D_C$ with $\alpha_{jv}$ insertions of $W_{jv}(f)=[f z_j\xi_v]$ and the remaining arguments equal to $G(f)=[f]$. Call the polynomial $D_{C,\alpha}$. Form
$$
                        P_C=\sum_{\alpha}\frac{(-1)^{|\alpha|}}{\alpha!}
                                             D_{C,\alpha} C^\alpha P .
$$
   Only orders through $g\le n_C$ are needed by total $Z$ degree. Since $C_iD_{C,\alpha}=\alpha_i D_{C,\alpha-\mathbf e_i}$ and the $C_i$ commute, $C$ kills this vector.

2. On $n_B$ ordered columns let $Q_{iv}=\sum_\rho u_{i\rho}\xi_{v\rho}$. In each degree take the basis $J_\alpha$ in the span of the $Q^\alpha D_B$ dual to these monomials times $D_B$, scaled so the pairing is $\delta_{\alpha\beta}\|D_B\|^2$. These monomials are independent since $n_B\ge d$ and $Q$ can vary freely at general fixed core array. The adjoint lowering relations are $B_i J_\alpha=J_{\alpha-\mathbf e_i}$, with negative indices zero. Indeed the commutator of $B$ with $Q$ is a sum of row operators and scalars, so $B$ lowers the indicated spans, and pairing determines the coefficients. Symmetry gives bracket polynomials on these sites. Use
$$
                          P_{CB}=\sum_{\alpha}(-1)^{|\alpha|}J_\alpha B^\alpha P_C .
$$
   This is killed by $B$ and still by $C$ because $J_\alpha$ contains no $Z$ letters. In both steps the paired indices transform dually. The characters added are exactly those of $D_C,D_B$.

3. Use $d$ dummy columns with top square block $Y_H$ and remaining block $Y_Z$. Replace $z$ inside all brackets by $z-Y_ZY_H^{-1}u$ and multiply by $\det(Y_H)^{qn_A/d}$. The pole order is at most $\gamma_1$ since the inverse has rank-one polar part at a general point of the determinant divisor and the $Z$ positions are spanned by products with $\gamma_1$ alternating columns. Thus (8) clears all denominators. Map the dummy right-character space equivariantly to $n_A$ sites of difference $q$ with negative degree zero, sending its highest determinant power to $D_A$. This is possible by matrix Cauchy and semisimplicity since $D_A$ has precisely that highest weight. The simultaneous shear invariance gives the $A$ equations, and a fixed shear preserves the joint $B,C$ kernel. These sites add no contractions. If $\gamma$ is empty omit this step.

All these maps commute with the two smaller groups. The total character is now $\det^b$ on $b$ sites as required.

**Recovery.** Set to zero all brackets with $s>0,t=0$ or $(s,t)=(1,1)$. Every dummy term of positive $Y_Z$ degree dies. Each positive-order term of the first reserve has an inserted $W$ or a $B$ derivative of one, which also dies. Its zero-order term is $D_CP$. As $D_C$ has no negative degree and $P$ was projected on the pure sites, the $B$ derivatives of this term act only on the mixed sites. Each surviving positive-order contribution of the second reserve decreases $v_m$, since the $J_\alpha$ are pure. Pure singletons are retained in the specialization.

Thus at the greatest original mixed negative degree in a proposed relation we recover exactly the corresponding sum of $P$ times $D_AD_BD_C$. This is injective by the pure projection and the polynomial domain property. The independence in Section 4 proves $T\ge4\sum_{\mathcal L}A_{\mathcal L}\ge2S$ by (6). This completes the proof of (2). $\square$

## 6. Two families at the limiting ratio

For even integers $r\ge100000$ take
$$
           b=4r^3+100000r^2,\qquad a=b-2,\qquad g=r^3,\qquad e=0 .
$$
Then $M=b+g\le6r^3$, so $U\le27r^2$. As $256\cdot9\cdot27=62208$, condition (2) holds. The ratio $M/b$ tends to $5/4$ from below. Here are examples in both branches.

* With $\lambda=(2b+g,b^{a-3},b-g,0)$ we have $l=1$. The [two-component determinant argument](../missing-columns/Proof.md#6-an-example-with-nonzero-source) gives $S\ge P_{\ge2}(b-g)$, the number of partitions of $b-g$ without ones, since $b-g\le a$.
* With $\lambda=(2b,(b+1)^g,b^{a-2g-2},(b-1)^g,0)$ we have $l=g$. Both source labels are $(b,1^g)$. Write $h=g+1$, and in the balanced model on $a$ sites form the $h$ by $h$ matrix
$$
           L_{jv}=\sum_{i=1}^a Y_{ji}Y_{1i}X_{vi}X_{1i}.
$$
  The polynomial $\det(L)L_{11}^{(b-g-2)/2}$ is symmetric in the sites and balanced at each site. It has the required highest labels, since the determinant uses one copy of each letter and $h$ further copies of each first letter. It is nonzero on $YX^{\mathsf T}=0$. Take $2h\le a$ sites in pairs. In pair $i$ put the same real vector $w_i$ twice in $Y$ and $w_i,-w_i$ in $X$. Choose the $w_i$ to be a basis with first entries nonzero, and set remaining columns to zero. Then $L=2\sum_i (w_i)_1^2w_iw_i^{\mathsf T}$ is positive definite. Thus $S\ge1$, and Sections 4 and 5 give $T\ge2S$ in this branch at $q\ge2$ under (2) and $e<13q$.
