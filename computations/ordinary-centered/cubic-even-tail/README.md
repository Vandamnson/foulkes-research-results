# Cubic support with an even tail

The [main proof](Proof.md) and [boundary argument](Boundary.md) propose a classification for every partition $\lambda\vdash3m$ with $\lambda_1\ge m$ and all further parts even. The coefficient of $s_\lambda$ in $h_m[h_3]$ is positive except in these three families, where it vanishes.
$$
  (6j-1,6j-2)\ (j\ge1),\qquad (m,2^m)\ (m\ge2),\qquad
                       (m,4,2^{m-2})\ (m\ge4).
$$
The first family has $m=4j-1$. This supplies an explicit construction of a target constituent for the ordinary adjacent comparison at odd $a$ with first part $a+3$ whenever the source is present.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The vector check requires SymPy. The two other checks use the standard library. The recorded runs use Python 3.13.5 and SymPy 1.14.0.

```sh
set -eo pipefail
for name in vectors multiplicities boundary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[vectors.py](vectors.py) evaluates the displayed highest vectors from their defining determinants. [multiplicities.py](multiplicities.py) checks the strictly larger first rows by a Newton recursion, also using a weight expansion in small rank. [boundary.py](boundary.py) tests the entire residual polynomials at a chosen cubic, the exterior alternant, and the boundary multiplicities. It reproduces the four small weight counts used in [the boundary argument](Boundary.md). The files next to the scripts give the expected output.
