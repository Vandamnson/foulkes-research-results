# A numerical improvement at even widths in the ordinary Foulkes comparison

Research draft of 27 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. This argument and the earlier project drafts on which it relies await independent mathematical review and formal verification.

## 1. Results

For $1\le a<b$ and $\lambda\vdash ab$ set
$$
           S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
     \qquad M=\sum_i(\lambda_i-b)_+,\qquad q=b-a,\quad d=q+1.
$$
By Pieri we may assume length at most $a$. Pad by zeros, and put $e=\lambda_a$ and $g=\sum_{i<a}(b-\lambda_i)_+$ so $M=b-e+g$.

**Theorem 1.** For every $\epsilon>0$, uniformly in $a$, for all sufficiently large **even** $b$ we have
$$
             \boxed{\quad M\le(94/75-\epsilon)b
                                \quad\Longrightarrow\quad S\le T .\quad}        \tag{1}
$$

**Theorem 2.** Take $b$ even and $U=\lceil8M^{2/3}\rceil$. A sufficient condition with no additional cutoff is
$$
             \boxed{\quad b\ge (75/19)g+256d^2U+13q
                                 \quad\Longrightarrow\quad S\le T .\quad}       \tag{2}
$$

The coefficient in (1) is $5/4+1/300$. At odd widths see the [fixed-gap result](../beyond-quarter/Proof.md) and the [all-gap estimate](../pencil-lift/Proof.md). This leaves the unrestricted conjecture open in this work.

For (1) we may take $e<13q$ by [disjoint transfer](../disjoint-transfer/Surplus.md). For $q<b^{1/8}$ we have $g\le(19/75-\epsilon)b+13q$ and $d^2U=O(b^{11/12})$, giving (2) eventually. For larger gaps the [interpolation and stabilization argument](../even-quarter/Proof.md#passage-to-all-gaps) applies unchanged. It only uses $M\le2b$ in that range. Equality handles $a=b$.

The previous [even-width draft](../even-quarter/Proof.md) used two constructions according to the number of short rows. We now also use the number of occupied sites in a profile. In the first construction, after a pivot change we apply the bottom-degree estimate **again** to the newly unused columns. In the second construction we retain the actual number of occupied sites when estimating the cost of a restriction. We need four copies in each construction since we take a maximum of the two lower bounds for the target.

## 2. The division by profile

Assume (2), $q\ge2$ by the [adjacent comparison](../column-derivatives/Proof.md), and $e<13q$ by disjoint transfer. In particular $M>0$. Indeed $M=0$ would force $e=b$ and (2) excludes $e<13q$ in that case. Write
$$
            Z_0=256d^2U,\qquad M>(94/19)g+Z_0 .
$$
In particular $M/U>256d^2$ and $M^{1/3}>2048d^2$. Let $\alpha$ record positive excesses from $b$ and $\beta=(b-e,\gamma)$ the positive deficits in decreasing order. Write $l=\ell(\gamma)$, so $|\gamma|=g$ and $\gamma_1\le g-l+1$, using zero for an absent part.

Use the [profile bound](../even-quarter/Proof.md#2-the-profile-estimate). A small profile $\rho$ is a partition of $M$ into $k$ parts in $[2,U-1]$. Count the joint highest multiplicity $H(\rho)$ of $\beta,\alpha$ in products of one-site generators $\operatorname{Sym}^{t_i}Y\otimes\operatorname{Sym}^{t_i}X$ for its parts $t_i$, symmetrizing sites of equal degree. The spaces $Y,X$ have dimensions $1+l,\ell(\alpha)$. Then
$$
          S\le2\sum_{\rho\ \mathrm{small}} H(\rho),\qquad
                    M/U<k\le M/2,\qquad E=M-2k\ge0 .                           \tag{3}
$$
This uses the source restriction and splitting the largest part in [the counting lemma](../missing-columns/Proof.md#5-counting-all-splits-at-once), independent of (2).

Set $B_0=75g/19$. Divide these profiles into two classes. The first satisfies
$$
                     5g+10l+E\le3B_0.                                         \tag{4}
$$
In particular $l\le13g/19$. For each profile in the second class,
$$
                           6g-3l-E\le B_0 .                                    \tag{5}
$$
Indeed this follows directly for $l\ge13g/19$. At smaller $l$ use $E>3B_0-5g-10l$, so the left side is less than $11g+7l-3B_0\le B_0$. The balance occurs at $l=13g/19$ and $E=0$.

Write $H_1,H_2$ for the respective sums of $H(\rho)$. We prove $T\ge4H_1$ and separately $T\ge4H_2$. Their maximum dominates $2(H_1+H_2)$. This needs no independence between constructions.

## 3. Two uses of the unused columns

Use the [mixed matrix model](../rectangle-window/Comparison.md#2-matrix-and-polynomial-models) of the target. Write $C$ for the positive array consisting of $q$ rows $A$ and then the rows $Y$, and $X$ for the negative array. There are $b$ columns, with degree in $C$ minus degree in $X$ equal to $q$ at every column, and $p=d+l$ rows in $C$. In particular its top $d$ rows include the first $Y$ row. We use symmetric columns, highest labels $(b^q,\beta),\alpha$, and the quotient by $CX^{\mathsf T}=0$.

**Claim.** Restriction to these equations is injective on polynomials of these site differences with total bottom $l$ row degree $g$ supported on negative profiles of the first class. Column and highest symmetries are unnecessary for this claim.

Suppose such a nonzero polynomial $F$ vanishes. Work over the rational function field in $C$. Use the [first nonzero restricted derivative](../missing-columns/Proof.md#3-what-a-missing-column-costs) of order $j\ge1$ in $X$. Its full $j$-linear differential on the incidence space vanishes on a tangent argument since the derivatives of order $j-1$ vanish identically there. Thus the derivative can be chosen entirely on any $p$ pivot columns $P$. Eliminate those columns by
$$
                   X_P^{\mathsf T}=-C_P^{-1}C_{P^c}X_{P^c}^{\mathsf T}.
$$
Among all these choices take a free $X$ monomial with nonzero coefficient maximizing the number $z$ of unused free columns.

### Bottom degree for any choice of pivots

For **any** such choice with $z_*$ unused columns the coefficient has bottom degree at least $(z_*-d)_+$ on these columns in every term, and $z_*\le p-1$. Recall the argument. Keep the first $j-1$ differentiations, and take the gradient in the row of the last one. The coefficient of the free monomial in this gradient is a nonzero vector $C^{\mathsf T}R$, since the gradient annihilates tangents. On an unused free column the corresponding entry vanishes since there were no singleton negative degrees and the earlier derivatives were on pivots. Thus $R$ annihilates all $z_*$ columns. This proves the size bound.

The entries of $R$ have only pivot denominators by solving from the pivot entries. If $z_*>d$, make column operations depending only on the top $d$ rows on the unused columns to reduce those top entries to $(I_d,0)$. This preserves total degree in the bottom entries of the unused columns. The last $l$ entries of $R$ annihilate each of $z_*-d$ independent variable columns. A part of degree zero in one such column would give the entire linear part of the pairing, so must vanish. This forces at least $z_*-d$ bottom factors. The first $d$ equations express the other entries without lowering this degree. Multiplication by a pivot column gives the asserted coefficient bound.

### Changing pivots and retaining both degrees

The chosen free monomial has degree $M-j$ and support $b-p-z$, so at most $g-e+2p-2$ free columns have degree at least two. There are at least $l$ of degree zero or one since $b\ge g+4l+3d$ by (2) and $l\le13g/19$. Choose $l$ such columns $J$, including $\min(z,l)$ unused columns.

Scale the top $d$ entries of each column in $C_J$ by a parameter $t$. The coefficient of the chosen monomial has order at zero at most
$$
          v_0=ql+l-\min(z,l)-(\min(z,l)-d)_+
                                 \le ql+l-2z+3d .                              \tag{6}
$$
Indeed each free column has $C$ degree $q$ plus its free $X$ degree, since each eliminated letter supplies a matching pair. Apply the bottom-degree argument to the unused columns in $J$ alone, ignoring the other unused columns. The final estimate uses $z\le l+d-1$. Distinct terms in the original entries remain distinguishable under the scaling.

Change to pivots $P'=J\cup P_0$ for any $d$ columns $P_0$ of $P$. Both pivot matrices are invertible at $t=0$, the new matrix by its diagonal blocks. The free coordinate change and the change of normal derivatives modulo tangents are regular there by the two inverse matrices. Thus for some derivative entirely in $P'$ a new free monomial has coefficient of order at most $v_0$. Otherwise regular linear combination and substitution would give larger order for the old coefficient. Call the new number of unused columns $z'\le z$. The inequality holds by global maximality, since a nonzero scaled coefficient also comes from a nonzero generic coefficient.

Apply the bottom-degree argument now on the $z'$ newly unused free columns, meaning the unused set for $P'$. The coefficient has degree at least $(z'-d)_+$ in their bottom entries, including in its first nonzero power of $t$. Indeed the scaling acts only on the new pivot columns and the pivot denominators are invertible at zero. Pick a monomial in those bottom entries in that power, with nonzero coefficient. Trace a contributing term back to an original monomial of $F$.

**Both bounds hold on this same original monomial.** Its degree in the top rows of $C_J$ is at most $v_0$ by regularity. All the indicated bottom entries on the unused free columns must have come from the original monomial. Pivot inverses involve no free columns, and a free $C_i$ from substituting an eliminated letter comes with a free $X_i$, impossible on an unused column. Since the unused free columns are disjoint from $J$, at most $g-(z'-d)_+$ bottom factors of the original monomial can be on $J$.

Write $t_J$ for its original negative degree on $J$. By site differences and (6), and also by the excess $E$ over two per occupied site **of this original profile**, we have
$$
              t_J\le g+l-3z'+4d,\qquad t_J\le 2l+E .                            \tag{7}
$$
Let $D_0$ be its original negative degree on the new free columns, $w$ their original occupied count. Then $2w\le D_0$ and $b-p-z'\le w+M-j-D_0$, counting at most one new column per substituted letter. Thus
$$
                 D_0\le 2(g-e-1+d+l+z') .
$$
The original negative degree on $P_0$ is at most $d(U-1)$. Adding the bounds using the two versions of (7) gives
$$
      M\le dU+6d+\min(3g+3l-z',\,2g+4l+2z'+E).
$$
Take weights $2/3,1/3$ on the two entries of the minimum. The $z'$ terms cancel and we get
$$
             b\le e+dU+6d+(5g+10l+E)/3 ,
$$
contrary to (2) and (4). This proves the claim.

## 4. Four copies for the first class

We specify the independent multipliers in the [stacked determinant test](../missing-columns/Proof.md#4-two-copies-when-there-is-a-consecutive-pair). No marked pair of parts is required here. For a fixed profile choose $k$ occupied and $b-k$ empty sites. The array $A$ has $q$ rows. Let $m=2\lceil d/2\rceil$. Take a first block of $m$ occupied sites using the polynomial $D^+(A,Y_1)$ of the cited test. This is symmetric of character $\det^m$ on $d$ rows and degree $d$ per site, and the coefficient $D_0(A)$ of the product of the first $Y$ entries is nonzero. Indeed for even $d$ take the determinant to power $d$, and for odd $d$ take the product of all signed maximal minors on $d+1$ sites as there. The coefficient has degree $q$ at each site and character $\det^m$ on $A$.

Order the occupied sites first. Use full occupied blocks of size $m$ until $s$ occupied sites remain, with $2m\le s<3m$. Use a block of $2s$ sites with the last $s$ occupied and the first $s$ empty. The remaining sites are all empty and their number is even. There is room since $k>M/U>256d^2$ and $b-k\ge(b-g)/2$. Each ordinary block of even size $j\ge q$ uses a nonzero [ground polynomial](../unequal-rows/Ground.md) of degree $q$ per site and character $\det^j$ on $A$. The first block always uses $D_0$.

Form four block products $D_{*,i}$, $0\le i\le3$, and let $D_i$ be the averages under all permutations of occupied sites and of empty sites separately. In each case the four $D_i$ are independent, as follows.

* If $q\ge3$, on $12q$ of the final empty sites use the four products $R^{3-i}S_0^i$ of [two independent polynomials](../disjoint-transfer/Surplus.md#1-two-independent-multipliers) of site degree $4q$ in the symmetric algebra of degree-$q$ forms. Interpret products by separate slots and averaging. Treat the remaining empty sites as a single ordinary block. The four products are independent since the ratio of the two equal-degree polynomials is nonconstant and hence transcendental over $\mathbb C$. The other factors can be cancelled in the polynomial algebra on the two colors of degree-$q$ forms, occupied and empty. The block of $2s$ is ordinary, hence already symmetric and nonzero upon separate symmetrization.
* If $q=2$, vary the block of $2s$ sites. Partition it into pairs, with $c_i=2i+(s\bmod2)$ pairs crossing between occupied and empty. Pair all remaining sites within their own colors. These counts fit since $s\ge8$. Multiply the squared two-by-two determinants on the pairs and average separately in the colors. Scale the second row of the occupied columns by $t$. The least power is $s-c_i$, coming from the within-occupied pairs. The leading coefficients are nonzero by evaluation on generic real columns, since the factors are squares. These four distinct orders give independence. As above the other nonzero factors cancel after multiplying in the symmetric algebra on two colors. Use a single ordinary block on the remaining empty sites.

The four averages depend on the occupied set, independently of its ordering. For each copy multiply a separate input $f_i(Y,X)$ of the given profile by $D_i(A)$. Sum, average under simultaneous column permutations, and project orthogonally to invariance under $Y\mapsto Y+LA$ as in the cited test. At a fixed ordered profile of negative degrees the sum before projection is proportional to $\sum_i D_i f_i$, since all terms are invariant under the stabilizer. Projection preserves each ordered profile and gives the desired row types. We check injectivity before applying Section 3.

### Checking the tests after projection

For a fixed negative monomial write each $Y$ coefficient as a sum of products of $\beta_1=b-e$ initial-row minors of the prescribed column degrees. This follows from matrix Cauchy and column substitutions. Test with one such product $F_0$. Call an occupied site rich if at least two height-one minors use it. Taller minors have at most $2g$ entries in all since they have $g$ below the first row. A nonrich occupied site uses a taller minor and thus has degree at most twice its degree in taller minors. Nonrich sites account for at most $4g$ degrees. There are more than $2m$ rich sites by $M>4g+2mU$ and the cap on parts.

Put the rich sites first, using the prescribed partition into blocks. Remove one height-one factor for each site in the first block. Expand the later $A$ factors of $D_{*,j}$ in products of maximal minors respecting their degrees. A block of size $h$ supplies $h$ such minors. Pair each remaining $Y$ minor with a different $A$ minor in a block strictly later than every column of that $Y$ minor.

For existence, the eligible sets are nested, so check demands of each block and those after it. The first demand is at most $b-m$. For any later block meeting the occupied sites let $z$ be the number of preceding sites and $h$ its size. These preceding sites are occupied, and $z\ge h$, including for the block of size $2s$ since $k>256d^2$.

* If all preceding sites are rich, demand is at most $b-2z\le b-z-h$.
* Otherwise all remaining occupied sites are nonrich. At most $k-z$ height-one minors can still be needed and the total number of taller minors is $\gamma_1\le g$. Thus demand is at most $k-z+g\le b-z-h$, by $k\le(b+g)/2$ and $b\ge3g+12m$.

There is no demand on the empty blocks. This is the desired assignment.

Use $D^+$ on the first block in place of $D_0$ and the removed factors. In each assigned pair replace the product by the stacked minor with the $A$ columns first and the original $Y$ columns second, using all $A$ rows and the specified initial $Y$ rows. This gives a shear-invariant test. The original paired terms occur with coefficient one. Any correction moves $Y$ degree strictly later in block order, so is orthogonal to all four input terms in the factorial metric. For the minimum block weight, the prescribed site degrees on the first block pick out $D_0$ exactly.

Thus, if projection gives zero, testing with each $D_{*,j}$ gives
$$
                \sum_i\langle D_j,D_i\rangle
                          \langle F_0,[X^{\nu}] f_i\rangle=0
$$
for each monomial $X^\nu$ of that ordered profile and every $F_0$ as above, using the convention linear in the second entry. Here $\langle D_{*,j},D_i\rangle=\langle D_j,D_i\rangle$ by averaging. This matrix is independent of the ordering chosen for $F_0$ and invertible by independence. The products $F_0$ span the required coefficient space, so every $f_i$ vanishes. Distinct profiles are still separate. The claim of Section 3 preserves this whole sum in the quotient, proving $T\ge4H_1$.

## 5. Four copies for the second class

Apply [the four-tensor construction](../even-quarter/Proof.md#4-when-there-are-many-short-rows) to just the small profiles in the second class. Here are the changed estimates and the reason projection remains injective across this class.

Let $Y=\mathbb C y\oplus Z$, where $y$ is the first letter. Retain the highest conditions on $Z$ and drop the raising to $y$. The degree in $y$ is then fixed by the total and $|\gamma|=g$. The resulting upper bound on $H_2$ is the sum of the joint highest multiplicities of $\gamma,\alpha$ on lists of formal sites of positive and negative degrees $(s_i,t_i)$ in $Z,X$ with $0\le s_i\le t_i$, $\sum s_i=g$, and $(t_i)$ in this class. Identical types in a list are symmetrized. The splitting into these lists amounts to expanding each symmetric power of the site space on the direct sum by $s_i$.

Use the core $H$ of dimension $d$ including $y$, the auxiliary $\operatorname{Sym}^e H$, and brackets with core degrees $q+t_i-s_i$. Use the same three reserves for raising to $H$, core contractions and contractions of $Z$ against $X$, respectively,
$$
        n_A=2d\lceil\gamma_1/(2q)\rceil,\qquad
        n_B=2d,\qquad n_C=2d\lceil g/(2d)\rceil .
$$
Let $R=n_A+n_B+n_C$, $n=b-R$, and $c=b-qR/d$. Since $d/q\le3/2$,
$$
 \begin{aligned}
          R &\le g+\tfrac32(g-l)+7d,\\
          n-k &\ge \tfrac12(b-6g+3l+E)-7d\ge64d^2U .
 \end{aligned}                                                                  \tag{8}
$$
The last line uses $k=(b-e+g-E)/2$ and (5). The [four-tensor lemma](../even-quarter/Core.md) now applies directly on every such list. Indeed $N=n-k\ge64d^2U$, $k>M/U>4d^2$, $U\ge d$, $c$ is even and
$$
                  qN+\sum_i(q+t_i-s_i)+e=qn+b=dc.
$$
It gives four independent tensors of character $\det^c$ on the core, symmetric on identical types, including $N$ ground brackets and the auxiliary. Inserting them gives four independent copies of the formal spaces before imposing the equations, by the independent functional test of the cited construction.

### Restriction with the actual occupied count

Fix any mixed monomial, with $k_m$ sites containing a $Z$ letter. There are $n_p=n-k_m$ remaining pure sites. On these take the orthogonal projection to the joint kernel of the core contractions, as in [the earlier projection](../even-quarter/Proof.md#5-projection-and-recovery). We need injectivity on the whole pure input span for this mixed monomial. Every original monomial has at most
$$
                   k-k_m\le n_p-64d^2U
$$
occupied pure sites by (8), regardless of the original list. Its negative degrees are zero or between two and $U-1$.

If projection killed a nonzero sum it would vanish on $V\Xi^{\mathsf T}=0$, by adjointness with multiplication by the entries of this matrix. Here $V$ is the $d$-row pure core array, $\Xi$ the pure negative array. Fix $V$ general. As in Section 3 use a first nonzero restricted derivative entirely on $d$ pivots. A free monomial of this derivative with nonzero coefficient uses at least $n_p-2d+1$ free sites by the gradient argument and absence of singleton degrees. But each original monomial used at most $n_p-64d^2U$ occupied sites, and at most $d(U-1)$ negative letters can be supplied by substitution of pivot entries. This is too few. The zero-negative-degree case has identity projection. This proves joint injectivity without requiring a bound on $n-M/2$.

All remaining steps are those of [projection and recovery](../even-quarter/Proof.md#5-projection-and-recovery). In particular the separate reserve $n_C\ge g$ suffices since differentiation against $Z$ lowers its degree, even if pure projection has produced singletons. The $n_B$ sites suffice for the dual basis of core contractions and $qn_A/d\ge\gamma_1$ clears the shear denominators. The full character is $\det^b$. Killing brackets with $s>0,t=0$ or $(s,t)=(1,1)$ removes the nonconstant shear and polarization terms. At highest original mixed negative degree only the pure projection times fixed nonzero ground factors remains. Its joint injectivity recovers the four input copies. Therefore $T\ge4H_2$. Together with Section 4 and (3) this proves Theorem 2. $\square$
