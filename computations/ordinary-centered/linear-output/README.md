# A linear inserted factor at even consecutive powers

The [draft](Proof.md) proposes an injection on ordinary multiplicity spaces for $b=a+1$ even. Its effective criterion allows growing upper and lower offsets, with no upper bound on the number of rows reaching $b$. It requires all rows through row $a-1$ to reach $b-m$ and uses a bound on the total excess above $b+K$. The unrestricted comparison remains open.

Two ingredients are the [binary coefficient test](Binary.md) and the [combination of the two lowest contributions](Low.md). The binary test relies on a finite rank certificate. See the [internal review](REVIEW.md) for the precise role of the calculations. Independent review and formal verification are pending.

## Reproduction

Use Python 3.10 or later with the standard library inside this directory of the repository. To verify the rank part of the proof alone, run `python3 -B coefficients.py` and compare the six ranks with the table in the binary test. The full replay also uses an earlier project calculation for small ordinary characters.

```sh
set -eo pipefail
for name in coefficients words low ordering characters
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Coefficient ranks](coefficients.py) construct the translation equations and coordinate rows from exponent lists and verify full row rank modulo 101. See [output](coefficients.txt).
* [Labeled words](words.py) solve systems over the rationals for repeated and unequal higher degrees, then check the unsorted translation equations and competing words. See [output](words.txt).
* [Low terms](low.py) compare direct odd differentiations with the sum of the two displayed differential operators, including relative signs. See [output](low.txt).
* [Ordering](ordering.py) reverses the loss patterns on sample lists, checks the numeric thresholds, and verifies the example arithmetic. See [output](ordering.txt).
* [Characters](characters.py) compare Newton identities on the original diagrams and their complements, including cases satisfying the theorem. See [output](characters.txt).
