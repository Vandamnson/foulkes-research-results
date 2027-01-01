# Bounding the first row through the median of the lower rows

[The proposed theorem](Proof.md) gives $\lambda_1=O(a(1+M)\log a)$ for failures with $\lambda_3\le a$, where $aM$ is the sum of distances of rows three through $a$ from their median. The [preceding window](../logarithmic-window/Proof.md) then gives $\lambda_1=O(a(\log a)^2)$. There is no numerical onset.

[The orbit argument](Orbits.md) uses unused values of the transverse weights to distinguish labels when scalar exponents coincide. [The interval lemma](Bands.md) transfers weight to nearly full sites and keeps the operation reversible on simultaneous weight spaces.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in endpoint_check bands_check affine_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Endpoint dimensions](endpoint_check.txt) are evaluated at $\nu=(a)$ using symmetric averages of monomials in scalar and transverse coordinates. The two translation equations and a shear equation, together with restriction to the mean at the last site, give the actual defect by exact integer ranks. The same calculation checks the marked increment lower bound. Most examples do not satisfy the asymptotic hypotheses used to compare the two estimates.
* [Weight intervals](bands_check.txt) test the dyadic shifts and their inverses, the orbit decoding for high weights, and sparse configurations at the literal constants of the proof.
* [Affine calculations](affine_check.txt) compare centered minors with the complementary exterior contractions, check the triangular transfer at an additional site, and verify that differentiation and padding respect the stated finite bounds.

The checks test individual examples and identities. They do not establish the asymptotic estimates or certify the earlier project proofs.
