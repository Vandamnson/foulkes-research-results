# The lower odd width with a linear bottom

[Main proof](Proof.md) · [Balanced planes](Planes.md) · [Interpolation](Interpolation.md) · [Internal review](REVIEW.md)

Fix $r\ge2$ and let $b>a$ with $d=r+b-a\ge5$. Suppose $c=b+r-2$ is odd. Given $\lambda\vdash ab$ of length at most $a$, pad by zeros. Set
$$
 E=\sum_{i\le a-r}(c-\lambda_i)_+,\quad
 \Delta=\sum_{i>a-r}\lambda_i,\quad
 H_2=\sum_{i\le a-r}(\lambda_i-c-2)_+ .
$$
The proposed ordinary Foulkes comparison for sufficiently large $a$ is
$$
 E+\min\{(a-\Delta)_+,H_2\}\le\eta_r a
       \quad\Longrightarrow\quad[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a] .
$$
The allowance and onset are independent of $b$, with no explicit values. The argument uses complementary weights on rectangular powers of forms. [An adjacent family](Proof.md#7-a-positive-adjacent-family) has positive source and two equally long bottom rows. At the [even reference width](../bottom-weights/Proof.md) the earlier draft needs only the condition on $E$. The remaining odd-width range and the full ordinary conjecture stay open in this work.

Research draft developed with OpenAI Codex. Independent review and formal verification are pending.

## Reproduction

Use Python 3.10 or later with the standard library from this directory.

```sh
set -eo pipefail
for name in layers balance slots distribution family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Layers](layers.txt) checks orbit counts, the exact half count and the per-height weight inequality by integer arithmetic.
* [Balance](balance.txt) constructs planes in the layer of degree one on the last letters. The numerical tests use tolerance $10^{-10}$ on inner products and $10^{-9}$ on trace entries.
* [Slots](slots.txt) checks pivot room, the eigenspace bound and the gain in fixed dimension.
* [Distribution](distribution.txt) checks proportional allocation, rounding and the final degree identity on the smallest integral grids for the layer ratios. Existence of the invariants on some multiple of each grid uses the proof.
* [Family](family.txt) computes invariant multiplicities from characters and checks the exact size and weight equations.

These finite diagnostics do not establish the asymptotic estimates or verify all project inputs.
