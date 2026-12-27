# Internal review

This is a self-check of the [draft](Proof.md). Independent review and formal verification are pending.

## The leading equations

The receiver and old positions have different degrees. In the pair of old positions the derivative in each contributes the negative second derivative in the difference, with coefficient one for $x\pm t z/2$. In the swapped terms there is just one such derivative and the two arguments are reversed. The derivative has even degree in the difference. Moving the second argument past $i$ earlier sites contributes $(-1)^i$ with indices starting at zero. These two sign checks give the first equation of (6) and the terms $W_i$ in the second.

The bound on the order of $G$ at a receiver and an old site uses the same two-slot calculation as [the mixed extraction draft](../mixed-extraction/Mixed.md). The coefficient of $\langle z,P\rangle$ includes $1/2$ from the receiver. Omitting that factor would change (12). For $c\ge1$, $\alpha=(c+2)/(2(c+1))$ lies strictly between $1/2$ and one, so $1-2\alpha$ never vanishes and $1-\alpha$ is positive.

## The determinant and the smaller problem

After substitution, only one replacement per determinant can survive since two columns of derivatives in $z$ agree. Commuting the replaced column through a transfer from another site gives the negative sign in (9). For the repeated-index coefficient the number of donors is $m-(s-2)=c+1$, while for the all-distinct coefficient the two counts are $c$ and $c-1$. The omitted site on the left of (11) is the receiver. Undoing one transfer and swapping on that side gives precisely the terms on the right. In (12) the second determinant site must be different from the chosen receiver. This uses $s\ge2$.

[The earlier four-slot draft](../four-slot-transfer/Four.md) supplies two inputs. The odd-degree input is Theorem 2, applied after fixing any spectators and polarizing. The even-degree input is Lemma 5 with degrees $c,c,c-1$. No assertion about a sign away from the determinant subspace is required. At $r=1$ neither coefficient pattern supplies the argument, and Section 5 invokes [the earlier derivative theorem](../diagonal-descent/Descent.md) using the actual penultimate row. The estimate (5) is a filtration argument. It does not give one simultaneous linear map defined by choosing a vector's order.

## Finite checks

The [direct determinant calculation](polarized.py) uses a basis power in $z$ and independent basis powers at the other sites. The power associated to the missing column is used in $z$. Before substitution the sign of $f_i$ is kept throughout. The calculation differentiates the resulting monomial at each power of the determinant and compares it with the formula from (8). It checks zero coefficients as well as the surviving ones.

For [the full map check](frames.py), take $a+1$ covectors $w_0,\ldots,w_a$ summing to zero. On $E$ sum the evaluations with $w_i$ first, the remaining list in order and sign $(-1)^i$. This vanishes on $jJ$ by alternation and the linear relation. For each $j$ form the polynomial on the list with $w_j$ omitted, perturbing each other argument by an independent multiple of $w_j$. The product of all parameters gives the term from $D$ with sign $(-1)^j$. A product missing the parameter at $i$ gives the swapped term with receiver $w_i$ and exchanged argument $w_j$. Its sign in the sum is $-(-1)^j$, since reordering the list contributes $(-1)^{|i-j|-1}$ on top of $(-1)^i$. Thus the rows use exactly the signed sum of all full coefficients plus $\mathrm i$ times the difference of the full and omitted coefficients. Setting each parameter square to zero keeps every coefficient required.

The code checks primality of 10009 and specializes $\mathrm i$ to 3303, whose square is $-1$ in this field. The integer formulas for the columns and the relation evaluations admit this specialization. A nonzero determinant gives a nonzero Gaussian integer determinant before reduction. This does not require a characteristic-zero lift of an arbitrary modular kernel.

At order $r$ the projection (4) forces first row at least $2a$ by Pieri. The earlier equations (6) and (7) still hold without this lower bound. The example in Section 5 has first row exactly $2a$ after the determinant is removed.
