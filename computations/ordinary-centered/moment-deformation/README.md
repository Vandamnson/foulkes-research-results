# Foulkes multiplicities filtered by number of power sums

[Common presentation](Moments.md) · [Determinant proof](Height.md) · [Order checks](layers.txt) · [Marked terms](marks.txt) · [Determinant checks](height.txt)

18 December 2026. Research drafts developed with OpenAI Codex. Independent mathematical review and Lean verification are pending.

For $3\le a<b$, let $\rho$ be the tail of a partition of $ab$ and put $d=|\rho|$ and $h=\ell(\rho)$. Both ordinary multiplicities can be computed in quotients of a common polynomial ring on power sums. In a fixed transverse degree, filter by the minimum number of power sums in a product. An inequality in every associated graded piece implies the usual multiplicity inequality by addition.

**Results.** [Moments, Section 2](Moments.md) compares orders one and two in every degree and order $h$ at every height. It identifies the remaining cost with leading terms of relations that cannot be lifted while keeping a large power sum in every term. The [determinant argument](Height.md) proves the comparison separately at **every order** through $d=b+h$ for $h\ge2$. At height one the first note treats $d\le b+2$.

The determinant classifies the first relation at a given height. For $n$ centered sites it is in degree $n+h$ and has shape $(n-h+2,2^{h-1})$. A smaller determinant multiplied by ordinary powers can replace it in the comparison. The replacement matters. For every $a\ge3$ and $b=ma-1$ with $m\ge2$, identical leading relations on the two sides are impossible for the tail $(b,2)$. A separate proposed interpolation loses one copy of that same tail for every $3\le a<b$.

These are statements about the filtration and the limits of two candidate proofs. The earlier [comparison through $3a$](../triple-degree/README.md) already covers many of these labels after summing the orders. Neither obstruction gives a counterexample to ordinary Foulkes. The unrestricted conjecture remains unresolved in this work. For a proof by this route it would suffice to match the cost $G$ from [equation (3)](Moments.md) by independent relations in $E$, allowing different orders if necessary.

## Reproduction

Use Python 3.10 or later with assertions enabled. The scripts use only the standard library. Run the following with this directory as the working directory.

~~~sh
python3 -B layers.py | diff -u layers.txt -
python3 -B marks.py | diff -u marks.txt -
python3 -B height.py | diff -u height.txt -
shasum -a 256 -c SHA256SUMS
~~~

* [layers.py](layers.py) constructs the two ideals using the collision recursion, performs integer row operations in increasing order, and checks the resulting characters by an independent Weyl alternation on the original plethysms. Its four grids test 168 combinations of parameters and tails, with additional displayed examples. The bound on the height of $G$ and the intersection formula are checked separately.
* [marks.py](marks.py) checks the coefficient of each product with the two marked letters in different factors, the three-site expression for the interpolation, and the replacement construction on 66 pairs. The root-of-unity calculation uses divisibility of frequencies, with exact integers. Four small cases also check membership of the replacement and nonmembership of the original leading relation by elimination.
* [height.py](height.py) uses the Newton recurrence and determinant expansion, independently of the orbit recursion. It checks the highest equations, evaluation on centered configurations, projection to the cap, and the first nonzero order. In the examples of degree at most nine it also checks membership in the initial source ideal by the orbit calculation.

## Review points

Taking leading terms after adding the cap can change the result. This is why $(B+H)_0$ and $B_0+H$ are kept separate. The proof of the rank comparison uses the full initial ideal, including cancellations among generators. The description of the cost in terms of intersections forgets order, since cancellation can move a relation to a later order.

In the determinant proof the upper bound on possible types uses centering to eliminate a second Pieri summand. The nonzero determinant is tested in the formal polynomial ring before imposing the relations from the number of sites. Vanishing on actual centered sites is checked separately. The proof for one copy at the first possible degree does not assert independence of replacements for later multiplicity spaces.
