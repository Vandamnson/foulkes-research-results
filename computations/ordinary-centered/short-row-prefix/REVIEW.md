# Internal review

The [finite improvement](Receivers.md) changes Sections 8 and 9 of [the marked transfer proof](../binary-minors/Minors.md). The argument and its numerical consequences received internal checks. Independent mathematical review and formal verification are pending.

## Dependencies and proof checks

1. The earlier finite argument through its formula (15) needs the first prefix test, the column condition and the size bounds. In particular the loss from the $p$ marked forms and the $g$ substitutions in its Section 6 is covered by $N$. Those steps do not require the old quadratic term in $l$.
2. The new part starts by finding a nonzero evaluation with all the exceptional donors contributing $N$ letters apiece. The initial receiver degree used there is bounded by $LH+(l-1)N$. Contracting fixed first exponents cannot merge two different monomials at the same set of slots.
3. After choosing the plane one returns to the original tensor. The partially filled receivers must retain independent arguments. A common specialization witnesses nonvanishing. The full set of independent evaluations is needed when applying (15). At this point one fixes further letters only at the ordinary donors outside the exceptional set. No injectivity on the exceptional donors after projection is asserted.
4. In the first failed round on the remaining donors the starting degree of the receiver is $h$ and each donor has degree at least $k+C-N+1\ge k+h$. The bound on first exponents is pulled back only across earlier rounds, costing at most $N-1$ per donor. The adapted basis leaves each first exponent unchanged. The earlier first prefix test contradicts the resulting nonfirst count.
5. The second strict inequality in the [main note](Proof.md) uses a ceiling even when the quotient is integral. The endpoint maximizes the first margin for $m\ge l+1$ by monotonicity of the deficits. For smaller $m$ the test keeps the entire maximum. Equations (7) and (11) include the possibility that there is no admissible positive index.
6. In (10) the parameter $l$ is chosen after the cutoff. Both the cost $lN$ and the penalty $V/l$ enter the bound, and the ceiling adds at most $N$. The example families have nonzero source by averaging real squares before multiplication by any additional factors.
7. The asymptotic deductions separately use the [polynomial gap estimate](../corner-response/Proof.md), [clipping](../clipped-variance/Clipping.md) and [covering](../all-height-excess/Cover.md). We checked their hypotheses and the deductions in Section 5, including the conversion from $\log a$ to $\log K$ or $\log w$ using (9). This review does not certify the earlier analytic proofs or their dependencies. No external reduction of the asymptotic conjecture is used in deriving the new bounds.

## Reproduction checks

* [Prefix](prefix.py) compares (4)–(7) and (11) with direct summation of the strengthened conditions on 4,765 diagrams and parameter choices. The data include 888 and 1,503 ties at the respective strict inequalities, negative individual deficits, and padding beyond the height.
* [Examples](examples.py) checks the numerical example, six one-unit boundary tests, and 437 members of the family in Section 3.
* [Early transfer](early.py) tests both sets of constants at the example and checks 2,401 even parameters of the separating family. Its bounds for the old tests use inequalities uniform over their choices of indices.
* [Contractions](contractions.py) compares partial binary receiver tensors with direct evaluations on small three-letter inputs, including both vanishing and nonvanishing results. It also checks 4,500 sets of numerical parameters for (10), including 1,800 strict reconstructions of a successful prefix.

These computations use exact arithmetic. The contraction tests are limited to the reordering identity.
