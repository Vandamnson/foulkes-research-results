# Two transfers and a bound in the area below the second row

For $b>a$, $\lambda\vdash ab$, write $h=\ell(\lambda)-1$, $D_0=\lambda_2-a>0$, $E=\sum_{j\ge3}\lambda_j$. The [draft](Proof.md) proposes the ordinary comparison at every gap under the sufficient conditions
$$
      h\le\lfloor a/32\rfloor/4,\qquad
      \max(2^{31},1024D_0^2)\le E\le2^{-31}a^2 .
$$
The main theorem uses a different direct test with no fixed lower bound of $2^{31}$ on $E$. Two successive transfers separate images in the same target as the single transfers of the [previous draft](../singleton-angles/Proof.md). The proof controls their overlap by applying the [Koszul test](../singleton-angles/Koszul.md) twice.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in successive area
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The rank check uses the adjacent directory's [highest vector routines](../singleton-angles/angles.py). It exercises the two successive transfers, their interaction with single transfers and the effect of averaging old and new slots of equal degree. It includes a failure of labelled independence when one hypothesis is dropped. The area check tests the integer inequalities with seeded and endpoint data. These component tests do not establish the theorem.
