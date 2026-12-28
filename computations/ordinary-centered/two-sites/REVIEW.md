# Internal review

The [proof](Proof.md) is a research draft. Independent mathematical review and formal verification are pending.

## Reduction and indexing

* The shift in (5) retains the $h=-2$ term. It supplies part of the coefficient at $j=0$. Omitting either negative twist changes the hook calculation. The resolution in (4) starts one index after the vanishing line cohomology at $i=l$, so its two initial shifts are $M-w+2$ and $M-w$.
* The Euler extension in (6) changes the negative twist at $h=-1$ on the second projective factor into the sign $(-1)^i$. For $i>w$ that signed term is the only one left. At $i=w$ the first twist of the resolution on the last factor can be zero. The extra positive twist used to cover a scalar is required just at $i=1$, where $w\ge2$ suffices.
* In the hook identity $A_j$ has upper Gaussian index $N=M-t-1+D$. The reflection uses $j=Q-1,P-1$ with $Q+P=D$, hence the sum of the two indices is $D-2$. After this reflection every consecutive step has $v-u\ge3$.
* In (11) only the average with the inverted identity is used as a character. The three Laurent coefficient differences have matching parities with $\alpha=-(\delta\bmod2)$. A reduction of the multiplier to $[N]$ or $[N+1]$ happens at most once. The proof checks that the transition and the restoration of the multiplier both lie in the range of Lemma 4 when needed.

## Exact calculations

* The [finite hook sweep](check.txt) checks 232,548 triples and 550,255,628 coefficients, with 412 negative scalar multiplicities before compensation. The 20 sampled digests use the two Gaussian products directly. In the finite check no sign of a modular intermediate is used.
* The [low-degree families](rays.txt) allow a scalar deficit if it is compensated by the multiplicity at two. The additional cuts in the residue argument track this second multiplicity. All other unbounded pairs in the narrow range pass [the stronger test](strips.txt) without compensation. The negative-argument bounds in that test also cover subsets from an earlier strip whose constant shift overlaps the present strip.
* The [Gaussian test](shifts.txt) covers 23,210 pairs before the analytic cutoff. The estimates beyond the cutoff use rational bounds with $\rho=0.53$. The [small exterior check](exterior.txt) includes 1,330 differences, with 21,230,372 comparisons that involve two weights.
* The [direct identities](identities.txt) include 405 second-site decompositions and 216 further hook tests, including the zero-tail threshold. These checks do not replace the proof for arbitrary parameters.

The original two-site lower bound is sufficient for ordinary positivity. A failure of the remaining test (2) alone would give no counterexample to the conjecture.
