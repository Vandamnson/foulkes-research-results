# A quarter of a second row at both parities

Research draft of 26 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ for ordinary characteristic-zero multiplicities. The argument and its project inputs await independent mathematical review and formal verification.

## 1. The bounds

For $1\le a<b$ and $\lambda\vdash ab$ write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 q=b-a,\quad d=q+1 .
$$
We can take length at most $a$ by Pieri. Pad by zeros and put
$$
 e=\lambda_a,\qquad g=\sum_{i<a}(b-\lambda_i)_+,\qquad
 M=\sum_i(\lambda_i-b)_+=b-e+g .
$$

**Theorem 1.** At odd $b$ the following suffices at every gap, without a further cutoff.
$$
                 \boxed{\quad b\ge4g+9\sqrt{dg}+20d+1
                              \quad\Longrightarrow\quad S\le T .\quad}            \tag{1}
$$
**Corollary 2.** Uniformly in $a\le b$, for each fixed $\epsilon>0$ and all sufficiently large $b$ of either parity,
$$
                 \boxed{\quad M\le(5/4-\epsilon)b
                             \quad\Longrightarrow\quad S\le T .\quad}             \tag{2}
$$
The number $M$ counts the boxes moved from $(b^a)$. Thus one can move an entire row and almost a quarter of another. The unrestricted conjecture remains open in this work.

At even $b$ use the [even-width comparison](../even-quarter/Proof.md). At odd $b$ we may suppose $e<13q$ by [disjoint transfer](../disjoint-transfer/Surplus.md). For $q<b^{1/8}$ we have $g\le(1/4-\epsilon)b+13q$, so (1) holds eventually. At larger gaps the [same interpolation and stabilization argument](../even-quarter/Proof.md#passage-to-all-gaps) applies without any parity restriction. Equality covers $a=b$. This deduces (2) from (1).

**Idea.** The [earlier odd-width lift](../staged-lift/Proof.md) costs up to $5g$ sites plus a term linear in $d$. The lists that cost the most contain many factors of degrees $(2,1)$ in two sets of letters. In the present construction each large symmetric group of their second positive letters is treated as one extra core letter. A polynomial on a [pencil of two forms](Pencil.md) gives a harmonic lift on essentially two sites per such factor, including its raising equations. The remaining positions of the positive diagram require fewer determinant powers to enforce raising. The savings have to cover both the number of sites and the required character on the core, which are different after extracting the groups.

## 2. The spaces and the counts

Suppose $b$ is odd, $c=b+1$. Use [the mixed model and the one-letter bound](../staged-lift/Proof.md#2-spaces-and-sizes). Let $\sigma,\theta$ be the strictly positive deficits and excesses, respectively, from $c$ among the first $a-1$ parts, in decreasing order. Put
$$
  \ell=\ell(\sigma),\qquad h=|\sigma|=g+\ell,\qquad
  v=|\theta|=h+d-e .
$$
Use positive letters $Z$ of dimension $\ell$, negative letters $X$ of dimension $\ell(\theta)$. Take the polynomial algebra on generators $Y_{\eta,\nu}$ transforming as $z^\eta\xi^\nu$ of bidegrees
$$
        (s,t)=(2,1)\qquad\text{or}\qquad  t\ge2,\quad 0\le s\le t+1 .           \tag{3}
$$
A list is a multiset of these degrees with totals $h,v$. Let $A$ be the sum of the joint highest multiplicities of $\sigma,\theta$ over all lists. The cited source calculation gives $S\le A$, with equality if $a\ge v+\sigma_1$. An absent part is zero.

At the target use a core $H$ of dimension $d$, and brackets
$$
                 [f z^\eta\xi^\nu],\qquad
                  f\in\operatorname{Sym}^{d+t-s}H
$$
for arbitrary $s,t\ge0$ with $d+t-s\ge0$. A bracket is linear in its argument. Brackets of monomials freely generate a polynomial algebra. Add an external $\operatorname{Sym}^e H$ and require combined core character $\det^c$ and highest labels $\sigma,\theta$. Also require the joint kernel of the derivations acting inside brackets by
$$
        A_{ij}=u_i\partial_{z_j},\qquad
        B_{il}=\partial_{u_i}\partial_{\xi_l},\qquad
        C_{jl}=\partial_{z_j}\partial_{\xi_l}.                                  \tag{4}
$$
They ignore the external factor. At site degree $b$ this gives $T$. The combined character selects the label $(c^{d-1},c-e)$ on the bracket core by duality. The letter counts fit by the padding of $\lambda$ to $b$ rows.

Call a site mixed if $s>0$ and pure otherwise. A ground site has $s=t=0$. Write $k$ for list length, $k_m$ for the mixed count, $v_m,v_p$ for the two negative degrees, and put
$$
 n=\#\{i:t_i=1\},\quad x=k-\ell,\quad x_m=k_m-\ell,\quad y=g-n,
 \quad R=\sum_i(t_i-2)_+,\quad D=2x+y+R,\quad L=\sum_i\min(s_i,t_i).
$$
Here $k_m\ge\ell$ by Pieri and $n\le h-k_m\le g$ by (3), so all these numbers are nonnegative on contributing lists. From $v=2k-n+R$ we obtain
$$
        \ell=2g+d-e-D,\quad k=2g+d-e-x-y-R,\quad
        v=3g+2d-2e-D .                                                          \tag{5}
$$
Also
$$
                  k_m+v_p\le v,\qquad k_m+v_p+L\le v+g .                        \tag{6}
$$
Indeed $v_m\ge2k_m-n$, $L\le h-n$, and $h-k_m\le g$.

## 3. Choosing groups before adjoining pure sites

Fix the mixed list. We do the following entirely on its positive highest space of type $\sigma$, retaining every negative letter as a variable. This is a $GL(X)$ module. The choices made here are independent of the pure list.

Represent the positive highest space by products of alternating columns of lengths $\sigma'_j$ on labelled positive positions, projected to the symmetric powers at the sites. This spans by the tensor construction of Schur modules. A nonzero product puts the $\ell$ positions of the first column in distinct mixed sites. Let $N$ count the sites of type $(2,1)$ meeting this column. Then $N\ge n-x_m$. Mark their $N$ other positive positions. Outside the first column and these marked positions there are at most
$$
                           g-N\le y+x_m
$$
positive positions.

Set
$$
                         U=4d+\lceil\sqrt{dg}\rceil .
$$
For the marked positions use the following tensor decomposition. A tensor in $Z^{\otimes N}$ is spanned by tensors symmetric along disjoint rows of lengths $\tau_1,\ldots,\tau_j>U$ and alternating in each of at most $U$ further columns on the remaining positions, allowing all permutations of the positions and all partitions $\tau$ of $N$. Indeed in each Schur module take its rows longer than $U$ from the top and leave the tail. The module occurs in the product of the symmetric powers of those rows and the Schur module of the tail, by successive horizontal Pieri additions from the tail upwards. The tail itself is spanned by images of products of its alternating columns. More precisely it embeds into that column tensor product by the highest alternating vector, then into the labelled tensor power. Place permutations of an embedded copy span its full isotypic part by Schur–Weyl duality.

In each such row of length $t$ select $4d\lfloor t/(4d)\rfloor$ positions as a group. Let $m$ be the total selected count. There are $j\le g/U$ groups. Each consists of one marked position from each of its selected sites of type $(2,1)$. The corresponding first-column positions are alternating within the group. Outside the groups, the remaining positive tensor is alternating in at most
$$
                       W=1+y+x_m+U+4dj                                         \tag{7}
$$
columns, counting single positions as columns. Indeed one can keep the remaining first-column alternation, use the tail columns, and pay separately for unmarked positions and the fewer than $4d$ leftovers per long row. These statements concern a span. One can expand the original alternations across different sets of positions, retaining alternation within each set. This permits the marked decomposition without changing the alternating first column. It also permits factoring the selected groups from one another.

### Direct summands for recovery

For precision, take each pattern of these labelled positions separately. Start with the indicated tensor symmetries on $Z$, arbitrary negative tensors, and project to the formal mixed products in (3), including the site symmetries. Finally project on the $Z$ highest space of type $\sigma$ by the factorial metric, equivalently applying a highest-weight matrix unit on the letter representation. The resulting maps are $GL(X)$ equivariant, and their images span that mixed highest space by the preceding paragraphs. Choose a direct sum decomposition into $GL(X)$ submodules, each contained in one such image, by adding complements to the intersections with the preceding sum. Choose an equivariant linear section into its pattern space for each submodule. Both choices are possible by semisimplicity. Thus within each submodule the pattern is fixed, including $m,j,W$. No independence of the images of arbitrary different patterns is assumed.

Tensor these summands with the pure lists of negative degree $v_p$, then take joint negative highest vectors of type $\theta$. This recovers exactly the space counted by $A$ as the mixed list varies. We will lift each summand using its section, with the positive highest projection at the end. All letter substitutions in the lifting construction are functorial in the smaller positive and negative positions. In particular the specialization used for recovery intertwines this final highest projection.

## 4. The character in the remaining slots

The selected groups use [Lemma 1 of the pencil construction](Pencil.md). Put $r=2\lceil(d+1)/2\rceil$. Multiplying their outputs costs $2m+2rj$ sites and gives $H$ character $\det^{2m-m/d+2rj}$. All their equations are imposed. The other sites will need an extra $m/d$ in the character besides the original excess of one.

The remaining list has $k'=k-m$ slots and their core degrees $p_i=d+t_i-s_i\ge d-1$ satisfy
$$
                         \sum_i p_i+e=d(k'+1)+m .
$$
Let $w$ count the remaining slots with $s_i=t_i+1$, so $w\le g-m$. We need a nonzero coefficient tensor in
$$
     \operatorname{Sym}^{N_0}(\operatorname{Sym}^d H)
            \otimes \bigotimes_i\operatorname{Sym}^{p_i}H
            \otimes\operatorname{Sym}^e H                                      \tag{8}
$$
symmetric in identical bidegrees and of even character exponent $k'+N_0+1+m/d$. We show we may take
$$
             N_0\le
             \begin{cases}
                4d+2w+m & d\text{ even},\\
                7d+2g-k & d\text{ odd}.
             \end{cases}                                                       \tag{9}
$$

Here we give the adjustments to the [two core constructions](../staged-lift/Proof.md#3-assembling-the-core). In each case use ordinary covectors for the slots, an auxiliary covector for the degree $e$, and a ground functional $G$ on $\operatorname{Sym}^d H$. Temporary slots of degree $d$ called tags will be paired with $G$. A determinant square uses two positions in each of $d$ distinct slots. For a ground invariant of degree $l$ and character $\det^l$, its differential $\Psi(G)$ is a degree $d$ symmetric tensor. Polarizing $\Psi^{R_0}$ over $dR_0$ positions costs $(l-1)R_0$ ground sites and adds character $\det^{lR_0}$, by differentiation of the character identity.

**Even dimension.** Give ordinary slots even counts $d$, except count $d-2$ where $p_i=d-1$. Reduce the total in steps of two by its residue $\Delta$ modulo $2d$. The sum is $Q=dk'-2w-\Delta$. Add $d$ tags of count $d$. Use $(Q+d^2)/(2d)$ determinant squares. Enter each slot consecutively half its count times into the cyclic list of determinants. There are exactly $d$ entries per determinant and no repetition in any one. The remaining positions, including the auxiliary ones, number $dR_0$ where
$$
                      dR_0=d+m+2w+\Delta .
$$
Use the derivative at $l=d$ from the $d$th power of a determinant, and pair the tags. This costs $N_0=d+(d-1)R_0\le4d+m+2w$. Its character exponent is even since $d$ is even and the other factors are squares. For nonvanishing the derivative at the sum of basis evaluations is a positive multiple of $\sum_i u_i^d$. Evaluate on strictly positive generic real ordinary and auxiliary covectors, and perturb the ground by a small positive multiple of evaluations at $d$ further generic real covectors. Assigning the tags those distinct covectors makes every determinant nonzero. All other tag choices contribute nonnegatively, since no unused tag positions enter the polarization, which stays positive. This works under every permutation of equal types.

**Odd dimension.** Let $u$ count the remaining slots with $t_i>s_i$. Give these count $d+1$ and all others count $d-1$. The latter slots satisfy $s_i\ge2$ by (3), hence $k'-u\le g-m$. Reduce again by the residue $\Delta$ modulo $2d$, giving $Q=(d-1)k'+2u-\Delta$. Add $2d$ tags with count $d-1$ each. Use
$$
                      J=Q/(2d)+d-1
$$
determinant squares and the same cyclic assignment. This fits the ordinary slots because $(d+1)/2\le d-1$ for $d\ge3$. Arrange the tags in consecutive pairs. Each pair occupies $d-1\le J$ consecutive entries, so no determinant uses two tags of a pair. The remaining positions have number $dR_0$ with
$$
               dR_0=3d+m+k'-2u+\Delta\le5d+2g-k .
$$
Use the derivative at $l=d+1$ from the product of maximal minors on $d+1$ slots. At the sum of basis evaluations it is a positive multiple of $u_1\cdots u_d$, up to choice of sign, by [the derivative calculation](../staged-lift/Proof.md#odd-core-dimension). Use this ground and positive generic real covectors for the ordinary and auxiliary slots. Assign the two tags in pair $i$ the same basis covector $u_i^*$. Every determinant is nonzero. Each tag has one position left, so the polarization is positive because $R_0\ge2$ and exactly two positions of each color are prescribed. All other assignments have nonnegative values. The symmetric average is nonzero. Now $N_0=2d+dR_0\le7d+2g-k$, and the exponent is even since $d+1$ is even.

This proves (9). In both constructions the character exponent follows also from total degree. An even increment of at least $d$ to $N_0$ is available by multiplying by a [ground invariant](../unequal-rows/Ground.md). Products of nonzero coefficient tensors remain nonzero here since equal-type symmetry identifies them with polynomials on independent functionals for the types, ground and auxiliary.

## 5. Site counts

In addition to the groups reserve $r$ sites for the $B$ equations and $n_A=2\lceil\max(d,W)/2\rceil$ for the $A$ equations of the remaining list. Put
$$
                   n_*=b-2m-2rj-r-n_A .
$$
It is odd and independent of the pure list within a fixed mixed pattern. It suffices to check the two inequalities below.
$$
 \begin{aligned}
               n_*&\ge k'+N_0+d,\\
               n_*&\ge k_m-m+v_p+\max(2d-1,L-m).
 \end{aligned}                                                                  \tag{10}
$$
The first allows filling to $n_*$ sites in (8), since $n_*+1+m/d$ is even. The second permits the use of the existing ground sites for the remaining $C$ equations.

To verify them, put $F=x_m+y$. From (5) and (9) at even $d$,
$$
         2m+k'+N_0+d\le k+2g+5d\le4g+6d-F .
$$
At odd $d$ the left side is at most $2g+m+8d\le4g+8d-F$, since $m+F=m+x_m+g-n\le2g$ by $m\le n$ and $x_m\le g$. For the other line of (10), after adding $2m$ the term using $L-m$ is at most $v+g\le4g+2d-F$ by (5) and (6). The term using $2d-1$ is at most $m+v+2d-1\le4g+4d-F$.

Thus we need only $b\ge4g+8d-F+2rj+r+n_A$. Here $W\ge d$, $n_A\le W+1$, $r\le d+2$, so the right side is at most
$$
             4g+9d+4+U+(6d+4)j
             \le 4g+13d+5+9\sqrt{dg} .
$$
Indeed $U\le4d+1+\sqrt{dg}$, $j\le g/U$, and $6d+4\le8d$. This proves (10) under (1), including $g=0$.

## 6. Completing the lift

The remaining list, on the sites counted by $n_*$, has mixed count $k_m-m$, negative degree $v-m$, and contraction bound $L-m$. Insert the coefficient (8) padded as above into its brackets, keeping the external factor. For the mixed sites the symmetries in (8) are stronger than necessary since we retain labelled positions. Use the [pure projection and three corrections](../staged-lift/Proof.md#4-using-the-existing-ground-factors). We spell out the properties used.

* For a fixed mixed monomial project the pure sites orthogonally onto the $B$ kernel there. The pure inputs have no negative degree-one site and $n_*-(k_m-m)\ge v_p+2d-1$. The [restriction lemma](../simultaneous-sites/Restriction.md) gives injectivity on their whole span. Indeed vanishing of the projection implies vanishing where the core array times the transpose of the negative array is zero, by adjointness. The lemma applies at a general core array. The projection can create pure singletons, which we keep.
* At least $L-m$ ground sites remain in each monomial after this projection by (10). Polarization in the ground sites with insertions $[f z_j\xi_l]$ paired with powers of $-C_{jl}$ and reciprocal multi-index factorials imposes $C$. It costs no further sites. The dual basis on $r$ separate sites then imposes $B$. Its zeroth term multiplies by a nonzero ground polynomial. Higher terms differentiate in the old sites and add only pure brackets.
* Apply the dummy-column shear for $A$ on $n_A$ sites. The pole bound there uses only alternation in $W$ columns, which suffices by (7). The preceding operations intertwine the smaller letter groups. Thus the positive types still have first part at most $W$, by vertical Pieri or the alternating tensor description. This argument is applied to the remaining positive positions before projecting to the final label.

Multiply by the already harmonic, raised group outputs, and project to the requested positive highest space of type $\sigma$. All equations (4) hold because they are derivations and their common kernel respects the separate letter groups. The negative highest projection is preserved by equivariance. The combined core exponent is
$$
             (n_*+1+m/d)+r+n_A+2m-m/d+2rj=b+1 .
$$
The site count is $b$.

### Why the groups do not lose dimensions

Set to zero all brackets with $s>0,t=0$ or $(s,t)=(1,1)$. By [Lemma 1](Pencil.md), each selected group now has precisely its original mixed bidegrees, along with ground sites. In the remaining part the dummy corrections disappear. So do positive-order $C$ corrections, because their inserted brackets either still have bidegree $(1,1)$ or were differentiated by $B$ to $(1,0)$. On the zeroth $C$ term the $B$ derivatives act only on mixed sites by the pure projection. Thus each surviving higher $B$ term strictly reduces total mixed negative degree. This statistic includes the selected groups, which contribute $m$.

In a putative relation take the greatest original $v_m$ with nonzero coefficients and retain that degree after the specialization. The original mixed lists are now separate by bidegrees. For all mixed brackets of type $(s,t)$ substitute
$$
                  [f z^\eta\xi^\nu]\ \longmapsto\
                         F_{s,t}(f)Y_{\eta,\nu}
$$
with arbitrary independent functionals on the respective core powers. Leave pure brackets unchanged, including the ground variables $G$. All these operations commute with the final positive highest projection. By Lemma 1 each selected group yields its original formal factors times a nonzero common polynomial in $G,F_{2,1}$. On the remaining mixed sites the coefficient substitution commutes with the pure projection, which acts on the pure bracket algebra alone. Consequently the output in this degree belongs to the chosen mixed direct summand of Section 3 tensored with the pure polynomial space and coefficient variables. Indeed the formal mixed factors and the highest projection implement exactly the pattern map whose section was chosen there. The scalar and the pure transformation do not depend on the vector in that summand.

Different summands are therefore separate even when the patterns and the sites reserved for them differ. For a fixed summand cancel the group polynomials and the fixed ground multipliers from the $A,B$ steps in the polynomial domain. This cancellation comes **before** using injectivity of pure projection, so there is no assumption that multiplication by ground polynomials commutes with it. The pure projection is common to all pure lists here by the fixed count $n_*-(k_m-m)$. Its injectivity recovers the inputs to that projection. The original pure lists now separate by degrees. Specializing each occupied pure type by another arbitrary core functional times its formal variable recovers the pure factors times the coefficient of (8), padded to the required degree. That coefficient is nonzero by polarization within equal types, also when several mixed slots have the same type. It has separate variables from the formal factors. This proves injectivity on every summand and rules out the proposed relation. Thus $T\ge A\ge S$, proving (1). $\square$

## 7. Finite conditions on the moved mass

Here are two numerical versions of Corollary 2 at $q>0$. At either parity each of the following is sufficient on its own.
$$
             4(M-b)+11400q^2 b^{2/3}\le b .                                    \tag{11}
$$
$$
             M\le \tfrac54 b-\exp(570)b^{2/3}(\log b)^2 .                       \tag{12}
$$
The second bound has an extremely large onset. It avoids an unspecified asymptotic cutoff.

First assume (11) and $e<13q$ by disjoint transfer. We have $M\le5b/4$, $g\le M-b+13q$, $d\le2q$, $\lceil8M^{2/3}\rceil\le11 b^{2/3}$. Thus
$$
       4g+256d^2\lceil8M^{2/3}\rceil+13q
                 \le4(M-b)+65q+11264 q^2 b^{2/3}\le b.
$$
This gives the even case. Also $g\le b$ by these inequalities, so $4g+9\sqrt{dg}+20d+1\le4(M-b)+11400 q^2 b^{2/3}$ and (1) applies at odd width.

Now take (12), $y=\log b$. We have $b\ge2$ and $\exp(y/3)\ge(4/5)\exp(570)y^2$, so $y>800$. If $q<2\exp(280)y$, (11) follows since $11400<\exp(10)$. Otherwise use the [order bounds](../orbit-orders/Orders.md#1-two-bounds). For clarity we include the reduction. Take $a>\sqrt b$ by equality at $a=1$ and [quadratic stabilization](../rectangle-window/Comparison.md#1-how-far-the-boxes-move). At $q\ge b/4$,
$$
          q(ab-M)\ge b^2(\sqrt b-2)/4\ge\exp(280)b^2y^2 .
$$
The last inequality holds at $y=800$ and the exponential divided by $y^2$ is increasing beyond it. Otherwise $a>3b/4$. At least $b/4$ rows have length at most $\lambda_{\lfloor b/2\rfloor+1}$. Their deficits sum to at most $M\le2b$, whence
$$
          q\min(b,\lambda_{\lfloor b/2\rfloor+1})\ge q(b-8)\ge\exp(280)b y .
$$
Either order bound gives the comparison.

## 8. A family using the pencil

For integers $d\ge2$ and $g>0$ divisible by $4d$ with $g>4d+\lceil\sqrt{dg}\rceil$, let $b$ be the least odd integer satisfying (1), $a=b+1-d$, $e=0$. Use
$$
            \sigma=(g+1,1^{2g+d-1}),\qquad
            \theta=(g+d+1,1^{2g+d-1}) .
$$
Use the excesses and reversed deficits from $c=b+1$ at the top and bottom of the first $a-1$ rows, filling the other rows there with $c$. Append a final zero. There is room since $4g+2d\le a-1$. The size follows from $v-h=d$.

Here $a\ge v+\sigma_1$, so the source equals the limiting count. The [hook computation](../polarized-ground/Proof.md#6-a-family-with-both-the-gap-and-the-height-variable) gives $S=1$. Indeed (5) forces all $2g+d$ sites to meet the first positive column, with $g$ of type $(2,1)$ and $g+d$ of type $(1,2)$. The extra $g$ positive positions all use the first letter, so one pencil group suffices. The negative type occurs once in $\bigwedge^g X\otimes\bigwedge^{g+d}(\operatorname{Sym}^2 X)$ by the cited vertical Pieri calculation. At $d=o(g)$ this family has $M/b\to5/4$ from below. For even widths see [two other families](../even-quarter/Proof.md#6-two-families-at-the-limiting-ratio).
