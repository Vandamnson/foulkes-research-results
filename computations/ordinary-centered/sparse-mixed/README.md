# A linear area bound beyond column a + 2

[The comparison](Proof.md) proposes the ordinary Foulkes inequality at every gap, height and parity for sufficiently large $a$ when
$$
             B_2=\sum_{i\ge2}(\lambda_i-a-2)_+\le2^{-37}a .
$$
More generally it suffices that $\lambda_2-a\le2^{-36}a$ and $B_2\le a/200000$. The proof gives no numerical onset. For shorter second rows the [quarter-area result](../mixed-quarter/Proof.md) permits much larger $B_2$.

The three appendices address different parts of the comparison.

* [Sparse support](Sparse.md) uses a complex of injective words to prove that the selected mixed profiles give independent contributions. It also controls relations among terms with few occupied sites.
* [Reduction](Reduction.md) relates the independent profiles to the mixed model by restricting to a slice. It uses the relation lemma to clear denominators while retaining control of the individual degrees.
* [Transfer](Transfer.md) leaves the full negative alphabet intact. A binary weight calculation supplies the multiplicities needed after shifting the positive degrees.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.11 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in words slice operators weights limit reflection encoding
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check and transcript | Purpose |
|---|---|
| [Words](words.py) · [log](words.txt) | Eight complexes, seven support calculations and 48 division examples. A further example outside the small-support regime records a rank loss modulo the chosen prime. |
| [Slice](slice.py) · [log](slice.txt) | 352 independent profile comparisons using mixed monomials on one side and signed Jacobi–Trudi traces on the other. |
| [Operators](operators.py) · [log](operators.txt) | Four transfer matrices and six singleton kernels. |
| [Weights](weights.py) · [log](weights.txt) | 38611 nonzero low-label pairs from 24 grouped examples, using both Pieri calculations. |
| [Large special factor](limit.py) · [log](limit.txt) | 26793 further coefficient comparisons including second-row and length restrictions, with the special positive degree at full scale. |
| [Reflection](reflection.py) · [log](reflection.txt) | 1135 nonzero coefficients, including 520 with odd first part, in the refined two-row formula. |
| [Encoding](encoding.py) · [log](encoding.txt) | The lattice and affine inequalities, followed by 20000 sampled reversals. |

The modular rank tests use integer matrices. A full rank modulo the prime implies full rank over the complex numbers. A rank deficiency modulo the prime alone does not certify a complex deficiency. The finite examples check individual statements in the proof.
