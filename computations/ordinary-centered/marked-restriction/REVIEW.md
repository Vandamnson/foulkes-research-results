# Internal review

Developed with OpenAI Codex. The scope is the marked restriction and its correction, with no assertion of priority. Independent review and formal verification are pending.

## Checks on the argument

1. Restriction comes from a symmetric class modulo the product of the first coordinates. Agreeing pairwise is sufficient here by the monomial description of this particular union of coordinate hyperplanes. In the chart at the second site, rescaling the first one gives the factor $t^b$ in the comparison. The substitution in (1) uses a plus sign.
2. The coefficient at one site uses degree in an independent variable before centering. In centered coordinates this is projection along $l_i$, with its orthogonal complement giving precisely the other centered sites. The top branch uses the maximum transverse width, so there is just one residual diagram.
3. For $x=1$ it is necessary to handle the common intersection in (6). In the empty-complement case the sign on the stabilizer rules it out for $n\ge3$. At $x=0$ averaging need not be injective. In (4) the incoming rank and the column cohomology are both subtracted.
4. The lift obstruction in (7) involves the reflected shape at degree $b-1$. It vanishes if that shape is illegal, including when the second and third rows tie at $b$. In (8) the sign exponent is $b$, and the centered representation has dimension $a-1$.
5. The derivative in Section 6 commutes with raising into $X$ and within the transverse alphabet. The output imposes no further raising condition between the scalar and transverse variables. The dimension obstruction applies exactly to this proposed target.

A second internal reader checked Sections 1–6, including the adjoint and the alternating complex. We changed the reference for (7) to a statement displaying the degree shifts explicitly.

## Reproduction evidence

* [Boundary](boundary.txt) tests 3,230 labels with $m\ge a-1$. There were 785 nonzero corrections, removing a total of 1,714 dimensions. In 85 tests at ties, using the full dimension at one site for the odd correction would have overcounted.
* [Row and gap](row.txt) checks 3,880 labels, including 3,776 at $B=b$ and 272 with $m<a-1$. The sets overlap. The first-cohomology correction removes 14 dimensions.
* [Extension](glue.txt) solves the simultaneous derivative, raising, pole and reflection equations directly in 511 examples. It uses averages over sites, so singling out the top site gives the sum over choices divided by the common number of sites. In the midpoint equations $2^{|\nu|}$ clears the denominators. The pole, overlap and lift corrections remove 85, 475 and 95 dimensions respectively, with 804 surviving.
* [Four obstructions](obstruction.txt) verify the table by exact Schur calculations. The source increment in the third row is one, although the full source multiplicity is two.

These finite checks support the proofs. They do not determine the rank of the derivative on arbitrary labels.
