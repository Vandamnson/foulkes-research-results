# The low degrees at bounded excess

Continue [Seed](Seed.md) with $M$ bounded and $c$ even. The cases outside its range are $d=2$ or $d=h=3$. When $d=2$ we have $j=q=1$. Every source monomial uses at most $M$ sites carrying deficits, with combined positive degree at most $2M$. The remaining degree-one generators symmetrize to a one-row module. Thus the total number of boxes below the first row of $\beta$ is at most $2M$ if $S>0$, by Pieri, even before restricting to the harmonics. This gives $h=2$ in the nonzero case.

We are left with $h=d=j+q$, $j=1$ or $2$, $d=2$ or $3$. We prove $T\ge S$ eventually by comparing finite-dimensional spaces of polynomial functions at fixed ground forms.

## 1. Ground forms and a finite space

Now $\beta^+$ has length $j$. Write
\[
             \beta^+=(c-\delta_j,\ldots,c-\delta_1),\qquad
                     |\delta|=jd+|\theta|-M .
\]
Indeed $|\beta|=ja+M$ and $c=a+d$. The nonnegative partition $\delta$ is therefore fixed after taking a subsequence. The first $d$ parts of $\gamma$ have the same expression in length $d$ with $\delta$ padded by $q$ zeros.

Use core dimension and degree both equal to $r$, where $r=j$ on the source and $r=d$ on the target. Use $H_r=\mathbb C^r$. In the [harmonic algebra](../harmonic-products/Algebra.md) tensor the polynomials with $\mathbf S_\delta H_r$ and require the **combined** core action to transform by $\det^c$. This is equivalent in multiplicity to the original core highest type, since it is $\det^c\otimes(\mathbf S_\delta H_r)^*$. Keep the $Z,Y$ highest conditions of weights $\theta,\alpha$ and all the $A,B,C$ equations of [Seed, Section 2](Seed.md), which are stable collectively under the core group. Equivalently take the simultaneous kernel and small highest conditions, then take the indicated core multiplicity. At site count $n_0$ the total core degree including the tensor factor equals
\[
              r n_0+M-|\theta|+|\delta|=r n_0+jd .
\]
This is $r c$ both for $(r,n_0)=(j,a)$ and for $(r,n_0)=(d,b)$.

For $r=1,2$ take the norm-one ground form $F_r$ supported on the monomial $m_r=x_1\cdots x_r$. Its unitary stabilizer $K_r$ consists of permutation matrices times diagonal phases with product one, by unique factorization of linear forms. For $r=3$ put $m_3=x_1x_2x_3$ and use the normalized ternary cubic
\[
              F_3\ \propto\ x_1^3+x_2^3+x_3^3+\varepsilon x_1x_2x_3
\]
in dual variables with fixed sufficiently small nonzero real $\varepsilon$. Its exact unitary stabilizer $K_3$ consists of permutations times diagonal **cube roots** of product one. This follows from the perturbation argument in [Balanced, Section 1](Balanced.md). In detail, $m_3$ is normal to the Fermat orbit. If additional stabilizer elements existed as $\varepsilon\to0$, a subsequence would approach an element of the finite Fermat stabilizer. Injectivity of the orbit differential makes the approach $O(|\varepsilon|)$, and projecting the first variation to the normal space shows that the limit also fixes $m_3$. It therefore stabilizes every member of the family. Dividing by this limit would give nonidentity stabilizers tending to the identity, impossible by the same injectivity uniformly nearby. For each $r$ the determinant on $K_r$ is the sign of the permutation. The three normalization matrices in Seed have full rank here. Use the following core monomials as selected coordinates, with all corresponding small letters:
\[
 \begin{array}{c|c}
    (u,v)&\text{selected core monomials}\\ \hline
    (1,0)&m_r/x_i\quad(1\le i\le r)\\
    (0,1)&m_r x_i\quad(1\le i\le r)\\
    (1,1)&m_r .
 \end{array}
\]
The first two matrices are diagonal with nonzero entries and the third is nonzero. Denote by $\mathcal V_r$ the polynomials in all **remaining nonground** generators of weights $(\theta,\alpha)$, highest in $Z,Y$, tensored with $\mathbf S_\delta H_r$. These spaces are finite dimensional since each remaining generator has positive combined small degree. They are stable under $K_r$, which permutes the selected coordinates up to scalar.

The dimension of the source satisfies
\[
                               S\le\dim\mathcal V_j^{K_j}.          \tag{1}
\]
To see this, evaluate the ground at $F_j$ and set selected coordinates to zero. The equations imply invariance under the normalization group. If the restriction vanishes it vanishes on the entire fiber at $F_j$ by normalization. The $GL_j$ orbit of $F_j$ contains a dense open set of ground forms, since a nonzero linear form in one variable and a nonsingular binary quadratic are each a single orbit in their respective spaces. Core equivariance therefore implies vanishing everywhere. The image is fixed by $K_j$ since $c$ is even.

## 2. Injective permutation averaging

We prove
\[
                     \dim\mathcal V_j^{K_j}\le\dim\mathcal V_d^{K_d}.  \tag{2}
\]
On every remaining nonground generator multiply its core monomial by $x_{j+1}\cdots x_d$, leaving its $Z,Y$ part unchanged. This gives a single target generator of the correct degree. None is selected in the target. For an old index a selected target monomial would have come from the corresponding selected source one. For a new index its exponent would have to be zero or two instead of one, and the $(1,1)$ selection corresponds exactly to the old selection. Include the Schur tensor on the first $j$ coordinates, realized via the same Young symmetrizer in the tensor power on either side. This substitution commutes with the small-letter actions.

**Ternary target.** Embed the Schur factor in the full tensor power with its ordered word basis. For each monomial of the polynomial algebra times a word, let $k$ be the number of nonground generators. Its old core weight has total $jk+jd$, and every old coordinate has equal weight by the diagonal part of $K_j$, including trivially for $j=1$. The image has weight $k+d$ in each old coordinate and $k$ in each new coordinate. These are equal modulo three, so every term is invariant under the diagonal subgroup of $K_3$. A product of three linear forms alone would give unequal weights for the continuous diagonal torus, so the perturbation is essential to this argument.

Average over the $d$-letter permutation group. The projection is injective on this image of the source invariant space. To prove it, a new index is absent from the word and has exponent one in every generator. Call this property $P$. Any two indices satisfying $P$ can be swapped without changing the basis element, since their exponents agree in every factor. If a permutation sends the basis element to another element in the image support, the preimage of the new index set consists of indices satisfying $P$. Precompose with a permutation of the $P$ indices so that the permutation now preserves the set of new indices. Its effect on the basis element is unchanged. Thus the intersection of an orbit with the image support is a single old permutation orbit whenever nonempty. The coefficients on that intersection agree by old permutation invariance. Consequently no nonzero coefficient there is lost to cancellation. This argument takes place in the full tensor word basis, where no straightening signs enter.

**Binary target.** Here $j=1$, $d=2$, and $\delta$ is a single part $D$ or empty. The two weights after the substitution above are $k+2,k$. We must move one unit from the first to the second.

* If $D>0$ replace the tensor factor $x_1^D$ by $x_1^{D-1}x_2$ in $\operatorname{Sym}^D H_2$.
* If $D=0$ apply the derivation induced by $x_2\partial_{x_1}$ on the substituted core monomials of the generators. The sum of the first exponents is $k+2$, so at least one term results, with positive coefficients. No forbidden selected coordinate is introduced. Indeed on the one-variable source the entire three types $(1,0),(0,1),(1,1)$ were selected, and none remains in the input.

Now both weights equal $k+1$. Average over the swap. The map commutes with both small-letter groups, and all coefficients of the image of a single monomial are nonnegative with some strictly positive. Images of distinct source monomials have disjoint supports since erasing the core variables in each generator recovers the original multiset of small monomials, which determines the original one-variable generators. The tensor factor originally had dimension one. This proves injectivity and (2).

## 3. Realizing the finite space on the target

We claim that for all sufficiently large admissible $c$,
\[
                            T\ge\dim\mathcal V_d^{K_d}.             \tag{3}
\]
Apply the normalization and denominator clearing of [Seed, Section 2](Seed.md) to each member of a fixed basis of $\mathcal V_d^{K_d}$. It acts on the polynomial part, leaving the tensor factor in place. Normalize the clearing polynomial to equal one at the chosen ground form $F=F_d$. This gives polynomial lifts killed by $A,B,C$, highest in the small alphabets, whose restriction to the selected slice over $F$ recovers the original basis vectors. Restriction commutes with $K_d$.

Use the ground polynomial $Q$ as in [Balanced](Balanced.md), with $Q(F)=1$. Separate the homogeneous site degrees of each lift and multiply by powers of $Q$ to homogenize all the lifts to a common fixed site degree $b_0$. This preserves the equations and the restrictions. For $b\ge b_0$, multiply by $Q^{b-b_0}$ and project the combined tensors onto the $SU(d)$ invariants. The total degree $dc$ gives precisely the $\det^c$ subspace. We verify that the projections are independent for large $b$.

The forms $F$ are balanced, by symmetry of the diagonal weights and the absence of cross terms between two monomials differing by a unit transfer. For the binary product form the off-diagonal expectations are zero as well. Let $G=SU(d)$ and let $L$ be the stabilizer of the line of $F$ in $G$. It is a finite group for $d=3$, and a finite union of translates of a circle for $d=2$. In either case its elements are scalar multiples of members of $K_d$. The projection at a point of the slice is an integral of the action on a fixed lift against
\[
                            \langle F,g^{-1}F\rangle^{b-b_0}.
\]
The modulus of the matrix coefficient equals one exactly on $L$. At each $l\in L$ the action of $l$ on the **whole** homogenized lift, restricted to the slice, recovers the same basis element. Indeed writing $l=\zeta k$ with $k\in K_d$, the scalar factor is $\zeta^{dc}=(\det k)^{-c}=1$ by evenness of $c$, and the restriction is $K_d$ invariant.

For completeness take a complement $\mathfrak m$ to the Lie algebra of $L$ in the traceless skew-Hermitian matrices. Near $L$ use coordinates $l\exp X$, $l\in L$, $X\in\mathfrak m$ small. The inverse function theorem gives these coordinates near each $l$. A uniform neighborhood with no overlaps between different parameter pairs follows by compactness, since any pairs colliding as $X\to0$ would approach the same point of $L$ and violate local injectivity. Haar density is smooth and positive and independent of $l$ in product Haar and Lebesgue coordinates by left invariance. At $l\exp X$ the matrix coefficient equals its phase at $l$ times its value at $\exp X$. The expansion of the latter is
\[
                     1-\|XF\|^2/2+O(\|X\|^3)
\]
by balance, with positive definite quadratic form on $\mathfrak m$. In fact $XF=0$ forces $X$ to be in the Lie algebra of $L$. After the phase at $l$ is combined with the fixed lift at $l$, the amplitude at $X=0$ is the same basis element as above. The error in this amplitude is $O(\|X\|)$ uniformly in $l$ since the lift is fixed and the phase has modulus one.

Scale the integral by $(b-b_0)^{\dim\mathfrak m/2}$ and use Gaussian domination as in Section 2 of Balanced. Away from the neighborhood the integral is exponentially small. Thus after this common rescaling, each projected lift on the slice tends to the same positive constant times its own original basis element. Convergence is coefficientwise, since the slice has fixed bounded small degrees, or by evaluation at finitely many points separating that finite-dimensional space. This proves (3). Together with (1) and (2) it proves the low-degree comparison.
