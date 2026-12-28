# Internal review

Status is a proposed proof in characteristic zero. This is an internal mathematical check. Independent mathematical review and proof-assistant verification are pending.

## The exterior map

* There are exactly $s+L$ points, the dimension of $W$. Fixing an exterior index set $I$ leaves $s+L-i$ points available for the roots of $F_T$. Each separating polynomial uses precisely $L-i$ evaluations. The dimension comparison uses all disjoint pairs, with the two possible choices of which set goes first.
* Pull back the contracting covector, as in (3). The projection $\pi_F$ is used on both sides of the equation, so no inverse depending on $F$ needs to have polynomial entries. The power $d/2$ lowers exterior degree by $d$ and has polynomial degree $d$ in the coefficients.
* At $e=x$ both interpolation maps are isomorphisms. Smaller twists give injections by multiplication in a free module. Larger twists give surjections by generation. Multiplication by $N_s$ uses only the surjection onto $N_b$ and does not assume a free presentation of the quotient. The direction of (4) is opposite to (5).

## Occupied sites

* When both minors use every site, symmetry permits averaging the binary factor first. An argument using full rank before averaging would fail. When at least one minor omits some site, one donor can be placed last with degree at least $s$, and all preceding donors have degree at least $s-1$.
* For (6), the lift of invariants is only needed in the images of positive Koszul positions. The kernel of the map onto the actual image after reducing modulo the pure binary generators is exactly the invariant part of that ideal. No assertion of exactness after taking invariants in an arbitrary quotient is used.
* In the shuffle formula the displacements refer to transverse indices in the Levi weight. If only part of the initial block of twos were displaced, the shifted weights would cease to be strictly decreasing. The length obstruction holds through $s=p$, including possible zero input in the last Koszul term.

## Truncation and comparison

* The constant term in (8) cannot be discarded. For positive site count the only contributing hook with second part less than two is the row, and after division that row has no two-row transverse coefficient. The constant instead contributes $(-1)^p H$. Its truncation in (9) produces exactly the hook in (7).
* If $n=p$, the alternating sum after multiplication by the symmetric series vanishes in degree $n$. If $p\ge a$, the source hook is absent and all target-only terms are genuine. For $p<a$ both hook factors in (10) use the same $W$ of dimension $a+b-p$.
* The proof uses characteristic zero for complete reducibility, the shear calculation and binary highest weights. The rank computations are separate finite tests. At $(a,b,p)=(4,7,3)$ the negative trivial summand is present only in the unweighted difference (10) at an odd gap. It does not contradict the ordinary comparison.
