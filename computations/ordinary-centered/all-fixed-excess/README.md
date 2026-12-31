# The ordinary comparison at every fixed second-row excess

The [main draft](Proof.md) proposes a single theorem for every fixed integer $s_0$. For all sufficiently large $a$ depending on $s_0$, if $b>a$, $\lambda\vdash ab$ and $\lambda_2\le a+s_0$, then
$$
                   [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
This includes every gap, height, parity, first part and number of ties. In particular, on a sequence of failures with $a\to\infty$ one would need $\lambda_2-a\to\infty$. The proof gives no practical onset.

The [discussion in §1](Proof.md) also explains how the conclusion follows from the earlier first-row estimate here and [Liu’s near-rectangle theorem](https://hexagonmath.org/pdf/2612.05492v1#page=1). The argument in §§2–6 takes a separate route.

[Lifting](Lifting.md) bounds a quotient of derivative kernels by cohomology and proves an additional finite result about one extra site. [Reassignment](Reassignment.md) removes one short row, frees the site by a column substitution and compares two horizontal-strip counts. The high-degree comparison uses the [repeated-part draft](../fixed-excess-ties/Proof.md) and its appendices.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in kernels strips deletion unimodal
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Kernel tests](kernels.py) use integer elimination to compute ranks over the rationals and compare them with Weyl alternants. The [transcript](kernels.txt) includes 1,518 homogeneous cochain tests, 864 projected kernel comparisons and 92 cases of the extra-site lemma. In that transcript the inserted row is called $d$ in the cohomology tests and $e$ in the paper. Five exceptions at smaller ranks are checked separately.
* [Strip tests](strips.py) enumerate Littlewood–Richardson tableaux and use Jacobi–Trudi evaluations, checking column shifts, a stronger skew deletion comparison, substitutions and individual strip refactorizations. See the [transcript](strips.txt). Substitution is tested with one representative per orbit of increments, which suffices by conjugation. The proof allows the larger sum over labelled recipients. Some length-$b$ cases fail, outside the hypothesis.
* [Deletion tests](deletion.py) compare two evaluations of branching on the complete product, then check the shifted multiplicities in Reassignment (4). Of 2,209 positive inputs, 696 have a nonempty deleted row. See the [transcript](deletion.txt).
* [Unimodality tests](unimodal.py) compare explicit Pieri chains to products of intervals in Reassignment (6). The [transcript](unimodal.txt) includes 55,535 polynomials and 457,901 coefficient comparisons with $r<d$. The last column counts failures when the bound on the donor degree is relaxed.

The last two tests import functions from the strip tests. All checks concern finite ingredients of the argument. They do not establish the asymptotic conclusion.
