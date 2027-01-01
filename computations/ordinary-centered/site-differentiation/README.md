# Differentiation on centered sites

The [draft](Proof.md) proposes the ordinary characteristic-zero Foulkes comparison for $b\ge a\ge4$ and $\lambda_2+2\lambda_3\le2a+2$, with no restriction on the height. The more precise first-difference statement (2) uses the gap as well. A simultaneous scalar differential has a centered lift. Extra linear sites impose the last highest-weight equations and one distinguished site at a time accounts for the remaining contributions.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in differential steps edge
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

- [differential.py](differential.py) uses exact sparse integer elimination on the translation and transverse raising equations. It tests 148 spaces in selected small ranges, with 7,981 input columns. It recovers 126 independent lifts, including 40 at equality in (5), and imposes the complete positive-site equations on their images.
- [steps.py](steps.py) checks 902 labels for $4\le a\le7$, $b=a+1,a+2$. It compares the two first differences and the centered dimension and checks 1,316 marker inequalities, including the cohomological corrections at the lower cap. The test uses [centered characters](../marked-restriction/boundary.py), the [cohomology formula](../marked-restriction/Proof.md) and the [plethysm recurrence](../linear-output/characters.py).
- [edge.py](edge.py) tests 470 steps on $\lambda_2+2\lambda_3=2a+2$ with $\lambda_3\ge2$ through $b=\lambda_2$. It takes all heights up to $a$ for $4\le a\le7$, then heights at most four for $a=8,9$. Of these steps, 293 lie outside the [three-row-sum condition](../three-row-sum/Proof.md). The output includes three more explicit coefficient pairs. The ranges of the scripts overlap.
