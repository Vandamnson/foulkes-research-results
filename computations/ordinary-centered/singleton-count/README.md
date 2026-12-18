# Site increments when the first row dominates

Local drafts prepared with OpenAI Codex, 15 December 2026. Independent mathematical review and formal verification remain outstanding. The full ordinary Foulkes conjecture is open in this investigation.

For a fixed list of $d\ge2$ rows $\mu$ after the first, put
\[
 N=(\mu_1\cdots\mu_d)^{1/(d+1)},\qquad R=\max(1,\mu_1/N).
\]
The [theorem](Theorem.md) gives eventual strict ordinary comparison for arbitrary $b>a$ if $\liminf\mu_1/a>1$, $N=O(a)$, $R=o(a)$, $\liminf\mu_d/N>0$ and the sum of all subsequent parts is $o(N)$. This allows unbounded height. Earlier results include [two large leading rows](../large-leading-rows/Theorem.md) and the [disjoint subset calculation](../disjoint-cycles/Subsets.md).

## Proof guide and attribution

[Peng's preprint](https://hexagonmath.org/pdf/2612.01518v1) treats fixed dimension. We use his finite horizontal strip bound in [Lemma 2.2](https://hexagonmath.org/pdf/2612.01518v1#page=5), the strategy of varying the number of nonsingleton sites and the two product constants in [Section 7.3](https://hexagonmath.org/pdf/2612.01518v1#page=19). The derivations here first extract a smaller Schur label of potentially growing size and length, then use a fixed number of spatial variables. The full signed coefficient in those variables matters even for the leading exponential estimate.

1. [Integral](Integral.md) controls the change in the signed smaller coefficient under a change of cap and proves a local formula at a tilted count.
2. [Strip](Strip.md) prices the actual horizontal strip when $N/R$ grows faster than $\log N$. Charging the entire strip at the cheapest price could lose the gain on nearly tied rows.
3. For $N/R=O(\log N)$ tending to infinity, [Count](Count.md) treats a binding count constraint by taking the difference before inversion. [Pole](Pole.md) handles the complementary range by separating a single geometric factor. The normalized count has a nonnormal limit and the estimate controls the difference of multiplicities even if the two multiplicities are close.
4. [Bounded](Bounded.md) treats bounded $N/R$. At the transition, (3) and (4) give separate increment formulas to error little-oh of the common small scale. Their strict sign uses $C_+>C_0$.

## Checks

After extraction keep sibling directories together and run in this directory with assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The default uses the standard library. The inherited tests also use NumPy, SciPy and mpmath. [Archive builder](package.py).

* [increments.py](increments.py) uses a cycle recurrence and Weyl extraction. Its [record](increments.txt) covers 19 pairs of increments, 565 strip summands and three independent direct expansions after removing the first singleton.
* [products.py](products.py) checks 32 exact rational cancellations, 20,997 strip inequalities and 325 rectangular distribution identities. Its [record](products.txt) also compares the two product constants and the shifted first-axis distribution with their limits for one choice of secondary radius. That diagnostic uses a deterministic secondary count shift and does not evaluate a full multiplicity.

These are finite checks of steps in an asymptotic proof. They give no uniform threshold.

