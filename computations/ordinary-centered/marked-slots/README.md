# Marked positions in the ordinary Foulkes comparison

Let $b>a$ and $\lambda\vdash ab$ with $h=\ell(\lambda)-1$. One sufficient condition in the [draft](Proof.md) for the ordinary comparison at every gap is
$$
                  h\le a/50000,\qquad
          0<\lambda_2-a\le\frac{a}{2^{142}\lceil\log_2(a+1)\rceil^2}.
$$
There is no restriction on the individual smaller rows beyond these inequalities and the partition conditions. In particular, this allows $\lambda_2-a\le a^{1-\varepsilon}$ for every fixed $\varepsilon>0$ once $a$ is large enough. The explicit constant is extremely small. The theorem in Section 1 also gives a separate test in terms of total tail size.

The proof first compares sums of increments. Quadratic positions impose equations on the leading coefficients. These equations allow the exchange of a symmetric power with a large donor. The resulting marked position can be recovered by a partition comparison or, when many consecutive degrees occur, a construction using powers of transfers. The main earlier inputs are [the fixed-tail comparison](../singleton-angles/Proof.md), its [Koszul appendix](../singleton-angles/Koszul.md) and [the bound using lower area](../area-transfers/Proof.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in harmonic primitives lists orbits bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

Keep the sibling directories in place. The first two checks use [the exact highest weight and rank routines](../singleton-angles/angles.py). They test the lift of leading coefficients and the two choices of transfer powers in small independent examples. The other checks test the tableau counts, orbit recovery, and rounding in the estimates.

These checks cover separate mathematical steps. They do not compute entire plethysm pairs in the asymptotic range.
