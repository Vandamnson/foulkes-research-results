# Marked transfers at adjacent powers

The [proof](Proof.md) removes the penultimate-part hypothesis from the [adjacent tail excess result](../adjacent-tail-a/Proof.md). Suppose $b=a+1$, the partition has exactly $a$ parts, $s=\lambda_2-a\ge3$ and $P=\sum_{i=2}^a(\lambda_i-a)_+=a$. The proposed ordinary comparison holds for $\lambda_1-\lambda_2\ge a+s-2$ or under the alternative for odd $a$ in the theorem. It needs no first-row hypothesis for $a\ge2s+20$, or $a\ge2s+15$ at even $a$.

The argument handles simultaneous replacement and contraction equations by filtering on the number of sites of the minimum size. It constructs several maps with independent leading sizes. Section 8 discusses the scope of the one-marker construction alone.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in ordinary tags recovery witness
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [ordinary.py](ordinary.py) computes the uncomplemented plethysm coefficients on all shapes under (A) ending in two ones through $a=6$, and also on those at $a=7,s=3$ with $\lambda_5\le2$. The [log](ordinary.txt) contains 26 comparisons. It uses the same signed-strip Newton recursion as in [the preceding test](../adjacent-tail-a/ordinary.py).
* [tags.py](tags.py) checks the marked substitution, including the exterior-scalar signs for both site parities, on [396 monomials](tags.txt).
* [recovery.py](recovery.py) checks injectivity of the full determinant contraction with the top symbol adjoined, restricted to simultaneous kernels of the truncated adjoints. It tests the stacked matrix at the nonnegative output surpluses in [seven small parameter sets](recovery.txt). Full column rank modulo 1009 certifies full column rank of these integer matrices over the rationals.
* [witness.py](witness.py) constructs a specific highest tensor for $\lambda=(22,12,3,3,1,1)$ and verifies the replacement and adjoint equations. It then extracts [individual nonzero coefficients](witness.txt) over the integers for all three leading tests. The [internal review](REVIEW.md) explains these values.

These checks test finite instances and algebraic identities. They do not certify the general proof.
