# Repeated second rows one box above adjacent width

Research draft of 30 December 2026. Work over $\mathbb C$ in stable dimension. Multiplicities are denoted by square brackets. Independent mathematical review and formal verification are pending.

**Proposed theorem.** Let $b=a+1$ with $a\ge2$. For every partition $\lambda\vdash ab$ of length exactly $a$ with $\lambda_2=b+1$,
$$
                 [S^a(S^b V)]_\lambda\le [S^b(S^a V)]_\lambda .
$$
Here $V$ can have any dimension at least $a$. The second row can be repeated arbitrarily often, and there is no extra hypothesis on the first row. [One excess box](../one-over/Proof.md), abbreviated OE, already treats a unique second row at all adjacent widths. The new issue here is the tie $\lambda_2=\lambda_3$.

At **even** $b$ an exterior multiplication lemma makes the largest marked coefficient injective. See [Even](Even.md) for the complete argument for that parity. At **odd** $b$ these variables commute. A generic skew form then has a radical line, and a second coefficient is needed. We prove that case below.

## 1. Reduction

We may take $b$ odd with $b\ge7$. The two smaller odd widths are covered in [Boundary](Boundary.md). Put
$$
 b=2s+1,\qquad q=b+1,\qquad
 c=\#\{i\ge2:\lambda_i=q\},\qquad e=\lambda_1-q.
$$
By the [two-full-column theorem](../four-slot-transfer/Four.md#1-statements), we may suppose $\lambda_a=1$. Write
$$
              \rho=(q-\lambda_a,\ldots,q-\lambda_2).
$$
Then $\rho_1=b$, $\ell(\rho)=a-1-c<a-1$, and
$$
            a+e=|\rho|\ge b,\qquad e\ge1.
$$

[Boundary](Boundary.md) proves the comparison at $e=1,2$, and for the two special labels $\rho=(b,2)$ at $b=7,9$. Exclude these cases and take $e\ge3$.

Use OE Sections A–C. In ordinary tail letters one compares the multiplicity of $\rho$ on $a$ symmetric sites of threshold one and the multiplicity of $(q,\rho)$ on $b$ symmetric sites of threshold two, each in the joint kernel of projected simultaneous derivatives. The site character is trivial because $q$ is even. Filtering the source by the least number of singleton sites gives, at $j$ singletons, an embedding of the associated piece in
$$
                       S^j V\otimes H(A_{k,2}),\qquad k=a-j,
$$
where $V$ now denotes the ordinary letters, $H$ applied to a site algebra denotes the joint derivative kernel, and the active degree on the $k$ sites is $k+e$. Indeed a projected derivative either increases the singleton count or acts as the threshold-two derivative on the remaining sites. The case $k=0$ contributes nothing at positive excess and $k=1$ contributes nothing since the degree exceeds two.

Evaluate in odd letters $E=H\oplus\mathbb C u$ where $H$ is spanned by the first $b$ letters and $u$ is the last. This transposes Schur labels. The desired change is from $\rho'$ to $\rho'+(1^q)$, a determinant twist, and the singleton marker becomes $\bigwedge^j E$. The old site algebra $\mathcal A$ is freely supercommutative on symbols for subsets of the $b$ old letters of size at least two. A symbol has parity equal to its size modulo two. Write $D_\alpha$ for contraction by a covector $\alpha$, extended as an odd derivation, with the result dropped at size below two. We use the same notation on the algebra allowing $u$.

For each $j\ge1$ it suffices to supply independent target outputs on the whole highest input space of type $\rho'$ in
$$
                      \bigwedge^j H\otimes\mathcal A_k
$$
of active degree $k+e$, with the active coefficients killed by the derivatives. Here $\mathcal A_k$ means the part on $k$ sites. No input uses $u$ because $\rho_1=b$. A graded input at $j=0$ is already supplied in the image of the derivative in the top-site variable $Z$ on the target kernel by OE Section D. We will supply the positive-$j$ terms in $\ker\partial_Z$, so rank–nullity suffices.

## 2. One and two markers

For $j=1$ use the coupled pair $T,B$ in OE Section 7, with primitive determined by
$$
                         D_\alpha g=\alpha(f_1).
$$
Here $f_1$ is the input, $\alpha$ pairs with its single marker, and $g$ has the same $k=a-1$ active sites and one more active letter. The right sides form a closed cochain because $f_1$ is killed by all active derivatives. Even when $k+e=2k$, there is no first cohomology **in the type needed**. In the ordinary complex in OE Section B any contribution to that cohomology is a subquotient of a space with a factor $\bigwedge^{k+1}V$ from the last column. Its labels have length at least $k+1$ by vertical Pieri. Our ordinary label has length $a-1-c<k+1$. Transposition and complete reducibility give a linear highest solution. Choose the section on the leading kernel as in [Small, one marker](Small.md#one-marker) and extend it linearly. With the normalization $D_\alpha T(v)=\alpha(v) B$, $D_\alpha B=0$, the output $T[f_1]-Bg$ is invariant because $B$ is even and all active coefficients of $f_1$ are invariant.

For $j=2$ use the invariant $C$ of OE Section 7 on the entire marker $\bigwedge^2 H$. Its construction there gives a map on that whole space, even though OE needs only part of it. Again multiply the template on the left of the active coefficients. Both outputs are highest of the desired type. Each has $b$ sites, and exactly one symbol containing $u$, called the marked symbol. It cannot have size greater than $q-j$, as each of the other sites of the template uses at least two letters. For the correction $Bg$ the maximum is $q-2$. No output uses $Z$.

## 3. Three or more markers

Let $3\le j\le a-2$ and $m=q-j=k+2\ge4$. We construct invariant templates on $j+1$ sites of degree $q+j$, with one determinant twist and marker $\bigwedge^j E$. After applying such a template to a marker in $\bigwedge^j H$, again one symbol is marked, of size at most $m$. We prescribe the marked coefficients at sizes $m$ and $m-1$, omitting the latter when $m=4$ or $(q,m)=(8,5),(10,5)$.

More precisely, prescribe a natural map from $\det E\otimes\bigwedge^j E$ to the profile
$$
               \bigwedge^m E\otimes S^j(\bigwedge^2 E).
$$
When the second coefficient is used, also prescribe a map to
$$
       \bigwedge^{m-1}E\otimes\bigwedge^3 E\otimes S^{j-1}(\bigwedge^2 E).
$$
In each display order the single large site first. In the second display put the triple next. Identify the large site of size $t$ with the determinant times a complementary $(q-t)$-form using
$$
                  z\longmapsto (-1)^{q-t}\iota_z(\Omega_H\wedge u^*),
$$
where $\Omega_H$ is a volume form on $H$. The determinant factors cancel. Encode the doubleton factors by a generic skew form $X$ on $E$ and the triple by a generic three-form $\chi$. Polynomial dependence of degree $j$ on $X$ for the first profile and degrees $j-1,1$ on $X,\chi$ for the second specifies the maps by polarization.

Take $A_j=(-1)^j Q^j$ and $B_j=M$ or $M+S$ as in [Higher, Section 1](Higher.md#1-mixed-exterior-notation-and-the-two-prescribed-coefficients), using the full space $E$. These are natural operations. As checked there, the old derivative of the second coefficient equals exterior multiplication of the first by the derivative covector. With the specified complement sign this is precisely cancellation at the profile $(m-1,2^j)$.

The sign twist on tensor positions from OE Section C transports these prescriptions and their compatibility to ordinary letters of highest type $(q,j)$. Indeed that shape has transpose of length $q$, so evaluation in $E$ loses none of its multiplicity spaces in the profiles or the collected derivative space. Both profile maps and the collected derivative are transported together, with the relative normalization fixed by the same tensor-position twist. In ordinary letters the shape can be tested in dimension two. By [Profiles](Profiles.md), including its small-width tests, the prescriptions lift simultaneously to the required invariant. Transpose back. When $u$ lies in the large site, the complementary form is the ordinary complement on $H$ because the displayed sign cancels the sign of contracting $u$ last. Thus the two largest marked coefficients are exactly the prescribed ones with $X,\chi$ restricted to $H$. This reads all contributions at those sizes since $m-1>3$ whenever that second size is used.

As before, multiply the templates by the active coefficients. This gives highest vectors of the desired type in the target joint kernel, without $Z$. The leading map on the old space is, up to nonzero scalar, $\bigwedge^j X^\flat$ with $X^\flat(v)=\iota_vX$. All templates for a given $j$ have the same leading map. When the second size is omitted the leading kernel is zero in the types used, as checked below. Otherwise on its kernel decompose the input as in Higher Section 2 and use the indicated choice of template for each summand, extending by the first template on any complement. That section verifies that each summand separately satisfies the derivative and highest conditions. All choices can therefore be made linearly.

## 4. Independence

Consider a linear relation among the positive-$j$ outputs. At each step assume that smaller $j$ have been removed. Read the coefficient of the largest possible marked size $q-j$ and then, if needed, $q-j-1$. Only the current family can contribute to the first, and the only other possible contribution to the second is the leading map of the next family.

For later use, we give the projection test behind these equations. Separate each monomial of active symbols of size at least three. In doubleton degree $p$ the remaining tensor is in
$$
                     \bigwedge^j H\otimes S^p(\bigwedge^2 H).
$$
For the leading exterior map a vanishing equation implies that the tensor projects to zero under every quotient $H\to U$ of dimension $b-1$. Indeed evaluate $X$ at the pullback of a generic symplectic form on $U$. The map on the projected marker is invertible and these forms are dense. The common kernel of the projections consists exactly of the types of length $b$. A highest vector of shorter length uses just the first $b-1$ letters and survives projection to them. Conversely the types of length $b$ vanish in dimension $b-1$. They are killed by the leading map since a generic skew form on $H$ comes from such a quotient.

The same test applies to the two-marker map
$$
       C(v,w)=X(v,w)X-(\iota_vX)\wedge(\iota_wX)
$$
from OE (11), up to normalization. On a symplectic quotient the contraction by the inverse symplectic pairs sends this to $(s-1)X(v,w)$. This can be checked on a Darboux basis. Thus a kernel element first has zero contraction against $X$, and then is zero by invertibility of $\bigwedge^2 X^\flat$ there.

Now [Small](Small.md) removes $j=1,2$ in that order. It uses the next marked size to detect any hidden contribution in the kernel of the leading map. In particular it checks the possible cancellation of the coupled correction against the two-marker family.

At $(q,m)=(8,5),(10,5)$ we have $k=3$ and $j=2s-3$. Only the leading map is prescribed. In the decomposition in [Higher, Section 2](Higher.md#2-splitting-the-kernel-at-the-first-profile) denote the index there called $m$ by $i$. Nonnegativity of $N_i=s+i-j$ and $d=j-2i-1$ permits only $(N_i,d)=(1,0),(0,2)$. In the first case the residual coefficient is a one-site derivative invariant, hence a doubleton. In the second case it has a two-wedge marker and no remaining sites. In both cases the representation is $\det H\otimes\bigwedge^2 H$, forcing $\rho=(b,2)$, already excluded. Thus the leading test is sufficient.

For all other $3\le j\le a-3$, [Higher](Higher.md) removes the input in the same two sizes. The argument splits the leading kernel using exterior powers of the commuting two-form. After moving one symplectic pair to zero, the inverse map on the quotient has a simple pole. Its coefficient detects the residual input, even with exterior triple symbols among the coefficients. The next family's leading map is regular in these coordinates.

The last possible size is $j=a-2=b-3$, with $k=2$. Since $e\ge3$ the active degree is strictly larger than four, hence $p\le1$. The tensor in the projection test has degree $2p+j\le b-1$, so has no constituent of length $b$. The leading equation alone removes this family. The same arguments allow any intermediate family to be absent.

All inputs in the relation vanish. Together with the zero-singleton contribution in Section 1 this proves the stated comparison. $\square$
