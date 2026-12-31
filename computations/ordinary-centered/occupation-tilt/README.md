# Exact occupation means for two-sided mixed complements

[The draft](Proof.md) proposes an explicit exponential comparison for mixed row and column cuts at a width $q=a+s$. It allows a partition of excess boxes above the repeated row and another of missing boxes outside the hook. The two quantitative hypotheses in (1) control the cut and the concentration of the degree-$s$ monomial weights. The argument keeps the exact symmetric and exterior generating functions, including the repeated monomials.

* [The occupation lemma](Tilt.md) matches the required means by positive parameters for the even and odd letters and for the power. It supplies two product tests in the column heights.
* [The alternative criterion](Distortion.md) uses the actual largest atom in the ordinary monomial law. Section 8 of the main proof gives an explicit sufficient product test with a floor of $1/4$.
* In §9 of the main proof the positive complement has height asymptotic to $a/2$. Both signs have $S>0$ and $T\ge e^{.8a(b-a)}S$, including arbitrary pairs of auxiliary shapes each of size at most $\lfloor a^{1/3}\rfloor$ in the stated family.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in tilt distortion integral endpoints
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first two checks test the [tilt](tilt.txt) and [distortion](distortion.txt) lemmas with exact arithmetic. The [integral checks](integral.txt) include floating point tests of the determinant formula, plus exact tests of constants and parameters. [Endpoints](endpoints.txt) checks the unsigned bound when the old even block is absent, using helpers from [the two-sided character calculation](../two-sided-complement/check_identity.py) and [mixed complement characters](../mixed-complements/characters.py).
