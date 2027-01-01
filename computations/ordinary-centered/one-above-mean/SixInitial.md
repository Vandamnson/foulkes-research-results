# The two shortest exceptional tails

Use [PlusOne](PlusOne.md) with $\nu=(6,2^{s-6},1^3)$, $s=6,7$, $m=s-2$, $p=2s-3$, $b>a\ge s$. The [exact calculations](tiny_six.py) give [the coefficients and check totals](tiny_six.txt).

## 1. Two corrections

At inner degree $c\ge6$ the only possible positive shear rows are $(t,h)=(1,5)$ and $(m,0)$, by §1 of PlusOne and the exclusion of $i>0$ at $c\ge6$. The former has binary index $nc-2s-5$ on $n$ sites. The latter has index $nc-1$.

For $(1,5)$ the centered shape is $(5,5,2^{s-6},1^3)$. The strip argument there bounds the centered multiplicity by one. Indeed there is just one quadratic shape, and the skew shape left after its removal consists of $(3,3)$ above a disjoint column of length three. The bottom three alternating letters must be in separate cubic factors. Their contribution in the two top letters is bounded by the multiplicity of $(3,3)$ in $\bigwedge^3\operatorname{Sym}^2\mathbb C^2$, equal to one.

This multiplicity occurs already on $s$ sites. Remove a determinant on the full $s$ rows, turning the sites into alternating sites of degree $c-1$ and leaving transverse tail $(4,4,1^{s-6})$ after the first letter. After dehomogenizing that first letter, $s$ distinct monomials in $s-4$ variables cost at least $s+2$ in total. Equality uses one constant, all the linears and three quadratics. The linears give the determinant and the quadratics contain $(3,3)$ once. Raising into the first letter is zero by minimality. Thus this row has just one start $M=s$.

For $(m,0)$ the centered shape is $(5,1^{s-6})$. Its starts have multiplicity one each at $M=3,5$ if $s=6$ and $M=4$ if $s=7$. The script takes one-letter Weyl differences at inner degree five, sufficient by the cap bound of [GeneralRow §3](../mean-two/GeneralRow.md#3-why-the-cap-does-not-affect-the-surviving-increments). The first omitted start above the checked interval would exceed the transverse size.

Use [the correction calculation](../hook-classification/Proof.md#2-the-criterion-at-every-gap). The only possible interaction crossing from degree $-1$ to zero would have $M+m+1=s+1$ with $M$ from the second list. That would require $M=2$. Thus the separate corrections can be used. The calculation still applies at $s=q=6$ since $c\ge6$ excludes $i>0$ and gives both uncapped rows. All terms in the line evaluation sequences have nonnegative twists, including $Mc+\beta-J$ at $J\le c$. The $(m,0)$ correction is genuine after subtraction of the two orientations, since $E\ge(M-1)a$ in (6) there.

Write $\mathcal E_n(c)$ for the Euler character of the occupied shear complex, and put
$$
 V_{n,c}=\mathcal E_n(c)-
 \sum_{M,\ 0\le J=n-M\le m}
       (-1)^{m-J}G(J,c-J)[Mc-J] ,
$$
where $M$ runs over the second list. By the quotient-complex calculation,
$$
 V_{n,c}=P_{n,c}
    -\mathbf1_{n=s}[s(c-2)-4]
    +\mathbf1_{n=s+1}[c][s(c-2)-5] .                                      \tag{1}
$$

Indeed the nonnegative degrees of the quotient by the shear kernels contribute to $\mathcal E_n(c)-P_{n,c}$, and their alternating sum is unchanged by all differentials because there is no crossing at $-1$. The first list contributes at $J=0,1$. In the correction to the full highest space, the same list contributes at $J\ge2$ with sign $(-1)^J$. Thus using $V$ in place of $P$ combines the omitted terms of (1) and that correction to give, at $l\ge s$ sites, the full sum
$$
 \sum_{J=0}^{\min(l-s,c)}
   (-1)^J G(c,l-s-J)G(J,c-J)[s(c-2)-4-J]
                     =[lc-2s-4].
$$
This is the Euler identity of the line evaluation sequence in outer degree $l-s$. The kernel of $U_c\mathcal O\to\mathcal O(c)$ is $U_{c-1}\mathcal O(-1)$. Hence the displayed term cancels on exchanging $l,c$. It suffices to compare
$$
                    \sum_{n=s}^{\min(l,p)} G(c,l-n)V_{n,c}
$$
in the two orientations, including $a=s$.

## 2. The exact expansion

We have
$$
             V_{n,c}=\sum_{g=0}^n W_{n,g}G(n,c-g).
$$
Indeed the Euler expression defining $V$ is a Laurent polynomial in $z^c$ over $\mathbb Q(z)$ supported on the exponents $n,n-2,\ldots,-n$. For $\mathcal E$ use the product-of-lines model as in GeneralRow. Each length-$l$ site cycle contributes the line Euler string $[c-d+1]$ evaluated at $z^l$ when the transverse degree on that cycle is $d$. In cohomology degree one the cycle sign together with Euler sign gives the same negative sign as in the line Euler string.

The Gaussian shifts share this support by the bracket product. Their matrix on $c=0,\ldots,n$ is unit lower triangular, so these values recover the coefficients. For this interpolation the defining Euler expression is used even where (1) is not asserted. At $c=0$ the occupied complex vanishes by $p<2n$. For $c\ge1$ it has only sections since $c(1-k)\ge n-m-1\ge1$ in the line count. Thus the script computes $\mathcal E_n(c)$ by the outer Koszul alternating sum against $\bigwedge^j U_c$ and the two vertical-strip removals of the shear Euler calculation. It retains all binary weights, using the [transverse involution](../root-contraction/involution.py) for each full-site character.

At $n\le a$ a coefficient at $g=n$ contributes zero by Gaussian symmetry. At the first two counts one has
$$
       W_{s,3}=-[s-4],\qquad
       W_{s,4}\succeq[s][s-5],\qquad
       W_{s+1,3}=[3][s-5],
$$
and every other coefficient at $g<n$ is genuine. At $n=s+1>a$ all shifts $g\ge n$ give zero on the target and the source has no contribution. Apply [the binary comparison](BinaryCut.md) using these coefficients and $W_{s+1,4}$.

For $n>s+1$ we can ignore $n>a$ by (1). At $n\le a$ the only additional negative terms with $g<n$ occur at $s=6$, $(n,g)=(8,7),(9,6)$. We handle both counts in full below. The other genuine shifts use the ordinary free comparisons of [PlusOne §5](PlusOne.md#5-assembly), including the parity argument for any potential scalar loss.

## 3. The two remaining signed comparisons

At $n=8,9$ with $s=6$, put $x=a-n$, $y=b-n$, $D=x+y$. The script verifies both counts directly from their Gaussian expansions at $1\le D\le44$, $0\le x<y$, giving 1,012 tests. Assume $D\ge45$. Use the [common-root identity](../common-roots/Binary.md#1-the-calculation-with-free-coefficients) as in GeneralPair. At index $1\le i\le n-4$ we must check
$$
       T_i\sum_{g=4}^{n-i}W_{n,g}E_i^{n-g} G(n-i,D+n-g),\qquad
       T_i=E_{x+i}^D-E_{x-i}^D.
$$

First the sum is genuine. At $n=8$ the loss occurs only at $i=1$. Here $W_{8,5}\succeq -W_{8,7}$ and $E_1^3=[3]$. Use
$$
                  [3]G(7,P+2)\succeq G(7,P)
$$
at $P=D+1$. Indeed $G(7,2)$ contains $U_2$, and joint multiplication by its coefficients gives an injection since the polynomial ring is a domain. At even $l$ the quadratic invariant gives $G(l,P+2)\succeq G(l,P)$.

At $n=9$, $1\le i\le3$, split $-W_{9,6}E_i^3=A+B$ by the following rules, listing highest indices with repetition.

* At $i=1$ take $B$ at $9,7,5,5,3,3,1$.
* At $i=2$ take $A$ at $13,11,9,9,7,5$.
* At $i=3$ take $B=0$.

For $A$ use $W_{9,4}E_i^5$ and the quadratic comparisons just given, with $l=9-i$. For each $[k]$ in $B$ use $[k+l]$ from $W_{9,5}E_i^4$. Indeed at $P=D+3$ the identity
$$
      [k+l]G(l,P+1)-[k]G(l,P)=[k+l+P+1]G(l-1,P+1)
$$
follows from the Gaussian product. The script checks each supply by weight subtraction.

Finally $T_i$ is genuine at even $D$ by the symplectic exterior comparison and always at $x<i$. At odd $D$ the sum multiplying $T_i$ has only odd highest indices by $ab-p$ odd and $T_i$ even. At $x>i$ use [the exterior classification](../exterior-drops/Proof.md#3-the-exterior-differences). Each successive difference from $x-i+1$ onward is genuine or dominates $U_{R-2}-U_R+U_{R+2}$ for $R>0$ even, which suffices after any odd multiplier by Clebsch–Gordan.

At $x=i$ use $T_i=G(2i,D-2i)-1$. For $i=1$ this dominates $U_2-U_0$ by the quadratic invariant, sufficient again. For $i=2,3,4,5$ the Gaussian already contains a scalar. The script checks the starting odd powers $3,15,3,9$ respectively, and the quadratic invariant gives all larger odd powers.
