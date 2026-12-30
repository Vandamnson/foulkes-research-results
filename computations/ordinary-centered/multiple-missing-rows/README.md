# Ordinary multiplicities with several missing rows

Let $\lambda\vdash ab$ have $a-m$ positive parts, with $m\ge1$, $b-a\ge m+1$ and $\lambda_2=a+s$, $s\ge2$. Put $H=s-1$ and $B=H+\sum_{i\ge2}(\lambda_i-a-1)_+$. The [draft](Proof.md) proposes the ordinary comparison under
$$
                   a+s\ge8(m+1)(4B+6m+2H+16).
$$
More precisely, it bounds the stabilized source multiplicity by the target at gap $m+1$ with the same tail. There is no additional first-row condition.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in matching single
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* `matching.py` constructs both matchings on finite test graphs with 6,556 first-stage inputs, 2,791 second-stage inputs, and 5,204 instances in which the two size ranges overlap. It also checks 63,840 multiset comparisons and 174,080 size inequalities.
* `single.py` tests the sampling inequalities on 5,940 settings. It expands 588 one-marker examples using omission coordinates and divided powers of the full variable, combines 112,592 terms and checks the derivative cancellation. It tests 1,645,776 choices of sites in 498 synthetic leading readings and recovers precisely the designated assignment in each.

The examples test ingredients of the proof. In particular the synthetic readings are local data and need not arise from highest vectors. These tests do not certify the full theorem.
