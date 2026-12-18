# Allowing additions and deletions by using a Grassmannian

Research draft, 13 December 2026. Characteristic zero. Independent mathematical review pending. This extends [Many.md](Many.md) and uses [Binary.md](Binary.md).

## 1. Statement

Let $b\ge a$, $\lambda=(A,B,\nu)\vdash ab$ have length $L=a-h\ge4$. Let $q=\lambda_3$ and choose **any even** $2\le r\le q$. Define
\[
 w=q-r,\qquad t=\sum_{i=3}^L(\lambda_i-r)_+,\quad
 D=\sum_{i=3}^L(r-\lambda_i)_+,\qquad
 E=a-(h+1)r-2w-t-D.
\]
Let $z$ count the tail parts equal to $q$. Assume
\[
                       E\ge 2\mathbf 1_{r=2},\qquad z\ge h.      \tag{1}
\]
**Theorem.** The ordinary multiplicity comparison holds at every even gap $b-a$. The odd-gap conclusions of [Odd.md](Odd.md) apply with $E$ in place of its slack parameter. In particular for $r\ge4$ and $h\le2$ it holds at every gap. There is no other condition on $A,B$. For $w=0$ the earlier theorem needs no additional $z$ condition because that condition is then automatic.

For example, for $h\ge1$ let $a=8h+8$, $r=4$, and start with the $a-h-2$ tail parts equal to four. Add one box to each of the first $h$ tail rows and remove one from each of the last $h$ tail rows. The third part is odd, $z=h$ and $E=2h+2$. This is a family with both an unbounded number of missing rows and a nonconstant tail. At full length the condition $z\ge h$ is vacuous.

## 2. Reduction to a bound for the resolution

Follow Sections 2 and 3 of [Many.md](Many.md), using $s$ for the varying number of sites from $L$ through $a$. We need the same vanishing of transverse type $\nu$ in degrees $1\le v\le j-1$ of the shear cohomology of $C_j$. The shuffle formula there still applies. We spell out why the new conditions suffice.

If the last index of the shuffle stays fixed, then $j\le s-L\le h$. With any positive number of inversions, a binary index moves past all $z$ initial transverse indices, which must be consecutive. Thus $v\ge z\ge j$.

If the last index moves, some binary index is $L$, giving $v\ge L-2$. For $r\ge4$ at least $L-2-D\ge h+2$ tail entries are at least three, and at least this many $\gamma$ entries must be positive by the displacement bound of two. Thus $j\le s-h-2\le L-2$. For $r=2$, at least $L-2-D\ge h+2$ tail entries are at least two. Write $R$ for the number of tail entries at least two. If $w(L)=L-1$, put $p=w(1)$, so $w(2)=L$ and $v=L-2+p-1$. For $p\le R$, $w(2+R)=R+1$ forces $\gamma_{R+1}>0$, hence $j\le s-R-1\le L-2$. For $p>R$ we get $v\ge L-2+R\ge a$, even though initial transverse displacements can be two. Otherwise both binary indices are last and $v=2L-4\ge a$. This establishes the exact resolution (3) of that draft.

Set $M_s=D+(s-L)r$ and $c_s=r+2w+t+M_s=a-r(a-s)-E$. It suffices to give the same bound on shifts in the free resolution of $P_s$ truncated in degrees $\ge c_s$. We do this without first resolving the equations between positive and dual variables.

## 3. A module on the Grassmannian

In term $j$ of the outer Koszul resolution, put $m=s-j\ge L$. We begin with $m$ ordered sites. Let $W=\mathbb C^m$ be the space with site basis, and $V=\mathbb C^2$ the binary letter space. Write $X:W\to V^*$ for the binary matrix. The Grassmannian of two-dimensional quotients of $W$ has sequence
\[
                        0\to A_0\to W\mathcal O\to B_0\to0 .
\]
Here the ranks are $m-2$ and two. Pad $\nu$ with zeros to length $m-2$ and let $\eta=\nu-r$ componentwise, a possibly negative dominant weight. Rational Schur functors use determinant twists. Use the bundle of graded modules
\[
 \mathcal F=
     (\det V)^q\,(\det B_0)^w\,\mathbf S_\eta A_0
                  \otimes\mathrm{Sym}(V\otimes B_0).              \tag{2}
\]
Its global sections are a module over $R=\mathrm{Sym}(V\otimes W)$ via the quotient map. Tensor the result by the constant factor $(\det W)^r$. The resulting module, with its $R$ action, is exactly the ordered transverse highest space with the binary shear invariances, allowing all site degrees. The common binary degree shift is $2q$.

Here is the identification. For full rank $X$ the kernel is a point of the Grassmannian. For each transverse row its class modulo the span of the two binary rows is its restriction to that kernel. Thus taking transverse highest type $\nu$ on those rows gives $\mathbf S_\nu A_0$. Over the Grassmannian the remaining binary matrix is a map $B_0\to V^*$. An original polynomial gives a polynomial on these fibers even at noninvertible maps. Indeed extend the transverse rows by a local splitting, which gives polynomials in the binary matrix, independent of the splitting on the invertible locus and hence everywhere. Conversely such a section gives a regular shear-invariant polynomial on the open full rank locus in the affine matrix variables. It extends uniquely across the lower rank locus since this has codimension $m-1\ge2$ in a polynomial ring. This correspondence respects products by binary variables and is equivariant on the slots.

It remains to justify replacing $\mathrm{Sym}(V\otimes B_0)\otimes\mathbf S_\nu A_0$ by (2) with its constant twist. The Cauchy summand for binary partition $\alpha$ has global sections only if $\alpha_2\ge q$, by Borel–Weil–Bott on $(\alpha,\nu)$. Thus multiplication by the fiber determinant to power $q$ identifies all sections with those from the part remaining after division. This division commutes with multiplication over $R$. Factoring $(\det W)^r=(\det B_0)^r(\det A_0)^r$ gives (2).

We use [Borel–Weil–Bott in the form of Theorem 3.1 here](https://users.ictp.it/~ssinha1/A_Borel_Weil_Bott_theorem_of_Quot_schemes_on_P%5E1.pdf#page=10), applied on the Grassmannian of two-dimensional subspaces of $W^*$, whose dual tautological subbundle and dual quotient are $B_0,A_0$ respectively. In particular a dominant concatenation gives just the corresponding slot representation in degree zero, and a repetition after adding $(m-1,\ldots,0)$ gives no cohomology.

## 4. An ordinary free resolution with controlled slot weights

Resolve the symmetric algebra of $V\otimes B_0$ over $R$ by the Koszul complex with exterior factors $\wedge^i(V\otimes A_0)$, then tensor by the first three factors of (2). The resulting terms have no higher cohomology. Indeed the possible $A_0$ weights in $\mathbf S_\eta A_0\otimes\wedge^i(V\otimes A_0)$ have the form
\[
        \gamma=\eta+\delta,\quad 0\le\delta_l\le2,\quad
                             \sum_l\delta_l=i.
\]
This follows by splitting the two binary directions and applying the exterior Pieri rule twice, after a common determinant twist if necessary. For the concatenation $(w,w,\gamma)$, if $\gamma_1>w$ it is $w+1$ or $w+2$, so the shifted third coordinate repeats a binary coordinate and **all** cohomology vanishes. Otherwise the concatenation is dominant. The same acyclicity holds for (2) directly by Cauchy, since the binary entries after the twist are both at least $w\ge\eta_1$. Taking sections degree by degree therefore gives an exact free resolution over $R$.

In position $i$ the nonzero coefficient representations of the slots, before restoring $(\det W)^r$, have highest weights $\theta=(w,w,\gamma)$. The sum of their positive entries is at most $2w+t+i$ and the absolute sum of their negative entries is at most $M_m$. We will use a slightly stronger fact than these numerical bounds on torus weights. Each such representation embeds in a tensor product
\[
                       W^{\otimes e}\otimes(W^*)^{\otimes f},
                    \quad e\le 2w+t+i,\quad f\le M_m.           \tag{3}
\]
Indeed take the positive shape and the reverse negative shape in ordinary tensor powers and take the Cartan component of their tensor product. In particular when fixing a basis tensor with at most $e+f$ entries named, the group permuting all the other sites is trivial on that tensor. This last property need not follow from its torus weight alone.

## 5. Extracting equal site degrees and summing the terms

Join the $j$ additional purely binary sites and project to the required site degrees and characters. Do this after taking the tensor products in (3) as ambient spaces. The original summands are equivariant direct summands by semisimplicity. The projection commutes with the symmetric multilinear action, and preserves exactness. The determinant factor shifts all $m$ slots by $r$ and gives no permutation sign since $r$ is even.

For a fixed basis tensor in (3) let $e_x,f_x$ count its positive and dual occurrences at site $x$. The free binary sections have degrees $c-r-e_x+f_x$ at the $m$ sites and $c$ at the remaining $j$. The number of unnamed slots in the first group is at least
\[
        m-e-f\ \ge\ s-M_s-2w-t-i+(r-1)j.                        \tag{4}
\]
Only these unnamed slots are used for the exterior cancellation.

The module contributed by position $i$ of the resolution, truncated from degree $c_s$, has
\[
    \mathrm{Tor}^{S_s}_p(-,\mathbb C)_C=0
                              \qquad(C>c_s+i+p).                 \tag{5}
\]
As in Section 4 of [Many.md](Many.md), the possible obstructions are in cohomological degree $v\ge1$ at the term numbered $p+1+v$ in the bundle Koszul complex. Put $l=C-p-1-r\ge 2w+t+M_s+i$. Site degrees in this obstruction are $l-v-e_x+f_x$ and $l+r-v$ respectively. If $1\le v\le l+1$, nonzero degree-$v$ cohomology would require at least $v$ sites with $e_x\ge l-v+2$. This costs at least $v(l-v+2)\ge l+1$ positive occurrences, more than $e\le l$. If $v>l+1$ there are at least $s-l>0$ unnamed slots by (4) since $v\le s$. Their first cohomology has dimension $v-l-1<s-l$, and invariance requires an exterior power of order strictly greater than that dimension, which vanishes. This proves (5) after averaging, as the subgroup fixing the basis tensor includes the permutations of these slots.

Resolving a quotient by terms with bounds (5) gives the bound $C\le c_s+p$ on nonzero Tor of the quotient. Indeed at each step the homology index decreases by one while the resolution index increases by one. The resolution (3) of [Many.md](Many.md) then gives the same bound for $P_s$, and torsion-freeness bounds the length by $s$. This verifies the hypotheses used in the binary comparison. Equations (2) of that draft and the independent lifts in the target finish the proof.

The argument still uses enough unused slots to control the higher cohomology. A general partition need not be close to any even rectangle at the required scale, and a positive increase at the third row alone can make $z<h$ when several rows are missing.

