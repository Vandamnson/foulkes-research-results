# A numerical improvement at even widths in the ordinary Foulkes comparison

[Proof](Proof.md) · [Internal review](REVIEW.md)

For every fixed $\epsilon>0$ this draft proposes the ordinary comparison at all sufficiently large **even** $b$, uniformly in $a\le b$, when
$$
              M=\sum_i(\lambda_i-b)_+\le (94/75-\epsilon)b .
$$
Here $94/75=5/4+1/300$. There is also a finite condition at $q=b-a>0$. Pad $\lambda$ to $a$ rows when it fits. With $g=\sum_{i<a}(b-\lambda_i)_+$ and $U=\lceil8M^{2/3}\rceil$ it suffices that
$$
                   b\ge (75/19)g+256(q+1)^2U+13q .
$$
The finite condition is very conservative. Independent review of this proof and its inputs is pending. At odd width the [fixed-gap draft](../beyond-quarter/Proof.md) gives a nonexplicit positive allowance over $5/4$ at fixed gap. The unrestricted conjecture remains open in this work.

## Why the coefficient changes

The proof separates profiles by the number of occupied sites and the length of the shorter deficits. For one class a change of pivot columns leaves a second set of unused columns whose bottom degrees can still be charged to the original polynomial. For the other class the actual number of occupied sites bounds the support after restriction. The proof constructs four copies separately for each class and takes the larger lower bound. This avoids a joint independence requirement.

## Reproduction

Use Python 3 with SymPy. From this directory run

```sh
set -eo pipefail
for name in bounds switch assignment multipliers
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [bounds.py](bounds.py) checks the crossing of the two linear estimates and the finite allowances at 18,000 larger parameter choices.
* [switch.py](switch.py) uses exact local incidence relations with different sets of unused columns in the two coordinate systems. The first scaling order is zero in these examples. The check uses finite differences in the second scaling parameter.
* [assignment.py](assignment.py) explicitly assigns minors to strictly later blocks for 990 instances at gaps two through twelve.
* [multipliers.py](multipliers.py) averages squared determinants in the binary case by counting perfect matchings and computes the coefficient matrix rank at all four relevant sizes.

The local algebra tests isolate the corresponding steps and do not require the large size assumptions of the theorem. The finite checks are not a proof of the asymptotic result.
