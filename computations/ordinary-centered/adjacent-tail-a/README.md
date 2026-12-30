# Adjacent powers at tail excess a

The [research draft](Proof.md) treats ordinary multiplicities when $b=a+1$, $\lambda$ has $a$ parts, $s=\lambda_2-a\ge3$, $\sum_{i=2}^a(\lambda_i-a)_+=a$ and $\lambda_{a-1}\ge2$. The proposed comparison holds for $\lambda_1-\lambda_2\ge a+s-2$, with an alternative at odd $a$. The first-row condition drops out for $a\ge 2s+20$, or $a\ge 2s+15$ at even $a$. The proof separates the one-marker equations from the other contributions. It uses Specht restriction for two or more markers and a primitive preserving the one-marker equations. Section 8 explains the obstruction at two final ones.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in ordinary support complex parabolic primitive
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [ordinary.py](ordinary.py) computes both uncomplemented plethysm coefficients by Newton recursion, with the signed horizontal-strip calculation on each residue class of the alternant. It covers the theorem under (A) with $\lambda_a=1$ through $a=6$, then the equality cases at $a=7,s=3$. The [17 comparisons](ordinary.txt) have positive source.
* [support.py](support.py) tests the support lemma using a different necessary equation. With $t$ lower letters, the cross term $\sum_{i=1}^t E_{x,i} E_{i,x}$ acts by $j(\mu_1+t)$ on the claimed Cartan line, by subtracting the lower and one-letter quadratic Casimirs from the total one. The test imposes this equation and the lower highest equations on site monomials with $x$-degree at most one per site, for both site characters. All 223 groups in the forbidden region have zero nullity in the [log](support.txt).
* [complex.py](complex.py) builds both halves of the complex and the join on labelled sites at every threshold in four small ranges, including both parity shifts. It [checks](complex.txt) consecutive differentials and the forced vanishing from degree $-3$ through $4$.
* [parabolic.py](parabolic.py) compares cohomology of the actual replacement matrices with Weyl character and dimension calculations in [46 examples](parabolic.txt). The two-letter determinant is extracted on weight $(1,1)$ by the negative eigenspace of the swap.
* [primitive.py](primitive.py) expands the last insertion on four auxiliary determinant examples with even $q$ over the integers. It checks simultaneous contraction, raising from the last letter, the support bound and the recovered derivative up to the stated scalar. The [examples](primitive.txt) test algebraic identities at auxiliary site counts.

The support and cochain ranks use arithmetic modulo 1009. Full column rank there certifies full column rank over the rationals for the same integral equations. The finite checks do not establish the general theorem.
