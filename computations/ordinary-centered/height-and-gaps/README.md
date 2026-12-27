# A quadratic tail bound with growing height defect and gap

[Proof](Proof.md) · [Insertion and height](Proof.md#3-inserting-low-degrees) · [Finite test](Proof.md#5-a-finite-test) · [Internal review](REVIEW.md)

For $b>a$, $\lambda\vdash ab$, write $h=\ell(\lambda)$, $m=\lambda_2$ and $d=ab-\lambda_1$. For $h\le a<m$ put $G=\min(b,m)-a$, $J=a-h$, $Z=G+J$. The proposed characteristic-zero result is
$$
           256d\le a^2,\qquad 144 Z^2\le a
            \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
A prefix condition can replace the area test. The second theorem allows $1440(Z+2)(G+\lceil\log_2(J+1)\rceil)\le a$ in place of the square-root condition. The height defect can then be of order $a/\log a$ at fixed gap. Both proofs bound the gain in multiplicity from an extra site by at least $6/5$ times the cost of raising the cap by one, at every increment on the way from $a$ to $b$.

The proof deletes empty levels to move many degrees together. Inserting invariants in pairs supplies a choice of smaller degrees. Those degrees may already occur. The height of the input bounds how many of the old factors can be confused with the new ones. A [strict family](Proof.md#8-simultaneous-attainment-of-the-cap) has a quadratic second row, with the gap and the number of missing rows both proportional to $\sqrt a$.

Research draft of 27 December 2026. Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open.

## Reproduction

Use Python 3.10 or later with assertions enabled. Keep the sibling directories in the repository. From this directory in Bash or Zsh run

```sh
set -eo pipefail
for name in counts transfer recovery ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Calculation | Scope |
|---|---|
| [Counts](counts.py) · [record](counts.txt) | Exact rational estimates, 798 boundary certificates, floor and mean bounds, and the parameters of the strict family. |
| [Transfer](transfer.py) · [record](transfer.txt) | Formal derivatives, simultaneous kernel tests and exact ranks of overlapping leading images. Includes a joint rank of 11 from individual ranks summing to 13. |
| [Recovery](recovery.py) · [record](recovery.txt) | 3,000 reproducible random lists and six tests that need multiple receivers. The lists test the arithmetic without assuming their multiplicities are positive. |
| [Ordinary](ordinary.py) · [record](ordinary.txt) | Both orientations of the two-column-tail formula, checked on 169 small examples by full character extraction. Ten increments at four larger widths through $(2304,2308)$. The large examples have tail $(m,2^{a-2})$, distinct from the strict family. |

The transfer program uses the [bracket operators](../veronese-transfer/operators.py) and [rational elimination](../polarized-quotient/singleton.py). The ordinary program uses the [two orientations](../two-column-tails/rows.py) and [full character recursion](../linear-output/characters.py) with their imports. The checks sample the formulas and do not establish the uniform bounds.
