# A continuous symmetry with three short rows

There is a genuine obstruction to extending the **regular moment step** of this construction to all even $b$ with only three short rows. It concerns the specified representation and limiting label. It gives no sign for the ordinary multiplicity difference.

## 1. A positive source with central row moment

For $v\ge2$ put $b=24v$, $a=b-1$ and
$$
                \lambda=\big((b+2)^{21v-2},(b-2)^{3v-2},18v,18v,0\big).
$$
The counts sum to $a$. The excess on the first two blocks after subtracting $b$ is $36v$, balancing the bottom three deficits. All parts are even, so $S\ge1$ by [squaring flag minors](../sliding-window/Proof.md#5-positive-source-at-the-lower-endpoint).

At $r=3,L=K=2$ the interval cost is zero. For the reference $p=b-2$ we have $d=1$, $t=3$, $f=4$ and $h=k=4$ in [the signed model](Proof.md#3-the-two-parities). The row moment is $(7/8)I_4$ in the limit, so all the distance tests are strict. The initial commuting representation, suppressing a core determinant, is
$$
             (F\otimes\bigwedge^2 U)\ \oplus\
                   (\operatorname{Sym}^3 F\otimes\bigwedge^4 U),
                     \qquad \dim F=\dim U=4 .
$$
The dimension estimate of the comparison would also be insufficient here, giving $R-R_0=44-12=32$ against a loss of $34$.

## 2. Failure of submersion

**Proposition.** At every vector in this representation with scalar row moment, the derivative of the moment map to the full pair of Hermitian matrix spaces fails to be onto.

Choose a volume on $U$. Then $E=\bigwedge^2 U$ has dimension six and carries the nondegenerate symmetric bilinear form $B$ given by exterior multiplication into that volume. The infinitesimal action
$$
                     \mathfrak{sl}(U)\longrightarrow\mathfrak{so}(E,B)
$$
is an isomorphism. Indeed it preserves $B$ and is injective, as is seen by applying an infinitesimal matrix to all basis pairs. Off-diagonal coefficients must vanish and all pairwise sums of diagonal entries must vanish. The two dimensions are fifteen.

For any vector $v$ in the displayed representation the quadratic exterior block uses at most four vectors of $E$, obtained by contracting the $F$ coordinate. Let $A$ be their span. There exist two independent elements $x,y\in A^{\perp_B}$. Then
$$
                        z\longmapsto B(x,z)y-B(y,z)x
$$
is a nonzero element of $\mathfrak{so}(E,B)$ killing $A$, even when the restriction of $B$ to $A$ is degenerate. Its preimage $X$ in $\mathfrak{sl}(U)$ kills $v$ because the other row representation is the determinant.

For scalar row moment the expectation of $[X,X^*]$ vanishes. Since $Xv=0$ this gives $\|X^*v\|^2=0$, using the induced actions in the tensor metric. Thus a nonzero traceless Hermitian direction, either $X+X^*$ or $\mathrm i(X-X^*)$, kills $v$. The derivative of its moment component in any direction is zero by differentiation of the quadratic expectation. The determinant factor on the core has no effect on this argument. $\square$

The argument works in every core dimension at most four for these two exterior sectors. For five core letters the orthogonal complement may have dimension one. The [four-short-row comparison](Proof.md#5-a-positive-family-at-the-full-exterior-power) uses that next dimension with the same limiting row moment. Taking [row invariants first](Invariants.md) gives a comparison for the three-row family despite this obstruction.
