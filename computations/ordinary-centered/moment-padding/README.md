# Adding a variable in the ordinary Foulkes comparison

[Comparison](Proof.md) · [Geometric lemma](Padding.md) · [Matrix estimates](Matrices.md) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

Fix $r\ge5$ and let $b>a$ with $p=b+r-1$ odd. For all sufficiently large $a$ the proposed comparison is
$$
       \sum_{i\le a-r}|\lambda_i-p|\le(1+\eta_r)a
                    \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
$$
for some nonexplicit $\eta_r>0$, with zero padding to $a$ rows when needed. At the same odd reference width this omits one more bottom row than [the previous result](../odd-dual/Proof.md). [Theorem 2](Proof.md#1-result) allows more omitted rows when the deficit one below the reference is linear. The [adjacent family](Proof.md#6-an-adjacent-family-on-the-two-deficit-columns) has positive source and begins at $(a,b)=(152,153)$. The threshold for the comparison is unknown. The full ordinary conjecture remains open in this work.

The [geometric argument](Padding.md#1-statement) applies to tuples of forms of degrees at least three with at least two rows and positive definite core and row moments. After adjoining one variable and multiplying each form by it with norm preserved, a neighborhood of the resulting moments is attainable subject to the trace identity. The neighborhood includes changes that free up a positive share of the row degrees for interpolation. No uniform radius across dimensions is asserted.

## Reproduction

Run from this directory using Python 3.10 or later with the standard library.

```sh
set -eo pipefail
for name in moments roots dimensions allocation family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Record | Scope |
| --- | --- | --- |
| [Moments](moments.py) | [Log](moments.txt) | Two preimages with matching moments and different ranks, in 500 degrees |
| [Weights](roots.py) | [Log](roots.txt) | Transverse dimension and stabilizer roots on 76,230 tuples and directions |
| [Dimensions](dimensions.py) | [Log](dimensions.txt) | Cyclic orbit bounds, derivative supports, reserved coordinates and dimension gains |
| [Allocation](allocation.py) | [Log](allocation.txt) | Bottom differences, row budgets, list sizes and core congruences in 6,000 samples |
| [Family](family.py) | [Log](family.txt) | Exact Weyl alternation and derivative rank, then sizes and weights for 10,000 members |

These checks test ingredients. They do not certify the general proofs.
