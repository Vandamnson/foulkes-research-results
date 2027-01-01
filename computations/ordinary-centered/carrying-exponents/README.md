# Carrying scalar exponents in the ordinary Foulkes comparison

The [paper](Proof.md) proposes the ordinary comparison, at all heights and gaps, for $B=\lambda_2>a$ and
$$
        a-1-\lambda_3\ge\max\{C(\log a)^3,\ 2(B-a)/a\}
$$
once $a$ is sufficiently large. The constants are ineffective. An alternative uses the absolute deviations of the lower rows, and an even third row permits a one-unit extension under an extra first-row condition. The [finite test](Variation.md#3-an-explicit-finite-comparison) applies for instance at $(a,b)=(4095,4096)$ to $(2106364,6142,4094^{3581})$, with $\lambda_3=a-1$ and positive source multiplicity.

* [Orbits](Orbits.md) tracks old multiplicities while combining scalar exponents.
* [Stages](Stages.md) proves joint injectivity for simultaneous restrictions, including tied first rows in the complementary diagram.
* [Center](Center.md) handles the exact middle of the binary strings by contraction with covariants.
* [Variation](Variation.md) gives a second argument when the lower rows vary sufficiently.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in batches center_check colors_check rotation_check variation_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The checks exercise finite pieces of the proof. They neither compute the large example by direct plethysm nor verify the asymptotic implication by enumeration. The dependency list and limits of the checks are in the review.
