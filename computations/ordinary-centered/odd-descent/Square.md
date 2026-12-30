# The universal squarefree stage in odd adjacent width

This is the second part of the [odd adjacent proof](Proof.md). We use the notation of [the even-width descent](../adjacent-descent/Proof.md) abbreviated ED, and the binary calculations of [the odd penultimate theorem](../odd-adjacent/Proof.md) abbreviated OP. All equalities of differential actions allow the zero vector. The auxiliary dimensions and the number of positions used in each test are fixed before taking the number of slots large. We take $b=a+1$ odd with $a$ sufficiently large, under the induction hypothesis of [Section 1 of the first part](Proof.md#1-the-exterior-constraint).

## 1. Goal and induction

Let the old dimension be $r\ge2$, write $d=r-1$, and take
$$
 U=\mathbb C w\oplus L,\qquad E=\mathbb Cz\oplus U,\qquad
 \xi=z^*,\quad \alpha=w^*
$$
in the displayed splitting, with $\dim L=d$. The old clean spaces at the universal split are
$$
 W_e=\ker(\partial_\alpha^2:\operatorname{Sym}^e U\to\operatorname{Sym}^{e-2}U)
       =\operatorname{Sym}^e L+w\operatorname{Sym}^{e-1}L .
$$
Vary $\alpha$ over all nonzero covectors. The old test variety $Y_*$ consists of tensor lists in these spaces for some common $\alpha$. This is closed by projective projection and irreducible by the parameterization. Write $P=P(Y_*)$ for old ordinary polynomials vanishing on these tests and $K_m$ for vanishing on fewer than $m$ arbitrary positions, all other positions clean for a common $\alpha$. Thus $K_1=P$. A position of ordinary degree $e$ is tested as one symmetric tensor of degree $e$, even when the polynomial is written on powers of vectors. Use $K_0$ for all polynomials. Products on disjoint labels add costs.

Let $I$ be the ordinary ideal of ED §5 for a symmetric $F$ killed by $M$. The special case of the induction hypothesis with no other components would give
$$
                           P^{\#q}\Delta^{\#q}\subset I                  \tag{1}
$$
with fixed $q\ge1$. We will use only the weaker hypothesis (1′) in Section 2, obtained from [the first part, equation (8)](Proof.md#33-the-remaining-task). Our goal is an old bracket of bounded positive order in $I$ nonzero on $Y_*$. This is precisely the missing squarefree prior relation. For an order-$k$ bracket on ordinary columns the $\alpha$-row degree is $k$. Its nonvanishing on $Y_*$ is equivalent to having a nonzero coefficient where this row occurs at most once per label, by polarization and row invariance.

Fix a bounded degree cutoff $D_*$ at least the degrees of generators of $P$ up to permutations, and at least $2d+3$. It will cover all ordinary arguments in the principal tests below, including probe positions with a mark missing. A separate packet $H$ of high degrees is outside this cutoff. We will build a passive output on $t$ positions of order $t$, having only one possible old coefficient $H$ when unhit, with the following property.

* $H$ is nonzero on $Y_*$. Whenever a clean tensor list permits a nonzero evaluation of $H$ using list combinations and contractions, its spans under contractions contain all the $W_e$ through $D_*$.

We use the following convention for indistinguishable packets. If a passive output is obtained by polarizing tensors, every choice of individual positions is distinct. All evaluations, including those with repeated basis entries on a list, are understood by multilinearity.

The induction aims at
$$
              K_m H^{\#N_m}\subset I                                  \tag{2}
$$
on each required bounded number of positions of degrees at most $D_*$. More precisely our basic induction statement uses disjoint products of $m$ fixed bounded generators of $P$ in place of $K_m$. The passage to (2) is in §2. At $m=1$ we prove an intermediate statement also covering polynomials vanishing on one position with at most two $\alpha$ letters and all other positions clean. At $m=0$ we apply the two-copy vanishing argument from the first part. Every bound and exponent may increase a finite number of times. Extra disjoint packets can always be added.

## 2. Supplying pivots by passive packets

We give the argument with the weaker assumption
$$
                         P^{\#q} H^{\#2q}\subset I.                       \tag{1'}
$$
It follows from (1) since each packet has positive order. In the presence of other components we require the packet to vanish whenever the enlarged contracted degree-two span has dimension less than $\dim\operatorname{Sym}^2 E-2$. This is included in the construction below.

We use the finite-list facts of [fixed-rank-polynomials/Proof.md](../fixed-rank-polynomials/Proof.md), abbreviated RT. For any ordinary multihomogeneous polynomial $f$ nonzero at $Y_*$, of individual degrees at most $D_*$, some fixed power of disjoint packets satisfies
$$
           H^{\#N}\in (P,\ \text{row translates and relabelings of } f).
                                                                         \tag{3}
$$
Indeed take lists through the larger of the packet and $f$ degree cutoffs. Use all identifications of the arguments by combinations in each degree, including contractions from higher entries. Impose the clean list condition and vanishing of $f$ under all these substitutions and row changes. Then every evaluation of $H$ vanishes by the spanning property. For the clean condition one can simply use its full finite-list ideal. Its polarized components are in $P$ by definition, since all inputs can be varied independently in the clean spaces for a fixed line. The Nullstellensatz and pigeonholing a finite basis of the evaluation span of $H$ give membership for every sufficiently long product. Polarization gives (3) after symmetrization in classes of at most $\dim\operatorname{Sym}^e U$ per degree. Contractions at a power are polynomial multipliers at that label. The argument at the end of ED §5 removes the symmetrization since the ideal in (3) is permutation invariant. Only packet labels are needed on the right hand side of (3).

In particular, suppose a family of products on separate positions times $fH^{\#N}$ belongs to $I$ for every row translate of $f$. We can supply $f$ or one $P$ on fresh positions using (3). Repeat this $q$ times. The all-$P$ alternative is killed by (1') with $2q$ more packets. Thus the factor $f$ can be removed at the cost of increasing $N$. The stated disjointness is before multiplying by the ordinary multipliers in the ideal calculation.

The conversion of RT §4, equation (2) there, applies with the full fixed cutoff $D_*$ for $Y_*$. The one-column annihilator in every degree is generated by $\alpha^2$. For ordinary inputs through $D_*$ its proof gives a multihomogeneous pivot multiplier $\rho$, nonzero on $Y_*$ with individual degrees at most $D_*$, such that
$$
                  K_m\rho\subset (\mathcal V^{\#m}),
$$
where $\mathcal V$ consists of the bounded generators and allows all row translates. Use the fixed finite-list pivots of RT §4 through $D_*$ and bound the number of ordinary positions being converted at any one step. This inclusion also works with every row translate of $\rho$ by invariance. Apply (3) as above to conclude (2) once the generator version is proved. The start $m=q$ follows from (1'). In an induction step it suffices to convert a bounded number of previously fixed principal coefficients and errors. No uniformity in the number of ordinary argument positions is needed beyond these finitely many applications.

## 3. Recovering the unordered plane and clearing without extra labels

Enlarged clean probes of degree $e$ range in
$$
      W_e+zW_{e-1}=\ker\partial_\xi^2\cap\ker\partial_\alpha^2 .
$$
Use a quadratic $Q$, cubics $S_1,\ldots,S_d$, and a family of degree $2d+2$ probes. In a basis $l_1,\ldots,l_d$ of $L$ the special point for nonvanishing is
$$
                  zw,\qquad zwl_i,\qquad zwl^\nu\quad(|\nu|=2d).         \tag{4}
$$
Products without tensor symbols mean the symmetric product. Every entry is both $z$-marked and $\alpha$-marked exactly once.

At this point the span of the quadratic contractions of the last family is the codimension-two space of all quadratics squarefree in both special letters. Differentiate $zwl^\nu$ in the remaining directions to obtain $zw,zL,wL,\operatorname{Sym}^2 L$. This rank is maximal on clean data. The annihilator is the plane spanned by $\xi^2,\alpha^2$, and its two rank-one lines give exactly the unordered projective covectors $\ell,\eta$. On a pivot chart containing (4), compute the two-dimensional nullspace using independent equations, and continue the two lines algebraically off clean data as follows. On a pencil basis restrict the symmetric matrices to one fixed two-coordinate minor with determinant having two simple projective roots at (4). Take these two roots and on each matrix use a nonzero column or a fixed generic column combination to recover a covector, normalized in a common affine chart. This recovers the desired lines on clean data and gives two analytic choices locally off them. Formulas summed over both orders are rational by symmetric functions. All pivots may be chosen nonzero on (4).

Correct both lines by two successive Newton steps in the chosen charts with equations
$$
 \partial_\ell^2 Q=\partial_\eta^2 Q=0,\qquad
 \partial_\ell^2\partial_\eta S_i
       =\partial_\eta^2\partial_\ell S_i=0\quad(1\le i\le d).           \tag{5}
$$
At (4) their two Jacobian blocks are independent and invertible. For instance $\delta\ell$ is tested on $w,l_1,\ldots,l_d$ for $\ell=\xi$. This holds on an open set of clean data. The derivative of the corrected choice agrees with the implicit solution of (5) through first order. In particular, with the physical ordering $\ell=\xi,\eta=\alpha$ up to scaling, the following properties hold at every clean point of this open set.

* An old perturbation, which is squarefree in $z$, leaves $\ell$ stationary to first order.
* A pure full probe perturbation $z^e$ leaves $\eta$ stationary to first order and moves $\ell$ at most toward $\eta$ projectively. The mixed cubic equations see no such perturbation. Their Jacobian in the $\ell$ block kills the crossing direction by $\partial_\eta^2 S_i=0$. Hence the plane $\langle\ell,\eta\rangle$ is stationary.
* On entirely marked probe data $Q=zQ_0$, $S_i=zT_i$ with $Q_0$ old linear and $T_i$ old quadratic, the restriction of $\eta$ to $U$ through first order is determined projectively by
$$
                            \partial_\eta^2T_i=0\quad(1\le i\le d).
                                                                         \tag{6}
$$
Here the old perturbations are also marked, and the initial line is the common annihilating line. The old chart Jacobian is invertible at (4). This concerns the first jet near the common clean locus. It does not assert that the quadratics by themselves have a unique common projective zero.

Choose primal vectors $h_\ell,h_\eta$ dual to $\ell,\eta$ in the span of $\partial_\ell Q,\partial_\eta Q$, whenever this pairing is invertible. This holds at (4). At clean data with physical ordering and normalized lines they have the form $z+L$ and $w+L$, respectively. Rescaling the lines rescales the primal vectors inversely.

### Clearing

The orbit of (4) under $\mathrm{SL}(E)$ is closed. Normalize the lengths of the two images $z',w'$ to be equal by inverse rescaling, which preserves the orbit data. For a sequence of bounded images of the tuple put $p=\|z'\|\|w'\|$. Norm of a symmetric product of a fixed number of nonzero linear forms is comparable to the product of their norms by compactness. Thus $p$ and $p\|l_i'\|^{2d}$ are bounded. The determinant-one condition gives $1\le p\prod_i\|l_i'\|\le C\sqrt p$. The normalized matrices are therefore bounded with determinant one. This proves Euclidean closedness, hence algebraic closedness by constructibility of the orbit.

All subsequent formulas sum over the two orders of the lines, are unchanged by projective rescalings, and are invariant on clean data. For a finite group of such formulas choose one common polynomial denominator $d_0$ on the tuple of probes, nonzero at (4). Include any desired positive power of a minor imposing the full contracted degree-two rank there. Its translates generate an ideal with zero set disjoint from the closed orbit. By the Nullstellensatz some polynomial combination of translates of $d_0$ equals one on the orbit. Use that same combination of the corresponding cleared numerator formulas, and average over the special unitary group. The resulting polynomials are special-linear invariant. On clean data they are the prescribed expressions times the same invariant scalar, equal to one on the orbit. If the formulas are calculated to leading order from the values and first derivatives of the corrected lines, that leading calculation is multiplied by the same scalar by uniqueness of the implicit first jets. For a generic pair consisting of the translating matrix and the clean data, the chart applies and the same order-of-vanishing identities hold. After the polynomial clearing these identities extend to all translating matrices by density. For the equalities comparing leading terms one first clears any remaining denominators in the fixed clean parameters. This argument allows a particular translated chart to miss a particular split. The identities are linear in the cleared polynomials, so they persist after averaging, specialization and polarization. By including the minor with a spare power the clearing can also be required to vanish when the contracted quadratic span is deficient.

We need a refinement ensuring that the leading scalar can be chosen with a prescribed simple dependence on the cubic probes. The pencil recovery and all rank tests can use the final high family in (4) alone, with no $S_i$. The orbit of the high family and $Q$ alone is closed by the same proof. Write
$$
 B_i=\tfrac12\partial_\alpha U_i\in L
       \quad \text{for } S_i=zU_i,\quad U_i\in W_2,\qquad
    [B]=\det_L(B_1,\ldots,B_d).
$$
On entirely marked clean data the initial Newton denominator, its chart Jacobian determinant, is a scalar independent of $S_i$ times $[B]^2$. Indeed the Jacobian is block diagonal in the two lines. Each block tests the crossing by $Q$ and the remaining directions by the $B_i$, independently of the crossing. The same holds on clean data before imposing marks, with $B_i$ interpreted as the mixed contractions of the $S_i$ in the common kernel. The second Newton denominator on clean data is the same, up to denominators cleared from the first step. The power of the initial Jacobian can be increased arbitrarily. All remaining denominators, after restriction to clean data, involve only the high family and $Q$, apart from powers of this same Jacobian. In forming a common polynomial denominator, take norms over the two choices of the pencil root and clear initial chart denominators using the high family only. On clean data this multiplies the powers just described.

We can therefore arrange that the common scalar on entirely marked clean data contains exactly the cubic dependence $[B]^h$ for an arbitrarily large even $h$. Here is the modification of averaging. On the closed orbit of the high family and $Q$, the functional on cubic inputs given by the $h$th power of their mixed determinant is regular and invariant under simultaneous change of basis. At (4) it is $[B]^h$, extending to arbitrary cubic inputs by taking their $zwL$ components. Its descent to the orbit follows directly from the stabilizer. Preservation of $zw$ preserves the unordered lines of $z,w$ with inverse rescalings. The high tensors determine $L$ and its basis up to the common finite scalar acting trivially on the indicated power. The order-two interchange has no sign after an even power. Equivalently one can calculate it locally by the covector recovery and the normalization by $Q$. For each clearing chart the denominator on this orbit, on cubics squarefree in the two split directions, equals that functional times a regular scalar on the base orbit. To see regularity, evaluate the cleared polynomial on local cubic inputs where the functional is nonzero and divide by it. The result is independent of the choice of those inputs, and the calculation holds also where the chart denominator vanishes by polynomial continuation. The translates of these scalars have no common zero on the base orbit. Use the Nullstellensatz in its coordinate ring to combine them to one using polynomials in the high family and $Q$ only. Average as before. The common scalar is now $[B]^h$ on (4), with the stated dependence on cubic inputs on all clean data. We use no other $S_i$ in scalar multipliers.

The leading calculations below use the component of this scalar with equal determinant cost and number of probe arguments. This is automatic at (4). More explicitly take multihomogeneous components and sum only over the components in which the number of probe arguments equals the invariant determinant exponent contributed by them. At the special point all omitted components vanish by the $z$ weight. One may see the same fact for the scalar itself by evaluating the preceding clearing with the constant formula $1$. Thus the sum of the retained components is nonzero on (4) and has the same power $h$ on each cubic probe. To ensure a single common multidegree when needed, one can take the finite linear family of retained components. Each polarization gives a separate identity and the family can be reassembled in ideal membership statements. In the terminal tests each such component uses its own number of quadratic probes. We increase the initial powers of the quadratic pivot if necessary so that there is at least one such probe. We take $h\ge4d+4$ even throughout.

## 4. Balanced scalar packets

Use the notation
$$
     D(p_1,\ldots,p_d)=\det_E(h_\ell,h_\eta,p_1,\ldots,p_d).
$$
For $N>d$, let $a_N=\dim\operatorname{Sym}^N L$, $k_N=Na_N/d$ (an integer), and take $a_N$ fresh tensor arguments $R_j$ of degree $N+2$. Use
$$
   J_N=\det_{\operatorname{Sym}^N(E/\langle h_\ell,h_\eta\rangle)}
               ((\partial_\ell\partial_\eta R_j)_j)
$$
with determinant volume induced by $D$. Equivalently, write the determinant on $N$th powers in a $d$-space as a bracket polynomial of order $k_N$ and replace each bracket by $D$. The transformation under $\ell\mapsto c\ell,\eta\mapsto c'\eta$ is $(cc')^{a_N-k_N}$. Use the packet
$$
             J_N^2\prod_{j=1}^{2(k_N-a_N)}\ell(p_j)\eta(p_j)             \tag{7}
$$
with new low quadratic labels $p_j$. This is symmetric under line interchange, and has $2k_N$ auxiliary labels after polarizing each doubled high input on two distinct positions with the same determinant cost. Indeed its degree is $2k_N(d+2)$ by $dk_N=Na_N$. It is nonzero at high inputs $zw\operatorname{Sym}^N L$ forming a basis in the remaining letters and low inputs $zw$. Clear and polarize using §3. A component with the required equality of labels and determinant cost exists by the weight argument there.

Take $N>D_*$ for the packet $H$ of §1. Include the rank factor of §3 with a spare power. On wholly marked clean inputs the old coefficient of the polarized output can only be nonzero if the high contractions by $\alpha$ span $\operatorname{Sym}^N L$. For before polarization its factor $J_N^2$ requires precisely this span on the high arguments $zX$ with $X\in W_{N+1}$. If an old list cannot supply it, all substitutions and polarizations give zero. Conversely the special data above give nonvanishing. By contraction the old list then spans all $\operatorname{Sym}^j L$ for $j\le N$. Contract the high inputs in $L$ directions and subtract these pure terms to get all $w\operatorname{Sym}^{j-1}L$ through $j=N$. This proves the spanning property. The rank factor also gives the additional vanishing requested after (1'), preserved on list spans by polarization. Since the order and number of labels agree, when unhit this packet has every label marked.

For principal tests we need arbitrarily many groups of $d$ low labels in (7), with high degrees bounded. Use a variant with $d$ high probes $R_i$ of degree $2d+2$. Contract each by $\partial_\ell\partial_\eta$ to a tensor of degree $2d$, and take $2d$ copies of $D$, one entry from each tensor in every copy. At powers this is simply $D^{2d}$, extended by polarization in each argument. Its weight is $(cc')^{-d}$. Multiply by $d$ low factors $\ell(p_i)\eta(p_i)$ as above. This scalar is symmetric under interchange, is nonzero on $zwl_i^{2d}$ and $zw$, and its $2d$ arguments have determinant cost $2d$. Take as many such groups as desired. All groups are cleared simultaneously using the same probe chart of §3. We call a group used when one additional factor
$$
                          D(p_1,\ldots,p_d)                             \tag{8}
$$
is inserted on its low labels. It raises their degrees from two to three and supplies the inverse scaling for one binary bracket. For a binary expression of equal bidegree $(k,k)$ in the two covectors use $k$ groups with (8), and keep any desired extra groups unused. The combined expression is independent of normalizations and has total determinant order
$$
                                K=k+R                                 \tag{9}
$$
for $R$ auxiliary arguments, excluding all active binary labels. Indeed the binary expression and the added $k$ factors together contain $(d+2)k$ extra letters. Sum over both orders of the lines. For a bracket graph the two signs from the binary determinants and (8) cancel.

On entirely marked old data, each low label in a used group contributes one $\alpha(p_i)$ and one remaining argument of (8). In the leading calculation at the physical choice the latter determinant reduces to
$$
                        \det_U(h_\eta,p_1,\ldots,p_d)
$$
for $h_\eta$ normalized by $\alpha$, because $h_\ell=z+L$ and the other entries are old. These groups are kept separate from the recovery probes.

## 5. A cubic forcing exterior purity

Use $m$ independent old squares as our basic exceptional inputs at cost $m$. We also use a single cube at cost one in the intermediate step of §1. Uniformly write the list of exponents $c_i$ as either $m$ copies of two, including the empty list, or a single three. Put $e=\sum_i(c_i-1)$, so that $e=m$ or $e=2$ for the single cube. In this section $m$ denotes the **number** of entries, also for the single cube.

Let $s\ge\max(0,6-e)$ be the number of activated old linear positions required. Use a cubic receiver $u$, $m$ positions $v_i$ of degrees $c_i+1$, and $s$ activated positions. Of these last positions designate $j=\max(0,6-e)$ as unmarked donors $a_i$ of output degree one, leaving $s-j$ regular quadratics $b_i$. Use $p=e+j-3\ge3$ private singleton marks $t_i$. The principal expression before sum, clearing and polarization is
$$
 \ell(u)^3
    \prod_i\ell(v_i)\eta(v_i)^{c_i}
    \prod_{i=1}^{s-j}\ell(b_i)\eta(b_i)
    \prod_{i=1}^j\eta(a_i)
    \prod_{i=1}^p \ell(t_i).                                           \tag{10}
$$
Its bidegree is $(k,k)$ with $k=s+\sum c_i$. Include the groups of §4 and arbitrarily many separate passive packets $H$. As usual $R$ will include all auxiliary labels, including the latter packets, in (9). The $H$ arguments are always separate from the principal analysis.

Assume (2) at $m+1$, using sufficiently many untouched packets. Thus all terms of cost $m+1$ vanish, even if one separate packet is hit. We show the only surviving receiver is $u$, with all other positions marked except the $a_i$ and ordinary exterior vacancies.

On a clean ordered branch exactly one of the lines is physical. At an old position $v_i$ the factor containing $\eta^{c_i}$ costs at least one, either an arbitrary old input there or one or more changes of the line. If the line is physical the old input itself stays squarefree in the physical letter. A full probe hit cannot save this unit. In the physical ordering $\eta$ stays stationary to such a hit through first order. In the reversed ordering a clean $v_i$ with a single motion of the physical $\eta$ toward $\ell$ still repeats $\ell$ or has more than one physical occurrence. This uses the additional factor $\ell(v_i)$. One probe hit can occur, differentiated only once, and all products are polarized on distinct labels. A full hit on $v_i$ itself costs at least one on that factor as one of the covectors there annihilates $z$. In this case there is no full probe hit.

If $u$ is old its cube costs another unit, even with a pure probe hit, since every clean input is squarefree in the selected line and two moving copies would be needed. At a true receiver the reversed order costs another unit for the same reason. In the physical order every available unit must be used on the $v_i$ and none on any other factor, including scalar factors. The covector $\ell$ is stationary through first order under every old probe change. This forces the stated active marks. The $\eta$ in a donor annihilates $z$. Exactly $R$ marks remain for the $R$ auxiliary positions, so they are all marked. The same conclusion holds when calculating the coefficient only modulo $K_{m+1}$.

Let $X$ be the resulting old coefficient applied to $F$, including the separate passive packets. This coefficient has order $K=R+s+\sum c_i$ and is supported on $R+s+m=K-e$ labels. All $j$ internal donors are fixed and are strict transfers from $D+1$ to the initially empty receiver, where $D=b-K$. The other
$$
                       a-(K-e)=D-1+e
$$
positions are vacant before donations and include the private marks. Indeed the receiver obtains $D+2$ letters in total, $j$ of them from the designated donors, leaving $p$ unused choices on the vacant set.

By OP §2 the old vector $X$ has on those vacant positions the type and direction
$$
                  \det^{D+1}\otimes\operatorname{Sym}^{D-1+e}(V^\vee),
                   \qquad \prod_{i\ \mathrm{vacant}}y_i,              \tag{11}
$$
where $V$ is their slot space. For $p>3$, first fix $p-3$ of these assignments and use the three remaining private marks in the OP argument. The resulting shear identities extend to all vacant positions by varying the fixed assignments. The fixed donor transfers commute with those shears and cancel by strictness. In particular no cofactor padding is needed. Since the smallest part in (11) is $2-e$, whenever $e\ge3$ polynomiality gives $X=0$.

### 5.1. The case of no exceptional inputs

If $m=0$, (11) gives the exterior identities (2) of the [first part](Proof.md#1-the-exterior-constraint). By its Section 1.1 two disjoint copies annihilate $F$, since $r\ge2$ and the total number of letters below the first $a-r$ rows is bounded by the induction on rank. The product is nonzero on the clean old test by Section 6 below.

## 6. Leading terms and lifting activated labels

Calculate the old coefficient before applying it to $F$. We may use repeated tensor arguments before polarization by reassembling multilinear identities. At a marked old input of degree $e$ in an output of degree $e+1$, the substitution $v+tz$ gives $(e+1)zv^e$. We keep these fixed factors when comparing binary coefficients and discard a common nonzero scalar for a single selected old polynomial.

Write $Q=zq$ and $S_i=zU_i$, with $q$ old linear and the $U_i$ old quadratic. For a quadratic $X$ write
$$
 c(X)=\tfrac12\partial_\alpha^2 X,\qquad b(X)=\tfrac12\partial_\alpha X .
$$
For $X$ clean, $b(X)\in L$ and let $a_i(X)$ be its coordinates in the basis $B_i=b(U_i)$. The requirement that these form a basis holds on a dense open. The corrected jet of $\alpha^2 X$ under simultaneous old variations is
$$
         g_X=c(\delta X)-\sum_i a_i(X)c(\delta U_i).                    \tag{12}
$$
Indeed (6) gives $2\,\delta\eta(B_i)=-c(\delta U_i)$ on normalizing the initial line to $\alpha$. First derivatives of the normalization do not affect (12). For a cubic $X$ the jet of $\alpha^3 X$ is just $\alpha^3\delta X$, using the notation for evaluation of symmetric tensors. All terms varying the covector still involve $\alpha^2$ on a clean input. We consider total first jets here, allowing separate variables for each perturbation. Products of these first jets give precisely the leading term of cost $m$ by the product rule in §5.

For the purpose of a common rational representative for these jets, recover the old projective line by the annihilator of quadratic contractions of the old high family. This has dimension one at the special marked data because $wL^{2d}$ spans $wL$ and $L^2$ under contractions. Continue a rank-one square by a generic column as in §3. With an old affine normalization, apply one Newton correction using (6), and write the resulting covector as $\theta$. It is rational on an old chart and has the required value and first jet at every clean marked input there. It uses none of the active labels. It can be taken homogeneous of degree zero under independent scaling of each input. For the contraction pivot, choose individual contractions of individual input tensors, including all monomials of the required degree as needed. Their selected nullspace is unchanged by rescaling the input tensors. The Newton equations separately rescale without changing their step.

At leading order the selected old coefficient, apart from the separate $H$ packets and a common nonzero scalar, has the form
$$
           M\,\prod_i\theta(v_i)^{c_i}\prod_{j=1}^s\theta(b_j)          \tag{13}
$$
where $b_j$ now denotes every activated position, including those treated as donors. The scalar $M$ on the auxiliary labels has the following features.

* It is a rational function regular on the chosen chart and nonzero at some entirely marked clean specialization. At this order only its clean value matters. It is obtained by setting $\ell=\xi,\eta=\alpha$ in the remaining factors after normalization, and multiplying by the common scalar of §3.
* In the repeated cubic variables it has precisely the dependence $[B]^h$ of §3. In the repeated quadratic probe it contains $(\alpha q)^p$ for its full polynomial degree $p$ there. In particular all those marked quadratic positions are interchangeable with the activated linear positions in (13).
* Before use of a group in (8), its low positions each contribute only $\alpha(p_i)$ up to common normalization. Adding (8) inserts $\det_U(h_\eta,p_1,\ldots,p_d)$ and does not change the marked leading dependence on any other group.

For the second assertion concerning $Q$, evaluate on clean old data and count the total number of $\alpha$ letters. The scalar clearing has as many marked old arguments as its determinant order. Every such argument permits at most one $\alpha$ and thus must supply one. Hence it depends on $q$ only through $\alpha(q)$. The high contractions in the groups of §4 belong to $L$ and are independent of $h_\eta$ when put in $D$. The used low labels already contribute $\alpha(p_i)$ and the remaining $p_i$ in their determinant are consequently restricted to $L$. Thus that determinant is independent of the $L$ part of $h_\eta$ as well. These calculations hold in the leading jets because every exceptional input is spent on one of the $m$ factors. For the square case this includes the possibility of a first-order change on a cubic probe instead of the active input. Formula (12) has no dependence on $Q$. The statements hold for individual retained multidegrees, since $\theta$ and the scaling of the covectors can be fixed invariantly under rescaling each probe argument. After clearing denominators (13) is an equality modulo terms having zero jets below total order $m+1$ on the old clean tensors. Full polarization of such errors belongs to $K_{m+1}$ by using independent Taylor variables on the exceptional positions.

### 6.1. Lifting

Use a common clearing in §3 and the same auxiliary groups for tests with different numbers of activations. Denote by $X_s$ the vector from §5 with $s$ activations, including the passive packets. Choose one unused group, insert its factor (8), and increase $s$ by one using a new label $b$. Then up to an overall nonzero normalization,
$$
                    X_{s+1}=[b,p_1,\ldots,p_d](\partial)X_s .          \tag{14}
$$
To see this compare the two leading expressions from (13). The new factor on the left is
$$
                  \alpha(b)\det_U(h_\eta,p_1,\ldots,p_d).
$$
On the right it is $\det_U(b,p_1,\ldots,p_d)$. Their difference is a sum with a factor $\alpha(p_i)$ by multilinearity in the splitting $U=\mathbb C h_\eta\oplus L$. On that label the preceding unused group already has $\alpha(p_i)$. This extra square costs one beyond the original $m$. More explicitly, when testing on at most $m$ exceptional positions, the old leading term uses all of them either at the $v_i$ or in the corrected jets, so the low labels are clean. The extra square kills such a low tensor. The same conclusion holds after polarization since each $p_i$ is a separate label. The leading terms of (14) therefore agree up to normalization and the difference is killed by (2) at $m+1$. This comparison is directly on the polynomial coefficients. The rational representation of their jets needs no denominator for this comparison. All errors have degrees within the cutoff, with the untouched high packets kept outside them.

The same comparison holds for any permutation of the added singletons among the new groups. With two new groups using a common new singleton position the right hand side vanishes, since the additional factor there is then a square. The terms using $\alpha(p_i)$ at some low position vanish as before. In particular the right sides may be symmetrized in the new singleton inputs without changing their actions on $F$.

## 7. Gluing the regular positions

Take the square cases $m=1,2$ or the single cube. Choose $s$ at least two larger than the lower bound in §5. For any two activated positions regard them as added last by (14). First take the case where both are explicit activations. The vector before adding these two has type (11) on its then vacant positions with slot space $V$, say of dimension $v$. The two additional brackets, symmetrized in those positions as above, give an equivariant map on
$$
                    \operatorname{Sym}^2 V\otimes
                              \operatorname{Sym}^v(V^\vee)
$$
up to the final determinant twist $\det^{D+1}$. This is because the $p_i$ in (14) are outside $V$. If the earlier vector is zero the conclusion is automatic. Otherwise restrict to its cyclic copy of the indicated representation. The kernel contains $X_1^2\otimes\prod_i y_i$ by the repeated-singleton observation. As in OP §4.2 the tensor product is multiplicity free and the kernel element detects the components with zero and one contraction. Explicitly its value and the result of one contraction $\sum_i\partial_{X_i}\partial_{y_i}$ are nonzero on $\sum_i X_i y_i=0$, by adjusting an unused $X$ variable. Hence only the fully contracted component occurs. This gives $\det^{D+1}\operatorname{Sym}^{v-2}(V^\vee)$ with a negative letter exactly on each position still vacant.

The same conclusion holds with any two marked recovery quadratic positions in place of explicit activations, or with one of each, by interchangeability in (13) and the induction at $m+1$. Polarizing in these arguments gives the ordinary permutation identities before differentiation and the common determinant sign after passage to complementary minors. The scalar sign does not affect the claimed type. In particular for all activated positions, including the recovery quadratic positions, a shear into one of them vanishes if its source is another of them or a vacant position. Two shears into a vacant position vanish if their sources are on this whole set away from the target, since at most two activated indices need to be covered. By OP §4.2, on the union of the vacant and activated positions the resulting type is
$$
                     \det^{D+1}\operatorname{Sym}^{D-1+e}(V'^\vee),
                    \qquad \prod_{i\ \mathrm{vacant}}y_i .             \tag{15}
$$
One can also deduce this directly by the big-cell bound of OP §2 followed by complementation. The complement has zero degree on activations and degree one on vacancies, with symmetric direction on the latter by odd width. All remaining positions are spectators.

### Normalization for the terminal graphs

For the two-cubic graphs of OP §6 use $n$ displayed regular quadratic positions and no active singleton. The binary determinant order is $n+3$. The old regular-receiver pattern has $s=n-1$ activated positions and two old squares, and a cubic receiver with the other cubic unmarked gives a single old cube and $s=n$ activations. Both use the same number $n+3$ of groups. For the one-cubic graph of OP §7 the binary determinant order is $n+2$ with $n$ regulars, a singleton and one cubic. The old pattern at the singleton receiver has $s=n$ activations and one square. Use $n$ arbitrarily large subject to the parities required there. These counts leave enough activations for (15) and require only a single common clearing for each finite collection of graphs and cubic tests.

Choose the scalar clearing component nonzero on (4), so its order is even. Indeed the transposition of $z,w$ fixes each argument in (4), and an invariant of odd determinant degree changes sign under this transposition. The other auxiliary groups contain $2d$ labels each. The separate high packet $H$ also has even order by the same transposition argument on its entirely marked specialization. Hence $R$ is even and the total order has the prescribed parity whenever the binary order does. In every case the free transfers and the compression of an exchange against an activated set are exactly those of OP §5, since (15) is the identical hypothesis with arbitrary multiplicity spaces as spectators.

## 8. The terminal binary tests and their coefficients

We give the details of the two lowest positive costs. In this section all old coefficient comparisons are made modulo the higher costs already excluded, with the required disjoint spare packets. At cost one we first deal with a cubic exceptional argument, then with exceptions of $\alpha$-degree two only. This last restriction concerns the allowed test inputs in the coefficient comparison.

### 8.1. Conventions

Take the cubic multiplicity $h$ of §3 even, with $h\ge4d+4$. Write $\mathcal S_i$ for the $h$ positions obtained by polarizing $S_i$, $\mathcal S$ for their union, and $\mathcal Q$ for the $p\ge1$ positions from $Q$. Use $\mathcal R$ for the $n$ regular quadratic positions of OP, with $n$ odd and sufficiently large. All these sets are separate. The remaining auxiliary positions are the high probes, the determinant and normalization factors and the spare packets, as in the preceding constructions. We take the total order $K$ even in the tests with two cubics and odd in the test with one cubic. In each test the auxiliary order equals the total number of its auxiliary positions. Take $a$ large enough for these fixed choices. We use $D=b-K$ and $M_0=D+1$ for the two degrees denoted by $D,m$ in OP §5.

Use the polynomials in OP §§6–7 in the recovered plane. In the following formulas the two active positions are $x,y$ and their formal color coordinates are $s,t$, with old scalar coordinate one. The letters $A,B,C$ are the binary regular probe entries of OP §1.2, so that the vector power with coordinates $(z',w')$ gives $((w')^2,z'w',(z')^2)$. Set $\delta=B^2-AC$. In the first two tests $x,y$ are cubic and the active order is $K_0=n+3$. Use

$$
 \begin{aligned}
 P_1&=(s-t)^2(Ast-B(s+t)+C)\delta^{(n-1)/2},\\
 P_2&=(Ast-B(s+t)+C)^3\delta^{(n-3)/2}.
 \end{aligned}
$$
Use $P_2-P_1$ for the two squares and $P_1$ for the subsequent single cube. For the final single square $x$ is cubic and $y$ linear. The order $K_0=n+2$ test is
$$
             P_*=(s-t)(As^2-2Bs+C)\delta^{(n-1)/2}.
$$
Each binary bracket is accompanied by (8), and common clearing, normalization and order summation are as in §§3–4. Interchanging the ordering changes both products by the same sign. We write $K_0$ for active order locally, unrelated to the zero-cost space of §1.

In comparing contributions we remove a common factor equal to the product of output degrees of all the auxiliary positions, excluding the separate passive packets which may be counted on their own. Indeed the marked substitution at a position of output degree $c$ is $c zV$ for its old tensor $V$. A full hit or an unmarked input brings no such multiplier. Thus for a hit in a cubic probe combined with an unmarked quadratic probe we must divide by $3\cdot2$. For active positions use ordinary coefficient extraction directly on the three formulas above, already including marked multiplicities. In particular $2zw$ has $B=1$.

### 8.2. Counting the physical letters

Project each active entry to the recovered plane, with coordinates given by the ordered lines. Count the actual copies of $z$ among the active entries, including the full power for an active receiver. Denote the count by $t_z$. If $t_z>K_0$ the bracket expression is identically zero, since all these copies have the same image. If $t_z=K_0$, every bracket uses one of them. The evaluation on every other letter is then by the same effective old functional
$$
                  \theta_0=(\ell(z)\eta-\eta(z)\ell)|_U
$$
up to sign. In particular all ordinary binary coefficient calculations with exactly this count remain valid for moving lines, even when some individual coefficient is zero.

Near the physical ordering take coordinates on the plane with the following properties. The image of $z$ is $(1,0)$, the first functional vanishes on $w$, and the second gives one on $w$. These coordinates exist locally and change the binary expression by an invertible scalar. The first functional restricted to $U$ is called $v$. It vanishes on $w$. The second functional restricts to a multiple of $\theta_0$. Each missing letter in $K_0-t_z>0$ requires one use of $v$.

Here we use a small strengthening of the first-jet calculation of §3. The two Newton steps agree with the implicit solution of (5) through Taylor order three at clean inputs. Indeed the initial approximation agrees in order zero, and each step squares the order of the error at an invertible Jacobian. With arbitrary small perturbations that are squarefree in the physical letter, the implicit solution has $\ell=\xi$ projectively. The remaining equations give $\eta$ by their invertible block. Consequently every occurrence of $v$ in these jets needs a full probe hit. Only one such hit can occur and it enters only once after polarization. Moreover $v$ has no first derivative for a pure hit on clean data by §3. The normalized second functional has no such derivative either.

It follows that $K_0-t_z\le1$ at the costs considered, and equality needs both a full probe hit and one old unit. Here an old unit means a variation at one old position away from the clean subspace. A marked active cubic without a full hit costs at least one old unit. Indeed on a clean input its two old letters cannot both supply $\alpha$, and using $v$ still costs one. An unmarked active cubic costs at least one old unit as well, and if its own input is clean it needs two. These are separate costs on separate active factors by the product rule. We count Taylor orders via separate formal variations, before polarization. In particular at cost two the mixed jet of one hit and one old unit can multiply a first jet in another old unit.

For an auxiliary receiver outside the separate packets, $t_z\le K_0-1$ in the two-cubic tests because there are only $n+2$ binary positions. Thus both cubics must be marked, all regulars must be marked, and the receiver is impossible for the single cube test. For the single square test, the linear $y$ cannot be marked when an occupied position other than $y$ receives. Indeed, after removing all the disjoint passive factors, write $K_{\rm pr}$ for the order of the principal expression with its chart and balancing groups. Its old support would be at most $K_{\rm pr}-2$. Its $\alpha$-row has weight $K_{\rm pr}$, and the inputs allowed at this stage can supply at most one $\alpha$ per positive position with at most one extra in all. This counts the whole principal coefficient after clearing. Hence for an auxiliary receiver the single square test again needs $t_z=K_0-1$, now with $y$ unmarked and all other active positions marked.

A receiver in a separate passive packet contributes nothing. Let its packet have order $t$. It leaves at most $t-1$ old positions in that packet. Its old coefficient belongs to $P$ by counting the $\alpha$ row on fewer positions than its order. All other packets are unhit and fully marked. There is no full probe hit in the principal component, and both old cubics or the one old cubic cost their full old units there. In particular the one-square test has a principal coefficient in $K_1=P$ in the cost notation of Section 1. The product with the hit packet therefore vanishes by the higher-cost induction. For the packet factor in $P$ one may expand it in the fixed generators on its own labels. Convert the principal component at cost $m$ by the pivot argument of §2, retaining this separate additional generator, then strip the pivot using more untouched packets. This uses the generator statement at $m+1$ and does not require the high packet degrees to be within the principal cutoff.

In all terms without an auxiliary receiver, $t_z=K_0$ is necessary. Exactly all auxiliary positions must then be marked, by total $z$ weight. We obtain the following list.

* For two cubics a regular receiver leaves the other regulars and both cubics marked. A cubic receiver leaves either one regular unmarked or the other cubic unmarked. No exterior receiver is possible. The latter cubic pattern has coefficient zero identically in $P_2-P_1$. In the single cube test the patterns with two old doubles vanish at the one-unit cost.
* In $P_*$ a receiver $y$ leaves the remaining positions marked. A regular receiver leaves $y$ unmarked, and a cubic receiver leaves one regular and $y$ unmarked. An exterior receiver requires all positions marked.

For these terms the effective old functional has precisely the leading jets of §6. Each required old square gives (12), and an old cube gives $\alpha^3\delta X$. Every available old unit is spent on these factors, so all remaining scalars have their clean values.

### 8.3. The mixed term

The remaining receiver must induce the mixed motion of $v$ with one old variation. A full hit outside $Q,S_i$ cannot do this, since the implicit equations use only those probes. A full hit in $Q$ forces all other auxiliary positions marked. With $Q=zq+\epsilon z^2$, $S_i=zU_i$, take $\eta(z)=0$ solving (6), and $\ell=\xi-\epsilon\eta/\eta(q)$. This solves (5) also for arbitrary small marked variations. The plane still contains $\xi$ and $v=0$.

For a full hit in $S_i$ exactly one other auxiliary mark is absent. If this absence is outside $Q$, then $Q=zq$ forces $\eta(z)=0$, and $\ell=\xi$ still solves its equations with the full cubic perturbation. Only the combination of a full $S_i$ and an unmarked $Q$ remains.

On repeated data put
$$
              Q=zq+\tau R,\qquad S_j=zU_j+\epsilon\delta_{ij}z^3
$$
with $R$ an old quadratic. The other variations, including those of $R$, are old. Here $\tau$ selects the unmarked position. To count Taylor orders precisely, use $Q_0=zq+\tau R_{\rm clean}$ as clean base and $\tau\,\delta R$ as the old perturbation there. The clean base satisfies the two square conditions for all $\tau$. The Jacobian is generically invertible at $\tau=0$, hence also over the series ring in $\tau$. We need through degree three in the hit and the old perturbations, even for a coefficient involving $\epsilon\tau$ and two old variations. Taking the $\tau$ coefficient of these identities requires no further Newton step. Extract $\epsilon\tau$ and the first old order. At $\epsilon=0$ take $\ell=\xi$ and obtain
$$
              \eta(z)=-\tau\,\frac{g_R}{\alpha(q)}
$$
at this order by $Q(\eta,\eta)=0$ and (6). Here evaluations on tensors are symmetric multilinear evaluations, with $Q(\eta,\eta)=\tfrac12\partial_\eta^2 Q$. The first old variation of $\eta|_U$ at $\tau=0$ is used in $g_R$. In particular one must include variations on other marked $S_j$ even when $R$ is itself clean.

Normalize $\ell(z)=1$. Its old restriction at this mixed order kills $q$ by $\ell^2 Q=0$. On $L$ it agrees with $v$, since changing gauge there would multiply its already mixed order by a vanishing perturbation. The symmetric evaluation of $zU_j$ on $(\ell,\ell,\eta)$ has first term $2v(B_j)/3$. Its pure perturbation adds $\epsilon\eta(z)\delta_{ij}$. Thus at the indicated order
$$
             2v(B_j)=3\epsilon\tau\,\delta_{ij}\frac{g_R}{\alpha(q)} .
$$
The old part $X$ of a marked active cubic $3zX$ can supply one extra physical coordinate at this order, with multiplier $2v(b(X))$ times the ordinary coefficient of $s^2$ in the vector-power expansion. This follows by expanding the tensor $3zX$ in the plane. Its $z^2w$ coefficient is $3\cdot 2v(b(X))$, while the corresponding coefficient of a vector cube is $3s^2$. The same holds at $y$ for two cubics. One may not use this extra coordinate on a regular slot or the linear $y$ in the single square test, since that would leave the full cost of the old cubics to pay in addition.

Write $M$ for the auxiliary scalar of (13), and $M_-=M/\alpha(q)$, on the repeated data. In all expressions below the unchanged factors of the binary regulars and the separate packets are understood. After dividing by $3\cdot2$ for the two auxiliary changes, the mixed term for the $s^2$ coefficient is consequently
$$
          \tfrac12 M_-a_i(X) g_R
$$
in the one-square case, with the extra factor $g_Y$ for the other cubic in the two-square case. The scalar cannot itself vary at this order. Both the corrected lines and all the mixed calculations agree through the required jets on every clearing chart. Thus averaging and the common clearing of §3 preserve these comparisons.

### 8.4. Writing the mixed term using exchanges

For any quadratic input $X$ use $\mathcal D_i^X$ for the derivative replacing $U_i$ in the direction $X$, and simultaneously $\delta U_i$ in the direction $\delta X$. The power $[B]^h$ and (12) give
$$
 \mathcal D_i^X M_-=h a_i(X) M_-,\qquad
 \mathcal D_i^X g_Y=-a_i(Y)g_X.
$$
The second equation follows by differentiating the coordinates in the moving basis $B_i$.

For two squares put
$$
 \begin{aligned}
 U'&=M_-(a_i(X)g_Rg_Y+a_i(Y)g_Rg_X),&
 V'&=M_-a_i(R)g_Xg_Y,\\
 L_X&=\mathcal D_i^X(M_-g_Rg_Y),&
 L_Y&=\mathcal D_i^Y(M_-g_Rg_X),&
 L_R&=\mathcal D_i^R(M_-g_Xg_Y).
 \end{aligned}
$$
Then $L_X+L_Y=(h-1)U'-2V'$ and $L_R=hV'-U'$, so
$$
                    U'=\frac{h(L_X+L_Y)+2L_R}{(h+1)(h-2)}.            \tag{16}
$$
For a single square use
$$
 U'=M_-a_i(X)g_R,\quad V'=M_-a_i(R)g_X,\quad
 L_X=\mathcal D_i^X(M_-g_R),\quad L_R=\mathcal D_i^R(M_-g_X).
$$
Now $L_X=hU'-V'$ and $L_R=hV'-U'$, giving
$$
                       U'=\frac{hL_X+L_R}{h^2-1}.                    \tag{17}
$$

These are identities of leading coefficients. For example $M_-g_Rg_Y$ is the regular reference coefficient with one regular linear factor retained on the original binary regular and with an old square at the designated quadratic probe instead. Interchangeability follows from §6. All expressions on the right are consequently obtained from actual coefficients by relabeling and polarization modulo the higher-cost errors. The rational identities need only be checked on the dense pivot set. To compare with a particular choice of the full $S_i$ label and absent $Q$ mark, polarize in the $h-1$ remaining $S_i$ arguments and $p-1$ remaining $Q$ arguments and divide the extracted coefficient of $\epsilon\tau$ by $hp$. Indeed multilinearity gives $hp$ choices in the repeated input. Each $\mathcal D_i$ supplies a factor $h$ by differentiating the repeated argument, hence only a factor $1/p$ remains for each choice. Thus we sum over all cubic probe positions and average over all quadratic probe positions. This convention applies also for $p=1$.

## 9. The terminal equations

Use the notation
$$
 A_{ij}=E_{ij}s_{ij},\qquad
 \overline A_{i,\mathcal L}=\frac1{|\mathcal L|}\sum_{l\in\mathcal L} A_{il},
                   \qquad J_x=\sum_{j\in\mathcal S}s_{xj}
$$
with $s_{ij}$ exchanging two positions, and similarly $J_y$ when $y$ is cubic. We use the sign in OP (1), including when exchanging auxiliary positions. Explicitly relabeling by $\pi$ from receiver $u$ to $v$ has sign
$$
                   (\operatorname{sgn}\pi)^K(-1)^{e_v-e_u}
$$
for output degrees $e_i$. All packets and other unchanged labels are spectators.

Let $T$ be the reference vector of OP §5.1 after the transfers from the vacant set only. The reference receiver is a binary regular in the two-square test and $y$ in the single-square test. In the first case $T$ is independent of the regular chosen, since $M_0$ is even and (15) gives determinant type on all the regulars after the exterior transfers. In both cases this determinant type includes $\mathcal Q$. Every old square position and every cubic probe position has degree $M_0+1$. This permits the compression estimate of OP §5.2 with $c=1$ on interchanging any such position with a regular or quadratic probe:
$$
                |\langle T,A_{ij}T\rangle|\le \|T\|^2.                \tag{18}
$$

For any active old square $x$ we also have
$$
                     J_x T=(-1)^{K+1}dT .                            \tag{19}
$$
Indeed the regular reference coefficient contains $g_X$. On setting $X=U_i$, with their variations also identified, this jet vanishes identically. Polarizing the resulting zero over the $h+1$ positions gives the sum of the unchanged term and all exchanges $x\leftrightarrow j$ with $j\in\mathcal S_i$, since the $h$ cubic probes are symmetric within their group. Vanishing of these leading jets suffices by the induction. Passing to complementary differentials contributes $(-1)^K$ for each exchange. The exterior transfers commute with them, proving (19) by summation. Each $J_x$ is self-adjoint.

### 9.1. Two squares

In $P_2-P_1$ the coefficients of $stCB^{n-1}$, $s^3tAB^{n-1}$, $s^3B^n$, $s^2tB^n$ are respectively
$$
                              8,\quad 2,\quad 0,\quad -4 .
$$
The second and fourth are per indicated orientation. The first gives $8T$ and the second gives $-2\overline A_{x,\mathcal R}T$, with the same term for $y$, by OP §6. The mixed terms together give $-2U'$ before signs and transfers by §8.3.

Fix a quadratic probe $q'$ and a cubic probe $j$ from group $i$. For $L_X$ of (16) use $q'$ as reference receiver, exchange it with $x$ and donate from $q'$ into $x$. This gives the pattern with old square at $q'$ and old square at $y$. Then exchange $x$ with $j$, giving the substitution of $X$ for the probe at $j$. Including the additional donation, this is $s_{xj}A_{xq'}T$ before signs. For $L_R$ instead exchange $q'$ with $j$ and donate from $q'$ to $j$, giving $A_{jq'}T$. All these changes to a cubic receiver have sign minus, since $K$ is even. Thus after summing the polarized terms and dividing by two the equation is
$$
 \begin{aligned}
 0={}&4T-\sum_{u=x,y}\overline A_{u,\mathcal R}T\\
 &+\frac{h}{(h+1)(h-2)}\sum_{u=x,y}J_u\overline A_{u,\mathcal Q}T
  +\frac{2}{(h+1)(h-2)}
       \sum_{j\in\mathcal S}\overline A_{j,\mathcal Q}T .
 \end{aligned}                                                       \tag{20}
$$

Pair against $T$, moving the $J_u$ to the first factor. By (18)–(19) and $|\mathcal S|=dh$, a nonzero $T$ would imply
$$
                        4\le2+\frac{4dh}{(h+1)(h-2)} .
$$
This is impossible for $h\ge4d+4$. Exterior injectivity from OP §5.1 shows that the underlying old coefficient annihilates $F$.

### 9.2. The single cube

After passage to the one-unit stage, only the two orientations of an unmarked old cube with the other cubic receiving survive in $P_1$. Their common nonzero raw coefficient is $-1$, and exchanging them has positive sign. Let $B_y$ be the exterior vector with an old cube at $y$ and receiver $x$. As in OP §6,
$$
                    (1+s_{xy})E_{xy}B_y=0 .
$$
By (15) it transforms by the determinant character of exponent $M_0$ on $\mathcal R\cup\{x\}$, while $y$ has degree $M_0+2$. Pair against $E_{xy}B_y$. The first term gives at least $2\|B_y\|^2$ by factorial adjunction and the two-position commutator. The second is the quadratic form of $E_{yx}^2s_{xy}$ on $B_y$. By OP §5.2 its compression has every eigenvalue greater than $-2$, since $M_0$ is even and $n+1\ge4$. Hence $B_y=0$ and exterior injectivity again gives vanishing of the old coefficient.

### 9.3. The single square

In $P_*$ the coefficients of $stB^n$, $sCB^{n-1}$, $s^3AB^{n-1}$, $s^2B^n$ are respectively
$$
                               2,\quad 1,\quad 1,\quad -2 .
$$
For $T$ with $y$ receiving, a regular or recovery quadratic position $l$ has $A_{ly}T=T$ by (15). Indeed the pair has degrees $M_0,M_0-1$ and largest part at most $M_0$. Thus the eigenvalue is $(-1)^{M_0-1}=1$. The ordinary occupied terms give $3T+\overline A_{x,\mathcal R}T$ exactly as in OP §7.

The exterior terms again sum to zero by the inverse computation in OP §7. To recall its applicability, a receiver $r'$ in the vacant set gives a common scalar times $A_{yr'}^{-1}T$. The negative planar type on the enlarged set in OP §5.1 is $(M_0,M_0-1)$, with a linear at $y$ and quadratics at the $D=M_0-1$ vacant positions. After the determinant twist the latter positions are symmetric, since $K\equiv M_0\bmod 2$. Their only symmetric component coupling to the linear to give special-linear weight one is the invariant line because $D$ is even. The inverse has trace $4/2-2=0$ on the pair, so its compression to that line is zero by the normalized partial trace. The sum preserves this line, giving the stated vanishing.

The mixed term contributes $-U'$ before signs. First exchange $y$ with the designated recovery quadratic position $q'$ and donate from $y$, which has positive relative sign and gives $A_{q'y}T=T$. For $L_X$ in (17) next exchange $q'$ with $x$, donate from $q'$ and exchange $x$ with the cubic probe $j$. This gives $s_{xj}A_{xq'}T$ with relative sign minus because the last exchange is odd between two cubics and $K$ is odd. For $L_R$ simply exchange $q'$ with $j$ and donate from $q'$, giving $A_{jq'}T$ with positive sign. We obtain
$$
 0=3T+\overline A_{x,\mathcal R}T
      +\frac{h}{h^2-1}J_x\overline A_{x,\mathcal Q}T
      -\frac1{h^2-1}\sum_{j\in\mathcal S}\overline A_{j,\mathcal Q}T .  \tag{21}
$$
Pairing against $T$ and using (18)–(19) would give
$$
                           3\le1+\frac{2dh}{h^2-1}
$$
if $T\ne0$. This too is impossible, and exterior injectivity proves vanishing of the single-square coefficient. All three conclusions are for the indicated principal coefficients together with the separate untouched packet factors.

## 10. Passing from the lifted coefficients to all costs

Assume for the moment that the required principal coefficient for a given list of exponents $c_i$ vanishes on $F$ with sufficiently many passive packets. For $m\ge3$ this follows from (11). The other cases are those just described in §§8–9. Fix an entirely marked component of the clearing nonzero at (4) and use as many separate activated linear labels and balanced groups as required by that calculation. We show how to conclude the induction step. This is the reason that a common scalar with the simple dependence in §6 suffices.

Let $\mathcal T$ be the old list of auxiliary tensor arguments, excluding the passive packets. Reassemble any repeated arguments temporarily. On the dense chart of §6 choose the rational function $M(\mathcal T)$ in (13) by using the recovered $\theta$ in the clean scalar formula and extending the scalar factors rationally, with the specified multihomogeneities. Such a representative also follows by evaluating the exact old coefficient on the clean auxiliary arguments and on active $v_i$ with prescribed $\theta(v_i)=1$, retaining just its value on the auxiliary clean locus. More explicitly, in this evaluation the active tensor $v_i^{c_i}$ is allowed as an exceptional input at each of the $m$ positions. Formula (13) then has no remaining positive cost available on probes. Thus a rational chart section $\theta(v_i)=1$ and the same choice for the activations gives $M$ directly. This shows the claimed nonvanishing and rationality without any extension assumption on the clean locus.

For the square list take $m$ arbitrary generators $u_i$ of $P$ on mutually disjoint fresh supports, and put $u=\prod u_i$. In ordinary polynomial variables, for any fixed line $\theta$ each $u_i$ is in the ideal of the squares $\theta(x)^2$ for positions $x$ in its support. Indeed the quotient by that monomial ideal records exactly the evaluation on $W(\theta)$ after a basis change. The coefficients of the expansion can be taken polynomial in affine coordinates of the line, using a fixed triangular basis change in its chart. Therefore
$$
                u=\sum_{\mathbf x}A_{\mathbf x}(\theta)\,
                                  \prod_{i=1}^m\theta(x_i)^2,          \tag{22}
$$
with one $x_i$ from each support and with ordinary column variables in the multipliers. Substitute the common rational $\theta(\mathcal T)$ and multiply by $M\prod_{j=1}^s\theta(b_j)$ on auxiliary and fresh singleton labels. Clear the finitely many denominators with a common multihomogeneous polynomial on the auxiliary list nonzero on the clean locus.

Replace each term $M\prod\theta(b_j)\prod\theta(x_i)^2$ by the exact principal coefficient, divided by its fixed normalization. After clearing denominators the errors have Taylor order at least $m+1$ on clean old data, as proved in §6. Polarize completely in the auxiliary lists. The terms with an exact principal coefficient are in $I$ after multiplying by the chosen passive packets. In the polarization of products in the repeated list entries this coefficient uses its own subset of distinct auxiliary columns, and the other factors are ordinary multipliers. Ordinary factors in the generator labels can share an active label with the coefficient, as ideal membership allows. The error terms before multiplication by any such ordinary factors polarize into $K_{m+1}$ on degrees through $D_*$. Use (2) at $m+1$ with sufficiently many packets. If a denominator was used for an individual multiplier it can be cleared separately before applying this argument.

The left side is $u f$, where $f$ is a polarized scalar on the fresh labels, nonzero on $Y_*$ for some polarization because its unpolarized value is nonzero on a dense open. All its individual degrees are through the cutoff. This works for every $u$ in a fixed finite generating family with corresponding choices of one common denominator. It also works for all row translates of $u$ since the expansion uses the same finite-dimensional spaces of bounded ordinary polynomials. Simultaneous row invariance of $I$ now supplies all row translates of $f$ for each $u$. Apply §2 to remove $f$ and obtain the generator version of (2) at $m$. For $m=1$ the square case uses the already established intermediate statement where needed to justify the terminal graph.

For the intermediate statement take any bounded polynomial $u$ whose clean evaluations vanish also when one arbitrary position is allowed through $\alpha$ degree two, all others still clean. For any fixed normalized line $\theta$ its monomials in split coordinates must contain either a cube at one position or squares at two different positions. Thus replace (22) by a sum of those two kinds. For the two-square terms, each factor $\theta(\mathcal T)(x)^2$ vanishes on the common clean locus, so their product has Taylor order at least two there even allowing variations of the same pivot tensors. This argument is unaffected by scalar multipliers regular on the chart. The terms with one cube use the single-cube instance of (13) and its errors vanish at the same order. Clearing, polarizing and applying (3) now gives the stated intermediate vanishing. The proof is uniform on every required bounded family of such polynomials.

Starting from (1') these steps descend to $m=1$. If necessary begin with $q\ge3$ by increasing the exponent. The argument of §5.1 at $m=0$ then gives the desired bounded positive-order old annihilator nonzero on $Y_*$.
