# A one-sided ordinary comparison for every gap

[Main proof](Proof.md) · [Removing a column](Column.md) · [Explicit rotations](Rotations.md) · [Internal review](REVIEW.md)

Let $r\ge2$ be fixed. The proposed result for $b>a$, $\lambda\vdash ab$, and sufficiently large $a$ is
$$
      \sum_{i\le a-r}(b+r-1-\lambda_i)_+\le\eta_r a
          \quad\Longrightarrow\quad
       S=[s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]=T .
$$
Here $\eta_r>0$ and the onset depend only on $r$. Use zero padding. The last $r$ rows have no extra conditions. There is no separate upper bound on the first row. The [previous argument](../packed-rows/Proof.md) covered $r+b-a\ge4$. This completes the remaining case in the proposed proof, using a ternary quadratic when $r=2$, $b=a+1$ and $a$ is even.

In that case let $J$ be the total positive excess above $a+2$ in the first $a-2$ rows. For every $\kappa>0$, with a sufficiently small deficit allowance depending on $\kappa$, the proof gives $T\ge C_\kappa a^3 S$ when $J\ge\kappa a$. See [a positive-source example](Proof.md#7-a-family-on-the-quadratic-side). The constants for these comparisons are nonexplicit.

The rotation estimate itself is effective. On the seven-dimensional space $H$ of harmonic cubics, the proof gives
$$
              \dim\operatorname{Hom}_{\mathrm{SO}(3)}(H_m,\mathbb S_{(l,\eta)} H)\ge (l/60)^3(2m+1)
$$
where the left side denotes the multiplicity of spin $m$, for $0\le m\le l/28$, $l\ge200(|\eta|+1)$ and labels of length at most seven. Three polynomial vectors evaluated on one cubic give a basis. A nonzero Jacobian minor yields the independent invariant multipliers.

Research draft developed with OpenAI Codex. The proof and the inputs it uses await independent mathematical review and formal verification. The unrestricted conjecture remains open in this work.

## Reproduction

Run in this directory in the repository with standard-library Python 3.10 or later and assertions enabled. Each program has a reference text transcript.

```sh
set -eo pipefail
for name in columns spins frame evaluation capacity ordinary_cases
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [columns](columns.py) forms the signed extraction maps on eight small symmetric or exterior powers. It computes ranks at each weight by rational elimination and compares every required Schur multiplicity before and after extraction.
* [spins](spins.py) checks symmetric powers through degree 60 by two weight methods. It computes principal specializations for five tail shapes at four larger degrees. The printed ratios are rounded from exact fractions.
* [frame](frame.py) evaluates the three vectors, the five invariants and the Jacobian minor, using exact interpolation in both directions. It also tests the degree bounds in the rotation proof.
* [evaluation](evaluation.py) checks the cubic projection, the joint kernels, the two successive tests on residual coordinates, and recovery with different site counts at the same row weight. It imports [the contraction calculation](../packed-rows/packed.py) and its dependencies.
* [capacity](capacity.py) tests coordinates for tagging, Pieri multiplicities, the site and degree identities and the positive-source family, using [binary multiplicities](../quadratic-core/family.py).
* [ordinary_cases](ordinary_cases.py) uses [two plethysm calculations](../paired-sites/ordinary.py) on twelve small partitions, including one with coefficients $52$ and $153$.

The checks do not prove the uniform or asymptotic conclusions.
