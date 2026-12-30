# A fixed-tail comparison by transferring to linear sites

For $b>a$ and $\lambda\vdash ab$, put $h=\ell(\lambda)-1$ and $M=\lambda_2>a$. The [draft](Proof.md) proposes the ordinary comparison at every gap if
$$
              h\ge3,\qquad a\ge50000h,\qquad 2(M-a)\le h .
$$
Section 1 has less restrictive hypotheses, including a stronger bound for small gaps. The argument compares multiplicities with the same tail along the path from $(a,\min(b,M))$ to $(\min(b,M),a)$, including the steps past its midpoint. A [Koszul calculation](Koszul.md) separates different placements of a transfer after all linear sites have been combined into one symmetric power.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in angles koszul steps
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* `angles.py` checks exact norm identities, binomial estimates and ranks of sums of transfer images on highest weight spaces. Its last example drops a hypothesis and has a kernel.
* `koszul.py` tests the positive blocks in the deformed complex and compares the rank lost in the original complex with the predicted pair relations.
* `steps.py` tests endpoint and seeded examples of the parameter estimates at each part of the path. It allows the worst admissible high count in the upper estimates.

These are limited checks of components of the proof. They cannot certify a general multiplicity inequality.
