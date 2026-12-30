# Variable block sizes and a total marker bound

The [proposed theorem](Proof.md) gives two sufficient bounds for the ordinary comparison at $b=a+g$, $g\ge1$, with $a-m$ positive rows and $\lambda_2=a+s$, $s\ge2$. With the parameters of Section 1 the bounds combine as
$$
 q\ge (m+2)^2\lceil\log_2(2m+4)\rceil\min\{2^{18}L,\ 2^{12}M_0(s-1)\}.
$$
The explicit version assumes $e=\lambda_1-\lambda_2\ge(m+g)a$. The paper specifies an alternative using a nonexplicit threshold at fixed $m$. In the family from Section 1 and at fixed $s$, the number $m$ can grow proportionally to $\sqrt{a/\log a}$ for a sufficiently small constant.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in Adaptive-check total
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[Adaptive-check.py](Adaptive-check.py) uses the [determinant operations from Ordered blocks](../ordered-blocks/Cartan-check.py). Keep the sibling directory in place. The [first output](Adaptive-check.txt) includes 84,240 checks of the group encoding and 504,000 terms from small interpolation determinants. The [second output](total.txt), from [total.py](total.py), tests 4,032 tree counts and 1,200 parameter choices, including 285 with $W>M_0$. These tests check steps of the arguments. They do not by themselves establish the comparison.
