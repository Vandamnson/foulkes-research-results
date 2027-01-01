# Internal review of the two-row shifts

These are working results developed with OpenAI Codex. The review is internal and includes a separate agent derivation of the pairing certificate. Outside mathematical review and formal verification are pending.

## Checks on the arguments

* The binary degree is $A-B$ after removing the power $X^B$. Evaluation at $(1,0)$ detects a zero whole contraction because the identity holds in all site variables and can be translated. The generic minor is taken over the fraction field, so the input coefficients may themselves be functions of the binary coefficients.
* In the one-box kernel calculation the two extreme coefficients eliminate denominators. Dividing a highest vector by $Q$ preserves the highest condition whenever the division exists. The kernel at zero gap is the full highest space.
* The first-order perturbation sends different right chains into different residue classes. For order four two middle choices at $n=11$ give zero pairings. The replacement $s=4$ works simultaneously for every chain at each exceptional degree.
* The degree bound for the product binomial basis uses the loss of $d$ degrees after $d$ differences. Values with arguments beyond a chain are polynomial evaluations of falling factorials. This is important for short chains.
* In the estimate for all even orders, the moment bound uses the rounding error $n|1-2s/n|\le1$. The root estimate is used separately inside and outside the interval $[-R,R]$. The final averaging is over both ends since the weights need not be symmetric.
* For the ordinary source quotient, the divisors $x_i=0$ form a single permutation orbit. Evaluation at one divisor therefore detects divisibility by $Q$ on symmetric elements. The first-difference assertion only uses the image of a highest space in the quotient.

## Reproduction

[Run all five checks](README.md#reproduction) with assertions enabled.

| Check | Result |
|---|---|
| [Order two](certificate.txt) | 36 polynomial certificates, eight small pairings and 17,632 identities |
| [Order four](four.txt) | 9,216 polynomial certificates for positive-length chains in the indicated ranges, separate degree-zero chain tests and two changes of exponent |
| [Linear estimate](linear.txt) | Rational endpoint inequalities, 22,140 determinant coefficients, 9,216 positive pairings and 27,648 comparisons with matching counts |
| [Direct ranks](rank.txt) | 2,384 full column ranks over a prime field, hence also over the rationals for these integral matrices |
| [Characters](characters.txt) | 8,441 positive input multiplicities across both orientations, including 8,103 first-difference checks, 7,732 checks at order two and 4,791 at order four |

The rank and character grids are checks on the proofs. The polynomial certificates also verify finite algebraic steps within the proofs. There are 59 strict multiplicity drops at order one in the character grid. The calculated kernel gives an upper bound on the possible drop.

## Scope

The shifts act simultaneously on the two sequences of multiplicities. They do not by themselves order the cokernels in (8) of the [main proof](Proof.md). The unrestricted ordinary conjecture remains open in this work.
