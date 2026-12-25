# A one-sided bound uniform in the gap

Research draft, 25 December 2026. This proposed proof has received an internal review. Independent mathematical review and formal verification remain pending. **The unrestricted ordinary Foulkes conjecture remains open in this work.**

Fix $r\ge2$ and write $b=a+g$ with $g\ge1$. Suppose $c=b+r-1$ is odd. Pad a partition $\lambda$ of $ab$ to $a$ parts, and measure the deficit
$$
                      E=\sum_{i\le a-r}(c-\lambda_i)_+ .
$$
The [proposed theorem](Proof.md#1-results) gives constants $\eta_r>0,a_r$ that work simultaneously for all such gaps. For $a\ge a_r$,
$$
     E\le\eta_r a\quad\Longrightarrow\quad
        [s_\lambda]h_b[h_a]\ge
        \left(1+\left\lfloor\frac b{16(r+g)^3}\right\rfloor\right)
        [s_\lambda]h_a[h_b] .
$$
In particular the last $r$ rows may all be empty, and there is no separate condition on the long rows. The proof gives no numerical allowance or onset. The [growing-gap family](Proof.md#6-a-family-with-nonzero-source-and-increasing-gap) has positive source and deficit proportional to $a$.

The [main proof](Proof.md) uses two companion arguments.

* [Lifting with a growing core](Lift.md) retains the residual multiplicities while imposing the operator equations. The [projection argument](Lift.md#9-projection-with-controlled-output) bounds the core types while preserving a coefficient of the output.
* [Prescribing values on a tuple of forms](Frames.md) gives simultaneous special linear covariants with a degree estimate. It uses projective points to distinguish permutations in the sum of powers.

The [internal review](REVIEW.md) describes the dependencies, the finite tests and their limits. To reproduce the checks, use Python 3.10 or later with the standard library, from this directory with the neighboring project directories present.

```sh
set -eo pipefail
for name in ordering weights operators projection ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```
