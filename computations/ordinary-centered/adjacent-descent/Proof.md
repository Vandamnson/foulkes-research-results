# The even adjacent transfer at every fixed distance from the bottom

Research draft of 30 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

## 1. Statement

Work over $\mathbb C$. Let $b=a+1$ be even and put
$$
 E_{ij}=X_i\cdot\partial_{X_j},\qquad
 M_uF=\Big(\prod_{j\ne u}E_{uj}\Big)F_{\widehat u},\qquad
 M=\sum_u M_u,\qquad N=\sum_u\sum_{j\ne u}E_{uj} E_{ju} M_u.
$$
The input is a symmetric polynomial on $a$ vector slots, each of degree $b$, placed at the positions other than $u$. Thus $M,N$ intertwine the letter group in
$$
 \operatorname{Sym}^a(\operatorname{Sym}^b V)
       \longrightarrow\operatorname{Sym}^b(\operatorname{Sym}^a V).
$$
Use the sum convention throughout. The averaged transfer is $M/b$.

**Theorem (proposed).** For each fixed $r\ge1$ there is a constant $B_r\ge22$ such that for $a>r$ and $\lambda\vdash ab$ with
$$
                             \lambda_{a-r}\ge B_r
$$
the kernel of $M$ on the $\lambda$-isotypic component is zero except at
$$
                            (2b,b^{a-2},0).
$$
At this type the kernel is exactly one copy when the type fits in $V$. The pencil $M+\tau N$ is injective throughout this range for every transcendental $\tau$.

One can take $B_1=22$ by the [Capelli argument](../capelli-transfer/Proof.md). Here the constants for higher $r$ are nonexplicit. The theorem includes partitions with up to $r$ missing rows. Pad shorter partitions with zeros. Source types with more than $a$ rows are absent by Pieri.

The [polynomial threshold theorem](../fixed-rank-polynomials/Proof.md), abbreviated RT, already gives the ordinary multiplicity comparison in this range. The additional assertion is a description of a concrete transfer and a single correction for its loss. For gaps at least two see [the two-receiver theorem](../two-color-transfer/Proof.md) and RT. The [odd adjacent argument](../odd-adjacent/Proof.md) treats $\lambda_{a-1}\ge17$ and uses a different equality case. These results leave the unrestricted ordinary conjecture open.

### 1.1. The reduction

Let $F$ be a nonzero highest vector of type $\lambda$ in the kernel of $M$. In rank $j$ an old bracket $[I]$ denotes a determinant of $j$ formal vector columns indexed by an ordered omission list $I$ of size $j$. Its differential is the complementary minor in the first $a-j$ letter coordinates, using the other labels in order, times the sign of listing $I$ first followed by the other labels. Exterior duality gives the bracket relations on the differentials. A product is viable when its differential acts nontrivially on $F$. Its order counts the brackets. We use $\#$ for products on disjoint sets of omitted labels.

We prove the following two claims.

* Unless $\lambda=(b+t,b^{a-2},b-t)$ for $0\le t\le b$, in every fixed rank $1\le j\le r$ and for large $a$ there is a fixed nonzero multihomogeneous bracket polynomial $R_j$ of positive order on a bounded list of old labels such that
$$
                             R_j(\partial)F=0 .                          \tag{1}
$$
* Given (1) in those ranks, the order of every viable product in rank $r$ is bounded in terms of $r$ and the fixed relations.

Here fixed means independent of $a,F$. Nonzero refers to the formal bracket polynomial on $j$-dimensional vector columns. All relabelings of (1) hold by symmetry.

Section 2 proves the first claim by a cubic test and [Corollary 3 of the Capelli argument](../capelli-transfer/Proof.md#4-a-consequence-for-determinant-tests-of-arbitrary-rank). Sections 3–7 prove the second. The first step turns (1) into a way of handling the two final transfers where strictness can fail. For shared omissions two centers give strictness directly. We first bound pairs of stars and then use a cofactor identity to recover a bound for a single star. This uses the algebraic constructions of RT. Its growing-gap estimates, guard in Section 3 and Appendix A are unnecessary here.

By the initial-minor argument of RT there is a viable product of order $\lambda_{a-r}$. Thus the second claim excludes every type outside the displayed family at a sufficiently large threshold. Within the family take $a\ge3$, so $\lambda_{a-1}=b$. The [one-short-row theorem](../even-adjacent/Proof.md) classifies the kernel there and proves the pencil assertion. We can exclude any finite range of $a$ by increasing $B_r$, since $(a-r)\lambda_{a-r}\le ab$. This proves the deduction, including avoidance of the additional small loss at $b=6$.

### 1.2. Coefficient rule and strict transfers

We recall two conventions. A rank-$(r+1)$ output bracket polynomial of order $K$ on $b$ slots is evaluated at a receiver $u$ by putting $z$ there and $v_j+t_jz$ at each old label, with $v_j\in\mathbb C^r$ and $t_j^2=0$. A factor $t_j$ is a mark. At each coefficient apply its old rank-$r$ complementary differential to $F$, then $E_{uj}$ at every unmarked old label $j$. This expansion sums to zero, up to a common nonzero factor for each fixed receiver, by [the complementary rule](../fixed-centers/Proof.md#71-the-coefficient-rule). Put $D=b-K$. If the output degree at $j$ is $e_j$ and the mark is $m_j\in\{0,1\}$, the degree there before transfers is $D+e_j-m_j$ and after transfers it is $D+e_j-1$. Also
$$
 \|E_{ij}G\|^2-\|E_{ji}G\|^2=(\deg_jG-\deg_iG)\|G\|^2                 \tag{2}
$$
for the factorial norm on a fixed multidegree. Each step from a strictly larger degree to a smaller one is injective.

## 2. Equalities, isolation and the initial bracket

### 2.1. Three freely placed private marks

Suppose a test of order $K$ forces a designated cubic receiver $u$ and three private singleton positions, each marked. Here “forces” permits dropping any old coefficient which already annihilates $F$. Let $S_0$ consist of all occupied old positions except the three private positions. All positions in $S_0$ are treated internally. Since there are $K$ marks in total including the three receiver occurrences, the number of unmarked internal donors is
$$
                  h=|S_0|-K+6.
$$
Take all internal transfers first and sum. The result $G_0$ has degree $h$ at $u$ and fixed degrees at every internal position by the preceding convention. The remaining old set $Z$ has $D+5-h$ labels of degree $D$ and swap sign $(-1)^K$, because every old determinant differentiates every position in $Z$ and internal transfers are separate.

Provided the three private labels enter the selected coefficient only via their marks, $G_0$ is independent of their placement in $Z$. In particular for every subset $J\subset Z$ of size $D+2-h$,
$$
                         \Big(\prod_{j\in J} E_{uj}\Big) G_0=0.           \tag{3}
$$
All tests below have bounded orders and labels, so we can assume $D\ge h$ and as many unused positions as required.

We give the equality argument to cover odd $K$ as well. After transfers from any $D+1-h$ positions, the receiver has degree $D+1$ and is killed by every transfer into it from the four remaining labels, by (3). In the group of these five slots only constituents of first part at most $D+1$ occur in this vector. Indeed, in each irreducible the simultaneous kernel at the given receiver degree is stable under the other four slots. A highest vector there is highest for all five with the receiver first. Thus any $E_{xy}^2$ on two of the four remaining labels kills the result, by the degree bound at $x$.

Choose disjoint $i,j,x,y$ in $Z$. Use $D-h$ common donors avoiding them and then either $i$ or $j$. Commute $E_{xy}^2$ back through these transfers. Immediately before the last donation, $u,i,j$ have equal degree $D$. The vector obtained by applying $E_{xy}^2$ and the common donations to $G_0$ is killed by $E_{ui}$ and $E_{uj}$, hence by $E_{iu}$ by (2), and then by $E_{ij}$ by the commutator. Cancel the first $D-h$ strict transfers after commuting $E_{ij}$ back. We get $E_{ij}E_{xy}^2G_0=0$. On the equal-degree pair $x,y$ the middle weight of type $(2D-l,l)$ has swap sign $(-1)^l$ and raising length $D-l$. Here $l\equiv K\equiv D\pmod2$, since $b$ is even and $E_{ij}$ is separate. The length is even. Thus a vanishing square implies a vanishing first transfer, so
$$
                  E_{ij}E_{xy}G_0=0\qquad(i,j,x,y\text{ distinct in }Z).
                                                                         \tag{4}
$$

### 2.2. Isolation

Fix a selected set of $h$ internal donors. For each such $j$ choose an old omitted $r$-set $A_j$ on fresh disjoint labels outside the test. Let $c_j$ be the vector of cofactor differentials of $[A_j]$ at $j$, with entries zero after the first $a-r$ coordinates. Then
$$
       c_j\cdot\partial_j=[A_j],\qquad
       c_j\cdot\partial_l=0\quad(l\in S_0,\ l\ne j)
$$
by repeated columns. Substitute $\sum_j\tau_j c_j$ for $X_u$ and take the coefficient of $\prod_j\tau_j$ in (4). This is substitution by commuting constant-coefficient operators on the coefficients in $X_u$. Off the internal and omitted labels, all the shears in (4) commute with the cofactors because both shear positions occur in each cofactor determinant. Thus, writing $P$ for the selected old coefficient times the $h$ fresh determinants, we get
$$
              E_{ij}E_{xy}P(\partial)F=0
       \qquad(i,j,x,y\text{ distinct outside }\operatorname{supp}P).    \tag{5}
$$
Initially the indices also avoid the internal positions and private labels. Any unused quadruple can be moved there by symmetry, giving (5) as stated. If the selected coefficient is known modulo an old relation, it may be replaced by that representative after the extraction.

### 2.3. An explicit fixed initial test

Write $U=\mathbb C^r$, $E=\mathbb Cz\oplus U$, $\xi(z)=1$ and $\xi|_U=0$. Put
$$
       A=r(r+1)/2,\qquad T=A+r=\dim\operatorname{Sym}^2E-1 .
$$
Take three disjoint lists $v_{\ell,1},\ldots,v_{\ell,T},t_\ell$ outside a common $u$. Use the output
$$
  \prod_{\ell=1}^3\det_{\operatorname{Sym}^2 E}
            (v_{\ell,1}^2,\ldots,v_{\ell,T}^2,u\odot t_\ell).
$$
This is a bracket polynomial of order $K=3(r+2)$, since $\det\operatorname{Sym}^2(g)=\det(g)^{r+2}$ and the invariant theorem applies. At unhit probes the tensors in the first $T$ positions lie in $\operatorname{Sym}^2U+zU$. Each such block therefore gives a scalar times $\xi(u)\xi(t_\ell)$. A wrong receiver spoils at most one block, leaving at least two required marks at the old $u$, impossible. The true receiver forces all three $t_\ell$ marked.

There are $h=3A$ internal donors. Choose the first $A$ probes in each block unmarked and its next $r$ marked. The selected coefficient is nonzero because vector squares span $\operatorname{Sym}^2U$. Up to a nonzero constant, the bracket $P$ of (5) is
$$
 \left(\prod_{\ell=1}^3
       \det_{\operatorname{Sym}^2 U}(v_{\ell,1}^2,\ldots,v_{\ell,A}^2)
       \det_U(v_{\ell,A+1},\ldots,v_{\ell,T})\right)\Delta^{\#3A},       \tag{6}
$$
where $\Delta$ denotes a single rank-$r$ determinant. It has order $3(r+2)+3A$. This step uses no prior relation.

We can now prove the first claim in Section 1.1. In each rank $j$ use (6) with $j$ in place of $r$ and take $R_j=P^{\#5}$. The five copies are possible for large $a$ since (6) is fixed. Their product is nonzero on formal columns by the integral domain property. The determinant test in the Capelli corollary is exactly (5), and gives (1) unless the type is in the stated family. In particular there is no need to assume that the orders or support sizes of the relations are small compared with $r$.

## 3. The effect of a prior relation

Assume (1) at rank $r$, and abbreviate $R=R_r$, $w=\operatorname{ord}R$. For any bracket $P$ satisfying (5) we have
$$
                      (P\Delta^{\#2w})(\partial)F=0                    \tag{7}
$$
on disjoint supports. Here and below we assume sufficiently many unused positions after any of the bounded tests.

To prove this, suppose a vector $T$ has determinant character on a set $V$ of free labels and that a copy of $R$ on $V$ kills $T$. Every bracket of order $w$ supported there then kills $T$. Indeed ordinary brackets of order $w$ on $r$-dimensional columns with labels in $V$ form the irreducible rectangle $(w^r)$ under changes of these labels, by matrix Cauchy. On the signed complementary differentials the action is the same up to the common factor $\det_V^{-w}$. This follows by the exterior pairing of an omitted $r$-set with its complement inside $V$, all outside columns being fixed. The annihilators therefore comprise an invariant subspace containing a nonzero element.

Apply this first to $T=E_{ij}P(\partial)F$ on the free labels outside $i,j$ and the support of $P$. Equation (5) kills every off-diagonal shear there, giving determinant character since the degrees are equal. The copy of $R$ commutes with $E_{ij}$ because each determinant contains both $i,j$ among its differentiated columns. Thus it kills $T$ by (1), and for every product $\Delta^{\#w}$ away from those labels,
$$
                        E_{ij}(P\Delta^{\#w})(\partial)F=0.
$$
For a fixed product this holds on every pair in the new free set. Apply the same determinant-character argument to $(P\Delta^{\#w})(\partial)F$ on that set, using (1) once again. This proves (7).

## 4. A cubic test at every stage

We give the changes to RT in a rank $d\ge1$ of ordinary columns. At first $d=r$. Later $d$ will also mean the residual rank outside a nonempty core. Here the extra dimension is always one.

### 4.1. Algebraic inputs

Use the descending induction of RT Sections 1–2 with old dimension $d$. We recall the needed assertions and notation. A stage consists of a closed set $Y$ of tensor lists stable under common row changes, list substitutions and contractions. Its ideal $P(Y)$ consists of ordinary polynomials vanishing when evaluated as tensors on the corresponding list spans. The induction assertion in a permutation-invariant ordinary ideal $I$ is
$$
                          P(Y)^{\#q}\Delta^{\#q}\subset I.             \tag{8}
$$
Initially the whole list space has zero test ideal. At a stage where every component has deficient degree-one span, (8) gives $\Delta^{\#2q}\in I$. Otherwise a strict decrease with a fixed finite exponent suffices by the chain condition in RT Section 1.

For a full-span component $Y_0$ selected by RT Section 5, write $W_e$ for the old generic tensor spaces with $W_1=U=\mathbb C^d$, $W_0=\mathbb C$. The dual annihilator is a homogeneous ideal $J$. Write $K_m$ for vanishing when fewer than $m$ positions are arbitrary and all other arguments are in the corresponding $W_e$, with $K_0$ unrestricted. The superscript “hi” restricts individual degrees through $D_*+1$, where $D_*\ge3$ is the fixed old cutoff in RT. Costs add on products on disjoint labels. Let $\mathcal V$ be bounded generators of $P(Y_0)$ up to permutations, allowing row translates.

Take $s=q$. Use the completed brackets of RT Section 4 for products $b_0$ of $m\le s$ disjoint generators. They are of one common order $k$, belong to $K_m$, and have $dk$ padded slots. There is a frame factor $\sigma$ such that $b_0\sigma$ is a sum of these brackets times ordinary multipliers. The conversion in RT Section 4 gives a bracket $\rho$ such that
$$
                   p\rho\in(\mathcal V^{\#m})\quad
              (p\in K_m^{\rm hi},\ |\operatorname{supp}p|\le A_*),      \tag{9}
$$
where parentheses indicate ordinary ideal membership. Choose $A_*$ large enough for the principal output below and $s$ generators. Degrees and label counts may depend on all fixed stage data. Neither $\rho$ nor the auxiliary output is part of the count for $A_*$. These inputs of RT are unchanged at gap one.

### 4.2. Lines and transversals

Use $E=\mathbb Cz\oplus U$. In degree $e$ the clean probe space is
$$
                         W_e+zW_{e-1}.
$$
Its dual ideal is generated by $J$ and $\xi^2$, where $\xi$ is the physical covector as in Section 2. Retain the comparisons and spectral recovery of RT Section 5 through the splitting test, and the polynomial frame and denominator conventions of Section 5.2 there. There is one physical splitting line and at most $d$ old ones. Any one selected splitting line can be swapped to the physical line by a common change preserving all the enlarged spaces. The old and physical split factors can be chosen in coordinates leaving the original physical axis fixed. In particular a nonphysical line annihilates $z$.

For a selected covector $\ell$ in a fixed affine chart, determine a primal transversal $h$ at clean data by the splitting criterion of RT Section 5. Its possible values form a translate of the common space $L$ of directions whose differentiation preserves the dual ideal. In split coordinates $\ell$ is a nonzero multiple of $\xi$, and after rescaling $h$ is $z$ plus an element of $L\subset U$. The finite-degree derivative conditions defining $L$ suffice since the ideal generators are within the cutoff. Consequently
$$
                              L W_{e-1}\subset W_e                    \tag{10}
$$
in every degree, by transposing differentiation. In particular powers of elements of $L$ are clean.

Correct the recovered covector by one Newton step, with $d$ generic linear combinations of the equations
$$
                               \partial_\ell^2 Q=0
$$
on quadratic probes $Q$. The Jacobian in the chart coordinates is invertible generically because the clean space contains $zv$ for every $v\in U$ after the swap. The same choice can be made on all the finitely many candidate lines by genericity. At the physical line the corrected line is stationary to first order for any perturbation of probes squarefree in the physical color. Indeed the original line solves these equations on the perturbed data, and the Newton step agrees with that solution through first order by invertibility. We need no stationarity for perturbations by $z^2$.

Use a generic rational solution for $h$ from the splitting criterion at clean data, continued off them on a pivot chart and normalized against the corrected line. This is possible with the same rank choices as in RT Section 5. The argument below only uses its clean value and the fact that projection modulo the varying $h$ can fix the original kernel of $\ell$ pointwise.

### 4.3. The principal coefficients

For a completed bracket $\beta$ of order $k$ and padded degrees $e_j$ use separate $V_j$ of degrees $1+e_j$, a cubic receiver $u$ and **three private singleton labels** $t_1,t_2,t_3$. In place of RT (4) use
$$
       \sum_{\ell}\ell(u)^3 \ell(t_1)\ell(t_2)\ell(t_3)
               \widehat\beta_h\big((\partial_\ell V_j)_j\big),          \tag{11}
$$
where each determinant in $\widehat\beta_h$ prepends $h$. Clear denominators and polarize as in RT Sections 5.2 and 6. There are $dk+6$ covector occurrences and $k$ transversal occurrences independent of the completed bracket, so the clearings and probe components can be taken in common.

The conclusions of RT Section 6 hold. A wrong receiver, or a true receiver with any unmarked $V_j$ or private label, gives an old coefficient in $K_{m+1}^{\rm hi}$. With the three private marks and every $V_j$ marked, the coefficient lies in $K_m^{\rm hi}$ and has form
$$
                    c_\beta\,\beta G_\gamma\pmod {K_{m+1}^{\rm hi}},     \tag{12}
$$
where $\gamma$ records the probe and frame marks. For one common prescription $G=G_\gamma$ is nonzero on the selected generic test, with $c_\beta\ne0$ a normalization scalar.

Here is the cost proof. On a fixed selected line move to split coordinates. Identify the quotient by the varying $h$ with the original old space by a projection fixing that space pointwise. The determinants then reduce to the old ones up to scalar units. An initially clean $V_j$ gives a clean old argument after contraction. Its first-order change under motion of the line is also clean. Indeed a clean tensor is $A+zB$ with $A\in W_{e_j+1}$ and $B\in W_{e_j}$. A first variation of the contraction gives a contraction of $A$, a scalar multiple of $B$ and $z$ times a contraction of $B$. The last term projects to $L W_{e_j-1}$ by the description of $h$, so (10) applies. For $e_j=0$ that term is zero. A transversal variation alone fixes the clean contraction. Also a full hit in $V_j$ gives a clean argument at order zero. On the physical choice the projected contraction of a power of $z$ is a power of a lineality vector up to scalar. On any other choice it is zero.

Give each exceptional old input cost one. A full receiver hit in a polarized probe is one derivative of cost one half. An exceptional probe input contributes one derivative of cost one. The product rule assigns each derivative to a particular occurrence in (11) or the scalar factors. A clean $V_j$ becomes exceptional only at cost at least one by the preceding first-variation calculation. A full hit in $V_j$ cannot occur together with a full probe hit, so changing that argument to an exceptional one likewise requires at least one unit. An arbitrary old input at $V_j$ produces at most one exceptional argument. Thus $\beta$ requires at least $m$ units. At a wrong receiver the cubic needs one further unit, since a clean old cubic is squarefree in the selected line and hence needs at least two moving covector factors, or else the old cubic itself is exceptional. A test with at most $m$ old exceptions has at most $m+1/2$ available. This proves the wrong-receiver assertion, including receivers on or outside all auxiliary labels.

At the true receiver every nonphysical choice costs an extra unit on the cubic. At the physical line every old probe perturbation stays squarefree in the physical color. If $j>0$ exceptional units are spent on probes, stationarity allows at most $m-j+\lfloor j/2\rfloor<m$ exceptional inputs to $\beta$. Thus only clean probes matter, forcing all the stated marks. Polarizing perturbations in separate variables justifies these arguments on individual slots. As in RT Section 6, project the comparison coefficient for a bracket on $dk$ singletons onto that bracket by an invariant functional. This gives the polynomial $G_\gamma$ on the other labels. The physical term is nonzero before polarization on the prescribed clean data, so some common choice of components and marks gives $G\ne0$. Its individual old degrees are at most $D_*$.

### 4.4. The sole auxiliary block

Use $f=\sigma G\rho s_*$ and the block $B$ of RT Section 7, where $s_*$ separates $Y_0$ from the other components. The construction employs all recovered lines, each alone in the product of RT (6), and needs no correction step. To fix the variable convention in RT (6), take one tensor $X_j$ of degree $1+e_j$ for **each position** $j$ of degree $e_j$ in $f$. Different positions of equal degree still get separate tensors. Reuse the same tuple across the factors indexed by the recovered lines, then polarize the repeated tensors on new labels. We recall the properties of a coefficient of $B$ when its labels contain no actual receiver.

* It is an old bracket of positive order and vanishes on all components other than $Y_0$.
* It is a sum of copies of $f$ times polynomials on separate positions and of terms containing an element of $P(Y_0)$ on separate probe positions.
* Some such coefficient is nonzero on the generic test of $Y_0$. Indeed for each selected line one can swap the split factors and multiply the desired old inputs by the selected split variable. All the factors are therefore nonzero on the same enlarged input spaces, and so is their product before polarization.

The construction works with one physical line because the comparisons in RT Section 5 preceding its correction and the projection argument of RT Section 7 apply to a single selected split factor. We do not need a second auxiliary block with forced marks. Instead all occupied nonprivate labels may be included among the internal transfers. This will increase the successive finite counts but the number of induction levels is fixed.

## 5. Disjoint omissions

Let $I$ be generated on ordinary $r$-dimensional vector columns by the multihomogeneous bracket polynomials annihilating $F$. Multipliers may overlap the generators. A multihomogeneous bracket polynomial in $I$ itself annihilates $F$ by averaging the separate multipliers over $\mathrm{SU}_r$ and using the invariant theorem as in RT. This ideal is invariant under all label permutations.

One can make the first strict decrease of RT directly with (1). Choose one nonzero evaluation of $R$ on the unrestricted lists, which exists by polarization. Use its substitutions in the short-list argument of RT Section 9. We give the details of the transition below, which work also after this first step. Alternatively the following argument applies even to the initial unrestricted stage.

At a full-span stage with (8), use Section 4 with $d=r$. Let $n_0,n_B$ bound the numbers of occupied labels in the principal and auxiliary blocks. Write $\mathcal B$ for the family of all untouched coefficients of $B$. For $m=s,s-1,\ldots,0$ prove
$$
                      \mathcal V^{\#m}\mathcal B^{\# L_m}\subset I.    \tag{13}
$$
Take $s=q$, $L_s=2q$. For each smaller $m$ use the recursion
$$
       l=L_{m+1}+q+1,\qquad h_{\max}=n_0+l n_B,\qquad
       L_m=l+q+h_{\max}+2w .                                            \tag{14}
$$
Only finiteness matters here.

At $m=s$ multiply each generator by a separate $\mathcal B$ coefficient to put the product in $P(Y)$ by Section 4.4. Each of the other $q$ coefficients, when expanded into bracket monomials, supplies one determinant, so (8) applies. We will repeatedly expand a separate group of $q$ coefficients using Section 4.4. Every term either supplies $f$ or contains $q$ separate factors from $P(Y_0)$. The latter terms vanish in the presence of $2q$ other intact coefficients, by generator expansion and the base case of (13).

For $m<s$ use the principal output (11) and $l$ separate copies of $B$. At most one copy is hit by the receiver. At a wrong receiver the principal coefficient belongs to $K_{m+1}^{\rm hi}$. Use $q$ untouched copies to kill the term or to supply $\rho$. In the latter case (9) supplies $m+1$ generators, and $L_{m+1}$ untouched copies remain, so (13) at $m+1$ kills the term. The same argument applies to wrong mandatory marks and to the remainder of (12). Here one first establishes ordinary ideal membership of the entire old bracket, then applies the differential and any transfers. The coefficients of hit auxiliary blocks are immaterial multipliers.

We are left with the designated receiver and the three private marks. Include every other occupied label in $S_0$ of Section 2. In particular $h\le h_{\max}$. Use (5) on the prescribed coefficient with $\gamma$ giving $G$ and with arbitrary untouched auxiliary coefficients, followed by (7). Thus
$$
             \beta G\ \mathcal B^{\#l}\Delta^{\#(h+2w)}
                            \ \subset I .                              \tag{15}
$$
Here and below a displayed product with families denotes every assignment on disjoint labels. The determinants in (15) use fresh labels. The individual test and bounded additional supports can always be embedded into the available slots when $a$ is large.

To conclude (13) for any product $b_0$ of $m$ generators, keep $l$ copies intact, expand $q$ by Section 4.4, and expand the last $h_{\max}+2w$ copies in ordinary bracket monomials. The all-error alternatives vanish as already proved. Otherwise we have $\sigma G$ from $f$ and the necessary separate determinants. Expand $b_0\sigma$ by the completion formula and apply (15). This proves (13).

For clarity, the passage to a strict smaller stage uses only one nonzero product from (13) at $m=0$. Choose each copy to be generically nonzero on $Y_0$ as in Section 4.4. Because its order is positive and $L_0>0$, the product $R'$ is a nonzero test there and lies in $I$. Identify its tensor arguments by independent linear combinations into the lists of their degrees to obtain a polynomial $v$ nonzero on $Y_0$. Use the strictly smaller stable closed set
$$
         Y'=\{y\in Y:\ v(\gamma y)=0\text{ for every allowed
                                substitution }\gamma\}.
$$
For the first step one may use $R$ itself as $R'$. All choices can be made independently of $a,F$.

Here is the short-list justification, as in RT Section 9. Take a finite list cutoff covering $v$ and bounded ordinary generators of $P(Y),P(Y')$. In the ring of those lists take the ideal of evaluations of $R'$ and of the generator products in (8), allowing independent substitutions and contractions, as well as simultaneous row changes. Multihomogeneous elements polarize into $I$ for boundedly many tensor positions. On a vector power a contraction is just multiplication of the corresponding lower power by an ordinary form on that same column. The other multipliers can be polarized on fresh columns. At a common zero with spanning degree-one list, (8) forces the zero-padded lists into $Y$ by RT Section 1, using all substitutions and repeating each generator $q$ times. The first family then forces $Y'$. Therefore for each identification $p$ of a generator of $P(Y')$ the product $p\Delta_1$, with $\Delta_1$ the determinant of the vector list, vanishes on the whole zero set. By the Nullstellensatz a power of each lies in the ideal. A finite basis of their span, followed by pigeonholing products, gives one finite $q'$ for which every product of $q'$ such elements lies in the ideal.

Polarization gives membership in $I$ of all symmetrizations of the desired disjoint product in classes of at most $\dim\operatorname{Sym}^e U$ per degree $e$. Its component perpendicular to $I$ in a permutation-invariant norm has every such symmetrization zero. Evaluations on basis tensors are unchanged by the symmetrization in classes of identical basis entries. Hence the perpendicular component vanishes. This gives (8) at $Y'$, as required.

The descending chain condition in RT Section 1 now gives a constant $M_0$ bounding every viable product of pairwise disjoint omitted $r$-sets. The recursions (14) can be large, but every stage and every number of bounded supports used in a stage is fixed. The argument has so far used just (1) in rank $r$.

## 6. Shared labels, including two simultaneous stars

A sunflower with core $C$ is a list of edges $C\cup L_i$ with the petals $L_i$ pairwise disjoint outside $C$. Empty petals allow repeated copies of a fixed edge. We treat two settings simultaneously.

**Ordinary setting.** Fix $2\le c=|C|\le r$. Suppose all viable sunflowers with smaller core sizes $j<c$ have length at most $M_j$. A spectator list $S$ consists of edges $A\cup L$ with $A\subsetneq C$, $L$ outside $C$, with these outside sets pairwise disjoint. Define
$$
           p=\sum_{A\cup L\in S}(c-|A|),\qquad
           P=\sum_{j<c}\binom cj(c-j)M_j .
$$
Grouping the spectators by their actual $A$ shows that $p>P$ gives a zero product, even in the presence of other factors. There are at most $p$ spectators. Our aim is a bound on viable sunflower length with this $C$.

**Two-star setting.** Put $C=\{x\}$, and choose another center $y\ne x$. No bound for single-center sunflowers is assumed. Use $P=M_0$ from Section 5. The spectator list $S$ consists of $p\le P$ disjoint edges outside $x,y$. Alongside it require
$$
                            t_p=2P+2-p
$$
edges with center $y$ and pairwise disjoint petals, disjoint from $S$ and from $x$. Write $S^+$ for $S$ times this second star. In the ordinary setting take $t_p=0$, $S^+=S$. Our aim in the two-star setting is a bound on the length of a viable star centered at $x$ with petals avoiding $y$ and disjoint from all the second-star petals. The second star will have $t_0$ petals at weight zero. A longer second star can be truncated. These definitions apply also to $r=1$.

Let $C_{\rm all}=C$ in the ordinary setting and $C_{\rm all}=\{x,y\}$ in the two-star setting. Put $d=r-|C|$. Ordinary rank-$d$ determinants are lifted by prepending $C$ to each, always in one fixed order. Write $\beta^C$ for the lift. This is well defined by evaluation on the quotient by the span of the core on its independent locus, followed by polynomial continuation and exterior duality. The second center $y$ is never prepended.

### 6.1. Positive residual rank

Let $d\ge1$. For each permitted $S^+$ use the ordinary ideal $I_{S^+}$ generated on the unused labels by all multihomogeneous brackets $\beta$ satisfying
$$
                         (S^+\beta^C)(\partial)F=0 .
$$
The available labels are outside $C_{\rm all}$ and the supports of $S^+$. This ideal is permutation invariant on them. The averaging argument of Section 5 shows that any multihomogeneous bracket in the ideal satisfies this same differential identity.

Repeat Sections 4–5 in rank $d$ simultaneously in every $I_{S^+}$, starting at the unrestricted list space. Here we do not need (1) in residual rank $d$ and we do not use (7). Two centers will make the final transfer steps strict. Require (8) in all the ideals at once with common choices of $Y,q$. In each stage prove
$$
               \mathcal V^{\#m}\mathcal B^{\#L_{p,m}}
                         \subset I_{S^+}                               \tag{16}
$$
first in decreasing $p=P,\ldots,0$, and for each $p$ in decreasing $m=s,\ldots,0$. Start with $L_{P+1,0}=0$ and take
$$
\begin{aligned}
   L_{p,s}&=L_{p+1,0}+2q+P+3,\\
   l&=L_{p,m+1}+q+c+1,\\
   h_{\max}&=n_0+l n_B+(P+t_p)(r+1),\\
   L_{p,m}&=l+q+h_{\max} .
\end{aligned}                                                          \tag{17}
$$
The last three lines apply when $m<s$. At $m=s$ the base case of (13) applies. Increasing any required count is allowed by ordinary multiplication.

For $m<s$, use the principal output and $l$ copies of $B$, all lifted by prepending $C$. Add these separate rows with fresh lists disjoint from the active labels and from one another.

* Each spectator $A\cup L$ gets a row consisting of $A$ and $r+1-|A|$ fresh labels.
* In the two-star setting each second-star edge gets a row consisting of $y$ and $r$ fresh labels. The label $y$ occurs nowhere else.

All the fixed labels of the spectator and second-star petals may be identified with the desired positions in these fresh lists.

### 6.2. Removing center hits and marks

Expand each old coefficient by distributing the possible center marks among blocks. When a block has neither a center mark nor a receiver, its coefficient is the lifted ordinary coefficient times a common sign $(-1)^c$ per determinant, since the chosen color column moves past the $c$ prepended columns. Keep such blocks intact. In affected factors one can expand into determinant monomials. Each output row deletes one marked position (including a full receiver if present), leaving an old edge.

If a member of $C$ is the receiver, one old edge from each of the $l$ auxiliary copies lacks that center. Their outside petals are disjoint. In the ordinary setting their weight exceeds $P$ by (17). In the two-star setting they are a matching longer than $P$. The argument remains valid when the actual receiver is absent from the old label set, since all actual intersections are proper subsets of $C$. If $y$ is the receiver, its $t_p>P$ rows give an old matching, again impossible.

All centers are now old. Any mark on a center gives a forbidden term as follows.

* A mark on a core member in a spectator strictly increases its missing-core weight. A mark in the principal or an auxiliary copy gives a further old edge missing that core member, so append this edge to the spectators. Use just one such extra edge when necessary. All its positions outside $C$ are disjoint from the previous spectator and second-star lists.
* A mark at $y$ makes one second-star row into a disjoint spectator. The remaining $t_p-1$ rows are still second-star edges.

Each resulting list has weight $p'>p$. In the two-star setting, even if both centers are marked, at least $t_{p'}$ second-star edges remain as soon as $p'\le P$, since $t_{p'}\le t_p-1$. Any excess rows can be treated as extra multipliers. If $p'>P$ the old product already vanishes. Otherwise at most $c+1$ auxiliary copies have been affected by a core mark or by the receiver. At least $L_{p+1,0}\ge L_{p',0}$ intact copies remain by (17), on labels disjoint outside the core from the new list. Equation (16) at $(p',0)$ kills the term. This proves the exclusion of all center marks.

### 6.3. Recovering the required product

With unmarked old centers, each special row has one marked fresh label and leaves exactly the prescribed center subset. Its surviving outside labels may be relabeled freely. For each such choice use (16) at $(p,m+1)$ and the argument of Section 5 on wrong receivers, wrong mandatory marks and the remainder of (12). This is valid even with a receiver in one of the special rows, because the new old spectator and second-star lists have the same form and at least $L_{p,m+1}+q$ intact auxiliary copies are available. We obtain the designated receiver and all private marks.

Take as internal positions all occupied old labels except the private three and $C_{\rm all}$. Each spectator row adds $r-|A|$ unmarked internal donors. Each second-star row adds $r-1$. Thus the total number $h$ of internal donors is independent of all remaining mark choices and at most $h_{\max}$. Sum after these transfers. The internal degrees are fixed, including degree $D$ at every fresh label of a special row, whether marked or not. All remaining donors are common. Their total number is $D+2-h$, since the receiver has output degree three.

Reserve two distinct centers, taking $x,y$ in the two-star setting. Each reserved center has degree at least $D+2$. Indeed each member of $C$ occurs throughout the lifted auxiliary copies, and $y$ occurs in its $t_p\ge2$ rows. The other common donations start at degrees at least $D$ and take the receiver to degree $D$. The reserved steps then take it to $D+1,D+2$. All steps are strict by (2), so the sum after internal transfers is zero.

Select the desired internal pattern by the cofactor substitution in Section 2.2 with omitted sets $C\cup L_j$ for fresh pairwise disjoint $d$-petals. Centers are outside the internal positions, so the repeated-column test still separates all donors, including every special row. In a special row use the last fresh label as the mark to leave precisely its chosen edge, up to the fixed sign $(-1)^r$ for this ordering. Thus
$$
                    \beta G\ \mathcal B^{\#l}\Delta^{\#h}
                                   \subset I_{S^+}.                     \tag{18}
$$
Here $\Delta$ is in rank $d$ and only the petals of the cofactor omissions are new. Expand the extra $q$ and $h_{\max}$ coefficients of (17) as in the passage from (15) to (13). This proves (16).

At weight zero and cost zero the bound on the number of copies is largest. Increase the counts in every ideal to this common bound, and apply the short-list argument of Section 5 simultaneously to all ideals. The test $R'$ is an ordinary polynomial independent of the chosen spectator list and of the embedding of its labels, and the right side of (8) has the same exponent throughout. Every step therefore uses one common finite next exponent. At the terminal stage we obtain a disjoint product of rank-$d$ determinants in every $I_{S^+}$. At $p=0$ its lift is exactly a forbidden sunflower in the ordinary setting, and a forbidden simultaneous pair of stars in the two-star setting.

### 6.4. Empty petals

For $d=0$ the same two settings apply, with $C$ itself a full edge. This includes the two-star setting at $r=1$. For every allowed list at weight $p$ prove
$$
                         (S^+[C]^{N_p})(\partial)F=0.
$$
Take $N_{P+1}=0$. In decreasing order of $p$ put
$$
    u_p=N_{p+1}+P+r+3,\qquad
    N_p=3+u_p+(P+t_p)r .
$$
Use
$$
                          [C,u]^3\prod_{\nu=1}^{u_p}[C,v_\nu]
$$
with fresh $v_\nu$ and the same special rows as in Section 6.1. If a center is full, the same matching or weight argument as in Section 6.2 applies, using the $u_p$ separate rows or the $t_p$ second-star rows. Any center mark increases the spectator weight as there. There remain at least $u_p-(r+1)$ untouched rows supplying $[C]$ and hence enough for every higher weight. This excludes all center marks. In particular the receiver must be $u$, since the cubic would otherwise demand three marks on one old label. All $v_\nu$ are marked.

The special rows have
$$
                      h=\sum_{A\cup L\in S}(r-|A|)+t_p(r-1)
$$
internal donors. Reserve the same two centers for the end. The number of remaining common donors is again $D+2-h$ including these centers, so every step cancels by the same strict argument. For each selected internal donor use the cofactor omitting $C$ itself. The same omission may be repeated since every internal position lies outside $C$. We recover $(S^+[C]^{3+u_p+h})(\partial)F=0$, proving the assertion by multiplication. At $p=0$ this gives the repetition bound in the ordinary setting, or the two-star bound in rank one.

## 7. One center and the conclusion

Proceed by induction on the original omission rank $r$. At rank zero use [the two-full-column result](../four-slot-transfer/Four.md#1-statements), which gives $\lambda_a\le1$ for a nonzero kernel highest vector. At rank $r$ assume $\lambda_{a-r+1}$ bounded by the previous result. Thus for $n=a-r$ the total degree in the letter coordinates beyond row $n$ is bounded by a constant $L$. Each old slot has degree at least $b-L$ in the first $n$ rows on every monomial.

We have the matching bound $P=M_0$ in the current rank by Section 5. Let $T$ be large enough that no viable pair of stars as in Section 6 can have at least $T$ petals **each**, taking $T$ at least the forbidden first-star length obtained there and at least $t_0$. Suppose $P\ge1$, since otherwise even a single edge is impossible. Choose an integer
$$
                               q>(r+1)PT .
$$
Suppose a viable star with center $x$ has at least $q+T+1$ edges $D_i=[x,B_i]$, with its petals $B_i$ pairwise disjoint. We assume $b-L\ge q$, excluding only finitely many $a$.

Write $\deg_x^{(n)}$ for the Euler operator on the first $n$ coordinates at $x$. No star edge differentiates at $x$, so the product stays nonzero after applying the falling factorial of that operator of length $q$. For the first $q$ edges use the adjugate identity
$$
       \partial_{\alpha x}D_i
          =-\sum_{j\notin\{x\}\cup B_i}
                    \partial_{\alpha j}[j,B_i],\qquad 1\le\alpha\le n .
$$
This is the expansion of the column at $x$ in the $n$ columns used by $D_i$, with denominators cleared. Equivalently the signed cofactors $[j,B_i]$ on all columns outside $B_i$ give one dependence, with a common orientation for each fixed ordered $B_i$. Multiply the $q$ identities and contract the free indices against $q$ copies of $X_x$ in the first $n$ coordinates, keeping those multipliers to the left of every differential. The left side, with the remaining star edges and $F$, is precisely the nonzero falling factorial just described. Therefore some choice $j_i$ on the right makes the product
$$
                       \prod_{i\le q}[j_i,B_i]\prod_{i>q}[x,B_i]        \tag{19}
$$
viable. The extra individual partial derivatives cannot make a zero differential result nonzero.

If more than $(r+1)P$ distinct $j_i$ occur, keep one changed edge per value. Each vertex belongs to at most two retained changed edges, once as a chosen label and once within the original disjoint petals. Hence each edge meets at most $r$ others. Greedy selection gives more than $P$ disjoint viable edges, impossible. Otherwise one value $y\ne x$ occurs at least $T$ times. Those changed edges form a star at $y$ with petals avoiding both centers. From the unchanged star at $x$ discard the at most one petal containing $y$. We have at least $T$ petals at each center, disjoint outside the two centers, contrary to Section 6. This proves the bound $M_1$ and includes the case of empty original petals at $r=1$.

For $2\le c\le r$ now invoke the ordinary setting of Section 6 successively. This bounds viable sunflower lengths $M_c$ for all cores, with $M_r$ bounding the repetitions of any edge. As in RT Section 11 the number of distinct edges of a viable product is at most
$$
                       r!\prod_{j<r}\max(1,M_j).
$$
Indeed at a fixed $j$-subset choose a maximal family of edges containing it with disjoint remaining petals. Their union outside the subset has at most $(r-j)M_j$ vertices and meets every remaining petal. Extend the subset by one such vertex and recurse. Multiplication by $M_r$ now bounds the total viable order.

All requirements on $a$ concern finitely many fixed label counts and orders. On excluded small ranges $k(a-r)\le ab$ bounds the order $k$ of any viable product. Finally a highest vector has some viable product of order $\lambda_{a-r}$ by the initial-minor argument of RT. This completes the induction and proves the second claim of Section 1.1. $\square$
