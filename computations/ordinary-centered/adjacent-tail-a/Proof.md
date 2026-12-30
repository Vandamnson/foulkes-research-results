# Adjacent powers at a tail excess of a

Research draft of 30 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ in stable dimension. Independent mathematical review and formal verification are pending.

## The comparison

Let $b=a+1$, and let $\lambda\vdash ab$ have exactly $a$ positive parts. Write
$$
  q=\lambda_2=a+s,\qquad e=\lambda_1-q,\qquad
  P_{\rm ex}=\sum_{i=2}^a(\lambda_i-a)_+,\qquad
  T=\#\{i\ge2:\lambda_i\le a,\ i\le a\},\qquad
  C_0=\#\{2\le i\le a:\lambda_i>a+1\}.
$$

**Theorem (proposed).** Suppose $s\ge3$, $P_{\rm ex}=a$ and $\lambda_{a-1}\ge2$. The ordinary comparison
$$
               [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
holds if
$$
                              e\ge a+s-2.                           \tag{A}
$$
For odd $a$ it also holds under the alternative conditions
$$
          T>2s+3+C_0,\qquad B=e-a+1>0,\qquad B(B+1)>s .              \tag{B}
$$

**Corollary.** At the same tail excess and with $\lambda_{a-1}\ge2$, no first-row hypothesis is needed if $a\ge 2s+20$, or if $a$ is even and $a\ge 2s+15$. For $s=2$ the [earlier repeated-row theorem](../tied-tail/Proof.md) already handles all full-height shapes.

Indeed we may assume $\lambda_a=1$ by the [two-column result](../four-slot-transfer/Four.md#1-statements). Also we may take $\lambda_{a-1}\le21$ by the [adjacent transfer results](../capelli-transfer/Proof.md#1-results), or at most 16 if $a$ is even by the [odd-width theorem](../odd-adjacent/Proof.md). The deficit
$$
        \sum_{i=2}^a(a-\lambda_i)_+=e+s\ge2a-1-\lambda_{a-1}
$$
then gives (A).

This goes one step past the range $P_{\rm ex}\le a-1$ in the [tail-excess draft](../tail-excess/Proof.md), abbreviated TE. The loss of one unit in the column count allows a new residual representation. We rule it out at the relevant weights using permutations of tensor positions. At one low site the same argument encounters a genuine additional highest-space condition. To preserve that condition when integrating simultaneous contractions, we use a resolution of a module of small sites. The restriction on the penultimate part enters only in the last insertion. Section 8 states what remains available if both bottom parts are one.

## 1. Setup

We use [One excess box, Sections A–D](../one-over/Proof.md#b-the-derivative-complex), abbreviated OE, and [Centered coefficients](../centered-coefficients/Proof.md), abbreviated CC. In proving the theorem take $\lambda_a=1$. Then $a\ge4$ since $P_{\rm ex}=a$ and the deficit is $e+s\ge a+s$. Also $B=e-a+1$ satisfies $B>0$ and $B(B+1)>s$ in both cases. For (A) use $B\ge s-1$ and $s\ge3$. We will temporarily allow any $\lambda_{a-1}\ge1$.

Put $\rho=(q-\lambda_a,\ldots,q-\lambda_2)$ and write a prime for transpose. As in OE and CC use odd letters $E=H_0\oplus\mathbb C u$ of dimension $q$, with $u$ the last letter. The site symbol $u_I$ on a subset $I$ has parity $q+|I|$. Products are taken in the free supercommutative algebra. At threshold $t$ retain the sites of size at least $t$. The odd derivation $D_i$ contracts with the dual of the $i$th letter, discarding results below threshold. In ordinary letters the site character before transposition is $\epsilon=\operatorname{sgn}^q$.

The source multiplicity is the highest multiplicity of type $\rho'$ on $a$ sites of threshold $s-1$ killed by every $D_i$. The target $J_1$ is the analogous highest space of type $\rho'+(1^q)$ on $a+1$ sites at threshold $s$. The source uses no $u$, and $J_1$ uses $u$ once.

Filter the source by its least number $j$ of markers, the sites of size $s-1$. Call the active sites of size $s$ small, and those of size $>s$ large. We write $p$ for the number of small active sites and $w=k-p$ for the number of large active sites when a pattern is fixed. The leading inputs are bounded above by the product of the $j$ markers and the joint kernel on $k=a-j$ active sites of threshold $s$, taking highest type $\rho'$. At $j=0$ use the top-symbol derivative $\partial_Z$, $Z=u_{[q]}$, from $J_1$ onto this upper bound. This is valid by OE, Section D since $|\rho|=as+e-a\ge as$ and $\ell(\rho)<a$. We supply the other inputs in $\ker\partial_Z$.

At $j>0$ the active surplus is $e-a+j=B+j-1>0$, so $k\ge2$ and every ordinary active label has length at most $k-1$. Set $l=q-j=s+k$. The marker label $\gamma$ in ordinary letters satisfies $\gamma_1\le l$. For the column count put $S=\sum_{i=2}^a(\lambda_i-a-1)_+$, so $T=S-1$. By the column argument of CC, Section 2 the first $s-1$ columns of $\gamma$ leave at most $S$ boxes in later columns and $\gamma'_s\ge T-k+1$. If $\gamma_1\ge s$, the union of column $s$ and the first row from column $s$ onwards has $\gamma'_s+\gamma_1-s$ boxes, giving the assertion.

## 2. Prescribing literal exterior multiplication

At level $j$ choose the full collection of coefficient tests in CC, Section 3 allowing low-slot degrees from zero through $s$ at the fixed total $j(s-1)$. A test with lower degrees $d_i$ assigns $r_i=s-d_i$ letters of $W$ to the $i$th old site, including the possibility $r_i=0$. These tests concern the insertion alone, with no active factors yet. Take $E=L\oplus W$, $\dim L=l$, $\dim W=j$. Use the full space $L$ even at $\gamma_1=l$. The proof of CC, Sections 3–4 still applies. The shifted ordinary minors clear denominators for $\gamma_1\le l$, and the powers of the first row need only $l-s=k\ge2$.

Let $\Psi$ denote the leading part of an insertion, taking its unique size-$l$ site and its other $j$ size-$s$ sites. Identifying $\bigwedge^l E=\det(E)\otimes(\bigwedge^j E)^*$ yields a map
$$
           \bigwedge^j E\otimes \mathbf S_{\gamma'}E
                            \longrightarrow \text{size-}s\text{ site power on }j\text{ sites}.
$$
The full collection of tests specifies this map completely. Indeed at the volume of $W$ and on $\mathbf S_{\gamma'} L$, the $W$-type is its determinant. In each degree pattern the separate exterior blocks admit this determinant exactly once. After its removal the old factors have precisely the required old site symmetry. This accounts for every component, including zero tag blocks. Values on those inputs for every splitting determine the whole map. A highest tensor of type $\gamma'$ is supported in at most $l$ directions, its translates span the module, and a generic decomposable $j$-vector is supported on a space disjoint from those directions. Complete the latter pair to a splitting as above and use linearity and density.

Consequently choose the leading map on the marker to be literal exterior multiplication by the tags. Split the $j$-vector into $j$ singleton positions by exterior coproduct and wedge each position into one marker. Follow by the size-$s$ site product. On the disjoint tests this is the nonzero scalar identity on the all-singleton component and zero in every other pattern. Permuting the singleton tags changes the site symmetry by sign, as required.

For clarity, the adjoint test of CC after character projection, setting $x_0=-\sum_{i>0}x_i$, $y_0=0$, $y_i=x_i z_i$, and dividing by $\prod_{i=0}^j x_i^s$ gives
$$
          \left(-\sum_{i>0}x_i\right)^k f(z)+\sum_{i>0}x_i^k f_i(z).
$$
Indeed the original term has old prefactors $x_i^{r_i}$ and lower degrees $d_i$, and changing the distinguished position translates the other $z$ columns by the newly distinguished one with a minus sign. Thus zero tags cause no change to this calculation. The $z_i$ are independent because only the first-row mean is zero. At $j\ge2$ mixed terms detect $f$. For $j=1$ both terms reinforce as in CC.

Couple the derivatives of the chosen insertion to the active coefficients exactly as in [CC, Section 5](../centered-coefficients/Proof.md#5-canceling-all-derivative-terms). This step requires no strict rank inequality for $\gamma$. The selected ordinary type is $(q,\gamma)$, and the centered types retained in the insertion still have first part $q$. This forces every derivative label to retain first part $q$ before threshold projection. Positive active surplus gives the first-cohomology vanishing needed at every step. The corrections use only $H_0$ before insertion, and at derivative order $v$ the output site containing $u$ has size at most $q-j-v$. Thus only the initial insertion contributes to this site at size $l$.

Read the marked site on the letter $u$ in $J_1$. Its remaining size-$l-1$ factor is dual via $\det H_0$ to $\bigwedge^j H_0$ in rank $q-1$. Thus the leading quotient, including $p$ small active sites after fixing all $w=k-p$ large active symbols, is the same multiplication map on that rank, followed by multiplication by the $p$ small sites. The unique marked $u$ in the insertion is automatic since no input contains $u$.

## 3. Transposition and a support lemma

Consider a highest residual type $\mu$ in ordinary notation on the $j$ markers and $p$ small sites, so the actual odd label is $\mu'$. Put $N=j+p=a-w$. After transposing back, the natural operator is ordinary multiplication
$$
 \operatorname{Sym}^j V\otimes P_j^\epsilon(\operatorname{Sym}^{s-1}V)
            \otimes P_p^\epsilon(\operatorname{Sym}^s V)
                      \longrightarrow P_N^\epsilon(\operatorname{Sym}^s V)
$$
by singleton polarization. Here $P_j^\epsilon$ means the symmetric or exterior power selected by the character $\epsilon$. The sign twist on letter positions interchanges exterior and symmetric coproduct. All reordering signs depend only on the slot sizes, as in CC, Section 3. Evaluate the first factor at $x^j$ for an independent letter $x$, and the residual highest tensor $f$ on lower rows $Y$. Then the resulting polynomial $G$ is the site-character projection of $x_1\cdots x_j f(Y)$. It is nonzero for nonzero $f$ since the positions with positive $x$-degree identify the marker positions and the stabilizer has the required character.

A zero leading image in odd rank $q-1$ means only Schur labels $\eta$ of first part at least $q$ can occur in this ordinary image. This follows by Schur–Weyl transposition applied to the natural operator, since all labels of first part at most $q-1$ survive. The argument can be applied to each residual isotypic summand independently by equivariance. Horizontal Pieri therefore implies $\mu_1\ge q-j=l$. At $\mu_1=l$, only the Cartan summand $\eta=(q,\mu_2,\ldots)$ can occur.

**Support lemma.** In this last case, if $j\ge2$ then
$$
                           q-\mu_2\le N.                            \tag{1}
$$

To prove it, work on the $sN$ labelled tensor positions grouped by site, in stable letter rank. On the Schur isotypic component of $\eta$, the designated highest line for the lower letters $Y$ of type $\mu$ and $x$-degree $j$ is unique by Pieri branching. Thus $G$ on tensor positions is the tensor product of that line vector with a nonzero Specht multiplicity vector $v$ for $\eta$. Let $e_\theta^C$ be the central isotypic projection onto Specht type $\theta$ of the symmetric group on positions $C$.

For a subset $I$ of $j$ positions, extract $x$ at exactly $I$ and $Y$ elsewhere. On the indicated line times the full Specht module this map is equivariant for permutations of $I^c$. The output lies in type $\mu$ on $I^c$ by Schur–Weyl for $Y$. Type $\mu$ on $I^c$ occurs exactly once in the restricted Specht module of $\eta$, since the skew shape $\eta/\mu$ is a single row. The extraction is nonzero as a map on the whole multiplicity space for every $I$, by permutation symmetry and nonzero total $x$-degree component. Therefore extraction on $G$ vanishes exactly when $e_\mu^{I^c}v=0$. In particular it vanishes whenever some site has two positions in $I$, by the explicit singleton polarization.

Set $d=q-\mu_2\ge j$ and $\theta=(\mu_2,\mu_2,\mu_3,\ldots)$, with trailing zeros omitted. For any $d$-subset $J\supseteq I$, occurrence of $\theta$ on $J^c$ inside $\eta$ forces passage through $\mu$ on $I^c$. Indeed the entire strip $\eta/\theta$ is a single row, so successive restriction has just that path to $\theta$. Hence
$$
             e_\theta^{J^c}v=e_\theta^{J^c}e_\mu^{I^c}v .
$$
At least one $d$-subset gives a nonzero projection. Otherwise $v$ lies in the common kernel of all these projections, a symmetric-group submodule of the irreducible Specht module. That kernel is proper because the indicated restriction path exists. But every $J$ of size $d>N$ uses a site twice and therefore contains a forbidden $I$, since $j\ge2$. This proves (1).

## 4. Independence for two or more markers

Remove the zero-marker contribution by $\partial_Z$. In a relation take the smallest remaining $j$ and assume $j\ge2$. Read the site containing $u$ at size $l$, thereby testing only this level. Write $H_0=A\oplus V$ with $\dim A=s$ on the first $s$ letters and $\dim V=a-1$. As in CC, Section 7 let $d$ count all omissions of $A$ letters from the large active sites, those of size $>s$. As before $w$ is their number. We have $w>0$ by positive surplus. The weight on $A$ has size $s(a-1)-a=(s-1)a-s$ since $T=S-1$.

After fixing any large part, only transposed residual labels $\mu'$ with $\mu_1\ge l$ remain by Section 3. The residual $V$-degree is $k+s-d$. Thus each contributing $V$-label $\beta$ satisfies
$$
             \ell(\beta)\ge k,\qquad d\le s,\qquad
             \beta_1\le s-d+1.                                      \tag{2}
$$
Indeed $\mu_1\le s+\ell(\beta)$ by Littlewood–Richardson. Also $\mu_2\le s+\beta'_2$ since the label on $A$ has at most $s$ rows. To see this, tensoring by that label can be performed inside $s$ successive horizontal-strip additions to $\beta$, by Pieri applied to its row sizes.

If $d=s$, (2) gives a column of length $k$, so $\mu_1=l$ and $\mu_2\le s$. By (1) this would imply $a\le N=a-w$, impossible. Thus $d\le s-1$ throughout.

At maximal $d$ every large site has size $s+1$ by the common-letter contraction in CC, Section 7. In each monomial there is still a common $A$ letter. Removing it from a larger donor would leave a unique large factor missing that letter, and a donor disappearing into the small factors would require a higher $d$. We now know $w=e-a+j\ge2$.

If $\beta_1=s-d+1$, equality of areas forces $\beta=(s-d+1,1^{k-1})$. Thus $\mu_1=l$ and $\mu_2\le s+1$. This again violates (1), since $a-1>a-w$. We have proved the stronger bound $\beta_1\le s-d$ at maximal $d$.

No full large site $X_v=u_{A\cup\{v\}}$, $v$ a basis letter of $V$, can occur here. For even $a$ the contraction at $v$ on the maximal terms reduces to $u_A\partial_{X_v}$ with $u_A$ polynomial. For odd $a$, fix the deficient large factors in any component containing a full large site. [TE, Section 3](../tail-excess/Proof.md#odd-a) applies to this component. It uses the bound $\beta_1\le s-d$ and the symmetric positions of all full large sites. At equality in the content bound every residual $V$ position comes from a distinct small active site, impossible since $\ell(\beta)\ge k>k-w$. Here we split according to the presence of a full large site, so the preliminary inequality $w>d$ used to ensure its existence in TE is unnecessary.

Consequently $d\ge w$. Under (A) this contradicts $w\ge s$. Under (B) apply [the two-row count](../odd-two-rows/Proof.md#3-counting-two-rows-at-once) to a nonzero component at maximal $d$. Its proof uses only odd $a$, the site sizes, the stated weight counts and the bound on residual columns. With $U=s$, $F=s-d$ it gives
$$
                   T\le 2s+3+C_0-2(d-w)\le 2s+3+C_0,
$$
again impossible. This proves independence at all the indicated levels.

## 5. The one-marker equations

For $j=1$, $l=q-1$. A failure of the leading test forces the residual into the Cartan case $\mu_1=q-1$ because larger labels are absent in rank $q-1$. There is no pair of $x$ positions to violate the cap. The entire obstruction can be written on odd letters as follows. For an input
$$
      F=\sum_{|I|=s-1} e_I\otimes F_I,\qquad D_v F_I=0
$$
on the $q-1$ letters of $H_0$, the leading test is zero precisely when
$$
                        \sum_I u_{v\wedge e_I}F_I=0
                                  \quad(v\in H_0).                 \tag{3}
$$
Equivalently $P=\sum_I u_{u\wedge e_I}F_I$ in the threshold-$s$ algebra on $E=H_0\oplus\mathbb C u$ is a highest vector of type $\rho'+e_q$, where $e_q$ here denotes the unit vector in the last weight coordinate. The extra raising equations from $u$ are exactly (3), and $P$ is a joint invariant because the factors containing $u$ have minimum size $s$. The map to $P$ is injective since its sole site containing $u$ can be read off. In particular this case requires $\lambda_a=1$.

We call the inputs in any complement to (3) regular. Section 2 already supplies those dimensions. The remaining task is to supply the whole space of such $P$ in a way that does not interfere with any regular contribution. This space lies on $a$ sites with total degree $as+B$. From now on all thresholds are $s$, and a site of size $s$ is called small.

For $b_0=1$ let $L=\mathbb C u$ and $C=H_0$. For $b_0=2$ require $\lambda_{a-1}\ge2$, let $r$ be the penultimate letter, let $L=\langle r,u\rangle$, and set $C$ equal to the first $c=q-b_0$ letters. Thus $E=C\oplus L$ in either case. At $b_0=2$ the weights of $r,u$ in $P$ are both one. The equation $E_{r,u}P=0$ makes $P$ transform by the determinant on this pair. In particular swapping $r$ and $u$ shows that $r$ too occurs only at small sites.

Write $S(V)$ for the algebra of small symbols on $V$, $S=S(C)$ and $R=R(C)$ for the whole threshold-$s$ site algebra on $C$. Let $M$ be the $\det L$ multiplicity space in $S(E)$ killed by all replacements of a letter of $L$ by a letter of $C$. This is an $S$-module. We suppress the determinant of $L$. Fixing each monomial of larger sites shows that $P\in M\otimes_S R$, since $R$ is free over $S$ on these monomials.

**Primitive lemma.** Use $D_V$ to denote the product of all contractions in an ordered basis of an alphabet $V$, suppressing the determinant twist. There is a linear choice
$$
                   P=D_C G,\qquad G\in M\otimes_S R.                 \tag{4}
$$
Thus $G$ still satisfies the replacement equations. Its weight on $C$ is that of $P$ increased by one in each coordinate. The proof occupies Sections 6 and 7.

## 6. The completed derivative complex

For an alphabet $V$ of dimension $d\ge1$ write $T^p_V(A)$ for the complex of the anticommuting contractions on a module $A$, extended to negative cochain degrees by the rule
$$
 T_V^p(A)=
 \begin{cases}
 A\otimes \operatorname{Sym}^p V & p\ge0,\\
 A\otimes(\det V)^*\otimes\operatorname{Sym}^{-p-1}V^* & p<0.
 \end{cases}
$$
Use $\sum z_iD_i$ in nonnegative degrees, the product of all $D_i$ in degree $-1$, and $\sum D_i\partial/\partial z_i^*$ in degrees below $-1$. These maps are equivariant with the indicated twists and square to zero. In particular $H^0$ measures failure to be the full contraction of a primitive. Count total weight by including all marker factors, negative degrees carrying weight $p+1-d$ when $p<0$. For a fixed site count and total weight the complex is bounded.

The complex on $\Lambda^\bullet V$ with the ordinary contractions is acyclic. In nonnegative degrees this is the usual Koszul complex with the constant socle at zero, and the negative half is its dual joined by the top-to-constant isomorphism. Tensoring with any other contraction module, using the diagonal contractions, stays acyclic. This follows by the free-module property for the exterior algebra on the contractions, or explicitly by changing contractions on the first factor by those on the second using the finite exponential of the even operator $\sum(\text{wedge }e_i)\otimes D_i^{\rm second}$ with the appropriate sign.

For the threshold-$s$ module on $n$ labelled sites with total weight $ns+b$, this gives
$$
                       H^p T_V=0\qquad\text{if }b>p .               \tag{5}
$$
Indeed replace the quotient site $\Lambda^{\ge s}V$ by the submodule $\Lambda^{<s}V$ of the full exterior site, via the connecting isomorphism shifting cohomological degree up by one. Doing so at all $n$ sites gives cohomology in degree $p+n$ on the tensor of truncations. The raw site degree there is at most $n(s-1)$ and marker degree is at most $p+n$ even if $p+n<0$. Thus the total degree is at most $ns+p$. This also proves (5) for all site-character summands and site parity shifts.

## 7. Integrating inside the equations

We compute the possible obstructions to (4) at the required type. For the abelian Lie algebra $\mathfrak n=\operatorname{Hom}(L,C)$ acting on $S(E)$ take the cochain complex with terms $S(E)\otimes\bigwedge^i(C^*\otimes L)$ and select the $\det L$ multiplicity spaces. The differential applies a replacement and wedges its dual cochain letter. Since the number of $L$ letters in the coefficient is nonnegative, the terms $F_i$ run only from $0$ to $b_0$. All are free $S$-modules by separating out the symbols involving $L$. The last one is $S\otimes\operatorname{Sym}^{b_0} C^*$ by exterior Cauchy.

Apply [Kostant's parabolic cohomology theorem, Section 5.14](https://doi.org/10.2307/1970237) to each polynomial summand of highest weight $\xi$ on $E$. In the general linear group convention it selects the shuffles of $\xi+(q-1,\ldots,0)$ into decreasing Levi blocks, subtracts $(q-1,\ldots,0)$ and puts each result in degree the number of inversions. To retain $\det L$ the entries assigned to the last block must be $b_0,\ldots,1$.

* At $b_0=1$ the possible entries are from the last position, with $\xi_q=1$, or the previous position, with the last two parts zero. The latter gives degree one and $C$-weight $(\xi_1,\ldots,\xi_{c-1},-1)$.
* At $b_0=2$ the possible original indices are $(q-1,q)$, $(q-2,q)$ and $(q-2,q-1)$. The middle choice forces $\xi_{q-2}=0<\xi_q=1$, impossible. The last choice gives degree two and requires the last three parts zero. Its $C$-weight is $(\xi_1,\ldots,\xi_{c-1},-2)$.

On the space $\mathbb P(C)$ of lines let $\mathcal L$ be the tautological line and $\mathcal Q=C/\mathcal L$. The cohomology calculation gives the exact sequence
$$
 0\to M\to F_0\to\cdots\to F_{b_0}\to N\to0,\qquad
 N=\Gamma\bigl(\mathcal L^{-b_0}\otimes S(\mathcal Q)\bigr).          \tag{6}
$$
For the bundle assertion use the [Grassmannian Borel–Weil–Bott formula, Theorem 3.1](https://arxiv.org/pdf/2510.17239#page=9) on the hyperplane Grassmannian of $C^*$. Its tautological subbundle and quotient are $\mathcal Q^*$ and $\mathcal L^*$. Thus for a factor $\mathbf S_\alpha\mathcal Q\otimes\mathcal L^t$ the ordered weight for the sorting rule is $(\alpha,t)$, with output on $C$. In particular each summand for $t=-b_0$ in (6) has the computed terminal highest weight and no higher cohomology. Its multiplicity is the one on $c-1$ letters by functoriality of the small algebra.

To check the $S$-module statement, evaluate the final symmetric form on the line and the small symbols on the quotient. This kills the preceding differential because a letter inserted by that differential is then in the line being quotiented out. At the last coordinate line a highest vector on the first $c-1$ letters times the last dual letter to the power $b_0$ gives back that same vector. This accounts for every multiplicity space and proves (6).

Tensor (6) with $R$ over $S$. This preserves exactness by freeness, and commutes with the contractions under the graded tensor convention. All primitive obstructions in (4) are in $H^0T_C(M\otimes_S R)$ at $a$ sites and total $C$-degree $as+B-b_0$. A generator of a free $F_i$ on $t$ small sites has $C$-degree $ts-b_0$ including its Lie cochain letters, so the remaining $a-t$ sites have surplus $B>0$. Thus (5) makes all the free terms acyclic in degrees at most zero at the specified degree and site count. The long exact sequences give
$$
 H^0 T_C(M\otimes_S R)\ \simeq\ H^{-b_0-1}T_C(N\otimes_S R).          \tag{7}
$$

Replace $N$ on the right by its sheaf from (6). All terms of this sheaf complex have vanishing higher cohomology, since the larger symbols and the cochain markers are constant factors. The complexes in the chosen degree and site count are bounded. Hence their hypercohomology computes the right side of (7). Compute instead the cohomology sheaves first. The fiber differentials have constant rank by equivariance, so these are homogeneous bundles given by the corresponding fiber cohomology.

At a line $\mathbb C v$ split $C=\mathbb C v\oplus Q$. Tensoring over $S$ discards every small symbol containing $v$ and retains every larger symbol. Therefore a site has $Q$-part of size at least $s$ whether $v$ is present or absent. Ignoring for the moment the twist $\mathcal L^{-b_0}$, the module on $a$ labelled sites is
$$
         \bigwedge^\bullet(\mathbb C^a\otimes\mathbb C v)
                       \otimes (\bigwedge^{\ge s} Q)^{\otimes a}.
$$
The line contraction is by the coordinate sum. Split off one diagonal direction from the exterior factor, leaving $a-1$ line directions in the kernel. The site-character summand can be taken afterwards.

For the completed complex the diagonal direction and its contraction can be removed without a cohomological shift. In a paired term let $(\varepsilon,j)$ be the exterior degree along this direction and the exponent of its symmetric marker or dual marker. On the nonnegative side $(1,j)$ maps isomorphically along the line to $(0,j+1)$, leaving $(0,0)$. On the negative side $(1,j+1)$ maps isomorphically to $(0,j)$ by differentiation, leaving $(1,0)$. The pairs are contractible, since the $Q$ differential anticommutes with the line differential. The join is zero on the paired negative summands. On the survivors it is the join for $Q$ up to sign, and the extra exterior degree cancels the dual determinant line. This proves the claimed reduction.

The remaining line slots have exterior degree $0\le m\le a-1$. After accounting for the sheaf twist, the $Q$ degree including the remaining markers is $as+B-m$. By (5), a contribution from sheaf cohomology degree $i$ to (7) requires
$$
                    p=-b_0-1-i,\qquad m\ge B+b_0+1+i .
$$
It suffices to test each irreducible Levi factor of the fiber cohomology, by the long exact sequences for a parabolic filtration. Each factor gives $\mathbf S_\alpha\mathcal Q\otimes\mathcal L^{m-b_0}$ for an integral dominant weight $\alpha$. The Bott rule sorts
$$
            (\alpha_1+c-1,\ldots,\alpha_{c-1}+1,m-b_0)
$$
and subtracts $(c-1,\ldots,0)$, with a repeated shifted entry giving zero. For cohomology in degree $i$ the last entry crosses $i$ others, giving an entry $m-b_0-i\ge B+1$ at position $c-i$.

To obtain the required type $\rho'|_C$, at least $B+1$ of the tail parts would have to be at most $q-(c-i)=b_0+i$. But $b_0+i\le a-B-2$ since $m\le a-1$. One of these parts is exactly one. Thus
$$
        a-1+B+s=\sum_{i=2}^a(a-\lambda_i)_+
                  \ge a-1+B(B+2),
$$
contrary to $B(B+1)>s$. No such constituent survives to (7). This proves (4) by taking the degree-zero cohomology of the completed complex and choosing preimages by complete reducibility.

## 8. Using the primitive

Now take $\lambda_{a-1}\ge2$, $b_0=2$ and write $H=H_0=C\oplus\mathbb C r$. Use $G$ from (4).

Split $G$ by the number $p$ of small sites into $G_p$. One has $p\ge2$ since each $M$ term belongs to a $GL(E)$ summand of length $q$, by the highest decomposition for the parabolic $C+L$. Such a term has size at least $q>s$. Equivalently a term on just one small site would contain $r,u$ and fail some replacement equation.

Define the odd derivation $B_r$ on the site algebra by
$$
        B_r u_I=u_{r\wedge I}\ (|I|=s),\qquad B_r u_I=0\ (|I|>s).
$$
On the $G_p$ every occurrence of $r,u$ is at minimum size. We have
$$
      D_r B_r G_p=(p-1)G_p,\qquad D_u B_r G_p=-E_{r,u}G_p=0 .
$$
Indeed on minimum sites the anticommutators are respectively the identity minus occurrence of $r$, and minus replacement $u\mapsto r$. On larger sites in $G_p$ both vanish because neither $r$ nor $u$ occurs there. Also $B_r$ commutes with each $E_{v,u}$ for $v\in H$ because replacing $u$ fixes the exterior multiplier $r$. Hence
$$
         W=\sum_p (p-1)^{-1} B_rG_p
$$
has $D_r W=G$, $D_u W=0$ and $E_{v,u}W=0$. It has no site $Y=u_H$ since its only sites carrying $r$ have size $\le s+1<q-1$.

Now set $A=\pm D_H(YW)$, adjusting the constant sign. Then $A$ is killed by all simultaneous contractions, including $D_u$ by anticommutation. It is also killed by $E_{v,u}$, since the commutator with $D_H$ has a factor $D_u$ and $D_u(YW)=0$. The derivative $\partial_Y$ supercommutes with contractions in $H$ on the subalgebra omitting the full symbol $Z=u_E$, so
$$
                      \partial_Y A=D_C D_r W=P .
$$
Project to the $GL(H)$-highest part of the shifted weight. This preserves the joint kernel, the condition of being killed by all $E_{v,u}$, the identity with $P$ and the cardinality bounds on $u$-sites. The resulting $A$ is highest of weight $\rho'+(1^q)$ on $a+1$ sites, with $u$ confined to sizes $\le s+1$. It has no $Z$.

In any relation first eliminate the zero-marker inputs by $\partial_Z$. The regular one-marker inputs are detected at $u$-site size $q-1$. Every other level $j\ge2$ has top $u$-site size $q-j=s+k\ge s+2$. Thus the proof of Section 4 separates those inputs unaffected by $A$. Finally $\partial_Y A=P$ gives the required injectivity. This proves the theorem. $\square$

**What remains at two bottom ones.** At $\lambda_{a-1}=1$ the coefficient and support arguments and the single-letter case of (4) still apply. They reduce the question under the same numerical hypotheses to supplying the exceptional one-marker inputs of Section 5. The identity $P=D_HG$ from $b_0=1$ alone does not give the last insertion. The symbol $Y$ is odd, and $G$ may already have a $Y$ term. In fact $\partial_Y(YG)=G-Y\partial_YG$, and $\partial_Y^2=0$ forces $\partial_YP=0$ whenever one asks for $\partial_Y A=P$. The two-letter construction avoids that obstruction by keeping $r$ and $u$ on small sites in $G$.
