# Beyond half the width in the adjacent determinant lift

[Proof](Proof.md) · [Internal review](REVIEW.md)

Take odd $a\ge7$, $b=a+1$, $\ell(\lambda)=a$, $\lambda_a=1$ and $\lambda_{a-1}\ge a+1$. The draft rules out loss by the two-operator lift at odd orders $r\ge5$ with $a-r\ge\lfloor(3r+9)/4\rfloor$. Together with the [previous result](../receiver-support/Proof.md) this gives a cutoff of $4a/7+O(1)$ for every transverse shape.

The main step is a separation lemma. Adding sites with zero vector allows the pure scalar sums to be prescribed. A Laurent expansion then isolates products with enough factors of scalar degree greater than vector degree. Those are precisely the kinds of coefficients used by the [partial transfer argument](../receiver-support/Transfers.md).

This concerns the rank of a specified map. The [ordinary inequality](../one-deficit/Comparison.md) already holds in the region in question by an earlier project argument. Higher orders in general and unrestricted Foulkes remain open in this work. Independent mathematical review and formal verification are pending.

## Reproduction

Use Python 3.10 or later with assertions enabled and NumPy installed.

```sh
set -eo pipefail
for name in separation thresholds direct compare
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Program | What is checked | Record |
|---|---|---|
| [Separation](separation.py) | Evaluation ranks in six single-coordinate examples, placing the selected columns last | [Ranks](separation.txt) |
| [Thresholds](thresholds.py) | Uniform integer bounds through order 1001 and examples of the rank cutoff | [Orders](thresholds.txt) |
| [Frame](direct.py) | Original centered equations on a two-coordinate space with one distinguished letter, including $(a,r)=(21,11)$ | [Modular ranks](direct.txt) |
| [Direct expansion](compare.py) | Squarefree products and Taylor coefficients compared with the interpolated calculation at three small frames | [Entry comparisons](compare.txt) |

The finite calculations test the arguments. They do not establish the general theorem.
