# Unrestricted bottom rows at the lower even width

[Proof](Proof.md) · [Dimension estimate](Counts.md) · [Binary pencil](Pencil.md) · [Internal review](REVIEW.md)

For each fixed $r\ge2$ the proposed bound for $\lambda\vdash ab$, $b>a$ is
$$
            \sum_{i\le a-r}(b+r-2-\lambda_i)_+\le\eta_r a
                  \quad\Longrightarrow\quad
               [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
for all sufficiently large $a$ with $b+r-2$ even and $r+b-a\ge5$. Here $\eta_r>0$ and the onset are independent of $b$, with no explicit values. Use zero padding for short partitions. There is no condition on the bottom $r$ rows or on how the excess is distributed.

In the [earlier estimate](../growing-pairs/Proof.md) a large bottom could exhaust the allowance. The argument here carries part of the required weight on the nonempty sites. Their mean weight cancels the traceless part of an auxiliary weight before projection. For two equal bottom weights the finite-dimensional construction uses a binary form obtained by varying a hyperplane. [Two adjacent examples](Proof.md#5-two-families-with-positive-source) have positive source multiplicity and bottom size proportional to $a$.

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification are pending. This does not resolve the ordinary conjecture outside the stated region.

## Reproduction

Use Python 3.10 or later with the standard library from this directory of the repository. The trace calculation imports tensor operations from [the earlier Casimir check](../full-rows/casimir.py).

```sh
set -eo pipefail
for name in pencil trace return_rank budgets families
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Pencil](pencil.txt) evaluates a determinant tensor on four mixed quintics, checks the pencil under basis changes and computes its discriminant. The orbit counts include the four-dimensional hyperplane case.
* [Trace](trace.txt) checks compressed traces, the two block means and the contribution of exchanges between blocks on small Schur spaces.
* [Returning the rank](return_rank.txt) tests projection followed by multiplication and restriction in a binary model using exact rational arithmetic.
* [Budgets](budgets.txt) tests the coordinate capacities, the difference assignments and the determinant congruence.
* [Families](families.txt) checks the two explicit highest-weight products on a real Vandermonde list.

These computations are finite diagnostics. They neither verify the asymptotic quantifiers nor independently check all earlier lemmas.
