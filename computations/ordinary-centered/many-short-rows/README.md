# Many short rows at adjacent powers

The [proof](Proof.md) proposes the following ordinary Foulkes comparison. Let $b=a+1$ and $\lambda\vdash ab$ have exactly $a$ parts with $\lambda_2=b+c$, $c\ge1$. Let $S$ be the number of boxes past column $b$ below the first row and $T$ the number of rows shorter than $b$. If
$$
                              T>S+c ,
$$
then $[s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]$. Ties are allowed. Both $c$ and $S$ may grow with $a$. The proof selects coefficients by a determinant and shows their adjoint is injective on the centered site space.

For instance $(18,10,7,7,7,6,1)$ at $(a,b)=(7,8)$ has $c=S=2$ and $T=5$. Direct calculation gives multiplicities $1$ and $178$. For bounded $S$, earlier fixed-distance results supply the other range at sufficiently large $a$, with no explicit onset here.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in adjoint center parameters ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

Section 9 of the [proof](Proof.md#9-checks) explains the checks. The calculations test the coefficient and adjoint in separate ways, compare centered ranks with independent character counts, verify numerical implications and match original multiplicities with their complements in examples. The main proof does not rely on the finite computations.
