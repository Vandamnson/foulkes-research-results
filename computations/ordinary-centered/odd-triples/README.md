# Three columns above the lower odd width

[Main proof](Proof.md) · [Growing dimension](Growing.md) · [Internal review](REVIEW.md)

Fix $r\ge2$ and take $b>a$ with $d=r+b-a\ge5$ and $c=b+r-2$ odd. For $\lambda\vdash ab$ with at most $a$ parts, pad to $a$ rows. The proposed sufficient condition for all sufficiently large $a$ is
$$
    \sum_{i\le a-r}\left((c-\lambda_i)_++(\lambda_i-c-3)_+\right)
       \le\eta_r a
    \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a] .
$$
Both $\eta_r>0$ and the onset depend only on $r$, with no effective values. The condition measures distance from the interval $[c,c+3]$ in the counted rows. No bottom condition is imposed. The [adjacent example](Proof.md#7-an-adjacent-family-with-nine-bottom-boxes) has nine bottom boxes and positive source. The [earlier odd-width comparison](../odd-bottom/Proof.md) also treats a large bottom with no upper limit on the rows. The remaining odd-width region and the full ordinary conjecture are open in this work.

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

## Reproduction

Use Python 3.10 or later with the standard library from this directory.

```sh
set -eo pipefail
for name in degrees third pivots frame family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Degrees](degrees.txt) checks the loss and gain exponents, free-coordinate room, defect and the degrees in both interpolation arguments.
* [Third row](third.txt) uses the signed product rule on a small site algebra with two later names, one core direction and one deficit letter. It tests the additional row additions and their commutators, including the error killed by the reserved pair.
* [Pivots](pivots.txt) constructs the contraction minors by differentiating pair monomials directly, including the extra third-row columns and the rank used in the positive family.
* [Frame](frame.txt) checks the cyclic allocations, block supports and the inequality for clearings of two different degrees.
* [Family](family.txt) computes the quaternary cubic and quintic multiplicities by Weyl alternation, and checks 250 shapes.

These tests check finite identities and specializations. They do not certify the asymptotic proof or give a threshold for the comparison.
