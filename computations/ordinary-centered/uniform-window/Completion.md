# Filling the labels in growing dimension

Use the [notation of the comparison](Proof.md). Put $p_*=p$ except in the last row of the table, where $p_*=p+j$. The core label to complete is
$$
                  \mu=(p_*-\delta_f,\ldots,p_*-\delta_1),\qquad
                    f=O(\log a),\quad p_*-\delta_1\ge a/f^D.
$$
Throughout, "negligible" has the meaning in Section 2 there. Every form degree in a retained sector equals $f$ plus a fixed integer. The row dimensions and the number of sectors are fixed.

## 1. Two uses of interpolation

We use [the growing tuple estimate (I3)](../odd-bottom/Interpolation.md#2-growing-dimensions) on
$$
                 \operatorname{Sym}(\operatorname{Sym}^q F\otimes Y)
$$
for $q=f+O(1)$ with fixed offset and $\dim Y=d$ fixed. For a polynomial coefficient representation $A$ of core and $Y$ degrees $e,m$, evaluation of invariant tensors for the two special linear groups at a generic frame spans $A$ in polynomial degree $u$ provided
$$
                f\mid qu+e,\qquad d\mid u+m,\qquad
                u\ge C(e+m)+P(f).                                      \tag{C1}
$$
The cited version allows the smaller cost of the largest entry of a core weight. The same assertion applies in core dimension $f-j$ for fixed $j$. We use two consequences.

**Realization of integral multiples.** For any fixed row partition $\rho$ of length at most $d$, one can realize a multiple $w\rho$ as a highest row type with core type $(v^{f-j},0^j)$, where $v=qw|\rho|/(f-j)$ and $w$ is of polynomial size in $f$. For each column height of $\rho$ use (C1) with trivial coefficients on that many rows and on $f-j$ core letters. Choose $w$ sufficiently large and divisible by $f-j$. The resulting rectangle polynomial on the first rows and first core letters remains highest on the full alphabets. Multiply over columns. A common $w$ works for finitely many such requirements, including several $j$.

**Small coefficients on an exterior row space.** We may also use (C1) for the row group on $X=\mathbb C^k$ with $Y=\bigwedge^i X$ for $i=1$ or $2$ and $1\le i<k$. If the coefficient has $X$ degree $m$, the condition becomes $k\mid iu+m$, and the bound on $u$ has a possibly larger fixed constant and polynomial. Here is the justification.

On each irreducible $X$ type $\rho$ of size $m$, choose $v\equiv-u\bmod d$ with $v\ge k(m+1)$, $v=O_k(m+1)$. Then $k\mid iv-m$ since $id=k\binom{k-1}{i-1}$. The partition $\rho+(((iv-m)/k)^k)$ has size $iv$ and first part at most $v$ by the choice of $v$. It occurs in $Y^{\otimes v}$. Indeed assign successive boxes of each row to the next positions cyclically among $v$ slots. Each slot receives $i$ distinct row indices. Adding their incidence vectors one slot at a time and sorting after each addition gives vertical strips of size $i$ by the order statistics, hence occurrence by Pieri. Thus as a special linear representation $\mathbb S_\rho X$ embeds with a retraction there. Apply (C1) with the enlarged coefficient, retaining the core action, and retract. Evaluation still spans the original coefficient. No action of $\mathrm{GL}(Y)$ on the whole module is required.

## 2. Realizing the large part

For a matrix of row dimension $d$ and degree $q$ a basic choice for a column of height $l$ uses $l$ sites, core size $ql$ and row list $(1^l,0^{d-l})$. Include $d=1$ to record the count of a scalar row of forms. For the full parity algebra (3) the basic choices below give a finite list of nonnegative integral data
$$
                 (n,\rho),\qquad q_{\rm tot}=sn+|\rho|,
$$
where $n$ counts sites and $\rho$ is a dominant row list. For multiple matrices use one list in each row group and $q_{\rm tot}$ the sum of the individual core sizes.

**Parity data.** The convex hull of the allowed incidence vectors in $[0,1]^k$ is given by distance at least one from every opposite-parity cube vertex. Here is a proof. For any linear functional, the unrestricted optimum chooses the favorable coordinates. A zero coefficient allows either parity. With no zeros, if an optimal vertex has the wrong parity, the distance inequality forces a loss of at least the least absolute coefficient. Flipping that coordinate attains this value. Equality of all support functions proves the description. Intersect with the dominant chamber. The resulting rational polytope has finitely many rational vertices. For each take an integral multiple of its expression as a rational convex combination of allowed incidences, giving $n$ sites and their sum $\rho$ dominant. Rational coefficients exist by solving the finite rational linear constraints, for instance at a vertex of the coefficient polytope.

Each of these choices is realized after a multiplier $w$ of polynomial size, with core type
$$
                        ((w q_{\rm tot}/(f-j))^{f-j},0^j)
$$
and row type $w\rho$. To see this, write $n_i$ for the assigned incidence counts in the different sizes. By the vertical-strip argument above, $\mathbb S_\rho X$ occurs in $\bigotimes_i(\bigwedge^i X)^{\otimes n_i}$. By Schur–Weyl decomposition choose $\rho_i\vdash n_i$ with occurrence in $\bigotimes_i\mathbb S_{\rho_i}(\bigwedge^i X)$. The occurrence persists upon simultaneous multiplication of all labels by $w$. Indeed use a polynomial matrix algebra on each $Y_i=\bigwedge^i X$ with a second alphabet of $\dim Y_i$ indices. By matrix Cauchy there is a nonzero polynomial highest on all second alphabets with labels $\rho_i$ and highest on $X$ with label $\rho$. Take its $w$th power, still nonzero. Now realize each enlarged $\mathrm{GL}(Y_i)$ label in the given sector by Section 1 with rectangular core type. The sectors are independent polynomial variables, so this realizes their tensor product and gives the claim. Degree zero in the exterior factor uses a one-dimensional row space.

We can therefore use any nonnegative real combination of our finite choices with a rounding loss polynomial in $f$. More precisely, let $c_l$ be these coefficients and $C=\sum c_l q_{{\rm tot},l}$. We assume
$$
                    C\ge\sum_{j=1}^t(f-j)z_j,\qquad
                    z_j=\delta_j-\delta_{j+1},\quad \delta_{t+1}=0 .       \tag{C2}
$$
Split each $c_l$ in the same proportions $(f-j)z_j/C$ over $j=1,\ldots,t$, with remainder at $j=0$. Before rounding, the resulting core label has the prescribed last $t$ successive differences $z_j$ at positions $f-j$ and common baseline $(C-\sum(f-j)z_j)/f$. Round every split coefficient down to a multiple of the common $w$ of Section 1. Multiplication gives a nonzero highest polynomial with these rounded data. The errors are polynomial in $f$, since there are boundedly many coefficients, $q_{{\rm tot},l}=O(f)$ and $w$ has polynomial size. They are nonnegative in the site counts and in all successive differences of the row and core labels, including the last parts. We will use
$$
           |\mu|-\sum_{j=1}^t(f-j)z_j=f(p_*-\delta_1)
$$
to ensure (C2) after reserving a small fraction for interpolation.

## 3. The last exact weights

Choose an integer $u=\lfloor a/f^L\rfloor$ with fixed $L$ sufficiently large for the finitely many margins in the application. Thus $u$ exceeds every polynomial in $f$ eventually. All negligible errors are $o(u/f^D)$ for every fixed $D$. The large polynomial of Section 2 will leave a core label $\nu$ whose successive differences before its last part have sum polynomial in $f$. Its last part is nonnegative because the total degree left for the core will be at least of order $fu$, and rounding affects the differences by only polynomial size. The remaining row labels $\xi$ will each have spread (largest minus smallest entry) negligible or $O(u/f^2)$. Only their special linear types matter once the scalar totals are fixed.

The small module from the lift has $N$ vectors independent over the retained polynomial field. Allow prescribed numbers $O(u/f^2)$ of extra arbitrary multipliers in individual sectors. They cost $O(u/f)$ in core degree and $O(u/f^2)$ in row degree. We always use at least $\lfloor u/f^2\rfloor$ such products in one sector, taking its entire polynomial piece of this degree. This yields a homogeneous representation $L_*$ of dimension at least $N a^{2f^3}$ eventually. Indeed every sector has at least $f^4$ variables for large $f$ by the binomial dimensions with fixed offset. With $z=\lfloor u/f^2\rfloor$ one has $\binom{z+f^4-1}{f^4-1}\ge(z/f^4)^{f^4-1}$ and $z/f^4\ge a^{1/2}$ eventually. Independence over the field proves the claim, also when other prescribed sector counts use arbitrary fixed nonzero monomials before taking the group span.

For the remaining lengths of order $u$ use the interpolations (C1). We detail the counting step. Take an irreducible type $T$ of $L_*$. Tensor it with the duals of the required remaining types $\nu,\xi$, using determinant shifts to make the duals polynomial of degrees at most the respective dimensions times their spreads. The coefficient degrees are $o(u)$, so the cost in (C1) fits a degree comparable to $u$. The scalar divisibilities follow from equality of total degrees, since the determinant shifts are multiples of the corresponding dimensions. With two separate matrices choose the second interpolation length divisible by $f$, as specified below. Use the core coefficient and first row coefficient on the first matrix, and trivial core coefficient and second row coefficient on the second matrix. Their invariant evaluations span the tensor product. With just one interpolation sector of exterior degree one or two, use the last paragraph of Section 1. A single matrix with one-dimensional row factor needs no row invariance.

In all cases evaluation of invariant tensors thus spans the coefficient. Undo the determinant shifts and contract with a highest vector of each required remaining type. The resulting highest tensors in the ring times $T$ specialize to a spanning set of $T$. Choose $\dim T$ of them forming a basis at that point. As in [the module argument](../odd-support/Interpolation.md#4-rounding-the-limiting-label-and-counting-copies), the matrix of their coefficients is invertible over the polynomial field. Torsion-freeness makes the induced map from the multiplicity space of $T$ into $\dim T$ copies of the output highest space injective. All scalar degrees are fixed, so these special linear labels give exactly the prescribed general linear ones.

Sum over $T$ and use the Cauchy bound on the sum of squared dimensions. The loss is at most $a^{O(f^2)}$ since the degrees are at most polynomial in $a$ and the other dimensions fixed. We obtain at least $N a^{f^3}$ copies eventually. Multiplication by the large highest polynomial remains injective by torsion-freeness and restores the desired labels by addition. Equivariant lifting and the row additions give the full types required by the comparison.

## 4. The matrix cases

The lift specifies current core degree $e_0$ and current row degrees $x_i$ on the one or two matrices, all negligible. For an empty matrix of forms take a formal scalar row label equal to its required added count and $x_i=0$. Write $\lambda^{(i)}$ for the desired row lists, $r_i$ for their lengths, and $q_i$ for the core degrees. We have
$$
      n_i=|\lambda^{(i)}|-x_i,\qquad
      |\mu|=e_0+\sum_i q_i n_i ,
$$
and all last row parts are at least $a/f^D$ for some fixed $D$. At the empty and pair equality the positive empty count follows from $a-\gamma_1$ with negligible errors. In all cases $n_i$ is the number of added sites required in that matrix. See [the degree checks](Lift.md#4-exact-counts).

Choose $L>D+3$, increasing it also so $u=o(p_*-\delta_1)$. Reserve from each row list the constant rectangle of width $u$. Decompose the remaining row list by its column counts. This gives the data of Section 2 with
$$
              C=\sum_i q_i(|\lambda^{(i)}|-r_i u)
                         =|\mu|-e_0+\sum_i q_i(x_i-r_i u).
$$
Thus (C2) holds as $q_i=O(f)$. After rounding, the residual row lists are those constant rectangles plus errors of polynomial size. The remaining matrix lengths are $r_i u-x_i$ plus polynomial errors. Take the free degree $\lfloor u/f^2\rfloor$ of Section 3 in the first matrix. If there is a second matrix, move the remainder of its remaining length modulo $f$ to the small coefficient as extra arbitrary products. The two interpolation lengths now meet the divisibilities of Section 3. The core label left after rounding has size $e_0$ plus the sum of the remaining core costs, of order $fu$. This proves the matrix cases.

## 5. All sectors of one parity

Write $x_0,n_0$ for the initial row degree and site count of the lift. The totals for the additions are
$$
             n=b-n_0,\qquad R=|\gamma|-x_0,\qquad
                          |\mu|=e_0+sn+R .
$$
Take $i_0=1$ for odd sectors and $i_0=2$ for even sectors. The other size $i_1$ is respectively three and zero. By the lift, $R-i_0 n$ is even. In either parity $i_0<k$.

Use $u$ as in Section 3 with $L$ sufficiently large compared with $D$ in the main proof and the exponent for $p_*-\delta_1$. Put $v=\lfloor u/f^3\rfloor$. From the initial data $(b,\gamma)$ subtract the two real data
$$
             (u,(i_0u/k)1_k),\qquad (v,(i_1v/k)1_k)
$$
where $1_k$ denotes the list of ones. These are small uniform row contributions of the two sectors. The remaining row list is dominant and positive. Its coordinates and their complements in the remaining count are nonnegative, and all opposite-parity distances are still at least the count. Indeed the change from $a$ to $b$ and these subtractions have size $O_k(g+u)$ in every tested inequality, smaller than every strict margin by the choice of $L$. Divide by the remaining count, apply the polytope description in Section 2 and multiply back. The resulting core cost is
$$
                   C=sb+|\gamma|-(s+i_0)u-(s+i_1)v .
$$
It differs from $|\mu|$ by $O(fu)$ plus negligible errors. This verifies (C2).

Let the large rounded product have count $n_B$ and row list $\rho_B$. The remaining label $\gamma-\rho_B$ has spread of polynomial size, since the amounts reserved were constant lists. The core size remaining is of order $fu$. We must supply
$$
       n_*=n-n_B,\qquad R_*=R-|\rho_B|
$$
in sites and row degree. Set
$$
             n_1=\frac{R_*-i_0 n_*}{i_1-i_0},\qquad n_2=n_*-n_1 .
$$
They are integers by parity, since every sector used by the large polynomial has the required parity. The rounding bounds give $n_1=v+o(v)$ and $n_2=u+o(v)$. Both are positive. Use $n_1$ arbitrary products on sector $i_1$ and the free degree of Section 3 on sector $i_0$. All remaining sites belong to sector $i_0$ and the two scalar totals are exact. Section 3 applies using $Y=\bigwedge^{i_0}U$, proving this case too. $\square$
