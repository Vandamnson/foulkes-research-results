# A distinguished site at consecutive powers

The [draft](Proof.md) combines the [quadratic splitting result](../split-quadratic/Proof.md) with a symmetric construction and a finite endpoint calculation for the ordinary Foulkes comparison. See the [internal review](REVIEW.md). Independent review and formal verification remain pending.

For $a\ge2$, $b=a+1$, suppose $\lambda_{a-1}\ge a$. Set $N=1+\#\{i<a:\lambda_i=a\}$. The proposed sufficient condition is
$$
                    N\ge a/2 \quad\text{or}\quad N\ge256\lceil a/N\rceil .
$$
The calculation of small endpoints is part of the argument. The additional checks below are for reproduction and error detection.

## Reproduction

Use Python 3.10 or later with assertions enabled in this directory of the repository. The recorded run used 3.13.5 and the standard library. Keep the neighboring project directories available.

```sh
set -eo pipefail
for name in endpoints weights site neutral
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Endpoint calculation](endpoints.py) and [counts](endpoints.txt) give the finite step by the [ordinary Schur recursion](../linear-output/characters.py).
* [Two-alphabet weights](weights.py) and [results](weights.txt) check all individual endpoint coefficients using the matrix quotient. This includes a further set of two-row excesses for $a=10$.
* [Site evaluations](site.py) and [results](site.txt) test the target highest polynomials, symmetry, a binary shear and vanishing at a zero site.
* [Equal exponent lists](neutral.py) and [results](neutral.txt) check the even monomial argument and include small tests of other exponent lists.

Earlier projection calculations used in the proof are documented in [the splitting package](../split-quadratic/README.md) and [the one-deficit package](../one-deficit/README.md).
