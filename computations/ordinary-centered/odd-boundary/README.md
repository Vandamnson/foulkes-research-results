# A two-column test without an upper width bound

[Proof and examples](Proof.md) · [Internal review](REVIEW.md)

Fix $r\ge2$ and take $b>a$ with $d=r+b-a\ge5$ and $c=b+r-2$ odd. Pad $\lambda\vdash ab$ to $a$ rows when its length permits. Let $\Delta$ be the size of the bottom $r$ rows, $E$ the total deficit below $c$ on the other rows, and $H_j$ their total excess above $c+j$.

* The [finite inequality](Proof.md#2-a-finite-inequality-at-any-odd-width) gives a necessary condition for positive source, simultaneously bounding rows far above and far below a chosen odd width.
* For all sufficiently large $a$, the [proposed comparison](Proof.md#1-statement) is
$$
 E+(2H_2+\Delta-a)_+\le\eta_r a
    \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
For $r=2$ one can drop $E$. The positive allowance and onset are independent of $b$ and nonexplicit.
* The [positive adjacent family](Proof.md#4-fifty-eight-columns-at-gap-one) shows sharpness of the column cutoff in the finite inequality at $r=4$. No optimality of the factor two or the additive term is claimed.

Research draft developed with OpenAI Codex. Independent review and formal verification are pending. The full ordinary conjecture remains open in this work.

## Reproduction

Use Python 3.10 or later with the standard library from this directory.

```sh
set -eo pipefail
for name in ordinary extension family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Ordinary](ordinary.txt) uses the Newton recurrence and Weyl alternation on the original symmetric-power character. It tests the general finite inequality for several widths and every eligible bottom count, and separately tabulates its specialization in (1). The general counts can repeat the same partition across widths or bottom counts.
* [Extension](extension.txt) checks the additional columns and the exponent comparison on the second matrix.
* [Family](family.txt) checks the contraction rank at a concrete assignment of cubic forms, and verifies the shape, weights and site counts.

The finite diagnostics do not establish the asymptotic argument.
