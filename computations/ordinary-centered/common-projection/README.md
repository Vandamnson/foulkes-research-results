# A common projection for every receiver in the adjacent determinant lift

[Proof](Proof.md) · [Internal review](REVIEW.md)

For $b=a+1$, $\ell(\lambda)=a$ and $\lambda_a=1$, this draft reformulates the necessary leading equation at every odd order $3\le r<a$. There is no bound on the number of other short rows or their total deficit. Both parities of $a$ are included.

1. The same projection adjoining a first row of length $a$ works for every receiver, even at orders beyond the [moment independence argument](../receiver-support/Proof.md#6-when-the-products-of-moments-are-independent).
2. Each receiver separately gives an injection on leading coefficients after imposing the matrix relations.
3. In the image of one receiver, cancellation of the sum is equivalent to attaining the lower bound $-1/(a-2)$ for the compression of one signed transposition. A three-dimensional example has a negative cross term while avoiding the critical value.

The unresolved step is excluding equality for all the relevant leading spaces. The equation is necessary for the two-operator lift to lose a vector. Solving the equation alone would not disprove the ordinary multiplicity inequality. The unrestricted conjecture remains open in this work. Independent mathematical review and formal verification are pending.

## Checks

Use Python 3.10 or later with assertions enabled. The checks use the standard library.

```sh
set -eo pipefail
for name in substitution spectrum exchange
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Program | What is checked | Record |
|---|---|---|
| [Substitution](substitution.py) | Original determinants and projected minors on integer frames, including examples with $r+g>a$ | [128 evaluations](substitution.txt) |
| [Spectrum](spectrum.py) | The labelled transfer recursion on explicit highest vectors for six choices of column heights | [Multipliers](spectrum.txt) |
| [Exchange](exchange.py) | The diagonal, cross and total Gram matrices at $(a,r)=(9,5)$ | [Integer matrices](exchange.txt) |
