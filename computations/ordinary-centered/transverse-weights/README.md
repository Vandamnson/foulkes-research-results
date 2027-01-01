# Two binary rows in the ordinary Foulkes comparison

[The proposed theorem](Proof.md) removes the binary midpoint condition from the earlier asymptotic argument. For $\lambda_3\le a$, large-$a$ failures must have $M+b-a=O(\log a)$, $a-\lambda_3=O((\log a)^3)$ and $\lambda_2-a=O(a(\log a)^4)$ simultaneously. Here $M$ is the total distance of rows three through $a$ from a median, divided by $a$. The bound on $\lambda_2-a$ extends to any third row if $M+b-a=O(\log a)$. The proof uses earlier research drafts and gives no numerical onset.

[Binary](Binary.md) treats two ordered anchors, [Concentration](Concentration.md) controls line weights, [Spread](Spread.md) proves the large-variation comparison for $\lambda_3\le a$, and [Direct](Direct.md) treats small variation with a simultaneous transfer to both anchors.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in ordinary_check binary_check concentration_check grid_check direct_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Ordinary multiplicities](ordinary_check.txt) for four actual shapes at $(a,b)=(5,6)$ use the outer cycle formula with triangular Schur extraction and the multiset generating function with Weyl alternation. They agree on the requisite weights and on the four pairs of multiplicities.
* [Binary calculations](binary_check.txt) compare complementary contractions to ordinary minors, test the tag evaluations, build positive graph terms and verify the leading tensor coefficient for transfer from one active site.
* [Concentration](concentration_check.txt) compares normalized alternants to exact one-coordinate branching, checks median variation after interlacing and computes balanced-cap invariant dimensions. The exponential inequalities and the sample of the entropy ratio use floating point.
* [Grids](grid_check.txt) test an assignment with exact rational geometric levels, position bounds, the family and donor budgets. Small inadmissible examples are detected explicitly. The random permutations have a fixed seed.
* [Direct transfers](direct_check.txt) compare the simultaneous substitution with a product of corrected infinitesimal operators, exhibit a rank-400 minor modulo 1009, isolate donor pairs and test the scalar decoder, caps and graph degrees. The nonzero minor is an integer rank witness.

The checks test finite identities and examples. No finite run establishes the asymptotic chain argument, the generic spanning lemma, the trace estimate or the ordinary conjecture.
