# A projection criterion for lists of independent forms

Companion to [the ordinary comparison](Proof.md). This draft uses [Theorem A](Extension.md#1-statement-of-the-extension-result). We give the argument over $\mathbb C$. Independent review is pending.

## 1. Projection criterion

Use the spaces and maps of [Section 5 of the main proof](Proof.md#5-the-factors-outside-the-independent-positions). Recall that $D=B\oplus\langle z_1,\ldots,z_g\rangle$, $r=\dim B$, $d=r+g$ and $W$ is the alphabet of further deficits. Write
$$
 Q_B=\operatorname{Sym}^r(B\oplus W),\qquad
 Q_D=\operatorname{Sym}^d(D\oplus W),\qquad
 I(q)=Zq,\qquad Z=\prod_i z_i .
$$
We have $J_0:U\to T_0$ and $R:U\to U_0$. In particular $U_0$ and $T_0$ have total degrees $rh+E$ and $dh+E$ in all their letters, respectively. The auxiliary Schur factors are included in these counts. They participate in the core linear group but are left unchanged by replacements involving $W$.

Let $\Pi_V$ denote projection to $\mathrm{SL}(V)$ invariance and the joint kernel of replacements $W\to V$ on the ordinary factors, at total $W$ degree $E$, for $V=B,D$. Use unitary tensor norms. Dual functionals detecting these projections can be taken to be $\mathrm{SL}(V)$ invariant, supported on $W$ degree $E$, and invariant on the entire module under
$$
             N_V(A):\quad v\longmapsto v+A(v)
           \quad(v\in V,\ A\in\operatorname{Hom}(V,W)),             \tag{1}
$$
with $W$ and the auxiliary factor unchanged. Indeed infinitesimal invariance annihilates the sum of the images of the adjoints of the kernel operators. This sum and the joint kernel are stable under the core group.

**Projection lemma.** Suppose $k+h$ is odd. There is a constant $C$ depending only on $r,g,e$ such that if $k\ge C(h+E+1)$, then for each $\xi\in Q_B^{\otimes k}\otimes U$ of total $W$ degree $E$,
$$
     \Pi_D (I^{\otimes k}\otimes J_0)\xi=0
            \quad\Longrightarrow\quad
     \Pi_B (1^{\otimes k}\otimes R)\xi=0 .                          \tag{2}
$$
It suffices to lift each detecting functional $f$ on $Q_B^{\otimes k}\otimes U_0$ after composition with $1\otimes R$ to a detecting functional on the target whose restriction under $I^{\otimes k}\otimes J_0$ gives this composition.

## 2. Extension for the core group

First omit (1) on both sides. We may replace $k$ by any $k'$ with $k'+h$ odd and $k'\ge C_0(h+E+1)$ for a sufficiently large constant. Treat each form separately according to its $W$ degree. The map $I$ preserves this degree, so on the target use the same components, extending by zero on others. Move the $j\le E$ positions of positive $W$ degree into the coefficient spaces $U,U_0,T_0$, extending $J_0$ by $I$ and $R$ by identity on those factors. Call these maps $J',R'$. Restrict the enlarged spaces to $W$ degree $E$. Their core degrees on the recovered and target sides are now
$$
                            r(h+j),\qquad d(h+j).
$$
The remaining $K=k'-j$ forms are pure.

It suffices to work with a list of length $l=\dim\operatorname{Sym}^r B$ independent of $K$, using polynomials of total degree $K$ in the list. Indeed powers of scalar linear forms span in each degree. A scalar linear form on an arbitrary list uses only $l$ scalar linear combinations of its members, by expanding the coefficients in a basis of the dual of $\operatorname{Sym}^r B$. Average each term with its coefficient over $\mathrm{SU}(B)$ to restore invariance, an operation commuting with formation of the combinations. The result is still a polynomial identity on the original list. After constructing the lifts we can substitute the same combinations and extract degree one in each of the $K$ original positions.

Use $F,X,H,G$ of [Theorem A](Extension.md#1-statement-of-the-extension-result). On $F$ prescribe the function by replacing the pure forms $Zq$ by $q$ and the coefficient $J'u$ by $R'u$. The injection $J'$ makes the prescription unambiguous. For compatibility with the groups, first consider the actual marker, without the twist. Under $\mathrm{GL}(B)$ the function has character $\det_B^{k'+h}$, by special linear invariance and the total degree. Scaling the new letters by $t_i$ contributes $(\prod_i t_i)^{k'+h}$ since each new letter occurs $h+j$ times in the enlarged factor. Permuting the new letters contributes the sign from their ordered pure powers. All the multipliers $Z$ are symmetric in them. Thus the prescription has character $\det_D^{k'+h}$ on $H$. Including a factor $\det_D^{-1}$ in the marker makes it $H$ invariant by oddness. On lifting to $G$, remove the twist to obtain $\mathrm{SL}(D)$ invariance.

Here is the choice of marker in the respective cases.

* When $e=0$ and $p=0$ use row 1. When $e=0$, $p=1$ and $g\ge2$ use row 2.
* When $e>0$, decompose the empty wedge by the number $p'$ of original positions entirely free of $W$ letters. These contribute, along with the new pure powers, the marker of the variant of row 1. Indeed exterior powers of a direct sum split by the two counts. There are only finitely many choices with $0\le p'\le\dim\operatorname{Sym}^e B$. The remaining factors of the wedge with positive $W$ degree are included in the other coefficient module $T$. The corresponding target summands are separated by the count $g+p'$ of pure positions.
* For $(e,g,p)=(0,1,1)$ the actual image marker is $z\wedge(B\oplus W)$ in $\bigwedge^2(D\oplus W)$. Separate the summand $z\wedge W$ by the $W$ degree on this wedge. It uses row 1 on the factor $z$ with the $W$ letter in $T$. The summand $z\wedge B$ uses row 3, treated below.

In these decompositions we may retain the remaining factors of a given total degree together. In particular all multiplicities from $W$ and the column space are permitted. The degree of $T$ on $D$ is at most $d(h+j)$, excluding the marker. In rows 1 and 2 and the variant, extend the linear prescription by an $H$-equivariant projection from the full marker subspace tensored with $T$ onto the image subspace. This is possible by reductivity. Theorem A then gives the required lift for $C_0$ sufficiently large.

## 3. Compatibility for the two-letter wedge

Use the last case of Section 2 and write $\sigma=(xz)$ for a coordinate $x$ of $B$ swapped with $z$. In the $z\wedge B$ summand the actual image of $J'$ is
$$
                          (z\wedge B)\otimes V_0
$$
for an $H$-stable subspace $V_0\subset T$. Indeed the first factor of (11) in [the main proof](Proof.md#5-the-factors-outside-the-independent-positions) is a free letter, and the choice of that letter in $B$ has no effect on the other factors of $J'$. The two choices of where the extra $z$ lies are both included in $V_0$.

For the marker $z\wedge x$, recovery on $v\in V_0$ can be computed by the following operation. Replace $z$ by $x$ in every remaining factor, including the auxiliary tensor and the $j$ additional forms. Then cancel the common factor
$$
                       G_x\prod_{\nu=1}^j x_\nu ,                  \tag{3}
$$
where $G_x$ is $G_Z$ with $z$ replaced by $x$, and $x_\nu$ belongs to its own additional form. This factor acts injectively by multiplication in the polynomial factors. After cancellation, an auxiliary $z$ has become $x$, or the extra polynomial $z$ has become $x$ in its retained column. The latter is precisely multiplication back in that column. This gives $R'$ on the preimage and works on a sum of the two contributions. The substitution on the auxiliary Schur module is the functorial map induced by $z\mapsto x$, equal to one replacement in degree one in $z$.

For $v\in V_0\cap\sigma V_0$ the operation gives the same result on $v$ and $\sigma v$, since the substitution identifies the two letters. The twisted marker is fixed by $\sigma$. Hence the compatibility required in [Section 7 of the extension proof](Extension.md#7-correcting-the-pair-condition) holds, in particular on lists with both common factors. That section and row 3 of Theorem A complete the lift without (1). This proves (2) when $E=0$, since a functional using only the pure components is automatically invariant under (1).

## 4. Reserving invariant powers on the pure list

We need a supply of target invariants to impose (1). Use a fixed list of length $l$ as in Section 2. Take homogeneous generators of positive degree for $\mathbb C[X]^G$ as an algebra with identity, omitting generators with zero restriction when forming the following list. Write $a_i$ for the retained generators, $m_i$ for their degrees and
$$
                       \delta_i(q)=a_i(Zq)
$$
for their restrictions to lists of $r$-forms. Each $a_i$ has $\mathrm{GL}(D)$ character $\det^{m_i}$ by homogeneity and special linear invariance. The degrees $m_i$ are even since $\det=-1$ is allowed in $G$. Also $\delta_i$ has $\mathrm{GL}(B)$ character $\det^{m_i}$.

The invariant ring on lists of $r$-forms for $\mathrm{SL}(B)$ is finite as a module over the restriction algebra generated by the $\delta_i$. Indeed [Section 2 of the extension proof](Extension.md#2-common-factors-at-a-closed-orbit) gives finiteness for $H$ invariants. On $F$ the connected subgroup of $H$ acts through $\mathrm{SL}(B)$ on the lists and has the same image. To see this, normalize a general $B$ matrix by an $r$th root of its determinant. The scalar on the $r$th power cancels against the product of the new-letter scalings. The remaining group of components is finite, giving the asserted finiteness by integrality.

We claim that for $E>0$ and $k\ge C_2(h+E+1)$ an $\mathrm{SL}(B)$-invariant functional as in Section 1, before requiring (1), is a sum of invariant terms divisible individually by
$$
                          \delta_i(q)^{2E},                        \tag{4}
$$
where $q$ in each term is a list of $l$ scalar combinations of the pure components of the original arguments. This is a polynomial identity on the whole list, with extraction of separate degrees postponed.

To prove the claim use again the separation of $j$ positions involving $W$ and the reduction to $l$ combinations on the others. The remaining coefficient space is a polynomial representation of $\mathrm{GL}(B)$ of degree $r(h+j)$. By Cauchy and complete reducibility we can work one irreducible at a time in degree $r(h+j)$ on $B^{\oplus r}$, using equivariant inclusions and projections. Use finite generation of the $\mathrm{SL}(B)$ invariants on the fixed list and these fixed vector arguments, choosing bihomogeneous generators. The factors using vectors contribute at most a constant times $h+j$ to list degree. The product using the pure list alone is a sum of elements of a fixed homogeneous module generating set times products of the $\delta_i$. Since $K=k-j$ and $j\le E$, increasing $C_2$ forces some $\delta_i$ to occur at least $2E$ times in each product. Pulling back to the original coefficient by polarization in the vector arguments preserves this divisibility. Substituting the scalar combinations proves the claim. Drop terms for which the substituted $\delta_i(q)$ vanishes identically.

## 5. Restoring the replacements

We give details of the two steps generalizing [the binary argument](../two-deficits/Projection.md#3-reserving-powers-while-retaining-the-substitutions). Take $f$ invariant also under (1). On the polynomial space of total degree $k$ on the list and linear in $U_0$, let $L_{ij}$ be infinitesimal precomposition by replacement of letter $i$ of $B$ by letter $j$ of $W$ on ordinary factors only. Thus $L_{ij}$ lowers the $W$ degree on functionals. Projection onto the common kernel is a polynomial in $\sum L_{ij}^* L_{ij}$ by spectral interpolation. It preserves $W$ degree and commutes with the core special unitary group, hence with $\mathrm{SL}(B)$.

Apply this projection to the identity from Section 4. It fixes $f$. On each term it costs at most $E$ powers in (4). Indeed order each operator word with the lowering operations on the right, the diagonal blocks in the middle and the raising operations on the left, using commutators in the ordinary linear Lie algebra. Each ordered term has as many lowerings as raisings. More than $E$ lowerings kill the term, and each lowering kills $\delta_i(q)$ since it uses only the pure component. The diagonal blocks preserve its principal ideal by the character property, and each raising costs at most one power by differentiation. Each resulting projected term therefore has the form
$$
                             \delta_i(q)^E f_1 .                   \tag{5}
$$
Both the term and the displayed power are invariant under $\mathrm{SL}(B)$ and (1), so the same holds for $f_1$ by cancellation. Its $W$ degree is still $E$. Its list degree $k'=k-m_i E$ satisfies $k'+h$ odd, and we can ensure $k'\ge C_0(h+E+1)$ since the $m_i$ are bounded. By polarization in the separate arguments and Sections 2 and 3, lift $f_1$ after composition with $R$ to an $\mathrm{SL}(D)$ invariant $F_1$ supported in $W$ degree $E$. This lift need not yet respect (1).

On the target make the same $l$ linear combinations, now of the full forms. Let $P=(P_\nu)$ be their pure components and $P_{\nu,1}$ their components with one $W$ letter. On $a_i(P)\ne0$ define $\Gamma:D\to W$ by
$$
 \ell(\Gamma v)=
 \frac{\displaystyle\sum_{\nu=1}^l
     (d_\nu a_i)_P\big(v\,(\operatorname{id}\otimes\ell)P_{\nu,1}\big)}
      {m_i a_i(P)}
       \qquad (v\in D,\ \ell\in W^*),                             \tag{6}
$$
where $d_\nu$ denotes differentiation in the $\nu$th argument. Differentiating the character under the rank-one operator $v\otimes\theta$ gives
$$
        \sum_\nu (d_\nu a_i)_P(v\,\partial_\theta P_\nu)
                   =m_i a_i(P)\theta(v).
$$
Under (1), $P$ stays fixed and the one-letter components after pairing with $\ell$ gain exactly $\partial_{\ell A}P_\nu$. Thus $\Gamma$ changes by addition of $A$. It is equivariant for the linear groups.

On the restricted list $P_\nu=Zq_\nu$ each $P_{\nu,1}$ is also a multiple of $Z$. Then $\Gamma(z_j)=0$ for every new letter. Indeed the torus $\Lambda$ of [the extension proof](Extension.md#2-common-factors-at-a-closed-orbit) fixes $P$. It acts on $z_j(\operatorname{id}\otimes\ell)P_{\nu,1}$ by the nontrivial character $t_j/c_0$ where $c_0$ is its scalar on $B$. The differential at $P$ kills this weight. This argument works for all the forms in the list simultaneously.

Evaluate $F_1$ after applying $N_D(-\Gamma)$ to all ordinary arguments, including those of $T_0$, leaving the auxiliary tensor unchanged. Multiply by $a_i(P)^E$. The result is polynomial since only terms introducing at most $E$ additional $W$ letters can contribute. Each entry of $\Gamma$ has list degree zero and contributes one $W$ letter. The product has the required degrees and is invariant under (1) by the addition law, and under $\mathrm{SL}(D)$ by equivariance. On restriction the substitution comes from $B\to W$, so passes through $I,J_0,R$ by [Section 5 of the main proof](Proof.md#5-the-factors-outside-the-independent-positions). Invariance of $f_1$ now gives (5) composed with $R$. This identity holds everywhere by polynomiality.

Sum the lifts and extract degree one in each original argument. All actions and restriction commute with this extraction. This supplies the desired detecting functional and proves (2). $\square$

## 6. A small failure of extension

Here is a separate finite calculation illustrating the need for a degree hypothesis. Take $r=3$, $g=1$, $E=0$, and $k+h$ odd with $h\ge1$. Let $m=(m_1,\ldots,m_u)$ have positive parts summing to $3h$. Consider the space of $\mathrm{SL}(D)$-invariant functionals on
$$
  (\operatorname{Sym}^4 D)^{\otimes k}\otimes
  \bigotimes_{\nu=1}^u\operatorname{Sym}^{m_\nu}D\otimes
  \operatorname{Sym}^{h}D .
$$
Restrict the first $k$ arguments by $q\mapsto zq$ on ternary cubics, the next $u$ by the ordinary inclusions, and the last to $z^h$. The receiving space is the space of $\mathrm{SL}(B)$-invariant functionals with the $k$ cubic arguments and the $u$ factors on $B$.

This tests the row 1 extension with one marked $z$ and another $h-1$ copies in the other coefficient. Evaluating the latter also at $z$ is legitimate since their fixed line is $H$ stable. Replacing the $h$ equal arguments by the single last factor above leaves the same restrictions by symmetrization. In particular for fixed $m,h$ the extension argument predicts surjectivity for sufficiently large $k$ of this parity.

The following are [computed ranks](brackets.txt). The first two dimensions refer to the two **functional** spaces, with the direction of the restriction going from the quartics to the cubics.

| $k$ | $h$ | $m$ | Quartics | Cubics | Rank |
|---:|---:|---|---:|---:|---:|
| 2 | 1 | (3) | 0 | 1 | 0 |
| 3 | 2 | (3,3) | 7 | 6 | 5 |
| 3 | 2 | (2,2,2) | 23 | 20 | 18 |
| 4 | 1 | (3) | 4 | 6 | 3 |
| 4 | 1 | (2,1) | 12 | 14 | 11 |
| 4 | 1 | (1,1,1) | 24 | 23 | 20 |
| 5 | 2 | (3,3) | 1100 | 225 | 225 |
| 6 | 1 | (3) | 645 | 225 | 225 |

Thus even a strict dimension advantage can coexist with failure of this particular restriction. This test is separate from the ordinary Foulkes inequality.

**Verification.** The [calculation](brackets.py) uses pure powers in each argument. In dimension $n=3,4$ the dimension is the number of semistandard tableaux of rectangular shape $((k+h)^n)$ with the specified contents by matrix Cauchy and the Schur character formula. The products of determinants on the tableau columns give a basis. They are invariant for the special linear group, and in a diagonal term order the leading monomial records the multiset in each row, determining the tableau since the rows are sorted. One may order matrix entries lexicographically by row, taking earlier columns first. This gives independence and the dimension count gives spanning.

In each quartic argument use $(u_i+t_i z)^4$ with $u_i\in B$ and extract the coefficient of $t_1\cdots t_k$, retaining the common factor $4^k$. Each four-column determinant must supply exactly one $z$ to be nonzero. Expanding at that place gives a signed three-column determinant. For $k\le4$ the program expands the resulting products over the integers with the first three old vectors set to the coordinate basis. This chart detects every identity by covariance and density. Rational elimination gives the ranks shown. In the last two cases evaluation modulo $10009$ already gives the full dimension of the receiving space. This lower bound therefore certifies the characteristic-zero rank.
