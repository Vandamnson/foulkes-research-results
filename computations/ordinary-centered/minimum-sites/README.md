# First-row branching and minimum site degrees

For $\lambda=(r,\mu)\vdash nc$ of length at most $n$, let $e=r-\lambda_2$. Group the contributions to $[s_\lambda]h_n[h_c]$ by the number of sites using the first letter. [The branching bound](Proof.md) makes the sum through $e$ a lower bound and gives a positive upper bound on the missing part. [Section 4](Proof.md#4-exact-formula-and-a-remainder-of-at-most-one) gives the exact remainder. It is zero or one whenever $\lambda_2\le c+1$.

Already at $(\lambda_1,\lambda_2)=(c+3,c+2)$ the remainder can grow without bound. We compute the exact maximum over the remaining rows at fixed $n,c$ for [even inner degree](Even.md) and [odd inner degree](Odd.md). For sufficiently large $c$ of the indicated parity and $n\ge4$, the maxima are respectively
$$
  \left\lfloor(\sqrt{8n+1}-1)/2\right\rfloor-1,\qquad
  \lfloor\sqrt n\rfloor-1.
$$

The [positive splitting](Decomposition.md) separates unrestricted small sites from a factor in a narrow degree interval. [Finite upper caps](Finite.md) require additional conditions. The [alternating bounds](Exterior.md) control every positive truncation order of a mixed comparison and identify why order zero needs another argument.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in branch verify remainder lifting even odd
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [branching test](branch.txt) covers 2,447 ordinary coefficients. The [splitting and alternating tests](verify.txt) use direct monomial counts. Separate checks compare [the exact remainder](remainder.txt) with first-letter extraction, compute [projection ranks and lifting bounds](lifting.txt) in one letter, and test both sharp maxima by [even](even.txt) and [odd](odd.txt) horizontal strips. The tests are finite samples.
