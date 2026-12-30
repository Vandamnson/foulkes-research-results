# Two low sites at adjacent powers

The [proposed theorem](Proof.md) treats the ordinary comparison at $b=a+1$ for $a$ positive parts, $s=\lambda_2-a\ge3$, $P_{\rm ex}=\sum_{i=2}^a(\lambda_i-a)_+=a+1$, $\lambda_{a-1}\ge2$ and $\lambda_1-\lambda_2\ge a+s-2$. The first-row condition may be omitted for $a\ge2s+21$, or for even $a$ with $a\ge2s+16$. Section 8 explains the remaining problem at two or more bottom ones and covers an extreme case. Section 9 proves that an infinite family genuinely needs more than the original leading test.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in tags shift witness ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

- [tags.py](tags.py) computes exact rational ranks of the highest equations together with the leading and partial replacements on small auxiliary spaces. It tests 95 highest types of combined multiplicity 100. The last three columns in [the output](tags.txt) concern only two markers. One auxiliary highest dimension vanishes even on partial replacement. This is allowed by the support bound before imposing the full active equations.
- [shift.py](shift.py) tests the completed-complex degree shift with labelled exterior factors modulo 1009. The [output](shift.txt) records 232 comparisons of which 36 involve nonzero cohomology.
- [witness.py](witness.py) checks the volume replacements and extracts specific coefficients of the large contraction, the partial test and its lift for $a=7,8,9,10$ in Section 9. The [last column](witness.txt) is before division by the factor from integration.
- [ordinary.py](ordinary.py) computes uncomplemented Schur coefficients via the Newton identities and the ribbon rule for power-sum substitutions. It scans $4\le a\le7$ with $\lambda_a=1$ and the stated excess and first-row conditions. The [output](ordinary.txt) separates the 84 instances with $\lambda_{a-1}\ge2$, the two extreme instances in Section 8, and 138 exploratory comparisons with repeated ones. Those exploratory comparisons do not settle the remaining range.

The scripts test identities, finite examples and hypotheses. They do not verify the arguments over the infinite families.
