# Long binary strings and two-column tails at every gap

The [proof draft](Proof.md) proposes the ordinary comparison
$$
             [s_\lambda]h_b[h_a]\ge [s_\lambda]h_a[h_b]
$$
for $a\le b$, $\lambda=(A,B,\nu)\vdash ab$, $\lambda_3\le2$ and $|\nu|\ge a-2$. All valid first two rows are included. The auxiliary comparison for the occupied part at odd gaps at least three also covers arbitrary area if there are at least three ones in the tail.

For example, for every $r\ge3$ take $a=2r+2$, $\nu=(2^r)$, $b\ge a$. Then $|\nu|=a-2$. For odd gaps the earlier cutoff on $a+b-2r-4$ no longer enters.

The central ingredient is Theorem 2. For every odd $L\ge259$ and $1\le j\le(L-1)/2$, multiplying the difference of the $j$th and $(j-1)$st exterior powers of the binary irreducible of dimension $L$ by $\operatorname{Sym}^p(\operatorname{Sym}^n\mathbb C^2)$ gives a genuine character when $n\ge5$ and $p\ge L+1$. [The earlier splitting](../two-column-splitting/Proof.md) provides the specific comparisons required in the application for smaller $L$.

Independent mathematical review is pending. See the [internal review](REVIEW.md) for dependencies and limits. The unrestricted conjecture remains open in this work.

## Reproduction

Use Python 3.10 or later with the standard library and assertions enabled. Run in this directory in the research checkout, with sibling directories in place.

```
set -eo pipefail
for name in tails arcs short checks
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

- [tails.py](tails.py) verifies the rational estimates in Lemma 4. See [tails.txt](tails.txt).
- [arcs.py](arcs.py) checks the principal interval constants. See [arcs.txt](arcs.txt).
- [short.py](short.py) certifies both unbounded short ranges using polynomial expansions, and checks the finite remainders. It imports [the partial fraction routines](../binary-concavity/narrow.py). See [short.txt](short.txt).
- [checks.py](checks.py) verifies the small highest weights used in Section 6. It also checks the endpoint inequalities and full products at selected large dimensions and compares the [splitting calculations](../two-column-splitting/splitting.py) to transverse extraction in small examples. See [checks.txt](checks.txt).

The first three scripts and the elementary small highest weights are part of the proof. The additional large-dimension and ordinary comparisons are consistency checks.
