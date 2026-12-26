# A linear bound for odd widths at every gap

Research draft of 26 December 2026, developed with OpenAI Codex. We work over $\mathbb C$ for ordinary characteristic-zero multiplicities. Independent review and formal verification of the argument and its project inputs are pending.

## 1. Statement

Let $1\le a<b$, $b$ odd, and $\lambda\vdash ab$. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
By Pieri we may assume $\ell(\lambda)\le a$. Pad by zeros and put
$$
 q=b-a,\qquad d=q+1,\qquad c=b+1,\qquad e=\lambda_a,\qquad
 g=\sum_{i<a}(b-\lambda_i)_+ .
$$
In particular the last row can disappear without increasing $g$.

**Theorem 1.** At every gap,
$$
              \boxed{\qquad b\ge 5g+8d+1
                              \quad\Longrightarrow\quad S\le T .\qquad}             \tag{1}
$$
If $d\ge3$ and $r$ is a nonnegative integer then
$$
                 b\ge 5g+8d+1+4dr
                              \quad\Longrightarrow\quad T\ge(r+1)S .              \tag{2}
$$
There is no further lower cutoff. For $d=2$ see also the [sharper adjacent estimate](../shared-quadratics/Proof.md).

**Corollary 2.** Let $M=\sum_i(\lambda_i-b)_+=b-e+g$ be the number of boxes moved from $(b^a)$. For odd $b$, $K\ge0$, the following suffices for the comparison.
$$
                      M\le b+K,\qquad b\ge5K+73q+9.                            \tag{3}
$$
For every $\epsilon>0$, uniformly in $a$, for all sufficiently large odd $b$,
$$
                       M\le(6/5-\epsilon)b\quad\Longrightarrow\quad S\le T .    \tag{4}
$$
Only (4) uses a large-parameter estimate. The unrestricted conjecture remains open in this work.

The starting point is the [one-letter limit and polarized construction](../polarized-ground/Proof.md). We change how the core is filled and how the equations are imposed. Products of even powers of determinants supply most of each core degree. A differential supplies the remaining degrees. We then impose the contractions separately. One of the two steps reuses the ground factors already in the polynomial, including those introduced to obtain several independent copies.

## 2. Spaces and sizes

List the strictly positive deficits and excesses from $c$ among the first $a-1$ parts as $\sigma,\theta$ respectively, in decreasing order. Set
$$
 h=|\sigma|,\qquad v=|\theta|,\qquad \ell=\ell(\sigma),\qquad
 h=g+\ell,\qquad v-h+e=d .
$$
An absent first part is zero. Use spaces $Z,X$ of dimensions $\ell,\ell(\theta)$ and bases $z_j,\xi_l$. Consider the polynomial algebra with generators $Y_{\eta,\nu}$ transforming as the monomials $z^\eta\xi^\nu$ of the following bidegrees.
$$
        (s,t)=(|\eta|,|\nu|),\qquad
        (s,t)=(2,1)\quad\text{or}\quad t\ge2,\quad 0\le s\le t+1 .              \tag{5}
$$
For a multiset $\mathcal L$ of $k$ such pairs, take the joint highest space of types $\sigma,\theta$ in the span of products with exactly this list. Let its dimension be $A_{\mathcal L}$ and put $A=\sum_{\mathcal L} A_{\mathcal L}$. Include the empty product. We use the [source calculation](../polarized-ground/Proof.md#2-a-lower-bound-by-rectangular-multiplicities)
$$
                   S\le A,\qquad S=A\ \text{if}\ a\ge v+\sigma_1 .             \tag{6}
$$
In brief, in the one-letter model put the core bracket $[u]=1$ and $[z_j]=[u^2\xi_l]=[u z_j\xi_l]=0$. Raising and contraction translate to this slice on $[u]\ne0$, so homogeneous highest vectors are determined there. The remaining brackets have core power $1+t-s$, giving (5). For equality use [the lift on at most $v+\sigma_1$ sites](../binary-brackets/Proof.md#4-the-source-and-its-limit), with core weight $a+v-h=c-e$.

We recall the [target model](../rectangle-window/Comparison.md#2-matrix-and-polynomial-models). Let $H$ have basis $u_1,\ldots,u_d$. A bracket is linear in a polynomial of one site and the brackets of monomials freely generate a polynomial ring. Allowed monomials are
$$
                   [f z^\eta \xi^\nu],\qquad f\in\operatorname{Sym}^{d+t-s}H ,
$$
with any $s,t\ge0$ for which $d+t-s\ge0$. Site degree counts brackets. Site symmetry follows from $c$ even. Put $G(f)=[f]$ for a ground bracket with $s=t=0$. Include a separate auxiliary factor $\operatorname{Sym}^e H$. To obtain the space of dimension $T$ use $b$ sites, highest types $\sigma,\theta$ and the combined core character $\det^c$, imposing the derivations given inside brackets by
$$
          A_{ij}=u_i\partial_{z_j},\qquad
          B_{il}=\partial_{u_i}\partial_{\xi_l},\qquad
          C_{jl}=\partial_{z_j}\partial_{\xi_l}.                               \tag{7}
$$
The derivations ignore the auxiliary factor. Indeed the imposed core type on the brackets is $\det^c\otimes(\operatorname{Sym}^e H)^*$ of label $(c^{d-1},c-e)$. Together with $\sigma$ this gives the deficits of $\lambda$ padded to $b$ rows. The other label is $\theta$. Their lengths fit in $b$ sites, and the joint kernel is stable under the separate letter groups.

For each contributing list call a factor mixed if $s_i>0$ and pure otherwise. Write $k_m$ for the number of mixed factors, $v_m$ for their total negative degree, $v_p=v-v_m$, and
$$
                   L=\sum_i\min(s_i,t_i),\qquad n=\#\{i:t_i=1\}.
$$
By Pieri $k_m\ge\ell$, hence $n\le\sum_i(s_i-1)_+=h-k_m\le g$. Using $2k-n\le v$ gives
$$
        \ell\le k\le (v+g)/2\le 2g+d-e,\qquad
        v\le3g+2d-2e,\qquad \sigma_1\le g+1 .                                   \tag{8}
$$
Indeed $2\ell\le v+g=2g+\ell+d-e$. Two further estimates will permit reuse of sites.
$$
       k_m+v_p\le v,\qquad
       k_m+v_p+L\le v+h-k_m\le v+g .                                           \tag{9}
$$
For the second, $v_m\ge2k_m-n$ and $L\le h-n$ because $t_i=1$ forces $s_i=2$.

Write $\mathcal I_N=(\operatorname{Sym}^N(\operatorname{Sym}^d H))^{SL(H)}$ and $I_N=\dim\mathcal I_N$, taking $I_0=1$, $I_N=0$ for $N<0$. These are ground polynomials of character $\det^N$. For $m=2\lceil d/2\rceil$ we use
$$
 \begin{aligned}
 I_N&\ge 1 &&(N\ge m,\ N\ \text{even}),\\
 I_N&\ge r+1 &&(d\ge3,\ N\ge m+4dr,\ N\ \text{even}).
 \end{aligned}                                                                 \tag{10}
$$
See the [ground lemma](../unequal-rows/Ground.md) and [the two independent products](../polarized-ground/Proof.md#5-completing-the-estimate). The latter uses $r+1$ monomials of degree $r$ in two nonproportional invariants of degree $4d$, times a common nonzero invariant.

## 3. Assembling the core

Fix a list with $A_{\mathcal L}>0$. Use one argument per factor, of core degree $p_i=d+t_i-s_i\ge d-1$, and an auxiliary argument of degree $e$. We have
$$
                  \sum_i p_i+e=d(k+1).
$$
We construct a nonzero tensor of character $\det^{c_0}$ in
$$
  \operatorname{Sym}^{n_g}(\operatorname{Sym}^d H)
           \otimes\bigotimes_{i=1}^k\operatorname{Sym}^{p_i}H
           \otimes\operatorname{Sym}^e H,\qquad
             c_0=k+1+n_g\le4g+5d-1,                                             \tag{11}
$$
with $c_0$ even, symmetric under permutations of arguments of equal bidegree. Here and below $c_0$ may depend on the list.

Regard a tensor as a polynomial on a ground functional $G\in(\operatorname{Sym}^d H)^*$ and on covectors $w_i,w_0\in H^*$ for the factors and auxiliary argument. An extra argument called a tag has degree $d$ and is subsequently evaluated by $G$, that is, its degree-$d$ polynomial on $H^*$ is paired with $G$. This adds one ground factor.

For $D\in\mathcal I_m$ write $\Psi(G)=dD_G\in\operatorname{Sym}^d H$ for its differential. In particular
$$
             \Psi(G\cdot U)=\det(U)^m U^{-1}\Psi(G),\qquad
             (G\cdot U)(f)=G(Uf)
$$
for $U\in GL(H)$. Thus filling $dR$ remaining positions by the full polarization of $\Psi(G)^R$ contributes character $\det^{mR}$ and $(m-1)R$ ground factors. Polarization into given degrees sends a pure power $u^{dR}$ to the tensor of the corresponding powers of $u$. For the tests of nonvanishing put $G_0(f)=\sum_{j=1}^d f(u_j^*)$ with the dual basis.

### Odd core dimension

Take $D$ from the product of the $d+1$ maximal minors on $d+1$ covectors, with the surviving columns in their original order. Each column has degree $d$. An adjacent interchange gives sign $(-1)^{d-1}=1$ since the two minors omitting one of the interchanged columns simply exchange. Evaluate the symmetric tensor on $d+1$ copies of $G$. Then $D(G_0)=0$, but up to choosing the overall sign
$$
                         \Psi(G_0)=(d+1)!\,u_1\cdots u_d .                       \tag{12}
$$
Indeed the $d$ fixed columns in the derivative must be a permutation basis, and each choice gives the same product of the coordinates of the free column.

Add $B_0$ tags where $0\le B_0<d$ and $k+B_0=dj$ for an integer $j$. Group the $k+B_0$ arguments into sets of $d$ and take the determinant on each set to power $d-1$. There is one remaining position per tag and $p_i-d+1$ per ordinary factor. Include all $e$ auxiliary positions. These total $dR$ with $R=j+1$. Use $\Psi(G)^R$ as above, then evaluate the tags by $G$ and average over equal bidegrees. The counts are
$$
          n_g=B_0+dR=k+d+2B_0,\qquad
          c_0=(d-1)j+(d+1)R=k+1+n_g .
$$
Use $G_0$ and generic real covectors of strictly positive coordinates for the ordinary factors and auxiliary argument. All contributions are nonnegative by (12) and the even exponents on the determinants. Assign distinct basis covectors to the tags. All required determinants are nonzero for generic choices, and the polarization is strictly positive since the forced basis coordinates use at most one of the $R$ copies of each letter. The surviving positions can be assigned the remaining letters in any order. This proves nonvanishing after averaging. By (8), $c_0\le2k+3d-1\le4g+5d-1$.

### Even core dimension

Use the $d$th power of the determinant on $d$ covectors for $D$. Here $\Psi(G_0)=d!\sum_i u_i^d$, by fixing $d-1$ distinct basis covectors and leaving one column free.

Start with the even counts $q_i=\min(d,2\lfloor p_i/2\rfloor)$. Thus $q_i=d$ except for the $w$ indices with $p_i=d-1$, which receive $d-2$. Each of these has $s_i=t_i+1\ge2$, so $w\le g$. Reduce the counts by a total $\Delta$, the residue of their sum modulo $2d$, in steps of two without making any count negative. Use any fixed order before symmetrizing. The reduced sum is
$$
                         Q=dk-2w-\Delta,\qquad 0\le\Delta\le2d-2 .
$$
Add $d$ tags, each with count $d$. All counts can be realized by a product of $J/2$ determinant squares with $J=d+Q/d$ even. In fact enter each argument half its count times consecutively in a cyclic list of $J/2$ determinants. None repeats in a determinant since every count is at most $d\le J$. There are exactly $d$ arguments per determinant.

Fill the remaining positions including the auxiliary argument by $\Psi(G)^R$, where
$$
             R=k+1-Q/d=1+(2w+\Delta)/d .
$$
The tags have no remaining positions. Evaluate them by $G$ and symmetrize as before. Here
$$
              n_g=d+(d-1)R\le4d+2g-4,\qquad
              c_0=J+dR=k+1+n_g\le4g+5d-3 .
$$
The first inequality follows by inserting $w\le g$ and $\Delta\le2d-2$.

For nonvanishing choose generic strictly positive real covectors for the factors and auxiliary argument. At $G_0$ the leftover polarization is strictly positive. Perturb $G_0$ by a small positive multiple of a sum of evaluations on $d$ further generic real covectors. The polarization stays positive for all the finitely many permutations. All tag evaluations of the squared determinants contribute nonnegatively, and assigning the $d$ new covectors bijectively to the tags gives a strictly positive term. This completes (11), also for $k=0$.

### Independence after multiplication

For a product in (5), insert the $i$th ordinary tensor component $f_i$ in $[f_i z^{\eta_i}\xi^{\nu_i}]$, multiply the brackets, and keep the auxiliary component. Symmetry in equal bidegrees makes the map well-defined. It intertwines the smaller groups. At any fixed even $c_*$ multiply this tensor by a basis of $\mathcal I_{c_*-c_0}$, omitting the list if the space is zero. This gives $c_*-1$ sites and combined character $\det^{c_*}$.

The resulting vectors for all lists, all chosen highest basis elements and all ground multipliers are independent. First, lists are separate by the multiset of non-ground bidegrees. Within a list specialize
$$
                  [f z^\eta\xi^\nu]\longmapsto F_{s,t}(f)Y_{\eta,\nu}
$$
with an independent arbitrary linear functional $F_{s,t}$ on each $\operatorname{Sym}^{d+t-s}H$. Keep $G$ and the auxiliary argument as variables. Each source polynomial reappears multiplied by the same nonzero polynomial from (11) and by the chosen ground multiplier. The common polynomial is nonzero by polarization in each group of symmetric arguments. It is important here that $F_{s,t}$ may be any functional on the indicated symmetric power. Cancellation in the polynomial domain and independence in the $Y$ variables prove the assertion.

## 4. Using the existing ground factors

Set $n_*=c_*-1$. Suppose for every list retained in Section 3 that
$$
                  n_*\ \ge\ k_m+v_p+\max(2d-1,L).                              \tag{13}
$$
We make two changes without increasing the number of sites.

**Projection on the pure factors.** Keep the mixed brackets as coefficients. On the $n_p=n_*-k_m$ pure factors project orthogonally to the joint kernel of $B$ on those factors alone. Use the ordered-site realization by symmetrization, with monomials orthogonal of norm squared the product of exponent factorials. The projection preserves symmetry and the degree difference at each site by torus equivariance. It respects the core and negative letter groups by unitary equivariance and complexification.

This is injective on the entire input span. Indeed fix any mixed monomial and auxiliary coefficient. The pure polynomial in ordered columns has total negative degree $v_p$, with each column of negative degree zero or at least two by (5). If the projection vanishes, the polynomial belongs to the sum of the images of the adjoints of the contractions. Thus it vanishes where $U\Xi^{\mathsf T}=0$, with $U,\Xi$ the $d$-row core array and the negative array. For general fixed $U$, every $d$ of its columns are independent. The [restriction lemma](../simultaneous-sites/Restriction.md) applies since $n_p\ge v_p+2d-1$. It forces the polynomial to vanish identically in $\Xi$ and then in both arrays. Degree zero is immediate. This argument permits linear combinations of all the pure lists with the same mixed monomial.

Call the resulting vector $P$. Its mixed bidegrees are unchanged. Its pure polynomial may now have singletons, but each monomial still has at least
$$
                              n_p-v_p\ge L                                      \tag{14}
$$
ground factors. The mixed bidegree multiset and $v_m$ still separate direct summands.

**The $C$ equations.** In each monomial temporarily separate all its ground factors as a product $D$ of degree $N\ge L$ in $G$. Write the other factors as $F$, including any coefficient. Extend this splitting linearly. For $i=(j,l)$ put $W_i(f)=[f z_j\xi_l]$ for $f\in\operatorname{Sym}^d H$. Let $D_\alpha$ be the symmetric multilinear polarization of $D$ evaluated with $\alpha_i$ copies of each $W_i$ and the remaining $N-|\alpha|$ copies of $G$. Thus $D_0=D$. Apply the map
$$
                D F\ \longmapsto\
                \sum_{|\alpha|\le L}\frac{(-1)^{|\alpha|}}{\alpha!}
                           D_\alpha C^\alpha F .                               \tag{15}
$$
The split is performed on the input only. New ground factors arising under differentiation of $F$ stay in that factor.

Indeed $C_iD_\alpha=\alpha_i D_{\alpha-\mathbf e_i}$ with zero understood for an absent index. The $C_i$ commute, and more than $L$ contractions kill $F$ since each mixed bracket allows at most $\min(s_i,t_i)$. Thus all terms cancel upon applying any $C_i$ to (15). The sum is equivariant since the $W_i$ and $C_i$ indices pair dually, with the multinomial coefficients from symmetric contraction. All site counts and weights are preserved. Every correction of positive order has a bracket of bidegree $(1,1)$ among the polarized factors.

## 5. Imposing the remaining equations

**The $B$ equations on $m$ additional sites.** Choose any $0\ne D_B\in\mathcal I_m$. In the ordered-column model on these sites let
$$
                   Q_{il}=\sum_{\rho=1}^m u_{i\rho}\xi_{l\rho},
             \qquad V_j=\operatorname{span}\{Q^\alpha D_B:|\alpha|=j\}.
$$
The elements spanning $V_j$ are independent. The core array can have rank $d$ while $D_B\ne0$, so varying the negative array makes the $Q_{il}$ arbitrary. All these polynomials are symmetric in the sites of difference $d$ and have no $Z$ letters.

The adjoint of multiplication by $Q_{il}$ is $B_{il}$. Moreover $B_{il} V_j\subseteq V_{j-1}$, by the commutator
$$
 [B_{il},Q_{pt}]=m\delta_{ip}\delta_{lt}
     +\delta_{ip}\sum_\rho\xi_{t\rho}\partial_{\xi_{l\rho}}
     +\delta_{lt}\sum_\rho u_{p\rho}\partial_{u_{i\rho}} .
$$
The row operators preserve each $V_j$ since $D_B$ spans a core character and has negative degree zero. Use the basis $J_\alpha$ of $V_j$ dual for the factorial inner product, normalized by
$$
                \langle J_\alpha,Q^\beta D_B\rangle
                          =\delta_{\alpha\beta}\|D_B\|^2
                       \qquad (|\beta|=|\alpha|).
$$
Then $J_0=D_B$ and $B_iJ_\alpha=J_{\alpha-\mathbf e_i}$, with a negative index giving zero, by pairing with every basis element one degree lower.

Return to the bracket algebra. For the output $P_C$ of (15) take
$$
                   P_{CB}=\sum_{\alpha}(-1)^{|\alpha|}J_\alpha B^\alpha P_C .     \tag{16}
$$
This sum stops at $v$. There is no factorial in (16). The lowering identity cancels the derivatives, and $C$ still kills (16) since it commutes with $B$ and kills $J_\alpha$. The latter factors add $m$ sites. The map intertwines the letter actions with the extra character $\det^m$. In detail, for unitary changes, let $M$ denote the action matrix on the monomials $Q^\alpha$ of one degree. Removing the determinant character, the dual basis transforms by $(\overline M^{-1})^{\mathsf T}$, while the adjoint operators $B^\alpha$ transform by $\overline M$. Thus the sum intertwines, which extends to the complex groups.

**The $A$ equations.** Put $n_A=2\lceil\max(d,\sigma_1)/2\rceil$. Use $d$ dummy columns $Y$ with top square block $Y_H$ and remaining block $Y_Z$. In (16) replace the column $z$ of positive letters inside each bracket by
$$
                            z-Y_ZY_H^{-1}u
$$
and multiply by $\det(Y_H)^{n_A}$. This is polynomial. Indeed a highest tensor of type $\sigma$ is spanned, with coefficients in the other letters, by products of $\sigma_1$ alternating columns of $Z$ positions followed by symmetrization within brackets. At the generic point of $\det(Y_H)=0$, invert a $(d-1)$-minor. Block elimination writes the inverse as a regular matrix plus a rank-one matrix divided by a local equation of the determinant. Two polar substitutions in one alternating column give zero. Thus the pole order is at most $\sigma_1$, and the determinant is irreducible and the only possible denominator.

The result is invariant under simultaneous shears $z\mapsto z+Lu$, $Y_Z\mapsto Y_Z+LY_H$. It is still killed by $B,C$ on the old brackets since a fixed shear preserves their joint kernel. Right action on $Y$ gives character $\det^{n_A}$. By Cauchy its dummy coefficient space is contained in the copy of $\mathbf S_{(n_A^d)}(H\oplus Z)$ with highest vector $\det(Y_H)^{n_A}$. As in [the dummy column construction](../simultaneous-sites/Injection.md#3-ordered-blocks-and-survival-of-the-raising-projection), send this module equivariantly to $n_A$ sites with no negative letters, sending the highest vector to any nonzero $D_A\in\mathcal I_{n_A}$. Such a vector is highest also for $H\oplus Z$. Multiply in the bracket algebra. The shear invariance now gives the $A$ equations, and the additional sites do not affect harmonicity. The separate core character increases by $\det^{n_A}$ and the smaller highest types are unchanged, by equivariance of the substitution with simultaneous action on dummy and original letters. The auxiliary factor has remained external throughout. Terms using $Y_Z$ give at least one bracket with $s>0,t=0$ by the $Z$ degree on the dummy module.

## 6. Recovery and the comparison

Choose $c_*=c-m-n_A>0$. The output has $c_*-1+m+n_A=b$ sites and character $\det^c$. To read it back set to zero the brackets with
$$
              s>0,\ t=0\qquad\text{or}\qquad (s,t)=(1,1).                       \tag{17}
$$
The $A$ step then contributes just $D_A$. Each positive-order term in (15) still has a $W_i$ or a $B$ derivative of one, of bidegree $(1,0)$. Further $B$ derivatives of that factor vanish. Thus (17) removes all these terms even after (16).

What remains from (16) is $D_A\sum_\alpha(-1)^{|\alpha|}J_\alpha B^\alpha P$ subject to (17). On a summand of fixed mixed multiset, $B$ acts here only on the mixed factors since the pure part of $P$ is already in its kernel. This holds for every power by commutation on the two sets of factors. Each surviving positive-order term therefore has smaller total negative degree on mixed factors, as $J_\alpha$ is pure. At order zero, (17) removes nothing from $D_AD_BP$. In particular the pure factors of bidegree $(0,1)$ introduced by projection were retained.

In any proposed relation take the greatest original $v_m$ with a nonzero coefficient. In that degree (17) recovers exactly the corresponding sum of $P$ times $D_AD_B$. Multiplication by this nonzero polynomial is injective and the pure projection was injective on the full span. Section 3 now forces all coefficients at this degree to be zero, a contradiction. We have proved the more precise bound
$$
             \boxed{\quad T\ge \sum_{\mathcal L}
                                 A_{\mathcal L} I_{c_*-c_0(\mathcal L)} .\quad}   \tag{18}
$$
Here one may sum over any contributing lists satisfying (13) with $c_*>0$, using the appropriate construction of $c_0$ in Section 3.

For Theorem 1 take $r=0$ in (1) or use the width in (2). Since $m\le d+1$ and $n_A\le g+d+1$ whenever $A>0$, the width ensures
$$
             c_*\ge4g+6d+4dr,\qquad
             c_*-c_0(\mathcal L)\ge m+4dr .
$$
All these differences are even. Also (8) and (9) give
$$
            k_m+v_p+\max(2d-1,L)\le\max(v+2d-1,v+g)\le c_*-1 .
$$
Thus (18) and (10) give $T\ge(r+1)A\ge(r+1)S$ for the indicated $r$. In fact $S=A$ here by $a=c-d\ge v+\sigma_1$. If $A=0$, (6) suffices. This proves Theorem 1.

For Corollary 2 use [the disjoint transfer comparison](../disjoint-transfer/Surplus.md) if $e\ge13q$. Otherwise $g=M-b+e\le K+13q$ in (3), so $5g+8d+1\le5K+73q+9$. For (4) one may reduce to $0<\epsilon<1/5$. If $q\le\epsilon b/20$, take $K=(1/5-\epsilon)b$ in (3), valid eventually since $73/20<5$. If $q>\epsilon b/20$, use equality at $a=1$ and [quadratic stabilization as in (3) of the rectangle draft](../rectangle-window/Comparison.md#1-how-far-the-boxes-move) for $b\ge a(a-1)$. Otherwise $a>\sqrt b$. Then $N=ab-M\ge b(a-2)$ gives
$$
                  qN/b^2\ge\epsilon(a-2)/20\ge\epsilon(\sqrt b-2)/20 .
$$
This eventually exceeds $\exp(C\sqrt{\log b})$ for the constant of [Theorem A of the interpolation draft](../slot-interpolation/main.tex). That comparison proves (4). There is no numerical onset for (4) here. $\square$

## 7. Varying all three parameters

For integral $g,r\ge0$ and $d\ge3$, let $b$ be the least odd integer at least $5g+8d+1+4dr$, set $a=b+1-d$ and $e=0$. Take
$$
       \sigma=(g+1,1^{2g+d-1}),\qquad
       \theta=(g+d+1,1^{2g+d-1}).
$$
Place the excesses above $c$ at the top, the reversed deficits below $c$ at the bottom of the first $a-1$ rows and fill the rest of those rows with $c$. There is room because $4g+2d\le a-1$. Append the zero part. The size condition follows from $v-h=d$.

Here $S=A=1$ by the [hook calculation](../polarized-ground/Proof.md#6-a-family-with-both-the-gap-and-the-height-variable), which uses only (6) and the two labels. Indeed equality in (8) forces the single list $(2,1)^g,(1,2)^{g+d}$. The positive determinant imposes separate alternation on the two groups. In $\bigwedge^g X\otimes\bigwedge^{g+d}(\operatorname{Sym}^2 X)$ the indicated hook occurs once by vertical Pieri, since the last factor must contribute $(g+d+1,1^{g+d-1})$, realized uniquely by wedging $\xi_1^2$ and the $\xi_1\xi_i$ for $2\le i\le g+d$. Thus $T\ge r+1$. In particular choosing $d$ growing and $d(r+1)=o(g)$ makes $M/b\to6/5$ with a nonzero source.

For a separate finite check let $d=3$, $\sigma=(2)$, $\theta=(5)$ and $e=0$, so $\lambda=(c+5,c^{a-3},c-2,0)$. There are six lists contributing one dimension apiece. The [weight calculation](characters.py) gives

| $a$ | $b$ | $S$ | $T$ | right side of (18) |
|---|---|---|---|---|
| 15 | 17 | 6 | 6,167 | 4 |
| 23 | 25 | 6 | 18,872 | 6 |
| 29 | 31 | 6 | 29,411 | 6 |
| 41 | 43 | 6 | 50,701 | 12 |
| 53 | 55 | 6 | 72,004 | 18 |

The sufficient condition (1) first applies at $b=31$ in this table. At $b=17$ the lower bound from (18) alone does not imply the comparison. At $b=25$ it already does.
