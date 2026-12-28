# Internal review of the transvectant comparison

Reviewed 28 December 2026. The checks include direct calculations and an internal audit of the argument. The proof uses earlier research drafts with their own numerical dependencies. Independent mathematical review and formal verification remain pending.

## Higher indices

The first transvectant is taken in an auxiliary binary letter. A form whose derivative against $L$ is a multiple of $L$ must vanish at all its simple roots. Passing from divisibility over the function field to global sections uses a locally free quotient before tensoring and torsion-freeness afterwards. The quotient at order $s+2-i$ lies at twist two below the one being estimated. There is no generation assumption at that twist in Theorem 1.

For the relations in (4), the least exterior bracket power used is two and the greatest is $i-1$. Setting $y=z$ kills just the exchanged term, even when $i=3$. Independence follows at the largest first order present. In the sum, $c(2)$ is covered by $b(i)$ and the remaining subtractions are covered by these relations. The proof actually uses only orders from $2i$ to $4i+2$ in steps of four. The [tests](projections.txt) check just these orders on 3,374 products. For the four exceptional pairs, the extra highest product from three twists below requires $t-i\ge3$. [The check at $t-i=2$](higher.txt) uses the full infinite range of the other parameter.

## Linear factor

* The bundle on the projective line is a quotient of the constant generators. In the pushed resolution all first twists are positive. Only the two initial maps and exactness through their images are needed for (8). The Čech computation gives the entire kernel, including any extra relations that could appear after taking sections.
* The projection to the chosen line summand has degree $j$. Thus (9) has a common polynomial of degree $j-1$. The derivative of a double relation is simplified using the identity for two different input forms, obtained by polarizing the composite. This uses linearity of **both** maps over the same space of forms. In (11) every polarized letter that moves into the second factor kills one alternating bracket.
* In the transpose calculation the generator is arbitrary, so it is legitimate to test scalar-valued gradients separately. The monomial pairing removes exactly one binomial coefficient. A nonzero minor at one $\xi$ proves injectivity on a dense open set of inputs. Vanishing at the single sparse input alone would not imply polynomial vanishing.
* On a weight space, the tridiagonal operator on the first factor alone has nonzero entries between each adjacent pair of orders. The polynomial isolating a single product coordinate can consume at most $r-1$ consecutive zeros at each end. The 36 consecutive orders in (13) suffice for all 18 coordinates. The [rank checks](projections.py) alternatively use the coefficients of highest vectors lowered to each tested weight. The diagonal changes from orthogonal normalization of the product basis and the dual basis do not change column independence. Modular elimination with unit pivots gives full rank over the rationals for the tested matrices.

## Paying for a scalar once

The right side of (7) may count one copy in $L_j$ as many as three times. In (16) the lower bound is therefore three. For $10\le X\le21$ the direct test keeps any extra low-order deficits in $T_1$, and checks (16) on the product. For $X\ge22$ the top seven orders of $T_1$ are all in the Clebsch–Gordan interval. Their total is four.

When $|t-R|\le1$, $n\ge t+5\ge R+4$. The two uniform arguments meet at $6(t+2)$, which also exceeds $3(R+2)$ and the Gaussian cutoff in that range for $X\ge10$. For $5\le X\le9$ the direct check uses the maximum of all three cutoffs. At $X\le4$ it uses the separate unbounded-parameter calculation from 160. The [short exterior tests](lines.txt) use 723 finite points for $X\le4$ and 3,173 for $5\le X\le9$.

The theorem concerns the ordinary multiplicity comparison. It gives no injectivity statement for the canonical map and makes no assertion about a tail consisting only of threes.
