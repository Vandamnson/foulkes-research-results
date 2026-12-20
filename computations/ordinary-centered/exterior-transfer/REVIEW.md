# Internal mathematical review

These are author checks and directions for independent review. No formal verification or independent review is claimed.

## Reduction and adjoints

The one-determinant reduction and the two-slot operator were already used in this project's earlier adjacent investigation. The argument in [the manuscript](Exterior.md) supplies the reduction to keep the precise ranks and sign conventions visible. The present test acts on the exterior relations. The derivative $D$ acts on the exterior input. Their domains differ.

* In the original problem the reduction is made in dimension $a$. Only after taking the multiplicity at $\mu=\lambda-(1^a)$ do we pass to smaller dimensions. Arbitrarily reducing dimension before factoring a determinant could lose the entire type.
* The signs of the omitted minors imply that the relation module after removing the determinant has alternating symmetry. In (4) all slots enter the alternating tensor, including the slot paired against its coefficient. Injectivity of $j$ uses the ambient dimension bound.
* The two-site transfer is an isomorphism in (5) for $c=a$, by the degree exchange and the positive commutator. For $c>a$ existence of a preimage is an extra test. Only right inverses of the adjoint are invoked in (6).
* Applying $D^*$ to (6) differentiates the explicit high letter once. Every term where the letter is untouched vanishes, since $T$ has high degree $a-1$. With alternating $T$, swapping the high slot with a low one contributes a minus sign. These two facts give $D^*Lj=0$. The generic inverse in Section 3 uses this identity before passing to the quotient.

## Coefficients and support

* In (9), on polarizing the term with $k$ exchanged factors one divides by both $\binom ak$ and $\binom{a-1}k$. Thus the integer implementation scales by the least common multiple of the numbers $a\binom{a-1}k$. [The check](reverse.py) applies the forward transfer to every inverse column used and compares the evaluated exterior column with a second computation using (8).
* For (2) the whole support cone is closed, by contraction rank. The argument takes a leading weight vector inside the kernel and this cone. Degeneration can lower the support dimension. This is why both dimensions $a+1$ and $a+2$ must be excluded after taking the leading term.
* The coefficient at $u=e$ detects an upper unitriangular fixed vector. It need not detect an arbitrary vector. For support dimension $a+2$, the nonzero columns of the map $K\to V$ in (10) have distinct marked letters and omitted monomials. The shared exponent difference is nonnegative because at least two letters occur.
* In (11) the newly created product is assumed outside $K$. The resulting wedge has exactly three missing members of $K$. Only one can be an omitted monomial, so a second summand cannot cancel it. In the exceptional set with $z,yz$ the two remaining coefficients have equal absolute input weights. The magnitude from the $x$ term is less than $1/a$, and the magnitude from the $y$ term is $1/(a-1)$.
* The extension to $h=a+2$ would already fail for $j$. Also, $a=3$ has an actual kernel of $Lj$ on three letters. Neither example is a failure of the ordinary inequality.

## Reproduction details

[Support enumeration](support.py) uses ambient dimension $a+1$. Every smaller support embeds by using the first letters. It generates sets by adjoining a monomial only after all its direct predecessors under simple replacements have been included. This enumerates all stable monomial sets by linear extension. Injectivity of the combined raising and evaluation equations is checked separately on each set by full column rank modulo 10009.

[The reverse calculation](reverse.txt) checks the composite and its compression in specific weights. Matrix entries are integral after clearing the common denominator. The compressed matrix uses the adjoint for the exterior monomial normalization, up to a global nonzero scalar. A nonzero pivot minor over the prime field gives a characteristic-zero lower bound. Each free coordinate yields a rational candidate, cleared and multiplied by the original integer matrix. The distinct free coordinates make the resulting null vectors independent. The check on the gradient equation uses only the modular rank lower bound together with the inclusion of the known image, which has the stated dimension by injectivity of $D$.

All computational evidence is supplementary. The support theorem, its rank consequence and the two boundary examples have proofs in the manuscript.
