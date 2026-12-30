# Polynomial row thresholds at every fixed distance from the bottom

The [draft](Proof.md) proposes that for each fixed $r\ge1$ there is a polynomial $P_r$ with the following property over $\mathbb C$. For $a>r$, $b=a+g$, $g\ge1$, and $\lambda\vdash ab$ with at most $a$ parts, padded with zeros,
$$
             \lambda_{a-r}\ge P_r(g)
                 \quad\Longrightarrow\quad
           [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
For $g\ge3$ it proposes injectivity of a particular transfer and a polynomial bound on the total number of complementary determinant differentials acting nontrivially on its kernel. For $g=1,2$ the ordinary comparison uses the [earlier fixed-gap result](../fixed-centers/Proof.md).

The matching argument uses Noetherian induction and a unitary averaging estimate. The extension to shared and repeated omitted labels uses a second induction on the number of missing core labels. The coefficients and degrees of $P_r$ are not given explicitly. There is no uniform estimate as $r$ grows.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in splitting roots occupancy lifts charts families counts
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The checks cover split lines of monomial quotients, gcd filters, occupation numbers in the averaging argument, orientation signs, a family of smooth pivot charts, all simple hypergraphs at specified small ranks, and the counts for the two transfer schedules. The earlier [rank-two checks](../finite-matching/README.md) cover additional ingredients of the matching argument. These are local tests. They cannot check the existence assertion for arbitrary rank.
