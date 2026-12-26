# Hook deficits and hook excesses

We use the notation of the [main proof](Proof.md). For $g\ge1$ take odd $b\ge5g+10$, $e=0$ and
$$
                  \sigma=(g+1,1^{2g+1}),\qquad
                  \theta=(g+3,1^{2g+1}) .
$$
The first $a-1$ rows of $\lambda$ are obtained by putting the excesses above $c=b+1$, then the unchanged rows, then subtracting the deficits in reverse order. Append a zero. The two lengths sum to $4g+4\le b-2$ and $v-h=2$, so these are partitions of $ab$. The size parameters are $h=3g+2$ and $v=3g+4$.

**Proposition.** For this family $S=1$. When $g=8j$ with $j\ge1$, one has
$$
                               T\ge j+1 .
$$
This includes the first odd width $b=5g+11$ in the range for such $g$. There $b<h+v+1$, even below the earlier sufficient threshold for source stabilization.

## 1. The source

Here $\ell=2g+2$. The right side of [equation (2)](Proof.md#2-the-matrix-model-and-the-one-letter-limit) vanishes, so $k=\ell$, $n=g$ and $R=0$. The first column uses every bracket. All $g$ spare positions are needed by the $g$ linear brackets. Thus the only list is
$$
                            (2,1)^g,\quad(1,2)^{g+2}
$$
in the order $(s,t)$. Theorem 2 gives $S=A$.

Before symmetrizing the equal brackets, the positive $Z$ tensor is
$(\operatorname{Sym}^2 Z)^{\otimes g}\otimes Z^{\otimes(g+2)}$. Its highest space for $\sigma$ is one-dimensional. Indeed the first alternating column must use exactly one position of every bracket. All remaining positions are singletons carrying the first letter. This tensor is nonzero after symmetrization within each bracket. On separate dual arguments for the ordered brackets it is a determinant times a product of first coordinates. It alternates within each group of equal brackets.

The negative $X$ tensor must therefore be taken in
$$
                         \bigwedge^g X\otimes
                            \bigwedge^{g+2}(\operatorname{Sym}^2 X).
$$
By the vertical Pieri rule the second factor must have a type from which $\theta$ can be formed by adding $g$ boxes in distinct rows. Its height is at most $g+2$ by Pieri in the full tensor power. Since $\theta$ has height $2g+2$, all the added boxes must start new rows. The only possible type is $(g+3,1^{g+1})$.

Its highest multiplicity in the exterior power is one. The required first weight $g+3$ forces one square of the first letter and $g+1$ distinct products of that letter with another. The remaining weights force precisely
$$
                   \xi_1^2\wedge(\xi_1\xi_2)\wedge\cdots
                                   \wedge(\xi_1\xi_{g+2}).
$$
Every upper raising operator either gives zero directly or repeats a wedge factor. This proves the assertion about $S$.

## 2. Freedom in the binary contraction

For $g=8j$ use the same lift through [Section 6](Proof.md#6-one-determinant-for-two-singleton-columns). The first column meets every linear bracket, so all $g$ singleton positions can be paired and $2p=g+2$. Before padding we have $D_0=4g+4$ sites from the brackets. At $b=5g+11$ there are five further sites. Larger odd $b$ only adds powers of $\Delta$.

On the leading restriction $G=W=0$, (4) and (6) give a cubic and a quintic in the directions. In place of (13) assign the same arbitrary binary linear form $L$ to the core of every linear bracket and the same arbitrary binary cubic $U$ to the core of every quadratic bracket, keeping the separate source generators as in (13). Each direction then contributes, apart from the corresponding generator,
$$
                               f=QL,\qquad F=QU
$$
respectively. We can contract separately in groups of directions using invariant polynomials. A homogeneous polynomial of degree $d$ in the coefficients of a form gives a multilinear operation on $d$ directions of that type by polarization in the forms. This operates on the coefficients of the full expression before restriction, by linearity. On restriction it evaluates to the polynomial on the common form. The number of letter positions divided by two gives its determinant exponent for any $SL_2$-invariant contraction, by scalar matrices.

Group the $g$ cubics in fours, using their discriminant each time. Use two quintics and the five padding factors for the pairing (12) of $F^2$ with $Q^5$ in degree ten. For each group of eight of the remaining $8j$ quintics use either of
$$
                I(F)=\operatorname{disc}(F),\qquad
                J(F)=\operatorname{disc}\big((F,F)_4\big)^2 .
$$
Here $(F,F)_4$ is the quadratic
$$
          \sum_{i=0}^4(-1)^i\binom4i
            (\partial_u^{4-i}\partial_w^i F)
            (\partial_u^i\partial_w^{4-i} F).
$$
This is equivariant for $SL_2$ by four alternating pairings. A degree-$d$ binary discriminant has coefficient degree $2d-2$ and is invariant under $SL_2$, as follows from the product of squared brackets on the linear factors. Both $I,J$ therefore have degree eight in $F$. These contractions with $\Delta^p$ give the required core type. At the first width the determinant exponent is $12j+10+20j+8j+2=40j+12=c$.

Set $Q=uw$. The cubic discriminant is nonzero for $L=u+w$, and the tenfold pairing is $-1/126$ for $U=u^3+w^3$. At that $U$ the quintic has distinct roots, so $I\ne0$. For $U=uw(u+w)$ one has $I=0$ while the fourth contraction of $F=u^2w^2(u+w)$ has coefficients $(864,576,864)$ and nonzero discriminant. Hence $I/J$ is nonconstant on this family. The $j+1$ products $I^i J^{j-i}$ are linearly independent over the constants, and multiplication by the other nonzero polynomial factors preserves independence. They all multiply the same nonzero source vector in the least count of positive-$X$ brackets. This proves the bound for $T$.

## 3. Finite counts

The [hook calculation](hooks.py) gives the following multiplicities by the mixed character formula. The last two columns are the limiting target multiplicity and its loss at the specified width.

| $g$ | $b$ | $S$ | $T$ | $B$ | $B-T$ |
|---|---|---|---|---|---|
| 1 | 15 | 1 | 351 | 360 | 9 |
| 2 | 21 | 1 | 8402 | 8477 | 75 |
| 3 | 25 | 1 | 139093 | 141781 | 2688 |

The counts show a loss in these examples. The growing lower bound above does not use any estimate for that loss.
