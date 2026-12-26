# Interpolating on the pure singles

Companion to [the odd-width comparison](Proof.md). Write $F=\mathbb C^d$, $s=d-1$, $P=\operatorname{Sym}^s F$, $\dim P=D_d=\binom{2d-2}{d-1}$. A rectangle of height $h$ and width $l$ on $h$ rows means a polynomial of degree $l$ in the maximal minors of the ordered tuple of $h$ forms in $P^*$.

## 1. Fixed dimension

Suppose $d\ge5$ and $2\le k\le D_{d-1}$. We claim that one can choose a plane of $k$ forms whose Plücker vector has closed orbit under $G=\mathrm{SL}(F)$ and projective stabilizer equal to the center. We may impose the open conditions that the joint directional derivative be injective and the map on $k$ linear forms
$$
                   (l_i)\longmapsto(u_i l_j-u_j l_i)_{i<j}
$$
be injective. These are nonempty dense open conditions individually, as seen using a Fermat form and using two coprime forms, respectively. They are invariant under changes of basis of the forms and core.

Here are details of the [balanced choice argument](../paired-sites/Pairs.md#1-a-balanced-choice) for the degree at hand. Begin with the Fermat form and add full cyclic orbits of monomials avoiding the pure powers and all $x_i^{s-1}x_j$ with $i\ne j$. All orbits have size $d$ by coprimality. For a remainder use orthonormal Fourier combinations on the reserved orbit of $x_1^{s-2}x_2^2$. Its distinct monomials cannot differ by a single replacement. There are enough orbits since $D_d-d^2\ge D_{d-1}$ by the binomial ratio. This plane is balanced by diagonal averaging and the off-diagonal trace test. Its infinitesimal projective stabilizer is zero, since the image of the Fermat form alone forces off-diagonal entries zero and all diagonal entries equal. A sufficiently small perturbation can be balanced by the implicit function theorem as in the cited argument, since the derivative on traceless Hermitian directions is twice the real Gram matrix of the infinitesimal images.

For a nonscalar finite-order element the codimension of its fixed locus on the Grassmannian is at least the number of dimensions missed by its largest eigenspace on $P^*$. This is the [multipartite cut bound](../all-pairs/Orbit.md#1-a-choice-of-point). Varying two exponents at letters with distinct eigenvalues, a string of length $j+1$ misses at least $\lfloor(j+1)/2\rfloor$ entries. Thus the codimension is at least
$$
      \sum_{j=0}^s\binom{s-j+d-3}{d-3}\lfloor(j+1)/2\rfloor>d^2-d.
$$
At $d=5$ the sum is $24$. For $d\ge6$ use at least a third of all entries in strings of length two or more. These give a bound at least $D_d/6>d^2-d$ by the binomial ratios. Each conjugacy class has dimension at most $d^2-d$, and countably many proper closed subsets cannot fill the perturbation neighborhood. Choose before balancing outside those closures and inside the required open sets. The balanced plane has closed affine Plücker orbit. By polar decomposition and convexity a projective stabilizer of a balanced vector with zero infinitesimal stabilizer is unitary, hence here in the finite stabilizer. This proves the claim.

Put $u=\gcd(d,sk)=\gcd(d,k)$. Let $z$ be the chosen Plücker vector. On a polynomial module $L$ of core degree $e$, whenever
$$
                   e+sk l\equiv0\bmod d,\qquad l\ge C_{d,k}(1+e),
                                                                    \tag{I1}
$$
invariant tensors with coefficients of degree $l$ on the Plücker cone evaluate onto $L$ at $z$. Indeed the affine stabilizer is $\mu_u$, and $u\mid e$. Each product of $u$ matrix entries descends to the closed orbit and extends as a polynomial in the Plücker coordinates. Fix such extensions. Express $gz\mapsto gv$ for arbitrary $v\in L$ by these products at degree cost $O_{d,k}(e)$, and average to impose equivariance. Each homogeneous part has the congruence in (I1) by central scaling. Invariant degrees nonzero at $z$ generate $(d/u)\mathbb Z$, since scalings preserving every invariant must come from projective stabilizers by separation of closed orbits. Thus every sufficiently large multiple of $d/u$ is available by the numerical semigroup argument. Homogenize all parts using invariants of value one at $z$. This proves (I1) by the same descent as in [single-form evaluation](../pair-compression/Lift.md#2-a-single-form-of-degree-two-below-dimension).

For large multiples $y$ of $d$ the rectangular core invariants of width $y$ have dimension at least
$$
                          c_{d,k} y^{k(D_d-k)-(d^2-1)} .           \tag{I2}
$$
Use [the rational function count](../linear-sites/Proof.md#6-counting-the-independent-copies) on the Grassmannian. It supplies $k(D_d-k)-(d^2-1)$ algebraically independent invariant fractions of maximal minors. Clear matching degrees by products, varying each exponent in a short linear interval. Fill to $y$ using the degrees just obtained, which contain every sufficiently large multiple of $d/u$. Finally at each smaller height $h$ we can use a nonzero invariant of some positive rectangular width, by [balanced planes in a symmetric power](Planes.md#2-balanced-planes-in-symmetric-powers). We may make these widths common and divisible by $d$ by taking powers.

## 2. Growing dimensions

We state the version of [tuple interpolation](../uniform-pairs/Forms.md#1-statement) needed here. Let $f$ be a growing dimension and $s=f+c_0$ with a fixed integer $c_0$, possibly negative. For fixed $h\ge1$ put
$$
   R=\operatorname{Sym}(\operatorname{Sym}^s\mathbb C^f\otimes\mathbb C^h),
   \qquad G=\mathrm{SL}_f\times\mathrm{SL}_h .
$$
On a polynomial representation $L$ of degrees $(e,m)$ with first-group weights bounded above entrywise by $D$, generic evaluation of $(R_t\otimes L)^G$ is onto $L$ when
$$
     t\ge C_h(D+m)+P_{h,c_0}(f),\qquad
                   f\mid st+e,\qquad h\mid t+m ,                   \tag{I3}
$$
for some constant and polynomial. Here $t$ is degree in the forms.

We give the changes to the cited argument to check the dependence on $s$. In [the sum-of-powers step](../uniform-pairs/Forms.md#2-evaluation-on-a-sum-of-powers) use $f$ directions, $M=(st+e)/f$, and require $\eta_i\equiv M\bmod s$ for the weight being prescribed. For $h=1$ also require the permutation character $\operatorname{sgn}^M$. The least $v\ge D$ with this residue satisfies $v<D+s$ for integral $D$. The counts
$$
           n=(M-v)/s,\qquad b_i=(v-\eta_i)/s,\qquad N_i=n+b_i
$$
have sum $\sum N_i=t$. Under $t\ge 200h^2(D+m+f(H+f+|c_0|+2))$, where $H$ is the polynomial ordering cost in that step, one has $.9t/f\le n\le N_i\le1.1t/f$ eventually using $e\le fD$ and $s/f\to1$. Thus $0\le b_i\le n$. The ordering tests fit since $s\ge2+5\lceil\log_2 f\rceil$ eventually. Fill to $sn$ determinants and use the $s b_i$ remaining slots at each index. The permutation sign at $h=1$ uses $M-v=sn$, and the groupings of $h$ rows at $h>1$ need just the displayed bounds.

In [the minor step](../uniform-pairs/Forms.md#3-reaching-every-weight) use $s-1$ switches between exponents three and four and one order marker of exponent two per directed path edge, in the flattening of degrees $2,s-2$. The minors have size $f+1$, and the difference to be corrected has sum zero modulo $s$ because $fM-e=st$. This step costs $t_0=(f+1)s(f-1)$ in form degree and increases the two bounds by at most $s t_0,t_0$. Apply the preceding step to the translated span as there, decreasing $t$ by $t_0$. The leading coefficient at the common perturbation is the prescribed vector. This proves (I3) with the indicated linear term plus a polynomial, with no coprimality assumption.

We use two consequences.
* At a trivial $L$ choose $t=hw$ with $w$ a sufficiently large multiple of $f$ of polynomial size. There is a nonzero core invariant of rectangular width $w$ on $h$ forms. This applies both at $f=d$ and at $f=d-i$ for every fixed $1\le i\le r-1$, always with $s=d-1$.
* For a torsion-free graded equivariant $R$-module with a polynomial subrepresentation $L$ in degrees $(e,m)$ and core spread at most $D$, (I3) gives
$$
                    \dim(R_t L)^G\ge
               \frac{\dim L}{(e+1)^{f^2}(m+1)^{h^2}}.              \tag{I4}
$$
This is [the module argument](../uniform-pairs/Forms.md#4-consequences). Subtract the smallest core part on each irreducible first, changing $e$ by a multiple of $f$. The coefficient matrix of a basis of evaluated invariant tensors is invertible over the fraction field. Torsion-freeness then bounds the number of independent copies of that type, and matrix Cauchy bounds the sum of squared type dimensions by the denominator in (I4).
