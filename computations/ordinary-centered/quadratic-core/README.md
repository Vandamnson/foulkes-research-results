# The adjacent quadratic case

[Main proof](Proof.md) · [Ternary core estimate](Core.md) · [Internal review](REVIEW.md)

Together with [the higher-dimensional proof](../full-rows/Proof.md), the proposed result applies for each fixed $r\ge2$ and **every** gap $b-a\ge1$. For $c=b+r-1$, $d=r+b-a$, pad $\lambda\vdash ab$ to $a$ parts, assuming at most that many. For sufficiently large $a$ the proposed bound is
$$
    \sum_{i=1}^{a-r}(c-\lambda_i)_+ + d(\lambda_1-c)_+\le\eta_r a
     \quad\Longrightarrow\quad
              [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a] .
$$
Only $r$ determines the onset and positive allowance. The case treated here has $r=2$, $b=a+1$ and even $c$. It uses the rotations preserving a ternary quadratic and four choices of parity for the two weight differences. A [positive-source family](Proof.md#5-a-family-with-growing-excess-width-and-positive-source) also gives a proposed uniform factor of $Ca^2$ and a finite lower bound on the source by binary weights.

Research draft developed with OpenAI Codex. Independent review and formal verification remain pending. The constants and onset are nonexplicit. The unrestricted ordinary conjecture remains open in this work.

## Reproduction

Run here with standard-library Python 3.10 or later with assertions enabled. The ordinary test imports the [mixed recurrence](../paired-sites/ordinary.py), [ordinary weight enumeration](../marked-factors/comparison.py) and [character operations](../cubic-projection/counts.py) from the same repository. Each test has a matching text transcript.

```sh
set -eo pipefail
for name in quartics planes rotations family ordinary_cases
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [quartics](quartics.py) enumerates the degree-four and degree-five powers of ternary quartics and extracts the four required highest types.
* [planes](planes.py) checks the cyclic counts through degree 64 and evaluates rectangular Schur characters on quartics by Jacobi–Trudi. It packs the weight coefficients into digits with base exceeding the representation dimension and checks the recovered sum against Weyl dimension.
* [rotations](rotations.py) checks the spin criteria by interlacing patterns and checks complements against direct empty-site characters.
* [family](family.py) compares two computations of the binary highest multiplicity, checks the empty degree and compares the dimension ratios using hook-content and Weyl products.
* [ordinary_cases](ordinary_cases.py) compares direct ordinary coefficients with the mixed formula at ten small partitions.

The numerical checks cover local identities. They do not certify the asymptotic result or directly compute the full plethysms in the growing family.
