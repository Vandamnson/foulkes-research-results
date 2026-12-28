# Exterior insertion and the shear equations on a marked line

Research draft, 28 December 2026. Work over the complex numbers. Independent mathematical review and formal verification are pending.

## 1. The image question

Write $U_j=\operatorname{Sym}^j\mathbb C^2$, $G(j,e)=\operatorname{Sym}^e U_j$. For a partition $\nu$ of $p$ let
$$
 K^\nu_{s,c}=\bigoplus_{\substack{A+B=sc-p\\A\ge B\ge\nu_1}}
       U_{A-B}^{\oplus [s_{(A,B,\nu)}]h_s[h_c]}.
$$
Take $\nu_1=0$ for the empty tail. We use the realization by binary variables and shear invariants recalled in Section 2. It gives two different multiplications. One can multiply at every old site by a binary form of degree $d$, raising $c$ by $d$. One can also multiply in the outer symmetric algebra by $d$ pure binary sites of degree $c$, raising $s$ by $d$.

Fix
$$
        s\ge3,\qquad d,h\ge1,\qquad c=h+d,\qquad n=s+d,\qquad
        N=s+c=n+h,\qquad V=U_{N-1}.
$$
Ordinary Foulkes asks for $K^\nu_{s,c}\hookrightarrow K^\nu_{n,h}$ when $s=h=a$ and $n=c=b$. With $p$ labelled marks the two spaces lie in exterior powers of the same space $W=U_{N+p-1}$, with extra factors for the marks. This suggests inserting $d$ new exterior factors. In each new variable $x$ insert
$$
                            f(x)\prod_{\ell=1}^p[x,v_\ell],
                     \qquad f\in V ,
$$
where $[x,v]$ is the binary determinant and $v_\ell$ is the $\ell$th mark. Exterior multiplication gives a linear map $D_d$ on $\bigwedge^d V\otimes K^\nu_{s,c}$ into the ambient space at $n$ sites. We write
$$
       \mathcal B_d^\nu=G(h,d)\cdot K^\nu_{s,h}\subseteq K^\nu_{n,h}
$$
for the span of products in the outer symmetric algebra. This definition takes the image of multiplication, allowing relations.

**Theorem 1.** The following equality holds whenever $d=1$, or $\ell(\nu)=s-2$, or $\nu_1\le2$.
$$
        \boxed{\quad\operatorname{im}D_d\ \cap\ K^\nu_{n,h}
                                =\mathcal B_d^\nu .\quad}                         \tag{1}
$$
For arbitrary $d,\nu$ the same equality holds with $D_d$ restricted to inputs satisfying the separate divisibilities (4) below. On this restriction the whole image lies in the target.

There are two further results.

* For a two-column tail, Section 5 splits the entire shear kernel over $\operatorname{Sym} U_h$ as free summands and a specified syzygy in the Koszul resolution of the ground field. The splitting explains the [single extra hook in the character](../even-gap-transfer/Proof.md#5-a-single-hook-beyond-the-area). Its behavior under multiplication of binary forms gives the step of (1) where exactly $s$ letters are marked.
* At the ordinary parameters, a symplectic or spinor operator gives an injection on the ambient spaces, with a common spinor factor in the odd case. For $p\ge2$ its image on the source meets the target only in zero, by Theorem 3. This also holds for $p=1$ in the symplectic case.

In particular, allowing all exterior coefficients and taking the intersection, or applying the ambient injection without a correction, can miss ordinary multiplicities. For example let $s=h=a$ be odd and $b=a+1$. The source contains the rectangle $(b^a)$ by the symmetric polynomial $\det^b$ on $a$ sites. With $\nu=(b^{a-2})$ the square $K^\nu_{a,a}$ vanishes since $a b>a^2$ is the minimum diagram size. Thus (1) gives zero on this tail. The test after orthogonal projection in Section 7 is a different question. The unrestricted ordinary comparison remains open here.

## 2. An insertion formula

Use $s$ sites with binary variables $x_i$ and transverse variables $z_{i\ell}$ for $1\le\ell\le p$. Require degree $c$ at each site, symmetry in the sites and degree one in each label. Take the invariants under
$$
                     z_{i\ell}\longmapsto z_{i\ell}+L_\ell(x_i)
$$
for all linear forms $L_\ell$, and call the resulting space $K_{s,c,p}$. Its $[\nu]$-multiplicity space for the label permutations is $K^\nu_{s,c}$. Indeed the shear invariants in an irreducible polynomial module form the Levi representation of the same highest weight for the two binary and the remaining transverse rows. Taking the multilinear part in the latter rows gives the Specht factor. Equivalently one can extract the transverse Schur type $\nu$ in ordinary polynomial variables. All arguments using the labels commute with the label permutations.

An assignment $\phi$ sends each label to a site. Denote the coefficient of $\prod_\ell z_{\phi(\ell),\ell}$ by $g_\phi$. It has binary degree $c-|\phi^{-1}(i)|$ at site $i$. Set
$$
       \Delta_s(X)=\prod_{i<j}[x_i,x_j],\qquad
       A_i(X)=\prod_{j\ne i}[x_i,x_j] .
$$
We use the [interpolation lemma on a marked line](../marked-line/Marked-line.md#2-interpolation-with-labelled-marks), including the extra factor $\Delta_s$ for alternating coordinates. In these coordinates the ambient space is
$$
       \mathcal E_s=\bigwedge^s W\otimes U_{s-3}^{\otimes p}.
$$
An element $F$ is in the shear kernel precisely when all the rational functions
$$
           g_\phi(X)=\frac{F(X;x_{\phi(1)},\ldots,x_{\phi(p)})}
                           {\Delta_s(X)\prod_\ell A_{\phi(\ell)}(X)}            \tag{2}
$$
are polynomial. Indeed Lagrange interpolation gives the shear equations $\sum_i x_i g_{\ldots i\ldots}=0$, and interpolation at the distinct $x_i$ is injective. The converse and the construction from shear invariants are proved in the linked lemma. In particular a necessary condition is order at least $|T|+1$ whenever two sites and a set $T$ of marks coincide, including order one from alternation.

Write the auxiliary variables as $R=(r_1,\ldots,r_d)$ and set
$$
            B_R(x)=\prod_{j=1}^d[x,r_j],\qquad M=N-d=s+h.
$$
Dividing the auxiliary alternating polynomial by $\Delta_d(R)$ identifies $\bigwedge^d V$ with $G(M,d)$. An input is now a family of shear invariants with coefficients $g_\phi(X;R)$ symmetric in the auxiliary variables of degree $M$ in each. In the following sums, variables in a subset are listed in their original order and indices of assignments are relabelled accordingly.

**Lemma 1.** The coefficients (2) of the output at $n$ sites are, up to a common nonzero scalar,
$$
   \sum_{\substack{J\subset[n],\ |J|=d\\ J\cap\operatorname{im}\phi=\varnothing}}
        \frac{g_\phi(X_{\bar J};X_J)}
        {\displaystyle\prod_{i\notin J,\ j\in J}[x_i,x_j]}.                   \tag{3}
$$

Indeed exterior multiplication alternates over the choices $J$. Each inserted factor vanishes if a label is assigned to its site. Otherwise the extra brackets with the marks cancel the extra factors of $A_{\phi(\ell)}$. Dividing the two Vandermondes by the full one gives the denominator, with the shuffle sign cancelled. The mark degrees have increased from $s-3$ to $n-3$. This proves the formula.

We call a site occupied if a label is assigned to it. Consider the separate conditions on the input
$$
                  \prod_{i\in\operatorname{im}\phi} B_R(x_i)
                       \ \mid\ g_\phi(X;R) \qquad\text{for every }\phi.        \tag{4}
$$
Each occupied site occurs once, even if it has several labels. When $d=1$ these conditions are necessary for a polynomial output. At a collision of the inserted site with one occupied site just one term of (3) can have the corresponding pole. Its numerator must vanish there. Distinct brackets are relatively prime. For several insertions this argument alone leaves the possibility of cancellation between subsets.

## 3. Resolving the separate divisibilities

Allow for the moment an arbitrary auxiliary degree $M\ge s$. On the projective space $\mathbb P^d$ of binary forms $B$ of degree $d$ up to scalar, the symmetric coefficients of degree $M$ at the roots are sections of $\mathcal O(M)$. This follows by binary factorization and equality of dimensions $\binom{M+d}d$. Define the rank $d$ bundle $Q$ by
$$
   0\longrightarrow U_h\otimes\mathcal O(-1)
   \xrightarrow{\ B\ } U_c\otimes\mathcal O
   \longrightarrow Q\longrightarrow0 .
$$
With $Z$ the transverse letters and $S_j=\operatorname{Sym}^j(\mathbb C^2\oplus Z)$ the single-site polynomials, consider the subbundle with fibers
$$
                         U_c+B S_h\ \subseteq\ S_c .
$$
It is the direct sum of $U_c$ and the multiples by $B$ on the positive transverse degrees. Condition (4) says that the symmetric $s$-site family lies in the symmetric power of this bundle. To see both directions one can first use distinct roots. A polynomial family satisfying the fiber condition there satisfies it everywhere since the quotient bundle is locally free. Conversely the fiber condition gives every bracket divisor in (4) on a dense open part of that divisor.

The subbundle is an extension of $Q$ by $S_h\otimes\mathcal O(-1)$. Local lifts of $Q$ can be chosen in the pure binary subspace, so the extension splits locally as shear representations. Thus taking shear invariants, transverse type and the twist by $\mathcal O(M)$ gives a filtration with pieces
$$
             K^\nu_{s-k,h}\ \otimes\
             \mathcal O(M-s+k)\otimes\operatorname{Sym}^k Q,
                    \qquad 0\le k\le s .                                     \tag{5}
$$
Here the filtration at $k$ allows up to $k$ quotient slots. At zero sites the constant representation occurs only for the empty tail.

In the twisted resolution of the last two factors of (5), the term at position $-j$ is
$$
       \bigwedge^j U_h\otimes G(c,k-j)\otimes\mathcal O(M-s+k-j),
                            \qquad 0\le j\le k .
$$
This is the degree $k$ strand of the Koszul resolution for a subbundle, exact by local splitting. All twists are nonnegative. By [cohomology of projective space](https://stacks.math.columbia.edu/tag/01XS), higher cohomology vanishes and global sections of the term at zero map onto the desired sections. This follows also by breaking the resolution into short exact sequences, starting at its left end. The same vanishing then holds along the filtration. In particular (4) has character
$$
       \sum_{k=0}^s K^\nu_{s-k,h}
       \sum_{j=0}^k(-1)^j\bigwedge^j U_h\ G(c,k-j)\ G(d,M-s+k-j).              \tag{6}
$$
For $d=1$ the quotient $Q$ is $\mathcal O(c)$, as is seen by evaluation at the single root. At $M=s+h$ the inner character reduces to $U_{h+k(c+1)}$.

There are explicit lifts spanning all these sections. Choose $k$ pure sites $I$ and symmetrize
$$
                H(X_I;R)\,L(X_{\bar I},z_{\bar I})
                             \prod_{i\notin I} B_R(x_i),                      \tag{7}
$$
where $H$ is symmetric separately of degrees $c$ and $M-s+k$ in the two sets of slots and $L\in K^\nu_{s-k,h}$. Their leading pieces span by the resolution and descending along the filtration proves the assertion.

Return to $M=s+h$. In (3) applied to (7), all cross factors involving a site of $L$ cancel. The remaining sum on $k+d$ pure variables divides the alternating shuffle of $H\Delta_k\Delta_d$ by $\Delta_{k+d}$. This is symmetric polynomial of degree $h$ at each pure variable. Keeping $k$ of these pure factors with $L$ shows that the result belongs to $\mathcal B_d^\nu$. Conversely $k=0$ produces all of $\mathcal B_d^\nu$. This proves the restricted statement and the case $d=1$ of Theorem 1.

## 4. Tails of full height

Suppose $\ell(\nu)=s-2$ and $p\ge s$. At fixed general $X$ let
$$
           H_X=\ker\big(\mathbb C^s\longrightarrow\mathbb C^2,\quad
                                        e_i\longmapsto x_i\big).
$$
By the shear equations the coefficients form a tensor in $H_X^{\otimes p}$. Any $s-2$ different coordinate functionals restricted to $H_X$ are a basis, since the two omitted binary vectors are independent.

On the $[\nu]$-part this tensor is detected by assignments using **all** $s$ sites. Indeed if all such entries vanish they vanish after every permutation of labels. Apply a column antisymmetrizer with the first column of height $s-2$. In two slots outside it, distinct coordinate choices suffice to test the tensor, since after one choice the remaining functionals still span. For each such choice evaluate the first column on the other $s-2$ coordinates. This evaluates an alternating tensor on a basis, and these assignments use all sites. Thus each such antisymmetrization is zero. Their common kernel on the type is zero, by the Young symmetrizer construction.

For a full assignment there is exactly one possible inserted set in (3). Polynomiality forces divisibility by every cross bracket. At a generic point of any one cross divisor the old variables $X$ are still general. Applying the preceding detection there gives the same divisibility on *all* entries, even for sites left unoccupied. This implies (4). Also, on this type $D_d$ is injective on its entire domain, by detection before specializing to a divisor. If $p<s$ the tail has width at most two and the next two sections apply.

## 5. The shear kernel as a graded module

For fixed $h\ge1$ put $T=\operatorname{Sym} U_h$ and let $T_+$ be its positive-degree ideal. Grade by site count. Consider a tail with exactly two columns of heights $m\ge l\ge1$, so $p=m+l$. Set $H=U_{m-l}$. Let $P^\nu_{q,h}$ be the image of $K^\nu_{q,h}$ on keeping only the terms with all sites occupied. Define
$$
     \mathcal K_h^\nu=\bigoplus_{q\ge0}K^\nu_{q,h},\qquad
     F_j=T(-j)\otimes\bigwedge^j U_h,\qquad
     Z_p=\ker(F_p\longrightarrow F_{p-1})
$$
using the ordinary Koszul differentials on the generators of $T$. A shift $T(-j)$ starts at degree $j$.

**Theorem 2.** Equivariantly for the binary group there is a graded $T$-module isomorphism
$$
          \mathcal K_h^\nu\simeq
           \bigoplus_{q\le p} T(-q)\otimes P^\nu_{q,h}
                      \ \oplus\ (H\otimes Z_p).                               \tag{8}
$$
One can choose the free summands by lifting the indicated fully occupied spaces. The component of occupancy $p$ detects the last summand independently of the lifts of $P^\nu_{p,h}$. More precisely, if $L_h$ is the degree $p$ fully occupied space *before* the shear equations, of transverse type $\nu$, there is an exact sequence
$$
        0\longrightarrow P^\nu_{p,h}\longrightarrow L_h
                  \xrightarrow{\ \theta_h\ } H\otimes\bigwedge^p U_h
                     \longrightarrow0.                                      \tag{9}
$$
For multiplication of every site by a nonzero binary form $B$ of degree $d$, the map in (9) on the right is $1_H\otimes\bigwedge^p(B\cdot)$ from degree $h$ to degree $h+d$. In particular this map is injective. The splitting in (8) need not be natural.

**Proof.** Use the cochain complex $C_h^\bullet$ of the abelian shear Lie algebra on $\operatorname{Sym}(S_h)$, taking the transverse type $\nu$. Its differential is $T$-linear. Each term is graded free over $T$, by separating the pure generators. In cochain position $i$ each exterior symbol uses one transverse degree, leaving $p-i$ in the site variables. Thus its generators are in site counts at most $p-i$. There are no terms above $p$.

We claim the only positive cohomology is $H$ in position $p$ at site count zero. In positive site count use [Kostant's theorem in Kapranov and Pimenov, Theorem 1.3.6](https://arxiv.org/pdf/1504.00339#page=13). For a constituent $\gamma$ of the outer symmetric power the Levi entries are $\gamma_{w(i)}+i-w(i)$ for a shuffle increasing separately in the first two and the remaining positions. A positive length shuffle has $w(3)=1$ or $2$. Since the first transverse entry equals two, the first option implies $\gamma_1=0$, impossible in positive degree. The second implies $\gamma_2=1$, a nontrivial hook. Such a hook never occurs. Indeed in the multilinear Schur–Weyl model on $k$ blocks of size $h$, the hook with leg $r>0$ is the $r$th exterior power of the standard representation of $\mathfrak S_{kh}$. Under the independent permutations inside blocks the standard space splits into the sum-zero block constants and the individual standard spaces. No positive exterior power of an individual standard space has invariants. The remaining exterior power of the block constants is the positive exterior power of the standard space of $\mathfrak S_k$, again with zero invariants. This proves the exclusion, including blocks of size one. At site count zero the cochains are the exterior algebra of the dual shear algebra with zero differential. Exterior Cauchy puts type $\nu$ in position $p$ with binary factor $H$. This proves the claim.

Read $C_h^{p-j}$ as a chain complex with position $j$ and augmentation to $H\otimes T/T_+$. It is exact through position $p-1$. Splitting off contractible pairs of graded free summands leaves
$$
        H\otimes F_p\longrightarrow\cdots\longrightarrow
                H\otimes F_0,
$$
and a free summand at position $p$ with zero differential. To verify this, split off each nonzero scalar block of a differential using homogeneous bases, choosing binary equivariant complements. A block which is the identity can be isolated by row and column operations and has zero incoming and outgoing composites. After this process all differentials vanish modulo $T_+$. At each position before the last, exactness now gives a minimal free cover of the preceding kernel, starting with the augmentation. Induction identifies these successive covers with the Koszul resolution through $p-1$. At position $p$ choose lifts of the minimal generators of the preceding kernel. The additional free generators can be changed by combinations of these lifts to have zero differential. The argument also works when the Koszul resolution ends earlier.

At position $p$ reduction modulo $T_+$ in the original cochains keeps exactly the fully occupied terms. The classes of the extra free generators are independent in that reduction. The Koszul cycles in $F_p$ have zero reduction since they come from $F_{p+1}$. This gives (8). At site count $p$ the reduction of the full term is $L_h$. It has zero reduced differential because the next term has generators only through $p-1$. There are no incoming differentials at the last term. The quotient by the extra cycles is precisely
$$
      \operatorname{Tor}^{T}_p(H\otimes T/T_+,\,T/T_+)
                      =H\otimes\bigwedge^p U_h .
$$
Intrinsically one can continue the partial free resolution by taking a free cover of its last kernel and resolving further. Its new boundaries after reduction are exactly the reductions of that kernel. This proves (9). In particular if a cycle of site count $n$ is projected to occupancy $p$, applying $1_{T_{n-p}}\otimes\theta_h$ gives its $H\otimes Z_p$ component inside $H\otimes F_p$, with the identification above. Components of occupancy below $p$ cannot contribute, since they come with at least $n-p+1$ pure factors.

There is an explicit comparison map and hence an explicit $\theta_h$. Write $x_0,x_1$ for the binary letters and $\epsilon_{\ell,u}$ for the exterior symbol of the shear replacing $z_\ell$ by $x_u$. In a product of site generators leave pure factors in $T$, send a generator of transverse degree at least two to zero and send a singleton to
$$
              f(x)z_\ell\ \longmapsto\
                \sum_{u=0}^1 (x_u f)_{\rm ext}\otimes\epsilon_{\ell,u}
                       \quad\text{in } U_h\otimes\mathfrak u^* .              \tag{10}
$$
Multiply using exterior products separately in the two factors, with no sign between the factors. Append the original cochain symbols on the right in the second exterior algebra. Thus the singletons commute, and on $C_h^i$ the map takes values in $F_{p-i}\otimes H$ after transverse extraction, by exterior Cauchy on $\bigwedge^p\mathfrak u^*$. Here $\mathfrak u$ denotes the shear Lie algebra.

This is a chain map. For the $j$th singleton the sign $(-1)^{j-1}$ in the Koszul differential is exactly the sign of moving its symbol to the left of the other singleton symbols. On a doubleton, differentiation leaves a singleton. The two choices of the differentiated letter cancel after (10) because $x_u x_v f$ is symmetric in $u,v$ and the two exterior symbols anticommute. Higher transverse degrees give zero on both sides. At the augmentation the map is the identity on $H$, so the map after reduction at the last term induces precisely the Tor identification above. Indeed one can extend the source to a free resolution and lift the map further by exactness of the Koszul complex. Two lifts of the identity agree on homology after reduction, by successively lifting their difference to a chain homotopy. Formula (10) commutes with multiplication by $B$ on each site, giving the asserted naturality. $\square$

## 6. The intersection for at most two columns

For an empty tail every target product is pure. For a single column of height $m$, the shear kernel at $n$ is spanned by symmetrizations of one minor of height $m+2$ times binary polynomials. Indeed in the flag minor construction of highest vectors there is just one column using rows beyond the second, and binary translates span the Levi module. Separating the remaining sites shows generation over $T$ from $m+2$ sites. If $m+2>s$ the source and $\mathcal B_d^\nu$ both vanish. Otherwise all of the target is $\mathcal B_d^\nu$.

Now take two columns. Equation (3) shows that any polynomial output has occupancy at most $s$. In the free summands of (8), a nonzero coefficient of largest generator degree $q$ gives nonzero occupancy $q$, since those generators reduce independently. The Koszul summand, generated in degree $p+1$ if nonzero, is detected independently at occupancy $p$ by (9).

If $s<p$, occupancy at most $s$ therefore allows only the free summands with $q\le s$. Their degree $n$ part is obtained by multiplying degree $s$ by $T_d$. If $s>p$, (8) is generated by degree $s$ or earlier, so again (1) holds.

It remains to take $s=p$. Here every fully occupied assignment has one label at each old site, so there is just one term in (3) for this assignment in the output with a specified set of $d$ pure sites. Denote its polynomial coefficient, keeping the label and site symmetries, by $Y(X;R)$. It is the occupancy $p$ part of the output, with the pure factors evaluated at the auxiliary sites. By (3),
$$
              \left(\prod_{i=1}^p B_R(x_i)\right)Y(X;R)
                             \in P^\nu_{p,c}
$$
for each general $R$. It is the fully occupied part of the input evaluated there, up to a nonzero normalization. We have $Y(\,\cdot\,;R)\in L_h$. Apply (9) and naturality for this fixed $B_R$. Injectivity on the right gives $Y(\,\cdot\,;R)\in P^\nu_{p,h}$. As $R$ varies, this places the whole component in $T_d\otimes P^\nu_{p,h}$. Its Koszul component vanishes. All remaining free generators have degree at most $s$. This proves the required containment. The reverse containment is Section 3. Theorem 1 follows. $\square$

## 7. The ambient raising operator

Specialize to $s=h=a$, $c=n=b>a$. Use the full labelled spaces. When $N=a+b$ is even take the invariant symplectic bivector $\omega$ on $V$, with polynomial kernel $[x,y]^{N-1}$. At fixed marks $v$ denote the insertion of a single factor by $M_v:V\to W$ as in Section 1. Our operator is
$$
        \mathcal T=\big((\bigwedge^2 M_v)\omega\wedge\,\big)^{d/2}.
$$
When $N$ is odd the invariant pairing on $V$ is symmetric. Tensor both spaces with its spinor module $S$ and use
$$
        \mathcal T=\left(\sum_i M_v(e_i)\wedge\,\otimes\gamma(e_i)\right)^d
$$
for an orthonormal basis and Clifford generators satisfying $\gamma(u)\gamma(w)+\gamma(w)\gamma(u)=2(u,w)$. In the even case read $S$ as the trivial one-dimensional module. Both operators preserve the binary and label actions and have the required degrees in the marks.

**Theorem 3.** The ambient map $\mathcal T:\mathcal E_a\otimes S\to\mathcal E_b\otimes S$ is injective. If $p\ge2$, or if $p=1$ and $N$ is even, then
$$
          \mathcal T(K_{a,b,p}\otimes S)\ \cap\ (K_{b,a,p}\otimes S)=0.
$$

**Proof.** At fixed general marks $M_v$ is injective. Choose any complement to its image. On the exterior algebra of its image the symplectic operator of degree two has the Lefschetz strings, and the Clifford operator of degree one has the [commuting strings proved here](../spinor-transfer/Proof.md#2-a-commuting-action). In dimension $D$ a power raising degree $k$ to degree $k+u$ is injective when $2k+u\le D$. In the symplectic case this follows by using wedge by the bivector and contraction by its inverse in a symplectic basis, with commutator $D/2-k$ up to sign. In the Clifford case the commutator is $D-2k$. The proof works on any Clifford module and on restriction to a nondegenerate subspace. Each exterior degree in the complement merely decreases $k$. Since $2a+d=N$, this proves ambient injectivity.

Hold the marks fixed and distinct in an affine chart. Write $E_i,J_i$ for contractions in the exterior algebra of $W$ by evaluation at $v_i$ and by first derivative there. For an input $F$ in the shear kernel,
$$
                                  J_i E_i F=0                                \tag{11}
$$
by the order-two test at two coinciding sites and one mark. Suppose that $\mathcal T F$ belongs to the target shear kernel. Choose distinct $i,j$ and put $\xi=E_i E_j F$. Since all inserted factors are killed by $E_i,E_j$, both $\xi$ and $\mathcal T\xi$ are killed by $J_i,J_j$.

On $M_v V$ those two derivatives are nonzero multiples of evaluations on $V$ at $v_i,v_j$. Their dual vectors span a nondegenerate two-plane $P$ for the relevant form. The diagonal pairings vanish and the cross pairing is a nonzero multiple of $[v_i,v_j]^{N-1}$. Write
$$
                W=M_v P\oplus M_v P^\perp\oplus C
$$
choosing $C$ killed by both derivatives, possible by the nonsingular pairing on $P$. Thus $\xi$ and $\mathcal T\xi$ have degree zero in $M_v P$. The basic raising operator splits into commuting pieces $L_P,L_0$ on the plane and on its orthogonal complement. For Clifford generators there are two cancelling anticommutations.

In the even case the plane-degree two component of $\mathcal T\xi$ is
$(d/2)L_P L_0^{d/2-1}\xi$.
In the odd case its plane-degree one component is $d L_P L_0^{d-1}\xi$. On plane-degree zero $L_P$ is injective in both cases, since even one Clifford generator of norm one is invertible. The powers of $L_0$ are injective by the strings in dimension $N-2$, with input degree at most $a-2$ and raise at most $d$. Hence $\xi=0$.

This holds for each pair. By (2) every assignment using two or more sites has zero coefficient. For $p\ge2$ hold $p-1$ labels fixed at one site. The shear equation in the remaining label now kills the constant assignment as well. Thus $F=0$.

For one mark and even $N$ write $E,J,v$ without subscripts. Contract the symplectic bivector in the raising operator by $J$. Up to scalar the result is $w_v(x)=[x,v]^N$, by differentiating the factor at the inserted site. Using (11) in $JE\mathcal T F=0$ and then injectivity of the remaining $d/2-1$ powers in degree $a$ gives
$$
                                 w_v\wedge EF=0 .
$$
Each of the $a-1$ slots of $EF$ is divisible by $[x,v]^2$, by alternation and (11). Dividing them out leaves a polynomial $\psi(v)$ of degree $N+a-3-2(a-1)=b-1$ valued in $\bigwedge^{a-1} U_{N-2}$ and killed by wedge with $[x,v]^{N-2}$.

On the projective line let $Q'$ be the quotient of $U_{N-2}\otimes\mathcal O$ by the line $\mathcal O(2-N)$ spanned by this vector. We have $Q'\simeq\mathcal O(1)^{\oplus(N-2)}$ since the dual kernel of evaluation consists of multiples of the vanishing linear form. The section $\psi$ belongs to
$$
                   \mathcal O(b-1+2-N)\otimes\bigwedge^{a-2} Q',
$$
a sum of copies of $\mathcal O(-1)$. Thus $EF=0$, and (2) gives $F=0$. $\square$

For even $N$ one can still pair the raised vectors against the genuine target using the invariant compact Hermitian product of the ambient exterior and symmetric powers. This is the same rank question as orthogonally projecting onto the target. In the [finite calculations](pairing.txt) both the map to the forbidden monomials on highest vectors and the pairing with the target have full column rank. There is no contradiction. A subspace disjoint from the target can project injectively to it. An all-degree proof for the projection would require a further argument.
