# Two scales for ordinary Foulkes multiplicities near a rectangle

The [research draft](Proof.md) estimates both multiplicities for even $b$ and gives an explicit sufficient condition for ordinary comparison in both parities. Write $g=b-a$ and $m=g+p+r$, where $p$ rows have lost boxes and $r$ have gained boxes relative to $(b^a)$. For positive moved mass the simpler sufficient condition is
$$
                          b\ge m^{1000 m^2/g}.
$$
The sharper test counts only the changes above a scale determined by the shape. These are very large bounds. They allow the gap and the number of changes to grow together. The proof constructs harmonic highest vectors and estimates the logarithms of their multiplicities. It does not prove injectivity of the canonical map.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in models packets sphere scales bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The finite tests illustrate separate parts of the proof.

* [models.py](models.py) compares 100 direct plethysm coefficients with the mixed character calculation for five small parameter pairs, covering symmetric and exterior site counts.
* [packets.py](packets.py) tests the packet lengths and congruences through 60 positive letters, including the zero shift.
* [sphere.py](sphere.py) computes ordered tensor ranks for eight sphere contractions over a prime field. A full rank certifies full rank over the rationals by reduction of the rational moments.
* [scales.py](scales.py) checks the two scale inequalities and independent-pair counts using exact integer powers, with 468 boundary examples and 4,000 seeded samples.
* [bounds.py](bounds.py) checks selected numerical estimates from Appendix A for $3\le m\le299$.

The large-parameter assertions rest on the mathematical arguments. The tests do not enumerate the dimensions at the stated thresholds.
