# Filling the three-column case with a frame of pair variables

[Main proof](Proof.md) · [Normalization and lifting](Slice.md) · [Internal review](REVIEW.md)

Fix integers $r\ge2$, $g\ge1$. Take $b=a+g$, $d=r+g$ and $c=b+r-2$ even. For $d\ge5$ the proposed comparison for all sufficiently large $a$ is
$$
        \sum_{i\le a-r}(c-\lambda_i)_+
                     +\sum_{i>a-r}\lambda_i\le\eta_{r,g}a
        \quad\Longrightarrow\quad
             [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
Here $\lambda\vdash ab$, with zero padding. The deficit through row $a-r$ and the total size of the last $r$ rows are counted. There is no upper-excess condition. In particular all $r$ bottom rows can be empty. The onset and positive allowance are nonexplicit and can depend on the gap.

The [pair filtration](../pair-compression/Proof.md) handles a positive linear number of boxes beyond $c+3$. With few such boxes, most of the sites use one of three kinds of pairs. Using them for interpolation gives [Theorem 1](Proof.md#1-ordinary-comparisons), which also applies at $d=3,4$ with the extra cost of boxes beyond $c+3$. The argument uses a space of leading components to allow multiplication by pairs before returning to genuine solutions.

A [separate vanishing test](Proof.md#7-a-necessary-inequality-and-a-positivity-criterion) allows arbitrary gaps. For $r=2$ and even $b$, the source vanishes if the last two rows are empty and $\lambda_1\le b+3$. At the boundary the paper gives an [exact formula](Proof.md#8-exact-formula-at-equality). For the [three-empty-row family](Proof.md#6-a-positive-family-at-gap-one) at gap one, the first four source multiplicities are $1,5,28,190$ and the asymptotic comparison gives a proposed gain of at least $C a^{54}$.

Research draft developed with OpenAI Codex. Independent review and formal verification are pending. The unrestricted ordinary conjecture remains open here.

## Reproduction

Run in this directory in the repository with Python 3.10 or later, the standard library and assertions enabled. The signed checks import the [earlier site operations](../uniform-pairs/operators.py).

```sh
set -eo pipefail
for name in pivots blocks leading weights equality
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [pivots](pivots.py) computes the six translation ranks at frames in dimensions three through six. It checks the operator brackets on 272 generators for one later and one deficit index in dimension three.
* [blocks](blocks.py) forms the simultaneous pivot systems in the exterior algebra at the ternary frame. Both products with their finite geometric inverses are checked.
* [leading](leading.py) contracts the top wedge of 15 triples after passing to order zero at the chosen frame. It also uses three contractions on full polynomials to compare multiplication before and after contraction at four orders.
* [weights](weights.py) checks the volume identity on 441 matrices, the row label and site identities, dimension inequalities and the arithmetic for the family.
* [equality](equality.py) computes the source at equality by two Jacobi–Trudi determinants and checks six examples independently by direct exterior weight extraction at the upper odd width.

The tests check finite identities. They do not establish the asymptotic results or determine the onset.
