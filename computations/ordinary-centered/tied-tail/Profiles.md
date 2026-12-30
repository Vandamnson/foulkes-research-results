# Two prescribed site sizes in the centered construction

This is part of the [tied-row argument](Proof.md). All vector spaces are over $\mathbb C$. We use [OE, Sections B–C](../one-over/Proof.md#b-the-derivative-complex) for the derivative complex and transposition. Throughout, $j\ge3$, $q\ge8$ even, $m=q-j\ge4$ and $n=j+1$. Use two ordinary letters $x,y$. The sites are symmetric and have degree at least two. The total degree is
$$
                        q+j=2n+m-2.
$$
In a derivative, discard any result of degree below two at the affected site. Let $D$ collect the two simultaneous derivatives.

## 1. Specifying two profiles

**Lemma.** Prescribe the profile
$$
                     (m,2^j).
$$
For $m\ge5$ except at $(q,j)=(8,3),(10,5)$ prescribe also the profile
$$
                     (m-1,3,2^{j-1}).
$$
Each prescription is a highest vector of type $(q,j)$ in the indicated profile space. With both prescribed, assume their sum differentiates to zero at the profile $(m-1,2^j)$. Then a symmetric highest vector in the joint derivative kernel realizes all prescriptions at once.

We use the commutative algebra of symmetric sites, a polynomial ring with generators all single-site monomials of degree at least two. Its site-count $n$ summand is the symmetric tensor power. Under the identification by averaging, $D$ is the derivation acting on each generator by projected differentiation. One may treat a unique site of largest size as a distinguished tensor factor. Extracting its coefficient by taking that size at site zero in the labelled symmetric tensor divides it by $n$. This factor is the same at both profiles for $m\ge5$.

Sections 2–4 prove the claim for $q\ge32$. Section 5 supplies the smaller widths.

## 2. Small maximum size

Assume $4\le m\le10$. For $m=4$ let $L=3$, and otherwise let $L=m-2$. Delete all generators of degree greater than $L$, keeping the remaining polynomial algebra. It is a subcomplex for the derivatives. We claim that its first cohomology vanishes at site count $n$ and total degree $2n+l$, including the exterior cochain letters, where $l=m-2$.

Write $x_0,x_1,x_2$ for the degree-two generators and $y_0,\ldots,y_3$ for the degree-three generators in divided monomials, with subscript counting occurrences of the second letter. Filter by the sum of $\max(d-3,0)$ over generators of degree $d$. In the associated graded complex, generators of degree at least four are constants. Only the maps
$$
 (D_x y_i)_{i=0}^3=(x_0,x_1,x_2,0),\qquad
 (D_y y_i)_{i=0}^3=(0,x_0,x_1,x_2)
$$
remain, with the two derivatives assembled using exterior cochain letters.

Fix a monomial in the higher generators. Suppose it uses $h$ sites of total excess $l-t$ over two per site. Put $f=n-h-t$. At cochain degree $p$ the remaining polynomial degrees in the $x_i,y_i$ are $f+p,t-p$. Here $h+t\le l$, $0\le t\le l$. As $n=q-l-1\ge3l-1$, we have $f\ge2t-1$.

We give the vanishing argument on the projective plane of the $x_i$. Write $\mathcal O(d)$ for its line bundles. The displayed two rows give a surjection
$$
                 \mathcal O^4\longrightarrow \mathcal O(1)^2
$$
at every point, with rank-two kernel $K$. Indeed for a nonzero triple the two shifted rows are independent. The associated graded complex for this monomial is the complex of global sections of
$$
  S^t\mathbb C^4\otimes\mathcal O(f)\longrightarrow
  S^{t-1}\mathbb C^4\otimes\mathbb C^2\otimes\mathcal O(f+1)
  \longrightarrow
  S^{t-2}\mathbb C^4\otimes\bigwedge^2\mathbb C^2\otimes\mathcal O(f+2)
$$
with negative powers taken as zero. As a complex of sheaves it is exact after the first term and its initial kernel is $(S^tK)(f)$. In fact, after a local splitting it is polynomial differentiation in two independent variables, exact at positive cochain degrees by the Euler homotopy in those variables.

It suffices that $H^1((S^tK)(f))=0$. Since $\det K=\mathcal O(-2)$, this bundle equals $(S^t(K^\vee))(f-2t)$. The dual sequence presents $K^\vee$ as the quotient of $\mathcal O^4$ by $\mathcal O(-1)^2$. Taking the degree-$t$ part of the Koszul resolution of this quotient in the symmetric algebra and twisting by $d=f-2t$ gives
$$
  0\longrightarrow \mathcal O(d-2)^{N_2}\longrightarrow
  \mathcal O(d-1)^{N_1}\longrightarrow
  \mathcal O(d)^{N_0}\longrightarrow (S^t(K^\vee))(d)\longrightarrow0 .
$$
Here $N_i=\binom2i\dim S^{t-i}\mathbb C^4$. Exactness follows locally by splitting off the two linear generators. The line bundles $\mathcal O(d-1)$ have zero $H^2$ since $d-1\ge-2$, and $\mathcal O(d)$ has zero $H^1$ by [cohomology of projective space](https://stacks.math.columbia.edu/tag/01XS). The two short exact sequences give the desired vanishing, using also the absence of $H^3$ on the plane.

Thus each graded piece has zero first cohomology. Finite filtration gives the same for the bounded subcomplex. The derivative of the prescribed sum is closed and lies in this subcomplex. For $m=4$ it has maximum size three. For $m\ge5$ all terms of maximum size $m-1$ cancel by hypothesis. Lift the derivative to a polynomial in the subcomplex and subtract this lift from the prescriptions. By complete reducibility we can take the lift highest of the required type. This proves the lemma for $m\le10$.

## 3. A calculation in doubletons and triples

For the other range we first describe all joint invariants on $j$ sites of degrees $(3,2^{j-1})$. Such an element has the form $\sum_i f_i y_i$ where $f_i$ has degree $j-1$ in $x_0,x_1,x_2$. The invariant condition is the kernel condition for
$$
            \begin{pmatrix} x_0&x_1&x_2&0\\0&x_0&x_1&x_2\end{pmatrix}.
$$
Over the polynomial ring this kernel is generated by the signed minor vectors of triples of columns, each of degree two.

Here are details. The first equation implies that $(f_0,f_1,f_2)$ is a combination of the three Koszul relations among $x_0,x_1,x_2$. Consequently the second equation puts $x_2 f_3$ in the ideal
$$
                     I=(x_0^2,x_0x_1,x_1^2-x_0x_2)
$$
of minors from the first three columns. Modulo $I$ the ring is free over $\mathbb C[x_2]$ with basis $1,x_0,x_1$. The reduction rules give spanning, and independence follows by defining a free module on this basis with multiplication by those rules, associative since every product of three elements from $x_0,x_1$ vanishes. Thus $f_3\in I$. Use signed minor vectors involving the last column to remove $f_3$. The remaining solution is a multiple over the fraction field of the signed minors of the first three columns. These have no common divisor, so the multiplier is polynomial. This proves the assertion.

It follows that all invariant vectors of this profile are sums of products of an invariant on three sites and $j-3$ doubletons. The three-site factor can be combined with further doubletons to form a larger invariant.

## 4. Large maximum size

Take $m\ge11$. First lift the prescription at size $m$. Then correct the discrepancy at size $m-1$. At the correction step the prescribed discrepancy is killed by differentiation on the other $j$ sites alone, by the compatibility hypothesis and the agreement already obtained at size $m$. In either step use $d$ for the size being lifted and call the other $j$ sites the old sites.

We lift the specified old polynomial to one invariant under simultaneous translations on all its sites, now with no degree cutoff. To do this take groups among the $j$ positions. For the first step partition them into groups of sizes three to five. For the correction step put the invariant triple from Section 3 in one group, taking one or two additional positions there if $j=4,5$ respectively. For $j\ge6$ keep the triple alone and group the remaining positions in threes to fives. In either step if $j\ge9$ use only threes and fours, since every integer at least six is a sum of threes and fours.

Every group factor is a projected joint invariant on at least three sites in two letters. By OE Section B each has a full translation-invariant lift of the same degree. Their products followed by symmetrization in the old sites give the required lift. Its maximum degree at any old site is at most $B$, with $B=8$ for $j\ge9$ and $B=11$ otherwise, by the total degrees in the groups. For $j\ge9$ the only group with a triple has three sites. This construction supplies a surjection of $\mathrm{GL}_2$ modules from centered old polynomials satisfying this bound to the prescribed old space. Tensor with the homogeneous degree-$d$ factor at site zero. Complete reducibility permits a highest lift of the prescribed highest vector.

Write $v_i$ for the vector at site $i$. Polarize the degree-$d$ factor into $d$ arguments, normalized to recover it on the diagonal. At these arguments substitute $v_0-v_i$ with $1\le i\le j$, distributing the indices as evenly as possible. This is translation invariant and equivariant. Its term of degree $d$ at zero is the original lift. Every old site now has degree at most
$$
                           B+\lceil m/j\rceil<m-1.
$$
Indeed for $j\ge9$ use $8+\lceil m/9\rceil<m-1$ for $m\ge12$. At $m=11$ we have $j\ge21$, giving $8+1<10$. For $j\le8$ use $m\ge24$ and $11+\lceil m/3\rceil<m-1$.

Average in the old sites, then over all sites, and project to degree at least two on each. Full translation invariance yields projected joint invariance. Only a distinguished site can appear at size $m$ or $m-1$, so both steps recover the intended coefficient under the symmetric product identification. In the second step the distinguished site itself never exceeds $m-1$. This proves the lemma for $q\ge32$.

## 5. The remaining even widths from eight through thirty

Section 2 works unchanged whenever $q\ge4(m-2)$, which gives $n\ge3l-1$. To extend Section 4 the exact computation in [balance.py](balance.py) verifies the following sharper degree bounds in each group of three, four or five old sites.

* For a prescription consisting of doubletons, the full centered lift can be taken of degree at most four at each old site.
* With one triple among the doubletons, the same statement holds with bound five for prescriptions killed by the projected derivatives.

For clarity, the computations use only exact integer operations on monomial matrices. A basis vector is a sorted tuple of pairs $(d,i)$ representing symmetric products of the one-site monomials $x^{d-i}y^i$. On such products use ordinary derivations, with coefficients multiplied by the number of identical factors. For each group and each of the two total degrees, at every second-letter weight, let $D$ be the full collected derivative on this degree-bounded space, with constants at individual sites allowed. The subspace $K$ spanned by monomials having at least one site of degree below two is precisely the kernel of projection to the prescription space. The dimension of the projected full kernel is thus
$$
           \dim(\text{prescription space})-\operatorname{rank}D
                             +\operatorname{rank}(D|_K).
$$
This image lies in the projected joint kernel. Directly computing the latter dimension by the threshold-two derivatives gives equality weight by weight. The summed image dimensions are $10,15,21$ for doubletons and $4,10,18$ for the profiles with a triple, in increasing group size. The surjections are equivariant since the bounds refer to site degrees only.

Consequently Section 4 works whenever
$$
                4+\lceil m/j\rceil<m-1,\qquad
                5+\lceil (m-1)/j\rceil<m-1.
$$
These cover $m\ge10$ since $j\ge3$. At $m=8,9$ they hold for $q\ge20$, and at $m\le7$ Section 2 applies for $q\ge20$.

There remain thirteen pairs $(q,j)$ with $8\le q\le18$. The same script tests the prescription directly. Start with all symmetric threshold-two monomials of weight $(q,j)$ on $n$ sites. Let $R$ collect the raising operator $x\partial_y$ together with $D$. Write $r$ for its rank and $r_0$ for its rank restricted to monomials with all sites at most $L$, where $L=m-2$ for two prescriptions or $m-1$ for just the first. Let $r_1$ be the rank on the complementary monomials after ignoring derivative results of maximum size at most $L$ and keeping all raising results. If $u$ is the number of complementary monomials, $u-r_1$ is the dimension of the allowed prescriptions, and $u-r+r_0$ is the dimension realized. Thus the deficiency is $r-r_0-r_1$.

The [exact ranks](balance.txt) give zero deficiency for two profiles except at $(q,j)=(8,3),(10,5)$, where it is one. At those two pairs the first profile alone has zero deficiency. This proves the stated variant for small widths. The [main argument](Proof.md#4-independence) explains why this suffices. $\square$
