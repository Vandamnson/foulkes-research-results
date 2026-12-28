# Central concavity for Gaussian polynomials

The [draft](Proof.md) studies the multiplicities $c_j$ in the binary character of $\operatorname{Sym}^n(\operatorname{Sym}^p\mathbb C^2)$, with $5\le n\le p$. It proposes
$$
                   c_{j+2}>c_j\quad (j\ge0,\ j\equiv np\bmod 2,\ 2j+4\le n+p)
$$
apart from the 45 decreases and 16 ties in the [exception list](centers.txt). Every exception has $n\le8$ and $p\le24$. Each line in the list starts with $n,p$, followed by all exceptional $j$ of the indicated type.

The proof gives a sufficient test for positive division of binary characters by the standard representation. This is an auxiliary result for the ordinary Foulkes comparison. The unrestricted conjecture remains open. See the [internal review](REVIEW.md).

## Reproduction

Use Python 3.10 or later with assertions enabled. The checks require only the standard library. Run from this directory.

```
set -eo pipefail
for name in centers remote narrow product
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

- [remote.py](remote.py) checks the two large-width estimates and chooses intermediate cutoffs by rational inequalities. Its [output](remote.txt) gives the finite intervals left over.
- [narrow.py](narrow.py) constructs the residue bounds and verifies the translated polynomial certificates in widths five through eight. See [narrow.txt](narrow.txt).
- [centers.py](centers.py) uses those cutoffs, evaluates Gaussian coefficients by the addition recurrence, checks the product recurrence and lists all exceptions.
- [product.py](product.py) computes the second differences by multiplying truncated series. Its [output](product.txt) checks every sign from the first calculation.

The finite arithmetic is part of the proof. The two arguments for the infinite ranges are given in the draft.
