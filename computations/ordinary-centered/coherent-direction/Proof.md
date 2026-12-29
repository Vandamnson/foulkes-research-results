# A necessary pure-power direction for adjacent Foulkes failures

Research draft of 29 December 2026, developed with OpenAI Codex. All the mathematical conclusions here depend on earlier research drafts. Independent mathematical review and formal verification are pending.

## 1. The restriction

Suppose there is a sequence of failures of ordinary Foulkes at $b=a+1$, $a\to\infty$. Thus for some $\lambda\vdash ab$ in each case we have
$$
                      [s_\lambda]h_a[h_b]>[s_\lambda]h_b[h_a].
$$
Use the [adjacent transfer setup](../threefold-threshold/Proof.md#1-statement), with complex coefficients. In each case choose a nonzero highest weight vector $F$ of the failing type on $a$ slots of degree $b$, symmetric in the slots and killed by
$$
            M=\operatorname{Av}_{a+1}\prod_{i=1}^a E_{ui},
               \qquad E_{ij}=z_i\cdot\partial_{z_j}.
$$
Here $u$ is a new slot. Such a vector exists by equivariance and the multiplicity inequality.

Fix $r\ge2$. An old bracket $[I]$ with $r$ ordered labels is the determinant differential in the first $a-r$ letters using every slot except $I$, in increasing order and signed by listing $I$ first. Use products acting directly on $F$, without projection. Let $\mathcal D$ consist of products acting nontrivially infinitely often, up to relabeling. Call these products surviving. In the terminology of [omission products](../simultaneous-splitting/Proof.md#6-omission-products), these are precisely the surviving determinant products for a permutation-invariant ideal in rank $r$.

For a product of order $k$ let $d_i$ be the number of occurrences of $i$ in its omitted sets. Let $H_j$ be the sum of the $j$ largest $d_i$, with zeros appended. Write
$$
 H=H_{k-1},\qquad N_i=\#\{v:d_v\ge i\},\qquad S_D=\sum_{i=1}^D N_i .
$$

**Theorem 1.** Suppose $\mathcal D$ has unbounded orders. Put $\gamma=\lim_{k\to\infty}\max_{\mathcal D}H/k$, taking the maximum at each order. Then for every $\eta>0$ and every fixed $D$ there is $\delta'>0$ such that at **every sufficiently large order** there is a surviving product with
$$
               H\ge(\gamma-\eta)k,\qquad N_D\ge\delta'k.
$$
The products can be taken to repeat with a bounded number of shared labels. More precisely, for some integer $q_*\ge1$ and every $D_k\to\infty$, $D_k=o(k)$, one has
$$
        \sup_{H(G_k)/k\to\gamma}\limsup_{k\to\infty}
                     \frac{D_k N_{D_k}(G_k)}k=q_*,
$$
with the supremum over sequences of surviving products of order $k$.

In the [finite quotient formulation](../top-degrees/Proof.md#3-removing-the-directions-that-can-be-shared), a test optimal at parameter one must exist with a nonzero vector $v$ satisfying $v^d\in W_d$ for every $d$. Here $W_d$ is the space of ordinary arguments in degree $d$ for the test. The vector need not be one of the finitely many exceptional center values. The statement requires the direction to be available to arbitrarily many ordinary labels. It gives a condition on a possible failure, leaving the ordinary conjecture open.

### 1.1. Reduction to a bounded number of exceptions

By [the uniform formula](../top-degrees/Proof.md#1-a-uniform-formula), $\max H=\gamma k+O(1)$ with $\gamma=\Gamma(1)$. By [the triple-occurrence theorem](../threefold-threshold/Proof.md#1-statement), $N_3\ge k$ occurs at unbounded orders, so $\gamma\ge3$. Also $0\le H_k-H\le r$ by summing all $rk$ occurrences.

It suffices to disprove the following hypothesis. There exist fixed $0<\eta<1/2$, $D\ge1$ and $C\ge1$ such that all large-order survivors with
$$
                             H\ge(\gamma-\eta)k                          \tag{1}
$$
satisfy $N_D\le C$. Indeed if all optimal tests have $q=\dim\langle v:v^d\in W_d\text{ for all }d\rangle=0$, [the high-degree criterion](../top-degrees/Proof.md#6-when-high-degrees-can-occur-on-many-labels) gives this hypothesis. Once $q_*=\max q$ over optimal tests is positive, the same criterion and its sharp limit give Theorem 1, using $\eta/2$ if necessary to pass from $H_k$ to $H$.

Assume this bounded-exception hypothesis for a contradiction. We use a sequence of optimizations to locate a degree $m$ with many available labels, a much smaller set of labels above it and a reward for increasing a degree-$m$ label. The number of higher labels may still grow. We treat them as separate coefficient arguments, choosing the number available at degree $m$ sufficiently large in terms of those arguments.

## 2. Locating the last abundant degree

Take a rational $\delta$ with $0<\delta<\min(1/4,\eta/(4r))$. For $1\le j\le D$ choose positive rational weights with
$$
                \beta_j>4(D+1)(1+\sum_{i<j}\beta_i).
$$
We impose a finite genericity condition on them below. Use positive integer parameters
$$
                  k\gg K_1\gg K_2\gg\cdots\gg K_D\gg1 ,
$$
meaning that every parameter and every successive ratio tends to infinity on a sequence. We may require each parameter to exceed any fixed function of the next, by choosing them in reverse order. At each stage $j$ form
$$
          P_j=H+\delta S_D+\sum_{i=1}^j\beta_i\ell_i,\qquad
          \ell_i=\min(N_i,K_i).
$$
Maximize over **all** survivors at order $k$, starting afresh at every stage. Because $0\le S_D\le rk$ and the capped terms total $o(k)$, every maximizer satisfies (1) at large orders. Stop at the first $j=m+1$ at which no maximizer attains $\ell_j=K_j$. This occurs by $D$ since $N_D\le C$ on all these maximizers.

**Lemma 2.** We can choose the weights such that every maximizer at the stopping stage satisfies
$$
                N_{m+1}<K_{m+1},\qquad
                \ell_m\ge K_m-O(K_{m+1})\quad(m\ge1).                \tag{2}
$$
The first inequality applies also to $m=0$.

**Proof.** At each stage the feasible tuples
$$
           (k,K_1,\ldots,K_j\,;\ H,S_D,\ell_1,\ldots,\ell_j)
$$
are semilinear by [the profile theorem](../surviving-profiles/Proof.md#1-three-profile-results), using its expression for $H$ in terms of $N_i$ through $i=r$. We include the caps as independent integer parameters before taking minima.

There is a finite list of rational affine functions of the parameters giving among them some optimum for every fixed tuple of parameters and every lexicographic list of linear objectives. The list is independent of the objective coefficients. Indeed in a translated monoid take an optimal representation minimizing the sum of generator multiplicities, then the multiplicities lexicographically. Fix an integral relation for each dependent subcollection of the generator directions in parameter space, and bound all the absolute entries by $L$. The directions with multiplicities exceeding $L$ are independent. Otherwise both signs of a relation preserve the parameters and nonnegativity. One improves an objective or the choice of representation. The remaining multiplicities have only finitely many choices, and the independent ones are then determined by linear equations.

Compare these lists at each pair of successive stages $j-1,j$ with $j\ge2$. Consider the coefficients of the prefix score $P_{j-1}$ at each of the scales $k,K_1,\ldots,K_{j-1}$ for candidates on the two lists. Avoid as weights the finitely many proper affine hyperplanes where a difference of such coefficients vanishes. This is compatible with the strict inequalities on the weights.

When $m\ge1$, compare a $P_m$ optimum maximizing $\ell_m$ in a tie, hence attaining $K_m$, with a $P_{m+1}$ optimum minimizing $\ell_m$ in a tie. Use candidates from the lists. The prefix loss lies between zero and $\beta_{m+1}K_{m+1}$. Thus for large enough orders the prefix coefficients must agree at all earlier scales. Indeed any first difference would dominate all smaller scales along a subsequence with fixed candidates. By genericity the corresponding coefficients of $\ell_m$ agree as well. The difference left is $O(K_{m+1})$. This proves (2). $\square$

Among the maximizers at the stop, maximize
$$
              Q=\sum_{1\le i<m}N_i+2N_m
$$
when $m\ge1$, and use $Q=0$ for $m=0$. Finally minimize $W=\sum_i d_i^2$. Pass to a subsequence with $m$ fixed. By $N_D\le C$, after a further subsequence exactly $p\le C$ degrees diverge and all others are bounded by some fixed $D'\ge D$. Call these $p$ labels centers, referring just to this sequence of products. Then
$$
        (\gamma-\eta)k\le H\le(p+m)k+D'K_{m+1},
                 \qquad p+m\ge3 .                                    \tag{3}
$$
The last inequality uses integrality and $\gamma\ge3$. In particular if $p=0$ then $m\ge3$.

## 3. The output prescription

Let $A$ consist of $k-1$ highest degrees, allowing zeros. For $m\ge1$ there are at least $K_m-O(K_{m+1})$ labels of degree $m$ in $A$ by (2). For $m=0$ there are $k-o(k)$ blanks there. Choose $m$ of the degree-$m$ labels in $A$ as special donors and mark every position of $A$ except these donors and the $p$ centers. At $m=0$ there are no special donors. The number of marks is $k-h$ where
$$
                              h=p+m+1 .
$$
All positions outside $A$ are called exterior. Their degrees are at most $m$.

Use the [output rule](../bounded-pieri/Proof.md#7-three-disjoint-sets). At each old position prescribe output degree $d_i$ plus its mark, and at $u$ prescribe degree $h$. In the enlarged column space $\mathbb Cz\oplus U$, $U=\mathbb C^r$, call the number of $z$ letters the exponent. At the target the exponents are full at $u$, one at marks and zero elsewhere. The desired old coefficient is the chosen surviving product $G$.

Keep $u$, all special donors and **all marked positions above degree $m$** as auxiliary arguments. At these high marks use the prescribed exponent one. The other marks are main arguments with protected degree $m$. Split all remaining unmarked positive degrees, including the centers, into ordinary vectors before identifying occurrences. For $p=0$ put the split exterior degree-$m$ occurrences on a distinguished list $B$, with the other ordinary vectors on a separate list.

A competing pattern has the full exponent at one receiver $w$, exponents zero or one elsewhere, and total exponent $k$. It contributes an old bracket polynomial before the transfer operators. We need only consider old multidegrees attained by survivors, since the polynomial expands in bracket products. The finite exclusions take effect eventually on the original sequence for each fixed order.

At an old receiver let $e=d_w$, let $\epsilon\in\{0,1\}$ be the exponent at $u$ and put $q=h-\epsilon$. In the old product the receiver is removed and $u$ has degree $q\ge m$. Excluding the receiver from the following counts, let

* $x,y,c'$ count new marks on exterior positions, special donors and centers respectively,
* $M_0$ count missed original marks,
* $\mu$ count those misses at degree $m$ and $L$ those below degree $D$.

The receiver $u$ itself has no replacement terms. With that convention the exponent balance and degree changes give
$$
 \begin{aligned}
          M_0 &= x+y+c'+e-q,\\
          \Delta S_D&=L-x-y+\min(q,D)-\min(e,D),\\
          \Delta N_{m+1}&=\mu+\mathbf1_{q\ge m+1}-\mathbf1_{e\ge m+1}.
 \end{aligned}                                                        \tag{4}
$$
At $u$ omit all terms involving $e,q$. Exterior or special donors losing one unit start at degrees at most $m<D$. The centers still exceed $D$ after such a loss.

At $u$ or an old receiver in $A$ we have $\Delta H\ge x$ by testing on $A$ with the old receiver, if any, replaced by $u$. At an exterior receiver we have
$$
                  \Delta H\ge M_0-y-c',\qquad
                  \Delta H\ge e+x-m-1 .                               \tag{5}
$$
For the first inequality use $A$ itself. For the second replace an originally marked position of degree $m$, now of degree at most $m+1$, by $u$ and use (4).

## 4. Exclusions by the scores

Suppose the competing multidegree survives. Initially the capped terms cost at most $o(k)$. By (4) and (5) the term $x$ has net coefficient at least $1-\delta$ in a lower bound for $\Delta P_{m+1}$, so $x=o(k)$. At each $i\le m$ with a new exterior mark on a label of degree $i$, initially $N_i\ge k$ since the label lies outside $A$. That cap stays attained. At any other threshold through $m$ the only potential loss comes from the $y$ special switches at threshold $m$, because $q\ge m$. The final capped count can lose at most one. Thus in fact $x$ is bounded in terms of fixed parameters alone.

A receiving center would force $M_0\to\infty$ and hence $L\to\infty$ since $N_D\le C$. Its gain $\delta L$ in (4) outweighs the bounded possible losses. This excludes the centers as receivers. Now $M_0$ is also bounded in terms of fixed parameters and $D'$.

Every increase in $N_{m+1}$ would earn at least $\beta_{m+1}$, since its cap is unsaturated. All other terms together contribute at least
$$
         (1-\delta)x-(m+1)-\delta(m+D)-m\beta_m ,
$$
omitting the last term at $m=0$. Thus such an increase is impossible by the choice of weights.

We have proved the following restrictions.

1. At $u$ one has $\mu=0$.
2. Every old receiver of degree $e\le m$ requires $p=0$, $\epsilon=1$, $\mu=0$.
3. Every old receiver of degree $e\ge m+1$ is a marked auxiliary. Here $\mu=0$ unless $p=0$ and $\epsilon=1$, in which case $\mu\le1$.

At $u$ with $y=0$, every cap is nondecreasing. Thus $x=L=0$ by (4) and $\Delta H\ge x$. If any center switched, $M_0=c'>0$ boundedly many noncenter degrees at least $D$ would each increase by one. The objectives $P_{m+1}$ and $Q$ tie, and $W$ strictly decreases because each switched center starts at a diverging degree while these noncenter degrees are bounded. Hence this case gives just the target.

At an old receiver with $e\le m$ and $y=0$, we have $p=0$, $q=m$, $M_0=e-m+x$ and $\Delta S_D=L-M_0$. No cap drops. In $A$ we have $M_0\le x$ and $\Delta H\ge x$, forcing $M_0=x=0$ and $e=m$. Outside $A$ we have $\Delta H\ge M_0$, forcing
$$
                              M_0=0,\qquad e+x=m .
$$
In the exterior case at least one of these $m$ positive directions comes from a degree-$m$ exterior position. Otherwise $e<m$ and all $x$ switches occur below degree $m$, so $\Delta N_m=1$ while $\sum_{i=1}^m\Delta N_i=0$. The primary comparison ties and $Q$ increases, an impossibility.

## 5. Realizing the simultaneous coefficients

We use the [fixed-rank coefficient construction](../threefold-threshold/Proof.md#6-simultaneous-coefficients) with several positive derivatives as in [the clipped-profile calculation](../clipped-profiles/Proof.md#52-several-positive-directions). The change here is that the receiver at a high marked position is a coefficient input. This allows simultaneous positive directions and a possible protected miss.

For fixed auxiliary counts and degrees, the coefficient input is
$$
 \left(\operatorname{Sym}^{h}D_1\otimes
       (\operatorname{Sym}^{m}D_1)^{\otimes m}
       \otimes\bigotimes_{i\in A_{\rm high}}\operatorname{Sym}^{d_i+1}D_1\right)
                    \otimes\det_{D_1}^{-h-|A_{\rm high}|},
 \qquad D_1=\mathbb Cz\oplus U ,
$$
where $A_{\rm high}$ is the set of marked positions above $m$. Use the main pairs
$$
  X_d=\operatorname{Sym}^{d+1} D_1\otimes\det_{D_1}^{-1}\otimes\chi,
          \qquad Y_d=z\operatorname{Sym}^{d}U\otimes\det_{D_1}^{-1}\otimes\chi
$$
and ordinary pairs $D_1,U$ with the same sign convention as in the cited construction. Here $\chi$ is the auxiliary sign character there. At the target the auxiliary exponent pattern is $h$ at $u$, zero on the specials and one on every high mark. The prescribed component on the smaller space is $G$ extended to the tensor arguments. On the other required patterns prescribe zero. Include also all zeros obtained by deleting any sublist of derivative directions of total weight zero for scaling $z$. These deletions do not change auxiliary exponents and can never reach the target, since at full $u$ a nontarget has $y>0$.

### 5.1. Local zeros

At a minimum for a closed orbit with the protected list nonzero use the [normal complement and projection formula](../ternary-degree-growth/Proof.md#22-the-choice-of-a-normal-complement). All other common lines are perpendicular to $\mathbb Cz$. Require additionally when $p=0$ that the main forms and ordinary vectors off $B$ jointly span $U$. Then all ordinary positives on $B$ are normal, by [joint spanning](../threefold-threshold/Proof.md#61-normal-directions-and-the-endpoint). Every main miss off degree $m$ can be placed in the normal complement, since multiplication by a linear form on a nonzero protected entry is injective after removing the common factor. This holds also at $m=0,1$. Directions of weight at least two are automatically normal.

The local calculation takes place along the weight-zero normal slice at this minimum. In the normal polynomial, projection onto a common line requires all $h$ letters of $u$ on that line, and requires the indicated exponents there on each auxiliary. Use the following list, retaining all permitted deletions.

1. At $u$ with $y>0$, or an old receiver with $e\le m$ and $y>0$, there is a positive exponent both at $u$ and at some special donor. These exclude every other line and the original line respectively. There is no protected miss. The two positive exponents persist under every positive tangent correction.
2. At a marked high receiver the auxiliary input $z^{e+1}$ cannot provide the required one letter on any other common line and has the wrong exponent on the original line. Positive corrections cannot decrease its exponent. In the one case allowing a protected miss, $p=0$, $\epsilon=1$, $m\ge3$. A single negative correction on this input leaves exponent $e>1$ and the exponent at $u$ still positive. If it acts elsewhere the full receiver is retained. Each possibility still excludes every line.

3. At a low receiver in $A$ with $y=0$ there are no misses or ordinary positives. The sole exponent one at $u$ is mixed. The receiver is an auxiliary or a full main direction of weight $m\ge3$.
4. At a low exterior receiver with $y=0$, $u$ again starts with exponent one and there are $m$ positive ordinary directions, including at least one from $B$. Those on $B$ are already normal. At most $m-1$ positive tangent corrections remain, so the exponent at $u$ stays between one and $m<h$.

Here are details on the simultaneous corrections. Work with equivariant lifts of the normal polynomial to arbitrarily high Taylor order as in [the normal lifting proof](../receiver-jets/Proof.md#4-a-polynomial-on-the-normal-space). Decompose directions into normal and orbit parts at the formal weight-zero base using a spanning minor invertible at the minimum. For a tangent part, infinitesimal equivariance replaces it by applying the Lie map to each other direction or to the coefficient argument, with an overall negative sign. The identity is pointwise in the map, which is held fixed during differentiation.

Resolve the possible protected miss **first**. The tangent map $S:\mathbb Cz\to U$ kills $U$. In case 2 the other list directions consist only of negative main directions and positive ordinary directions, since the full receiver is auxiliary. $S$ kills the former and turns the latter into weight-zero base derivatives with the corresponding pair removed. In the enlarged direction spaces used for induction, it similarly turns any weight-one direction into a base derivative or zero and a higher positive direction into another positive direction or zero. On the input its effect has just been checked in case 2. The remaining normal part of a protected miss can be handled like any normal negative direction of weight minus one.

For the positive corrections allow arbitrary directions of weight one, except for the distinguished $B$ directions in case 4, and allow also normal directions of higher positive weights. Resolving a weight-one tangent uses $T:U\to\mathbb Cz$ killing $z$. It raises input exponents by one in total in any contributing term on the input. On a positive direction it gives zero or a direction of weight at least two. It kills the distinguished pure $z$ directions. On any negative direction it gives a base derivative with this pair removed.

For clarity, the induction is on the number of remaining list directions. The lower operations producing base derivatives are taken with the **whole** allowed weight spaces before decomposition. In particular if a normal part of the protected miss remains after another pair is removed, the lower vanishing is available for arbitrary weight-minus-one argument there, allowing the one protected correction again. For negative directions originally off the protected degree, their full spaces of their original types suffice. Count any enlarged positive directions in case 4 by total weight outside the distinguished directions, so the available number of positive corrections never exceeds $m-1$. The lower spaces and auxiliary exponent conditions are stable under the centralizer of the scaling torus. Vanishing along the fixed normal slice to arbitrary Taylor order consequently gives vanishing along the entire fixed space to arbitrary order by centralizer equivariance, so those base derivatives vanish as well. For an explicit invariant in case 2 let $a_0,b_0$ be the exponents at $u$ and the high receiver, and let $\sigma$ count the remaining possible protected correction. Throughout the induction
$$
           e+1-b_0+\sigma\le1,\qquad a_0\ge e+1-b_0+\sigma .
$$
A negative tangent consumes $\sigma$ and lowers at most one exponent by one. Positive tangents only raise exponents. When $\sigma$ was originally zero the receiver stays full, and otherwise $e\ge4$. Thus $b_0>1$ and either $b_0=e+1$ or $a_0>0$ as needed.

The only case with the distinguished positives has no negatives and hence no such pairs. This proves the local assertions without differentiating a varying decomposition into normal and tangent parts.

### 5.2. Uniformity with an increasing number of auxiliary arguments

Apply the [product-rule module argument](../ternary-bound/Proof.md#33-the-module-action) for each fixed specification. The deletion conditions make the prescribed data supported at the target a submodule with the ordinary scalar action. The filtration by derivative order, localization at the good minima and extraction of powers of the bad ideals therefore apply as in that argument. For fixed rank, main types, auxiliary arguments and derivative bounds this gives finite thresholds for the protected list and the spanning test. Short lists, mixing within each type and multilinearization give the same thresholds with arbitrary list lengths.

The protected count in Section 3 supplies the necessary high degree for the ideal of vanishing of that list. For the additional spanning condition when $p=0$, choose a matching of determinants with disjoint labels avoiding all positions above $m$. At most $D'K_{m+1}$ determinants are excluded and each chosen determinant removes at most $rD'$ candidates, so one can obtain at least $(k-D'K_{m+1})/(rD')$ disjoint determinants. Take a submatching of size $\lfloor K_m/(4r)\rfloor$ and choose $A$ and the specials so every degree-$m$ label there is marked. This is possible by (2) and the freedom at the cutoff. All the remaining inputs on the submatching are main or ordinary off $B$. For each selected determinant the contraction on these inputs with the other indices open vanishes on failure of joint spanning. Disjointness supplies the required powers of this bad-set ideal, as in [the matching construction](../threefold-threshold/Proof.md#62-uniformity-and-spanning).

Here is the precise order of choices. At $n=K_{m+1}$ take a maximum of thresholds over $m<D$, $p\le C$, $D'\le n$ and the finitely many specifications with these bounds. There are fewer than $n$ high auxiliary positions, at most $D$ specials and one $u$. Their degrees are bounded by $n+C+D+1$. The explicit inequalities of Section 4 bound all derivative orders in terms of the fixed parameters and $n$. In particular, after the exterior caps are seen to survive, one can use
$$
 (1-\delta)x\le m+1+\delta(m+D)+m\beta_m+\beta_{m+1}
$$
with the same convention at zero. Then (4) bounds the remaining counts, and a full exterior receiver adds at most $m$ positive directions. Include both the protected and matching thresholds in the maximum. Require $K_m$, or $k$ when $m=0$, to exceed $n^2$ times one plus this maximum, increasing the factor if needed for the fixed rank. These finitely many growth requirements can be imposed before taking the sequence in Section 2. Its subsequential constant $D'$ is eventually below $n$. Thus (2) supplies the required thresholds. In this argument every use of the coefficient construction has a fixed finite coefficient input.

Return to powers and identify the split ordinary letters. A new mark is the sum of its individual contributions on these letters, and a full exterior receiver uses all its occurrences. The simultaneous conditions therefore isolate the target in a single output bracket polynomial.

## 6. The contradiction

Fix one sufficiently large order and one of the resulting products $G$. Put $g=GF$ and $D_0=b-k$. For arbitrarily large indices of the original sequence $g\ne0$ and all the finitely many exclusions apply. At such an index the output rule on $MF=0$ gives
$$
                         \prod_{i\text{ unmarked}}E_{ui}\,g=0
$$
since the target has a common nonzero factor. The degrees on $g$ are $D_0+d_i$. First use the $a-(k-1)=D_0$ exterior donors, each of degree at least $D_0$. Then use the $m$ specials of degree $D_0+m$, followed by the $p$ centers of degrees greater than $D_0+m+p$ by the choice of order. In each step the donor degree exceeds the current receiver degree. Each transfer is therefore injective by the transfer commutator and factorial adjunction, including when one of the groups is empty. This contradicts $g\ne0$ and proves Theorem 1. $\square$

The result does not exclude an optimal test with a nonzero pure-power direction. In particular it does not yet give a bound for the next part of $\lambda$ from the end.
