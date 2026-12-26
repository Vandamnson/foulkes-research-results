# Four positions and two binary quartics

We prove the remaining case $k=4,h=2$ of [the reduction](Proof.md#2-reduction-to-one-exterior-power). Thus $p=a$, $l=1,d=0$. The following argument uses the actual core degrees without twisting each site. Write $D=\det U$, $B=\bigwedge^2 U$, $F=\mathbb C^2$ and $A=\operatorname{Sym}^2 F$.

## 1. Source summands

The pure commuting source has one copy each of $B,D$, with core degrees one and three. Its pure exterior generators are $U,\bigwedge^3 U$, with core degrees zero and two. Fix the counts $e_1,e_3$ of these exterior factors, both bounded by four, and the site count $s$ and total initial row degree $y$ on the nonpure sites. Let $R$ be the free space on these nonpure sites with the prescribed later highest types, tensored with the two prescribed exterior powers of the pure exterior generators. Retain its $\mathrm{GL}(U)$ action. The commuting counts $N,c$ on $B,D$ satisfy
$$
      N+c=a-s-e_1-e_3,\qquad 2N+4c=|\gamma|-y-e_1-3e_3.
$$
In particular $N=a+o(a)$ and $c=o(a)$.

Use the [alternating decomposition](../upper-two/Alternating.md#1-the-source). Each row constituent of $\operatorname{Sym}^N B$ is $D^j\otimes H_z$ with $z+2j=N$, where $H_z$ has highest weight $(z,z,0,0)$ and occurs in $\operatorname{Sym}^z B$. Define
$$
          M=\dim\operatorname{Hom}_{\mathrm{GL}(U)}
                  (\mathbf S_\gamma U,D^{j+c}\otimes H_z\otimes R).
$$
Take $M$ maximal over all admissible choices. Retaining the row type and dropping all remaining equations gives $S\le C a^3 M$ as $s,y,j$ have $O(a)$ choices each. Assume $S>0$ and fix a maximizing choice. The row degrees outside $B,D$ are $o(a)$. Containment in $\gamma$ therefore gives
$$
        \tau=(1-\theta,1-\theta,\theta,\theta),\qquad
        j/a\to\theta>0,\qquad z/a\to 1-2\theta,\qquad \theta\le1/2 .          \tag{4}
$$

The target pure commuting sites are the empty scalar $I$, the sector $A\otimes B$, and $C\otimes D$ with $C=\operatorname{Sym}^4 F$. The pure exterior sectors are $F\otimes U$ and $\operatorname{Sym}^3 F\otimes\bigwedge^3 U$. In the middle commuting sector the Gram entries for the wedge pairing on $B$ generate
$$
                P\otimes D,\qquad P=\operatorname{Sym}^2 A.
$$
They are algebraically independent, together with $I$ and the top sector. Indeed the Gram matrix of three vectors in the six-dimensional skew space can take arbitrary nonsingular symmetric values. The spaces $P,C$ have dimensions six and five and core degree four. Each generator uses one row determinant. Their site counts are two and one respectively.

## 2. The equations with a fixed core basis

We adapt the [fixed-basis construction](../upper-two/Lift.md) to sizes zero, two and four. Here all old generators at fixed noncore data have a single core copy when the target core degree $q$ is positive, since the old degree is $q-1$ on one letter. The target has $q+1$ copies. We need equivariance under the row group and the later groups for the input embedding. We take the core group span only after constructing independent vectors.

Fix a core basis $X,Y$. Reserve the eight pure exterior entries in size three on $X^3,Y^3$. Embed the old pure exterior factors using $X$ in size one and $X^2Y$ in size three. For the nonpure sites work modulo the reserved ideal. Use the following preliminary pivots, indicating all initial subsets for the given exterior degree. Letters $V,W$ stand for one letter of that alphabet, and choices are repeated over the later indices.

| Operator | Site | Selected core entries | Rank per later choice |
| --- | --- | --- | --- |
| Addition $D_V$ | $VU^3$ | $X^4$ | 4 |
| Contraction $B_V$ | $VU^4$ | $X^5,Y^5$ | 2 |
| Replacement $A_W$ | $WU^4$ | $X^3,Y^3$ | 2 |
| Contraction $C_{W,U}$ | $WU^3$ | $X^2$ | 4 |
| Contraction $C_{W,V}$ | $WVU^4$ | $X^4$ | 1 |

Use the coefficient description by forms on the core. The ranks follow in order from contraction into a nonzero volume coefficient of the quartic, multiplication of that quartic by linear forms, its two derivatives, wedging a covector with the size-two coefficient on $X^2$, and a nonzero volume coefficient. All conditions hold at a sum of two pure fourth powers in the top sector and nonsingular skew matrices on $X^2,Y^2$ in the middle sector. In particular the two derivative and two multiplication pivots use invertible matrices. At least one copy remains for the old generators, since the numbers of selected core entries are $1,2,2,1,1$ at degrees $4,5,3,2,4$ respectively.

On the first pivots $B_V$ gives reserved entries, and on the third pivots $C_{W,U}$ gives reserved entries. Thus the [ordered changes of variables](../upper-two/Lift.md#2-the-preliminary-equations) apply. First normalize the additions by subtracting combinations of initial rows from later rows. Next solve the second and third systems and finally the two central systems at the current values. Each earlier zero condition is preserved, and the bracket of the second and third systems is among the last contractions. The unique normalization respects the row and later actions as all selected core entries are taken on whole initial exterior powers. Use unselected positions for the old sites, pull back and clear common homogeneous denominators. Inverses require only the top coefficients and the determinant of the skew wedge map, the latter a squared Pfaffian up to scalar. One may clear by powers of the minors themselves, which have row determinant characters. These operations have total degree cost $O(1+H+E)$ by the [per-letter bound](../upper-two/Lift.md#3-embedding-and-clearing).

Multiply by the reserved product and apply the eight odd core contractions $B_U$ as in [the leading module construction](../two-sided-window/Lift.md#1-the-last-contractions). The reserved product kills the errors in its ideal. The contractions anticommute, and moving a preliminary equation across the product introduces only contractions in the preliminary list, which anticommute with the remaining factors. Thus the product gives genuine solutions. Using total pure exterior order, project from inputs of order at least $8+e_1+e_3$ onto output order $e_1+e_3$. Every final contraction must remove one pure exterior generator. On extracting the component with no reserved entries, all eight must have removed exactly the reserved list. Their matrix is dual to the pure cube coefficients of
$$
          a(X,Y)\longmapsto a(X,Y)\wedge Q(X,Y)
$$
where $a$ has row covector coefficients and is linear and $Q$ the quadratic with skew coefficients. The two diagonal blocks are the wedge maps for the nonsingular skew coefficients on $X^2,Y^2$. Thus the determinant is nonzero. Terms from the pullback with additional pure exterior entries have too high an order. Setting the preliminary pivots to zero now recovers the embedded $R$ times a common nonzero polynomial, with the pure exterior inputs in their specified unreserved positions.

This test is valid also after multiplying the inputs by arbitrary pure commuting polynomials. Consider the whole space obtained by applying the last product to all preliminary solutions of the indicated minimum order and projecting. The minimum-order condition is group stable and the last product transforms by a character. Complete reducibility gives equivariant lifts from this image in each fixed site count and degree. On this component commuting multipliers pass through the product, since a contraction hitting a multiplier cannot lower order. The image is torsion-free as a submodule of a free module over the pure commuting ring. The embedding from $R$ has site count $b_0$ and row twist $D^\chi$, both $O(1+H+E)$. Concretely if clearing uses $\alpha$ Gram and $\beta'$ top factors, counted with degree, these values are
$$
      b_0=s+e_1+e_3+8+2\alpha+\beta',\qquad
                   \chi=6-2+\alpha+\beta'.
$$
Indeed the two reserved exterior copies each contribute $D^3$, and the contractions contribute $D^{-2}$. The core degree is
$$
                         m_0=y+e_1+3e_3+4\chi+H-E=o(a)
$$
since $d=0$. The core action on the image need not be scalar.

## 3. Keeping the large row representation

Use [independent polarization on four positions](../upper-two/Alternating.md#3-independent-harmonic-factors) with the three-dimensional space $A$ in place of the auxiliary vector space there. Thus
$$
          \operatorname{Sym}^z A\otimes H_z
                      \longrightarrow \operatorname{Sym}^z(A\otimes B)
$$
is injective over the polynomial ring on $P$. The same holds after adjoining $C,I$. The surjectivity test in that argument applies since a nondegenerate three-plane in the six-dimensional skew space has nonzero orthogonal complement.

Put $\epsilon=z\bmod2$, $w=z-\epsilon$. Inside $\operatorname{Sym}^z A$ choose the subrepresentation
$$
                       (\det F)^w\otimes\operatorname{Sym}^{2\epsilon}F .
$$
Indeed the binary discriminant in $\operatorname{Sym}^2 A$ spans $(\det F)^2$. Use its $w/2$ power, and include one extra copy of $A$ for odd $z$. This choice is the reason a linear value of $z$ in (4) does not have to be included in the subsequent interpolation cost.

Take the $M$ independent row highest vectors of Section 1 with their $D^{j+c}$ factor stripped off. Insert their $R$ factors by Section 2 and $H_z$ by this polarization using a fixed nonzero vector of the displayed core subrepresentation. The resulting vectors are independent over the polynomial field of $P,C,I$. Indeed after the coefficient test of Section 2 the embedded $R$ coordinates are independent over the entire commuting field, and after extracting each of these, independence of the polarization applies. The row label, site count and core degree are now
$$
       \gamma_0=\gamma-((j+c-\chi)^4),\qquad b_0+z,\qquad m_0+2z .
$$
Here and below subtraction by a constant list is entrywise.

The core span remains in the projected space with that same row highest label. After removing $(\det F)^w$ it is polynomial of degree $m_0+2\epsilon=o(a)$. In fact the residual vectors before inserting $H_z$ lie in a polynomial core representation of degree $m_0$. Multiplication in the projection is equivariant. The span of the products is consequently contained in the image of the tensor product of that representation with the chosen core subrepresentation and copies indexed by the row factors. This verifies polynomiality after removing the determinant even though the fixed-basis embedding was only row equivariant.

## 4. Interpolation

Let $J=j+c-\chi$. Use $j'=\lfloor J/2\rfloor$ factors of $P$, $c'=J-j'$ of $C$ and
$$
                          i'=b-b_0-z-2j'-c'
$$
empty factors of $I$. By (4) each of $j',c',i'$ divided by $a$ tends to $\theta/2>0$. These counts recover the required determinant and site count. The core label after removing the common determinant is $\nu=\mu-(w,w)$. It satisfies
$$
      |\nu|=m_0+2\epsilon+4(j'+c'),\qquad
                              \nu/a\to(2\theta,2\theta) .
$$
The first equality follows from $|\mu|=|\gamma|+H-E$.

Take the module generated by the core span in Section 3 over the polynomial algebra on $P,C$ within the projection, and twist it by $(\det F)^{-w}$. It is torsion-free and polynomial. Assign extra scalar degree one to $P$ and zero to $C$ and the generating span. This grading is well-defined because the two shifts in row determinant and site count, $(1,2)$ and $(1,1)$, determine both counts. Each homogeneous component is finite dimensional. The preceding identity gives the correct central character for $(\nu,j')$ since the kernel on $P\oplus C$ with the extra scalar is $(z I_F,1)$ with $z^4=1$.

Here are the inputs to [two-degree interpolation](../upper-two/Interpolation.md#2-counting-multiplicities). Both $C$ and $P$ contain a binary quartic, the latter by the Cartan component. Take in each a sum of two pure fourth powers with equal squared coefficients and squared norm $\theta/2$. Together they have moment $((2\theta,2\theta),\theta/2)$. The $C$ form has trivial infinitesimal core stabilizer by comparing the two mixed monomials and two pure powers, and the nonzero $P$ detects the extra scalar. Thus the moment is regular. The squared norm at any moment is the core trace divided by four. For a nonscalar finite-order core element each quartic loses at least two coordinates from any eigenspace by comparing disjoint consecutive pairs of monomials. The combined loss exceeds the conjugacy class dimension two. For scalar pairs both sectors being nonzero forces the stated kernel. These are the regularity, norm and avoidance inputs required by the [interpolation proof](../odd-support/Interpolation.md).

With small positive linear degrees on each sector, the product dimensions grow as $a^{6-1+5-1}$. The core matrix Cauchy loss at a fixed degree is $O(a^{2^2-1})$, since the extra scalar degree is fixed too. Thus the multiplicity at $(\nu,j')$ is at least
$$
                                  c_* M a^6,\qquad c_*>0.
$$
The two degrees force $j',c'$. Restore the determinant twist and multiply by $I^{i'}$, injective in the projected module. The row label is now $\gamma$, the core label $\mu$ and the count $b$. Equivariant lifting restores solutions and the additions give the combined highest row label. This proves $T\ge c_* M a^6$ against $S\le C M a^3$, as required. $\square$
