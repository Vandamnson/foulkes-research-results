# Leading components with polynomial multipliers

Companion to [the comparison](Proof.md). Use $s=d-1$ and the notation there. We first give the construction for the interior, then state the version of interpolation used in both cases.

## 1. The module for the interior

The residual generators all have at least one later letter in $V$ or one deficit letter in $W$. Let $n,\phi,N$ be as in [Section 4](Proof.md#4-residual-products-and-the-leading-module). The input has total cost in sites and all letters at most $M=O_{r,K}(1+E+H)=o(a)$. In the target call the pure empty coordinates $\theta$, the pure initial pairs $q$. All are exterior. Write $u$ for the pure initial singles. Take a list of $Q$ different $q$ coordinates with $Q\ge kd$, and $t_\theta$ different empty coordinates.

Impose the equations $A,C,D,B_V$ before applying the product $\mathcal B$ of the $kd$ core contractions on $U$. Use the whole space of such inputs with at least $t_\theta$ pure empty sites and at least $Q$ pure initial pairs. Apply $\mathcal B$, and project to exactly $t_\theta$ empty sites and $Q-kd$ pure initial pairs. Keep the $V,W$ highest types $\sigma,\beta$. As in [the final product construction](../wide-sites/Lift.md#2-one-last-family-of-contractions), inputs give actual solutions before projection. Anticommutation kills each further $B_U$, and the commutators with $A,D$ give only contractions already imposed. The image is stable under the core and $U$ since the product transforms by a character, the cutoffs are group-stable and projection commutes with the groups. At fixed row degrees and defect there are finitely many sites, and complete reducibility lifts the image equivariantly.

There is a module over the **entire** polynomial ring $\mathcal P$ of pure odd initial degrees. Multiplication by $\mathcal P$ preserves the preliminary equations. A term surviving the projection must use every one of the $kd$ contractions on a pure initial pair, since one differentiation removes at most one such pair. No derivative hitting a multiplier can contribute. This proves the module assertion even for the higher commuting sites. The ambient monomial space with the indicated counts is free over $\mathcal P$, hence its submodule is torsion-free. We allow all defects and degrees in this module. Any multiplication used in the proof has the defect and degrees of the multiplier itself. We will use preliminary inputs containing the two list products, and obtain
$$
                        f=\phi+Q-kd-t_\theta.                       \tag{M1}
$$

## 2. The independent vectors

### Fixed dimension

Use the [fixed normalization](../linear-sites/Slice.md) on the residual inputs modulo all empty variables, at the [shifted degree](../odd-bottom/Proof.md#5-fixed-dimension) of the present model. Normalize the singles at a frame $u^0$ with pivot minor the identity as in [fixed interpolation](../odd-bottom/Interpolation.md#1-fixed-dimension). The free chart contains an embedded residual copy. Indeed the only removed copies affecting it are $k$ later singles, $d$ marked initial singles, $d$ mixed pairs per later index, $k$ marked initial pairs per deficit index and one marked mixed pair per combination. The respective inequalities are
$$
 D_d-D_r\ge k,\quad k(A_d-A_r)\ge d,\quad k(B_d-B_r)\ge d,\quad
            \binom k2(D_d-D_r)\ge k,\quad k(D_d-D_r)\ge1,
$$
by $k\le D_{d-1}$ and $D_d=2A_d\ge3D_{d-1}$. At all other types one can multiply core monomials inside the sites by a fixed monomial of degree $g$. Use identical copies for every later or deficit index. This keeps the full spaces on those alphabets. The normalization has cost $O_{r,d,K}(M+1)$ in site degree and core and initial letters after clearing, preserves defect and gives all equations modulo the empty variables.

Take the full empty product, $t_\theta=A_d$. Take as the $q$ list the $kd$ pure pair pivots for the core contractions in that normalization, optionally with one further pure initial pair. There is room since $\binom k2 B_d>kd$. The choice gives either parity in (M1). Multiplication by both lists preserves the preliminary equations, since all those operators kill each of their entries and the full empty product kills any error in the empty ideal.

At $u=u^0$ extract the remaining pair coordinate if one was added, and the empty product. In the terms with the required count every contraction hit the pair list, and the specified coefficient of the derivative of that list is a nonzero pivot determinant. Only the part of the normalized residual input free of pure initial pairs contributes. Return all other coordinates to the normalized chart, with the chosen pivots zero. This recovers the original residual copy times a nonzero scalar by the identity of the chart substitutions there. That copy involves no pure initial commuting generators. Hence in a coefficient matrix over $\mathcal P$ a minor of size $N$ is nonzero, proving independence over its fraction field. The full construction here has total degrees $o(a)$, so the $U$ degree and core spread have the required bounds.

### Growing dimension

Take
$$
    Q=\binom k2d^2,\qquad
      q_{ij}(z_h^s z_l)\quad (1\le i<j\le k,\ 1\le h,l\le d),
       \qquad t_\theta=Q-kd+\epsilon_0,\quad\epsilon_0\in\{0,1\}.
$$
Here $q_{ij}(f)=[f\,;\,y_i\wedge y_j]$. Include all pure powers in the empty list, with the rest of support at most two. This is possible for large $d$ since $k$ is fixed. Again (M1) allows either parity.

Apply the [growing lift](../wide-sites/Lift.md) in the [shifted form](../odd-bottom/Proof.md#6-growing-dimension). We specify why the new input and projection fit. The known construction embeds old sites using one common degree $g$ form in the extra letters, imposes $B_V,C,D,A$ by the directional substitutions and alternating columns, multiplies by the two lists, then applies $\mathcal B$. It preserves defect up to (M1). Its computation uses the prescribed count of empty sites only in (M1), the inclusion of the pure powers, the small-support test and the bound on the number of reserved letters. These still hold. The input cost bound is $M$, with no large auxiliary.

In the [block frame test](../wide-sites/Lift.md#7-a-scalar-on-the-output) keep exactly the specified $Q-kd$ small-support pairs and require all other pure initial pairs absent. The original embedded residuals contain none. The rank argument forcing every contraction onto the list is unchanged. The nonidentity corrections are still killed by the low-support or marked-site tests. The surviving residual coordinates have the old letters and the fixed extra-letter product in every site. They all use $V$ or $W$. Consequently after the stronger projection the same scalar identity holds, also setting all pure initial commuting coordinates other than the singles to zero. The [frame estimate and projection](../wide-sites/Lift.md#8-a-norm-estimate-for-the-frame) at this degree have column sizes $(s-1)L+b_h+s e_h$ with $L$ a sufficiently large fixed constant times $\lceil M/d\rceil+d^{C_1}$ as in the shifted argument. The two exterior products use $O_K(d^3)$ letters. The input projections preserve a nonzero scalar and give core spread and $U$ degree $O_{r,K}(M+d^{C_2})=o(a)$, since $d=O(\log a)$. The coefficient minor at the indicated test again proves independence over the field of $\mathcal P$. This proves the two module assertions used in the interior.

## 3. Interpolating in the single variables

For an equivariant torsion-free module over $R=\operatorname{Sym}(\operatorname{Sym}^{d-1}F\otimes U)$ take a polynomial subrepresentation $L$ of core and row degrees $e,u$ and core spread at most $D$. For $G=\mathrm{SL}(F)\times\mathrm{SL}(U)$ we use
$$
 \dim (R_t L)^G\ \ge\ \frac{\dim L}{(e+1)^{d^2}(u+1)^{k^2}},
 \quad d\mid e+st,\quad k\mid u+t,\quad
                        t\ge C(D+u)+P(d).                          \tag{M2}
$$
The last three conditions are hypotheses. For growing dimension this is [the interpolation estimate (I4)](../odd-bottom/Interpolation.md#2-growing-dimensions) for fixed $k$, with $C$ constant and $P$ polynomial. It applies there also with $s=d+1$ on the triple matrices used in [the boundary proof](Boundary.md), with the corresponding number of rows.

For fixed $d$ we can take constants depending on $d,k$. We detail the deduction from [Plücker interpolation (I1)](../odd-bottom/Interpolation.md#1-fixed-dimension). First subtract the smallest part in each core type, which leaves its special linear action unchanged and degree at most $dD$. Embed the row module in a sum of copies of $U^{\otimes u}$ with equivariant retraction, keeping the core spaces as coefficients. For each of the $u$ row factors use the alternating tensor in $k$ letters with one position in $U$ and $k-1$ positions in the ring. More precisely use an auxiliary $(\operatorname{Sym}^s F)^{\otimes(k-1)}$ to label those ring positions and alternate their row indices with the retained position. These contractions are row special linear invariant. At the frame of (I1), which has full row rank, the resulting cofactors span $U$. Consequently their $u$-fold products span the required row tensor powers there.

For the chosen core summand of degree $e'$ interpolate its tensor product with the $u$ auxiliary core powers using (I1) at width
$$
                           l=\frac{t-(k-1)u}{k}.
$$
This is integral, $d\mid e'+s(k-1)u+skl$, and the required cost is bounded by a constant times $1+D+u$ in fixed dimension. The maximal minors at width $l$ are row invariants. Composing with the cofactor maps and retracting gives simultaneous invariant tensors of ring degree $t$ whose evaluations span the original $L$ at the common frame. This implies generic surjectivity by a nonzero minor. Determinant twists on the core used in this argument are immaterial for the special linear action.

Finally apply [the module rank argument](../uniform-pairs/Forms.md#4-consequences). For each irreducible type, the evaluated invariant tensors yield an invertible coefficient matrix over the fraction field. Torsion-freeness bounds the multiplicity by the dimension of that type times the total invariant output dimension. Summing after multiplying by the type dimension and using the matrix Cauchy bound for the sum of squared dimensions gives (M2). The estimate holds with untouched multiplicity spaces and after tensoring with a finite-dimensional auxiliary.
