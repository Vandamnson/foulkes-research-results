# A binary line for all terminal shuffles

Work in characteristic zero with the binary letters $U=\mathbb C^2$
and the transverse alphabet $X=\mathbb C^m$. We use the notation of
[the occupied calculation](../mean-two/GeneralRow.md), especially its §§2–5.
Fix a transverse partition $\nu$ of length $m\ge2$, last part one
and width $q\ge3$. Put
$$
   \rho=\nu-(1^m),\qquad R=|\rho|,\qquad
   \delta=m-R,\qquad s=m+1+r,\qquad r\ge1 .
$$
For each $M\ge0$ let $I_M$ be the multiplicity of type $\rho$ in the
ring of symmetric polynomials on $M$ centered points in the transverse
alphabet. Put $I_0=0$ and $e_M=I_M-I_{M-1}$ for $M\ge1$. Write
$U_j=\operatorname{Sym}^j U$ and $G(j,u)=\operatorname{Sym}^u U_j$,
using zero at negative indices.

**Proposition.** Suppose $s>R$. At every $c\ge1$ in the pure-site
resolution at $s$, suppose every nonzero positive shear cohomology
summand has final cut $t=m$ in the
[shuffle formula](../neighboring-tails/Proof.md#31-shuffles-at-a-fixed-inner-degree).
There is no restriction on the first cut $i$.
Then [the description (8)](../mean-two/GeneralRow.md#4-several-repeated-root-modules-in-different-degrees)
holds as graded modules over $\operatorname{Sym} U_s$, with the original
uncapped increments $e_M$. In particular all missing increments at the
initial twists are restored, even as modules. For $r\ge2$ the descriptions
(9)–(11) there and the generation bound through degree $s$ follow.

The point is to retain one binary weight across the entire pure-site
resolution while letting the line selecting that weight vary.
This avoids estimates on the capped multiplicities.

## 1. The projection

Fix $c\ge1$. Write $C_n^\bullet$ for the shear complex
$$
   C_n^u=\operatorname{Hom}_{\mathrm{GL}(X)}
    \bigg(\mathbf S_\nu X,\,
      \operatorname{Sym}^n\big(\operatorname{Sym}^c(U\oplus X)\big)
                       \otimes\bigwedge^u(U^*\otimes X)\bigg).
$$
Its differential replaces a transverse letter by a binary one and
wedges with the corresponding shear dual. The pure-site resolution has
column $-j$ equal to $\bigwedge^j U_c\otimes C_n^\bullet$, $n=s-j$.
Its horizontal differential multiplies by a pure binary site from the
outer wedge. Divide out the subcomplex of vertical degree-zero kernels,
and denote the resulting double complex by $\mathcal A$.

On $\mathbf P^1$ of line quotients of $U$, write
$$
            0\longrightarrow Q\longrightarrow U\mathcal O
                \longrightarrow L\longrightarrow0 ,
            \qquad L=\mathcal O(1),\quad Q=L^{-1}.
$$
Here and below the determinant of the binary letters is trivial for
$\mathrm{SL}_2$. Send the binary letters on the polynomial sites to
$L$. In exterior degree $u=m+v$ project to
$$
             \det(Q^*\otimes X)\otimes\bigwedge^v(L^*\otimes X),
$$
using zero if $v<0$. This is the canonical quotient by the wedge
filtration with at least $v+1$ factors in $L^*\otimes X$. The kernel is
preserved by the differential. Indeed in a basis adapted to the quotient,
the only binary letter surviving in the polynomial is the one in $L$,
so the only added shear dual is in $L^*\otimes X$. The quotient kills
all vertical degree-zero kernels.

Removing the transverse determinant leaves the type $\rho$. The
transverse polynomial degree is $R-v$, hence the binary twist equals
$$
                  nc-(R-v)+m-v=nc+\delta.
$$
Dehomogenizing in the remaining binary letter identifies the new
sheaf column $-j$ in vertical degree $m+v$ with
$$
 \bigwedge^j U_c\otimes\mathcal O(nc+\delta)\otimes
  \operatorname{Hom}_{\mathrm{GL}(X)}
   \bigg(\mathbf S_\rho X,\,
      \operatorname{Sym}^n(H_{\le c})\otimes\bigwedge^v X\bigg),
 \qquad H_{\le c}=\bigoplus_{i=0}^c\operatorname{Sym}^i X .             \tag{1}
$$
The vertical differential is simultaneous differentiation on the
sites with the corresponding exterior letters, up to a uniform sign.
Horizontally the map uses the evaluation $U_c\to L^c$ and multiplication
by a constant site. In particular these maps give a morphism from
$\mathcal A$ to the double complex of global sections of (1).
Every term in (1) has vanishing higher cohomology since
$nc\ge R-v$ and $v\le m$ whenever it is nonzero.

This morphism is a quasi-isomorphism in each vertical column. To see
this, choose binary letters $x,y$ with $y$ spanning $Q$ at a given
point. The fiber projection retains exactly the weight $-m$ in $y$
on the non-outer factors, attained by using no $y$ on the sites and
all $m$ available shear duals with $y^*$. It therefore takes that same
weight on vertical cohomology.
 By hypothesis every remaining vertical
cohomology summand has $t=m$ and therefore $h_2=0$ in the shuffle
formula, since $\nu_m=1$. The corresponding binary highest pair is
$(nc-R,-m)$ regardless of $i$. Projection thus keeps precisely the
highest line of each copy of $U_{nc+\delta}$. Letting the line vary
detects every vector, as the kernel is invariant and the highest lines
are detected injectively. The target cohomology has exactly the same
dimension, since the differential on the last factor of
(1) is independent of the point and $H^0(\mathcal O(nc+\delta))$
has dimension $nc+\delta+1$ for each nonzero copy. The outer wedge
does not take part in this argument. This proves the quasi-isomorphism.

The projections are compatible with increasing $c$ by multiplication
by a multilinear pure power $\xi^s\in U_s$. On the sites this is
multiplication by $\xi$ at each of the $n$ positions, and on the
outer wedge it multiplies each binary form by $\xi$.
Thus on the sheaf the site operation is scalar multiplication
by the evaluation of $\xi^n$ at the chosen quotient.

## 2. Taking horizontal homology first

Let $K_c=\ker(U_c\mathcal O\to L^c)=U_{c-1}\mathcal O(-1)$.
The horizontal homology sheaves of (1) at $-j$ are obtained by replacing
$\bigwedge^j U_c$ with $\bigwedge^j K_c$ and $H_{\le c}$ with its
positive-degree part $H_{[1,c]}$. Indeed after locally splitting the
evaluation, the complementary summands give exactly the injective maps
adjoining the constant site. Their cokernel removes all terms containing
such a site. This description is intrinsic by using the inclusion of
$\bigwedge^j K_c$ before taking the cokernel.

Write $M=s-j$ here. Since $j\le c$ and $M+c\ge s>R$, the cap
on the positive sites is automatic. A single excess site of degree
$c+1$ would require at least $M+c$ letters. The induced vertical
differential is exactly the differential on positive sites, dropping
derivatives of linear sites. By
[the minimum-degree formula (5)](../minimum-sites/Decomposition.md#2-computing-the-exceptional-summands),
at $M\ge2$ this is exact above $v=0$, and the kernel at $v=0$
is the image from centered polynomials on the unrestricted sites.
Indeed $\bigwedge^M H_{\le0}=0$. On our type this image has dimension
$e_M$. To see the dimension directly, its Euler character is obtained
by multiplying the positive-site character by
$\sum_{v\ge0}(-1)^v\bigwedge^v X$. This is the difference of the
corresponding unrestricted Euler characters at $M$ and $M-1$ by
removing one constant site. Those characters are the two centered rings,
by splitting off the mean. At $M=1$ the same vanishing and count hold
on type $\rho$, since the exceptional terms there are columns and
$\rho_1\ge2$. At $M=0$ there are only columns.

Consequently only the row $u=m$ remains, with no further differentials.
The hypercohomology of $\mathcal A$ is obtained from the resulting
sheaves at degree $m-j$,
$$
             e_M \bigwedge^j K_c\otimes\mathcal O(Mc+\delta)
                  =e_M G(j,c-j)\otimes\mathcal O(Mc+\delta-j).
$$
Every nonzero term has $2\le M\le R$, hence $1\le j\le c$.
Its line twist satisfies
$$
          Mc+\delta-j\ge (M-2)(j-1)+m-1\ge0
$$
by $R\le M+j-1$. Thus taking global sections contributes exactly
$$
                        e_M G(j,c-j) U_{Mc+\delta-j}
$$
in that degree. In particular no extension ambiguity arises between
different $M$.

The action of $\xi^s$ in the next twist multiplies by $\xi^M$ on
the line and by $\xi$ in each of the $j$ slots in the exterior
evaluation kernel. It acts identically on the uncapped vertical
multiplicity spaces, since the increasing cap remains automatic.
Dividing out the brackets with the point of the line and the
Vandermonde as in [the occupied calculation §4](../mean-two/GeneralRow.md#4-several-repeated-root-modules-in-different-degrees)
gives exactly the repeated-root module
$$
                (x,W)\longmapsto x^M W
                         \quad\text{on }\mathbf P^1\times\mathbf P^j .
$$
Pure powers span $U_s$, proving the module assertion.

## 3. Returning to occupied sites

On the product of lines the count for $c\ge1$ gives
$c(1-\#H^1)\ge m+s-|\nu|=s-R>0$, so only sections occur.
At $c=0$ all terms vanish since $|\nu|=m+R<2s$.
At $c<0$ only heights at least $s$ occur. Thus the exact sequence
by the vertical kernel subcomplex gives the claimed (8), since its
image in occupied degree zero is $P_s$. The degree-zero kernels
at twist one vanish because $s$ symmetric single letters form a row,
whereas $m\ge2$.

For $r\ge2$ all twists at $c=j$ are nonnegative by §2, and at
$M=r+1$ the second-start parameter in (9) there satisfies
$$
                 b_1=rm-R\ge (r-1)(m-1)-1\ge0 .
$$
The rest of [the Koszul proof there](../mean-two/GeneralRow.md#5-why-the-relations-separate)
applies unchanged. In particular its comparison of strict signs between
two different heights uses only $j=s-M$ and the common $R,r$.
This proves the proposition. $\square$
