# A quantitative gain for ordinary Foulkes multiplicities

The [research draft](Proof.md) gives a proposed lower bound on the **increase** in the target multiplicity as its number of sites goes from $b-1$ to $b$ with the tail fixed. Write $g=b-a$, $s=\lambda_2-a$, $N=\lambda_1-\lambda_2$, $X=\min(a,N)$, $H=X^{1/25}$. For $\lambda\vdash ab$ let $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$ and $T^-=[s_{(\lambda_1-a,\lambda_2,\ldots)}]h_{b-1}[h_a]$, setting $T^-=0$ if the index is invalid. Then the proposed comparison is
$$
   X\ge2^{40000},\quad 1\le g\le s,\quad sg\le H,\quad N\le a^{1.041}
                 \quad\Longrightarrow\quad T-T^-\ge X^H S .
$$
Section 7 also gives $T\ge S$ for $a\ge2^{40001}$, $b>a$, $\lambda_2\le\min\{b+1,a+(a/2)^{1/50}\}$, with no first-row or height condition. These explicit thresholds are very large.

The proof combines [a projection in a determinant insertion](Insertion.md) with [a growing-rank weight estimate](Weights.md) and earlier project drafts. It concerns multiplicities and makes no claim of injectivity of the canonical map. The last section distinguishes the increment estimate from qualitative and quantitative consequences of Liu's preprints.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in rank tworow projected increment scales
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The scripts for projected insertion and increments import exact arithmetic routines from [the earlier kernel tests](../all-fixed-excess/kernels.py). The small examples test identities and steps of the construction. They lie below the stated numerical onset.
