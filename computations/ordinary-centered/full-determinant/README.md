# A projective complex for the complete adjacent transfer

[The projective calculation](Proof.md) gives a proposed alternating formula for $[s_\lambda](h_{a+1}[h_a]-h_a[h_{a+1}])$ when $\ell(\lambda)\le a$. The terms involve hook and exterior powers. The same construction bounds the kernel and cokernel of the map moving one letter from every old slot to a new slot. Its final step incorporates the multiplication of the new factor into the old group.

[The first-row theorem](First-rows.md) proposes the ordinary inequality at **every $1\le a\le b$ when $\lambda_1\le a+3$**, with no asymptotic threshold. [Explicit cubic highest vectors](Cubics.md) cover the exceptional odd-$a$ families. This application concerns the **first** row. It does not give the corresponding bound on the second row or assert that the particular transfer is always injective.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The contraction check requires SymPy (tested with 1.14.0). The other checks use only the Python standard library.

```sh
set -eo pipefail
for name in characters ranks signs small contractions multiplicities
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* **characters** computes the Euler formula and both ordinary coefficients independently by Schur arithmetic. It covers all heights through $a$ at $2\le a\le5$, then heights through five at $a=6$ and four at $a=7$, for 4,442 shapes. It also reproduces the four ternary cubic seeds.
* **ranks** constructs ordinary highest spaces by exact integer elimination and rational back substitution. It tests both rank bounds on 105 shapes and gives the individual ranks for three examples.
* **signs** compares the contraction of the top exterior generator with the displayed product formula on every basis input for seven pairs of dimensions and degrees. It works on labelled factors before the final product.
* **small** checks both original coefficients on all 76 eligible shapes at $a\le5$, $1\le b-a\le3$ and length at most $a$.
* **contractions** checks the numerical evaluations of the cubic constructions by symbolic differentiation. **multiplicities** independently computes cubic plethysm coefficients using Newton identities and alternant straightening.

These checks are finite. The general arguments and their limits are given in the drafts.
