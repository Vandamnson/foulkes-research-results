# Internal review of the two-sided argument

31 December 2026. The argument was developed and checked using OpenAI Codex. Separate reviewer passes examined the main comparison, the two character arguments, the exterior appendix and the endpoint $t=0$. Independent mathematical review and formal verification are pending.

## Points examined

* The sign in E (1) changes with the number of columns added to clear the negative parts. E (4) requires a correction between the two auxiliary alphabets. In 541 finite comparisons with both partitions nonempty, omitting it changes the value.
* The exact character calculation was derived in two ways. In the harmonic argument the two raising and contraction costs suffice because a commutator supplies the missing contraction. There are four costs for mixed letters. The [boundary example](Harmonics.md#a-boundary-check) shows that the latter estimate can fail if its cut conditions are dropped.
* The signed multiplicity at degree $p$ has scalar weight $sp-B+N$. The auxiliary degrees can exceed $s$ and the variance bound was checked with these larger degrees. The coupling in the second cost adds one box on one side and $s+1$ on the other. The displacement bound still fits the hypotheses of the shifted matrix comparison.
* The two partitions can vary independently subject to their area constraints. For $t>0$ the remaining $t$ rows have total $st+B-N$, so feasibility requires $N\le st+B$. At $t=0$ the areas must agree and the old slot weight is zero. Both endpoints $t=0,1$ have separate finite tests.
* For exterior powers near full occupancy the small parameter in the derivative estimates comes from the missing Bernoulli occupations. The phase still uses the original order. The integral is normalized with the original power parameter even if that parameter is at least one.

## Finite checks

The [reproduction instructions](README.md) include 3,364 exact identities, 3,358 first differential bounds, 3,416 unsigned bounds, 108 coupling pairs and 101 variance checks. These are overlapping tests. The exterior checks include 157 Bernoulli density pairs and 1,007 scale tests. The large examples check hypotheses and parameter arithmetic. They do not compute the large coefficients. No unrestricted conclusion follows.
