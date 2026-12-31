# Using the input symmetry in the ordinary Foulkes comparison

The [draft](Proof.md) proposes that at fixed tail $\mu$ and $a\ge 2^{40000}$, the ordinary difference is nondecreasing from $b-1$ to $b$ whenever both orders are legal and
$$
                 a<b\le \mu_1,\qquad
                 (\mu_1-a)(b-a)\le a^{3/25}.
$$
Steps above $\mu_1$ are automatic. Consequently $\mu_1\le a+a^{3/50}$ suffices for every legal step. For a shorter first row the proof gives a multiplicative gain in the target increment, even in some cases where $b$ is the first legal order. Section 6 gives a separate sufficient condition for positivity and explains which initial comparisons may remain.

[Graph.md](Graph.md) constructs highest polynomials for a prescribed permutation character. Applied to the input they account for permutations already present. [Chains.md](Chains.md) compares weight multiplicities by modifying interlacing patterns, either with that input correction or with forty pairs of rows. The onset is very large.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in blocks forty ordered_graph nonuniform recovery choices
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The six checks cover compression and reversal of interlacing patterns, diagonal interlacing on the forty pairs, the separating graph and its minors, character traces in two-row shapes, recovery of the input character, and degree choices with numerical inequalities. `tworow.py` is a shared helper. These are finite tests of the constructions. The universal bounds depend on the proofs.
